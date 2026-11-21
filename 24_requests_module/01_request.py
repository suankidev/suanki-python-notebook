import requests



r = requests.get("https://indianexpress.com/")

print(r.text)