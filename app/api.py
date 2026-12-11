from pprint import pp
import urllib.request
import urllib.parse
import json
import pycurl
from io import BytesIO
import requests

URL = "https://lrclib.net/api/search?q=yorushika"

req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req) as response:
    everything = json.loads(response.read().decode("utf-8"))
print(everything[0])
