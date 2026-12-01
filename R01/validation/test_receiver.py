"""Run the synthetic receiver checks with Python, Pillow and cryptography.

All keys last for this test run. The listener uses an ephemeral loopback port.
"""
import datetime
import http.client
import io
import ssl
import tempfile
import threading
from pathlib import Path
from types import SimpleNamespace

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID
from PIL import Image

from lab_receiver import server


def issue(folder, name, authority=None, client=False, expired=False):
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, name)])
    now = datetime.datetime.now(datetime.timezone.utc)
    builder = (x509.CertificateBuilder().subject_name(subject)
               .issuer_name(authority[1].subject if authority else subject)
               .public_key(key.public_key()).serial_number(x509.random_serial_number())
               .not_valid_before(now - datetime.timedelta(days=2))
               .not_valid_after(now + datetime.timedelta(days=-1 if expired else 1))
               .add_extension(x509.BasicConstraints(ca=authority is None, path_length=None), critical=True))
    if authority:
        usage = ExtendedKeyUsageOID.CLIENT_AUTH if client else ExtendedKeyUsageOID.SERVER_AUTH
        builder = builder.add_extension(x509.ExtendedKeyUsage([usage]), critical=False)
        if not client:
            builder = builder.add_extension(x509.SubjectAlternativeName([x509.DNSName("localhost")]), False)
    cert = builder.sign(authority[0] if authority else key, hashes.SHA256())
    cp, kp = folder / (name + ".pem"), folder / (name + ".key")
    cp.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    kp.write_bytes(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                     serialization.NoEncryption()))
    return key, cert, str(cp), str(kp)


def run(folder):
    ca = issue(folder, "test-authority")
    alternate = issue(folder, "other-authority")
    host = issue(folder, "localhost", ca)
    client = issue(folder, "lab-device", ca, client=True)
    other = issue(folder, "other-device", ca, client=True)
    expired = issue(folder, "expired-device", ca, client=True, expired=True)
    config = SimpleNamespace(bind="127.0.0.1", port=0, cert=host[2], key=host[3], ca=ca[2],
                             client_sha256=client[1].fingerprint(hashes.SHA256()).hex(), display=True)
    jpeg = io.BytesIO()
    Image.new("RGB", (640, 480), (32, 110, 120)).save(jpeg, "JPEG")
    with server(config) as srv:
        thread = threading.Thread(target=srv.serve_forever, daemon=True)
        thread.start()

        def send(identity, trust=ca, hostname="localhost", payload=jpeg.getvalue()):
            context = ssl.create_default_context(cafile=trust[2])
            if identity:
                context.load_cert_chain(identity[2], identity[3])
            conn = http.client.HTTPSConnection(hostname, srv.server_port, context=context, timeout=4)
            try:
                conn.request("POST", "/v1/lab-frame", payload, {"Content-Type": "image/jpeg"})
                return conn.getresponse().status
            except (ssl.SSLError, ConnectionError):
                return "TLS refused"
            finally:
                conn.close()

        try:
            checks = [
                ("Authorized synthetic VGA", send(client), 201),
                ("Missing client", send(None), "TLS refused"),
                ("Untrusted server CA", send(client, trust=alternate), "TLS refused"),
                ("Wrong hostname", send(client, hostname="127.0.0.1"), "TLS refused"),
                ("Expired client", send(expired), "TLS refused"),
                ("Unlisted trusted client", send(other), 403),
                ("Invalid JPEG", send(client, payload=b"bad"), 422),
                ("Single accepted frame queued for display", [im.size for im in srv.frames], [(640, 480)])
            ]
            for label, result, expected in checks:
                if result != expected:
                    raise AssertionError(f"{label} returned {result!r}, expected {expected!r}")
                print(f"PASS  {label}")
        finally:
            srv.shutdown()
            thread.join()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        run(Path(temp))
