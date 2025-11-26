# example - Demonstrates actual app path usage
import requests
response = requests.get('http://127.0.0.1:5000/projects/1/tasks')
print(response.status_code)
print(response.text)
