"""
Test suite for Flask Project Manager API
Tests all endpoints and database operations
"""

import pytest
import json
from app import app, db
from models import Project, Task


@pytest.fixture
def client():
    """Create a test client with an in-memory SQLite database."""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()


@pytest.fixture
def sample_project(client):
    """Create a sample project for testing."""
    response = client.post('/projects', json={
        "name": "Test Project",
        "owner": "test@example.com"
    })
    assert response.status_code == 201
    return type('obj', (object,), response.json)()


class TestHealthEndpoint:
    """Tests for the health check endpoint."""
    
    def test_health_check_returns_ok(self, client):
        """Test that health endpoint returns status ok."""
        response = client.get('/health')
        assert response.status_code == 200
        assert response.json == {"status": "ok"}


class TestProjectEndpoints:
    """Tests for project management endpoints."""
    
    def test_list_projects_empty(self, client):
        """Test listing projects when database is empty."""
        response = client.get('/projects')
        assert response.status_code == 200
        assert response.json == []
    
    def test_create_project_with_owner_field(self, client):
        """Test creating a project with 'owner' field."""
        payload = {
            "name": "New Project",
            "owner": "user@example.com"
        }
        response = client.post('/projects', json=payload)
        assert response.status_code == 201
        data = response.json
        assert data["name"] == "New Project"
        assert data["owner"] == "user@example.com"
        assert data["id"] == 1
    
    def test_create_project_with_owner_email_field(self, client):
        """Test creating a project with 'owner_email' field (backwards compatibility)."""
        payload = {
            "name": "Legacy Project",
            "owner_email": "legacy@example.com"
        }
        response = client.post('/projects', json=payload)
        assert response.status_code == 201
        data = response.json
        assert data["name"] == "Legacy Project"
        assert data["owner"] == "legacy@example.com"
    
    def test_create_project_missing_owner(self, client):
        """Test creating a project without owner field."""
        payload = {
            "name": "Incomplete Project"
        }
        response = client.post('/projects', json=payload)
        assert response.status_code == 400
        assert "error" in response.json
    
    def test_create_project_missing_name(self, client):
        """Test creating a project without name field."""
        payload = {
            "owner": "user@example.com"
        }
        response = client.post('/projects', json=payload)
        assert response.status_code == 400
    
    def test_list_projects_with_data(self, client, sample_project):
        """Test listing projects with data in database."""
        response = client.get('/projects')
        assert response.status_code == 200
        data = response.json
        assert len(data) == 1
        assert data[0]["name"] == "Test Project"
        assert data[0]["owner"] == "test@example.com"


class TestTaskEndpoints:
    """Tests for task management endpoints."""
    
    def test_list_tasks_empty(self, client, sample_project):
        """Test listing tasks when project has no tasks."""
        response = client.get(f'/projects/{sample_project.id}/tasks')
        assert response.status_code == 200
        assert response.json == []
    
    def test_create_task_success(self, client, sample_project):
        """Test creating a task successfully."""
        payload = {
            "title": "Complete task 1",
            "status": "in_progress"
        }
        response = client.post(f'/projects/{sample_project.id}/tasks', json=payload)
        assert response.status_code == 201
        data = response.json
        assert data["title"] == "Complete task 1"
        assert data["status"] == "in_progress"
        assert data["id"] == 1
    
    def test_create_task_default_status(self, client, sample_project):
        """Test creating a task with default status."""
        payload = {
            "title": "New task"
        }
        response = client.post(f'/projects/{sample_project.id}/tasks', json=payload)
        assert response.status_code == 201
        data = response.json
        assert data["title"] == "New task"
        assert data["status"] == "todo"
    
    def test_create_task_missing_title(self, client, sample_project):
        """Test creating a task without title."""
        payload = {
            "status": "todo"
        }
        response = client.post(f'/projects/{sample_project.id}/tasks', json=payload)
        assert response.status_code == 400
        assert "error" in response.json
    
    def test_create_task_project_not_found(self, client):
        """Test creating a task for non-existent project."""
        payload = {
            "title": "Task for missing project"
        }
        response = client.post('/projects/999/tasks', json=payload)
        assert response.status_code == 404
        assert "not found" in response.json["error"]
    
    def test_list_tasks_with_data(self, client, sample_project):
        """Test listing tasks with data in database."""
        # Create a task through the API
        response = client.post(f'/projects/{sample_project.id}/tasks', json={
            "title": "Test Task",
            "status": "todo"
        })
        assert response.status_code == 201
        
        # Retrieve tasks
        list_response = client.get(f'/projects/{sample_project.id}/tasks')
        assert list_response.status_code == 200
        data = list_response.json
        assert len(data) == 1
        assert data[0]["title"] == "Test Task"
        assert data[0]["status"] == "todo"


class TestDataIntegrity:
    """Tests for data persistence and integrity."""
    
    def test_project_persists_across_requests(self, client):
        """Test that projects persist in database across requests."""
        # Create project
        create_response = client.post('/projects', json={
            "name": "Persistent Project",
            "owner": "user@example.com"
        })
        assert create_response.status_code == 201
        
        # Retrieve projects
        list_response = client.get('/projects')
        assert list_response.status_code == 200
        assert len(list_response.json) == 1
        assert list_response.json[0]["name"] == "Persistent Project"
    
    def test_task_persists_with_project_reference(self, client, sample_project):
        """Test that tasks maintain reference to their project."""
        # Create task
        create_response = client.post(f'/projects/{sample_project.id}/tasks', json={
            "title": "Important Task",
            "status": "todo"
        })
        assert create_response.status_code == 201
        task_id = create_response.json["id"]
        
        # Retrieve tasks
        list_response = client.get(f'/projects/{sample_project.id}/tasks')
        assert list_response.status_code == 200
        assert len(list_response.json) == 1
        assert list_response.json[0]["id"] == task_id
        assert list_response.json[0]["title"] == "Important Task"


class TestTutorialWorkflow:
    """Integration tests following the tutorial workflow."""
    
    def test_complete_workflow(self, client):
        """Test the complete workflow from README tutorial."""
        # Step 1: Create a project
        project_payload = {
            "name": "Sample Project",
            "owner": "lead@example.com"
        }
        project_response = client.post('/projects', json=project_payload)
        assert project_response.status_code == 201
        project_id = project_response.json["id"]
        
        # Step 2: List projects
        list_response = client.get('/projects')
        assert list_response.status_code == 200
        assert len(list_response.json) == 1
        
        # Step 3: Create a task (new feature not in original tutorial)
        task_payload = {
            "title": "Implement user authentication",
            "status": "todo"
        }
        task_response = client.post(f'/projects/{project_id}/tasks', json=task_payload)
        assert task_response.status_code == 201
        
        # Step 4: List tasks (corrected endpoint from tutorial)
        tasks_response = client.get(f'/projects/{project_id}/tasks')
        assert tasks_response.status_code == 200
        assert len(tasks_response.json) == 1
        assert tasks_response.json[0]["title"] == "Implement user authentication"
