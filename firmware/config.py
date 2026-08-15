"""
Apex MUX Configuration
GPIO pins and hardware settings for the Apex MUX control surface
"""

import board

# ============================================================================
# KEYBOARD MATRIX CONFIGURATION
# ============================================================================

# Row pins (GPIO outputs - connected to rows)
# These pins are driven LOW to select a row for scanning
ROW_PINS = (
    board.GP0,   # Row 0
    board.GP1,   # Row 1
    board.GP2,   # Row 2
    board.GP3,   # Row 3
    board.GP4,   # Row 4
    board.GP5,   # Row 5
)

# Column pins (GPIO inputs with internal pull-down)
# These pins are read to detect key presses in the selected row
COL_PINS = (
    board.GP6,   # Col 0
    board.GP7,   # Col 1
    board.GP8,   # Col 2
    board.GP9,   # Col 3
    board.GP10,  # Col 4
    board.GP11,  # Col 5
    board.GP12,  # Col 6
    board.GP13,  # Col 7
)

# Matrix dimensions
MATRIX_ROWS = len(ROW_PINS)
MATRIX_COLS = len(COL_PINS)

# Key debounce time (milliseconds)
DEBOUNCE_TIME = 15

# ============================================================================
# ANALOG INPUT CONFIGURATION (Potentiometers & Encoder)
# ============================================================================

# Slide potentiometer ADC pins (for continuous control)
POT_SLIDER_1 = board.GP26  # ADC0 - Lift (Shadows/Midtones/Highlights)
POT_SLIDER_2 = board.GP27  # ADC1 - Saturation
POT_SLIDER_3 = board.GP28  # ADC2 - Hue

# Rotary encoder ADC pin (optional analog input)
ENC_ANALOG = None  # board.GP29 if using analog encoder

# ADC Configuration
POT_ADC_BITS = 16  # 16-bit ADC resolution (0-65535)
POT_MIN_ADC = 0
POT_MAX_ADC = 65535
POT_DEADZONE = 500  # Ignore changes smaller than this to avoid jitter

# Potentiometer smoothing (0.0-1.0, where 1.0 = no smoothing)
POT_SMOOTHING = 0.7

# ============================================================================
# ROTARY ENCODER CONFIGURATION
# ============================================================================

# Rotary encoder with switch
ENC_CLK = board.GP15    # Clock pin
ENC_DT = board.GP14     # Data pin
ENC_SW = board.GP22     # Switch pin

# Encoder settings
ENC_PPR = 20            # Pulses per revolution (typical: 20, 24, or 30)
ENC_ACCEL = True        # Enable acceleration (faster speed = more steps)
ENC_ACCEL_THRESHOLD = 50  # ms - Time threshold for acceleration
ENC_MAX_ACCEL = 3.0     # Maximum acceleration multiplier

# ============================================================================
# USB CONFIGURATION
# ============================================================================

# Device info
DEVICE_NAME = "Apex MUX"
DEVICE_VERSION = "1.0.0"
VENDOR_ID = 0x2B3C      # Adafruit default
PRODUCT_ID = 0x5710     # CircuitPython HID keyboard

# Keyboard repeat delay and rate (HID standard)
KEY_REPEAT_DELAY = 500  # ms before repeat starts
KEY_REPEAT_RATE = 33    # ms between repeats (~30 Hz)

# ============================================================================
# FEATURE FLAGS & DEBUGGING
# ============================================================================

# Enable debug output to serial console
DEBUG = False

# Enable verbose logging
VERBOSE = DEBUG

# Report button press state changes
REPORT_MATRIX_CHANGES = False

# Report ADC value changes
REPORT_ANALOG_CHANGES = False

# Report encoder changes
REPORT_ENCODER_CHANGES = False

# ============================================================================
# PERFORMANCE TUNING
# ============================================================================

# Main loop scan rate (Hz)
SCAN_RATE = 1000  # 1ms per scan - adjust based on CPU load

# Number of analog samples to average
ANALOG_SAMPLES = 8

# Encoder debounce (ms)
ENCODER_DEBOUNCE = 10

# ============================================================================
# LAYOUT CONFIGURATION
# ============================================================================

# DaVinci Resolve layout mode
# Options: "STANDARD", "FUSION", "FAIRLIGHT", "CUSTOM"
RESOLVE_LAYOUT = "STANDARD"

# Enable profile switching
ENABLE_PROFILES = False
NUM_PROFILES = 4

# Enable RGB LED feedback (if adding LEDs later)
ENABLE_RGB = False
RGB_PIN = None

# ============================================================================
# CALIBRATION & SENSITIVITY
# ============================================================================

# Potentiometer calibration (min/max readings)
# Adjust if potentiometers don't use full range
POT_CAL = {
    "slider_1": {"min": 100, "max": 65400},
    "slider_2": {"min": 100, "max": 65400},
    "slider_3": {"min": 100, "max": 65400},
}

# Mouse wheel sensitivity (steps per potentiometer change)
MOUSE_WHEEL_SENSITIVITY = 5

# Rotary jog sensitivity (frames per encoder step)
ENCODER_JOG_SENSITIVITY = 1

# Analog report threshold (send only if change > this)
ANALOG_THRESHOLD = 500  # ADC units

# ============================================================================
# ENVIRONMENT DETECTION
# ============================================================================

# Auto-detect if running on Pico W (vs other CircuitPython boards)
BOARD_TYPE = "pico_w"  # Set explicitly to ensure compatibility

# Check for Pico W features
HAS_WIRELESS = True
HAS_BLUETOOTH = True

# ============================================================================
# POWER MANAGEMENT
# ============================================================================

# USB suspend timeout (ms, 0 = disabled)
USB_SUSPEND_TIMEOUT = 0

# Reduce CPU speed during idle (saves power)
ENABLE_CPU_THROTTLE = False

# ============================================================================
# CUSTOM SETTINGS (MODIFY AS NEEDED)
# ============================================================================

# Add any custom configuration below:

# Example: Change debounce time
# DEBOUNCE_TIME = 20

# Example: Disable acceleration
# ENC_ACCEL = False

# Example: Enable debug output
# DEBUG = True
# REPORT_MATRIX_CHANGES = True
# REPORT_ANALOG_CHANGES = True
