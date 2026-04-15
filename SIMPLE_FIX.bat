@echo off
echo ============================================================
echo Medical Chatbot - SIMPLE FIX (Using venv instead of conda)
echo ============================================================
echo.
echo This will create a Python virtual environment without conda
echo to avoid the SSL errors.
echo.
pause

cd /d "%~dp0"

echo.
echo [1/4] Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python 3.11 from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo.
echo [2/4] Creating virtual environment...
python -m venv venv-medibot

if errorlevel 1 (
    echo ERROR: Failed to create virtual environment!
    pause
    exit /b 1
)

echo.
echo [3/4] Activating virtual environment...
call venv-medibot\Scripts\activate.bat

echo.
echo [4/4] Installing packages...
python -m pip install --upgrade pip
pip install -r requirements.txt

if errorlevel 1 (
    echo ERROR: Package installation failed!
    pause
    exit /b 1
)

echo.
echo ============================================================
echo SUCCESS! Virtual environment created and packages installed!
echo ============================================================
echo.
echo Running verification...
python verify_setup.py

echo.
echo ============================================================
echo IMPORTANT - VS Code Setup:
echo 1. Open VS Code
echo 2. Press Ctrl+Shift+P
echo 3. Type: Python: Select Interpreter
echo 4. Choose: .\venv-medibot\Scripts\python.exe
echo 5. Restart VS Code
echo 6. Open research/trials.ipynb
echo 7. Select the venv-medibot kernel
echo ============================================================
echo.

pause
