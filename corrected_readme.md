# Flask Project Manager

A minimal project management API built with Flask.

## Onboarding

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Create a virtual environment:**
   
   For PowerShell (Windows):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   
   For Command Prompt (Windows):
   ```cmd
   python -m venv .venv
   .\.venv\Scripts\activate.bat
   ```
   
   For Linux/Mac:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the database connection:**
   
   For PowerShell (Windows):
   ```powershell
   $env:DB_URL = "sqlite:///project_manager.db"
   ```
   
   For Command Prompt (Windows):
   ```cmd
   set DB_URL=sqlite:///project_manager.db
   ```
   
   For Linux/Mac:
   ```bash
   export DB_URL=sqlite:///project_manager.db
   ```

4. **Launch the development server:**
   ```bash
   python -m flask --app app run --debug
   ```
   
   You should see output like:
   ```
   * Debug mode: on
   WARNING: This is a development server...
   * Running on http://127.0.0.1:5000
   Press CTRL+C to quit
   ```

## API Endpoints

### Health Check
```
GET /health
```
Returns server health status.

**Response:**
```json
{"status": "ok"}
```

### List Projects
```
GET /projects
```
Returns all projects.

**Response:**
```json
[
  {
    "id": 1,
    "name": "Project Name",
    "owner": "owner@example.com"
  }
]
```

### Create Project
```
POST /projects
```
Creates a new project.

**Request Body:**
```json
{
  "name": "Project Name",
  "owner": "owner@example.com"
}
```

**Response:**
```json
{
  "id": 1,
  "name": "Project Name",
  "owner": "owner@example.com"
}
```

### List Tasks for a Project
```
GET /projects/{project_id}/tasks
```
Returns all tasks for a specific project.

**Response:**
```json
[
  {
    "id": 1,
    "title": "Task Title",
    "status": "todo"
  }
]
```

### Create Task
```
POST /projects/{project_id}/tasks
```
Creates a new task for a project.

**Request Body:**
```json
{
  "title": "Task Title",
  "status": "todo"
}
```
Note: `status` is optional and defaults to "todo".

**Response:**
```json
{
  "id": 1,
  "title": "Task Title",
  "status": "todo"
}
```

## Tutorial: Creating Your First Project

With the server running (from step 4 above), open a new terminal and run the following Python code:

```python
import requests

# Create a new project
payload = {
    "name": "Sample Project",
    "owner": "lead@example.com"
}
response = requests.post("http://127.0.0.1:5000/projects", json=payload)
print(response.json())
```

You should receive a response like:

```json
{"id": 1, "name": "Sample Project", "owner": "lead@example.com"}
```

## Tutorial: Creating and Listing Tasks

First, create a task for your project:

```python
import requests

# Create a task for project ID 1
payload = {
    "title": "Design database schema",
    "status": "in_progress"
}
response = requests.post("http://127.0.0.1:5000/projects/1/tasks", json=payload)
print(response.json())
```

Expected response:
```json
{"id": 1, "title": "Design database schema", "status": "in_progress"}
```

Then, list all tasks for the project:

```python
import requests

# List all tasks for project ID 1
response = requests.get("http://127.0.0.1:5000/projects/1/tasks")
print(response.json())
```

Expected response:
```json
[
  {"id": 1, "title": "Design database schema", "status": "in_progress"}
]
```

## Running Tests

To run the automated test suite:

```bash
# Make sure you're in the project directory with virtual environment activated
python -m pytest test_app.py -v
```

Or use the provided test runner script:

For Linux/Mac:
```bash
bash run_tests.sh
```

For Windows PowerShell:
```powershell
.\run_tests.ps1
```

## Quick Setup Script

For automated setup, you can use the provided setup script:

For Linux/Mac:
```bash
bash setup.sh
```

For Windows, follow the manual onboarding steps above.

## Project Structure

```
.
├── app.py              # Main Flask application
├── models.py           # Database models (Project, Task)
├── requirements.txt    # Python dependencies
├── test_app.py         # Pytest test suite
├── setup.sh           # Automated setup script (Linux/Mac)
└── README.md          # This file
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'flask_sqlalchemy'"
Make sure you've installed all dependencies:
```bash
pip install -r requirements.txt
```

### "RuntimeError: Missing DB_URL environment variable"
Make sure you've set the `DB_URL` environment variable as shown in step 3 of onboarding.

### "Error: Could not import 'app'"
Make sure you're in the project directory when running the Flask command, and use `--app app` (not `--app project_manager`).

### Virtual environment activation issues (PowerShell)
If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Notes

- This is a development server. Do not use in production.
- The SQLite database file `project_manager.db` will be created automatically in the project directory.
- The database schema is created automatically when the app first starts.
