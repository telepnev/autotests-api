import httpx

user = {
    "email": "evgen@example.com",
    "password": "evgen123"
}

response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=user)
access_token = response.json()["token"]["accessToken"]
headers = {"Authorization": f"Bearer {access_token}"}

client = httpx.Client(
    base_url="http://localhost:8000",
    headers=headers,
    timeout=100

)

response = client.get("/api/v1/users/me")

print(response.text)
