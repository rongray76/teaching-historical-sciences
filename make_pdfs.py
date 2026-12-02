"""Render student handouts to PDF. Run after build.py: python3 make_pdfs.py"""
import pathlib
import students
from playwright.sync_api import sync_playwright

root = pathlib.Path(__file__).parent
students.build()
(root / "downloads").mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    for slug in students.STUDENT:
        for suffix in ("", "-es"):
            pg.goto((root / "students" / f"{slug}{suffix}.html").as_uri(), wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(800)
            pg.pdf(path=str(root / "downloads" / f"{slug}-student{suffix}.pdf"), format="Letter", print_background=True, prefer_css_page_size=True)
            print("wrote", slug + suffix)
    b.close()
