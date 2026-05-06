@echo off
chcp 65001 >nul
echo ============================================================
echo   CINEMA SYSTEM TEST - Selenium Automation Tool
echo ============================================================
echo.

cd /d "%~dp0"

REM Check Python (try python, py, python3)
set PYTHON=python
%PYTHON% --version >nul 2>&1
if %errorlevel% neq 0 (
    set PYTHON=py
    %PYTHON% --version >nul 2>&1
    if %errorlevel% neq 0 (
        set PYTHON=python3
        %PYTHON% --version >nul 2>&1
        if %errorlevel% neq 0 (
            echo [ERROR] Python is not installed or not in PATH.
            echo Please install Python 3.8+ from https://www.python.org
            pause
            exit /b 1
        )
    )
)

echo Found Python: 
%PYTHON% --version
echo.

REM Install dependencies
echo [1/2] Installing dependencies...
%PYTHON% -m pip install -r requirements.txt -q
if %errorlevel% neq 0 (
    echo [WARNING] pip install had issues, trying to continue...
)

REM Run tests
echo [2/2] Running Selenium tests...
echo.
%PYTHON% run_tests.py

echo.
echo ============================================================
echo   Test complete! Check System_Test_Report.md for results.
echo ============================================================
pause
