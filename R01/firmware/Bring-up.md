# Firmware and receiver bring-up · R01

The XIAO firmware is an outbound, one-shot HTTPS client. The receiver accepts only a valid, explicitly permitted client certificate, a complete VGA JPEG and the expected path. Its default bind address is loopback. It validates image data in memory and prints its length and SHA-256 digest. Add `--display` on the receiver workstation to show the latest accepted frame in a local Tk window for ten seconds. This provides a visual scoring surface without storing frames on disk. The workstation needs Tk and Pillow ImageTk for this option.

## Build and provisioning

1. Use Arduino CLI 1.5.1, platform **esp32 by Espressif Systems 3.3.11**, board **XIAO_ESP32S3**, OPI PSRAM enabled and USB CDC on boot disabled. The included camera driver, WiFi, NetworkClientSecure and time libraries ship with this platform.
2. Make a private working copy of the sketch directory. Provision its settings with a dedicated lab station SSID and key, DNS hostname for the collector, lab NTP server, trusted CA PEM, unique client certificate and private key. The server certificate must contain the collector DNS name. Provisioning data and binary images containing it must stay out of the repository. A hardware-protected credential store is a follow-on requirement for wider deployment.
3. Build from the R01 directory:

   ```sh
   arduino-cli compile --fqbn esp32:esp32:XIAO_ESP32S3:PSRAM=opi,CDCOnBoot=cdc firmware/ObservationHead
   ```

4. Program a separately powered, disconnected module through its service connector. Confirm the shipped demonstration AP is gone. The checked-in empty configuration builds and stays inactive. No upload to physical hardware was performed here.
5. Install Python 3.11+ and Pillow on the lab receiver. Have the lab issue server and client certificates. Supply the allowlisted client's SHA-256 **DER certificate** fingerprint (64 hex digits), not its private key. Run the receiver on the lab interface with its actual server certificate, server key, client-issuing CA and fingerprint. The sketch uses port 443.

   ```sh
   python validation/lab_receiver.py --bind LAB_INTERFACE_IP --port 443 --cert server.pem --key server.key --ca client-ca.pem --client-sha256 DEVICE_CERT_SHA256
   ```

6. Confirm the intended WPA-protected station and private lab DNS/NTP are available. There is no fallback open AP or insecure TLS mode. Permit TCP 443 only on the lab network. Set the supply switch ON and aim at the synthetic pattern before pressing ARM.

## State and failure behaviour

To repeat the host-side synthetic check, install Pillow and cryptography in a test environment and run `python validation/test_receiver.py` from R01. The script generates short-lived credentials, uses an ephemeral loopback port and discards the keys on exit.

| State | Action | Exit |
|---|---|---|
| Off | SW1 physically opens power. No battery is fitted. | SW1 on boots with camera and radio inactive. |
| Wait for release | Require valid settings and detected PSRAM. Sample D0 with internal pull-up. | A released state stable for 45 ms allows a new active-low press. A held button at boot cannot authorize capture. |
| Connect | Join station, establish clock, validate server hostname and CA, present client certificate. | On failure tear down wireless and wait for release. Red lamp stays off until ready to initialize camera. |
| Acquire | Set GPIO2 high, wait 100 ms, initialize camera, acquire one JPEG buffer at VGA. | One buffer, 160 KiB cap. Failure returns to idle or resets uncertain camera-driver state. |
| Transmit | POST one frame to the fixed path. Use bounded chunks and timeouts. No image queue, SD card or audio path. | Read the HTTP status. Failure, ambiguous acknowledgement or interrupted write requires another local press. |
| Shut down | Clear the acquired buffer, return it, deinitialize sensor driver, stop TLS, switch off red lamp and radio. | Driver deinit failure triggers reset. Actual sensor standby/clock and residual RAM erasure outside the application buffer need physical review. |

The radio and certificate exchange are established before sensor initialization. A lens that is still powered while idle does not establish that XCLK is active. Verify with the photodiode/logic trace. The hardwired yellow lamp indicates the entire duration of module power. Visible indicator timing, operator response and reset behaviour require a physical unit. The receiver operates on synthetic images during validation.

Driver references are the [Espressif camera driver](https://github.com/espressif/esp32-camera), [Arduino ESP32 core](https://github.com/espressif/arduino-esp32) and [Seeed camera pin assignment](https://wiki.seeedstudio.com/xiao_esp32s3_pin_multiplexing/).
