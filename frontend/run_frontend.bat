@echo off
title AI TTS Studio - React Vite Frontend
cls
echo =====================================================================
echo                AI TTS STUDIO - REACT FRONTEND (VITE)
echo =====================================================================
echo.
cd /d "%~dp0"

node -v >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js is not installed or not in PATH!
    echo To run the React TypeScript development server:
    echo 1. Download and install Node.js (LTS) from https://nodejs.org/
    echo 2. Re-run this script: run_frontend.bat
    echo.
    echo Note: You can also use the application immediately via the FastAPI
    echo backend at http://127.0.0.1:8000 without installing Node.js.
    echo.
    pause
    exit /b 1
)

echo [1/2] Installing npm packages...
call npm install

echo.
echo [2/2] Starting Vite Dev Server on http://localhost:5173 ...
call npm run dev
pause
