# pip3 install requests
import requests
import json

API_KEY_SECRET = "peerconnectc2c_default_secret"
PEERCONNECT_URL = "http://localhost:8080/api/v1/meeting"

headers = {
    "authorization": API_KEY_SECRET,
    "Content-Type": "application/json",
}

response = requests.post(
    PEERCONNECT_URL,
    headers=headers
)

print("Status code:", response.status_code)
data = json.loads(response.text)
print("meeting:", data["meeting"])
