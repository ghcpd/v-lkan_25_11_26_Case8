#!/usr/bin/env pwsh
if (-Not (Test-Path -Path '.venv\Scripts\Activate.ps1')) {
  Write-Host 'Virtual environment not found. Run setup.sh or create .venv first.' -ForegroundColor Red
  exit 1
}
& .\.venv\Scripts\Activate.ps1
python -m pytest -q
