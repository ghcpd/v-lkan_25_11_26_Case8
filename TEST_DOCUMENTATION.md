# Flask Project Manager - Test Suite Documentation

## Overview

The test suite (`test_app.py`) provides comprehensive coverage of the Flask Project Manager API, including:
- Unit tests for all endpoints
- Integration tests for complete workflows
- Data persistence and integrity tests
- Error handling and validation tests

## Running Tests

### Prerequisites
1. Virtual environment activated
2. Dependencies installed: `pip install -r requirements.txt`
3. Database URL configured (tests use in-memory SQLite)

### Running All Tests
```bash
pytest test_app.py -v
```

### Running Specific Test Class
```bash
pytest test_app.py::TestProjectEndpoints -v
```

### Running Specific Test
```bash
pytest test_app.py::TestProjectEndpoints::test_create_project_with_owner_field -v
```

### Running with Coverage
```bash
pip install pytest-cov
pytest test_app.py --cov=app --cov=models --cov-report=html
```

## Test Suite Structure

### 1. TestHealthEndpoint
**Purpose:** Verify the health check endpoint works correctly

**Tests:**
- `test_health_check_returns_ok` - Health endpoint returns {"status": "ok"}

**Expected Behavior:** Returns HTTP 200 with correct JSON

---

### 2. TestProjectEndpoints
**Purpose:** Test all project CRUD operations

**Tests:**

#### test_list_projects_empty
- **Input:** GET request to `/projects` on empty database
- **Expected:** HTTP 200 with empty list `[]`
- **Validates:** Empty state handling

#### test_create_project_with_owner_field
- **Input:** POST to `/projects` with `{"name": "...", "owner": "..."}`
- **Expected:** HTTP 201 with created project data
- **Validates:** Standard project creation

#### test_create_project_with_owner_email_field
- **Input:** POST to `/projects` with `{"name": "...", "owner_email": "..."}`
- **Expected:** HTTP 201 with backwards-compatible field handling
- **Validates:** Backwards compatibility for legacy code

#### test_create_project_missing_owner
- **Input:** POST without owner field
- **Expected:** HTTP 400 with error message
- **Validates:** Input validation

#### test_create_project_missing_name
- **Input:** POST without name field
- **Expected:** HTTP 400 error
- **Validates:** Required field validation

#### test_list_projects_with_data
- **Input:** GET request with projects in database
- **Expected:** HTTP 200 with project list
- **Validates:** Data retrieval

---

### 3. TestTaskEndpoints
**Purpose:** Test all task CRUD operations

**Tests:**

#### test_list_tasks_empty
- **Input:** GET `/projects/{id}/tasks` with no tasks
- **Expected:** HTTP 200 with empty list
- **Validates:** Empty collection handling

#### test_create_task_success
- **Input:** POST with `{"title": "...", "status": "..."}`
- **Expected:** HTTP 201 with task data
- **Validates:** Successful task creation

#### test_create_task_default_status
- **Input:** POST with title but no status
- **Expected:** HTTP 201 with default status "todo"
- **Validates:** Default value assignment

#### test_create_task_missing_title
- **Input:** POST without title field
- **Expected:** HTTP 400 error
- **Validates:** Required field validation

#### test_create_task_project_not_found
- **Input:** POST to non-existent project ID
- **Expected:** HTTP 404 with error message
- **Validates:** Referential integrity

#### test_list_tasks_with_data
- **Input:** GET with tasks in database
- **Expected:** HTTP 200 with task list
- **Validates:** Data retrieval

---

### 4. TestDataIntegrity
**Purpose:** Ensure data persists correctly across requests

**Tests:**

#### test_project_persists_across_requests
- **Process:** 
  1. Create project via POST
  2. Retrieve via GET
- **Expected:** Data persists and is retrievable
- **Validates:** Data persistence

#### test_task_persists_with_project_reference
- **Process:**
  1. Create task for project
  2. Retrieve task
- **Expected:** Task maintains project reference
- **Validates:** Foreign key relationships

---

### 5. TestTutorialWorkflow
**Purpose:** Validate the complete workflow from documentation

**Test: test_complete_workflow**

**Scenario:**
1. Create a project
2. List projects
3. Create a task
4. List tasks

**Expected Results:**
- All operations succeed with correct HTTP status codes
- Data relationships maintained
- API responses match documentation

**Validates:** End-to-end functionality

---

## Test Results Interpretation

### All Tests Pass ✓
```
================================ test session starts ==================================
platform linux -- Python 3.x.x, pytest-7.4.0, pluggy-1.x.x
collected 18 items

test_app.py::TestHealthEndpoint::test_health_check_returns_ok PASSED       [  5%]
test_app.py::TestProjectEndpoints::test_list_projects_empty PASSED         [ 11%]
...
================================= 18 passed in 0.45s ==================================
```
**Meaning:** All API functionality works as specified

### Some Tests Fail ✗
```
FAILED test_app.py::TestProjectEndpoints::test_create_project_missing_owner
AssertionError: assert 500 == 400
```
**Meaning:** The API behaves differently than documented. Check:
1. The error response format
2. HTTP status codes returned
3. Validation logic in app.py

---

## Common Issues and Solutions

### Issue: ModuleNotFoundError: No module named 'flask_sqlalchemy'
**Solution:** Install dependencies: `pip install -r requirements.txt`

### Issue: sqlite3.OperationalError: attempt to write a readonly database
**Solution:** Tests use in-memory database. Ensure no file locking issues.

### Issue: FAILED - AssertionError: assert 400 == 201
**Solution:** Check the request payload. Common causes:
- Missing required fields
- Wrong field names (use 'owner', not 'owner_email' in original)
- Invalid JSON format

### Issue: 404 Not Found on task endpoints
**Solution:** Verify endpoints use `/projects/{id}/tasks` not `/api/projects/{id}/tasks`

---

## Coverage Goals

The test suite aims for 100% code coverage:

| Module | Classes | Functions | Status |
|--------|---------|-----------|--------|
| app.py | N/A | 8 endpoints | 100% |
| models.py | 2 classes | Models | 100% |

Run with coverage:
```bash
pytest test_app.py --cov=app --cov=models
```

---

## Adding New Tests

When adding new features, add corresponding tests:

```python
def test_new_feature(self, client):
    """Test description of what feature does."""
    # Setup
    payload = {"field": "value"}
    
    # Execute
    response = client.post('/endpoint', json=payload)
    
    # Assert
    assert response.status_code == 201
    assert response.json["field"] == "value"
```

Follow the Arrange-Act-Assert pattern for clarity.

---

## CI/CD Integration

To integrate with GitHub Actions:

```yaml
name: Run Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - run: pip install -r requirements.txt
      - run: pytest test_app.py -v
```
