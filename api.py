import requests
from config import BASE_URL, API_KEY

def get_jobs(token):
    headers = {
        "Authorization": f"Bearer {token}",
        "x-api-key": API_KEY
    }

    # Placeholder endpoint for demo; replace with NetBackup jobs endpoint when docs are available
    url = f"{BASE_URL}/users/2"

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    return response.json()