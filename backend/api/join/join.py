# pip3 install requests
import requests
import json

API_KEY_SECRET = "peerconnectc2c_default_secret"
PEERCONNECT_URL = "http://localhost:8080/api/v1/join"

headers = {
    "authorization": API_KEY_SECRET,
    "Content-Type": "application/json",
}

data = {
    "room": "test",
    "name": "peerconnectc2c",
}

response = requests.post(
    PEERCONNECT_URL,
    headers=headers,
    json=data,
)

print("Status code:", response.status_code)
data = json.loads(response.text)
print("join:", data["join"])
