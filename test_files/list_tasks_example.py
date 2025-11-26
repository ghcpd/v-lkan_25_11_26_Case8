#!/usr/bin/env python3
"""
Example script to list tasks for a project
"""
import os
import requests

url = os.environ.get("BASE_URL", "http://127.0.0.1:5000")
resp = requests.get(f"{url}/projects/1/tasks")
print(resp.status_code, resp.json())
