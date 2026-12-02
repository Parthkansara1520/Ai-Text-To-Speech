@echo off
title AI TTS Studio - Launcher
cls
echo =====================================================================
echo                       AI TTS STUDIO
echo       Premium Neural Text-to-Speech Studio for Windows
echo =====================================================================
echo.
echo [1/3] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not found in your PATH!
    echo Please download and install Python 3.10+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)
python --version

echo.
echo [2/3] Installing lightweight backend dependencies...
pip install -r backend\requirements.txt
if %errorlevel% neq 0 (
    echo [WARNING] Some dependencies failed to install. Continuing with built-in engines...
)

echo.
echo [3/3] Starting AI TTS Studio Backend Server...
echo The web application will be accessible at: http://127.0.0.1:8000
echo.
echo Press Ctrl+C in this window at any time to stop the server.
echo =====================================================================
echo.

start http://127.0.0.1:8000
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
pause
