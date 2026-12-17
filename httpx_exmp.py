import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/todos/1")
print(response.json())
print(response.status_code)

print("====" * 5)

data = {
    "title": "EVGEN &&&",
    "completed": True,
    "userId": 1,
}

response = httpx.post("https://jsonplaceholder.typicode.com/todos", json=data)
print(response.status_code)
print(response.request.headers)

print("====" * 5)

# Отправка данных в application/x-www-form-urlencoded

data = {"username": "test_user", "password": "123456"}
response = httpx.post("https://httpbin.org/post", data=data)
print(response.request.headers)
print(response.json())  # {'form': {'username': 'test_user', 'password': '123456'}, ...}

headers = {"Authorization": "Bearer ___666"}
response = httpx.get("https://httpbin.org/headers", headers=headers)
print("===" * 2)
print(response.request.headers)
print(response.status_code)

print("====" * 5)

# Метод params добавляет параметры к URL, аналогично ?key=value.

params = {"userId": 1}
# response = httpx.get("https://jsonplaceholder.typicode.com/todos?userId=1")

response = httpx.get("https://jsonplaceholder.typicode.com/todos", params=params)
print(response.status_code)

# Send File

file = {"file": ("example_file.txt", open("example_file.txt", "rb"))}
response = httpx.post("https://httpbin.org/post", files=file)
print(response.status_code)
print(response.json())

# === Работа с сессиями
# Client() может очень много чего в том числе и Переиспользовать сессии !!!

with httpx.Client() as client:
    response_1 = client.get("https://jsonplaceholder.typicode.com/todos/1")
    response_2 = client.get("https://jsonplaceholder.typicode.com/todos/2")

print(response_1.json())
print(response_2.json())

client = httpx.Client(headers={"Authorization": "Bearer ___666"})
response = client.get("https://httpbin.org/get")
print(response.json())

# Работа с ошибками

try:
    response = httpx.get("https://jsonplaceholder.typicode.com/invalid-url")
    response.raise_for_status()  # Вызовет исключение при 4xx/5xx
except httpx.HTTPStatusError as e:
    print(f"Ошибка запроса: {e}")
