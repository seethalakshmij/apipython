import requests

url = "https://api.restful-api.dev/objects"

response = requests.get(url)

data = response.json()

print(data)

url = "https://api.restful-api.dev/objects/7"

result = requests.get(url)
results = result.json()

print(results)