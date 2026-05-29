#!/usr/bin/env python3
"""
Simplified build script for Smart Doc Chatbot
Creates standalone executables with optimized settings
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run a command and return success status"""
    try:
        print(f"Running: {cmd}")
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=False, text=True)
        return result.returncode == 0
    except Exception as e:
        print(f"Exception: {e}")
        return False

def build_executable():
    """Build executable with optimized settings"""
    print("Building executable...")

    # Clean previous builds
    if Path("build").exists():
        import shutil
        shutil.rmtree("build")
    if Path("dist").exists():
        import shutil
        shutil.rmtree("dist")

    # PyInstaller command with optimized settings
    cmd = [
        "pyinstaller",
        "--onefile",  # Single executable file
        "--windowed",  # No console window
        "--name=SmartDocChatbot",
        "--add-data=utils;utils",  # Include utils folder
        "--hidden-import=streamlit",
        "--hidden-import=streamlit.runtime.scriptrunner",
        "--hidden-import=langchain",
        "--hidden-import=langchain_community",
        "--hidden-import=chromadb",
        "--hidden-import=sentence_transformers",
        "--hidden-import=google.generativeai",
        "--hidden-import=PyPDF2",
        "--hidden-import=dotenv",
        "--hidden-import=sklearn",
        "--hidden-import=torch",
        "--hidden-import=transformers",
        "--hidden-import=huggingface_hub",
        "--exclude-module=matplotlib",  # Exclude unused modules
        "--exclude-module=plotly",
        "--exclude-module=pandas",
        "--clean",  # Clean cache
        "app.py"
    ]

    separator = ";" if platform.system() == "Windows" else ":"
    cmd[4] = f"--add-data=utils{separator}utils"

    return run_command(" ".join(cmd))

def main():
    """Main build function"""
    print("🚀 Smart Doc Chatbot Builder")
    print("=" * 40)

    if not Path("app.py").exists():
        print("❌ Error: app.py not found")
        sys.exit(1)

    if build_executable():
        executable_name = "SmartDocChatbot.exe" if platform.system() == "Windows" else "SmartDocChatbot"
        executable_path = Path("dist") / executable_name

        if executable_path.exists():
            size = executable_path.stat().st_size / (1024 * 1024)  # Size in MB
            print("✅ Build completed successfully!")
            print(f"📁 Executable: {executable_path}")
            print(f"📏 Size: {size:.1f} MB")
            print("\n📋 Deployment Instructions:")
            print("1. Copy the executable and .env file to the target machine")
            print("2. Make sure the target machine has internet connection (for first run)")
            print("3. Double-click the executable to run")
        else:
            print("❌ Build failed - executable not found")
            sys.exit(1)
    else:
        print("❌ Build failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()