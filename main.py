import time
from machine import Pin

ota_updater = OTAUpdater(SSID, PASSWORD, firmware_url, "test.py")
ota_updater.download_and_install_update_if_available()

led = Pin("LED", Pin.OUT)

while True:
  led.on()
  time.sleep(2)
  led.off()
  time.sleep(2)
