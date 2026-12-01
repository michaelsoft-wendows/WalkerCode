import time
from machine import Pin, PWM, ADC
from ota import OTAUpdater
from WIFI_CONFIG import SSID, PASSWORD

firmware_url = "https://raw.githubusercontent.com/michaelsoft-wendows/WalkerCode/"

ota_updater = OTAUpdater(SSID, PASSWORD, firmware_url, "main.py")
ota_updater.download_and_install_update_if_available()

led = Pin("LED", Pin.OUT)

pwmPinFR = Pin(21, Pin.OUT)
inFR1 = Pin(20, Pin.OUT)
inFR2 = Pin(19, Pin.OUT)

pwmPinFL = Pin(10)
inFL1 = Pin(11, Pin.OUT)
inFL2 = Pin(12, Pin.OUT)

pwmPinBR = Pin(6)
inBR1 = Pin(7, Pin.OUT)
inBR2 = Pin(8, Pin.OUT)

pwmPinBL = Pin(2)
inBL1 = Pin(3, Pin.OUT)
inBL2 = Pin(4, Pin.OUT)


pwmFR = PWM(pwmPinFR, freq = 1000, duty_u16 = 8192)
pwmFL = PWM(pwmPinFL, freq = 1000, duty_u16 = 8192)
pwmBR = PWM(pwmPinBR, freq = 1000, duty_u16 = 8192)
pwmBL = PWM(pwmPinBL, freq = 1000, duty_u16 = 8192)

inFR1.on()
inFL2.on()
inBR1.on()
inBL2.on()

duty = 1

def drive(FR,FL,BR,BL):
    pwmFR.duty_u16(int(65535*FR))
    pwmFL.duty_u16(int(65535*FL))
    pwmBR.duty_u16(int(65535*BR))
    pwmBL.duty_u16(int(65535*BL))

drive(1,1,1,1)
