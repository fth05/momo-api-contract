import requests
import json

url = "https://3pf.momo.com.tw/shop/app/info/detail/query/v1"

headers = {
    "content-type": "application/json",
    "rc": "",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

data = {
    "host": "momoshop",
    "data": {
        "entpCode": "TP0007070"
    }
}

response = requests.post(url, headers=headers, json=data)

print(json.dumps(response.json(), indent=4, ensure_ascii=False))