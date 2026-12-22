import requests

URL = "https://fake-json-api.mock.beeceptor.com/users"
response = requests.get(url=URL)
print(response.json())