"""Build the one-page promotional flyer: flyer/flyer.html and flyer/teaching-historical-sciences-flyer.pdf.

Run from the repo root: python3 tools/make_flyer.py  (needs segno and playwright)
"""
import io
import re
import sys
from pathlib import Path

import segno

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from hs_pages import STRATEGIES  # noqa: E402

URL = "https://www.teachingthehistoricalsciences.com"

qr = segno.make(URL, error="m")
buf = io.BytesIO()
qr.save(buf, kind="svg", scale=1, border=0, dark="#1f2a30", xmldecl=False, svgclass="qr")
w = qr.symbol_size(scale=1, border=0)[0]
qrsvg = buf.getvalue().decode().replace("<svg ", f'<svg viewBox="0 0 {w} {w}" ', 1)
qrsvg = re.sub(r' width="\d+" height="\d+"', "", qrsvg, count=1)

fav = (ROOT / "favicon.svg").read_text()
mark = re.search(r"<svg[^>]*>(.*)</svg>", fav, re.S).group(1)
mark = re.sub(r"\s*<rect[^>]*/>", "", mark, count=1)

qs = "".join(f'<li><span class="q">{s[2]}</span><span class="n">{s[1]}</span></li>' for s in STRATEGIES)
LAYERS = [
    ("cascadia", "January 1700", "The Cascadia earthquake", 0.34),
    ("scablands", "18,000 to 15,000 years ago", "The Channeled Scablands", 0.34),
    ("lion", "Until about 40,000 years ago", "The marsupial lion", 0.34),
    ("crater", "About 50,000 years ago", "Meteor Crater", 0.35),
    ("whales", "About 50 million years ago", "How whales got their flippers", 0.35),
    ("dinos", "66 million years ago", "The end of the dinosaurs", 0.36),
    ("mito", "1.5 to 2 billion years ago", "The origin of mitochondria", 0.36),
    ("earth", "About 4.5 billion years ago", "How old is the Earth?", 0.37),
    ("cosmos", "About 13.8 billion years ago", "Big Bang or Steady State?", 0.37),
]
lay = "".join(
    f'<li class="layer {c}" style="height:{h}in"><span class="rock"></span><span class="lab"><span class="age">{a}</span><span class="case">{n}</span></span></li>'
    for c, a, n, h in LAYERS
)
band = "<span></span>" * 8

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="robots" content="noindex">
<title>Teaching the Historical Sciences flyer</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&family=Literata:ital,opsz,wght@0,7..72,400..700;1,7..72,400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/style.css">
<style>
@page {{ size: Letter; margin: 0; }}
html, body {{ margin: 0; padding: 0; background: #fff; }}
.sheet {{ width: 8.5in; height: 11in; box-sizing: border-box; display: flex; flex-direction: column; font-family: var(--font-body); color: var(--ink); overflow: hidden; }}
.top {{ background: var(--ink); color: #f3ecda; padding: .34in .55in .28in; }}
.brand {{ display: flex; align-items: center; gap: .15in; }}
.brand svg {{ width: .58in; height: .58in; }}
.brand .t {{ display: flex; flex-direction: column; font-family: var(--font-head); line-height: 1.02; }}
.brand small {{ font-size: 12.5pt; font-weight: 500; color: #c9b88f; }}
.brand b {{ font-size: 25pt; font-weight: 780; font-stretch: 112%; }}
.top h1 {{ font-family: var(--font-head); font-size: 27pt; line-height: 1.05; font-weight: 780; font-stretch: 108%; margin: .22in 0 .09in; color: #fff; max-width: 6.9in; }}
.top p {{ margin: 0; font-size: 12pt; line-height: 1.4; color: #d6dde0; max-width: 6.7in; }}
.rb {{ display: flex; height: .1in; }}
.rb span {{ flex: 1; }}
.rb span:nth-child(1) {{ background: #6b5a45; }} .rb span:nth-child(2) {{ background: #4a4238; }}
.rb span:nth-child(3) {{ background: #d9c49c; }} .rb span:nth-child(4) {{ background: #e2d8bd; }}
.rb span:nth-child(5) {{ background: #9a9b92; }} .rb span:nth-child(6) {{ background: #c7a64a; flex: .35; }}
.rb span:nth-child(7) {{ background: #3e4a5c; }} .rb span:nth-child(8) {{ background: #1c2340; }}
.mid {{ display: grid; grid-template-columns: 3.05in 1fr; gap: .32in; padding: .24in .55in .16in; flex: 1; min-height: 0; }}
h2 {{ font-family: var(--font-head); font-size: 13.5pt; font-weight: 750; margin: 0 0 .05in; }}
.sub {{ font-size: 9.5pt; color: var(--ink-soft); margin: 0 0 .1in; line-height: 1.35; }}
ol.col {{ list-style: none; margin: 0; padding: 0; border: 1.5px solid var(--ink); }}
ol.col li {{ display: grid; grid-template-columns: .62in 1fr; border-top: 1px solid var(--ink); }}
ol.col li:first-child {{ border-top: 0; }}
ol.col .rock {{ min-height: 0 !important; display: block; }}
ol.col .lab {{ padding: .02in .1in; display: flex; flex-direction: column; justify-content: center; }}
ol.col .age {{ font-family: var(--font-head); font-size: 8pt; color: var(--ink-soft); }}
ol.col .case {{ font-family: var(--font-head); font-weight: 700; font-size: 10.5pt; line-height: 1.15; }}
ul.tk {{ list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--rule); }}
ul.tk li {{ padding: .045in 0; border-bottom: 1px solid var(--rule); display: flex; flex-direction: column; }}
ul.tk .q {{ font-style: italic; font-size: 10.3pt; line-height: 1.24; }}
ul.tk .n {{ font-family: var(--font-head); font-weight: 700; font-size: 8.5pt; color: var(--field-blue); margin-top: .015in; }}
.every {{ margin-top: .11in; }}
.every ul {{ margin: 0; padding-left: .18in; font-size: 10pt; line-height: 1.36; }}
.every li::marker {{ color: #9b8460; }}
.every .plus {{ margin-top: .12in; }}
.foot {{ display: grid; grid-template-columns: 1fr auto; gap: .3in; align-items: center; margin: 0 .55in .4in; padding: .16in .24in; background: #f3ecda; border: 1.5px solid var(--ink); }}
.foot .free {{ font-family: var(--font-head); font-weight: 780; font-size: 16pt; line-height: 1.1; margin: 0 0 .05in; }}
.foot .url {{ font-family: var(--font-head); font-weight: 700; font-size: 14pt; color: var(--field-blue); margin: 0 0 .08in; }}
.foot .who {{ font-size: 9pt; line-height: 1.4; color: var(--ink-soft); margin: 0; }}
.qrbox {{ text-align: center; }}
.qr {{ width: 1.3in; height: 1.3in; display: block; }}
.qrbox span {{ display: block; font-family: var(--font-head); font-size: 8pt; color: var(--ink-soft); margin-top: .04in; }}
</style></head><body><div class="sheet">
<div class="top">
  <div class="brand"><svg viewBox="0 0 32 32" aria-hidden="true">{mark}</svg><span class="t"><small>Teaching the</small><b>Historical Sciences</b></span></div>
  <h1>How can we know what happened when no one was there?</h1>
  <p>Free case studies and classroom materials that teach how geologists, paleontologists, biologists, chemists, and cosmologists reason about the deep past. Case studies for grades 6&ndash;12 and hands-on activities for grades K&ndash;5, built on NGSS science practices.</p>
</div>
<div class="rb">{band}</div>
<div class="mid">
  <div>
    <h2>Nine case studies</h2>
    <p class="sub">Real puzzles, stacked like rock layers from recent to ancient. Each layer is a real trace from its case.</p>
    <ol class="col">{lay}</ol>
    <div class="every">
      <h2>In every case</h2>
      <ul>
        <li>A four-page student handout (PDF)</li>
        <li>Printable evidence cards and blank charts</li>
        <li>Competing explanations, side by side</li>
        <li>Free videos and podcasts to go with it</li>
      </ul>
    </div>
  </div>
  <div>
    <h2>The reasoning toolkit</h2>
    <p class="sub">Seven strategies scientists use when they can't rerun the past, each with a question students learn to ask.</p>
    <ul class="tk">{qs}</ul>
    <div class="every">
      <h2>Plus, for any unit</h2>
      <ul>
        <li>A card sort, exit tickets, and a rubric</li>
        <li>Trace of the Month: a photo puzzle for each school month</li>
      </ul>
    </div>
  </div>
</div>
<div class="foot">
  <div>
    <p class="free">Free to use and adapt. No sign-up.</p>
    <p class="url">teachingthehistoricalsciences.com</p>
    <p class="who">Created by Ron Gray, Northern Arizona University, a science teacher educator and former middle school science teacher. Questions or ideas: ron.gray@nau.edu</p>
  </div>
  <div class="qrbox">{qrsvg}<span>Scan to visit</span></div>
</div>
</div></body></html>"""

out = ROOT / "flyer"
out.mkdir(exist_ok=True)
(out / "flyer.html").write_text(html, encoding="utf-8")

from playwright.sync_api import sync_playwright  # noqa: E402

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto((out / "flyer.html").as_uri())
    pg.wait_for_timeout(1500)
    over = pg.evaluate("document.querySelector('.sheet').scrollHeight - document.querySelector('.sheet').clientHeight")
    if over > 0:
        print(f"WARNING: content overflows the page by {over}px")
    pg.pdf(path=str(out / "teaching-historical-sciences-flyer.pdf"), format="Letter", print_background=True,
           margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
    b.close()
print("Wrote flyer/teaching-historical-sciences-flyer.pdf")
