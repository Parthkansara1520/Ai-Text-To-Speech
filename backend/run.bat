@echo off
title AI TTS Studio - Backend Server
echo ===================================================
echo             AI TTS Studio - Backend
echo ===================================================
echo.

cd /d "%~dp0"

echo [1/2] Checking Python environment...
python --version
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.10+ from python.org and ensure "Add Python to PATH" is checked.
    pause
    exit /b 1
)

echo.
echo [2/2] Launching AI TTS Studio FastAPI server at http://127.0.0.1:8000 ...
echo Press Ctrl+C at any time to stop the server.
echo.
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
pause
