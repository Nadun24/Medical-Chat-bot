@echo off
echo ============================================================
echo Medical Chatbot - Starting Application
echo ============================================================
echo.

cd /d "%~dp0"

:: Use the venv Python directly
echo [1] Using virtual environment Python...
echo.

:: Check if venv exists
if not exist "venv-medibot\Scripts\python.exe" (
    echo [ERROR] Virtual environment not found!
    echo Please make sure venv-medibot folder exists.
    pause
    exit /b 1
)

echo [OK] Virtual environment found
echo.

:: Start Flask application
echo [2] Starting Flask server...
echo.
echo ============================================================
echo Opening browser at: http://127.0.0.1:5000
echo Press Ctrl+C to stop the server
echo ============================================================
echo.

:: Wait a moment then open browser
timeout /t 3 /nobreak >nul
start "" http://127.0.0.1:5000

:: Run the Flask app with venv Python
"venv-medibot\Scripts\python.exe" app.py

pause
