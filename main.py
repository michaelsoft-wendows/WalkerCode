import uasyncio as asyncio
import aioble
import bluetooth
import struct
import network
import time
from drive import Driver
from ota import OTAUpdater
from WIFI_CONFIG import SSID, PASSWORD

wlan = network.WLAN(network.STA_IF)

def connect():
    """Return True on successful connection, otherwise False"""
    wlan.active(True)
    wlan.config(pm = 0xa11140) # Disable power-save mode
    wlan.connect(SSID, PASSWORD)

    max_wait = 10
    while max_wait > 0:
        if wlan.status() < 0 or wlan.status() >= 3:
            print("wlan.status =", wlan.status())
            break
        max_wait -= 1
        print('waiting for connection...')
        time.sleep(1)

    if not wlan.isconnected():
        return False
    else:
        print('connected')
        status = wlan.ifconfig()
        print('ip = ' + status[0])
        return True

if connect():
    print("Connected to WiFi")
    firmware_url = f"https://github.com/michaelsoft-wendows/WalkerCode/main/"
    ota_updater = OTAUpdater(firmware_url, SSID, PASSWORD, "main.py", "drive.py")
    ota_updater.download_and_install_update_if_available()
else:
    pass

SERVICE_UUID = bluetooth.UUID("2e8c1342-8413-4c7b-801e-188148dd6ef0")
COMMAND_UUID = bluetooth.UUID("2e8c1342-8413-4c7b-801e-188148dd6ef1")
STATUS_UUID = bluetooth.UUID("2e8c1342-8413-4c7b-801e-188148dd6ef2")

ADV_INTERVAL_US = 250_000

motor_service = aioble.Service(SERVICE_UUID)
command_char = aioble.Characteristic(
    motor_service,
    COMMAND_UUID,
    write=True,
    write_no_response=True,  # lower latency for motor control
    capture=True,            # lets us await incoming writes
)

status_char = aioble.Characteristic(
    motor_service,
    STATUS_UUID,
    read=True,
    notify=True,
)

aioble.register_services(motor_service)

walker = Driver()
walker.test_forward()

async def handle_commands():
    while True:
        connection, data = await command_char.written()
        if len(data) == 1:
            if data == b'f':
                print("Moving forward")
                walker.forward()
                await asyncio.sleep(5)
                walker.stop()
            elif data == b's':
                print("Stopping")
                walker.stop()
            elif data == b'o':
                print("Turning off motors")
                walker.hard_stop()
            elif data == b'l':
                print("Turning left")
                walker.left()
                await asyncio.sleep(1)
                walker.stop()
            elif data == b'r':
                print("Turning right")
                walker.right()
                await asyncio.sleep(1)
                walker.stop()
            else:
                print("Unknown command:", data)
        
async def advertise():
    while True:
        try:
            async with await aioble.advertise(
                ADV_INTERVAL_US,
                name="PicoRemote",
                services=[SERVICE_UUID],
            ) as connection:
                print("Connected:", connection.device)
                await connection.disconnected()
                print("Disconnected")
                walker.stop()
        except asyncio.CancelledError:
            return
        
async def report_status():
    while True:
        # Pack into bytes: unsigned 16-bit value (little-endian)
        status_char.write(struct.pack("<H", 1), send_update=True)
        await asyncio.sleep_ms(200)  # 5 updates per second

async def main():
    await asyncio.gather(advertise(), handle_commands(), report_status())

asyncio.run(main())
