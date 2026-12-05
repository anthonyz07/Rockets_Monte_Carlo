from pathlib import Path
import platform

def get_cwd():
    return Path.cwd()

def get_system(mac, windows):
    system = platform.system()

    #Darwin is the operating system macOS runs on
    if system == "Darwin":
        return mac
    return windows
