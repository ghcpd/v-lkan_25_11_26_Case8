# Flask Project Manager — Corrected Onboarding & Tutorial

This document corrects the onboarding and tutorial steps so they work with the provided code.

## Onboarding (Windows / PowerShell)

1. Create a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Configure the database connection (note: code expects DB_URL):
   ```powershell
   $env:DB_URL = "sqlite:///project_manager.db"
   ```
4. Launch the server (module name is `app`):
   ```powershell
   flask --app app run --debug
   ```

## Onboarding (bash / macOS / Linux)

1. Create venv and install dependencies
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Set DB URL and run server
   ```bash
   export DB_URL="sqlite:///project_manager.db"
   flask --app app run --debug
   ```

---

## Tutorial: Creating a Project

Create a project using the `/projects` POST endpoint. The server accepts both `owner` and `owner_email` (backwards-compatible).

```python
import requests
payload = {"name": "Sample Project", "owner_email": "lead@example.com"}
response = requests.post("http://127.0.0.1:5000/projects", json=payload)
print(response.json())
```
Response:
```json
{"id": 1, "name": "Sample Project", "owner": "lead@example.com"}
```

## Creating and Listing Tasks

You can create tasks for a project and list them.

Create a task:
```python
import requests
payload = {"title": "Initial planning"}
response = requests.post("http://127.0.0.1:5000/projects/1/tasks", json=payload)
print(response.json())
```

List tasks:
```python
import requests
response = requests.get("http://127.0.0.1:5000/projects/1/tasks")
print(response.json())
```
