"""Run the optional NAV-fetch utility using the active Python environment."""
from pathlib import Path
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent

def main():
    script = BASE_DIR / "scripts" / "live_nav_fetch.py"
    print("=" * 60)
    print("FundLens — Optional NAV Data Refresh")
    print("=" * 60)
    if not script.exists():
        raise FileNotFoundError(f"NAV fetch script not found: {script}")
    result = subprocess.run([sys.executable, str(script)], cwd=BASE_DIR, check=False)
    if result.returncode:
        raise SystemExit(result.returncode)
    print("Finished. The bundled SQLite database is not rebuilt automatically; review/import new data separately.")

if __name__ == "__main__":
    main()
