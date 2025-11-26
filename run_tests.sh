#!/usr/bin/env bash
set -e

if [ -d ".venv" ]; then
  source .venv/bin/activate
else
  echo "Virtual environment not found. Run setup.sh first or create a .venv" >&2
  exit 1
fi

pytest -q
