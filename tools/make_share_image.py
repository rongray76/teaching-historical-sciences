"""Make the social-media preview image (assets/img/share.jpg, 1200x630).

LinkedIn, Facebook, X and others show this image when someone shares a link to the
site (it's named in each page's og:image tag). Run after tools/make_strata.py.
"""
import pathlib, re
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
mark = re.sub(r"\s*<rect[^>]*/>", "", (ROOT / "favicon.svg").read_text(), count=1)
LAYERS = [("cascadia", "The Cascadia earthquake"), ("scablands", "The Channeled Scablands"),
          ("lion", "The marsupial lion"), ("crater", "Meteor Crater"), ("whales", "How whales got their flippers"),
          ("dinos", "The end of the dinosaurs"), ("mito", "The origin of mitochondria"),
          ("earth", "How old is the Earth?"), ("cosmos", "Big Bang or Steady State?")]
rows = "".join(f'<li><span class="ph" style="background-image:url(../assets/img/strata/{k}.jpg)"></span><span>{n}</span></li>' for k, n in LAYERS)
html = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&family=Literata:opsz,wght@7..72,400..600&display=swap" rel="stylesheet">
<style>
* {{ box-sizing: border-box; margin: 0; }}
body {{ width: 1200px; height: 630px; display: flex; font-family: Archivo, Arial, sans-serif; background: #fff; }}
.left {{ width: 700px; background: #1f2a30; color: #fff; padding: 56px 56px 48px; display: flex; flex-direction: column; }}
.brand {{ display: flex; align-items: center; gap: 16px; }}
.brand svg {{ width: 64px; height: 64px; }}
.brand small {{ display: block; color: #c9b88f; font-size: 20px; }}
.brand b {{ display: block; color: #f3ecda; font-size: 34px; font-weight: 750; line-height: 1.05; }}
h1 {{ font-size: 50px; line-height: 1.08; font-weight: 750; margin-top: 52px; letter-spacing: -0.01em; }}
p {{ font-family: Literata, Georgia, serif; font-size: 22px; line-height: 1.4; color: #d6dde0; margin-top: 22px; }}
.url {{ margin-top: auto; color: #c7a64a; font-size: 26px; font-weight: 700; }}
.right {{ flex: 1; padding: 34px 34px; display: flex; flex-direction: column; justify-content: center; }}
ol {{ list-style: none; padding: 0; border: 2px solid #1f2a30; }}
li {{ display: flex; align-items: center; height: 68px; border-top: 1.5px solid #1f2a30; font-size: 19px; font-weight: 650; color: #1f2a30; }}
li:first-child {{ border-top: 0; }}
.ph {{ width: 120px; height: 100%; background-size: cover; background-position: center; border-right: 1.5px solid #1f2a30; margin-right: 14px; flex: none; }}
</style></head><body>
<div class="left">
  <div class="brand">{mark}<div><small>Teaching the</small><b>Historical Sciences</b></div></div>
  <h1>How can we know what happened when no one was there?</h1>
  <p>Free case studies, activities, and classroom materials for K&ndash;12 science.</p>
  <div class="url">teachingthehistoricalsciences.com</div>
</div>
<div class="right"><ol>{rows}</ol></div>
</body></html>"""
tmp = ROOT / "flyer" / "_share.html"
tmp.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri(), wait_until="networkidle")
    pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(ROOT / "assets" / "img" / "share.jpg"), type="jpeg", quality=88)
    b.close()
tmp.unlink()
print("wrote assets/img/share.jpg")
