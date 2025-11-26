#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -d .venv ]; then
  python3 -m venv .venv 2>/dev/null || python -m venv .venv
fi
source .venv/bin/activate
pip install -r requirements.txt
pytest test_files
