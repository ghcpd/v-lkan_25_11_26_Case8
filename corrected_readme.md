# Flask Project Manager — Corrected Onboarding & Tutorial

This file contains corrected onboarding and tutorial steps to provision and test the Flask Project Manager API.

## Prerequisites
- Python 3.10+ installed and available on PATH (or provide a full path to your Python executable).
- pip available.

## Onboarding (cross-shell)

1. Create a virtual environment and activate it

PowerShell (Windows):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate
```

cmd.exe (Windows):

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

macOS / Linux (bash):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install the dependencies:

```powershell
pip install -r requirements.txt
```

3. Configure the database connection (use the environment variable the app expects):

PowerShell:

```powershell
$env:DB_URL = "sqlite:///project_manager.db"
```

bash / macOS / Linux:

```bash
export DB_URL="sqlite:///project_manager.db"
```

4. Launch the tutorial server (use the `app` module file that ships with the project):

PowerShell / bash:

```powershell
flask --app app run --debug
```

---

## Tutorials

### Creating a Project

Use this snippet to create your first project (this project uses a JSON `owner` field — not `owner_email`):

```python
import requests

payload = {
    "name": "Sample Project",
    "owner": "lead@example.com"
}
response = requests.post("http://127.0.0.1:5000/projects", json=payload)
print(response.status_code)
print(response.json())
```

You should receive a response like:

```json
{"id": 1, "name": "Sample Project", "owner": "lead@example.com"}
```

### Listing Tasks for a Project

```python
import requests

response = requests.get("http://127.0.0.1:5000/projects/1/tasks")
print(response.status_code)
print(response.json())
```

This returns a JSON list (empty if no tasks yet):

```json
[]
```

---

## Notes & Fixes
- The server uses the `DB_URL` environment variable. The previous README used `DATABASE_URL`. Use `DB_URL` or update the application to accept `DATABASE_URL` if you prefer that name.
- To run examples that use `requests`, ensure it is in the `requirements.txt` file.
- The app module is `app.py`, so use `flask --app app` when running the dev server.
- The app accepts `owner` as a field for the project model; the tutorial used `owner_email`.
- The tasks endpoint is `/projects/<id>/tasks` (no `/api` prefix). If you prefer the `/api` prefix, modify the app routes accordingly.

---

## Testing

Run the included tests using pytest:

```bash
source .venv/bin/activate
pytest -q
```