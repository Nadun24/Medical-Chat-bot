@echo off
echo ============================================================
echo Fixing Git Tracking - Removing Sensitive Files
echo ============================================================
echo.

cd /d "%~dp0"

echo [1] Removing .env from git tracking...
git rm --cached .env 2>nul
if %errorlevel% equ 0 (
    echo     [OK] .env removed from tracking
) else (
    echo     [INFO] .env not tracked or already removed
)
echo.

echo [2] Removing virtual environment from tracking...
git rm --cached -r venv-medibot/ 2>nul
if %errorlevel% equ 0 (
    echo     [OK] venv-medibot removed from tracking
) else (
    echo     [INFO] venv-medibot not tracked
)
echo.

echo [3] Removing __pycache__ from tracking...
git rm --cached -r __pycache__/ 2>nul
git rm --cached -r src/__pycache__/ 2>nul
if %errorlevel% equ 0 (
    echo     [OK] __pycache__ removed from tracking
) else (
    echo     [INFO] __pycache__ not tracked
)
echo.

echo [4] Removing data folder from tracking...
git rm --cached -r data/ 2>nul
if %errorlevel% equ 0 (
    echo     [OK] data folder removed from tracking
) else (
    echo     [INFO] data folder not tracked
)
echo.

echo [5] Removing research folder from tracking...
git rm --cached -r research/ 2>nul
if %errorlevel% equ 0 (
    echo     [OK] research folder removed from tracking
) else (
    echo     [INFO] research folder not tracked
)
echo.

echo [6] Removing .egg-info from tracking...
git rm --cached -r *.egg-info/ 2>nul
if %errorlevel% equ 0 (
    echo     [OK] .egg-info removed from tracking
) else (
    echo     [INFO] .egg-info not tracked
)
echo.

echo ============================================================
echo Cleanup Complete!
echo ============================================================
echo.

echo [7] Checking git status...
echo.
git status
echo.

echo ============================================================
echo Next Steps:
echo ============================================================
echo 1. Review the changes above
echo 2. Commit the changes: git commit -m "Remove sensitive files from tracking"
echo 3. Push to GitHub: git push origin main
echo.
echo Your .env and other sensitive files are now protected!
echo ============================================================

pause
