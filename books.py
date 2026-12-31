"""Books page (books.html) and the "coming soon" band on the home page."""

# title, launch question, spotlight strategies (toolkit page, name), image, alt.
# Titles and questions are the book's own (Chapters 4 to 9). Photos are from the book's artwork log.
MODULES = [
    ("The Mystery of the Desert Crater", "What could make a crater this big in solid rock?",
     [("hypotheses", "Multiple working hypotheses"), ("abduction", "Abduction")], "desert-crater",
     "Astronaut photograph from orbit of a round crater alone on a wide, reddish desert plateau"),
    ("Salt at the Bottom of the Sea", "How did salt end up under 2 to 3 kilometers of seawater?",
     [("analogy", "Reasoning from analogy")], "mediterranean",
     "Satellite image of the Mediterranean Sea, between Europe and the Sahara"),
    ("The Reptile on Two Continents", "How did the same kind of small reptile end up on both sides of an ocean?",
     [("consilience", "Consilience of evidence")], "mesosaurus",
     "Fossil skeleton of Mesosaurus, a slender reptile with long narrow jaws, in a pale stone slab"),
    ("Where to Dig for a Fish With Wrists", "If you had one summer and a small budget to find an animal partway between a fish and a four-limbed animal, where would you dig?",
     [("retrodiction", "Retrodiction")], "tiktaalik-cast",
     "Museum cast of a flattened fossil animal with a broad, flat, crocodile-like head"),
    ("The Orphan Tsunami", "Where did a tsunami come from if no one felt an earthquake?",
     [("narrative", "Narrative reasoning")], "ghost-forest",
     "Dead, bare tree trunks standing in a flooded tidal marsh along a river"),
    ("What Can a Bubble Remember?", "Can a bubble in the ice remember what the air was like 800,000 years ago? How would we know if it was telling the truth?",
     [("models", "Model-based inference")], "ice-bubbles",
     "A thin, clear slice of ice filled with tiny air bubbles, held between gloved fingers"),
]

# NGSS performance expectations, from each chapter's "Module at a Glance" table (same order as MODULES).
PES = [
    [("MS-ESS2-2", "geoscience processes at varying time and spatial scales")],
    [("MS-ESS1-4", "rock strata and Earth&rsquo;s history"), ("MS-ESS2-2", "geoscience processes at varying time and spatial scales")],
    [("MS-ESS2-3", "fossils, rocks, continental shapes, and sea-floor structures as evidence of past plate motions")],
    [("MS-LS4-1", "patterns in the fossil record"), ("MS-LS4-2", "anatomical similarities and differences between fossil and living organisms")],
    [("MS-ESS3-2", "natural hazard data and forecasting future catastrophic events")],
    [("MS-ESS3-5", "factors that have caused the rise in global temperatures over the past century")],
]

_L = "https://creativecommons.org/licenses/by/"
CREDIT = ("Desert crater, NASA Johnson Space Center, ISS074-E-208832 (public domain). Mediterranean, NASA Earth Observatory, Blue Marble Next Generation (public domain). "
          "<i>Mesosaurus</i>, Daderot, Naturhistorisches Museum N&uuml;rnberg (CC0). <i>Tiktaalik</i> cast, James St. John, "
          f'<a href="{_L}2.0/">CC BY 2.0</a>. Ghost forest, Copalis River, Washington, U.S. Geological Survey (public domain). '
          f'Ice bubbles, CSIRO Atmospheric Research, <a href="{_L}3.0/">CC BY 3.0</a>. Photos are resized, and cropped to fit.')


def _img(m, r=""):
    return f'<img src="{r}assets/img/book/{m[3]}.jpg" alt="{m[4]}">'


def home_band():
    thumbs = "".join(f"<li>{_img(m)}</li>" for m in MODULES)
    return f"""
<section class="book-band" aria-labelledby="book-h">
  <div class="wrap">
    <div>
      <p class="book-when">Coming in March 2027!</p>
      <h2 id="book-h"><a href="books.html">Reasoning About the Past</a></h2>
      <p>Teaching the Historical Sciences in the Middle School Classroom, a new book by Ron Gray from Nutty Brown Press. Six ready-to-teach modules put students to work on real scientific puzzles, using the same reasoning toolkit you&rsquo;ll find on this site.</p>
      <p class="actions"><a class="button" href="books.html">See what&rsquo;s in the book</a></p>
    </div>
    <ul class="book-thumbs">{thumbs}</ul>
  </div>
</section>
"""


def build(page):
    def card(m, pes):
        spot = ", ".join(f'<a href="{{r}}toolkit/{k}.html">{n}</a>' for k, n in m[2])
        ngss = "; ".join(f"<b>{c}</b> ({d})" for c, d in pes)
        return f"<li>{_img(m, '{r}')}<h3>{m[0]}</h3><p>{m[1]}</p><p class=\"book-spot\">Spotlight: {spot}</p><p class=\"book-pe\">NGSS: {ngss}</p></li>"
    cards = "".join(card(m, p) for m, p in zip(MODULES, PES))
    page("books.html", "Books | Teaching the Historical Sciences", f"""
<div class="book-head">
  <div class="wrap">
    <p class="book-when">Coming in March 2027!</p>
    <h1>Reasoning About the Past</h1>
    <p class="book-sub">Teaching the Historical Sciences in the Middle School Classroom</p>
    <p class="book-by">Ron Gray &middot; Nutty Brown Press</p>
  </div>
</div>
<div class="wrap book-intro">
  <div>
    <h2>About the book</h2>
    <p>Students often hear &ldquo;nobody was there&rdquo; as the end of the conversation about the past. This book helps them hear it as the start of an investigation.</p>
    <p>At its heart are six case modules, each built around a real scientific puzzle and planned for five class periods. Each one comes with a teacher guide, student pages, trace cards, handouts, a summative task, a rubric, and sample student responses.</p>
    <p>Opening chapters introduce the seven reasoning strategies and connect them to the NGSS. Closing chapters offer short routines for any day and help with planning across grades 6&nbsp;to&nbsp;8.</p>
  </div>
  <div>
    <h2>How it fits with this site</h2>
    <p>The book and the site share the same <a href="{{r}}toolkit.html">reasoning toolkit</a>. The site&rsquo;s <a href="{{r}}cases/index.html">case studies</a> tell the story of how scientists solved each puzzle, and they stay free. The book adds complete, five-day modules for middle school, and four of the six are on cases you won&rsquo;t find here.</p>
  </div>
</div>
<section class="wrap book-modules" aria-labelledby="modules-h">
  <h2 id="modules-h">The six modules</h2>
  <ul>{cards}</ul>
  <p class="credit">Image credits: {CREDIT}</p>
</section>
""", description="Reasoning About the Past: Teaching the Historical Sciences in the Middle School Classroom, by Ron Gray. Coming in March 2027 from Nutty Brown Press.")
