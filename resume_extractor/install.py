import os
import sys
import subprocess

def after_install():
    
    app_path = os.path.dirname(os.path.abspath(__file__))
    requirements_file = os.path.abspath(os.path.join(app_path, "..", "requirements.txt"))

    if os.path.exists(requirements_file):
        
        python_exec = sys.executable
        try:
            subprocess.check_call([python_exec, "-m", "pip", "install", "--upgrade", "pip"])
            subprocess.check_call([python_exec, "-m", "pip", "install", "-r", requirements_file])
        except subprocess.CalledProcessError as e:
            print(f"Failed to install dependencies: {e}")
            raise
