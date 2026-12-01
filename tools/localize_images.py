"""Download the site's remote images into assets/img/remote/ so the site serves its own copies.

Reads assets/img/remote/sources.txt (URL <tab> local filename), downloads any file that is
missing, shrinks anything wider than 1600 px, and writes assets/img/remote/manifest.json,
which build.py uses to point pages at the local copies. Safe to run again: existing files
are kept. Meant to run in the "Copy images into the site" GitHub Action.
"""
import io
import json
import sys
import time
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "assets" / "img" / "remote"
MAX_W = 1600
# Wikimedia asks automated clients to identify themselves with a descriptive User-Agent.
UA = "TeachingHistoricalSciencesImageCopy/1.0 (+https://www.teachingthehistoricalsciences.com)"


def sources():
    for line in (DIR / "sources.txt").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            url, name = line.split("\t")
            yield url.strip(), name.strip()


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if attempt == 3:
                raise
            print(f"  retrying after error: {e}")
            time.sleep(5 * (attempt + 1))


def save(data, path):
    im = Image.open(io.BytesIO(data))
    if im.width > MAX_W:
        im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
    if path.suffix == ".jpg":
        im.convert("RGB").save(path, "JPEG", quality=85, optimize=True, progressive=True)
    else:
        im.save(path, "PNG", optimize=True)


def main():
    manifest, failed = {}, []
    for url, name in sources():
        path = DIR / name
        if not path.exists():
            print(f"Downloading {name}")
            try:
                save(fetch(url), path)
                time.sleep(1)
            except Exception as e:  # noqa: BLE001
                print(f"  FAILED: {e}")
                failed.append(url)
                continue
        manifest[url] = name
    (DIR / "manifest.json").write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\n{len(manifest)} images local, {len(failed)} failed.")
    for u in failed:
        print("  still remote:", u)
    return 1 if not manifest else 0


if __name__ == "__main__":
    sys.exit(main())
