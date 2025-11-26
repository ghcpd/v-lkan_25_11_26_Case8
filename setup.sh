#!/bin/bash

# Flask Project Manager - Setup Script
# This script sets up the Python virtual environment and installs dependencies

set -e  # Exit on error

echo "================================"
echo "Flask Project Manager Setup"
echo "================================"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8 or later"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Found Python $PYTHON_VERSION"
echo ""

# Check if .venv exists
if [ -d ".venv" ]; then
    echo "Virtual environment (.venv) already exists"
    echo "Removing old environment..."
    rm -rf .venv
fi

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv .venv
echo "✓ Virtual environment created"
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip setuptools wheel > /dev/null 2>&1
echo "✓ pip upgraded"
echo ""

# Install requirements
echo "Installing dependencies from requirements.txt..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    echo "✓ Dependencies installed"
else
    echo "ERROR: requirements.txt not found"
    exit 1
fi
echo ""

# Verify installation
echo "Verifying installation..."
python3 -c "import flask; print(f'✓ Flask {flask.__version__} installed')"
python3 -c "import flask_sqlalchemy; print('✓ Flask-SQLAlchemy installed')"
python3 -c "import pytest; print(f'✓ pytest {pytest.__version__} installed')"
python3 -c "import requests; print(f'✓ requests installed')"
echo ""

echo "================================"
echo "Setup Complete!"
echo "================================"
echo ""
echo "Next steps:"
echo "1. Activate the virtual environment:"
echo "   source .venv/bin/activate"
echo ""
echo "2. Set the database URL:"
echo "   export DATABASE_URL='sqlite:///project_manager.db'"
echo ""
echo "3. Run the application:"
echo "   flask --app app run --debug"
echo ""
echo "4. In another terminal, run the tests:"
echo "   source .venv/bin/activate"
echo "   pytest test_app.py -v"
echo ""
