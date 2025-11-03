"""
Build script to create Windows executable for Cute Password Manager
"""
import os
import shutil
import subprocess
import sys
from PIL import Image

def convert_png_to_ico():
    """Convert hkbaby.png to ico format."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    png_path = os.path.join(script_dir, "hkbaby.png")
    ico_path = os.path.join(script_dir, "app_icon.ico")
    
    if os.path.exists(png_path):
        try:
            img = Image.open(png_path)
            # Resize to icon size
            img = img.resize((256, 256), Image.Resampling.LANCZOS)
            # Convert to RGB if it has alpha channel
            if img.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', img.size, (255, 255, 255))
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            img.save(ico_path, 'ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
            print(f"✅ Icon created: {ico_path}")
            return ico_path
        except Exception as e:
            print(f"⚠️  Could not convert PNG to ICO: {e}")
            return None
    return None

def build_exe():
    """Build the executable using PyInstaller."""
    
    # Get the directory where this script is
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Convert PNG to ICO
    ico_path = convert_png_to_ico()
    
    # PyInstaller command
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--name=CutePasswordManager",
        "--onefile",
        "--windowed",
    ]
    
    # Add icon if created
    if ico_path and os.path.exists(ico_path):
        cmd.append(f"--icon={ico_path}")
    
    cmd.extend([
        "--add-data", f"{script_dir}/hk.png:.",
        "--add-data", f"{script_dir}/hkbaby.png:.",
        "--add-data", f"{script_dir}/encryption.key:.",
        "--add-data", f"{script_dir}/passwords.db:.",
        "--collect-all", "PyQt6",
        "--hidden-import=PyQt6",
        "--clean",
        os.path.join(script_dir, "password_manager.py")
    ])
    
    print("Building executable...")
    print(" ".join(cmd))
    
    result = subprocess.run(cmd, cwd=script_dir)
    
    if result.returncode == 0:
        print("\n✅ Build successful!")
        print(f"\nExecutable created at:")
        print(f"{os.path.join(script_dir, 'dist', 'CutePasswordManager.exe')}")
        print(f"\nYou can now:")
        print(f"1. Pin it to your taskbar")
        print(f"2. Create a shortcut on your desktop")
        print(f"3. Run it directly")
    else:
        print("\n❌ Build failed!")
        sys.exit(1)

if __name__ == "__main__":
    build_exe()
