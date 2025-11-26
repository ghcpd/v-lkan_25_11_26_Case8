# example_create_project.py
# This file demonstrates the tutorial snippet; it is not part of the pytest suite.

import requests

payload = {
    "name": "Sample Project",
    "owner_email": "lead@example.com"
}
response = requests.post("http://127.0.0.1:5000/projects", json=payload)
print(response.status_code)
print(response.json())
