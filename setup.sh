#!/usr/bin/env bash
# Setup script for Linux/macOS
set -e

python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "To run the app:"
echo "  export DB_URL=\"sqlite:///project_manager.db\""
echo "  flask --app project_manager run --debug"
