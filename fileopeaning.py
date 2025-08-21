import os
import platform
import subprocess

def open_file_manager_at(path):
    if platform.system() == "Windows":
        os.startfile(path)
    elif platform.system() == "Darwin":  # macOS
        subprocess.run(["open", path])
    else:  # Linux
        subprocess.run(["xdg-open", path])

open_file_manager_at(".")  # Opens current directory
