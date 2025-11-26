# copied tests for tutorial verification (example)

import os
os.environ.setdefault('DB_URL', 'sqlite:///:memory:')
from app import app as flask_app

def run_example():
    client = flask_app.test_client()
    r = client.get('/health')
    print('status', r.status_code, r.json)

if __name__ == '__main__':
    run_example()
