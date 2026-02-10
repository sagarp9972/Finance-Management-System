@echo off
REM Finance Management System - Quick Start Script (Windows)

echo =================================================
echo Finance Management System - Quick Start
echo =================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python is not installed!
    echo Please install Python 3.7 or higher from https://python.org
    pause
    exit /b 1
)

echo. Python is installed
python --version
echo.

REM Check if pip is installed
pip --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: pip is not installed!
    pause
    exit /b 1
)

echo. pip is installed
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo. Dependencies installed successfully
echo.

REM Create database directory
if not exist "database" mkdir database
echo. Database directory created
echo.

REM Run the application
echo =================================================
echo Starting Finance Management System...
echo =================================================
echo.
echo The application will be available at:
echo http://127.0.0.1:5000
echo.
echo Press Ctrl+C to stop the server
echo.
echo =================================================
echo.

python app.py
pause