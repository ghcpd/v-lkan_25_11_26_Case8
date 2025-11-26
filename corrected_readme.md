# Flask Project Manager (Corrected)

A minimal project management API built with Flask. This corrected README aligns the onboarding and tutorial steps with the repository code.

## Onboarding

PowerShell (Windows):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:DB_URL = "sqlite:///project_manager.db"
flask --app project_manager run --debug
```

Bash / macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export DB_URL="sqlite:///project_manager.db"
flask --app project_manager run --debug
```

Notes:
- The app supports either `DB_URL` or the common `DATABASE_URL` environment variable name.
- We added a `project_manager.py` module which exposes `app` so `flask --app project_manager run` works as documented.

## Tutorial: Creating a Project

Use this snippet to create your first project (requests library):

```python
import requests

payload = {
    "name": "Sample Project",
    "owner": "lead@example.com"  # or `owner_email` is also accepted
}
response = requests.post("http://127.0.0.1:5000/projects", json=payload)
print(response.json())
```

You should receive a response like:

```json
{"id": 1, "name": "Sample Project", "owner": "lead@example.com"}
```

## Listing Tasks for a Project

This README supports both example routes:

```python
import requests

response = requests.get("http://127.0.0.1:5000/projects/1/tasks")
print(response.json())

# Also the old path from tutorial is supported:
response = requests.get("http://127.0.0.1:5000/api/projects/1/tasks")
print(response.json())
```

## Notes for contributors

- Tests are available under `tests/` and can be run with `pytest`.
- Use `setup.sh` for Linux/macOS environment setup, or follow the PowerShell snippet above for Windows.
