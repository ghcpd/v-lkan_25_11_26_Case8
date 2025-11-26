import os
import importlib

import pytest


def setup_module(module):
    # Ensure DB uses in-memory SQLite during tests
    os.environ["DB_URL"] = "sqlite:///:memory:"


def test_health_endpoint():
    import app as app_module
    importlib.reload(app_module)
    client = app_module.app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_create_and_list_project_and_tasks():
    import app as app_module
    importlib.reload(app_module)

    client = app_module.app.test_client()

    # create a project using 'owner' key
    payload = {"name": "Sample Project", "owner": "lead@example.com"}
    resp = client.post("/projects", json=payload)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["id"] == 1
    assert data["name"] == "Sample Project"
    assert data["owner"] == "lead@example.com"

    # list projects
    resp = client.get("/projects")
    projects = resp.get_json()
    assert len(projects) == 1
    assert projects[0]["name"] == "Sample Project"

    # No tasks yet for project
    resp = client.get("/projects/1/tasks")
    assert resp.status_code == 200
    assert resp.get_json() == []

    # Check compatibility path
    resp = client.get("/api/projects/1/tasks")
    assert resp.status_code == 200
    assert resp.get_json() == []


def test_create_project_with_owner_email_alias():
    import app as app_module
    importlib.reload(app_module)
    client = app_module.app.test_client()

    payload = {"name": "Email Project", "owner_email": "owner@example.com"}
    resp = client.post("/projects", json=payload)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["id"] == 1
    assert data["name"] == "Email Project"
    assert data["owner"] == "owner@example.com"
