@echo off
REM Flask Project Manager - Setup Script (Windows)
REM This script sets up the Python virtual environment and installs dependencies

setlocal enabledelayedexpansion

echo ================================
echo Flask Project Manager Setup
echo ================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or later from https://www.python.org/
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✓ Found Python %PYTHON_VERSION%
echo.

REM Check if .venv exists
if exist .venv (
    echo Virtual environment (.venv) already exists
    echo Removing old environment...
    rmdir /s /q .venv
)

REM Create virtual environment
echo Creating virtual environment...
python -m venv .venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)
echo ✓ Virtual environment created
echo.

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo ✓ Virtual environment activated
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip setuptools wheel >nul 2>&1
echo ✓ pip upgraded
echo.

REM Install requirements
echo Installing dependencies from requirements.txt...
if exist requirements.txt (
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
    echo ✓ Dependencies installed
) else (
    echo ERROR: requirements.txt not found
    pause
    exit /b 1
)
echo.

REM Verify installation
echo Verifying installation...
python -c "import flask; print(f'✓ Flask installed')"
python -c "import flask_sqlalchemy; print('✓ Flask-SQLAlchemy installed')"
python -c "import pytest; print('✓ pytest installed')"
python -c "import requests; print('✓ requests installed')"
echo.

echo ================================
echo Setup Complete!
echo ================================
echo.
echo Next steps:
echo 1. Activate the virtual environment:
echo    .\.venv\Scripts\activate.bat
echo.
echo 2. Set the database URL (PowerShell):
echo    $env:DATABASE_URL = "sqlite:///project_manager.db"
echo    Or (Command Prompt):
echo    set DATABASE_URL=sqlite:///project_manager.db
echo.
echo 3. Run the application:
echo    flask --app app run --debug
echo.
echo 4. In another terminal, run the tests:
echo    .\.venv\Scripts\activate.bat
echo    pytest test_app.py -v
echo.
pause
