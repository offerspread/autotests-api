import httpx
from tools.fakers import get_random_email

# Тестовые данные
data = {
    "email": get_random_email(),
    "password": "1",
    "lastName": "Петров",
    "firstName": "Олег",
    "middleName": "Евгеньевич"
}

# Запрос №1 создаение пользователя
create_response = httpx.post("http://localhost:8000/api/v1/users", json=data)
create_response_data = create_response.json()

login_data = {
    "email": data["email"],
    "password": data["password"],
}

# Запрос №2 аунтетификация
login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=login_data)
login_response_data = login_response.json()

# Новоизмененные данные пользователя
new_data = {
    "email": get_random_email(),
    "lastName": "string",
    "firstName": "string",
    "middleName": "string"
}

# Запрос №3
update_response = httpx.patch(f"http://localhost:8000/api/v1/users/{create_response_data['user']['id']}",
                              headers={"Authorization": f"Bearer {login_response_data['token']['accessToken']}"},
                              json=new_data)
update_response_data = update_response.json()

# Итоговый вывод
print(update_response.status_code)
print(update_response_data)