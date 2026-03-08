"""
Build скрипт для мобільного розгортання (Buildozer)
Конвертує Python додаток в APK для Android
"""

import subprocess
import sys
import os


def build_apk(debug=True):
    """
    Збирає APK файл для мобільного розгортання.
    
    Args:
        debug (bool): Булдити у debug режимі
    """
    cmd = ["buildozer", "android", "debug" if debug else "release"]
    
    try:
        print("🔨 Starting Android APK build...")
        result = subprocess.run(cmd, cwd=os.getcwd())
        
        if result.returncode == 0:
            print("✅ APK build completed successfully!")
            print("📦 APK file location: ./bin/")
        else:
            print("❌ APK build failed!")
            sys.exit(1)
    except FileNotFoundError:
        print("⚠️  Buildozer not found. Install it with: pip install buildozer")
        sys.exit(1)


def build_debug():
    """Збирає debug версію."""
    build_apk(debug=True)


def build_release():
    """Збирає release версію."""
    build_apk(debug=False)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "release":
        build_release()
    else:
        build_debug()
