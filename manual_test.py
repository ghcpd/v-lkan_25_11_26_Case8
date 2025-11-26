"""
Manual test to verify the tutorial examples exactly as written in README.md
"""
import requests
import sys

print("=" * 60)
print("Test 1: Creating a Project (from README tutorial)")
print("=" * 60)

# Exact code from README
payload = {
    "name": "Sample Project",
    "owner_email": "lead@example.com"
}

try:
    response = requests.post("http://127.0.0.1:5000/projects", json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    print(f"Expected: {{'id': 1, 'name': 'Sample Project', 'owner_email': 'lead@example.com'}}")
    
    if response.status_code != 200 and response.status_code != 201:
        print(f"ERROR: Expected status 200 or 201, got {response.status_code}")
        sys.exit(1)
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("Test 2: Listing Tasks for a Project (from README tutorial)")  
print("=" * 60)

try:
    # Exact code from README - note the URL path
    response = requests.get("http://127.0.0.1:5000/api/projects/1/tasks")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    if response.status_code != 200:
        print(f"ERROR: Expected status 200, got {response.status_code}")
        sys.exit(1)
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("All manual tutorial tests completed")
print("=" * 60)
