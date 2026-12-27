@echo off
setlocal
cd /d "%~dp0"
echo ================================================
echo FundLens - Setup and Launch
echo ================================================
where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Install Python 3.11 or newer and enable Add Python to PATH.
  pause
  exit /b 1
)
python --version
if not exist ".venv\Scripts\python.exe" (
  echo Creating virtual environment...
  python -m venv .venv
  if errorlevel 1 (
    echo Failed to create virtual environment.
    pause
    exit /b 1
  )
)
echo Installing dashboard and analysis dependencies...
echo Jupyter is optional and is not installed for dashboard startup.
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 (
  echo Could not upgrade pip. Continuing with current pip...
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
  echo Dependency installation failed. Check your internet connection and Python version.
  pause
  exit /b 1
)
echo Starting FundLens dashboard...
".venv\Scripts\python.exe" -m streamlit run streamlit_app.py
if errorlevel 1 (
  echo Dashboard exited with an error. Review the message above.
  pause
  exit /b 1
)
endlocal
