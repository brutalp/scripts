import requests

session = requests.Session()
data = {"email": "vinkotov@example.com", "password": "1234"}

# Логин
r1 = session.post("https://playground.learnqa.ru/api/user/login", data=data)
print("Login status:", r1.status_code)
print("Cookies in session:", session.cookies.get_dict())
print("Headers:", r1.headers)

token = r1.headers.get("x-csrf-token")
user_id = r1.json().get("user_id")

# Запрос данных
r2 = session.get(
    f"https://playground.learnqa.ru/api/user/{user_id}",
    headers={"X-CSRF-Token": token}
)
print("\nUser Get Status:", r2.status_code)
print("JSON:", r2.json())

r3 = session.get(
    f"https://playground.learnqa.ru/api/user/1",
    headers={"X-CSRF-Token": token}
)

print("\nUser Get Status:", r3.status_code)
print("JSON:", r3.json())
