@echo off
REM Accessibility Testing Platform Startup Script
REM Simple batch file to start the platform

echo ================================================================
echo    Accessibility Testing Platform
echo    WCAG 2.2 Compliance Checker with AI Agent
echo ================================================================
echo.

REM Change to script directory
cd /d "%~dp0"

REM Check if Python startup script exists
if not exist "start_accessibility_agent.py" (
    echo ERROR: start_accessibility_agent.py not found
    echo Please run this script from the project root directory
    pause
    exit /b 1
)

REM Try to find Python executable
set PYTHON_EXE=python

REM Check for virtual environment first
if exist "..\\.venv\\Scripts\\python.exe" (
    set PYTHON_EXE="..\.venv\Scripts\python.exe"
    echo Using virtual environment Python: %PYTHON_EXE%
) else (
    echo Using system Python: %PYTHON_EXE%
)

echo.
echo Starting Accessibility Testing Platform...
echo.

REM Run the Python startup script
%PYTHON_EXE% start_accessibility_agent.py

REM Check exit code
if %ERRORLEVEL% neq 0 (
    echo.
    echo ERROR: Platform failed to start properly
    echo Exit code: %ERRORLEVEL%
    pause
)

echo.
echo Platform has been shut down.
pause