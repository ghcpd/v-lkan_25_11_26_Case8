import pytest
import os
import tempfile
from app import app, db, Project, Task


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    # Create a temporary database file
    db_fd, db_path = tempfile.mkstemp()
    
    # Set environment variable
    os.environ['DB_URL'] = f'sqlite:///{db_path}'
    
    # Configure app for testing
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['TESTING'] = True
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()
    
    # Cleanup
    os.close(db_fd)
    os.unlink(db_path)


class TestHealthEndpoint:
    """Tests for health check endpoint"""
    
    def test_health_endpoint(self, client):
        """Test the health check endpoint returns OK"""
        response = client.get('/health')
        assert response.status_code == 200
        assert response.json == {"status": "ok"}


class TestProjectEndpoints:
    """Tests for project CRUD endpoints"""
    
    def test_list_projects_empty(self, client):
        """Test listing projects when none exist"""
        response = client.get('/projects')
        assert response.status_code == 200
        assert response.json == []
    
    def test_create_project_success(self, client):
        """Test creating a project with valid data"""
        payload = {
            "name": "Test Project",
            "owner": "test@example.com"
        }
        response = client.post('/projects', json=payload)
        assert response.status_code == 201
        data = response.json
        assert data['name'] == "Test Project"
        assert data['owner'] == "test@example.com"
        assert 'id' in data
        assert data['id'] == 1
    
    def test_create_project_missing_name(self, client):
        """Test creating a project without name field"""
        payload = {
            "owner": "test@example.com"
        }
        response = client.post('/projects', json=payload)
        assert response.status_code == 400
        assert 'error' in response.json
        assert 'name' in response.json['error'].lower()
    
    def test_create_project_missing_owner(self, client):
        """Test creating a project without owner field"""
        payload = {
            "name": "Test Project"
        }
        response = client.post('/projects', json=payload)
        assert response.status_code == 400
        assert 'error' in response.json
        assert 'owner' in response.json['error'].lower()
    
    def test_create_project_empty_payload(self, client):
        """Test creating a project with no data"""
        response = client.post('/projects', json={})
        assert response.status_code == 400
        assert 'error' in response.json
    
    def test_list_projects_with_data(self, client):
        """Test listing projects after creating some"""
        # Create first project
        client.post('/projects', json={
            "name": "Project 1",
            "owner": "owner1@example.com"
        })
        
        # Create second project
        client.post('/projects', json={
            "name": "Project 2",
            "owner": "owner2@example.com"
        })
        
        # List all projects
        response = client.get('/projects')
        assert response.status_code == 200
        projects = response.json
        assert len(projects) == 2
        assert projects[0]['name'] == "Project 1"
        assert projects[0]['owner'] == "owner1@example.com"
        assert projects[1]['name'] == "Project 2"
        assert projects[1]['owner'] == "owner2@example.com"
    
    def test_create_multiple_projects(self, client):
        """Test creating multiple projects and verify IDs increment"""
        for i in range(1, 4):
            payload = {
                "name": f"Project {i}",
                "owner": f"owner{i}@example.com"
            }
            response = client.post('/projects', json=payload)
            assert response.status_code == 201
            assert response.json['id'] == i


class TestTaskEndpoints:
    """Tests for task CRUD endpoints"""
    
    def test_list_tasks_for_project_empty(self, client):
        """Test listing tasks for a project when none exist"""
        # Create a project first
        project_response = client.post('/projects', json={
            "name": "Test Project",
            "owner": "test@example.com"
        })
        project_id = project_response.json['id']
        
        # List tasks for the project (should be empty)
        response = client.get(f'/projects/{project_id}/tasks')
        assert response.status_code == 200
        assert response.json == []
    
    def test_create_task_success(self, client):
        """Test creating a task with valid data"""
        # Create a project first
        project_response = client.post('/projects', json={
            "name": "Test Project",
            "owner": "test@example.com"
        })
        project_id = project_response.json['id']
        
        # Create a task
        task_payload = {
            "title": "Test Task",
            "status": "in_progress"
        }
        response = client.post(f'/projects/{project_id}/tasks', json=task_payload)
        assert response.status_code == 201
        data = response.json
        assert data['title'] == "Test Task"
        assert data['status'] == "in_progress"
        assert 'id' in data
    
    def test_create_task_default_status(self, client):
        """Test creating a task without status field (should default to 'todo')"""
        # Create a project first
        project_response = client.post('/projects', json={
            "name": "Test Project",
            "owner": "test@example.com"
        })
        project_id = project_response.json['id']
        
        # Create a task without status
        task_payload = {
            "title": "Test Task"
        }
        response = client.post(f'/projects/{project_id}/tasks', json=task_payload)
        assert response.status_code == 201
        data = response.json
        assert data['title'] == "Test Task"
        assert data['status'] == "todo"
    
    def test_create_task_missing_title(self, client):
        """Test creating a task without title field"""
        # Create a project first
        project_response = client.post('/projects', json={
            "name": "Test Project",
            "owner": "test@example.com"
        })
        project_id = project_response.json['id']
        
        # Try to create task without title
        task_payload = {
            "status": "todo"
        }
        response = client.post(f'/projects/{project_id}/tasks', json=task_payload)
        assert response.status_code == 400
        assert 'error' in response.json
        assert 'title' in response.json['error'].lower()
    
    def test_create_task_for_nonexistent_project(self, client):
        """Test creating a task for a project that doesn't exist"""
        task_payload = {
            "title": "Test Task",
            "status": "todo"
        }
        response = client.post('/projects/999/tasks', json=task_payload)
        assert response.status_code == 404
        assert 'error' in response.json
        assert 'not found' in response.json['error'].lower()
    
    def test_list_tasks_with_data(self, client):
        """Test listing tasks after creating some"""
        # Create a project
        project_response = client.post('/projects', json={
            "name": "Test Project",
            "owner": "test@example.com"
        })
        project_id = project_response.json['id']
        
        # Create multiple tasks
        tasks = [
            {"title": "Task 1", "status": "todo"},
            {"title": "Task 2", "status": "in_progress"},
            {"title": "Task 3", "status": "done"}
        ]
        
        for task in tasks:
            client.post(f'/projects/{project_id}/tasks', json=task)
        
        # List all tasks
        response = client.get(f'/projects/{project_id}/tasks')
        assert response.status_code == 200
        tasks_list = response.json
        assert len(tasks_list) == 3
        assert tasks_list[0]['title'] == "Task 1"
        assert tasks_list[1]['title'] == "Task 2"
        assert tasks_list[2]['title'] == "Task 3"
    
    def test_tasks_isolated_by_project(self, client):
        """Test that tasks are isolated per project"""
        # Create two projects
        project1_response = client.post('/projects', json={
            "name": "Project 1",
            "owner": "owner1@example.com"
        })
        project1_id = project1_response.json['id']
        
        project2_response = client.post('/projects', json={
            "name": "Project 2",
            "owner": "owner2@example.com"
        })
        project2_id = project2_response.json['id']
        
        # Create tasks for project 1
        client.post(f'/projects/{project1_id}/tasks', json={
            "title": "Project 1 Task 1"
        })
        client.post(f'/projects/{project1_id}/tasks', json={
            "title": "Project 1 Task 2"
        })
        
        # Create task for project 2
        client.post(f'/projects/{project2_id}/tasks', json={
            "title": "Project 2 Task 1"
        })
        
        # Verify project 1 has 2 tasks
        response1 = client.get(f'/projects/{project1_id}/tasks')
        assert len(response1.json) == 2
        
        # Verify project 2 has 1 task
        response2 = client.get(f'/projects/{project2_id}/tasks')
        assert len(response2.json) == 1


class TestIntegration:
    """Integration tests for complete workflows"""
    
    def test_complete_workflow(self, client):
        """Test a complete workflow: create project, create tasks, list both"""
        # Create a project
        project_payload = {
            "name": "Web Application",
            "owner": "pm@company.com"
        }
        project_response = client.post('/projects', json=project_payload)
        assert project_response.status_code == 201
        project_id = project_response.json['id']
        
        # Create multiple tasks
        task_titles = [
            "Design database schema",
            "Implement user authentication",
            "Create frontend components",
            "Write unit tests"
        ]
        
        for title in task_titles:
            task_response = client.post(f'/projects/{project_id}/tasks', json={
                "title": title
            })
            assert task_response.status_code == 201
        
        # List all projects
        projects_response = client.get('/projects')
        assert len(projects_response.json) == 1
        assert projects_response.json[0]['name'] == "Web Application"
        
        # List all tasks for the project
        tasks_response = client.get(f'/projects/{project_id}/tasks')
        assert len(tasks_response.json) == 4
        for i, task in enumerate(tasks_response.json):
            assert task['title'] == task_titles[i]
            assert task['status'] == "todo"  # Default status
    
    def test_tutorial_example_create_project(self, client):
        """Test the exact example from the tutorial"""
        # Exact payload from README tutorial
        payload = {
            "name": "Sample Project",
            "owner": "lead@example.com"
        }
        response = client.post('/projects', json=payload)
        
        # Verify response matches tutorial expectation
        assert response.status_code == 201
        data = response.json
        assert data['id'] == 1
        assert data['name'] == "Sample Project"
        assert data['owner'] == "lead@example.com"
    
    def test_tutorial_example_create_and_list_tasks(self, client):
        """Test the task creation and listing from tutorial"""
        # Create project first
        project_response = client.post('/projects', json={
            "name": "Sample Project",
            "owner": "lead@example.com"
        })
        project_id = project_response.json['id']
        
        # Create task (from tutorial)
        task_payload = {
            "title": "Design database schema",
            "status": "in_progress"
        }
        task_response = client.post(f'/projects/{project_id}/tasks', json=task_payload)
        assert task_response.status_code == 201
        assert task_response.json['title'] == "Design database schema"
        assert task_response.json['status'] == "in_progress"
        
        # List tasks (from tutorial)
        list_response = client.get(f'/projects/{project_id}/tasks')
        assert list_response.status_code == 200
        tasks = list_response.json
        assert len(tasks) == 1
        assert tasks[0]['title'] == "Design database schema"
        assert tasks[0]['status'] == "in_progress"

