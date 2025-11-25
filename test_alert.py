import requests

url = "http://127.0.0.1:5000/alert"
data = {"message": "Help!"}

response = requests.post(url, json=data)
print(response.json())
