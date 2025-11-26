@echo off
REM Flask Project Manager - Test Runner Script (Windows)
REM This script runs all tests with pytest

setlocal enabledelayedexpansion

echo ================================
echo Flask Project Manager - Test Suite
echo ================================
echo.

REM Check if virtual environment is activated, if not activate it
if "!VIRTUAL_ENV!"=="" (
    echo Virtual environment not activated
    echo Activating .venv...
    call .venv\Scripts\activate.bat
)

REM Check if pytest is available
pytest --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pytest is not installed
    echo Run: pip install -r requirements.txt
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('pytest --version 2^>^&1') do set PYTEST_VERSION=%%i
echo ✓ pytest %PYTEST_VERSION% found
echo.

REM Run tests
echo Running tests...
echo ================================
echo.

pytest test_app.py -v --tb=short --color=yes

set TEST_STATUS=%ERRORLEVEL%
echo.
echo ================================

if %TEST_STATUS% equ 0 (
    echo ✓ All tests passed!
    echo ================================
    pause
    exit /b 0
) else (
    echo ✗ Some tests failed
    echo ================================
    pause
    exit /b 1
)
