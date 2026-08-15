# Apex MUX Firmware

CircuitPython-based firmware for the Apex MUX DaVinci Resolve Speed Editor control surface.

## 📋 Requirements

### Hardware
- Raspberry Pi Pico W with CircuitPython installed
- Apex MUX PCB with all components soldered
- USB cable for programming and power

### Software
- **CircuitPython 9.x** for Raspberry Pi Pico W ([Download](https://circuitpython.org/board/raspberry_pi_pico_w/))
- Required libraries (automatically installed via `boot.py`):
  - `adafruit_hid` - USB HID keyboard/mouse/consumer control
  - `adafruit_debouncer` - Switch debouncing

## 🚀 Installation

### Step 1: Flash CircuitPython
1. Download CircuitPython 9.x for Raspberry Pi Pico W
2. Connect Pico W to your computer via USB while holding the BOOTSEL button
3. The Pico should appear as a USB mass storage device
4. Drag and drop the `.uf2` file onto the Pico drive
5. The device will reboot and appear as a `CIRCUITPY` drive

### Step 2: Install Required Libraries
1. Download the [Adafruit CircuitPython Bundle](https://github.com/adafruit/Adafruit_CircuitPython_Bundle/releases)
2. Extract the bundle
3. Copy these directories to `CIRCUITPY/lib/`:
   - `adafruit_hid/`
   - `adafruit_debouncer.py`
   - `adafruit_bleio/` (if using Bluetooth features)

Alternatively, download individual libraries:
- [adafruit_hid](https://github.com/adafruit/Adafruit_CircuitPython_HID)
- [adafruit_debouncer](https://github.com/adafruit/Adafruit_CircuitPython_Debouncer)

### Step 3: Upload Firmware
1. Copy all files from `firmware/` to the `CIRCUITPY` drive:
   - `boot.py`
   - `code.py`
   - `config.py`
   - `keymap.py`
   - `matrix.py`
   - `analog.py`

2. The firmware will auto-start after the upload

## 🎮 File Structure

```
firmware/
├── README.md              # This file
├── boot.py               # Initialization (library loading)
├── code.py               # Main firmware loop
├── config.py             # GPIO pins and configuration
├── keymap.py             # DaVinci Resolve key mappings
├── matrix.py             # Keyboard matrix scanning
└── analog.py             # Potentiometer and encoder reading
```

## ⚙️ Configuration

### GPIO Pin Mapping

Edit `config.py` to match your PCB layout:

```python
# Row pins (scan output)
ROW_PINS = (GP0, GP1, GP2, GP3, GP4, GP5)  # Adjust to your layout

# Column pins (input with pulldown)
COL_PINS = (GP6, GP7, GP8, GP9, GP10, GP11, GP12, GP13)

# Potentiometer ADC pins
POT_SLIDER_1 = GP26  # Color correction channel 1
POT_SLIDER_2 = GP27  # Color correction channel 2
POT_SLIDER_3 = GP28  # Color correction channel 3

# Rotary encoder pins
ENC_CLK = GP15       # Encoder clock
ENC_DT = GP14        # Encoder data
ENC_SW = GP22        # Encoder switch

# Debounce time (ms)
DEBOUNCE_TIME = 15
```

### Key Remapping

Edit `keymap.py` to customize which keys map to which Resolve functions:

```python
# Example: Map specific keys to Resolve shortcuts
KEYMAP = {
    (0, 0): 'EDIT',          # Switch to Edit workspace
    (0, 1): 'CUT',           # Ctrl+X
    (0, 2): 'PASTE',         # Ctrl+V
    # ... and so on
}
```

## 🎛️ Feature Overview

### Keyboard Matrix Scanning
- Scans a 6×8 key matrix (up to 43 keys)
- Hardware debouncing with configurable delay
- Sends USB HID keyboard reports

### Analog Control
- **3 Slide Potentiometers**: Send mouse wheel events or media control
- **1 Rotary Encoder**: Jog control with click functionality
- Smooth interpolation for continuous values

### DaVinci Resolve Integration
- Pre-mapped shortcuts for common Resolve operations
- Supports modifier keys (Ctrl, Shift, Alt, Cmd)
- Consumer control codes for media playback and color grading

## 🔧 Troubleshooting

### Firmware not loading?
- Check that CircuitPython is properly installed
- Look for error messages in the serial console (use Mu Editor or `screen /dev/ttyACM0 115200`)
- Ensure all required libraries are in `CIRCUITPY/lib/`

### Keys not registering?
- Verify GPIO pins match your PCB layout in `config.py`
- Check that all diodes are soldered correctly on the matrix
- Test individual switches with a multimeter

### Potentiometers not responding?
- Verify ADC pins are correct in `config.py`
- Check that potentiometer pins are soldered to the right pads
- Test the analog values in the Mu Editor serial console

### USB not detected?
- Try a different USB cable (some are charging-only)
- Reinstall CircuitPython
- Check device manager for unknown devices

## 📡 USB HID Reports

The firmware sends three types of HID reports:

1. **Keyboard Report**: Standard key presses, modifiers, and multimedia keys
2. **Mouse Report**: Relative mouse movement and wheel events
3. **Consumer Report**: Media controls, brightness, volume

## 🎯 DaVinci Resolve Shortcuts

The firmware is pre-configured with common Resolve shortcuts:

| Key | Shortcut | Function |
|-----|----------|----------|
| Edit | E | Switch to Edit workspace |
| Color | C | Switch to Color workspace |
| Cut | Ctrl+X | Cut |
| Copy | Ctrl+C | Copy |
| Paste | Ctrl+V | Paste |
| Undo | Ctrl+Z | Undo |
| Redo | Ctrl+Shift+Z | Redo |
| Play | Space | Play/Pause timeline |

See `keymap.py` for the complete mapping.

## 📝 Serial Console Debugging

To view debug messages:

**On macOS/Linux:**
```bash
screen /dev/ttyACM0 115200
```

**On Windows:**
Use [Mu Editor](https://codewith.mu/) - it has built-in serial console

**Common debug output:**
```
Apex MUX Firmware v1.0 - Initializing...
Matrix size: 6 rows x 8 columns
Potentiometers configured on pins: GP26, GP27, GP28
Rotary encoder configured on pins: GP15, GP14, GP22
USB HID initialized
Ready!
```

## 🆘 Advanced Configuration

### Custom Key Sequences
Add multi-key sequences by editing `keymap.py`:
```python
# Send Ctrl+Shift+Z (Redo in DaVinci)
('0', '5'): [KC.LCTRL, KC.LSHIFT, KC.Z]
```

### Analog Sensitivity
Adjust potentiometer sensitivity in `config.py`:
```python
# Map ADC values to different ranges
POT_MIN_ADC = 0        # Minimum ADC reading
POT_MAX_ADC = 65535    # Maximum ADC reading
POT_DEADZONE = 100     # Ignore small movements
```

### Rotary Encoder Speed
Configure encoder sensitivity:
```python
# Steps per revolution
ENC_PPR = 20  # Pulses per revolution
ENC_ACCEL = True  # Accelerate with speed
```

## 🐛 Reporting Issues

If you encounter problems:
1. Enable debug mode in `config.py`: `DEBUG = True`
2. Capture serial console output
3. Document the specific key/control that's failing
4. Check that all solder joints are clean and complete

## 📚 References

- [CircuitPython Documentation](https://docs.circuitpython.org/)
- [Adafruit HID Library](https://github.com/adafruit/Adafruit_CircuitPython_HID)
- [Raspberry Pi Pico W Datasheet](https://datasheets.raspberrypi.com/pico/raspberry-pi-pico-w-datasheet.pdf)
- [DaVinci Resolve Keyboard Shortcuts](https://documents.blackmagicdesign.com/)

---

**Happy editing! 🎬**
