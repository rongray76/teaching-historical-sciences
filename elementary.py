"""The In the classroom hub and the Grades K-5 section.

Pages:
  classroom.html                         the hub: a short introduction, then Grades K-5 and Grades 6-12
  elementary/index.html                  Grades K-5 home
  elementary/ngss.html                   K-5 NGSS connections
  elementary/clue-detectives.html        the toolkit in kid language, with a printable poster
  elementary/<slug>.html                 one teacher guide per activity
  elementary/sheets/<slug>[-es].html     printable student sheets (PDF and Word copies in downloads/)
Content lives in elementary_content.py. The grades 6-12 classroom page is classroom-6-12.html (pages.py).
"""
from elementary_content import ACTIVITIES, ACT, FRAMES, IMG, KID, KIDS, NGSS
from pages import glance, table

FOOT_EN = ('Teaching the Historical Sciences &middot; teachingthehistoricalsciences.com &middot; '
           'Free to copy and adapt for noncommercial use (CC BY-NC 4.0).')
FOOT_ES = ('Teaching the Historical Sciences &middot; teachingthehistoricalsciences.com &middot; '
           'Se puede copiar y adaptar libremente para uso no comercial (CC BY-NC 4.0). Traducci&oacute;n al espa&ntilde;ol.')

# Printable sheets: (page path, PDF file in downloads/) for tools/make_resource_pdfs.py
SHEETS = []


def pdf_name(slug, lang):
    return f"elementary-{slug}{'-es' if lang == 'es' else ''}.pdf"


def word_name(slug, lang):
    return f"elementary-{slug}{'-es' if lang == 'es' else ''}.docx"


def _t(x, lang):
    """Pick the language from an (English, Spanish) pair; plain strings pass through."""
    if isinstance(x, tuple):
        return x[1] if lang == "es" else x[0]
    return x


def _img(key, maxh, lang):
    url, alt, alt_es, cr, cr_es = IMG[key]
    es = lang == "es"
    return (f'<figure class="sheet-img"><img src="{url}" alt="{alt_es if es else alt}" style="max-height:{maxh}in">'
            f'<figcaption>{cr_es if es else cr}</figcaption></figure>')


def _blocks(blocks, lang):
    out = ""
    for b in blocks:
        k = b[0]
        if k == "p":
            out += f'<p class="sheet-p">{_t(b[1], lang)}</p>'
        elif k == "q":
            out += f'<p class="sheet-q">{_t(b[1], lang)}</p>'
        elif k == "lines":
            out += f'<div class="write-lines" style="height:{b[1] * 0.345:.2f}in"></div>'
        elif k == "box":
            out += f'<div class="draw-box" style="height:{b[1]}in"><span>{_t(b[2], lang)}</span></div>'
        elif k == "img":
            out += _img(b[1], b[2], lang)
        elif k == "row":
            out += f'<div class="sheet-row"><div>{_blocks(b[1], lang)}</div><div>{_blocks(b[2], lang)}</div></div>'
        elif k == "table":
            head = "".join(f'<th scope="col">{_t(h, lang)}</th>' for h in b[1])
            rows = "".join("<tr>" + "".join(f'<td style="height:{b[3]}in">{_t(c, lang)}</td>' for c in r) + "</tr>" for r in b[2])
            cls = "sheet-table wide-first" if len(b[1]) > 2 else "sheet-table"
            out += f'<table class="{cls}"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>'
    return out


def _cards(blocks, lang):
    for b in blocks:
        if b[0] == "cards":
            return b[1]
    return None


def sheet_html(a, lang):
    es = lang == "es"
    main = [b for b in a["sheet"] if b[0] != "cards"]
    title = a["title_es"] if es else a["title"]
    name = ("Nombre: ________________________________ &nbsp;&nbsp; Fecha: ______________" if es
            else "Name: ________________________________ &nbsp;&nbsp; Date: ______________")
    foot = FOOT_ES if es else FOOT_EN
    html = f"""<section class="template elem-sheet">
  <p class="name-line">{name}</p>
  <h2>{title}</h2>
  {_blocks(main, lang)}
  <p class="tpl-foot">{foot}</p>
</section>"""
    cards = _cards(a["sheet"], lang)
    if cards:
        cells = ""
        for key, head, text in cards:
            img = ""
            if key:
                url, alt, alt_es = IMG[key][:3]
                img = f'<img src="{url}" alt="{alt_es if es else alt}">'
            cells += f'<div class="cut-card">{img}<p class="cc-h">{_t(head, lang)}</p><p>{_t(text, lang)}</p></div>'
        credits = " ".join(IMG[k][4 if es else 3] for k, _h, _t2 in cards if k)
        cut = "Recorta por las l&iacute;neas punteadas." if es else "Cut along the dashed lines."
        html += f"""
<section class="template elem-sheet">
  <h2>{'Tarjetas' if es else 'Cards'}: {title}</h2>
  <p class="sheet-p small">{cut}</p>
  <div class="cut-cards">{cells}</div>
  <p class="tpl-foot">{credits}<br>{foot}</p>
</section>"""
    return html


def _sheet_page(page, a, lang):
    es = lang == "es"
    slug = a["slug"]
    pdf, word = pdf_name(slug, lang), word_name(slug, lang)
    other = "" if es else "-es"
    if es:
        head = f"""<div class="screen-only case-head" lang="es">
  <p class="crumb"><a href="{{r}}es/index.html#primaria">Materiales en espa&ntilde;ol</a> &middot; <a href="{{r}}elementary/{slug}.html" lang="en" hreflang="en">Gu&iacute;a para el docente <span class="es-en">(en ingl&eacute;s)</span></a></p>
  <h1>{a['title_es']}</h1>
  <p class="dek">Hoja del estudiante, para imprimir.</p>
  <p class="res-actions"><a class="button" href="{{r}}downloads/{pdf}">Descargar el PDF</a><a class="button secondary" href="{{r}}downloads/word/{word}">Word (editable)</a><button type="button" class="print-button" onclick="window.print()">Imprimir</button></p>
  <p class="res-es">English: <a href="{{r}}elementary/sheets/{slug}.html" hreflang="en" lang="en">{a['title']}</a></p>
</div>"""
    else:
        head = f"""<div class="screen-only case-head">
  <p class="crumb"><a href="{{r}}elementary/index.html">Grades K&ndash;5</a> &middot; <a href="{{r}}elementary/{slug}.html">Teacher guide</a></p>
  <h1>Student sheet: {a['title']}</h1>
  <p class="dek">Ready to print. The teacher guide has the steps, questions to ask, and what to listen for.</p>
  <p class="res-actions"><a class="button" href="{{r}}downloads/{pdf}">Download the PDF</a><a class="button secondary" href="{{r}}downloads/word/{word}">Word (editable)</a><button type="button" class="print-button" onclick="window.print()">Print this page</button></p>
  <p class="res-es"><span lang="es">En espa&ntilde;ol:</span> <a href="{{r}}elementary/sheets/{slug}{other}.html" hreflang="es" lang="es">{a['title_es']}</a></p>
</div>"""
    path = f"elementary/sheets/{slug}{'-es' if es else ''}.html"
    SHEETS.append((path, pdf))
    body = head + sheet_html(a, lang)
    if es:
        body = f'<div lang="es">{body}</div>'
    page(path, f"{a['title_es'] if es else 'Student sheet: ' + a['title']} | Teaching the Historical Sciences", body,
         section="classroom.html", lang=lang,
         description=("Hoja del estudiante: " + a["title_es"]) if es else f"Printable student sheet for {a['title']}, a grades K-5 activity.")


# ------------------------------------------------------------------ teacher guides

def _kid_links(kids):
    return "<br>".join(f'<a href="{{r}}elementary/clue-detectives.html#{k}">{KID[k][1]}</a>' for k in kids)


def _ngss_links(codes):
    return ", ".join(f'<a href="{{r}}elementary/ngss.html#{c.lower()}">{c}</a>' for c in codes)


def _activity(page, a):
    slug = a["slug"]
    url, alt, _aes, credit, _ces = IMG[a["img"]]
    items = [("Grades", a["grades"]), ("Time", a["time"]), ("NGSS", _ngss_links(a["ngss"])),
             ("Clue detective questions", _kid_links(a["kids"])),
             ("Student sheet", f'<a href="{{r}}downloads/{pdf_name(slug, "en")}">PDF</a> &middot; '
                               f'<a href="{{r}}downloads/word/{word_name(slug, "en")}">Word</a> &middot; '
                               f'<a href="{{r}}elementary/sheets/{slug}.html">web</a><br><span lang="es">En espa&ntilde;ol: '
                               f'<a href="{{r}}downloads/{pdf_name(slug, "es")}" hreflang="es">PDF</a> &middot; '
                               f'<a href="{{r}}downloads/word/{word_name(slug, "es")}" hreflang="es">Word</a> &middot; '
                               f'<a href="{{r}}elementary/sheets/{slug}-es.html" hreflang="es">web</a></span>'),
             ("Background for you", f'<a href="{{r}}{a["case"][0]}">{a["case"][1]}</a>')]
    steps = "".join(f"<li><h3>{h}</h3><p>{t}</p></li>" for h, t in a["steps"])
    ask = "".join(f"<li>{q}</li>" for q in a["ask"])
    listen = "".join(f"<li>{q}</li>" for q in a["listen"])
    further = "".join(f"<li>{q}</li>" for q in a["further"])
    materials = "".join(f"<li>{m}</li>" for m in a["materials"])
    frames = "".join(f"<li>{en}</li>" for en, _es in FRAMES[:4])
    key = ""
    if a.get("key"):
        key = "<h2>Teacher key</h2><p>The key is a starting point for discussion. Accept well-argued disagreements.</p>" + table(
            ["Card", "Usually", "The clue, and what happened"], [[f"<strong>{c}</strong>", u, t] for c, u, t in a["key"]])
    big = "".join(f"<p>{p}</p>" for p in a["big_idea"])
    page(f"elementary/{slug}.html", f"{a['title']} | Grades K–5 | Teaching the Historical Sciences", f"""
<div class="elem-page">
<div class="case-head">
  <p class="crumb"><a href="{{r}}classroom.html">In the classroom</a> &middot; <a href="{{r}}elementary/index.html">Grades K&ndash;5</a></p>
  <h1>{a['title']}</h1>
  <p class="dek">{a['question']}</p>
</div>
<div class="article">
  <div class="body">
    <figure class="case-photo"><img src="{url}" alt="{alt}"><figcaption>{credit}</figcaption></figure>
    <h2>The big idea</h2>
    {big}
    <h2>Materials</h2>
    <ul>{materials}</ul>
    <p class="get-it"><a href="{{r}}elementary/sheets/{slug}.html">Get the student sheet</a> (also in <a href="{{r}}elementary/sheets/{slug}-es.html" hreflang="es">Spanish</a>)</p>
    <h2>Steps</h2>
    <ol class="routines elem-steps">{steps}</ol>
    {key}
    <h2>Questions to ask</h2>
    <ul>{ask}</ul>
    <p>Sentence starters help students put their reasoning into words: </p>
    <ul class="frames">{frames}</ul>
    <h2>What to listen for</h2>
    <ul>{listen}</ul>
    <h2>Connect to the case</h2>
    <p>{a['connect']}</p>
    <h2>Going further</h2>
    <ul>{further}</ul>
  </div>
  {glance(items)}
</div>
</div>
""", section="classroom.html", description=f"{a['blurb']} A free {a['grades'].replace('&ndash;', '-')} activity with a student sheet in English and Spanish.")
    _sheet_page(page, a, "en")
    _sheet_page(page, a, "es")


# ------------------------------------------------------------------ hub pages

def _act_cards(band):
    out = ""
    for a in ACTIVITIES:
        if a["band"] != band:
            continue
        url, alt = IMG[a["img"]][:2]
        out += f"""<li><a href="{{r}}elementary/{a['slug']}.html">
  <img src="{url}" alt="" loading="lazy">
  <span class="ac-meta">{a['grades']} <span class="sep">|</span> {', '.join(a['ngss'])}</span>
  <span class="ac-name">{a['title']}</span>
  <span class="ac-q">{a['blurb']}</span></a></li>"""
    return out


def hub(page):
    """classroom.html: a short introduction, then the two grade bands."""
    page("classroom.html", "In the classroom | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>In the classroom</h1>
  <p class="dek">Historical reasoning isn't a separate unit. It's a way of thinking students can practice from kindergarten through high school, whenever they ask how we know what happened in the past.</p>
</div>
<div class="prose">
  <p>Young children already read traces: crumbs on the table, a muddy paw print by the door. Older students can follow the arguments scientists actually had about a buried earthquake or the end of the dinosaurs. The questions are the same at every age. <em>What else could have happened? Which idea fits all the clues? Do different clues point to the same answer?</em> Those questions come from the <a href="{{r}}toolkit.html">reasoning toolkit</a>, seven strategies historical scientists rely on.</p>
  <p>Choose your grade band. Each has its own materials, routines, and NGSS connections.</p>
</div>
<div class="wrap level-grid">
  <section class="level" aria-labelledby="lv-k5">
    <img src="{IMG['raccoon'][0]}" alt="" loading="lazy">
    <h2 id="lv-k5"><a href="{{r}}elementary/index.html">Grades K&ndash;5</a></h2>
    <p>Hands-on activities built from the site's cases: footprint puzzles, a crater in a pan of flour, whale bones in the desert, and a forest killed by an earthquake. The toolkit in kid language, with a classroom poster. Student sheets in English and Spanish.</p>
    <ul>
      <li><a href="{{r}}elementary/index.html#activities">Nine activities</a></li>
      <li><a href="{{r}}elementary/clue-detectives.html">Clue detective questions</a>: the toolkit for young students</li>
      <li><a href="{{r}}elementary/ngss.html">K&ndash;5 NGSS connections</a></li>
    </ul>
    <p><a class="button" href="{{r}}elementary/index.html">Go to grades K&ndash;5</a></p>
  </section>
  <section class="level" aria-labelledby="lv-612">
    <img src="{{USGS}}thumbnails/image/Grand%20Canyon%20Rocks_0.jpg" alt="" loading="lazy">
    <h2 id="lv-612"><a href="{{r}}classroom-6-12.html">Grades 6&ndash;12</a></h2>
    <p>Nine case studies with student handouts and evidence cards, plus short routines that work with any case: a card sort, retrodiction, model and revise, Trace of the Month, and exit tickets with a rubric.</p>
    <ul>
      <li><a href="{{r}}cases/index.html">Case studies</a></li>
      <li><a href="{{r}}phenomena.html">Phenomena</a> to anchor a lesson or unit, by subject</li>
      <li><a href="{{r}}classroom-6-12.html#teaching-routines">Teaching routines</a> and <a href="{{r}}classroom-6-12.html#ready-to-use-materials">ready-to-use materials</a></li>
      <li><a href="{{r}}classroom-6-12.html#connecting-to-the-ngss">6&ndash;12 NGSS connections</a></li>
    </ul>
    <p><a class="button" href="{{r}}classroom-6-12.html">Go to grades 6&ndash;12</a></p>
  </section>
</div>
<div class="prose">
  <h2>For every grade</h2>
  <ul>
    <li><a href="{{r}}resources/backyard.html">Build a case from your own backyard</a>: every place has traces of its past.</li>
    <li><a href="{{r}}pushback.html">When students push back</a>: responses to common challenges, including evolution and the age of the Earth.</li>
    <li><a href="{{r}}scientific-method.html">What about &ldquo;the scientific method&rdquo;?</a> Where the five steps came from, and what to teach instead.</li>
    <li><a href="{{r}}es/index.html" hreflang="es" lang="es">Materiales en espa&ntilde;ol</a>: every student material in Spanish, gathered on one page.</li>
  </ul>
  <p class="credit">Image credits: {IMG['raccoon'][3]} Grand Canyon rock layers, USGS (public domain).</p>
</div>
""", section="classroom.html",
         description="Teach historical reasoning from kindergarten through high school: activities for grades K-5, and case studies and routines for grades 6-12.")


def elementary_home(page):
    page("elementary/index.html", "Grades K–5 | Teaching the Historical Sciences", f"""
<div class="case-head">
  <p class="crumb"><a href="{{r}}classroom.html">In the classroom</a></p>
  <h1>Grades K&ndash;5</h1>
  <p class="dek">Young children are natural trace readers. These activities help them reason about what happened when no one was watching, and they fit NGSS performance expectations you already teach.</p>
</div>
<div class="hero-image">
  <img src="{IMG['tuba'][0]}" alt="{IMG['tuba'][1]}">
</div>
<div class="prose">
  <p>Ask a first grader who ate the cookies, and they'll point to the crumbs. That's the heart of the historical sciences: reasoning from traces in the present to events in the past that no one saw. Geologists, paleontologists, and astronomers do it with rock layers, fossils, and starlight. Children can do it with footprints, layers in a cup, and a crater in a pan of flour.</p>
  <p>The K&ndash;5 standards ask for this kind of reasoning more often than you might think. Students use fossils as evidence of environments long ago (3-LS4-1), rock layers as evidence of how a landscape changed (4-ESS1-1), and several sources of information to show that some Earth events are fast and others slow (2-ESS1-1). See the <a href="{{r}}elementary/ngss.html">K&ndash;5 NGSS connections</a> for the full list.</p>
  <div class="callout ready">
    <h3>What's here</h3>
    <ul>
      <li><a href="#activities">Nine activities</a>, each with a teacher guide and a one- or two-page student sheet in English and Spanish (PDF and editable Word).</li>
      <li><a href="{{r}}elementary/clue-detectives.html">Clue detective questions</a>: the seven toolkit strategies in kid language, with a classroom poster and sentence starters.</li>
      <li><a href="{{r}}elementary/ngss.html">K&ndash;5 NGSS connections</a>, by grade.</li>
    </ul>
    <p>Each activity is built from one of the site's <a href="{{r}}cases/index.html">case studies</a>. The case pages are written for older students, but they make good background reading for you.</p>
  </div>
</div>
<section class="wrap act-section" id="activities" aria-labelledby="k2-h">
  <h2 id="k2-h">Grades K&ndash;2</h2>
  <p class="act-dek">Short, concrete activities about traces children can see and touch. Start with the clue walk.</p>
  <ul class="act-grid">{_act_cards("k2")}</ul>
  <h2 id="g35-h">Grades 3&ndash;5</h2>
  <p class="act-dek">Real puzzles from the cases, with models, measurements, and clues that have to be weighed against each other.</p>
  <ul class="act-grid">{_act_cards("35")}</ul>
</section>
<div class="prose">
  <h2>Tips for teaching it</h2>
  <ul>
    <li><strong>Notice before you explain.</strong> Ask &ldquo;What do you notice?&rdquo; before &ldquo;What happened?&rdquo; Separating observation from explanation is the first habit of a historical scientist.</li>
    <li><strong>Celebrate the second idea.</strong> &ldquo;What else could have happened?&rdquo; is the most useful question on this site. Make room for it every time, and praise students who change their minds because of a clue.</li>
    <li><strong>Start with three questions.</strong> In grades K&ndash;2, begin with <a href="{{r}}elementary/clue-detectives.html#hypotheses">more than one idea</a>, <a href="{{r}}elementary/clue-detectives.html#analogy">like today</a>, and <a href="{{r}}elementary/clue-detectives.html#consilience">clues that agree</a>. Add the others as students are ready.</li>
    <li><strong>Deep time can wait.</strong> Young children don't need to grasp millions of years. &ldquo;Long, long ago, before there were any people&rdquo; is enough. What matters is the reasoning: before and after, fast and slow, first and last.</li>
    <li><strong>It's fine not to know.</strong> Scientists still argue about parts of every case. &ldquo;We don't know yet, and here's what would help us find out&rdquo; is a great answer.</li>
    <li><strong>Pair it with books.</strong> Nonfiction picture books about fossil hunters, rocks, and animal tracks make good read-alouds before or after an activity. NSTA's yearly lists of the best science trade books for students are a good place to look.</li>
  </ul>
  <p>Questions from families about evolution or the age of the Earth are less common in the early grades, but they come up. Focusing on <em>how</em> scientists know, not only on <em>what</em> they concluded, usually helps. See <a href="{{r}}pushback.html">When students push back</a>.</p>
  <p class="credit">Image credits: {IMG['tuba'][3]} Other images are credited on each activity page.</p>
</div>
""", section="classroom.html",
         description="Free historical-science activities for grades K-5: footprint puzzles, craters, fossils and rock layers, with student sheets in English and Spanish and NGSS connections.")


def ngss_page(page):
    by_grade = {}
    for code, grade, what, acts in NGSS:
        by_grade.setdefault(grade, []).append((code, what, acts))
    names = {"K": "Kindergarten", "2": "Grade 2", "3": "Grade 3", "4": "Grade 4", "5": "Grade 5"}
    sections = ""
    for g in ["K", "1", "2", "3", "4", "5"]:
        if g == "1":
            sections += """<h2 id="grade-1">Grade 1</h2>
  <p>Grade 1 has no performance expectation that asks directly about the past. The K&ndash;2 activities still fit the practices first graders use, such as making observations to compare things and supporting an idea with evidence. The <a href="{r}elementary/clue-walk.html">clue walk</a> and <a href="{r}elementary/mystery-tracks.html">mystery footprints</a> work well in grade 1.</p>"""
            continue
        rows = []
        for code, what, acts in by_grade[g]:
            links = "<br>".join(f'<a href="{{r}}elementary/{s}.html">{ACT[s]["title"]}</a>' for s in acts)
            rows.append([f'<strong id="{code.lower()}">{code}</strong>', what, links])
        sections += f'<h2 id="grade-{g.lower()}">{names[g]}</h2>' + table(["Standard", "What students do", "Activities"], rows, "compare codes")
    page("elementary/ngss.html", "K–5 NGSS connections | Teaching the Historical Sciences", f"""
<div class="case-head">
  <p class="crumb"><a href="{{r}}classroom.html">In the classroom</a> &middot; <a href="{{r}}elementary/index.html">Grades K&ndash;5</a></p>
  <h1>K&ndash;5 NGSS connections</h1>
  <p class="dek">Where reasoning about the past fits the elementary standards, grade by grade.</p>
</div>
<div class="prose">
  <p>The NGSS never use the phrase &ldquo;historical sciences,&rdquo; but several elementary performance expectations ask students to reason from present-day evidence to events no one saw. The tables below list the clearest fits and the activities that address them. The descriptions are summaries; check the full wording of each standard when you plan.</p>
  {sections}
  <h2>The three dimensions</h2>
  <p><strong>Disciplinary core ideas.</strong> The core idea behind most of these standards is the history of planet Earth. In grade 2, it says that some events happen very quickly and others very slowly, over more time than anyone can watch. In grade 4, it adds that patterns of rock layers and fossils reveal how landscapes and environments changed over time.</p>
  <p><strong>Science practices.</strong> In K&ndash;2, students make observations to compare things and back up their ideas with evidence. In grades 3&ndash;5, they construct explanations from evidence and support arguments with evidence, data, or a model. Every activity asks students to do both: say what they notice, then argue for the idea that fits the clues best.</p>
  <p><strong>Crosscutting concepts.</strong> Three show up again and again. <em>Patterns</em>: tracks, layers, and rings repeat in ways that can be read. <em>Cause and effect</em>: every trace has a cause, and students reason back to it. <em>Stability and change</em>: in grades 3&ndash;5, students learn that change can happen at different rates, and is measured as differences over time.</p>
  <p>For middle and high school standards, see the NGSS table on <a href="{{r}}classroom-6-12.html#connecting-to-the-ngss">In the classroom: grades 6&ndash;12</a>.</p>
</div>
""", section="classroom.html",
         description="Where historical reasoning fits the K-5 NGSS, grade by grade, with an activity for each performance expectation.")


ICONS = {
    # simple line icons, drawn on a 48 x 48 grid
    "hypotheses": '<circle cx="12" cy="20" r="7"/><circle cx="24" cy="14" r="7"/><circle cx="36" cy="20" r="7"/><path d="M12 27v6M24 21v12M36 27v6M8 38h32"/>',
    "abduction": '<rect x="8" y="10" width="32" height="28" rx="3"/><path d="m15 24 6 6 12-13"/>',
    "analogy": '<ellipse cx="15" cy="30" rx="6" ry="9"/><circle cx="10" cy="15" r="2.5"/><circle cx="16" cy="13" r="2.5"/><circle cx="21" cy="16" r="2.5"/><circle cx="36" cy="19" r="9"/><path d="M36 6v3M36 29v3M23 19h3M46 19h-3"/>',
    "consilience": '<path d="M6 10 22 22M6 38 22 26M42 10 28 22M42 38 28 26"/><circle cx="25" cy="24" r="4"/>',
    "retrodiction": '<circle cx="20" cy="20" r="11"/><path d="m28 28 12 12"/>',
    "narrative": '<rect x="4" y="16" width="10" height="14" rx="2"/><rect x="19" y="16" width="10" height="14" rx="2"/><rect x="34" y="16" width="10" height="14" rx="2"/><path d="M14 23h5M29 23h5"/>',
    "models": '<path d="M6 36h36M10 36c3-10 7-15 14-15s11 5 14 15"/><path d="M24 4v10m-4-4 4 4 4-4"/>',
}


def _icon(k):
    return (f'<svg class="kid-icon" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>')


def poster_html(lang):
    es = lang == "es"
    title = "Preguntas de detective de pistas" if es else "Clue detective questions"
    sub = ("&iquest;C&oacute;mo podemos saber qu&eacute; pas&oacute; cuando nadie estuvo all&iacute;?" if es
           else "How can we know what happened when no one was there?")
    cells = ""
    for anchor, name, q, name_es, q_es, _what, _start in KIDS:
        cells += f'<li>{_icon(anchor)}<span class="kp-name">{name_es if es else name}</span><span class="kp-q">{q_es if es else q}</span></li>'
    frames = "".join(f"<li>{fes if es else fen}</li>" for fen, fes in FRAMES)
    fh = "Para decirlo" if es else "Say it"
    return f"""<section class="kid-poster">
  <p class="kp-title">{title}</p>
  <p class="kp-sub">{sub}</p>
  <ul class="kp-grid">{cells}</ul>
  <div class="kp-frames"><p>{fh}</p><ul>{frames}</ul></div>
  <p class="kp-foot">teachingthehistoricalsciences.com</p>
</section>"""


def clue_detectives(page):
    rows = []
    for anchor, name, q, name_es, q_es, what, start in KIDS:
        acts = [a for a in ACTIVITIES if anchor in a["kids"]]
        alinks = ", ".join(f'<a href="{{r}}elementary/{a["slug"]}.html">{a["title"]}</a>' for a in acts)
        tag = ' <span class="k2-tag">Start here in K&ndash;2</span>' if start else ""
        rows.append(f"""<li id="{anchor}">{_icon(anchor)}<div>
      <h3>{name}{tag}</h3>
      <p class="kq">&ldquo;{q}&rdquo;</p>
      <p>{what}</p>
      <p class="kmeta">Toolkit strategy: <a href="{{r}}toolkit/{anchor}.html">{_full(anchor)}</a>. <span lang="es">En espa&ntilde;ol: <em>{name_es}</em></span>.{(' Used in: ' + alinks + '.') if alinks else ''}</p>
    </div></li>""")
    frames = "".join(f"<li>{en}</li>" for en, _ in FRAMES)
    page("elementary/clue-detectives.html", "Clue detective questions | Grades K–5 | Teaching the Historical Sciences", f"""
<div class="case-head">
  <p class="crumb"><a href="{{r}}classroom.html">In the classroom</a> &middot; <a href="{{r}}elementary/index.html">Grades K&ndash;5</a></p>
  <h1>Clue detective questions</h1>
  <p class="dek">The seven strategies of the reasoning toolkit, in words young students can use.</p>
</div>
<div class="prose">
  <p>The <a href="{{r}}toolkit.html">reasoning toolkit</a> describes seven strategies historical scientists use to test ideas about the past. Each one comes down to a question. For young students, the questions matter more than the names, so here each strategy has a kid-friendly name and question. The official names are there for you.</p>
  <p>You don't need all seven at once. In grades K&ndash;2, start with the three marked below and add others as students are ready. They aren't steps to follow in order; scientists use them in whatever order the evidence calls for.</p>
  <div class="poster-get">
    <p><strong>Classroom poster:</strong> all seven questions with sentence starters, on one page. <a href="{{r}}downloads/clue-detectives-poster.pdf">PDF</a> &middot; <a href="{{r}}elementary/sheets/clue-detectives-poster.html">web</a><br>
    <span lang="es">En espa&ntilde;ol: <a href="{{r}}downloads/clue-detectives-poster-es.pdf" hreflang="es">PDF</a> &middot; <a href="{{r}}elementary/sheets/clue-detectives-poster-es.html" hreflang="es">web</a></span></p>
  </div>
  <ul class="kid-list">{''.join(rows)}</ul>
  <h2>Sentence starters</h2>
  <p>Post these where students can see them, and model them out loud.</p>
  <ul class="frames">{frames}</ul>
</div>
""", section="classroom.html",
         description="The seven historical reasoning strategies in kid-friendly language for grades K-5, with a printable poster in English and Spanish.")
    for lang in ("en", "es"):
        es = lang == "es"
        path = f"elementary/sheets/clue-detectives-poster{'-es' if es else ''}.html"
        pdf = f"clue-detectives-poster{'-es' if es else ''}.pdf"
        SHEETS.append((path, pdf))
        head = (f"""<div class="screen-only case-head" lang="es"><p class="crumb"><a href="{{r}}es/index.html#primaria">Materiales en espa&ntilde;ol</a></p>
  <h1>P&oacute;ster: preguntas de detective de pistas</h1>
  <p class="res-actions"><a class="button" href="{{r}}downloads/{pdf}">Descargar el PDF</a><button type="button" class="print-button" onclick="window.print()">Imprimir</button></p></div>""" if es else
                f"""<div class="screen-only case-head"><p class="crumb"><a href="{{r}}elementary/clue-detectives.html">Clue detective questions</a></p>
  <h1>Poster: clue detective questions</h1>
  <p class="res-actions"><a class="button" href="{{r}}downloads/{pdf}">Download the PDF</a><button type="button" class="print-button" onclick="window.print()">Print this page</button></p></div>""")
        body = head + poster_html(lang)
        if es:
            body = f'<div lang="es">{body}</div>'
        page(path, ("Póster: preguntas de detective de pistas" if es else "Poster: clue detective questions") + " | Teaching the Historical Sciences",
             body, section="classroom.html", lang=lang,
             description="Póster para el salón con las siete preguntas de detective de pistas." if es else "A classroom poster of the seven clue detective questions for grades K-5.")


def _full(anchor):
    import hs_pages
    return next(s[1] for s in hs_pages.STRATEGIES if s[0] == anchor)


def es_section():
    """The Primaria section of the Spanish landing page."""
    items = ""
    for a in ACTIVITIES:
        g = a["grades"].replace("Grades", "Grados").replace("Grade", "Grado").replace("works in", "sirve en")
        items += (f'<li><a class="es-sheet" href="{{r}}elementary/sheets/{a["slug"]}-es.html">{a["title_es"]}</a> <span class="es-small">({g})</span> '
                  f'<span class="es-links"><a href="{{r}}downloads/{pdf_name(a["slug"], "es")}">PDF</a> &middot; '
                  f'<a href="{{r}}downloads/word/{word_name(a["slug"], "es")}">Word</a> &middot; '
                  f'<a href="{{r}}elementary/{a["slug"]}.html" hreflang="en">gu&iacute;a para el docente <span class="es-en">(en ingl&eacute;s)</span></a></span></li>')
    return f"""<h2 id="primaria">Primaria (kinder a 5.&ordm; grado)</h2>
<p>Actividades cortas y pr&aacute;cticas para estudiantes m&aacute;s peque&ntilde;os: huellas misteriosas, un cr&aacute;ter en una bandeja de harina, huesos de ballena en el desierto y m&aacute;s. Cada una tiene una hoja del estudiante en espa&ntilde;ol (web, PDF y Word).</p>
<div class="es-poster">
  <a href="{{r}}downloads/clue-detectives-poster-es.pdf"><img src="{{r}}assets/img/clue-detectives-poster-es-thumb.png" alt="Miniatura del p&oacute;ster con las siete preguntas de detective de pistas" width="150"></a>
  <div>
    <p><strong>P&oacute;ster: preguntas de detective de pistas.</strong> Las siete estrategias, con palabras para ni&ntilde;os y frases para empezar a hablar.</p>
    <p class="es-links"><a href="{{r}}downloads/clue-detectives-poster-es.pdf">PDF</a> &middot; <a href="{{r}}elementary/sheets/clue-detectives-poster-es.html">web</a></p>
  </div>
</div>
<ul class="es-sheets">{items}</ul>"""


def build(page):
    hub(page)
    elementary_home(page)
    ngss_page(page)
    clue_detectives(page)
    for a in ACTIVITIES:
        _activity(page, a)
