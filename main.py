from ota import OTAUpdater
from WIFI_CONFIG import SSID, PASSWORD

firmware_url = "https://raw.githubusercontent.com/michaelsoft-wendows/WalkerCode/main"

ota_updater = OTAUpdater(SSID, PASSWORD, firmware_url, "test.py")
ota_updater.download_and_install_update_if_available()

import time
from machine import Pin

led = Pin("LED", Pin.OUT)

while True:
  led.toggle()
  time.sleep(1)
