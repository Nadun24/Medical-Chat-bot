@echo off
echo ============================================================
echo Medical Chatbot - Environment Fix Script
echo ============================================================
echo.
echo PROBLEM DETECTED:
echo - Your medibot environment uses Python 3.14.3 (too new)
echo - Most packages don't support Python 3.14+ yet
echo - langchain-pinecone requires Python ^<3.14
echo.
echo SOLUTION:
echo - Remove the old medibot environment
echo - Create a new medibot environment with Python 3.11
echo - Install all packages
echo.
pause
echo.

echo [1/4] Removing old medibot environment...
call conda env remove -n medibot -y

if errorlevel 1 (
    echo WARNING: Could not remove environment (it might not exist)
)

echo.
echo [2/4] Creating new medibot environment with Python 3.11...
call conda create -n medibot python=3.11 -y

if errorlevel 1 (
    echo ERROR: Failed to create environment!
    pause
    exit /b 1
)

echo.
echo [3/4] Activating medibot environment...
call conda activate medibot

if errorlevel 1 (
    echo ERROR: Could not activate environment!
    pause
    exit /b 1
)

echo.
echo [4/4] Installing packages from requirements.txt...
pip install -r requirements.txt

if errorlevel 1 (
    echo ERROR: Package installation failed!
    pause
    exit /b 1
)

echo.
echo ============================================================
echo SUCCESS! Environment fixed and packages installed!
echo ============================================================
echo.
echo Running verification...
python verify_setup.py

echo.
echo ============================================================
echo NEXT STEPS:
echo 1. RESTART VS CODE completely (close and reopen)
echo 2. Open research/trials.ipynb
echo 3. Click "Select Kernel" (top-right)
echo 4. Choose: Python 3.11.x ('medibot')
echo 5. Run your code!
echo ============================================================
echo.

pause
