from bs4 import BeautifulSoup
import requests


date = input("what year you would like to travel to in YYYY-MM-DD format")

header = {
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
}

URL = "https://www.billboard.com/charts/hot-100/" + date + "/"

CLASS = "c-title a-font-basic u-letter-spacing-0010 u-max-width-397 lrv-u-font-size-16 lrv-u-font-size-14@mobile-max u-line-height-22px u-word-spacing-0063 u-line-height-normal@mobile-max a-truncate-ellipsis-2line lrv-u-margin-b-025 lrv-u-margin-b-00@mobile-max"

request = requests.get(URL)

soup = BeautifulSoup(request.text, "html.parser")

music = soup.find_all(name="h3", class_=CLASS)

hits = []
for i in range(len(music)):
    song_name = " ".join(music[i].getText().split())
    hits.append(song_name)

CLIENT_ID = "YOUR_CLIENT_ID"
CLIENT_SECRET = "YOUR_CLIENT_SECRET"

from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth

CLIENT_ID = "YOUR_CLIENT_ID"
CLIENT_SECRET = "YOUR_CLIENT_SECRET"
REDIRECT_URI = "https://example.com/callback"
SCOPE = "playlist-modify-private"
USER_ID = "YOUR_USER_ID"

auth_manager = SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope=SCOPE,
    cache_path=".cache-test",
    show_dialog=True
)

sp = Spotify(auth_manager=auth_manager)

song_uris = []
year = date.split("-")[0]
for song in hits:
    result = sp.search(q=f"track:{song} year:{year}", type="track")
    try:
        uri = result["tracks"]["items"][0]["uri"]
        song_uris.append(uri)
    except IndexError:
        print(f"{song} doesn't exist in Spotify. Skipped.")

playlist = sp.user_playlist_create(user=USER_ID, name=f"{date} Billboard 100", public=False)
# print(playlist)

sp.playlist_add_items(playlist_id=playlist["id"], items=song_uris)