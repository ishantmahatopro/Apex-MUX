"""
Apex MUX Analog Input Handler
Reads potentiometers and rotary encoder
"""

import time
import analogio
import digitalio
import board
from config import (
    POT_SLIDER_1, POT_SLIDER_2, POT_SLIDER_3,
    POT_ADC_BITS, POT_MIN_ADC, POT_MAX_ADC,
    POT_DEADZONE, POT_SMOOTHING,
    ENC_CLK, ENC_DT, ENC_SW,
    ENC_PPR, ENC_ACCEL, ENC_ACCEL_THRESHOLD,
    DEBUG, REPORT_ANALOG_CHANGES, REPORT_ENCODER_CHANGES,
    ANALOG_SAMPLES, ENCODER_DEBOUNCE
)

class AnalogInput:
    """Reads and processes analog potentiometer input with smoothing"""
    
    def __init__(self, pin, name, deadzone=POT_DEADZONE, smoothing=POT_SMOOTHING):
        """
        Initialize analog input
        
        Args:
            pin: AnalogIn pin for ADC reading
            name: Name for debugging
            deadzone: Minimum change to trigger update
            smoothing: Smoothing factor (0.0-1.0, 1.0 = no smoothing)
        """
        self.pin = analogio.AnalogIn(pin)
        self.name = name
        self.deadzone = deadzone
        self.smoothing = smoothing
        
        self.raw_value = 0
        self.smoothed_value = 0
        self.prev_report = 0
        self.read_count = 0
        
        if DEBUG:
            print(f"[Analog] Initialized {name} on {pin}")
    
    def read(self):
        """
        Read current analog value with smoothing
        Returns the smoothed ADC value (0-65535)
        """
        self.read_count += 1
        
        # Take multiple samples and average them
        total = 0
        for _ in range(ANALOG_SAMPLES):
            total += self.pin.value
        self.raw_value = total // ANALOG_SAMPLES
        
        # Apply exponential smoothing
        # smoothed_value = (1 - alpha) * prev + alpha * current
        alpha = 1.0 - self.smoothing  # Convert smoothing factor to alpha
        self.smoothed_value = int(
            (1.0 - alpha) * self.smoothed_value + alpha * self.raw_value
        )
        
        return self.smoothed_value
    
    def has_changed(self, threshold=None):
        """Check if value has changed more than deadzone/threshold"""
        if threshold is None:
            threshold = self.deadzone
        
        delta = abs(self.smoothed_value - self.prev_report)
        return delta > threshold
    
    def update_report(self):
        """Mark current value as reported"""
        self.prev_report = self.smoothed_value
    
    def get_normalized(self, min_val=0, max_val=100):
        """
        Get normalized value in range [min_val, max_val]
        Default: 0-100 (percentage)
        """
        # Map from ADC range to desired range
        normalized = int(
            min_val + (self.smoothed_value - POT_MIN_ADC) * 
            (max_val - min_val) / (POT_MAX_ADC - POT_MIN_ADC)
        )
        return max(min_val, min(max_val, normalized))  # Clamp to range
    
    def deinit(self):
        """Clean up analog input"""
        self.pin.deinit()


class RotaryEncoder:
    """Reads rotary encoder with debouncing and acceleration"""
    
    def __init__(self, clk_pin, dt_pin, sw_pin=None, ppr=ENC_PPR):
        """
        Initialize rotary encoder
        
        Args:
            clk_pin: Clock/Phase A pin
            dt_pin: Data/Phase B pin
            sw_pin: Switch pin (optional)
            ppr: Pulses per revolution
        """
        self.clk_pin = digitalio.DigitalInOut(clk_pin)
        self.clk_pin.direction = digitalio.Direction.INPUT
        self.clk_pin.pull = digitalio.Pull.UP
        
        self.dt_pin = digitalio.DigitalInOut(dt_pin)
        self.dt_pin.direction = digitalio.Direction.INPUT
        self.dt_pin.pull = digitalio.Pull.UP
        
        # Optional switch pin
        self.sw_pin = None
        if sw_pin:
            self.sw_pin = digitalio.DigitalInOut(sw_pin)
            self.sw_pin.direction = digitalio.Direction.INPUT
            self.sw_pin.pull = digitalio.Pull.UP
        
        self.ppr = ppr
        self.position = 0
        self.prev_clk = 1
        self.prev_dt = 1
        
        self.rotation_count = 0  # For acceleration
        self.last_rotation_time = 0
        
        if DEBUG:
            print(f"[Encoder] Initialized {ppr} PPR encoder")
    
    def update(self):
        """
        Update encoder state and detect rotation
        Returns: rotation_delta (-1, 0, or 1)
        """
        current_clk = self.clk_pin.value
        current_dt = self.dt_pin.value
        
        # Detect falling edge on CLK
        if not current_clk and self.prev_clk:
            # Check DT to determine direction
            if not current_dt:  # Clockwise
                self.position += 1
                direction = 1
            else:  # Counter-clockwise
                self.position -= 1
                direction = -1
            
            # Track rotation for acceleration
            current_time = time.monotonic()
            time_delta = current_time - self.last_rotation_time
            self.last_rotation_time = current_time
            
            # Reset rotation count if too much time has passed
            if time_delta > ENC_ACCEL_THRESHOLD / 1000.0:
                self.rotation_count = 0
            else:
                self.rotation_count += 1
            
            if REPORT_ENCODER_CHANGES and DEBUG:
                print(f"[Encoder] Position: {self.position}, Dir: {'+1' if direction > 0 else '-1'}")
            
            self.prev_clk = current_clk
            self.prev_dt = current_dt
            return direction
        
        self.prev_clk = current_clk
        self.prev_dt = current_dt
        return 0
    
    def get_acceleration(self):
        """Get acceleration multiplier based on rotation speed"""
        if not ENC_ACCEL:
            return 1.0
        
        # Acceleration: more rotations = higher multiplier
        accel = min(1.0 + (self.rotation_count * 0.2), ENC_ACCEL_THRESHOLD)
        return accel
    
    def get_position(self):
        """Get absolute encoder position"""
        return self.position
    
    def set_position(self, value):
        """Set encoder position"""
        self.position = value
    
    def is_pressed(self):
        """Check if encoder button is pressed"""
        if self.sw_pin:
            return not self.sw_pin.value  # Active LOW
        return False
    
    def deinit(self):
        """Clean up encoder"""
        self.clk_pin.deinit()
        self.dt_pin.deinit()
        if self.sw_pin:
            self.sw_pin.deinit()


class AnalogController:
    """
    Manages all analog inputs (potentiometers and encoder)
    """
    
    def __init__(self):
        """Initialize all analog inputs"""
        self.sliders = []
        self.encoder = None
        
        # Initialize potentiometer sliders
        self.slider_1 = AnalogInput(POT_SLIDER_1, "Slider 1 (Lift)")
        self.slider_2 = AnalogInput(POT_SLIDER_2, "Slider 2 (Gamma)")
        self.slider_3 = AnalogInput(POT_SLIDER_3, "Slider 3 (Gain)")
        
        self.sliders = [self.slider_1, self.slider_2, self.slider_3]
        
        # Initialize rotary encoder
        self.encoder = RotaryEncoder(ENC_CLK, ENC_DT, ENC_SW)
        
        # Previous encoder button state
        self.prev_encoder_pressed = False
        
        if DEBUG:
            print("[Analog] Analog controller initialized")
    
    def update(self):
        """Update all analog inputs"""
        # Update potentiometers
        for slider in self.sliders:
            slider.read()
        
        # Update encoder
        self.encoder.update()
    
    def get_slider_value(self, index):
        """Get normalized slider value (0-100)"""
        if 0 <= index < len(self.sliders):
            return self.sliders[index].get_normalized(0, 100)
        return 0
    
    def get_slider_raw(self, index):
        """Get raw ADC value of slider"""
        if 0 <= index < len(self.sliders):
            return self.sliders[index].smoothed_value
        return 0
    
    def slider_changed(self, index):
        """Check if slider has changed"""
        if 0 <= index < len(self.sliders):
            return self.sliders[index].has_changed()
        return False
    
    def update_slider_report(self, index):
        """Mark slider value as reported"""
        if 0 <= index < len(self.sliders):
            self.sliders[index].update_report()
    
    def get_encoder_rotation(self):
        """Get encoder rotation since last update (-1, 0, or 1)"""
        # Note: update() must be called first
        return 0  # Return is handled in update()
    
    def get_encoder_position(self):
        """Get encoder position"""
        return self.encoder.get_position()
    
    def encoder_pressed(self):
        """Check if encoder button is pressed"""
        return self.encoder.is_pressed()
    
    def encoder_button_changed(self):
        """Check if encoder button state changed"""
        current = self.encoder.is_pressed()
        changed = current != self.prev_encoder_pressed
        self.prev_encoder_pressed = current
        return changed
    
    def print_status(self):
        """Print current analog status for debugging"""
        print("\n[Analog] Status:")
        for i, slider in enumerate(self.sliders):
            print(f"  Slider {i+1}: {slider.smoothed_value} (normalized: {slider.get_normalized()}%)")
        print(f"  Encoder: Position={self.encoder.position}, Pressed={self.encoder.is_pressed()}")
    
    def deinit(self):
        """Clean up all analog inputs"""
        for slider in self.sliders:
            slider.deinit()
        self.encoder.deinit()


# Global analog controller instance
analog_controller = None

def init_analog():
    """Initialize the global analog controller"""
    global analog_controller
    analog_controller = AnalogController()
    return analog_controller

def get_analog():
    """Get the global analog controller"""
    global analog_controller
    if analog_controller is None:
        analog_controller = init_analog()
    return analog_controller
