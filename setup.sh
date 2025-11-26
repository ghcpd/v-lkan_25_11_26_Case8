#!/usr/bin/env bash
set -e

python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# Set DB_URL env var example for Linux/macOS
echo "To start the server, set DB_URL in your shell, e.g.:\n export DB_URL=\"sqlite:///project_manager.db\"\n and then run: flask --app app run"
