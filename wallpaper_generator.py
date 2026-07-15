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
    
    # Custom mapping to stretch daylight hours for summer time,
    # ensuring 4 PM is sunny and sunset is around 8 PM.
    HOUR_MAP = {
        0: 22, 1: 23, 2: 0, 3: 1, 4: 3, 5: 5,
        6: 6,         # Sunrise
        7: 7, 8: 8, 9: 9, 10: 10, 11: 11, 12: 12,
        13: 13,       # Peak
        14: 13,       # Extended Peak
        15: 14,       # Sunny Afternoon
        16: 14,       # 4 PM - Sunny
        17: 15,       # Late Afternoon
        18: 16,       # Evening
        19: 17,       # Dusk
        20: 18,       # Sunset
        21: 19,       # Night
        22: 20, 23: 21
    }
    
    mapped_hour = HOUR_MAP.get(hour, hour)
    
    project_dir = os.path.dirname(os.path.abspath(__file__))
    assets_dir = os.path.join(project_dir, "assets")
    
    asset_path = os.path.join(assets_dir, f"{mapped_hour:02d}.png")
    
    if not os.path.exists(asset_path):
        raise FileNotFoundError(f"Asset for hour {hour} (mapped to {mapped_hour}) not found at {asset_path}")
        
    return asset_path
