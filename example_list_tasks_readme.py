# example - Demonstrates README snippet; not a pytest test
import requests
response = requests.get('http://127.0.0.1:5000/api/projects/1/tasks')
print(response.status_code)
print(response.text)
