import requests

headers = {
    "Authorization": "Bearer YOUR_KEY",
    "Content-Type": "application/json"
}

response = requests.get(
    "https://openrouter.ai/api/v1/models",
    headers=headers
)

print(response.status_code)
print(response.text)