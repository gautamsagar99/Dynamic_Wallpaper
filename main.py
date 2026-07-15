import time
import os
import logging
from datetime import datetime
import schedule
from wallpaper_generator import generate_wallpaper
from wallpaper_setter import set_wallpaper

# Setup logging
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wallpaper.log")
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def update_wallpaper_job():
    """Job to select and set the wallpaper."""
    try:
        logging.info("Starting wallpaper update...")
        
        # Get path for current hour
        asset_path = generate_wallpaper()
        logging.info(f"Selected asset: {asset_path}")
        
        # Set wallpaper using Windows native scaling (Fill)
        set_wallpaper(asset_path, style="Fill")
        logging.info("Wallpaper set successfully.")
        
    except Exception as e:
        logging.error(f"Error during wallpaper update: {e}", exc_info=True)

if __name__ == "__main__":
    logging.info("Dynamic Wallpaper Service Started.")
    
    # Run once immediately
    update_wallpaper_job()
    
    # Schedule every 5 minutes
    schedule.every(5).minutes.do(update_wallpaper_job)
    
    logging.info("Scheduler loop started (updating every 5 minutes).")
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        logging.info("Service stopped by user.")
    except Exception as e:
        logging.error(f"Service crashed: {e}", exc_info=True)
