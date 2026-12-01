"""Builds the site's HTML pages from the content below.

Run:  python3 build.py
Each page shares the same header, navigation and footer.
"""
from pathlib import Path

ROOT = Path(__file__).parent
WIKI = "https://upload.wikimedia.org/wikipedia/commons/"
USGS = "https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/"

NAV = [
    ("index.html", "Home"),
    ("historical-sciences.html", "What are the historical sciences?"),
    ("cases/index.html", "Case studies"),
    ("classroom.html", "In the classroom"),
    ("many-ways.html", "Many ways of knowing the past"),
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
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&family=Literata:ital,opsz,wght@0,7..72,400..700;1,7..72,400..700&display=swap" rel="stylesheet">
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
  <div class="inner">
    <p>Teaching the Historical Sciences was created by Ron Gray, a science teacher educator at Northern Arizona University and a former middle school science teacher. All materials are free for teachers to use and adapt.</p>
    <p>Questions or suggestions? Email <a href="mailto:ron.gray@nau.edu">ron.gray@nau.edu</a>.</p>
    <p class="license">Text and classroom materials on this site are licensed under <a href="https://creativecommons.org/licenses/by-nc/4.0/" rel="license">Creative Commons Attribution-NonCommercial 4.0</a>: you may copy, adapt, and share them for noncommercial purposes with credit to Teaching the Historical Sciences. Images are credited on each page and keep their own licenses.</p>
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
    <li><div class="layer today" aria-hidden="true"><span class="rock"></span><span class="label"><span class="age">Today</span><span class="case">The traces we can still see</span></span></div></li>
    <li><a class="layer cascadia" href="{r}cases/cascadia.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">January 1700</span><span class="case">The Cascadia earthquake</span></span></a></li>
    <li><a class="layer scablands" href="{r}cases/scablands.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">18,000 to 15,000 years ago</span><span class="case">The Channeled Scablands</span></span></a></li>
    <li><a class="layer crater" href="{r}cases/meteor-crater.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">About 50,000 years ago</span><span class="case">Meteor Crater</span></span></a></li>
    <li><a class="layer dinos" href="{r}cases/dinosaurs.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">66 million years ago</span><span class="case">The end of the dinosaurs</span></span></a></li>
    <li><a class="layer mito" href="{r}cases/mitochondria.html"><span class="rock" aria-hidden="true"></span><span class="label"><span class="age">1.5 to 2 billion years ago</span><span class="case">The origin of mitochondria</span></span></a></li>
  </ol>
  <figcaption>The case studies, stacked like rock layers: the deeper you go, the further back in time.</figcaption>
</figure>
"""

page("index.html", "Teaching the Historical Sciences", f"""
<section class="hero">
  <div class="intro">
    <h1>How can we know what happened when no one was there?</h1>
    <p class="lede">How scientists reconstruct the past from the traces it left behind, and how to bring that reasoning into your classroom.</p>
    <p>Along the Washington coast stand forests of dead cedar trees, killed all at once when the land suddenly dropped and seawater rushed in. In Japan, records from January 1700 describe a tsunami that arrived with no earthquake felt anywhere nearby. In the cells of every plant and animal are tiny structures with their own DNA, strikingly similar to bacteria.</p>
    <p>No one watched these events unfold. Yet scientists have pieced together what happened, with remarkable confidence. They didn't do it with controlled experiments. They did it by reading the traces the past left behind, testing competing explanations, and looking for independent lines of evidence that point to the same answer. That's the work of the historical sciences.</p>
  </div>
  {STRATA}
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


# ---------------------------------------------------------------- Meteor Crater

page("cases/meteor-crater.html", "Meteor Crater | Teaching the Historical Sciences", f"""
<div class="case-head">
  <p class="crumb"><a href="{{r}}cases/index.html">Case studies</a></p>
  <h1>Meteor Crater</h1>
  <p class="dek">A hole in the Arizona desert, a famous geologist's wrong answer, and the mineral that settled it.</p>
</div>
<div class="hero-image">
  <img src="{USGS}thumbnails/image/hwb00352.jpg" alt="Black-and-white aerial photograph of Meteor Crater with a road leading to its rim">
</div>

<div class="article">
  <div class="body">
    <h2>The puzzle</h2>
    <p>About 37 miles east of Flagstaff lies a bowl in the desert roughly 1.2 km (three-quarters of a mile) across and about 170 m (560 ft) deep, surrounded by a rim that rises about 45 m above the plain. Chunks of meteoritic iron were scattered across the land around it. But the San Francisco volcanic field lies just to the west, so the first explanation people reached for was volcanic.</p>

    <h2>The traces</h2>
    <ul>
      <li>A bowl-shaped crater with a raised rim</li>
      <li>Rock layers in the rim that are bent upward and covered with debris from the same layers, stacked in reverse order</li>
      <li>Iron meteorite fragments scattered across the surrounding plain</li>
      <li>No volcanic rock inside the crater</li>
      <li>Shocked minerals in the crater's sandstone, not found until 1960</li>
    </ul>

    <h2>Competing explanations</h2>
    <table class="compare">
      <thead><tr><th scope="col">Explanation</th><th scope="col">What it claims</th><th scope="col">What it predicts</th></tr></thead>
      <tbody>
        <tr><td>Volcanic eruption</td><td>Lava or a volcanic vent formed the crater</td><td>Volcanic rocks inside the crater</td></tr>
        <tr><td>Steam explosion</td><td>Magma heated groundwater, which exploded</td><td>No buried meteorite mass and no special shock minerals</td></tr>
        <tr><td>Meteorite impact</td><td>A large meteorite struck and blasted out the crater</td><td>Meteoritic material and signs of extreme shock pressure in the rocks</td></tr>
      </tbody>
    </table>

    <h2>How the evidence came together</h2>
    <ol class="timeline">
      <li><span class="when">1891: Gilbert's tests</span>Grove Karl Gilbert, chief geologist of the U.S. Geological Survey, tested the possible explanations side by side. One volcanic idea predicted volcanic rocks in the crater, but there were none. To test the impact idea, he made two predictions. If a large meteorite were buried under the crater, a magnetic survey should detect the iron. And the crater's volume should be larger than the volume of debris on the rim, because the buried meteorite would take up space. He found no magnetic anomaly, and the two volumes came out roughly equal. Gilbert concluded the crater was a steam explosion and treated the iron fragments nearby as a coincidence.</li>
      <li><span class="when">1903 onward: Barringer's drilling</span>Daniel Barringer, a mining engineer, was convinced the crater came from an impact and staked his fortune on finding the buried iron. He searched for 27 years and drilled to a depth of 1,375 feet, but never found a large mass of meteoritic iron.</li>
      <li><span class="when">1960: Coesite</span>Scientists eventually realized that a meteorite hitting at very high speed would be mostly vaporized, leaving no large buried mass. That explained the missing iron. Then Edward Chao, Eugene Shoemaker, and B. M. Madsen identified coesite in the crater's sheared sandstone. Coesite is a form of silica that forms only at extremely high pressures and had been known only from the lab. A steam explosion couldn't make it. An impact could. Shoemaker also showed that the crater's structure closely matched craters made by nuclear test explosions. The debate ended after both Gilbert and Barringer had died.</li>
    </ol>

    <figure class="wide-figure">
      <img src="{USGS}media/images/Meteor_Crater_floor_view.jpg" alt="Panoramic view from the floor of Meteor Crater, looking toward the crater wall">
      <figcaption>The floor of Meteor Crater. Photo: Amber Gullikson, USGS (public domain).</figcaption>
    </figure>

    <div class="callout">
      <h3>Wrong for a good reason</h3>
      <p>Gilbert did almost everything right. He listed the possible explanations, worked out what each one predicted, and went to the field to test them. His mistake was a hidden assumption: that an impacting meteorite would survive mostly intact and lie buried under the crater. Once that assumption was gone, his own evidence no longer ruled out an impact.</p>
      <p>That makes Meteor Crater a great case for showing students that being wrong is part of how science works, and that checking your assumptions matters as much as checking your evidence.</p>
    </div>

    <h2>Reasoning at work</h2>
    <ul>
      <li><strong>Multiple working hypotheses:</strong> Gilbert tested several explanations side by side instead of chasing his favorite.</li>
      <li><strong>Retrodiction:</strong> Each hypothesis predicted traces that should still be present: volcanic rock, a buried iron mass, or shocked minerals.</li>
      <li><strong>Analogical reasoning:</strong> Shoemaker compared Meteor Crater with craters made by nuclear test explosions, whose causes were known.</li>
      <li><strong>Consilience:</strong> Iron fragments, the overturned rim layers, and coesite all point to impact.</li>
      <li><strong>Checking assumptions:</strong> Gilbert's conclusion followed logically from his evidence, but it rested on an assumption that turned out to be false.</li>
    </ul>

    <h2>What's still debated</h2>
    <ul>
      <li><strong>The meteorite's size.</strong> Estimates vary widely, from about 30 m across to 50 m or more, depending on assumptions about its speed and how much of it vaporized.</li>
      <li><strong>The age.</strong> Older estimates ranged from about 5,000 to 50,000 years. About 50,000 years is now the standard figure.</li>
    </ul>

    <h2>In the classroom</h2>
    <p><strong>Driving question:</strong> "How could a hole in the ground tell us what made it?"</p>
    <ol>
      <li>Show the crater with no explanation.</li>
      <li>Have students list possible explanations and predict the traces each would leave.</li>
      <li>Present Gilbert's two tests and let students reach his conclusion themselves.</li>
      <li>Reveal the coesite discovery and the vaporized meteorite.</li>
      <li>Discuss what Gilbert got right, what he got wrong, and why.</li>
      <li>Optional: drop marbles into trays of flour topped with cocoa powder to model crater formation. Treat it as analogical reasoning, not as a test of what happened in Arizona.</li>
    </ol>

    <h2>Sources</h2>
    <ul class="sources">
      <li>Chao, E. C. T., Shoemaker, E. M., &amp; Madsen, B. M. (1960). First natural occurrence of coesite. <em>Science, 132</em>(3421), 220&ndash;222.</li>
      <li>Gilbert, G. K. (1896). The origin of hypotheses, illustrated by the discussion of a topographic problem. <em>Science, 3</em>(53), 1&ndash;13.</li>
      <li>Kring, D. A. (2017). <em>Guidebook to the geology of Barringer Meteorite Crater, Arizona</em> (2nd ed.). Lunar and Planetary Institute.</li>
    </ul>
    <p class="credit">Image credits: Aerial view of Meteor Crater, USGS; Meteor Crater floor, Amber Gullikson, USGS. Both public domain.</p>
  </div>

  <aside class="glance" aria-labelledby="glance-title">
    <h2 id="glance-title">At a glance</h2>
    <dl>
      <dt>The question</dt><dd>What made the giant crater east of Flagstaff, Arizona?</dd>
      <dt>The answer</dt><dd>An iron meteorite impact about 50,000 years ago</dd>
      <dt>Main fields</dt><dd>Geology, mineralogy, planetary science</dd>
      <dt>Best for</dt><dd>Middle or high school Earth and space science</dd>
      <dt>NGSS</dt><dd>HS-ESS1-6, MS-ESS1-4, MS-ESS2-2</dd>
      <dt>Classroom materials</dt><dd><a href="{{r}}cases/meteor-crater-cards.html">Printable evidence cards</a><br><a href="{{r}}templates.html">Blank charts and maps</a></dd>
    </dl>
  </aside>
</div>
""", section="cases/index.html", description="How scientists worked out what made Meteor Crater in Arizona, and how to teach the case.")


import pages  # noqa: E402  (the remaining pages live in pages.py)
pages.build(page)
import cards  # noqa: E402
cards.build(page)

print("Built.")
