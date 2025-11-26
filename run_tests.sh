#!/bin/bash

# Flask Project Manager - Test Runner Script
# This script runs all tests with pytest

set -e  # Exit on error

echo "================================"
echo "Flask Project Manager - Test Suite"
echo "================================"
echo ""

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo "Virtual environment not activated"
    echo "Activating .venv..."
    source .venv/bin/activate
fi

# Check if pytest is available
if ! command -v pytest &> /dev/null; then
    echo "ERROR: pytest is not installed"
    echo "Run: pip install -r requirements.txt"
    exit 1
fi

PYTEST_VERSION=$(pytest --version 2>&1 | awk '{print $2}')
echo "✓ pytest $PYTEST_VERSION found"
echo ""

# Run tests
echo "Running tests..."
echo "================================"
echo ""

pytest test_app.py -v --tb=short --color=yes

TEST_STATUS=$?
echo ""
echo "================================"

if [ $TEST_STATUS -eq 0 ]; then
    echo "✓ All tests passed!"
    echo "================================"
    exit 0
else
    echo "✗ Some tests failed"
    echo "================================"
    exit 1
fi
