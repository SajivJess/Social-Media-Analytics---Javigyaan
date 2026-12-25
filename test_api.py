import requests
import json

# Test the API endpoint
url = "http://localhost:5000/api/search"
payload = {
    "location": {"city": "Chennai"},
    "keywords": ["flood"]
}

print("Testing API endpoint...")
print(f"URL: {url}")
print(f"Payload: {json.dumps(payload, indent=2)}")

try:
    response = requests.post(url, json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"Error: {e}")