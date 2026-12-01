#include <WiFi.h>
#include <NetworkClientSecure.h>
#include <esp_camera.h>
#include <esp_system.h>
#include <time.h>
#include "lab_settings.h"

constexpr int ArmPin = 1;       // XIAO D0, active low
constexpr int CapturePin = 2;   // XIAO D1, active high
constexpr uint32_t DebounceMs = 45;
constexpr uint16_t CollectorPort = 443;
bool releaseSeen = false;
bool lastRaw = false;
bool configured = false;
uint32_t changedAt = 0;

bool credentialsPresent() {
  return LAB_SSID[0] && LAB_WIFI_KEY[0] && LAB_COLLECTOR_HOST[0] &&
         LAB_NTP_HOST[0] && LAB_CA_PEM[0] && LAB_CLIENT_CERT_PEM[0] &&
         LAB_CLIENT_KEY_PEM[0];
}

camera_config_t moduleCamera() {
  camera_config_t c{};
  c.pin_d0 = 15; c.pin_d1 = 17; c.pin_d2 = 18; c.pin_d3 = 16;
  c.pin_d4 = 14; c.pin_d5 = 12; c.pin_d6 = 11; c.pin_d7 = 48;
  c.pin_xclk = 10; c.pin_pclk = 13; c.pin_vsync = 38; c.pin_href = 47;
  c.pin_sccb_sda = 40; c.pin_sccb_scl = 39; c.pin_pwdn = -1; c.pin_reset = -1;
  c.ledc_timer = LEDC_TIMER_0; c.ledc_channel = LEDC_CHANNEL_0;
  c.xclk_freq_hz = 20000000;
  c.pixel_format = PIXFORMAT_JPEG; c.frame_size = FRAMESIZE_VGA; c.jpeg_quality = 14;
  c.fb_count = 1; c.grab_mode = CAMERA_GRAB_WHEN_EMPTY; c.fb_location = CAMERA_FB_IN_PSRAM;
  return c;
}

bool connectStation() {
  WiFi.begin(LAB_SSID, LAB_WIFI_KEY);
  uint32_t start = millis();
  while (WiFi.status() != WL_CONNECTED && millis()-start < 8000) delay(25);
  if (WiFi.status() != WL_CONNECTED) return false;
  configTime(0, 0, LAB_NTP_HOST);
  struct tm now{};
  return getLocalTime(&now, 4000);
}

void oneRequest() {
  if (!connectStation()) return;
  NetworkClientSecure client;
  client.setCACert(LAB_CA_PEM);
  client.setCertificate(LAB_CLIENT_CERT_PEM);
  client.setPrivateKey(LAB_CLIENT_KEY_PEM);
  client.setHandshakeTimeout(5);
  client.setTimeout(2000);
  if (!client.connect(LAB_COLLECTOR_HOST, CollectorPort, 4000)) return;
  digitalWrite(CapturePin, HIGH);
  delay(100);  // Provide visible notice before the sensor clock starts.
  camera_config_t config = moduleCamera();
  if (esp_camera_init(&config) != ESP_OK) {
    client.stop();
    esp_restart();  // Reset uncertain driver state and discard the local press.
    return;
  }
  camera_fb_t* frame = esp_camera_fb_get();
  if (frame) {
    if (frame->format == PIXFORMAT_JPEG && frame->len > 0 && frame->len <= 160*1024 &&
        WiFi.status() == WL_CONNECTED && client.connected()) {
      // One frame per connection. The receiver accepts a complete JPEG only after
      // the declared byte count arrives and authenticates the client certificate.
      client.printf("POST /v1/lab-frame HTTP/1.1\r\nHost: %s\r\nContent-Type: image/jpeg\r\nContent-Length: %u\r\nConnection: close\r\n\r\n",
                    LAB_COLLECTOR_HOST, static_cast<unsigned>(frame->len));
      size_t offset = 0;
      const uint32_t start = millis();
      while (offset < frame->len && client.connected() && millis()-start < 3000) {
        size_t chunk = min(static_cast<size_t>(2048), frame->len-offset);
        size_t sent = client.write(frame->buf + offset, chunk);
        if (!sent) break;
        offset += sent;
      }
      if (offset == frame->len) {
        const String status = client.readStringUntil('\n');
        // A lost reply is ambiguous. A fresh operator press is required for any retry.
        if (!status.startsWith("HTTP/1.1 201 ")) client.stop();
      }
    }
    volatile uint8_t* bytes = frame->buf;
    for (size_t i=0; i<frame->len; ++i) bytes[i]=0;
    esp_camera_fb_return(frame);
  }
  if (esp_camera_deinit() != ESP_OK) {
    client.stop();
    esp_restart();
    return;
  }
  client.stop();
  digitalWrite(CapturePin, LOW);
}

void setup() {
  pinMode(CapturePin, OUTPUT); digitalWrite(CapturePin, LOW);
  pinMode(ArmPin, INPUT_PULLUP);
  WiFi.persistent(false);
  WiFi.setAutoReconnect(false);
  WiFi.mode(WIFI_OFF);
  configured = credentialsPresent() && psramFound();
  lastRaw = digitalRead(ArmPin) == HIGH;
  changedAt = millis();
}

void loop() {
  const bool released = digitalRead(ArmPin) == HIGH;
  if (released != lastRaw) { lastRaw=released; changedAt=millis(); }
  if (configured && millis()-changedAt >= DebounceMs) {
    if (released) {
      releaseSeen=true;
    } else if (releaseSeen) {
      releaseSeen=false;
      WiFi.mode(WIFI_STA);
      oneRequest();
      WiFi.disconnect(true, false);
      WiFi.mode(WIFI_OFF);
      lastRaw = digitalRead(ArmPin) == HIGH;
      changedAt=millis();
    }
  }
  delay(5);
}
