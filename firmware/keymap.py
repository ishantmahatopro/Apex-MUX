"""
Apex MUX Keymap - DaVinci Resolve Control Surface
Maps keyboard matrix positions to DaVinci Resolve functions
"""

import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode
from adafruit_hid.consumer_control_code import ConsumerControlCode
from adafruit_hid.consumer_control import ConsumerControl

# Initialize HID devices
kbd = Keyboard(usb_hid.devices)
mouse = usb_hid.devices[3]  # Mouse device
consumer_control = ConsumerControl(usb_hid.devices)

# ============================================================================
# KEY ACTION TYPES
# ============================================================================

class KeyAction:
    """Base class for key actions"""
    pass

class SimpleKey(KeyAction):
    """Single key press"""
    def __init__(self, keycode):
        self.keycode = keycode
    
    def press(self):
        kbd.press(self.keycode)
    
    def release(self):
        kbd.release(self.keycode)

class ModifierKey(KeyAction):
    """Key with modifiers (Ctrl, Shift, Alt, etc.)"""
    def __init__(self, *keys):
        self.keys = keys  # (modifier1, modifier2, ..., mainkey)
    
    def press(self):
        for key in self.keys:
            kbd.press(key)
    
    def release(self):
        for key in reversed(self.keys):
            kbd.release(key)

class ConsumerKey(KeyAction):
    """Consumer control code (media keys)"""
    def __init__(self, consumer_code):
        self.code = consumer_code
    
    def press(self):
        consumer_control.send(self.code)
    
    def release(self):
        pass  # Consumer keys are momentary

class KeySequence(KeyAction):
    """Multiple keys pressed in sequence"""
    def __init__(self, *keycodes):
        self.keycodes = keycodes
    
    def press(self):
        for keycode in self.keycodes:
            kbd.press(keycode)
            kbd.release(keycode)
    
    def release(self):
        pass

# ============================================================================
# DAVINCI RESOLVE KEYMAP
# Key matrix positions: (row, col) -> Action
# Layout is optimized for DaVinci Resolve 19.x
# ============================================================================

KEYMAP = {
    # ========================================
    # ROW 0 - Main Workspace Buttons
    # ========================================
    (0, 0): SimpleKey(Keycode.E),                # Edit workspace
    (0, 1): SimpleKey(Keycode.C),                # Color workspace
    (0, 2): SimpleKey(Keycode.F),                # Fusion workspace
    (0, 3): SimpleKey(Keycode.A),                # Audio workspace
    (0, 4): SimpleKey(Keycode.D),                # Deliver workspace
    (0, 5): SimpleKey(Keycode.M),                # Media Pool toggle
    (0, 6): SimpleKey(Keycode.I),                # Inspector toggle
    (0, 7): SimpleKey(Keycode.T),                # Timeline toggle
    
    # ========================================
    # ROW 1 - Playback & Transport
    # ========================================
    (1, 0): SimpleKey(Keycode.SPACE),            # Play/Pause
    (1, 1): SimpleKey(Keycode.J),                # Rewind (variable speed)
    (1, 2): SimpleKey(Keycode.L),                # Forward (variable speed)
    (1, 3): SimpleKey(Keycode.K),                # Stop/Pause
    (1, 4): ModifierKey(Keycode.SHIFT, Keycode.HOME),  # Go to beginning
    (1, 5): ModifierKey(Keycode.SHIFT, Keycode.END),   # Go to end
    (1, 6): SimpleKey(Keycode.HOME),             # Previous frame
    (1, 7): SimpleKey(Keycode.END),              # Next frame
    
    # ========================================
    # ROW 2 - Editing Operations
    # ========================================
    (2, 0): ModifierKey(Keycode.CONTROL, Keycode.X),  # Cut
    (2, 1): ModifierKey(Keycode.CONTROL, Keycode.C),  # Copy
    (2, 2): ModifierKey(Keycode.CONTROL, Keycode.V),  # Paste
    (2, 3): ModifierKey(Keycode.CONTROL, Keycode.Z),  # Undo
    (2, 4): ModifierKey(Keycode.CONTROL, Keycode.SHIFT, Keycode.Z),  # Redo
    (2, 5): SimpleKey(Keycode.DELETE),          # Delete
    (2, 6): SimpleKey(Keycode.BACKSPACE),       # Backspace
    (2, 7): ModifierKey(Keycode.CONTROL, Keycode.A),  # Select All
    
    # ========================================
    # ROW 3 - Trimming & Timeline
    # ========================================
    (3, 0): SimpleKey(Keycode.Q),                # Trim start to playhead
    (3, 1): SimpleKey(Keycode.W),                # Trim end to playhead
    (3, 2): SimpleKey(Keycode.LEFT),             # Jump left
    (3, 3): SimpleKey(Keycode.RIGHT),            # Jump right
    (3, 4): SimpleKey(Keycode.UP),               # Previous clip
    (3, 5): SimpleKey(Keycode.DOWN),             # Next clip
    (3, 6): SimpleKey(Keycode.R),                # Mark in/out
    (3, 7): SimpleKey(Keycode.O),                # Clear in/out
    
    # ========================================
    # ROW 4 - Color Grading Tools
    # ========================================
    (4, 0): SimpleKey(Keycode.NUMBER_1),         # Primaries (Lift/Gamma/Gain)
    (4, 1): SimpleKey(Keycode.NUMBER_2),         # Shadows/Midtones/Highlights
    (4, 2): SimpleKey(Keycode.NUMBER_3),         # Log/Linear/Offset
    (4, 3): SimpleKey(Keycode.NUMBER_4),         # Curves
    (4, 4): SimpleKey(Keycode.NUMBER_5),         # Qualifier
    (4, 5): SimpleKey(Keycode.NUMBER_6),         # Gallery
    (4, 6): SimpleKey(Keycode.NUMBER_7),         # Nodes
    (4, 7): SimpleKey(Keycode.NUMBER_8),         # Power Windows
    
    # ========================================
    # ROW 5 - Additional Controls & Shortcuts
    # ========================================
    (5, 0): ModifierKey(Keycode.CONTROL, Keycode.T),  # New adjustment clip
    (5, 1): SimpleKey(Keycode.NUMBER_9),         # ACES Color Space
    (5, 2): SimpleKey(Keycode.NUMBER_0),         # HDR mode
    (5, 3): SimpleKey(Keycode.MINUS),            # Previous OFX
    (5, 4): SimpleKey(Keycode.EQUALS),           # Next OFX
    (5, 5): ConsumerControlCode.MUTE,            # Mute audio
    (5, 6): ConsumerControlCode.VOLUME_DECREMENT,  # Volume down
    (5, 7): ConsumerControlCode.VOLUME_INCREMENT,  # Volume up
}

# ============================================================================
# ANALOG CONTROLS (Potentiometers)
# These are handled separately in analog.py
# ============================================================================

# Slider 1 - Lift/Shadows Control (Mouse wheel emulation)
# Maps analog slider to mouse wheel or Resolve parameter
SLIDER_1_ACTION = "mouse_wheel"  # Options: "mouse_wheel", "cc_value", "key_sequence"
SLIDER_1_MIN_VAL = 0
SLIDER_1_MAX_VAL = 65535
SLIDER_1_CENTER = 32767
SLIDER_1_SENSITIVITY = 5  # Mouse wheel steps per ADC unit change

# Slider 2 - Gamma/Midtones Control
SLIDER_2_ACTION = "mouse_wheel"
SLIDER_2_MIN_VAL = 0
SLIDER_2_MAX_VAL = 65535
SLIDER_2_CENTER = 32767
SLIDER_2_SENSITIVITY = 5

# Slider 3 - Gain/Highlights Control
SLIDER_3_ACTION = "mouse_wheel"
SLIDER_3_MIN_VAL = 0
SLIDER_3_MAX_VAL = 65535
SLIDER_3_CENTER = 32767
SLIDER_3_SENSITIVITY = 5

# ============================================================================
# ROTARY ENCODER ACTIONS
# ============================================================================

# Encoder rotation: Jog control (frames)
ENCODER_CW = "timeline_forward"   # Clockwise = forward
ENCODER_CCW = "timeline_backward" # Counter-clockwise = backward
ENCODER_SENSITIVITY = 1           # Frames per step

# Encoder button press
ENCODER_BUTTON = SimpleKey(Keycode.SPACE)  # Play/Pause on encoder click

# ============================================================================
# PROFILE SWITCHING (Optional)
# Profiles allow switching between different key mappings for different tools
# ============================================================================

# Profile 1: DaVinci Edit Workspace (default)
PROFILE_EDIT = KEYMAP.copy()

# Profile 2: Color Grading Mode
PROFILE_COLOR = {
    # Remap some keys for color grading workflow
    (0, 0): SimpleKey(Keycode.NUMBER_1),        # Primaries
    (0, 1): SimpleKey(Keycode.NUMBER_2),        # SMH (Shadows/Midtones/Highlights)
    (0, 2): SimpleKey(Keycode.NUMBER_3),        # Log/Linear
    (0, 3): SimpleKey(Keycode.NUMBER_4),        # Curves
    (0, 4): SimpleKey(Keycode.NUMBER_5),        # Qualifier
    (0, 5): SimpleKey(Keycode.NUMBER_6),        # Gallery
    (0, 6): SimpleKey(Keycode.NUMBER_7),        # Nodes
    (0, 7): SimpleKey(Keycode.NUMBER_8),        # Power Windows
    # Keep other rows from KEYMAP
    **{k: v for k, v in PROFILE_EDIT.items() if k[0] != 0}
}

# Profile 3: Timeline/Editing Mode
PROFILE_EDIT_FOCUS = {
    (0, 0): SimpleKey(Keycode.LEFT),            # Previous clip
    (0, 1): SimpleKey(Keycode.RIGHT),           # Next clip
    (0, 2): SimpleKey(Keycode.HOME),            # Beginning
    (0, 3): SimpleKey(Keycode.END),             # End
    (0, 4): ModifierKey(Keycode.CONTROL, Keycode.X),  # Cut
    (0, 5): ModifierKey(Keycode.CONTROL, Keycode.C),  # Copy
    (0, 6): ModifierKey(Keycode.CONTROL, Keycode.V),  # Paste
    (0, 7): SimpleKey(Keycode.SPACE),           # Play/Pause
    # Keep other rows
    **{k: v for k, v in PROFILE_EDIT.items() if k[0] != 0}
}

# Profile 4: Custom/User Profile (editable)
PROFILE_CUSTOM = KEYMAP.copy()

# Active profiles list
PROFILES = {
    0: ("Edit", PROFILE_EDIT),
    1: ("Color", PROFILE_COLOR),
    2: ("Timeline", PROFILE_EDIT_FOCUS),
    3: ("Custom", PROFILE_CUSTOM),
}

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_key_action(row, col, profile_id=0):
    """Get the action for a specific matrix position"""
    profile_name, profile_map = PROFILES[profile_id]
    if (row, col) in profile_map:
        return profile_map[(row, col)]
    return None

def press_key(row, col, profile_id=0):
    """Execute key press action"""
    action = get_key_action(row, col, profile_id)
    if action:
        action.press()

def release_key(row, col, profile_id=0):
    """Execute key release action"""
    action = get_key_action(row, col, profile_id)
    if action:
        action.release()

def get_active_profile():
    """Get the currently active profile ID (default: 0)"""
    return 0  # Can be modified to support dynamic profile switching

# ============================================================================
# LEGACY KEY CODE MAPPING (for reference)
# ============================================================================

# Standard alphanumeric keys
KC_A = Keycode.A
KC_B = Keycode.B
KC_C = Keycode.C
KC_D = Keycode.D
KC_E = Keycode.E
KC_F = Keycode.F
KC_G = Keycode.G
KC_H = Keycode.H
KC_I = Keycode.I
KC_J = Keycode.J
KC_K = Keycode.K
KC_L = Keycode.L
KC_M = Keycode.M
KC_N = Keycode.N
KC_O = Keycode.O
KC_P = Keycode.P
KC_Q = Keycode.Q
KC_R = Keycode.R
KC_S = Keycode.S
KC_T = Keycode.T
KC_U = Keycode.U
KC_V = Keycode.V
KC_W = Keycode.W
KC_X = Keycode.X
KC_Y = Keycode.Y
KC_Z = Keycode.Z

# Modifiers
KC_LCTL = Keycode.CONTROL
KC_LSFT = Keycode.SHIFT
KC_LALT = Keycode.ALT
KC_LCMD = Keycode.COMMAND

# Function keys
KC_F1 = Keycode.F1
KC_F2 = Keycode.F2
KC_F3 = Keycode.F3
KC_F4 = Keycode.F4
KC_F5 = Keycode.F5
KC_F6 = Keycode.F6
KC_F7 = Keycode.F7
KC_F8 = Keycode.F8
KC_F9 = Keycode.F9
KC_F10 = Keycode.F10
KC_F11 = Keycode.F11
KC_F12 = Keycode.F12

# Special keys
KC_SPC = Keycode.SPACE
KC_ENT = Keycode.ENTER
KC_DEL = Keycode.DELETE
KC_BSP = Keycode.BACKSPACE
KC_TAB = Keycode.TAB
KC_ESC = Keycode.ESCAPE
