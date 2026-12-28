import httpx
from tools.fakers import get_random_email


create_user_payload = {
    "email": get_random_email(),
    "password": "string",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string"
}

# ЗАПРОС №1
create_user_response = httpx.post(
    url="http://localhost:8000/api/v1/users",
    json=create_user_payload, )
create_user_response_data = create_user_response.json()

data_for_auth = {'email': create_user_payload["email"], 'password': create_user_payload["password"]}

# ЗАПРОС №2
auth_response = httpx.post(json=data_for_auth, url="http://localhost:8000/api/v1/authentication/login")
auth_response_data = auth_response.json()

# ЗАПРОС №3
delete_user_response = httpx.delete(f"http://localhost:8000/api/v1/users/{create_user_response_data["user"]['id']}",
                                     headers = {"Authorization": f"Bearer {auth_response_data['token']['accessToken']}"})
print(delete_user_response.status_code)
print(delete_user_response.json())