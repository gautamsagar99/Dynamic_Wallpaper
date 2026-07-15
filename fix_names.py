import os

assets_dir = r"d:\PROJECTS\2026\Dynamic_Wallpaper\assets"
offset = 3

# Rename all to temp first to avoid collisions
for i in range(24):
    old_path = os.path.join(assets_dir, f"{i:02d}.png")
    temp_path = os.path.join(assets_dir, f"temp_{i:02d}.png")
    if os.path.exists(old_path):
        os.rename(old_path, temp_path)

# Rename temp to new offset name
for i in range(24):
    temp_path = os.path.join(assets_dir, f"temp_{i:02d}.png")
    new_idx = (i + offset) % 24
    new_path = os.path.join(assets_dir, f"{new_idx:02d}.png")
    if os.path.exists(temp_path):
        os.rename(temp_path, new_path)
        print(f"Renamed {i:02d}.png to {new_idx:02d}.png")
