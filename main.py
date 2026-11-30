import time
from machine import Pin
from ota import OTAUpdater
from WIFI_CONFIG import SSID, PASSWORD

firmware_url = "https://raw.githubusercontent.com/michaelsoft-wendows/WalkerCode/"

ota_updater = OTAUpdater(SSID, PASSWORD, firmware_url, "main.py")
ota_updater.download_and_install_update_if_available()

led = Pin("LED", Pin.OUT)

while True:
  led.on()
  time.sleep(2)
  led.off()
  time.sleep(2)
