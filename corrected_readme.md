# Flask Project Manager

A minimal project management API built with Flask and SQLAlchemy.

## Onboarding

### Step 1: Create a Virtual Environment

For **Windows (Command Prompt or PowerShell)**:
```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

For **macOS/Linux**:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 2: Install the Dependencies

Install all required packages:
```bash
pip install -r requirements.txt
```

**Note:** Make sure you have the corrected `requirements.txt` that includes:
- Flask==3.0.0
- Flask-SQLAlchemy==3.1.1
- pytest==7.4.0
- requests==2.31.0

### Step 3: Configure the Database Connection

Set the DATABASE_URL environment variable:

For **Windows (PowerShell)**:
```powershell
$env:DATABASE_URL = "sqlite:///project_manager.db"
```

For **Windows (Command Prompt)**:
```cmd
set DATABASE_URL=sqlite:///project_manager.db
```

For **macOS/Linux**:
```bash
export DATABASE_URL="sqlite:///project_manager.db"
```

### Step 4: Launch the Application

Start the Flask development server:
```bash
flask --app app run --debug
```

The server will start at `http://127.0.0.1:5000`

### Step 5: Verify the Application

Test the health endpoint:
```bash
curl http://127.0.0.1:5000/health
```

Expected response:
```json
{"status": "ok"}
```

---

## Tutorials

### Tutorial 1: Creating a Project

Use this snippet to create your first project:

```python
import requests

# Create a new project
payload = {
    "name": "Sample Project",
    "owner": "lead@example.com"  # Use 'owner' field, not 'owner_email'
}
response = requests.post("http://127.0.0.1:5000/projects", json=payload)
print(response.json())
```

Expected response (HTTP 201 Created):
```json
{"id": 1, "name": "Sample Project", "owner": "lead@example.com"}
```

**Note:** The API accepts both `owner` and `owner_email` fields for backwards compatibility, but returns the field as `owner`.

---

### Tutorial 2: Listing All Projects

Retrieve all projects:

```python
import requests

response = requests.get("http://127.0.0.1:5000/projects")
print(response.json())
```

Expected response (HTTP 200 OK):
```json
[
    {"id": 1, "name": "Sample Project", "owner": "lead@example.com"}
]
```

---

### Tutorial 3: Creating a Task for a Project

Create a new task within a project:

```python
import requests

# Create a task for project ID 1
payload = {
    "title": "Implement user authentication",
    "status": "todo"  # Optional: defaults to 'todo'
}
response = requests.post("http://127.0.0.1:5000/projects/1/tasks", json=payload)
print(response.json())
```

Expected response (HTTP 201 Created):
```json
{"id": 1, "title": "Implement user authentication", "status": "todo"}
```

---

### Tutorial 4: Listing Tasks for a Project

Retrieve all tasks for a specific project:

```python
import requests

# Use the correct endpoint: /projects/<id>/tasks (not /api/projects/<id>/tasks)
response = requests.get("http://127.0.0.1:5000/projects/1/tasks")
print(response.json())
```

Expected response (HTTP 200 OK):
```json
[
    {"id": 1, "title": "Implement user authentication", "status": "todo"}
]
```

---

## Complete Example Workflow

Here's a complete workflow demonstrating all operations:

```python
import requests

BASE_URL = "http://127.0.0.1:5000"

# 1. Create a project
project_payload = {
    "name": "Web Application",
    "owner": "developer@example.com"
}
project_response = requests.post(f"{BASE_URL}/projects", json=project_payload)
project_id = project_response.json()["id"]
print(f"Created project with ID: {project_id}")

# 2. List all projects
projects = requests.get(f"{BASE_URL}/projects").json()
print(f"All projects: {projects}")

# 3. Create tasks for the project
tasks = [
    {"title": "Design database schema", "status": "in_progress"},
    {"title": "Implement API endpoints", "status": "todo"},
    {"title": "Write tests", "status": "todo"}
]

for task in tasks:
    response = requests.post(f"{BASE_URL}/projects/{project_id}/tasks", json=task)
    print(f"Created task: {response.json()}")

# 4. List all tasks for the project
project_tasks = requests.get(f"{BASE_URL}/projects/{project_id}/tasks").json()
print(f"Tasks in project {project_id}: {project_tasks}")
```

---

## API Endpoints Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check endpoint |
| GET | `/projects` | List all projects |
| POST | `/projects` | Create a new project |
| GET | `/projects/<id>/tasks` | List tasks for a project |
| POST | `/projects/<id>/tasks` | Create a task for a project |

---

## Troubleshooting

### Database URL Error
If you get `RuntimeError: Missing DATABASE_URL or DB_URL environment variable`:
- Ensure you've set the environment variable before running the app
- On Windows PowerShell: `$env:DATABASE_URL = "sqlite:///project_manager.db"`
- On Windows CMD: `set DATABASE_URL=sqlite:///project_manager.db`

### Module Not Found Errors
- Ensure virtual environment is activated: `.\.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Unix)
- Reinstall dependencies: `pip install -r requirements.txt`

### 404 Endpoint Not Found
- Use `/projects/1/tasks` not `/api/projects/1/tasks`
- All endpoints start with `/` not `/api/`

### Port Already in Use
If port 5000 is already in use, you can specify a different port:
```bash
flask --app app run --debug --port 5001
```
