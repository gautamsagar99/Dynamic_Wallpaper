# Dynamic "Living" Desktop Wallpaper

A fully automated, zero-maintenance background service that dynamically updates your Windows desktop wallpaper based on the exact time of day. It provides a highly realistic and immersive 24-hour cycle by using beautifully mapped equidistant frames extracted from an 8K static-camera YouTube timelapse. 

## 🛠️ Features

* **Perfect 24-Hour Sync**: The 24 frames smoothly correspond to exactly 24 hours of the day (Midnight is perfectly dark, noon is the brightest).
* **High-Resolution Quality**: Native "Fill" style implemented programmatically to adapt seamlessly to your display scaling without cropping artifacts.
* **Invisible Operation**: Runs completely silently in the background with zero visible terminal windows or system tray icons.
* **Auto-Startup Ready**: Easy setup command creates a startup shortcut so your living desktop is always ready when you boot your PC.
* **Extensible Architecture**: Comes bundled with a YouTube Extractor tool to scrape your own new 8K landscapes directly into the framework!

## 📦 Installation & Setup

1. **Prerequisites**: Ensure you have Python installed.
2. **Setup Virtual Environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

## 🚀 Usage

### 1. The Set and Forget Method (Recommended)
To make the Dynamic Wallpaper automatically start exactly when you turn on your PC without ever showing you a terminal:
1. Double-click or run `setup_startup.py`.
2. This creates a safe shortcut in your Windows Startup folder pointing to the silent runner (`run_background.vbs`).
3. You're done. Your wallpaper will dynamically cycle forever.

### 2. Manual Background Execution
If you just want to run it invisibly right now (without making it run on startup):
- Double-click `run_background.vbs`.

### 3. Debugging / Foreground Execution
To run the script in a visible terminal to monitor output logs directly:
- Double-click `run_foreground.bat` or run `python main.py` directly from your environment.

## 📁 Project Structure

* `main.py`: The entry point that schedules the automatic 5-minute background time checks.
* `wallpaper_generator.py`: Contains the logic to accurately map the system's current time to the precise asset frame.
* `wallpaper_setter.py`: Makes direct OS-level calls to elegantly set the generated image to your desktop background.
* `assets/`: The home for your curated `00.png` through `23.png` wallpaper images.
* `youtube_extractor/`: A standalone tool (run `extract.py`) to download and splice an equidistant 24-frame cycle from any YouTube timelapse link.

## 📝 Logs
You can safely check `wallpaper.log` at any time to verify execution status or view error traces.
