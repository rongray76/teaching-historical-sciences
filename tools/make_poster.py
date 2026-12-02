"""Classroom poster of the seven toolkit questions, in English and Spanish, letter and 11x17.

Run: python3 tools/make_poster.py
Writes downloads/toolkit-poster.pdf, toolkit-poster-11x17.pdf, toolkit-poster-es.pdf,
toolkit-poster-es-11x17.pdf, and assets/img/toolkit-poster-thumb.png.
The strategies stay in the book's order and are not numbered: they are not steps.
"""
import pathlib
import re
import subprocess
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from hs_pages import STRATEGIES  # noqa: E402

ES_Q = {
    "hypotheses": "¿Qué más podría explicar esto?",
    "abduction": "¿Qué explicación da cuenta mejor de toda la evidencia?",
    "analogy": "¿A qué se parece esto hoy, y dónde deja de funcionar la comparación?",
    "consilience": "¿Distintos tipos de evidencia apuntan a la misma respuesta?",
    "retrodiction": "Si nuestra explicación es correcta, ¿qué deberíamos encontrar, y dónde?",
    "narrative": "¿Podemos contar una sola historia que encaje con cada pieza, en el orden correcto?",
    "models": "¿Qué modelo conecta esta huella con lo que nos dice, y cómo sabemos que el modelo funciona?",
}
ES_N = {"hypotheses": "Hipótesis de trabajo múltiples", "abduction": "Abducción", "analogy": "Razonamiento por analogía",
        "consilience": "Convergencia de evidencias", "retrodiction": "Retrodicción", "narrative": "Razonamiento narrativo",
        "models": "Inferencia basada en modelos"}
TEXT = {
    "en": dict(title="Seven ways scientists reason about the past",
               sub="When no one was there to see it happen, historical scientists use these strategies. Each one comes with a question to ask.",
               note="These aren't steps. Ask them in any order, and ask them again when new evidence turns up.",
               foot="Teaching the Historical Sciences · teachingthehistoricalsciences.com · Free to copy and adapt for noncommercial use (CC BY-NC 4.0)"),
    "es": dict(title="Siete maneras en que los científicos razonan sobre el pasado",
               sub="Cuando nadie estuvo allí para verlo, los científicos que estudian el pasado usan estas estrategias. Cada una viene con una pregunta.",
               note="No son pasos. Hazlas en cualquier orden, y vuelve a hacerlas cuando aparezca nueva evidencia.",
               foot="Teaching the Historical Sciences · teachingthehistoricalsciences.com · Se puede copiar y adaptar para uso no comercial (CC BY-NC 4.0). Traducción al español."),
}
# One photo per strategy, all public domain: (file under assets/img, CSS object-position)
PHOTOS = {
    "hypotheses": ("remote/usgs-rdj00001-cp.jpg", "50% 60%"),
    "abduction": ("remote/fhwa-82357-f1a-k-pg-boundary-with-hand-for-scale.jpg", "50% 45%"),
    "analogy": ("remote/usgs-sidebar2-drownedforestalaska-1.jpg", "40% 50%"),
    "consilience": ("remote/usgs-sediment-core-with-tsunami-deposit-detail-annotated.jpg", "50% 52%"),
    "retrodiction": ("remote/wiki-tiktaalik-roseae-life-restor.jpg", "50% 65%"),
    "narrative": ("remote/wiki-mitochondria-mammalian-lung-tem.jpg", "40% 40%"),
    "models": ("wmap-9yr-microwave-sky.jpg", "50% 50%; background-size: 150%"),
}
CREDITS = {
    "en": "Photos (public domain): Meteor Crater, D. Roddy, USGS; K-Pg boundary, FHWA; drowned forest, USGS; tsunami sand core, USGS; Tiktaalik, Zina Deretsky, NSF; mitochondria, Louisa Howard; microwave sky, NASA/WMAP.",
    "es": "Fotos (dominio público): Cráter del Meteoro, D. Roddy, USGS; límite K-Pg, FHWA; bosque ahogado, USGS; núcleo con arena de tsunami, USGS; Tiktaalik, Zina Deretsky, NSF; mitocondrias, Louisa Howard; cielo de microondas, NASA/WMAP.",
}
COLORS = ["#9b3d23", "#2b5c8a", "#a8741a", "#4a6b2f", "#1f6f78", "#6b3a5e", "#8a4b2a"]

fav = (ROOT / "favicon.svg").read_text()
MARK = re.sub(r"\s*<rect[^>]*/>", "", fav, count=1)


def html(lang, w, h):
    t = TEXT[lang]
    k = w / 8.5  # scale type with page width
    rows = ""
    for i, s in enumerate(STRATEGIES):
        q = ES_Q[s[0]] if lang == "es" else s[2]
        n = ES_N[s[0]] if lang == "es" else s[1]
        img, pos = PHOTOS[s[0]]
        src = "../assets/img/" + img
        rows += (f'<li style="--c:{COLORS[i]}"><div class="ph" style="background-image:url({src});background-position:{pos}"></div>'
                 f'<div class="tx"><span class="n">{n}</span><span class="q">{q}</span></div></li>')
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&family=Literata:opsz,wght@7..72,400..600&display=swap" rel="stylesheet">
<style>
@page {{ size: {w}in {h}in; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; }}
body {{ width: {w}in; height: {h}in; overflow: hidden; display: flex; flex-direction: column; font-family: Archivo, Arial, sans-serif; color: #1f2a30; background: #fff; }}
.top, .band, .note, .foot {{ flex-shrink: 0; }}
.top {{ background: #1f2a30; color: #fff; padding: {.32*k}in {.5*k}in {.26*k}in; }}
.brand {{ display: flex; align-items: center; gap: {.12*k}in; margin-bottom: {.16*k}in; }}
.brand svg {{ width: {.42*k}in; height: {.42*k}in; }}
.brand span {{ font-size: {11*k}pt; font-weight: 600; color: #d9c49c; }}
h1 {{ font-size: {26*k}pt; line-height: 1.06; font-weight: 800; font-stretch: 108%; max-width: 6.8in; }}
h1 {{ max-width: {7.4*k}in; }}
.sub {{ font-family: Literata, Georgia, serif; font-size: {12*k}pt; line-height: 1.35; color: #d6dde0; margin-top: {.12*k}in; }}
.band {{ display: flex; height: {.11*k}in; }}
.band span {{ flex: 1; }}
ul {{ list-style: none; padding: {.24*k}in {.5*k}in {.04*k}in; flex: 1 1 0; min-height: 0; display: flex; flex-direction: column; gap: {.1*k}in; }}
li {{ flex: 1 1 0; min-height: 0; display: flex; align-items: stretch; background: #f3f0ea; border-radius: {.08*k}in; overflow: hidden; }}
li:nth-child(even) {{ flex-direction: row-reverse; }}
.ph {{ flex: 0 0 {2.45*k}in; background-size: cover; background-color: #0e1a33; border-right: {.11*k}in solid var(--c); }}
li:nth-child(even) .ph {{ border-right: 0; border-left: {.11*k}in solid var(--c); }}
.tx {{ flex: 1; display: flex; flex-direction: column; justify-content: center; gap: {.05*k}in; padding: {.06*k}in {.26*k}in; }}
.n {{ font-size: {19.5*k}pt; line-height: 1.04; font-weight: 800; font-stretch: 106%; color: var(--c); }}
.q {{ font-family: Literata, Georgia, serif; font-size: {12.5*k}pt; line-height: 1.28; color: #1f2a30; }}
.credit {{ padding: {.03*k}in {.5*k}in 0; font-size: {6.3*k}pt; line-height: 1.3; color: #6b777d; flex-shrink: 0; }}
.note {{ margin: {.1*k}in {.5*k}in 0; font-family: Literata, Georgia, serif; font-size: {11*k}pt; color: #4b5860; border-top: 1px solid #d5dad8; padding-top: {.12*k}in; }}
.foot {{ padding: {.04*k}in {.5*k}in {.3*k}in; font-size: {7.5*k}pt; color: #6b777d; }}
</style></head><body>
<div class="top"><div class="brand">{MARK}<span>Teaching the Historical Sciences</span></div>
<h1>{t['title']}</h1><p class="sub">{t['sub']}</p></div>
<div class="band">{''.join(f'<span style="background:{c}"></span>' for c in COLORS)}</div>
<ul>{rows}</ul>
<p class="note">{t['note']}</p>
<p class="credit">{CREDITS[lang]}</p>
<p class="foot">{t['foot']}</p>
</body></html>"""


def main():
    out = ROOT / "poster"
    out.mkdir(exist_ok=True)
    jobs = [("en", 8.5, 11, "toolkit-poster.pdf"), ("en", 11, 17, "toolkit-poster-11x17.pdf"),
            ("es", 8.5, 11, "toolkit-poster-es.pdf"), ("es", 11, 17, "toolkit-poster-es-11x17.pdf")]
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for lang, w, h, name in jobs:
            f = out / name.replace(".pdf", ".html")
            f.write_text(html(lang, w, h), encoding="utf-8")
            pg.goto(f.as_uri(), wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(500)
            pg.pdf(path=str(ROOT / "downloads" / name), width=f"{w}in", height=f"{h}in", print_background=True,
                   margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            print("wrote", name)
        b.close()
    subprocess.run(["pdftoppm", "-png", "-r", "40", "-singlefile", str(ROOT / "downloads/toolkit-poster.pdf"),
                    str(ROOT / "assets/img/toolkit-poster-thumb")], check=True)
    print("wrote assets/img/toolkit-poster-thumb.png")


if __name__ == "__main__":
    main()
