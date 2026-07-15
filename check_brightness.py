import os
import cv2
import numpy as np

assets_dir = r"d:\PROJECTS\2026\Dynamic_Wallpaper\assets"
for i in range(24):
    img_path = os.path.join(assets_dir, f"{i:02d}.png")
    if os.path.exists(img_path):
        img = cv2.imread(img_path)
        if img is not None:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            avg_brightness = np.mean(gray)
            print(f"{i:02d}.png: brightness = {avg_brightness:.2f}")
        else:
            print(f"{i:02d}.png: Could not read image")
    else:
        print(f"{i:02d}.png: File not found")
