#!/usr/bin/env python3


import os
import platform
import subprocess

def empty_recycle_bin():
    system = platform.system()
    print(f"Detected System: {system}")
    
    try:
        if system == "Windows":
            # Uses winshell or powershell to empty bin
            # Requires: pip install winshell
            import winshell
            winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=True)
        elif system == "Linux":
            # Common Linux trash path (freedesktop.org spec) recycle bin path
            os.system("rm -rf ~/.local/share/Trash/*")
        elif system == "Darwin":  # macOS
            os.system("rm -rf ~/.Trash/*")
        
        print("Recycle bin emptied successfully! ✅")
    except Exception as e:
        print(f"Failed to empty bin: {e} ❌")

if __name__ == "__main__":
    empty_recycle_bin()
