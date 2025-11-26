import os
import importlib
import pytest

# Ensure the database URL is set before importing the app
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

# Re-import the app module to apply the env var for DB initialization
app_module = importlib.import_module("app")
app = app_module.app
from models import db, Project, Task


@pytest.fixture(autouse=True)
def cleanup_db():
    """Ensure a clean database for each test."""
    with app.app_context():
        db.drop_all()
        db.create_all()
    yield
    with app.app_context():
        db.session.remove()


@pytest.fixture
def client():
    return app.test_client()


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_create_project_with_owner_email(client):
    payload = {"name": "Sample", "owner_email": "lead@example.com"}
    resp = client.post("/projects", json=payload)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["name"] == "Sample"
    assert data["owner_email"] == "lead@example.com"

    # Verify persistence
    with app.app_context():
        proj = Project.query.filter_by(name="Sample").first()
        assert proj is not None
        assert proj.owner_email == "lead@example.com"


def test_create_project_accepts_legacy_owner(client):
    payload = {"name": "Legacy", "owner": "legacy@example.com"}
    resp = client.post("/projects", json=payload)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["owner_email"] == "legacy@example.com"


def test_create_project_missing_owner_email(client):
    payload = {"name": "NoOwner"}
    resp = client.post("/projects", json=payload)
    assert resp.status_code == 400


def test_list_projects(client):
    client.post("/projects", json={"name": "P1", "owner_email": "a@example.com"})
    client.post("/projects", json={"name": "P2", "owner_email": "b@example.com"})

    resp = client.get("/projects")
    assert resp.status_code == 200
    data = resp.get_json()
    assert len(data) == 2
    assert {p["name"] for p in data} == {"P1", "P2"}


def test_list_tasks_empty(client):
    # Create project
    resp = client.post("/projects", json={"name": "P1", "owner_email": "a@example.com"})
    proj_id = resp.get_json()["id"]

    resp = client.get(f"/api/projects/{proj_id}/tasks")
    assert resp.status_code == 200
    assert resp.get_json() == []


def test_list_tasks_alias_route(client):
    resp = client.post("/projects", json={"name": "P1", "owner_email": "a@example.com"})
    proj_id = resp.get_json()["id"]

    # Use non-API route
    resp = client.get(f"/projects/{proj_id}/tasks")
    assert resp.status_code == 200
    assert resp.get_json() == []
