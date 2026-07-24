import requests
from config import API_KEY

def login():
    url = "https://reqres.in/api/login"

    data = {
        "email": "eve.holt@reqres.in",
        "password": "cityslicka"
    }

    headers = {
        "x-api-key": API_KEY
    }

    response = requests.post(url, json=data, headers=headers)
    response.raise_for_status()

    return response.json()["token"]


if __name__ == "__main__":
    token = login()
    print(token)
