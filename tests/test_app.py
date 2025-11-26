import os
import sys
import json

# allow importing the app module when running tests from the tests/ dir
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# Ensure DB_URL is set before importing app so models initialize correctly
os.environ.setdefault('DB_URL', 'sqlite:///:memory:')

from app import app as flask_app


def test_health():
    client = flask_app.test_client()
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json == {'status': 'ok'}


def test_create_and_list_project():
    client = flask_app.test_client()

    # create a project
    payload = {'name': 'T1', 'owner': 'lead@example.com'}
    r = client.post('/projects', json=payload)
    assert r.status_code == 201
    data = r.get_json()
    assert data['name'] == 'T1'
    assert data['owner'] == 'lead@example.com'
    pid = data['id']

    # list projects
    r = client.get('/projects')
    assert r.status_code == 200
    found = [p for p in r.get_json() if p['id'] == pid]
    assert len(found) == 1

    # list tasks for project -> empty list
    r = client.get(f'/projects/{pid}/tasks')
    assert r.status_code == 200
    assert r.get_json() == []

    # API compatibility endpoints should also work
    r = client.get('/api/projects')
    assert r.status_code == 200
    found = [p for p in r.get_json() if p['id'] == pid]
    assert len(found) == 1

    r = client.get(f'/api/projects/{pid}/tasks')
    assert r.status_code == 200
    assert r.get_json() == []
