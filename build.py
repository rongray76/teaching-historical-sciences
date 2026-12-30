"""Builds the site's HTML pages from the content below.

Run:  python3 build.py
Each page shares the same header, navigation and footer.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
WIKI = "https://upload.wikimedia.org/wikipedia/commons/"
USGS = "https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/"

NAV = [
    ("historical-sciences.html", "What are the historical sciences?"),
    ("toolkit.html", "Reasoning toolkit"),
    ("cases/index.html", "Case studies"),
    ("classroom.html", "In the classroom", [("classroom.html", "Overview"), ("elementary/index.html", "Grades K&ndash;5"),
                                            ("classroom-6-12.html", "Grades 6&ndash;12"), ("phenomena.html", "Phenomena")]),
    ("many-ways.html", "Indigenous knowledge"),
    ("reading.html", "Readings"),
    ("books.html", "Books"),
    ("about.html", "About"),
]


SITEMAP = []  # canonical URLs of every built page, for sitemap.xml


def page(path, title, body, section=None, description="", lang="en"):
    depth = path.count("/")
    r = "../" * depth
    nav_items = []
    for href, label, *sub in NAV:
        current = ' aria-current="page"' if href == (section or path) else ""
        if sub:
            here = ' aria-current="page"'
            subs = "".join(f'<li><a href="{r}{h}"{here if h == path else ""}>{t}</a></li>' for h, t in sub[0])
            nav_items.append(f'<li class="has-sub"><a href="{r}{href}"{current}>{label}</a><ul class="sub">{subs}</ul></li>')
        else:
            nav_items.append(f'<li><a href="{r}{href}"{current}>{label}</a></li>')
    nav_items.append('<li class="nav-search"><button type="button" class="search-toggle" aria-haspopup="dialog" aria-controls="search-dialog">'
                     '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/>'
                     '<path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>Search</button></li>')
    lang_link = (f'<a class="lang-link" href="{r}index.html" hreflang="en" lang="en">English</a>' if path.startswith("es/")
                 else f'<a class="lang-link" href="{r}es/index.html" hreflang="es" lang="es">Espa&ntilde;ol</a>')
    indexed = not (path.endswith("-cards.html") or path == "404.html" or lang != "en" or "/sheets/" in path)
    from html import escape as _esc
    _url = "https://www.teachingthehistoricalsciences.com/" + ("" if path == "index.html" else path.removesuffix("index.html"))
    if path != "404.html":
        SITEMAP.append(_url)
    _desc = _esc(description or "Free case studies, a reasoning toolkit, and classroom materials for teaching how scientists reconstruct the past, for grades K-12.")
    html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-K5TQX6VM"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Teaching the Historical Sciences">
<meta property="og:title" content="{_esc(title)}">
<meta property="og:description" content="{_desc}">
<meta property="og:url" content="{_url}">
<meta property="og:image" content="https://www.teachingthehistoricalsciences.com/assets/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Teaching the Historical Sciences: How can we know what happened when no one was there? Nine case studies shown as photo layers.">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&family=Literata:ital,opsz,wght@0,7..72,400..700;1,7..72,400..700&display=swap" rel="stylesheet">
<link rel="icon" href="{r}favicon.ico?v=2" sizes="any">
<link rel="icon" href="{r}favicon.svg?v=2" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png?v=2">
<link rel="stylesheet" href="{r}assets/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="inner">
    <a class="site-name" href="{r}index.html"><svg class="site-mark" width="40" height="40" viewBox="0 0 32 32" aria-hidden="true"><path fill="#d9c49c" d="M16 3.6C9 3.6 4.8 7.2 4.8 11.4L5.2 18.2 8.3 13.4C8.6 18.4 9.4 23 10.9 25.6 12.2 27.8 14 28.8 16 28.8S19.8 27.8 21.1 25.6C22.6 23 23.4 18.4 23.7 13.4L26.8 18.2 27.2 11.4C27.2 7.2 23 3.6 16 3.6Z"/> <path fill="#9b8460" d="M16 4.9C14 4.9 12.6 6.5 12.6 8.6 12.6 10 13.1 11.2 13.6 12.2 13.6 18 14.2 23 15 26.2 15.3 27.2 16.7 27.2 17 26.2 17.8 23 18.4 18 18.4 12.2 18.9 11.2 19.4 10 19.4 8.6 19.4 6.5 18 4.9 16 4.9Z"/> <path d="M6.2 12.9Q16 15.2 25.8 12.9" fill="none" stroke="#1f2a30" stroke-width="1.1"/> <g fill="none" stroke="#1f2a30" stroke-width="1" stroke-linecap="round"><path d="M8.90 16 Q11.2 15.5 13.4 15.8 M23.10 16 Q20.8 15.5 18.6 15.8"/><path d="M9.25 18.6 Q11.2 18.1 13.4 18.400000000000002 M22.75 18.6 Q20.8 18.1 18.6 18.400000000000002"/><path d="M9.60 21.2 Q11.2 20.7 13.4 21.0 M22.40 21.2 Q20.8 20.7 18.6 21.0"/><path d="M9.95 23.8 Q11.2 23.3 13.4 23.6 M22.05 23.8 Q20.8 23.3 18.6 23.6"/></g></svg><span class="site-title"><small>Teaching the</small> Historical Sciences</span></a>
    {lang_link}
    <nav class="site-nav" aria-label="Main">
      <ul>{''.join(nav_items)}</ul>
    </nav>
  </div>
  <div class="site-band" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div>
</header>
<main id="main"{' data-pagefind-body' if indexed else ''}>
{body.replace('{r}', r).replace('{USGS}', USGS).replace('{WIKI}', WIKI)}
</main>
<footer class="site-footer">
  <div class="inner">
    <p>Teaching the Historical Sciences was created by Ron Gray, a science teacher educator at Northern Arizona University and a former middle school science teacher. All materials are free for teachers to use and adapt. Questions or suggestions? Email <a href="mailto:ron.gray@nau.edu">ron.gray@nau.edu</a>. <a href="{r}about.html">About this site</a>.</p>
    <p class="license">Text and classroom materials on this site are licensed under <a href="https://creativecommons.org/licenses/by-nc/4.0/" rel="license">Creative Commons Attribution-NonCommercial 4.0</a>: you may copy, adapt, and share them for noncommercial purposes with credit to Teaching the Historical Sciences. Images are credited on each page and keep their own licenses.</p>
  </div>
</footer>
<dialog id="search-dialog" class="search-dialog" aria-labelledby="search-title">
  <div class="sd-head"><h2 id="search-title">Search the site</h2><button type="button" class="sd-close" aria-label="Close search">&times;</button></div>
  <div id="site-search"></div>
  <noscript><p>Search needs JavaScript.</p></noscript>
</dialog>
<script>
(function () {{
  var dlg = document.getElementById('search-dialog'), loaded = false;
  function load() {{
    if (loaded) return; loaded = true;
    var css = document.createElement('link'); css.rel = 'stylesheet'; css.href = '{r}pagefind/pagefind-ui.css'; document.head.appendChild(css);
    var js = document.createElement('script'); js.src = '{r}pagefind/pagefind-ui.js';
    js.onload = function () {{
      new PagefindUI({{ element: '#site-search', bundlePath: '/pagefind/', showImages: false, showSubResults: true, autofocus: true,
        translations: {{ placeholder: 'Search cases, the toolkit, classroom materials...' }} }});
    }};
    document.body.appendChild(js);
  }}
  function open() {{ load(); if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', ''); var i = dlg.querySelector('input'); if (i) i.focus(); }}
  document.querySelectorAll('.search-toggle').forEach(function (b) {{ b.addEventListener('click', open); }});
  dlg.querySelector('.sd-close').addEventListener('click', function () {{ dlg.close(); }});
  dlg.addEventListener('click', function (e) {{ if (e.target === dlg) dlg.close(); }});
}})();
// Touch screens can't hover, so a tap opens and closes the menu dropdown.
(function () {{
  var item = document.querySelector('.site-nav .has-sub'); if (!item) return;
  var link = item.querySelector('a'), noHover = window.matchMedia('(hover: none)'), pointer = '';
  function set(open) {{ item.classList.toggle('open', open); link.setAttribute('aria-expanded', open); }}
  if (noHover.matches) set(false);
  document.addEventListener('pointerdown', function (e) {{
    pointer = e.pointerType;
    if (!item.contains(e.target)) item.classList.contains('open') && set(false);
  }});
  link.addEventListener('click', function (e) {{
    var touch = noHover.matches || pointer === 'touch' || pointer === 'pen'; pointer = '';
    if (!touch || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault(); set(!item.classList.contains('open'));
  }});
  document.addEventListener('keydown', function (e) {{ if (e.key === 'Escape' && item.classList.contains('open')) {{ set(false); link.focus(); }} }});
  window.addEventListener('pagehide', function () {{ if (item.classList.contains('open')) set(false); }});
}})();
</script>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    from local_images import localize
    html = localize(html, r)
    out.write_text(html, encoding="utf-8")


def stub(path, title, section=None):
    page(path, f"{title} | Teaching the Historical Sciences", f"""
<div class="stub">
  <h1>{title}</h1>
  <p>This page is being moved over from the original site and will be here soon.</p>
  <p><a href="{{r}}index.html">Back to the home page</a></p>
</div>
""", section=section)


# ---------------------------------------------------------------- Home

STRATA = """
<figure class="column-figure">
  <ol class="strata" aria-label="Case studies, from most recent to oldest">
    <li><a class="layer today" href="{r}historical-sciences.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">Today</span><span class="case">How scientists read the traces</span></span></a></li>
    <li><a class="layer cascadia" href="{r}cases/cascadia.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">January 1700</span><span class="case">The Cascadia earthquake</span></span></a></li>
    <li><a class="layer scablands" href="{r}cases/scablands.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">18,000 to 15,000 years ago</span><span class="case">The Channeled Scablands</span></span></a></li>
    <li><a class="layer lion" href="{r}cases/marsupial-lion.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">Until about 40,000 years ago</span><span class="case">The marsupial lion</span></span></a></li>
    <li><a class="layer crater" href="{r}cases/meteor-crater.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">About 50,000 years ago</span><span class="case">Meteor Crater</span></span></a></li>
    <li><a class="layer whales" href="{r}cases/whales.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">About 50 million years ago</span><span class="case">How whales got their flippers</span></span></a></li>
    <li><a class="layer dinos" href="{r}cases/dinosaurs.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">66 million years ago</span><span class="case">The end of the dinosaurs</span></span></a></li>
    <li><a class="layer mito" href="{r}cases/mitochondria.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">1.5 to 2 billion years ago</span><span class="case">The origin of mitochondria</span></span></a></li>
    <li><a class="layer earth" href="{r}cases/age-of-earth.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">About 4.5 billion years ago</span><span class="case">How old is the Earth?</span></span></a></li>
    <li><a class="layer cosmos" href="{r}cases/big-bang.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">About 13.8 billion years ago</span><span class="case">Big Bang or Steady State?</span></span></a></li>
  </ol>
  <figcaption>The case studies, stacked like rock layers: the deeper you go, the further back in time. Each layer shows a real trace from its case. Choose a layer to open it.</figcaption>
</figure>
"""

def _toolkit_band():
    from hs_pages import STRATEGIES
    from case_reasoning import REASONING
    items = ""
    for s in STRATEGIES:
        anchor, name, question = s[0], s[1], s[2]
        n = sum(1 for _, (spot, cards, _n) in REASONING.items() if any(a == anchor for a, _t in cards))
        items += (f'\n    <li><a href="{{r}}toolkit/{anchor}.html"><span class="tk-q">{question}</span>'
                  f'<span class="tk-name">{name}</span><span class="tk-n">Used in {n} of {len(REASONING)} cases</span></a></li>')
    return f"""
<section class="toolkit-band" aria-labelledby="toolkit-h">
  <div class="wrap">
    <div class="tk-head">
      <h2 id="toolkit-h">The reasoning toolkit</h2>
      <p>Historical scientists can't rerun the past, so they rely on a set of reasoning strategies to test their ideas. These seven are the heart of this site. Each one comes with a question students can learn to ask, and every case study shows which strategies it uses.</p>
    </div>
    <ol class="tk-grid">{items}
    <li class="tk-more"><a href="{{r}}toolkit.html"><span class="tk-q">See all seven, with examples, classroom ideas, and pitfalls to watch for</span><span class="tk-name">Open the toolkit</span></a></li>
    </ol>
  </div>
</section>
"""

TOOLKIT_BAND = _toolkit_band()

import books  # noqa: E402
page("index.html", "Teaching the Historical Sciences", f"""
<section class="hero">
  <div class="intro">
    <h1>How can we know what happened when no one was there?</h1>
    <p class="lede">How scientists reconstruct the past from the traces it left behind, and how to teach the reasoning strategies that make it work.</p>
    <p class="offer">A reasoning toolkit, free case studies with student handouts and evidence cards for <span class="nowrap">grades 6–12</span>, and hands-on activities for <span class="nowrap">grades K–5</span>.</p>
    <p class="actions"><a class="button" href="{{r}}toolkit.html">Open the reasoning toolkit</a><a class="button secondary" href="{{r}}cases/index.html">Browse the cases</a></p>
    <p class="start-link">New here? <a href="{{r}}start-here.html">Start here</a> for a short path to your first lesson.</p>
    <p>Along the Washington coast stand forests of dead cedar trees, killed all at once when the land suddenly dropped and seawater rushed in. In Japan, records from January 1700 describe a tsunami that arrived with no earthquake felt anywhere nearby. In the cells of every plant and animal are tiny structures with their own DNA, strikingly similar to bacteria.</p>
    <p>No one watched these events unfold. Yet scientists have pieced together what happened, with remarkable confidence. They didn't do it with controlled experiments. They did it by reading the traces the past left behind, testing competing explanations, and looking for independent lines of evidence that point to the same answer. That's the work of the historical sciences.</p>
  </div>
  {STRATA}
</section>
{TOOLKIT_BAND}
<section class="wrap inside" aria-labelledby="inside-h">
  <h2 id="inside-h">Inside every case</h2>
  <p class="inside-dek">Each case follows a real scientific puzzle the way scientists worked it out, so students can reason through it themselves.</p>
  <ol class="inside-steps">
    <li><h3>The puzzle</h3><p>A strange observation that needs explaining, told as a story students can follow.</p></li>
    <li><h3>The traces</h3><p>The clues the past left behind, one card per line of evidence.</p></li>
    <li><h3>Competing explanations</h3><p>The hypotheses scientists actually argued over, and why most were ruled out.</p></li>
    <li><h3>The evidence, converging</h3><p>A map showing how evidence from different fields points to one answer.</p></li>
    <li><h3>The reasoning</h3><p>The toolkit strategies the scientists used, with one or two in the spotlight.</p></li>
    <li><h3>In the classroom</h3><p>A ready-to-print student handout, evidence cards, and blank charts.</p></li>
  </ol>
  <p class="inside-link"><a href="{{r}}cases/cascadia.html">See a full example: the Cascadia earthquake</a></p>
</section>

<section class="band" aria-label="Where to start">
  <div class="wrap paths">
    <div class="path">
      <img src="{USGS}thumbnails/image/trilobite%201.jpg" alt="A trilobite fossil next to a centimeter scale">
      <h2><a href="{{r}}historical-sciences.html">Learn the ideas</a></h2>
      <p>How do geologists, paleontologists, evolutionary biologists, and cosmologists build knowledge about the past? Start with what the historical sciences are, then dig into the <a href="{{r}}toolkit.html">reasoning toolkit</a>.</p>
    </div>
    <div class="path">
      <img src="https://upload.wikimedia.org/wikipedia/commons/0/0c/Mitochondria,_mammalian_lung_-_TEM.jpg" alt="Electron micrograph of two mitochondria with folded inner membranes">
      <h2><a href="{{r}}cases/index.html">Explore the cases</a></h2>
      <p>From an ancient cellular partnership to a buried earthquake, follow real scientific puzzles from first clue to well-supported explanation.</p>
    </div>
    <div class="path">
      <img src="{USGS}thumbnails/image/wardlaw_nmnh.jpg" alt="A scientist showing a drawer of fossil specimens to two students">
      <h2><a href="{{r}}classroom.html">Teach it</a></h2>
      <p>Activities for <a href="{{r}}elementary/index.html">grades K&ndash;5</a>, and routines, NGSS connections, and assessment ideas for <a href="{{r}}classroom-6-12.html">grades 6&ndash;12</a>, to help your students reason about the past the way scientists do.</p>
    </div>
  </div>
</section>


{books.home_band()}
<section class="wrap feature">
  <figure>
    <img src="{USGS}thumbnails/image/rdj00001_cp.jpg" alt="Aerial view of Meteor Crater, a large bowl-shaped crater in the Arizona desert">
    <figcaption>Meteor Crater, Arizona. Photo: D. Roddy, USGS (public domain).</figcaption>
  </figure>
  <div>
    <h2>Science is bigger than the experiment</h2>
    <p>Ask students how science works and most will describe the same thing: form a hypothesis, run a controlled experiment, repeat. That picture fits much of chemistry and physics. But geology, evolutionary biology, paleontology, climate science, and cosmology often study events that happened once, long ago, and can't be rerun in a lab.</p>
    <p>When school science treats experiments as the only real science, students can come away thinking these fields are less rigorous, or that their conclusions are "just a theory." Those are the very fields behind some of the biggest questions students will face: how life changed over time, how our climate is shifting, and which natural hazards threaten their communities.</p>
    <p>This site is here to help teachers show students the full range of how science builds knowledge, including the careful, evidence-based reasoning that lets us know the past.</p>
  </div>
</section>

<section class="quote-band" aria-label="Quotation">
  <blockquote>
    <p>All other hypotheses meet fatal objections.</p>
    <footer>J Harlen Bretz, 1923, on the floods that carved the <a href="{{r}}cases/scablands.html">Channeled Scablands</a>. His colleagues rejected the idea for decades. He was right.</footer>
  </blockquote>
</section>

<section class="wrap" aria-label="Image credits">
  <p class="credit">Image credits: Trilobite, NPS/Megan Norr (public domain). Mitochondria, Louisa Howard, Dartmouth Electron Microscope Facility (public domain). Fossil collections, USGS (public domain). Meteor Crater, D. Roddy, USGS (public domain).</p>
  <p class="credit">Book photos: {books.CREDIT}</p>
  <p class="credit">Rock column: Grand Canyon walls, USGS; tsunami sand in a Cascadia marsh core, USGS; basalt cliffs of Lower Grand Coulee, NPS/Dunbar; Meteor Crater, D. Roddy, USGS; hip bone of an early whale (USNM 310633), Smithsonian (CC0); K-Pg boundary layer, FHWA; mitochondria, Louisa Howard, Dartmouth Electron Microscope Facility; GISP2 ice core, Anthony Gow, USACE/NOAA; microwave sky, NASA/WMAP Science Team. All public domain except where noted.</p>
</section>
""", description="How scientists reconstruct the past from the traces it left behind, and how to bring that reasoning into science classrooms.")


# ---------------------------------------------------------------- Case studies index

# slug, layer class, name, age, puzzle, subjects, grade label, grade bands
FINDER = [
    ("cascadia", "cascadia", "The Cascadia earthquake", "January 1700",
     "Why did a whole forest die standing up, all at the same time?", ["earth"], "Grades 6–12", ["ms", "hs"]),
    ("scablands", "scablands", "The Channeled Scablands", "18,000 to 15,000 years ago",
     "Why does dry eastern Washington have giant ripples and waterfalls with no water?", ["earth"], "Grades 6–12", ["ms", "hs"]),
    ("marsupial-lion", "lion", "The marsupial lion", "Until about 40,000 years ago",
     "How can we tell how an animal hunted when no one has ever seen one alive?", ["life"], "Grades 6–12", ["ms", "hs"]),
    ("meteor-crater", "crater", "Meteor Crater", "About 50,000 years ago",
     "What could punch a hole almost a mile wide in a flat desert?", ["earth"], "Grades 6–12", ["ms", "hs"]),
    ("whales", "whales", "How whales got their flippers", "About 50 million years ago",
     "Why do some ancient whale fossils have legs?", ["life"], "Grades 6–12", ["ms", "hs"]),
    ("dinosaurs", "dinos", "The end of the dinosaurs", "66 million years ago",
     "Why is a thin layer of clay full of a metal that is rare on Earth?", ["earth", "life"], "Grades 8–12", ["ms", "hs"]),
    ("mitochondria", "mito", "The origin of mitochondria", "1.5 to 2 billion years ago",
     "Why do tiny parts of your cells carry their own DNA?", ["life"], "Grades 6–12", ["ms", "hs"]),
    ("age-of-earth", "earth", "How old is the Earth?", "About 4.5 billion years ago",
     "How can a meteorite and a lab with no dust tell us the age of the Earth?", ["chem", "earth"], "Grades 9–12", ["hs"]),
    ("big-bang", "cosmos", "Big Bang or Steady State?", "About 13.8 billion years ago",
     "Why does the whole sky glow with faint microwaves?", ["physics", "earth"], "Grades 8–12", ["ms", "hs"]),
]
SUBJECTS = [("earth", "Earth and space"), ("life", "Life science"), ("chem", "Chemistry"), ("physics", "Physics")]
SHORT = {"hypotheses": "Multiple working hypotheses", "abduction": "Abduction", "analogy": "Analogy",
         "consilience": "Consilience", "retrodiction": "Retrodiction", "narrative": "Narrative", "models": "Models"}

def _finder():
    from hs_pages import STRATEGIES
    from case_reasoning import REASONING
    full = {s[0]: s[1] for s in STRATEGIES}
    subj_name = dict(SUBJECTS)
    def row(key, label, opts, all_label):
        btns = f'<button type="button" class="chip" data-value="" aria-pressed="true">{all_label}</button>'
        btns += "".join(f'<button type="button" class="chip" data-value="{v}" aria-pressed="false">{t}</button>' for v, t in opts)
        return f'<div class="f-row" role="group" aria-labelledby="f-{key}" data-filter="{key}"><span class="f-l" id="f-{key}">{label}</span>{btns}</div>'
    filters = (row("subject", "Subject", SUBJECTS, "All") +
               row("grade", "Grades", [("ms", "Middle school"), ("hs", "High school")], "All") +
               row("strategy", "Spotlight", [(a, SHORT[a]) for a in full], "Any"))
    cards = ""
    for slug, cls, name, age, q, subj, glabel, bands in FINDER:
        spot = REASONING[slug][0]
        chips = "".join(f'<span class="s">{full[a]}</span>' for a in spot)
        meta = ", ".join(subj_name[x] for x in subj)
        cards += f"""
  <li class="fc" data-subject="{' '.join(subj)}" data-grade="{' '.join(bands)}" data-strategy="{' '.join(spot)}"><a href="{{r}}cases/{slug}.html">
    <span class="fc-strip layer {cls}" aria-hidden="true"><span class="rock"></span></span>
    <span class="fc-body">
      <span class="fc-meta">{meta} <span class="sep">|</span> <span class="nowrap">{glabel}</span></span>
      <span class="fc-name">{name}</span>
      <span class="fc-age">{age}</span>
      <span class="fc-q">{q}</span>
      <span class="fc-strat"><span class="visually-hidden">Strategy spotlight: </span>{chips}</span>
    </span></a></li>"""
    return f"""
<section class="wrap finder" aria-labelledby="find-h" style="padding-top:0">
  <h2 id="find-h">Find a case for your class</h2>
  <div class="filters" hidden>{filters}</div>
  <p class="f-count" aria-live="polite"></p>
  <ol class="fgrid">{cards}
  </ol>
  <p class="f-empty" hidden>No case matches all of those. <button type="button" class="f-reset">Clear the filters</button></p>
  <p class="f-note">Teaching grades K&ndash;5? Several cases have <a href="{{r}}elementary/index.html#activities">hands-on elementary activities</a> built from them. Every case includes a student handout, printable evidence cards, and a competing hypotheses chart. Each has one or two spotlight strategies, but most use several more; the case page lists them all.</p>
  <p class="credit" style="margin-top:0.8rem">Strip images: Grand Canyon walls, USGS; tsunami sand in a Cascadia marsh core, USGS; basalt cliffs of Lower Grand Coulee, NPS/Dunbar; Meteor Crater, D. Roddy, USGS; hip bone of an early whale (USNM 310633), Smithsonian (CC0); K-Pg boundary layer, FHWA; mitochondria, Louisa Howard, Dartmouth Electron Microscope Facility; GISP2 ice core, Anthony Gow, USACE/NOAA; microwave sky, NASA/WMAP Science Team. All public domain except where noted.</p>
</section>
<script>
(function () {{
  var root = document.querySelector('.finder');
  var box = root.querySelector('.filters'); box.hidden = false;
  var cards = [].slice.call(root.querySelectorAll('.fc'));
  var state = {{subject: '', grade: '', strategy: ''}};
  function apply() {{
    var n = 0;
    cards.forEach(function (c) {{
      var ok = Object.keys(state).every(function (k) {{
        return !state[k] || c.dataset[k].split(' ').indexOf(state[k]) > -1;
      }});
      c.hidden = !ok; if (ok) n++;
    }});
    root.querySelector('.f-count').textContent = 'Showing ' + n + ' of ' + cards.length + ' cases';
    root.querySelector('.f-empty').hidden = n > 0;
  }}
  function set(key, val) {{
    state[key] = val;
    root.querySelectorAll('[data-filter="' + key + '"] .chip').forEach(function (b) {{
      b.setAttribute('aria-pressed', b.dataset.value === val ? 'true' : 'false');
    }});
  }}
  box.addEventListener('click', function (e) {{
    var b = e.target.closest('.chip'); if (!b) return;
    set(b.closest('[data-filter]').dataset.filter, b.dataset.value); apply();
  }});
  root.querySelector('.f-reset').addEventListener('click', function () {{
    Object.keys(state).forEach(function (k) {{ set(k, ''); }}); apply();
  }});
  apply();
}})();
</script>
"""

page("cases/index.html", "Case studies | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>Case studies</h1>
  <p class="dek">Nine real scientific puzzles from geology, biology, chemistry and astronomy, each followed from first clue to well-supported explanation.</p>
</div>
{_finder()}
""", section="cases/index.html",
     description="Nine free case studies in the historical sciences for grades 6–12, filterable by subject, grade band and reasoning strategy.")


import pages  # noqa: E402  (the remaining pages live in pages.py)
pages.build(page)
import cards  # noqa: E402
cards.build(page)
import reading  # noqa: E402
reading.build(page)
books.build(page)
import about  # noqa: E402
about.build(page)
import hs_pages  # noqa: E402
hs_pages.build(page)
import method_page  # noqa: E402
method_page.build(page)
import classroom_resources  # noqa: E402
classroom_resources.build(page)
import extra_pages  # noqa: E402
extra_pages.build(page)
import phenomena  # noqa: E402
phenomena.build(page)
import es_page  # noqa: E402
es_page.build(page, FINDER)

print("Built.")


# sitemap.xml and robots.txt, so search engines find each page once, at its canonical address
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"  <url><loc>{u}</loc></url>\n" for u in sorted(set(SITEMAP)))
                                  + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n\n"
                                 "Sitemap: https://www.teachingthehistoricalsciences.com/sitemap.xml\n", encoding="utf-8")

# Build the site search index (Pagefind). Install with: pip install "pagefind[extended]"
import subprocess  # noqa: E402
try:
    subprocess.run([sys.executable, "-m", "pagefind", "--site", str(ROOT), "--output-subdir", "pagefind", "--quiet"], check=True)
    print("Search index built.")
except Exception as e:  # pagefind not installed: keep the existing index
    print("Search index not rebuilt:", e)
