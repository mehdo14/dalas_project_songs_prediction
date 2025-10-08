import requests

# Search for an artist
url = "https://api.deezer.com/search/artist?q=eminem&limit=2"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    for artist in data["data"]:
        print(f"Artist: {artist['name']} (ID: {artist['id']})")
else:
    print("Error:", response.status_code)
