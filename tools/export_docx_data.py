"""Describe every editable Word document as simple blocks, for tools/make_docx.js.

Run: python3 tools/export_docx_data.py > /tmp/docs.json && node tools/make_docx.js /tmp/docs.json
(or just: python3 tools/make_word_files.py)
"""
import html as _html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import students            # noqa: E402
import cards as cardsmod   # noqa: E402
import classroom_resources as cr  # noqa: E402
import classroom_es as es  # noqa: E402
from PIL import Image      # noqa: E402

WIKI = "https://upload.wikimedia.org/wikipedia/commons/"
USGS = "https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/"
MAP = json.loads((ROOT / "assets/img/remote/manifest.json").read_text())


def local(url):
    url = url.replace("{WIKI}", WIKI).replace("{USGS}", USGS).replace("{r}", "")
    if url in MAP:
        return str(ROOT / "assets/img/remote" / MAP[url])
    url = re.sub(r"^(\.\./)+", "", url)
    return str(ROOT / url)


def runs(s):
    """HTML fragment -> list of {text, b, i}."""
    out = []
    bold = ital = 0
    for tok in re.split(r"(<[^>]+>)", s):
        if not tok:
            continue
        if tok.startswith("<"):
            t = tok.lower()
            if t in ("<strong>", "<b>"): bold += 1
            elif t in ("</strong>", "</b>"): bold -= 1
            elif t in ("<em>", "<i>"): ital += 1
            elif t in ("</em>", "</i>"): ital -= 1
            continue
        text = _html.unescape(tok)
        if text:
            out.append({"text": text, "b": bold > 0, "i": ital > 0})
    return out


def P(s, **kw): return {"t": "p", "runs": runs(s), **kw}
def H1(s): return {"t": "h1", "runs": runs(s)}
def H2(s): return {"t": "h2", "runs": runs(s)}
def H3(s): return {"t": "h3", "runs": runs(s)}
def LINES(n, h=0.32): return {"t": "lines", "n": n, "h": h}
def BULLETS(items): return {"t": "bullets", "items": [runs(x) for x in items]}
def NUMBERS(items): return {"t": "numbers", "items": [runs(x) for x in items]}
BREAK = {"t": "break"}
NAMELINE = {"t": "nameline"}


SMALL = pathlib.Path("/tmp/docx-img")
SMALL.mkdir(exist_ok=True)


def small_copy(path, px):
    """A resized JPEG copy so the Word files stay small."""
    out = SMALL / (pathlib.Path(path).stem + f"-{px}.jpg")
    if not out.exists():
        with Image.open(path) as im:
            im = im.convert("RGB")
            if im.width > px:
                im = im.resize((px, round(im.height * px / im.width)), Image.LANCZOS)
            im.save(out, "JPEG", quality=78, optimize=True)
    return str(out)


def IMG(url, w, maxh=None, caption=None):
    path = small_copy(local(url), 1100 if w > 3 else 500)
    with Image.open(path) as im:
        iw, ih = im.size
    h = w * ih / iw
    if maxh and h > maxh:
        w, h = maxh * iw / ih, maxh
    b = {"t": "image", "path": path, "w": round(w, 3), "h": round(h, 3)}
    if caption:
        b["caption"] = runs(caption)
    return b


def TABLE(head, rows, widths, minh=None, small=False):
    return {"t": "table", "head": [runs(h) for h in head], "rows": [[runs(c) for c in r] for r in rows],
            "widths": widths, "minh": minh, "small": small}


def GRID(cells, cols=2, dashed=True, minh=None):
    return {"t": "grid", "cols": cols, "cells": cells, "dashed": dashed, "minh": minh}


DOCS = []


def doc(file, title, blocks, lang="en", foot=None):
    DOCS.append({"file": file, "title": _html.unescape(re.sub("<[^>]+>", "", title)), "blocks": blocks, "lang": lang, "foot": foot})


# ------------------------------------------------------------------ student handouts (English and Spanish)
for slug in students.STUDENT:
  for lang, suffix in (("en", ""), ("es", "-es")):
    d, clue_list, u = students.handout_data(slug, lang)
    b = [{"t": "nameline", "name": u["name"], "date": u["date"]}, P(u["kicker"], style="kicker"), H1(d["title"]),
         P(d["question"], style="question"), IMG(d["img"], 6.9, maxh=2.2, caption=d["credit"]), H2(u["puzzle"])]
    b += [P(p) for p in d["story"]]
    b += [H2(u["words"])] + [P(f"<strong>{w}:</strong> {m}") for w, m in d["words"]]
    b += [H2(u["first_idea"]), P(u["first_idea_p"]), LINES(2)]
    b += [BREAK, H2(u["clues"]), P(u["clues_p"])]
    b.append(GRID([[H3(f"{u['clue']} {i}: {n}"), P(t, style="clue"), P(f"<strong>{a}</strong>", style="clue"), LINES(2, 0.26 if lang == "es" else 0.28)]
                   for i, (n, t, a) in enumerate(clue_list, 1)], cols=2, dashed=False))
    b += [BREAK, H2(u["weigh"]), P(u["weigh_p"]),
          TABLE([u["th_expl"], u["th_fit"], u["th_nofit"], u["th_still"]],
                [[f"<strong>{n}</strong> {c}", "", "", ""] for n, c in d["explanations"]], [30, 23, 23, 24],
                minh=1.05 if len(d["explanations"]) < 4 else 0.8),
          H2(u["your_expl"]), P(u["your_expl_p"]), P(u["starters"], style="small"), LINES(6),
          BREAK, P(u["teacher_note"], style="note"), H2(u["concluded"])]
    b += [P(p) for p in d["conclusion"]]
    g = d.get("gallery")
    if g:
        b.append(H3(g["title"]))
        b.append(GRID([[IMG(img, 1.55, maxh=0.85 if lang == "en" else 0.7), P(f"<strong><em>{n}</em></strong> {c}", style="small")]
                       for img, n, c in g["items"]], cols=4, dashed=False))
        b.append(P(g["credit"], style="small"))
    b += [H2(u["debated"]), P(d["debated"]), H2(u["think"]), P(u["think_p"]), LINES(4 if lang == "es" else 5)]
    doc(f"{slug}-student{suffix}.docx", d["title"], b, lang=lang, foot=_html.unescape(re.sub("<[^>]+>", "", u["foot"])))

# ------------------------------------------------------------------ card sort
L = "ABCDEFGHIJKLMNOPQR"
names = {"E": "Experimental", "H": "Historical"}
doc("card-sort-historical-or-experimental.docx", "Historical or experimental? A card sort", [
    H1("Historical or experimental? A card sort"),
    H2("How to run it"),
    NUMBERS(["Print the cards (one set per group of three or four) and cut them apart.",
             "Ask groups to sort every card into one of two piles. <strong>Experimental:</strong> the question asks how something works in general, and we can test it by running trials. <strong>Historical:</strong> the question asks about something that happened in the past, and we answer it by reasoning from the traces it left.",
             "Circulate and listen for cards groups argue about. If a group says \"this one is both,\" ask: \"Is the question about something that happened, or about how something works?\" Have them choose a pile and give their reason.",
             "Discuss as a class using the questions below, then share the teacher key. Accept well-argued disagreements."]),
    H3("Discussion questions"),
    BULLETS(["Which card was hardest to place? Why?",
             "What can an experiment do that reasoning from traces can't? What can reasoning from traces do that an experiment can't?",
             "For one historical question, how could scientists test their answer without an experiment? (What traces would they look for?)",
             "Pick a historical card. How could an experiment help answer it, even though it can't replay the event?",
             "Is a historical question less scientific than an experimental one? What would make an answer to either kind trustworthy?"]),
    P("Good for opening a unit, and for surfacing the common idea that experiments are the only real science.", style="small"),
    BREAK, H2("Question cards"), P("Cut along the dashed lines. One set per group.", style="small"),
    GRID([[P(f"<strong>{L[i]}</strong>", style="small"), P(t, style="card")] for i, (t, _, _) in enumerate(cr.CARDS)], cols=3, minh=1.05),
    BREAK, H2("Teacher key"),
    P("Sort by the question, not the tools. Scientists often use experiments to help answer historical questions, but the question is still about the past.", style="small"),
    dict(TABLE(["", "Question", "Pile", "Why"], [[L[i], t, names[k], n] for i, (t, k, n) in enumerate(cr.CARDS)], [4, 30, 14, 52], small=True), tight=True),
])

# ------------------------------------------------------------------ what traces
prompts = []
for s, t, h, e, f in cr.PROMPTS:
    prompts += [H3(t), P(f"<em>If {h}, what traces would we expect to find today?</em>"),
                P(f"<strong>Students might predict:</strong> {e}"), P(f"<strong>What scientists found:</strong> {f}")]
doc("what-traces-would-we-expect.docx", "What traces would we expect to find?", [
    NAMELINE, H1("What traces would we expect to find?"),
    P("<strong>The hypothesis.</strong> If ________________________________________________________________"), LINES(1),
    P("<strong>then today we should find these traces:</strong>"),
    TABLE(["Trace we expect to find", "Where would we look?", "Did scientists find it? (yes / no / not yet)"], [["", "", ""]] * 5, [42, 30, 28], minh=0.55),
    P("<strong>Smoking gun.</strong> Which of your expected traces would be hardest to explain any other way? Why?"), LINES(3),
    P("<strong>Another explanation.</strong> Name a different explanation. Which of your traces would it <em>also</em> predict? Which would it not?"), LINES(3),
    BREAK, H2("Teacher notes: a starting hypothesis for every case"),
    P("Read the hypothesis aloud and give students a few minutes to predict before showing evidence. Their lists don't need to match these. Strong predictions are specific and say where to look. When a prediction fails, as at Meteor Crater, talk about what scientists learned from it.", style="small"),
] + prompts)

# ------------------------------------------------------------------ model, then revise
rounds = []
for title, prompt in [("Model 1: our first idea", "What happened? Draw it. Label what you can't see, and use arrows to show what caused what."),
                      ("Model 2: after new evidence", "What new evidence did you get? Change your drawing to fit it."),
                      ("Model 3: our best explanation now", "What changed this time, and why?")]:
    rounds += [P(f"<strong>{title}</strong>"), P(prompt, style="small"), {"t": "box", "h": 2.0},
               P("Evidence this model explains: _____________________________________________", style="small")]
doc("model-then-revise.docx", "Model, then revise", [
    NAMELINE, H1("Model, then revise"),
    P("The puzzling trace: _____________________________________________________________")] + rounds + [
    P("<strong>Looking back.</strong> Which piece of evidence changed your thinking most? What new evidence would make you change your model again?"), LINES(3),
    BREAK, H2("Teacher notes"), H3("How to run it"),
    NUMBERS(["<strong>Show one puzzling trace,</strong> such as a photo, with no explanation. Students draw Model 1 in pairs. A model here is a labeled drawing that shows what happened and why, including parts no one can see, like ground sinking or a flood upstream.",
             "<strong>Release new evidence</strong> after students commit to a first model. Ask: does your model explain this? If not, what has to change? Students draw Model 2 in the next box. They don't erase Model 1.",
             "<strong>Release a final piece of evidence</strong> and repeat for Model 3. End with a short gallery walk: which models changed the most, and why?"]),
    H3("What to listen for"),
    BULLETS(["Students pointing to specific evidence when they change something (\"We added a tsunami because of the sand layer\").",
             "Students saying which parts of their model they're sure of and which are still guesses.",
             "Students keeping a part of an earlier model that still fits, instead of starting over."]),
    H3("A worked example: Cascadia"),
    NUMBERS(["<strong>Trace:</strong> a photo of the ghost forest along the Copalis River in Washington, with dead cedars standing in a tidal marsh. Common first models: a drought, a disease, a fire, or slowly rising seawater.",
             "<strong>New evidence:</strong> a core of marsh mud showing an old forest soil buried suddenly under tidal mud, with a layer of sand on top. Many students now add the ground dropping all at once, and a wave from the sea.",
             "<strong>New evidence:</strong> tree rings showing the trees died between the 1699 and 1700 growing seasons, and Japanese records of a tsunami in January 1700 with no earthquake felt in Japan. Students connect the coast of Washington to the far side of the Pacific: one giant earthquake."]),
    P("The same three-round pattern works with every case. Use the evidence cards for each case to decide what to release in each round. Rounds matter because some evidence only makes sense once a first model is on the table, what philosopher Adrian Currie calls investigative scaffolding. In the Cascadia example, the Japanese records mean little until students have proposed a sudden drop and a wave. This routine draws on model-based inquiry; for full units built this way, see <em>Model-Based Inquiry in Biology</em> (NSTA Press, 2023).", style="small"),
])

# ------------------------------------------------------------------ trace of the month
half = [P("<strong>Trace of the Month  #____    Name: ______________________________</strong>")]
for q in ["What do you notice?", "What do you think happened? Why?", "What other evidence would help you decide?",
          "After the reveal: what changed in your thinking?"]:
    half += [P(f"<strong>{q}</strong>", style="small"), LINES(2, 0.27)]
tom = [H1("Trace of the Month: response sheet")] + half + [{"t": "cut"}] + half
tom += [BREAK, H1("Trace of the Month: the nine traces"),
        P("Project the photo and the question at the start of the month. Open the reveal at the end of the month.", style="small")]
for i, (mo, img, alt, credit, q, reveal, (href, label), strat) in enumerate(cr.TRACES, 1):
    tom += [H2(f"Trace {i}: {mo}"), IMG(img, 4.2, maxh=2.4, caption=credit), P(f"<strong>{q}</strong>"),
            P("<em>Reveal: what scientists think</em>", style="small")] + [P(p) for p in reveal] + \
           [P(f"Strategy: {strat}. More: teachingthehistoricalsciences.com/{href}", style="small")]
doc("trace-of-the-month.docx", "Trace of the Month", tom)

# ------------------------------------------------------------------ assessment
rub = cr.RUBRIC
tickets = [[P(f"<strong>{s}</strong>"), P(q, style="small"), LINES(3, 0.27), P("Name: ______________   Case: ______________", style="small")] for s, q in cr.TICKETS]
doc("assessing-historical-reasoning.docx", "Assessing historical reasoning", [
    H1("Exit tickets"),
    P("Cut them apart and use one or two at the end of a lesson. Students don't need to use the formal names of the strategies to reason well.", style="small"),
    GRID(tickets[:4], cols=2, minh=4.0), BREAK, GRID(tickets[4:], cols=2, minh=4.0), BREAK,
    H1("Rubric: explaining what happened in the past"),
    P("Use with a written or spoken explanation for any case, such as the \"Your explanation\" section of the student handouts.", style="small"),
    TABLE(["", "4 · Strong", "3 · Developing", "2 · Beginning", "1 · Not yet"], [[f"<strong>{r[0]}</strong>", *r[1:]] for r in rub], [14, 22, 22, 21, 21], small=True),
    P("Strong answers name specific evidence, explain how it connects to the explanation, take alternatives seriously, and acknowledge what remains uncertain. Each case page also lists what a strong answer includes for that case.", style="small"),
    BREAK, H1("Single-point rubric"), NAMELINE,
    P("The middle column describes a strong explanation. Write what's missing on the left and what goes beyond on the right.", style="small"),
    TABLE(["Not there yet: what's missing", "The goal", "Going further: what goes beyond"], [["", f"<strong>{r[0]}</strong>: {r[1]}", ""] for r in rub], [30, 40, 30], minh=1.5, small=True),
])

# ------------------------------------------------------------------ backyard case
by = [H1("Build a case from your own backyard"),
      P("Every place has traces of its past. Use this guide to help students find one near school and investigate it the way historical scientists do."),
      H2("Where to look")]
for h, items in cr.PLACES:
    by += [H3(h), BULLETS(items)]
by += [H2("Six steps"), NUMBERS([f"<strong>{h}.</strong> {t}" for h, t in cr.STEPS]),
       H2("Safety and respect"),
       BULLETS(["Visit only places where you have permission, and keep students away from traffic, cliffs, and unstable banks. Photos and virtual field trips work well too.",
                "In cemeteries, be respectful: no rubbing, climbing, or leaning on stones.",
                "Leave fossils, rocks, and artifacts where you find them in parks and public lands. Archaeological sites and artifacts on public and tribal lands are protected by law.",
                "Places often have Indigenous names and histories. Learn them from local tribal nations' own sources, and treat oral histories as knowledge, not as stories to collect."]),
       BREAK, H1("Our backyard case: planning sheet"), NAMELINE,
       P("<strong>The trace:</strong> ______________________________________________________________"),
       P("<strong>Where it is:</strong> ____________________________________________________________"),
       P("<strong>What we observe</strong> (not what we think caused it)"), LINES(3),
       P("<strong>Our explanations and what each one predicts</strong>"),
       TABLE(["Possible explanation", "If this is true, what else should we find? Where?", "What we found"], [["", "", ""]] * 3, [30, 40, 30], minh=0.9),
       P("<strong>Other evidence we could check</strong> (photos, maps, records, people, processes happening now)"), LINES(2),
       P("<strong>Our best explanation, and what is still uncertain</strong>"), LINES(4),
       BREAK, H1("Backyard case rubric"), NAMELINE,
       P("One row for each step of the investigation. Share it with students at the start so they know what a strong case looks like.", style="small"),
       TABLE(["", "4 · Strong", "3 · Developing", "2 · Beginning", "1 · Not yet"], [[f"<strong>{r[0]}</strong>", *r[1:]] for r in cr.BY_RUBRIC], [14, 22, 22, 21, 21], small=True)]
doc("build-a-backyard-case.docx", "Build a case from your own backyard", by)

# ------------------------------------------------------------------ Spanish student sheets (classroom_es.py)
ES_FOOT = _html.unescape(re.sub("<[^>]+>", "", es.FOOT))
ES_NAME = {"t": "nameline", "name": "Nombre", "date": "Fecha"}


def es_doc(i, blocks):
    slug, en, title, pdf, _ = es.SHEETS[i]
    doc(es.word_name(pdf), title, blocks, lang="es", foot=ES_FOOT)


es_doc(0, [H1("Preguntas para clasificar"), P(es.CARD_NOTE, style="small"),
           GRID([[P(f"<strong>{p}</strong>", style="card")] for p in es.PILES], cols=2, minh=0.45),
           GRID([[P(f"<strong>{L[i]}</strong>", style="small"), P(t, style="card")] for i, t in enumerate(es.CARDS)], cols=3, minh=1.05)])

W = es.WT
wt = [ES_NAME, H1(es.SHEETS[1][2]),
      P(f"<strong>{W['hyp']}.</strong> {W['si']} ________________________________________________________________"), LINES(1),
      P(f"<strong>{W['then']}:</strong>"),
      TABLE(list(W["th"]), [["", "", ""]] * 5, [42, 30, 28], minh=0.55),
      P(f"<strong>{W['gun']}.</strong> {W['gun_q']}"), LINES(3),
      P(f"<strong>{W['other']}.</strong> {W['other_q']}"), LINES(3),
      BREAK, H2(W["list_h"]), P(W["list_p"], style="small")]
for t, h in es.HYP.values():
    wt += [H3(t), P(f"<em>{W['si']} {h}, {W['q']}</em>")]
es_doc(1, wt)

M = es.MR
mr = [ES_NAME, H1(es.SHEETS[2][2]), P(f"{M['trace']} _____________________________________________________________")]
for t, pr in M["rounds"]:
    mr += [P(f"<strong>{t}</strong>"), P(pr, style="small"), {"t": "box", "h": 1.3},
           P(f"{M['ev']} _________________________________________", style="small")]
mr += [P(f"<strong>{M['back']}.</strong> {M['back_q']}"), LINES(2)]
es_doc(2, mr)

T = es.TOM
half = [P(f"<strong>{T['label'].replace('&nbsp;', ' ')}</strong>")]
for q in T["qs"]:
    half += [P(f"<strong>{q}</strong>", style="small"), LINES(2, 0.27)]
tm = [H1(f"La huella del mes: {T['sheet'].lower()}")] + half + [{"t": "cut"}] + half
tm += [BREAK, H1("La huella del mes: las nueve huellas"),
       P("Proyecta la foto y la pregunta al comienzo del mes. Abre la revelaci&oacute;n al final del mes.", style="small")]
for i, (en_t, (alt, credit, q, reveal, label)) in enumerate(zip(cr.TRACES, es.TRACES), 1):
    mo, img, href, strat = en_t[0], en_t[1], en_t[6][0], en_t[7]
    tm += [H2(f"{T['trace']} {i}: {es.MONTHS[mo]}"), IMG(img, 4.2, maxh=2.4, caption=credit), P(f"<strong>{q}</strong>"),
           P(f"<em>{T['reveal']}</em>", style="small")] + [P(p) for p in reveal] + \
          [P(f"{T['strat']}: {es.STRATEGY[strat]}. {T['more']}: teachingthehistoricalsciences.com/{href}", style="small")]
es_doc(3, tm)

A = es.AS
tk = [[P(f"<strong>{es.STRATEGY[s]}</strong>"), P(q, style="small"), LINES(3, 0.27), P(es.TICKET_FOOT.replace("&nbsp;", " "), style="small")]
      for (s, _), q in zip(cr.TICKETS, es.TICKETS)]
es_doc(4, [H1(A["tickets"]), P(A["tickets_p"], style="small"),
           GRID(tk[:4], cols=2, minh=4.0), BREAK, GRID(tk[4:], cols=2, minh=4.0), BREAK,
           H1(A["rubric"]), P(A["rubric_p"], style="small"),
           TABLE(list(es.RUBRIC_HEAD), [[f"<strong>{r[0]}</strong>", *r[1:]] for r in es.RUBRIC], [14, 22, 22, 21, 21], small=True),
           P(A["rubric_end"], style="small"),
           BREAK, H1(A["sp"]), NAMELINE, P(A["sp_p"], style="small"),
           TABLE(list(A["sp_head"]), [["", f"<strong>{r[0]}</strong>: {r[1]}", ""] for r in es.RUBRIC], [30, 40, 30], minh=1.5, small=True)])

B = es.BY
es_doc(5, [ES_NAME, H1(B["title"]),
           P(f"<strong>{B['trace']}</strong> ______________________________________________________________"),
           P(f"<strong>{B['where']}</strong> ____________________________________________________________"),
           P(f"<strong>{B['observe']}</strong>"), LINES(3),
           P(f"<strong>{B['expl']}</strong>"),
           TABLE(list(B["th"]), [["", "", ""]] * 3, [30, 40, 30], minh=0.9),
           P(f"<strong>{B['other']}</strong>"), LINES(2),
           P(f"<strong>{B['best']}</strong>"), LINES(4)])

# ------------------------------------------------------------------ Grades K-5 student sheets (elementary_content.py)
import elementary_content as ec  # noqa: E402

FOOT_EN_K5 = "Teaching the Historical Sciences · teachingthehistoricalsciences.com · Free to copy and adapt for noncommercial use (CC BY-NC 4.0)"
FOOT_ES_K5 = _html.unescape(re.sub("<[^>]+>", "", es.FOOT))


def _k5(x, lang):
    return (x[1] if lang == "es" else x[0]) if isinstance(x, tuple) else x


def _k5_blocks(blocks, lang, width=6.9):
    out = []
    for b in blocks:
        k = b[0]
        if k == "p":
            out.append(P(_k5(b[1], lang)))
        elif k == "q":
            out.append(P(f"<strong>{_k5(b[1], lang)}</strong>"))
        elif k == "lines":
            out.append(LINES(b[1], 0.36))
        elif k == "box":
            out.append({"t": "box", "h": b[1], "label": runs(_k5(b[2], lang))})
        elif k == "img":
            url, alt, alt_es, cr_en, cr_es = ec.IMG[b[1]]
            out.append(IMG(url, width, maxh=b[2], caption=cr_es if lang == "es" else cr_en))
        elif k == "row":
            out.append(GRID([_k5_blocks(b[1], lang, 3.2), _k5_blocks(b[2], lang, 3.2)], cols=2, dashed=False))
        elif k == "table":
            n = len(b[1])
            widths = [36] + [round(64 / (n - 1))] * (n - 1) if n > 2 else [50, 50]
            out.append(TABLE([_k5(h, lang) for h in b[1]], [[_k5(c, lang) for c in r] for r in b[2]], widths, minh=b[3]))
    return out


for a in ec.ACTIVITIES:
    for lang in ("en", "es"):
        name = {"t": "nameline", "name": "Nombre", "date": "Fecha"} if lang == "es" else NAMELINE
        title = a["title_es"] if lang == "es" else a["title"]
        b = [name, H1(title)] + _k5_blocks([x for x in a["sheet"] if x[0] != "cards"], lang)
        cards = next((x[1] for x in a["sheet"] if x[0] == "cards"), None)
        if cards:
            cells = []
            for key, head, text in cards:
                cell = [IMG(ec.IMG[key][0], 3.0, maxh=1.3)] if key else []
                cell += [P(f"<strong>{_k5(head, lang)}</strong>"), P(_k5(text, lang), style="card")]
                cells.append(cell)
            b += [BREAK, H2(("Tarjetas: " if lang == "es" else "Cards: ") + title),
                  P("Recorta por las l&iacute;neas punteadas." if lang == "es" else "Cut along the dashed lines.", style="small"),
                  GRID(cells, cols=2, dashed=True),
                  P(" ".join(ec.IMG[k][4 if lang == "es" else 3] for k, _h, _t in cards if k), style="small")]
        doc(f"elementary-{a['slug']}{'-es' if lang == 'es' else ''}.docx", title, b, lang=lang,
            foot=FOOT_ES_K5 if lang == "es" else FOOT_EN_K5)

json.dump(DOCS, sys.stdout)
