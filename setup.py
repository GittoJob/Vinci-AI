import subprocess
import shutil
import time
print("Press enter to install Vinci AI packages...")
print("vinci ai requires python 3.11 or higher to run")
print("vinci ai requires pip to install packages")
print("vinci ai requires an internet connection to install packages")
print("vinci ai requires ollama to run")
print("vinci ai recommends 4GB of ram or higher to run")
print("vinci ai recommends a GPU to run")

input("Press Enter to continue...")
def python_install():
    python_path = shutil.which("python")
    if python_path is None:
        print("Python is not installed!")
        input("Press Enter to exit...")
        return None
    return python_path
python_path = python_install()
if python_path:
    packages = ["ollama", "duckduckgo-search", "fastapi", "uvicorn"] 
    subprocess.run([
        python_path, "-m", "pip", "install", *packages
    ], check=True)
    print("Packages installed successfully!")
print("\033[5;92msuccess you can now run Client.py \033[0m")
time.sleep(3)
input("Press Enter to start...")
run = subprocess.run([python_path, "Client.py"], check=True)