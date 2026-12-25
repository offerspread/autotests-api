import httpx  # Импортируем нужную бибилотеку

data = {"email": "1@1.com", "password": "1"}

login_response = httpx.post('http://localhost:8000/api/v1/authentication/login', json=data)
login_response_json = login_response.json()

get_user_response = httpx.get("http://localhost:8000/api/v1/users/me", headers={"authorization": f"Bearer {login_response_json["token"]["accessToken"]}"})
get_user_response_json = get_user_response.json()

print(get_user_response.status_code)
print(get_user_response_json)