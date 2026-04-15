@echo off
echo ============================================================
echo Medical Chatbot - Package Installation Script
echo ============================================================
echo.

echo Activating medibot conda environment...
call conda activate medibot

if errorlevel 1 (
    echo ERROR: Could not activate medibot environment!
    echo Please make sure conda is initialized.
    echo Run: conda init
    pause
    exit /b 1
)

echo.
echo Current environment:
call conda info --envs | findstr "*"

echo.
echo Installing packages from requirements.txt...
echo.

pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Package installation failed!
    pause
    exit /b 1
)

echo.
echo ============================================================
echo Installation Complete!
echo ============================================================
echo.
echo Running verification script...
echo.

python verify_setup.py

echo.
echo ============================================================
echo Next Steps:
echo 1. Restart VS Code completely (close and reopen)
echo 2. Open research/trials.ipynb
echo 3. Click "Select Kernel" (top-right) and choose 'medibot'
echo 4. Run your notebook cells
echo ============================================================
echo.

pause
