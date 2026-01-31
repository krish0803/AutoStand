import time
import json
import logging

logger = logging.getLogger(__name__)

class GPIOManager:
    def __init__(self, settings_path="config/settings.json"):
        with open(settings_path, 'r') as f:
            self.settings = json.load(f)
        
        self.mock_mode = self.settings.get("mock_mode", False)
        self.pins = self.settings.get("pins", {})
        self.press_delay = self.settings.get("button_press_duration_ms", 200) / 1000.0

        if not self.mock_mode:
            try:
                import RPi.GPIO as GPIO
                self.GPIO = GPIO
                self._setup_gpio()
            except ImportError:
                logger.error("RPi.GPIO not found. Falling back to Mock Mode.")
                self.mock_mode = True
        
        if self.mock_mode:
            logger.info("GPIO Manager started in MOCK MODE")

    def _setup_gpio(self):
        """Initialize physical GPIO pins."""
        self.GPIO.setmode(self.GPIO.BCM)
        self.GPIO.setwarnings(False)
        for pin_name, pin_number in self.pins.items():
            self.GPIO.setup(pin_number, self.GPIO.OUT)
            self.GPIO.output(pin_number, self.GPIO.HIGH) # Assuming Active LOW relays often used, but defaulting to High/Off
            # NOTE: If relays are active LOW, High is OFF. If active HIGH, Low is OFF. 
            # Safest generic start is usually Input or specific knowledge. 
            # Let's assume Active LOW relays (common for Arduino/Pi kits), so HIGH is OFF.
            # Adjust logical polarity based on specific hardware.
            logger.debug(f"Configured Pin {pin_number} ({pin_name}) as OUTPUT")

    def trigger_pin(self, pin_name):
        """Simulate a button press on the configured pin."""
        pin_number = self.pins.get(pin_name)
        if not pin_number:
            logger.error(f"Pin mapping not found for: {pin_name}")
            return

        if self.mock_mode:
            logger.info(f"[MOCK] Triggering {pin_name} (Pin {pin_number}) for {self.press_delay}s")
            time.sleep(self.press_delay) # Simulate the time taken
        else:
            logger.info(f"Triggering {pin_name} (Pin {pin_number})")
            # Simulating button press: Active State -> Wait -> Inactive State
            # Assuming Active LOW relay: Low = Click, High = Release
            self.GPIO.output(pin_number, self.GPIO.LOW)
            time.sleep(self.press_delay)
            self.GPIO.output(pin_number, self.GPIO.HIGH)
            time.sleep(self.press_delay)
            self.GPIO.output(pin_number, self.GPIO.HIGH)

    def cleanup(self):
        if not self.mock_mode:
            self.GPIO.cleanup()
            logger.info("GPIO Cleanup complete")
