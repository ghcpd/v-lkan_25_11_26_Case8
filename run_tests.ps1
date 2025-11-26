# Flask Project Manager - Test Runner Script (PowerShell)
# This script runs the complete test suite using pytest

Write-Host "======================================" -ForegroundColor Cyan
Write-Host "Flask Project Manager - Test Suite" -ForegroundColor Cyan
Write-Host "======================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
if (-not (Test-Path ".venv")) {
    Write-Host "ERROR: Virtual environment not found." -ForegroundColor Red
    Write-Host "Please create it first with: python -m venv .venv" -ForegroundColor Red
    exit 1
}

# Activate virtual environment
Write-Host "Activating virtual environment..."
& .\.venv\Scripts\Activate.ps1
Write-Host "  ✓ Virtual environment activated" -ForegroundColor Green
Write-Host ""

# Set test database URL
Write-Host "Setting up test environment..."
$env:DB_URL = "sqlite:///test.db"
Write-Host "  ✓ DB_URL set for testing" -ForegroundColor Green
Write-Host ""

# Run pytest with verbose output
Write-Host "Running tests..."
Write-Host "======================================" -ForegroundColor Cyan
& python -m pytest test_app.py -v --tb=short

# Capture exit code
$TEST_EXIT_CODE = $LASTEXITCODE

Write-Host ""
Write-Host "======================================" -ForegroundColor Cyan

if ($TEST_EXIT_CODE -eq 0) {
    Write-Host "✓ All tests passed!" -ForegroundColor Green
    Write-Host "======================================" -ForegroundColor Cyan
} else {
    Write-Host "✗ Some tests failed" -ForegroundColor Red
    Write-Host "======================================" -ForegroundColor Cyan
    exit 1
}
