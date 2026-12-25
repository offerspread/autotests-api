import httpx

data = {
    "title": "Новая задача",
    "completed": False,
    "userId": 2
}

with httpx.Client(headers={"xyi": 'my'}) as c:
    response = c.post("https://httpbin.org/post", json=data)
    print(response.status_code)
    print(response.headers)
    print(response.request.headers)
