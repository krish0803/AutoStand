import logging
import time
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class AutoStandScheduler:
    def __init__(self, desk_controller, settings):
        self.desk = desk_controller
        self.settings = settings.get("automation", {})
        
        self.sit_duration = self.settings.get("sit_duration_minutes", 45)
        self.stand_duration = self.settings.get("stand_duration_minutes", 15)
        self.sit_preset = self.settings.get("sit_preset", 1)
        self.stand_preset = self.settings.get("stand_preset", 4)
        
        self.running = False

    def start(self):
        logger.info(f"Starting AutoStand Scheduler.")
        logger.info(f"Cycle: Sit {self.sit_duration}m (Preset {self.sit_preset}) <-> Stand {self.stand_duration}m (Preset {self.stand_preset})")
        
        self.running = True
        try:
            while self.running:
                self._cycle_step("Sit", self.sit_preset, self.sit_duration)
                if not self.running: break
                
                self._cycle_step("Stand", self.stand_preset, self.stand_duration)
        except KeyboardInterrupt:
            logger.info("Scheduler stopped by user.")
        finally:
            self.stop()

    def _cycle_step(self, mode_name, preset, duration_minutes):
        if not self.running: return

        logger.info(f"Switching to {mode_name.upper()} mode (Preset {preset})")
        self.desk.move_to_preset(preset)
        
        target_time = datetime.now() + timedelta(minutes=duration_minutes)
        logger.info(f"Staying in {mode_name} mode until {target_time.strftime('%H:%M:%S')}")

        while datetime.now() < target_time:
            if not self.running: return
            time.sleep(1) # Check every second to allow clean exit
            
    def stop(self):
        self.running = False
        logger.info("Scheduler stopped.")
