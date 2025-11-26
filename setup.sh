#!/usr/bin/env bash
# Setup script to create a python venv and install requirements
python -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
pip install -r requirements.txt

echo "Virtual environment setup complete. Activate with: source .venv/bin/activate"