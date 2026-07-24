import requests
from config import BASE_URL, EMAIL, PASSWORD

def login():
    url = f"{BASE_URL}/login"

    data = {
        "email": EMAIL,
        "password": PASSWORD
    }

    headers = {
        "x-api-key": "free_user_3GtkPcQ4PVi3LGWxYyh7jALYu21"
    }

    response = requests.post(url, json=data, headers=headers)
    response.raise_for_status()

    token = response.json()["token"]
    return token