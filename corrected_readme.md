# Flask Project Manager (Corrected)

A minimal project management API built with Flask.

## Onboarding

1. **Create a virtual environment** (choose your shell):

   - **PowerShell**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - **cmd.exe**
     ```cmd
     python -m venv .venv
     .\.venv\Scripts\activate.bat
     ```
   - **bash (Git Bash/WSL/macOS/Linux)**
     ```bash
     python3 -m venv .venv 2>/dev/null || python -m venv .venv
     source .venv/bin/activate
     ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the database connection**
   ```bash
   # Example (SQLite file)
   export DATABASE_URL="sqlite:///project_manager.db"      # bash
   $env:DATABASE_URL = "sqlite:///project_manager.db"      # PowerShell
   set DATABASE_URL=sqlite:///project_manager.db            # cmd.exe
   ```

4. **Launch the server**
   ```bash
   flask --app project_manager run --debug
   ```

   > `project_manager.py` proxies to the Flask app defined in `app.py`.

## Tutorial: Creating a Project

```python
import requests

payload = {
    "name": "Sample Project",
    "owner_email": "lead@example.com"
}
response = requests.post("http://127.0.0.1:5000/projects", json=payload)
print(response.json())
```

Expected response:

```json
{"id": 1, "name": "Sample Project", "owner_email": "lead@example.com"}
```

## Listing Tasks for a Project

```python
import requests

response = requests.get("http://127.0.0.1:5000/api/projects/1/tasks")
print(response.json())
```

Expected response (empty list unless tasks exist):

```json
[]
```

## Health Check

```bash
curl http://127.0.0.1:5000/health
```

Returns:

```json
{"status": "ok"}
```

## Running Tests

```bash
./run_tests.sh
```

This will (re)create `.venv`, install dependencies, and run `pytest test_files`.
