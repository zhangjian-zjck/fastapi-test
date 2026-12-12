import requests
import json
from datetime import datetime

def main():
    url = "http://localhost:8000/contacts"
    current_datetime = datetime.now().isoformat()
    body = {
        "id": 1,
        "name": "chou",
        "email": "test@test.com",
        "url": "https://example.com",
        "gender": 2,
        "message": "this is a test message",
        "is_enable": True,
        "created_at": current_datetime
    }

    res = requests.post(url, json=body)
    print(res.json())

if __name__ == "__main__":
    main()