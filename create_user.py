import httpx

from tools.fakers import fake_ru

new_user = {
    "email": get_random_email(),
    "password": "123456",
    "lastName": "user01",
    "firstName": "user01",
    "middleName": "user01"
}

response = httpx.post("http://localhost:8000/api/v1/users", json=new_user)
