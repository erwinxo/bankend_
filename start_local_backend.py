import os
import subprocess
import sys

# main.py loads local settings from .env at startup.
try:
    subprocess.run([
        sys.executable, "-m", "uvicorn", 
        "main:app", 
        "--reload", 
        "--host", "0.0.0.0", 
        "--port", "8000"
    ])
except KeyboardInterrupt:
    print("\n👋 Backend stopped by user")
except Exception as e:
    print(f"❌ Error starting backend: {e}") 