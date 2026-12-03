import uasyncio as asyncio
import aioble
import bluetooth
import struct
from drive import Driver
from ota import OTAUpdater
from WIFI_CONFIG import SSID, PASSWORD

# Check for OTA updates
firmware_url = f"https://github.com/michaelsoft-wendows/WalkerCode/main/"
ota_updater = OTAUpdater(firmware_url, SSID, PASSWORD, "main.py", "drive.py")
ota_updater.download_and_install_update_if_available()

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
                await asyncio.sleep(1)
                walker.stop()
            elif data == b's':
                print("Stopping")
                walker.stop()
            elif data == b'o':
                print("Turning off motors")
                walker.hard_stop()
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
        status_char.write(struct.pack("c", "A"), send_update=True)
        await asyncio.sleep_ms(200)  # 5 updates per second

async def main():
    await asyncio.gather(advertise(), handle_commands(), report_status())

asyncio.run(main())
