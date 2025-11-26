#!/bin/bash
# Flask Project Manager - Test Runner Script
# This script runs the complete test suite using pytest

set -e  # Exit on error

echo "======================================"
echo "Flask Project Manager - Test Suite"
echo "======================================"
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "ERROR: Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate
echo "  ✓ Virtual environment activated"
echo ""

# Set test database URL
echo "Setting up test environment..."
export DB_URL="sqlite:///test.db"
echo "  ✓ DB_URL set for testing"
echo ""

# Run pytest with verbose output
echo "Running tests..."
echo "======================================"
python -m pytest test_app.py -v --tb=short

# Capture exit code
TEST_EXIT_CODE=$?

echo ""
echo "======================================"

if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo "✓ All tests passed!"
    echo "======================================"
    exit 0
else
    echo "✗ Some tests failed"
    echo "======================================"
    exit 1
fi
