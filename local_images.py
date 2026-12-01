"""Point pages at local copies of remote images, when a copy exists.

assets/img/remote/manifest.json maps each remote image URL to a file in that folder.
It is written by tools/localize_images.py. Images with no local copy stay remote.
"""
import json
from pathlib import Path

_MANIFEST = Path(__file__).parent / "assets" / "img" / "remote" / "manifest.json"
_MAP = json.loads(_MANIFEST.read_text(encoding="utf-8")) if _MANIFEST.exists() else {}


def localize(html, r):
    for url, name in _MAP.items():
        if url in html:
            html = html.replace(url, f"{r}assets/img/remote/{name}")
    return html
