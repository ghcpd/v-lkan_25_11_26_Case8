import requests

payload = {
    "name": "Sample Project",
    "owner": "lead@example.com"  # Fixed: was "owner_email"
}
response = requests.post("http://127.0.0.1:5000/projects", json=payload)
print(response.json())
print(f"Status code: {response.status_code}")
