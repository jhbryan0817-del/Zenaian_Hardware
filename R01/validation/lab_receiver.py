"""Single-client-cert lab collector. Reports image hashes; retains no image files.

Requires Python 3.11+ and Pillow. Provide lab-issued certificates at runtime.
"""
import argparse
from collections import deque
import hashlib
import hmac
import io
import ssl
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from PIL import Image, UnidentifiedImageError

MAX_BYTES = 160 * 1024


class Receiver(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def setup(self):
        super().setup()
        self.connection.settimeout(5)

    def do_POST(self):
        self.close_connection = True
        certificate = self.connection.getpeercert(binary_form=True)
        fingerprint = hashlib.sha256(certificate).hexdigest()
        if not hmac.compare_digest(fingerprint, self.server.allowed_client):
            return self.send_error(403)
        if self.path != "/v1/lab-frame":
            return self.send_error(404)
        lengths = self.headers.get_all("Content-Length") or []
        if self.headers.get("Transfer-Encoding") or len(lengths) != 1 or not lengths[0].isdigit():
            return self.send_error(400)
        length = int(lengths[0])
        if self.headers.get_content_type() != "image/jpeg" or not 0 < length <= MAX_BYTES:
            return self.send_error(415)
        data = self.rfile.read(length)
        if len(data) != length:
            return self.send_error(400)
        try:
            with Image.open(io.BytesIO(data)) as im:
                if im.format != "JPEG" or im.size != (640, 480):
                    return self.send_error(422)
                im.load()
                if self.server.frames is not None:
                    self.server.frames.append(im.convert("RGB"))
        except (ValueError, OSError, UnidentifiedImageError):
            return self.send_error(422)
        print(f"Accepted {length} bytes SHA-256 {hashlib.sha256(data).hexdigest()}", flush=True)
        self.send_response(201)
        self.send_header("Content-Length", "0")
        self.send_header("Connection", "close")
        self.end_headers()


def server(cfg):
    pin = cfg.client_sha256.replace(":", "").lower()
    if len(pin) != 64 or any(c not in "0123456789abcdef" for c in pin):
        raise ValueError("client-sha256 must be the SHA-256 fingerprint of the allowed DER certificate")
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.verify_mode = ssl.CERT_REQUIRED
    context.load_cert_chain(cfg.cert, cfg.key)
    context.load_verify_locations(cafile=cfg.ca)
    srv = ThreadingHTTPServer((cfg.bind, cfg.port), Receiver)
    srv.allowed_client = pin
    srv.frames = deque(maxlen=1) if getattr(cfg, "display", False) else None
    srv.socket = context.wrap_socket(srv.socket, server_side=True)
    return srv


def display_frames(srv):
    import tkinter as tk
    from PIL import ImageTk
    window = tk.Tk()
    window.title("ZHO-100 · Authorized laboratory display")
    frame = tk.Label(window, text="Waiting for an authenticated VGA frame", padx=12, pady=12)
    frame.pack()
    expiry = None

    def clear():
        frame.configure(image="", text="Waiting for an authenticated VGA frame")
        frame.image = None

    def poll():
        nonlocal expiry
        if srv.frames:
            frame.image = ImageTk.PhotoImage(srv.frames.popleft())
            frame.configure(image=frame.image, text="")
            if expiry is not None:
                window.after_cancel(expiry)
            expiry = window.after(10000, clear)
        window.after(100, poll)

    thread = threading.Thread(target=srv.serve_forever, daemon=True)
    thread.start()
    try:
        poll()
        window.mainloop()
    finally:
        srv.shutdown()
        thread.join()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bind", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=443)
    parser.add_argument("--display", action="store_true", help="Show the latest verified JPEG in a local window for ten seconds")
    for arg in ["cert", "key", "ca", "client-sha256"]:
        parser.add_argument("--"+arg, required=True)
    with server(parser.parse_args()) as collector:
        if collector.frames is None:
            collector.serve_forever()
        else:
            display_frames(collector)
