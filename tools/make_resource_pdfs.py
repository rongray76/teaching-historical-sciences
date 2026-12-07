"""Save a PDF of each classroom resource page. Run after build.py: python3 tools/make_resource_pdfs.py"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from classroom_resources import RESOURCES  # noqa: E402
from classroom_es import SHEETS  # noqa: E402
import elementary_content as ec  # noqa: E402

# Grades K-5 student sheets and the clue detective poster: (page path, PDF name)
ELEM = []
for a in ec.ACTIVITIES:
    ELEM += [(f"elementary/sheets/{a['slug']}.html", f"elementary-{a['slug']}.pdf"),
             (f"elementary/sheets/{a['slug']}-es.html", f"elementary-{a['slug']}-es.pdf")]
ELEM += [("elementary/sheets/clue-detectives-poster.html", "clue-detectives-poster.pdf"),
         ("elementary/sheets/clue-detectives-poster-es.html", "clue-detectives-poster-es.pdf")]

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    for slug, title, pdf, _ in RESOURCES + [(s, t, p, w) for s, _, t, p, w in SHEETS]:
        pg.goto((ROOT / "resources" / f"{slug}.html").as_uri(), wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(600)
        pg.emulate_media(media="print")
        pg.pdf(path=str(ROOT / "downloads" / pdf), format="Letter", print_background=True,
               margin={"top": "0.55in", "bottom": "0.55in", "left": "0.6in", "right": "0.6in"})
        print("wrote", pdf)
    for path, pdf in ELEM:
        pg.emulate_media(media="screen")
        pg.goto((ROOT / path).as_uri(), wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(600)
        pg.emulate_media(media="print")
        pg.pdf(path=str(ROOT / "downloads" / pdf), format="Letter", print_background=True,
               margin={"top": "0.5in", "bottom": "0.5in", "left": "0.6in", "right": "0.6in"})
        print("wrote", pdf)
    b.close()
