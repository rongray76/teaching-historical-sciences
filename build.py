"""Builds the site's HTML pages from the content below.

Run:  python3 build.py
Each page shares the same header, navigation and footer.
"""
from pathlib import Path

ROOT = Path(__file__).parent
WIKI = "https://upload.wikimedia.org/wikipedia/commons/"
USGS = "https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/"

NAV = [
    ("historical-sciences.html", "What are the historical sciences?"),
    ("toolkit.html", "Reasoning toolkit"),
    ("cases/index.html", "Case studies"),
    ("classroom.html", "In the classroom"),
    ("reading.html", "Reading"),
    ("many-ways.html", "Indigenous knowledge"),
    ("about.html", "About"),
]


def page(path, title, body, section=None, description=""):
    depth = path.count("/")
    r = "../" * depth
    nav_items = []
    for href, label in NAV:
        current = ' aria-current="page"' if href == (section or path) else ""
        nav_items.append(f'<li><a href="{r}{href}"{current}>{label}</a></li>')
    html = f"""<!DOCTYPE html>
<html lang="en">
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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&family=Literata:ital,opsz,wght@0,7..72,400..700;1,7..72,400..700&display=swap" rel="stylesheet">
<link rel="icon" href="{r}favicon.ico" sizes="any">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="stylesheet" href="{r}assets/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="inner">
    <a class="site-name" href="{r}index.html">Teaching the Historical Sciences</a>
    <nav class="site-nav" aria-label="Main">
      <ul>{''.join(nav_items)}</ul>
    </nav>
  </div>
</header>
<main id="main">
{body.replace('{r}', r).replace('{USGS}', USGS).replace('{WIKI}', WIKI)}
</main>
<footer class="site-footer">
  <div class="inner footer-grid">
    <div class="footer-about">
      <p class="footer-name">Teaching the Historical Sciences</p>
      <p>Created by Ron Gray, a science teacher educator at Northern Arizona University and a former middle school science teacher. All materials are free for teachers to use and adapt.</p>
      <p class="license">Text and classroom materials on this site are licensed under <a href="https://creativecommons.org/licenses/by-nc/4.0/" rel="license">Creative Commons Attribution-NonCommercial 4.0</a>: you may copy, adapt, and share them for noncommercial purposes with credit to Teaching the Historical Sciences. Images are credited on each page and keep their own licenses.</p>
    </div>
    <nav class="footer-links" aria-label="Site map">
      <p class="footer-head">Explore</p>
      <ul>
        <li><a href="{r}historical-sciences.html">What are the historical sciences?</a></li>
        <li><a href="{r}toolkit.html">Reasoning toolkit</a></li>
        <li><a href="{r}cases/index.html">Case studies</a></li>
        <li><a href="{r}classroom.html">In the classroom</a></li>
        <li><a href="{r}templates.html">Blank charts and maps</a></li>
        <li><a href="{r}pushback.html">When students push back</a></li>
      </ul>
    </nav>
    <div class="footer-links">
      <p class="footer-head">More</p>
      <ul>
        <li><a href="{r}reading.html">Books and articles</a></li>
        <li><a href="{r}many-ways.html">Indigenous knowledge</a></li>
        <li><a href="{r}about.html">About this site</a></li>
        <li><a href="mailto:ron.gray@nau.edu">ron.gray@nau.edu</a></li>
      </ul>
    </div>
  </div>
</footer>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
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
    <li><a class="layer crater" href="{r}cases/meteor-crater.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">About 50,000 years ago</span><span class="case">Meteor Crater</span></span></a></li>
    <li><a class="layer dinos" href="{r}cases/dinosaurs.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">66 million years ago</span><span class="case">The end of the dinosaurs</span></span></a></li>
    <li><a class="layer mito" href="{r}cases/mitochondria.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">1.5 to 2 billion years ago</span><span class="case">The origin of mitochondria</span></span></a></li>
  </ol>
  <figcaption>The case studies, stacked like rock layers: the deeper you go, the further back in time. Choose a layer to open it.</figcaption>
</figure>
"""

page("index.html", "Teaching the Historical Sciences", f"""
<section class="hero">
  <div class="intro">
    <h1>How can we know what happened when no one was there?</h1>
    <p class="lede">How scientists reconstruct the past from the traces it left behind, and how to bring that reasoning into your classroom.</p>
    <p class="offer">Free case studies, student handouts, printable evidence cards, and classroom templates for grades 6–12.</p>
    <p class="actions"><a class="button" href="{{r}}cases/index.html">Browse the cases</a><a class="button secondary" href="{{r}}classroom.html">Get classroom materials</a></p>
    <p>Along the Washington coast stand forests of dead cedar trees, killed all at once when the land suddenly dropped and seawater rushed in. In Japan, records from January 1700 describe a tsunami that arrived with no earthquake felt anywhere nearby. In the cells of every plant and animal are tiny structures with their own DNA, strikingly similar to bacteria.</p>
    <p>No one watched these events unfold. Yet scientists have pieced together what happened, with remarkable confidence. They didn't do it with controlled experiments. They did it by reading the traces the past left behind, testing competing explanations, and looking for independent lines of evidence that point to the same answer. That's the work of the historical sciences.</p>
  </div>
  {STRATA}
</section>

<section class="wrap inside" aria-labelledby="inside-h">
  <h2 id="inside-h">Inside every case</h2>
  <p class="inside-dek">Each case follows a real scientific puzzle the way scientists worked it out, so students can reason through it themselves.</p>
  <ol class="inside-steps">
    <li><h3>The puzzle</h3><p>A strange observation that needs explaining, told as a story students can follow.</p></li>
    <li><h3>The traces</h3><p>The clues the past left behind, one card per line of evidence.</p></li>
    <li><h3>Competing explanations</h3><p>The hypotheses scientists actually argued over, and why most were ruled out.</p></li>
    <li><h3>The evidence, converging</h3><p>A map showing how evidence from different fields points to one answer.</p></li>
    <li><h3>In the classroom</h3><p>A ready-to-print student handout, evidence cards, and blank charts.</p></li>
  </ol>
  <p class="inside-link"><a href="{{r}}cases/cascadia.html">See a full example: the Cascadia earthquake</a></p>
</section>

<section class="band" aria-label="Where to start">
  <div class="wrap paths">
    <div class="path">
      <img src="{USGS}thumbnails/image/trilobite%201.jpg" alt="A trilobite fossil next to a centimeter scale">
      <h2><a href="{{r}}historical-sciences.html">Learn the ideas</a></h2>
      <p>How do geologists, paleontologists, evolutionary biologists, and cosmologists build knowledge about the past? Explore the reasoning strategies that make the historical sciences rigorous.</p>
    </div>
    <div class="path">
      <img src="https://upload.wikimedia.org/wikipedia/commons/0/0c/Mitochondria,_mammalian_lung_-_TEM.jpg" alt="Electron micrograph of two mitochondria with folded inner membranes">
      <h2><a href="{{r}}cases/index.html">Explore the cases</a></h2>
      <p>From an ancient cellular partnership to a buried earthquake, follow real scientific puzzles from first clue to well-supported explanation.</p>
    </div>
    <div class="path">
      <img src="{USGS}thumbnails/image/wardlaw_nmnh.jpg" alt="A scientist showing a drawer of fossil specimens to two students">
      <h2><a href="{{r}}classroom.html">Teach it</a></h2>
      <p>Classroom routines, NGSS connections, and assessment ideas to help your students reason about the past the way scientists do.</p>
    </div>
  </div>
</section>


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
</section>
""", description="How scientists reconstruct the past from the traces it left behind, and how to bring that reasoning into science classrooms.")


# ---------------------------------------------------------------- Case studies index

page("cases/index.html", "Case studies | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>Case studies</h1>
  <p class="dek">Real scientific puzzles, from first clue to well-supported explanation.</p>
</div>
<section class="wrap" style="padding-top:0">
  <div style="max-width:560px">
  {STRATA}
  </div>
</section>
""", section="cases/index.html")


import pages  # noqa: E402  (the remaining pages live in pages.py)
pages.build(page)
import cards  # noqa: E402
cards.build(page)
import reading  # noqa: E402
reading.build(page)
import about  # noqa: E402
about.build(page)
import hs_pages  # noqa: E402
hs_pages.build(page)

print("Built.")
