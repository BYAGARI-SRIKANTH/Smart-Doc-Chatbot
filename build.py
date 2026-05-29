#!/usr/bin/env python3
"""
Build script for Smart Doc Chatbot
Creates standalone executables for multiple platforms
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run a command and return success status"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Command failed: {cmd}")
            print(f"Error: {result.stderr}")
            return False
        return True
    except Exception as e:
        print(f"Exception running command: {e}")
        return False

def build_windows():
    """Build for Windows"""
    print("Building for Windows...")

    # PyInstaller command for Streamlit app
    cmd = [
        "pyinstaller",
        "--onefile",  # Single executable file
        "--windowed",  # No console window
        "--name=SmartDocChatbot",
        "--add-data=utils;utils",  # Include utils folder
        "--hidden-import=streamlit",
        "--hidden-import=langchain",
        "--hidden-import=chromadb",
        "--hidden-import=sentence_transformers",
        "--hidden-import=google.generativeai",
        "--hidden-import=PyPDF2",
        "--hidden-import=dotenv",
        "--hidden-import=sklearn",  # For sentence-transformers
        "--hidden-import=torch",  # For transformers
        "--hidden-import=transformers",
        "--hidden-import=huggingface_hub",
        "--hidden-import=tiktoken",  # May be needed
        "app.py"
    ]

    if run_command(" ".join(cmd)):
        print("✅ Windows build completed successfully!")
        print("Executable created: dist/SmartDocChatbot.exe")
        return True
    else:
        print("❌ Windows build failed!")
        return False

def build_macos():
    """Build for macOS"""
    print("Building for macOS...")

    cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name=SmartDocChatbot",
        "--add-data=utils:utils",  # macOS uses : separator
        "--hidden-import=streamlit",
        "--hidden-import=langchain",
        "--hidden-import=chromadb",
        "--hidden-import=sentence_transformers",
        "--hidden-import=google.generativeai",
        "--hidden-import=PyPDF2",
        "--hidden-import=dotenv",
        "--hidden-import=sklearn",
        "--hidden-import=torch",
        "--hidden-import=transformers",
        "--hidden-import=huggingface_hub",
        "app.py"
    ]

    if run_command(" ".join(cmd)):
        print("✅ macOS build completed successfully!")
        print("Executable created: dist/SmartDocChatbot")
        return True
    else:
        print("❌ macOS build failed!")
        return False

def build_linux():
    """Build for Linux"""
    print("Building for Linux...")

    cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name=SmartDocChatbot",
        "--add-data=utils:utils",  # Linux uses : separator
        "--hidden-import=streamlit",
        "--hidden-import=langchain",
        "--hidden-import=chromadb",
        "--hidden-import=sentence_transformers",
        "--hidden-import=google.generativeai",
        "--hidden-import=PyPDF2",
        "--hidden-import=dotenv",
        "--hidden-import=sklearn",
        "--hidden-import=torch",
        "--hidden-import=transformers",
        "--hidden-import=huggingface_hub",
        "app.py"
    ]

    if run_command(" ".join(cmd)):
        print("✅ Linux build completed successfully!")
        print("Executable created: dist/SmartDocChatbot")
        return True
    else:
        print("❌ Linux build failed!")
        return False

def main():
    """Main build function"""
    print("🚀 Smart Doc Chatbot Builder")
    print("=" * 40)

    # Check if we're in the right directory
    if not Path("app.py").exists():
        print("❌ Error: app.py not found. Please run this script from the project root.")
        sys.exit(1)

    # Detect current platform
    current_platform = platform.system().lower()

    if current_platform == "windows":
        success = build_windows()
    elif current_platform == "darwin":
        success = build_macos()
    elif current_platform == "linux":
        success = build_linux()
    else:
        print(f"❌ Unsupported platform: {current_platform}")
        sys.exit(1)

    if success:
        print("\n🎉 Build completed successfully!")
        print("\nTo build for other platforms, use GitHub Actions or run on the target platform.")
        print("See the README for cross-platform build instructions.")
    else:
        print("\n❌ Build failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()