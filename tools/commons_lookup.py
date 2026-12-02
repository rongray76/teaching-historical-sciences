"""Look up Wikimedia Commons files: search terms or exact File: titles.

Prints title, license, author, size, URL and description for each hit, so
licenses can be checked before an image is used. Run by the "Look up Commons
images" Action (Claude's workspace can't reach the Commons API directly).
Usage: python tools/commons_lookup.py "search:Pakicetus skeleton" "File:Example.jpg"
"""
import json, re, sys, urllib.parse, urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "TeachingHistoricalSciences/1.0 (ron.gray@nau.edu)"}

def get(params):
    params = {**params, "format": "json", "formatversion": "2"}
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers=UA)
    return json.load(urllib.request.urlopen(req, timeout=30))

def clean(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()[:300]

def info(titles):
    d = get({"action": "query", "titles": "|".join(titles), "prop": "imageinfo",
             "iiprop": "url|size|extmetadata", "iiextmetadatafilter": "LicenseShortName|Artist|ImageDescription|Credit"})
    for p in d["query"]["pages"]:
        ii = (p.get("imageinfo") or [{}])[0]
        m = ii.get("extmetadata", {})
        v = lambda k: clean(m.get(k, {}).get("value", ""))
        print(f"== {p['title']}\n   license: {v('LicenseShortName')} | author: {v('Artist')} | credit: {v('Credit')}\n"
              f"   size: {ii.get('width')}x{ii.get('height')} | url: {ii.get('url')}\n   desc: {v('ImageDescription')}")

for arg in sys.argv[1:]:
    print(f"\n######## {arg}")
    if arg.startswith("search:"):
        d = get({"action": "query", "list": "search", "srsearch": arg[7:], "srnamespace": 6, "srlimit": 15})
        titles = [h["title"] for h in d["query"]["search"]]
    else:
        titles = [arg]
    if titles:
        info(titles)
