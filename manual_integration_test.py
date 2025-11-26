"""
Manual Integration Test Script for Flask Project Manager
This script can be run to manually verify the API after starting the Flask server.
Run this AFTER starting the Flask app with: flask --app app run --debug
"""

import requests
import json
import sys

BASE_URL = "http://127.0.0.1:5000"


class TestRunner:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.tests = []

    def test(self, name, method, endpoint, expected_status, payload=None):
        """Execute a single test."""
        url = f"{BASE_URL}{endpoint}"
        print(f"\n[TEST] {name}")
        print(f"  {method.upper()} {endpoint}")
        
        try:
            if method.lower() == "get":
                response = requests.get(url, timeout=5)
            elif method.lower() == "post":
                response = requests.post(url, json=payload, timeout=5)
            else:
                raise ValueError(f"Unknown method: {method}")
            
            print(f"  Status: {response.status_code} (expected {expected_status})")
            print(f"  Response: {json.dumps(response.json(), indent=2)}")
            
            if response.status_code == expected_status:
                print("  ✓ PASS")
                self.passed += 1
                return response
            else:
                print(f"  ✗ FAIL (got {response.status_code}, expected {expected_status})")
                self.failed += 1
                return response
        
        except requests.exceptions.ConnectionError:
            print(f"  ✗ FAIL - Could not connect to {BASE_URL}")
            print("  Make sure Flask app is running: flask --app app run --debug")
            self.failed += 1
            return None
        except Exception as e:
            print(f"  ✗ FAIL - {str(e)}")
            self.failed += 1
            return None

    def report(self):
        """Print test summary."""
        total = self.passed + self.failed
        print("\n" + "=" * 50)
        print("TEST SUMMARY")
        print("=" * 50)
        print(f"Total Tests: {total}")
        print(f"Passed: {self.passed} ✓")
        print(f"Failed: {self.failed} ✗")
        
        if self.failed == 0:
            print("\n✓ ALL TESTS PASSED!")
            return 0
        else:
            print(f"\n✗ {self.failed} test(s) failed")
            return 1


def main():
    print("=" * 50)
    print("Flask Project Manager - Manual Integration Tests")
    print("=" * 50)
    print(f"\nTarget: {BASE_URL}")
    print("Make sure Flask app is running before proceeding.")
    print("Start app with: flask --app app run --debug\n")
    
    runner = TestRunner()
    
    # Test 1: Health Check
    print("\n--- HEALTH CHECK ---")
    runner.test(
        "Health endpoint returns ok",
        "GET",
        "/health",
        200
    )
    
    # Test 2: List Projects (empty)
    print("\n--- PROJECT OPERATIONS ---")
    runner.test(
        "List projects when empty",
        "GET",
        "/projects",
        200
    )
    
    # Test 3: Create Project
    response = runner.test(
        "Create project with owner field",
        "POST",
        "/projects",
        201,
        {
            "name": "Sample Project",
            "owner": "lead@example.com"
        }
    )
    
    project_id = None
    if response:
        try:
            project_id = response.json()["id"]
            print(f"  Project ID: {project_id}")
        except:
            print("  Warning: Could not extract project ID from response")
    
    # Test 4: Create Project with owner_email (backwards compatibility)
    runner.test(
        "Create project with owner_email field (compatibility)",
        "POST",
        "/projects",
        201,
        {
            "name": "Legacy Project",
            "owner_email": "legacy@example.com"
        }
    )
    
    # Test 5: List Projects (with data)
    runner.test(
        "List projects after creation",
        "GET",
        "/projects",
        200
    )
    
    # Test 6: Create Project without owner (should fail)
    runner.test(
        "Create project without owner (should fail)",
        "POST",
        "/projects",
        400,
        {
            "name": "Incomplete Project"
        }
    )
    
    if project_id:
        # Test 7: List Tasks (empty)
        print("\n--- TASK OPERATIONS ---")
        runner.test(
            "List tasks for project (empty)",
            "GET",
            f"/projects/{project_id}/tasks",
            200
        )
        
        # Test 8: Create Task
        response = runner.test(
            "Create task for project",
            "POST",
            f"/projects/{project_id}/tasks",
            201,
            {
                "title": "Implement user authentication",
                "status": "todo"
            }
        )
        
        # Test 9: Create Task with default status
        runner.test(
            "Create task with default status",
            "POST",
            f"/projects/{project_id}/tasks",
            201,
            {
                "title": "Write documentation"
            }
        )
        
        # Test 10: List Tasks (with data)
        runner.test(
            "List tasks after creation",
            "GET",
            f"/projects/{project_id}/tasks",
            200
        )
        
        # Test 11: Create Task without title (should fail)
        runner.test(
            "Create task without title (should fail)",
            "POST",
            f"/projects/{project_id}/tasks",
            400,
            {
                "status": "in_progress"
            }
        )
        
        # Test 12: Create Task for non-existent project (should fail)
        runner.test(
            "Create task for non-existent project (should fail)",
            "POST",
            "/projects/999/tasks",
            404,
            {
                "title": "Orphan task"
            }
        )
    
    # Print summary
    status = runner.report()
    return status


if __name__ == "__main__":
    sys.exit(main())
