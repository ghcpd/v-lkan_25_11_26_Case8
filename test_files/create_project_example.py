#!/usr/bin/env python3
"""
Example script to create a project using requests
"""
import os
import requests

url = os.environ.get("BASE_URL", "http://127.0.0.1:5000")
payload = {"name": "Sample Project", "owner": "lead@example.com"}
resp = requests.post(f"{url}/projects", json=payload)
print(resp.status_code, resp.json())
