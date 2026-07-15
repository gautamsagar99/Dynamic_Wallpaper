import ctypes
import os
import winreg

SPI_SETDESKWALLPAPER = 20
SPIF_UPDATEINIFILE = 1
SPIF_SENDWININICHANGE = 2

def set_wallpaper(image_path: str, style: str = "Center"):
    """
    Sets the desktop wallpaper and configures the native Windows scaling style.
    Styles: "Center", "Fill", "Fit", "Stretch", "Tile", "Span"
    """
    if not os.path.isabs(image_path):
        image_path = os.path.abspath(image_path)
        
    # Registry mapping
    style_map = {
        "Center": ("0", "0"),
        "Tile": ("0", "1"),
        "Stretch": ("2", "0"),
        "Fit": ("6", "0"),
        "Fill": ("10", "0"),
        "Span": ("22", "0")
    }
    
    wp_style, wp_tile = style_map.get(style, ("0", "0"))
    
    # Update registry
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Desktop", 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, "WallpaperStyle", 0, winreg.REG_SZ, wp_style)
        winreg.SetValueEx(key, "TileWallpaper", 0, winreg.REG_SZ, wp_tile)
        winreg.CloseKey(key)
    except Exception as e:
        print(f"Warning: Failed to set registry keys for wallpaper style: {e}")
        
    # Update wallpaper
    result = ctypes.windll.user32.SystemParametersInfoW(
        SPI_SETDESKWALLPAPER, 0, image_path, SPIF_UPDATEINIFILE | SPIF_SENDWININICHANGE
    )
    
    if not result:
        raise Exception(f"Failed to set wallpaper. ctypes returned {result}")
