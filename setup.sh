#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

python3 -m venv .venv 2>/dev/null || python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

export DATABASE_URL="sqlite:///project_manager.db"

echo "Environment ready. To run the server:"
echo "  source .venv/bin/activate && export DATABASE_URL=\"sqlite:///project_manager.db\" && flask --app project_manager run --debug"
