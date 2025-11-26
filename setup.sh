#!/bin/bash
# Flask Project Manager - Automated Setup Script
# This script sets up the development environment for the Flask Project Manager

set -e  # Exit on error

echo "======================================"
echo "Flask Project Manager - Setup"
echo "======================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d ".venv" ]; then
    echo "  Virtual environment already exists, skipping creation."
else
    python3 -m venv .venv
    echo "  ✓ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate
echo "  ✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo "  ✓ pip upgraded"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
echo "  ✓ Dependencies installed"
echo ""

# Set environment variable
echo "Setting up environment variables..."
export DB_URL="sqlite:///project_manager.db"
echo "  ✓ DB_URL set to: sqlite:///project_manager.db"
echo ""

# Create database
echo "Initializing database..."
python3 -c "
import os
os.environ['DB_URL'] = 'sqlite:///project_manager.db'
from app import app, db
with app.app_context():
    db.create_all()
print('  ✓ Database initialized')
"
echo ""

echo "======================================"
echo "Setup Complete!"
echo "======================================"
echo ""
echo "To start the development server:"
echo ""
echo "  1. Activate the virtual environment:"
echo "     source .venv/bin/activate"
echo ""
echo "  2. Set the database URL:"
echo "     export DB_URL=\"sqlite:///project_manager.db\""
echo ""
echo "  3. Run the Flask server:"
echo "     python -m flask --app app run --debug"
echo ""
echo "Or simply run:"
echo "  source .venv/bin/activate && export DB_URL=\"sqlite:///project_manager.db\" && python -m flask --app app run --debug"
echo ""
echo "To run tests:"
echo "  bash run_tests.sh"
echo ""
