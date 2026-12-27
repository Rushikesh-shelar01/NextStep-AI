import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
APP_FILE = PROJECT_DIR / "app" / "app.py"

if not APP_FILE.exists():
    raise FileNotFoundError(f"Application not found: {APP_FILE}")

subprocess.run(
    [sys.executable, "-m", "streamlit", "run", str(APP_FILE)],
    cwd=PROJECT_DIR,
    check=True
)
