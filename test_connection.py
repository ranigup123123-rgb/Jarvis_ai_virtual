
import requests

try:
    response = requests.get(
        "https://api.openai.com/v1/models",
        timeout=15
    )

    print("Status code:", response.status_code)
    print("Connection successful!")

except requests.exceptions.RequestException as e:
    print("Connection failed:", e)
