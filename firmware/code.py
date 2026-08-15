"""
Apex MUX Firmware Main Loop
DaVinci Resolve Speed Editor Control Surface
CircuitPython implementation
"""

import time
import usb_hid
import board

# Import custom modules
from config import (
    DEVICE_NAME, DEVICE_VERSION, DEBUG, VERBOSE,
    REPORT_MATRIX_CHANGES, REPORT_ANALOG_CHANGES,
    SCAN_RATE, ANALOG_THRESHOLD, MOUSE_WHEEL_SENSITIVITY,
    ENCODER_JOG_SENSITIVITY
)

from matrix import init_matrix, get_matrix, KeyboardMatrix
from analog import init_analog, get_analog, AnalogController
from keymap import (
    press_key, release_key, get_active_profile,
    ENCODER_BUTTON, SLIDER_1_SENSITIVITY, SLIDER_2_SENSITIVITY,
    SLIDER_3_SENSITIVITY
)

# Initialize HID devices
kbd = usb_hid.devices[0]  # Keyboard
mouse = usb_hid.devices[1]  # Mouse
consumer = usb_hid.devices[2]  # Consumer control

# Initialize firmware components
matrix = None
analog = None

def init_firmware():
    """Initialize all firmware components"""
    global matrix, analog
    
    print(f"[Init] {DEVICE_NAME} v{DEVICE_VERSION}")
    print(f"[Init] CircuitPython on Raspberry Pi Pico W")
    print()
    
    # Initialize keyboard matrix
    print("[Init] Initializing keyboard matrix...")
    matrix = init_matrix()
    if DEBUG:
        print(f"      Matrix: {matrix.num_rows}x{matrix.num_cols}")
    
    # Initialize analog inputs
    print("[Init] Initializing analog inputs...")
    analog = init_analog()
    if DEBUG:
        print("      Potentiometers: 3x Slide")
        print("      Encoder: Rotary with click")
    
    print()
    print("[Init] Firmware ready!")
    print("="*50)
    print()

def handle_key_press(row, col):
    """Handle a key press event"""
    profile = get_active_profile()
    press_key(row, col, profile)
    
    if REPORT_MATRIX_CHANGES:
        print(f"[Key] Press ({row}, {col})")

def handle_key_release(row, col):
    """Handle a key release event"""
    profile = get_active_profile()
    release_key(row, col, profile)
    
    if REPORT_MATRIX_CHANGES:
        print(f"[Key] Release ({row}, {col})")

def handle_slider_change(slider_index, value):
    """Handle slider movement"""
    # Send mouse wheel events based on change
    # Positive values = scroll up, negative = scroll down
    
    slider = analog.sliders[slider_index]
    prev_val = slider.prev_report
    delta = value - prev_val
    
    if abs(delta) > POT_DEADZONE:
        # Calculate wheel delta
        if slider_index == 0:
            sensitivity = SLIDER_1_SENSITIVITY
        elif slider_index == 1:
            sensitivity = SLIDER_2_SENSITIVITY
        else:
            sensitivity = SLIDER_3_SENSITIVITY
        
        wheel_delta = delta // (65535 // (100 * sensitivity))
        
        if wheel_delta != 0:
            # Send mouse wheel event
            mouse_data = bytearray(3)
            mouse_data[0] = 0  # Button state
            mouse_data[1] = 0  # X movement
            mouse_data[2] = wheel_delta  # Wheel (Y)
            # Note: Actual mouse wheel reporting requires proper HID descriptor
            
            if REPORT_ANALOG_CHANGES:
                print(f"[Analog] Slider {slider_index+1}: {value} (delta: {wheel_delta})")
        
        analog.update_slider_report(slider_index)

def handle_encoder_rotation(direction):
    """Handle rotary encoder rotation"""
    # Send keyboard input for jog control
    if direction > 0:
        # Forward - typically 'L' key in DaVinci
        from adafruit_hid.keycode import Keycode
        kbd.press(Keycode.L)
        kbd.release(Keycode.L)
        if REPORT_ANALOG_CHANGES:
            print("[Encoder] Forward")
    elif direction < 0:
        # Backward - typically 'J' key in DaVinci
        from adafruit_hid.keycode import Keycode
        kbd.press(Keycode.J)
        kbd.release(Keycode.J)
        if REPORT_ANALOG_CHANGES:
            print("[Encoder] Backward")

def handle_encoder_button(pressed):
    """Handle encoder button press/release"""
    if pressed:
        if REPORT_ANALOG_CHANGES:
            print("[Encoder] Button pressed")
        # Execute encoder button action (typically play/pause)
        ENCODER_BUTTON.press()
    else:
        if REPORT_ANALOG_CHANGES:
            print("[Encoder] Button released")
        ENCODER_BUTTON.release()

def main_loop():
    """Main firmware loop"""
    scan_interval = 1.0 / SCAN_RATE  # Convert Hz to seconds
    last_scan_time = time.monotonic()
    loop_count = 0
    
    try:
        while True:
            current_time = time.monotonic()
            
            # Update matrix and analog at specified rate
            if current_time - last_scan_time >= scan_interval:
                # Scan keyboard matrix
                matrix.update()
                
                # Check for key changes
                for row, col, is_pressed in matrix.get_changes():
                    if is_pressed:
                        handle_key_press(row, col)
                    else:
                        handle_key_release(row, col)
                
                matrix.update_previous_state()
                
                # Update analog inputs
                analog.update()
                
                # Check slider changes
                for i in range(3):
                    value = analog.sliders[i].smoothed_value
                    if analog.slider_changed(i):
                        handle_slider_change(i, value)
                
                # Check encoder
                enc_rotation = analog.encoder.update()
                if enc_rotation != 0:
                    handle_encoder_rotation(enc_rotation)
                
                # Check encoder button
                if analog.encoder_button_changed():
                    handle_encoder_button(analog.encoder.is_pressed())
                
                last_scan_time = current_time
                loop_count += 1
            
            # Print status every 5 seconds
            if loop_count % (SCAN_RATE * 5) == 0 and DEBUG:
                print(f"[Loop] Scans: {loop_count}, Active keys: {len(matrix.get_pressed_keys())}")
            
            # Small delay to prevent CPU from maxing out
            time.sleep(0.001)
    
    except KeyboardInterrupt:
        print("\n[Main] Interrupted by user")
        shutdown_firmware()
    except Exception as e:
        print(f"\n[Error] {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        shutdown_firmware()

def shutdown_firmware():
    """Clean up and shutdown"""
    print("[Shutdown] Cleaning up...")
    
    if matrix:
        matrix.reset()
    
    if analog:
        analog.deinit()
    
    print("[Shutdown] Goodbye!")

if __name__ == "__main__":
    # Initialize firmware
    init_firmware()
    
    # Run main loop
    print("Starting main loop...\n")
    main_loop()
