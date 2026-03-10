import requests

url = "https://skyscanner44.p.rapidapi.com/search"

querystring = {
    "origin":"BOM",
    "destination":"DEL",
    "departureDate":"2026-04-10",
    "adults":"1"
}

headers = {
    "X-RapidAPI-Key": "9e9b15196cmsha3bcbccb360a346p1e259fjsnbdd37d4613d7",
    "X-RapidAPI-Host": "skyscanner44.p.rapidapi.com"
}

response = requests.get(url, headers=headers, params=querystring)

data = response.json()

print(data)