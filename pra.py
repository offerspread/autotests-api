import httpx

# response = httpx.get("https://jsonplaceholder.typicode.com/todos/1")
#
# print(response.json())  # Парсим JSON-ответ
# print(response.status_code)  # Парсим статус код


data = {
    "title": "Новая задача",
    "completed": False,
    "userId": 1
}

response = httpx.post("https://jsonplaceholder.typicode.com/todos/1", json=data)
try:
    response.raise_for_status()
except:
    print(f'{response.status_code} - нихуя не найдено')
