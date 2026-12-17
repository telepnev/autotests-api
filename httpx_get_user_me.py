import httpx

user = {
    "email": "evgen@example.com",
    "password": "evgen123"
}

response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=user)
access_token = response.json()["token"]["accessToken"]

headers = {"Authorization": f"Bearer {access_token}"}
response_body = httpx.get("http://localhost:8000/api/v1/users/me", headers=headers)
print(response_body.status_code)
print(response_body.json())
