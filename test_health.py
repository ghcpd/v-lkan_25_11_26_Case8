import requests

try:
    r = requests.get('http://127.0.0.1:5000/health', timeout=2)
    print('status', r.status_code, r.json())
except Exception as e:
    print('error', type(e).__name__, e)
