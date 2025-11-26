@echo off
REM Run tests using Python in current environment (Windows cmd)
IF EXIST ".venv\Scripts\activate" (
  call .venv\Scripts\activate
) ELSE (
  echo Virtual environment not found. Please run setup.sh or create .venv
  exit /b 1
)

python -m pytest -q
