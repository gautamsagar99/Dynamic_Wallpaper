import os
import sys

def add_to_startup():
    """Adds the dynamic wallpaper script to the Windows startup folder."""
    # Get the path to the current project
    project_dir = os.path.dirname(os.path.abspath(__file__))
    vbs_path = os.path.join(project_dir, "run_background.vbs")
    
    if not os.path.exists(vbs_path):
        print(f"Error: {vbs_path} does not exist.")
        return

    # Get the startup folder
    startup_dir = os.path.join(os.environ["APPDATA"], r"Microsoft\Windows\Start Menu\Programs\Startup")
    
    # Path for the startup script
    startup_script_path = os.path.join(startup_dir, "DynamicWallpaper.vbs")
    
    # We will create a small VBS in the startup folder that calls our main run_background.vbs
    # This prevents path issues
    vbs_content = f"""
Set objShell = CreateObject("WScript.Shell")
objShell.Run "{vbs_path}", 0, False
"""
    
    try:
        with open(startup_script_path, "w") as f:
            f.write(vbs_content.strip())
        print(f"Successfully added to startup:\n{startup_script_path}")
    except Exception as e:
        print(f"Failed to add to startup: {e}")

if __name__ == "__main__":
    add_to_startup()
    print("You can run 'run_background.vbs' directly if you don't want to wait for a restart.")
