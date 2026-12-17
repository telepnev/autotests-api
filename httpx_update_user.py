import httpx

from tools.fakers import get_random_email

create_user_payload = {
    "email": get_random_email(),
    "password": "123456",
    "lastName": "user01",
    "firstName": "user01",
    "middleName": "user01"
}

response = httpx.post("http://localhost:8000/api/v1/users",
                      json=create_user_payload)
id_user = response.json()['user']['id']

login_user_payload = {
    "email": create_user_payload['email'],
    "password": create_user_payload['password']
}

login_response = httpx.post("http://localhost:8000/api/v1/authentication/login",
                            json=login_user_payload)
access_token = login_response.json()['token']['accessToken']
print(access_token)

update_user_payload = {
    "email": f"new_{create_user_payload['email']}",
    "lastName": "new_lastName",
    "firstName": "new_firstName",
    "middleName": "new_middleName"
}

headers = {"Authorization": f"Bearer {access_token}"}
update_user_response = httpx.patch(
    f"http://localhost:8000/api/v1/users/{id_user}",
    json=update_user_payload, headers=headers)
print(update_user_response.json())
