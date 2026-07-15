import os
from datetime import datetime
import logging

def generate_wallpaper():
    """
    Returns the absolute path to the pre-rendered high-resolution asset
    corresponding to the current hour.
    """
    now = datetime.now()
    hour = now.hour
    
    project_dir = os.path.dirname(os.path.abspath(__file__))
    assets_dir = os.path.join(project_dir, "assets")
    
    # We now have exactly 24 images (00.png to 23.png) covering every hour precisely.
    asset_path = os.path.join(assets_dir, f"{hour:02d}.png")
    
    if not os.path.exists(asset_path):
        raise FileNotFoundError(f"Asset for hour {hour} not found at {asset_path}")
        
    return asset_path
