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


###instagram
# url = "https://en.wikipedia.org/wiki/List_of_most-followed_Instagram_accounts"
# req = request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
# html = request.urlopen(req).read()
# page = BeautifulSoup(html, "lxml")

# # Extract all tables
# tables_1 = page.find_all("table", {"class": "wikitable"})
# tables_1
    
# df_inst = pd.read_html(str(tables_1))[1]
# df_inst_up = df_inst[df_inst['Profession/Activity'].str.contains('Musician', case=False, na=False)]

# df_inst_up = df_inst_up.drop(columns=['Profession/Activity'])
# df_inst_up = df_inst_up.drop(columns=['Unnamed: 5'])

# # Optional: reset index
# df_inst_up = df_inst_up.reset_index(drop=True)
# df_inst_up
# df_inst_up["Followers (millions)"] = df_inst_up['Followers (millions)'].astype(float)
# insta_follow = (
#     df_inst_up.groupby("Owner", dropna=True)["Followers (millions)"]
#     .sum()
#     .sort_values(ascending=False))



####twitter/X

# url = "https://en.wikipedia.org/wiki/List_of_most-followed_Twitter_accounts"
# req = request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
# html = request.urlopen(req).read()
# page = BeautifulSoup(html, "lxml")

# # Extract all tables
# tables_2 = page.find_all("table", {"class": "wikitable"})
# df_x = pd.read_html(str(tables_2))[0]
# df_x
# df_x_up = df_x[df_x['Description'].str.contains('Musician', case=False, na=False)]
# df_x_up.drop(columns=['Description'])

# df_x_up = df_x_up.reset_index(drop=True)
# df_x_up
# df_x_up["Followers (millions)"] = df_x_up['Followers (millions)'].astype(float)
# x_follow = (
#     df_x_up.groupby("Owner", dropna=True)["Followers (millions)"]
#     .sum()
#     .sort_values(ascending=False)
# )
# plt.figure(figsize=(10, 6))
# x_follow.plot(kind="bar")
# plt.title("Total X followers")
# plt.xlabel("Artist")
# plt.ylabel("Total followers (Millions)")
# plt.xticks(rotation=45, ha="right")
# plt.tight_layout()
# plt.show()