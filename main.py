import argparse
import logging
import sys
import time

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

from src.gpio_manager import GPIOManager
from src.desk_controller import DeskController
from src.scheduler import AutoStandScheduler

def main():
    parser = argparse.ArgumentParser(description="AutoStand: Automated King Smith Desk Controller")
    parser.add_argument('--start', action='store_true', help='Start the sit/stand automation cycle')
    parser.add_argument('--preset', type=int, choices=[1, 2, 3, 4], help='Move to specific preset immediately')
    parser.add_argument('--up', action='store_true', help='Trigger UP button')
    parser.add_argument('--down', action='store_true', help='Trigger DOWN button')
    parser.add_argument('--mock', action='store_true', help='Force Mock Mode (overrides settings.json)')
    
    args = parser.parse_args()

    # Initialize System
    gpio_manager = GPIOManager()
    
    # Override mock mode if flag provided
    if args.mock:
        gpio_manager.mock_mode = True
        logger.info("Forced Mock Mode enabled via CLI")

    desk = DeskController(gpio_manager)

    try:
        if args.start:
            scheduler = AutoStandScheduler(desk, gpio_manager.settings)
            scheduler.start()
        elif args.preset:
            desk.move_to_preset(args.preset)
        elif args.up:
            desk.move_up()
        elif args.down:
            desk.move_down()
        else:
            parser.print_help()
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        desk.cleanup()

if __name__ == "__main__":
    main()
