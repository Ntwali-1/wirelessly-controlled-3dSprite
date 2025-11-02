"""
JoystickController Module - Handles gamepad/joystick input
Uses pygame for joystick support
"""

import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="pygame")

import pygame


class JoystickController:
    """
    Handles real-time input from a gamepad or joystick.
    """

    def __init__(self):
        """Initialize the joystick controller."""
        # Initialize pygame joystick module
        pygame.init()
        pygame.joystick.init()

        self.joystick = None
        self.connected = False
        self.deadzone = 0.15  # Ignore small movements below this threshold

        # Input state
        self.left_stick_x = 0.0
        self.left_stick_y = 0.0
        self.right_stick_x = 0.0
        self.right_stick_y = 0.0
        self.buttons = {}

        # Try to connect to the first available joystick
        self._connect_joystick()

    def _connect_joystick(self):
        """Attempt to connect to the first available joystick."""
        joystick_count = pygame.joystick.get_count()

        if joystick_count > 0:
            self.joystick = pygame.joystick.Joystick(0)
            self.joystick.init()
            self.connected = True

            print(f"Joystick connected: {self.joystick.get_name()}")
            print(f"  Axes: {self.joystick.get_numaxes()}")
            print(f"  Buttons: {self.joystick.get_numbuttons()}")
            print(f"  Hats: {self.joystick.get_numhats()}")
        else:
            print("No joystick detected")
            self.connected = False

    def update(self):
        """
        Update joystick state by processing pygame events.
        Call this regularly in your main loop.
        """
        # Process all pygame events
        pygame.event.pump()

        if not self.connected:
            # Try to reconnect if joystick was disconnected
            if pygame.joystick.get_count() > 0:
                self._connect_joystick()
            return

        # Read analog stick values
        try:
            # Left stick (typically axes 0 and 1)
            self.left_stick_x = self._apply_deadzone(self.joystick.get_axis(0))
            self.left_stick_y = self._apply_deadzone(self.joystick.get_axis(1))

            # Right stick (typically axes 2 and 3)
            if self.joystick.get_numaxes() > 2:
                self.right_stick_x = self._apply_deadzone(self.joystick.get_axis(2))
                self.right_stick_y = self._apply_deadzone(self.joystick.get_axis(3))

            # Read all buttons
            for i in range(self.joystick.get_numbuttons()):
                self.buttons[i] = self.joystick.get_button(i)

        except pygame.error as e:
            print(f"Joystick error: {e}")
            self.connected = False

    def _apply_deadzone(self, value):
        """
        Apply deadzone to axis value to eliminate drift.

        Args:
            value: Raw axis value (-1.0 to 1.0)

        Returns:
            Adjusted value with deadzone applied
        """
        if abs(value) < self.deadzone:
            return 0.0

        # Rescale values outside deadzone to full range
        if value > 0:
            return (value - self.deadzone) / (1.0 - self.deadzone)
        else:
            return (value + self.deadzone) / (1.0 - self.deadzone)

    def get_throttle(self):
        """
        Get throttle value (forward/backward).
        Uses left stick Y-axis (inverted, so forward is positive).

        Returns:
            Float from -1.0 (backward) to 1.0 (forward)
        """
        return -self.left_stick_y  # Invert Y axis

    def get_steering(self):
        """
        Get steering value (left/right).
        Uses left stick X-axis.

        Returns:
            Float from -1.0 (left) to 1.0 (right)
        """
        return self.left_stick_x

    def is_button_pressed(self, button_id):
        """
        Check if a specific button is pressed.

        Args:
            button_id: Button index to check

        Returns:
            True if button is pressed, False otherwise
        """
        return self.buttons.get(button_id, False)

    def get_brake_value(self):
        """
        Get brake value from buttons or triggers.
        Common configurations:
        - Button 1 (B/Circle): Brake
        - Right trigger (axis 5): Analog brake

        Returns:
            Float from 0.0 to 1.0
        """
        # Check if brake button is pressed (button 1)
        if self.is_button_pressed(1):
            return 1.0

        # Check right trigger if available (some controllers use axis 5)
        if self.joystick and self.joystick.get_numaxes() > 5:
            trigger_value = self.joystick.get_axis(5)
            # Triggers typically range from -1 to 1, normalize to 0 to 1
            return (trigger_value + 1.0) / 2.0

        return 0.0

    def is_connected(self):
        """Check if joystick is connected."""
        return self.connected

    def get_button_count(self):
        """Get the number of buttons on the joystick."""
        if self.joystick:
            return self.joystick.get_numbuttons()
        return 0

    def get_axis_count(self):
        """Get the number of axes on the joystick."""
        if self.joystick:
            return self.joystick.get_numaxes()
        return 0

    def print_state(self):
        """Print current joystick state (for debugging)."""
        if not self.connected:
            print("Joystick not connected")
            return

        print(f"\n--- Joystick State ---")
        print(f"Left Stick: X={self.left_stick_x:.2f}, Y={self.left_stick_y:.2f}")
        print(f"Right Stick: X={self.right_stick_x:.2f}, Y={self.right_stick_y:.2f}")
        print(f"Throttle: {self.get_throttle():.2f}")
        print(f"Steering: {self.get_steering():.2f}")
        print(f"Brake: {self.get_brake_value():.2f}")

        pressed_buttons = [i for i, pressed in self.buttons.items() if pressed]
        if pressed_buttons:
            print(f"Buttons pressed: {pressed_buttons}")

    def disconnect(self):
        """Disconnect and cleanup joystick."""
        if self.joystick:
            self.joystick.quit()
            self.connected = False
            print("Joystick disconnected")


# Mapping common gamepad buttons (may vary by controller)
class GamepadButtons:
    """Common button mappings for standard gamepads."""
    A = 0  # Xbox: A, PlayStation: X
    B = 1  # Xbox: B, PlayStation: Circle
    X = 2  # Xbox: X, PlayStation: Square
    Y = 3  # Xbox: Y, PlayStation: Triangle
    LB = 4  # Left bumper
    RB = 5  # Right bumper
    BACK = 6  # Back/Select
    START = 7  # Start
    L_STICK = 8  # Left stick click
    R_STICK = 9  # Right stick click