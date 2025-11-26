import json
from app import create_app
from models import db, Project, Task


def make_app():
    app = create_app({
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "TESTING": True,
    })
    return app


def test_health():
    app = make_app()
    client = app.test_client()

    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_create_and_list_projects():
    app = make_app()
    with app.app_context():
        db.create_all()

        client = app.test_client()

        # create using owner_email (tutorial style)
        payload = {"name": "Sample Project", "owner_email": "lead@example.com"}
        resp = client.post("/projects", json=payload)
        assert resp.status_code == 201
        data = resp.get_json()
        assert data["name"] == "Sample Project"
        assert data["owner"] == "lead@example.com"

        # list projects
        resp = client.get("/projects")
        assert resp.status_code == 200
        projects = resp.get_json()
        assert isinstance(projects, list)
        assert len(projects) == 1
        assert projects[0]["name"] == "Sample Project"


def test_create_task_and_list_tasks():
    app = make_app()
    with app.app_context():
        db.create_all()

        client = app.test_client()

        # create project
        payload = {"name": "P1", "owner": "owner@x"}
        resp = client.post("/projects", json=payload)
        assert resp.status_code == 201
        proj = resp.get_json()
        project_id = proj["id"]

        # initially no tasks
        resp = client.get(f"/projects/{project_id}/tasks")
        assert resp.status_code == 200
        assert resp.get_json() == []

        # create a task
        tpayload = {"title": "Write tests"}
        resp = client.post(f"/projects/{project_id}/tasks", json=tpayload)
        assert resp.status_code == 201
        tdata = resp.get_json()
        assert tdata["title"] == "Write tests"

        # list tasks
        resp = client.get(f"/projects/{project_id}/tasks")
        assert resp.status_code == 200
        tasks = resp.get_json()
        assert len(tasks) == 1
        assert tasks[0]["title"] == "Write tests"


def test_create_project_missing_parameters():
    app = make_app()
    with app.app_context():
        db.create_all()
        client = app.test_client()

        resp = client.post("/projects", json={})
        assert resp.status_code == 400
        assert "error" in resp.get_json()
