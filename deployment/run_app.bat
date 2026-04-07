@echo off
REM Security Threat Detection System - Windows Startup Script

cls
echo.
echo ╔════════════════════════════════════════════════╗
echo ║  Security Threat Detection System              ║
echo ║  Web Application Launcher                      ║
echo ╚════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python and add it to your PATH
    pause
    exit /b 1
)

REM Navigate to project directory
cd /d "%~dp0"

REM Check if app.py exists
if not exist "app.py" (
    echo ERROR: app.py not found in current directory
    pause
    exit /b 1
)

REM Check if virtual environment exists, create if not
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install/upgrade requirements
echo Installing dependencies...
python -m pip install -r requirements.txt --upgrade -q

REM Run the application
echo.
echo ╔════════════════════════════════════════════════╗
echo ║  Starting Web Application...                   ║
echo ║                                                ║
echo ║  Open your browser and go to:                 ║
echo ║  http://localhost:5000                        ║
echo ║                                                ║
echo ║  Press Ctrl+C to stop the server              ║
echo ╚════════════════════════════════════════════════╝
echo.

python app.py

REM Deactivate virtual environment on exit
deactivate

pause
