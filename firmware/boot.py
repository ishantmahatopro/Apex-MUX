"""
Apex MUX Boot Script
Loads required libraries and initializes the device
Runs on every startup/reset
"""

# Enable USB HID
import usb_hid
import usb_cdc

# Initialize USB devices
usb_hid.enable((
    usb_hid.Device.KEYBOARD,
    usb_hid.Device.MOUSE,
    usb_hid.Device.CONSUMER_CONTROL,
))

# Enable USB serial for debugging
usb_cdc.enable(console=True, data=True)

print("\n" + "="*50)
print("Apex MUX - DaVinci Resolve Speed Editor")
print("="*50)
print("Initializing CircuitPython firmware...")
print()

# Disable REPL over USB (optional, uncomment if you want)
# usb_cdc.disable()
