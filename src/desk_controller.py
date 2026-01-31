import logging
import time

logger = logging.getLogger(__name__)

class DeskController:
    def __init__(self, gpio_manager):
        self.gpio = gpio_manager

    def move_to_preset(self, preset_number):
        """Triggers the memory button for preset 1, 2, 3, or 4."""
        pin_name = f"preset_{preset_number}"
        logger.info(f"Command: Move to Preset {preset_number}")
        self.gpio.trigger_pin(pin_name)

    def move_up(self):
        """Triggers the UP button."""
        if "up" not in self.gpio.pins:
            logger.warning("Move UP command ignored: 'up' pin not configured.")
            return
        logger.info("Command: Move UP")
        self.gpio.trigger_pin("up")

    def move_down(self):
        """Triggers the DOWN button."""
        if "down" not in self.gpio.pins:
            logger.warning("Move DOWN command ignored: 'down' pin not configured.")
            return
        logger.info("Command: Move DOWN")
        self.gpio.trigger_pin("down")

    def cleanup(self):
        self.gpio.cleanup()
