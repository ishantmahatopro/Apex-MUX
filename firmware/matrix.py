"""
Apex MUX Keyboard Matrix Scanner
Handles row/column scanning and debouncing for mechanical switches
"""

import time
import digitalio
import board
from adafruit_debouncer import Debouncer

from config import (
    ROW_PINS, COL_PINS, MATRIX_ROWS, MATRIX_COLS,
    DEBOUNCE_TIME, DEBUG, REPORT_MATRIX_CHANGES
)

class KeyboardMatrix:
    """
    Scans a keyboard matrix of mechanical switches
    Supports up to 43 switches in a 6x8 configuration
    """
    
    def __init__(self, row_pins=ROW_PINS, col_pins=COL_PINS):
        """
        Initialize keyboard matrix with given GPIO pins
        
        Args:
            row_pins: Tuple of GPIO pins for rows (outputs, pulled LOW when active)
            col_pins: Tuple of GPIO pins for columns (inputs, pulled LOW when key pressed)
        """
        self.row_pins = row_pins
        self.col_pins = col_pins
        self.num_rows = len(row_pins)
        self.num_cols = len(col_pins)
        
        # Initialize row pins as outputs
        self.rows = []
        for pin in self.row_pins:
            row_pin = digitalio.DigitalInOut(pin)
            row_pin.direction = digitalio.Direction.OUTPUT
            row_pin.value = True  # Set HIGH (not scanning)
            self.rows.append(row_pin)
        
        # Initialize column pins as inputs with pull-down
        self.cols = []
        for pin in self.col_pins:
            col_pin = digitalio.DigitalInOut(pin)
            col_pin.direction = digitalio.Direction.INPUT
            col_pin.pull = digitalio.Pull.DOWN
            self.cols.append(col_pin)
        
        # Create debouncer for each switch
        self.debouncers = [
            [Debouncer(lambda r=r, c=c: self._get_raw_state(r, c), 
                      interval=DEBOUNCE_TIME / 1000.0) 
             for c in range(self.num_cols)]
            for r in range(self.num_rows)
        ]
        
        # Track key state: (row, col) -> bool (pressed/released)
        self.key_states = {}
        
        # Track previous state for change detection
        self.prev_states = {}
        
        # Statistics
        self.scan_count = 0
        self.debounce_events = 0
        
        if DEBUG:
            print(f"[Matrix] Initialized {self.num_rows}x{self.num_cols} matrix")
            print(f"[Matrix] Debounce time: {DEBOUNCE_TIME}ms")
    
    def _get_raw_state(self, row, col):
        """
        Get raw state of a single switch (before debouncing)
        Returns True if switch is pressed (pin pulled LOW)
        """
        # Select row by pulling LOW
        self.rows[row].value = False
        
        # Small delay to allow signal to settle
        time.sleep(0.0001)  # 0.1ms
        
        # Read column pin state
        state = self.cols[col].value
        
        # Deselect row by pulling HIGH
        self.rows[row].value = True
        
        return not state  # Invert because pins are pulled LOW when pressed
    
    def update(self):
        """
        Scan the matrix and update all debouncer states
        Should be called regularly (e.g., every 1ms)
        """
        self.scan_count += 1
        
        # Update all debouncers
        for row in range(self.num_rows):
            for col in range(self.num_cols):
                debouncer = self.debouncers[row][col]
                debouncer.update()
                
                # Get debounced state
                state = debouncer.value
                
                # Track changes
                key_id = (row, col)
                if key_id not in self.key_states:
                    self.key_states[key_id] = False
                    self.prev_states[key_id] = False
                
                self.key_states[key_id] = state
    
    def get_key_state(self, row, col):
        """
        Get the debounced state of a specific key
        Returns True if pressed, False if released
        """
        key_id = (row, col)
        return self.key_states.get(key_id, False)
    
    def get_pressed_keys(self):
        """
        Get list of all currently pressed keys as (row, col) tuples
        """
        return [(r, c) for (r, c), state in self.key_states.items() if state]
    
    def get_released_keys(self):
        """
        Get list of all currently released keys as (row, col) tuples
        """
        return [(r, c) for (r, c), state in self.key_states.items() if not state]
    
    def has_changed(self, row, col):
        """
        Check if a specific key's state has changed since last check
        """
        key_id = (row, col)
        current = self.key_states.get(key_id, False)
        previous = self.prev_states.get(key_id, False)
        return current != previous
    
    def get_changes(self):
        """
        Get list of keys that changed state since last check
        Returns: (row, col, is_pressed) tuples
        """
        changes = []
        for key_id, current_state in self.key_states.items():
            prev_state = self.prev_states.get(key_id, False)
            if current_state != prev_state:
                row, col = key_id
                changes.append((row, col, current_state))
        return changes
    
    def update_previous_state(self):
        """
        Update the previous state tracking after processing changes
        Should be called after get_changes() to mark changes as handled
        """
        for key_id, current_state in self.key_states.items():
            self.prev_states[key_id] = current_state
    
    def print_matrix_state(self):
        """
        Print current matrix state as a grid for debugging
        """
        print("\n[Matrix] Current state:")
        print("  ", end="")
        for col in range(self.num_cols):
            print(f" C{col}", end="")
        print()
        
        for row in range(self.num_rows):
            print(f"R{row}", end="")
            for col in range(self.num_cols):
                state = "█" if self.get_key_state(row, col) else "·"
                print(f"  {state}", end="")
            print()
    
    def print_statistics(self):
        """
        Print scanning statistics
        """
        if DEBUG:
            print(f"\n[Matrix] Statistics:")
            print(f"  Scans: {self.scan_count}")
            print(f"  Keys configured: {self.num_rows * self.num_cols}")
            print(f"  Active keys: {len(self.get_pressed_keys())}")
            print(f"  Debounce interval: {DEBOUNCE_TIME}ms")
    
    def reset(self):
        """
        Reset the matrix scanner (clear all states)
        """
        self.key_states.clear()
        self.prev_states.clear()
        self.scan_count = 0
        if DEBUG:
            print("[Matrix] Reset")

# Global matrix instance
matrix = None

def init_matrix():
    """Initialize the global keyboard matrix instance"""
    global matrix
    matrix = KeyboardMatrix()
    return matrix

def get_matrix():
    """Get the global keyboard matrix instance"""
    global matrix
    if matrix is None:
        matrix = init_matrix()
    return matrix
