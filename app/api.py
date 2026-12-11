from pprint import pp
import urllib.request
import urllib.parse
import json
import pycurl
from io import BytesIO
import requests





def search_lrclib(query):
    return f"https://lrclib.net/api/search?q={ query }"

def getLyrics(song_name, artist_name):
    URL = search_lrclib(song_name)
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as response:
        search = json.loads(response.read().decode("utf-8"))
        for song in search:
            print(song['name'])
            print(song['artistName'])

getLyrics("Buffer", "Empty old City")
