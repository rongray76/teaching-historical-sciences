"""Content for the site's inner pages. build.py calls build(page)."""

OPENSTAX = "{WIKI}2/26/Endosymbiotic_theory_diagram_in_CMX_Biology_Textbook_(Figure_23_01_04).png"
CHICXULUB = "https://assets.science.nasa.gov/content/dam/science/psd/solar/2023/09/4/424_PIA03379-1000.jpg/jcr:content/renditions/cq5dam.web.1280.1280.jpeg"
KPG = "https://fhwaapps.fhwa.dot.gov/bywaysp/uploads/asset_files/81484/82357_F1a%20K-Pg%20Boundary%20with%20hand%20for%20scale.jpg"
SUBSIDENCE = "{USGS}media/images/Diagram%20showing%20subsidence%20and%20sand%20deposit%20following%20tsunami.png"


def table(headers, rows, cls="compare"):
    head = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<table class="{cls}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def glance(items):
    rows = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in items)
    return f"""<aside class="glance" aria-labelledby="glance-title">
    <h2 id="glance-title">At a glance</h2>
    <dl>{rows}</dl>
  </aside>"""


TIMES = [
    # slug, short name, years ago (for placement), label
    ("cascadia", "Cascadia earthquake", 326, "January 1700"),
    ("scablands", "Channeled Scablands", 16500, "18,000 to 15,000 years ago"),
    ("meteor-crater", "Meteor Crater", 50000, "About 50,000 years ago"),
    ("dinosaurs", "End of the dinosaurs", 66e6, "66 million years ago"),
    ("mitochondria", "Origin of mitochondria", 1.75e9, "1.5 to 2 billion years ago"),
]
TICKS = [(100, "100 years"), (1e3, "1,000"), (1e4, "10,000"), (1e5, "100,000"), (1e6, "1 million"),
         (1e7, "10 million"), (1e8, "100 million"), (1e9, "1 billion"), (4.6e9, "Earth forms")]


def _pos(years):
    import math
    return (math.log10(years) - 2) / (math.log10(4.6e9) - 2) * 100


def deeptime(current):
    marks = ""
    for slug, name, yrs, label in TIMES:
        x = _pos(yrs)
        if slug == current:
            marks += f'<span class="dt-mark current" style="left:{x:.1f}%"><span class="dt-label">{label}</span></span>'
        else:
            marks += f'<a class="dt-mark" style="left:{x:.1f}%" href="{{r}}cases/{slug}.html" title="{name}, {label.lower()}"><span class="visually-hidden">{name}, {label.lower()}</span></a>'
    ticks = "".join(f'<span class="dt-tick{" dt-minor" if i % 2 else ""}" style="left:{_pos(y):.1f}%">{t}</span>' for i, (y, t) in enumerate(TICKS))
    return f"""<nav class="deeptime" aria-label="Where this case sits in time">
    <div class="dt-track">{marks}</div>
    <div class="dt-ticks" aria-hidden="true">{ticks}</div>
    <p class="dt-note">How long ago. Each step to the right is ten times further back. The other dots are the other cases.</p>
  </nav>"""


# ---------------------------------------------------------------- specimen cards and convergence maps

CONV = {
    "cascadia": (["A magnitude 9 earthquake", "January 26, 1700"],
                 [("Buried soils", "Coastal geology"), ("Sand sheets", "Sedimentology"), ("Ghost forests", "Tree-ring dating"),
                  ("Japanese records", "History"), ("Oral histories", "Indigenous knowledge"), ("Offshore turbidites", "Marine geology")]),
    "scablands": (["Dozens of floods from", "glacial Lake Missoula"],
                  [("Dry coulees", "Geomorphology"), ("Dry Falls", "Geomorphology"), ("Giant ripples", "Sedimentology"),
                   ("Old shorelines", "Glacial geology"), ("Stranded boulders", "Glacial geology"), ("Stacked flood layers", "Stratigraphy")]),
    "meteor-crater": (["An iron meteorite impact", "about 50,000 years ago"],
                      [("Bowl-shaped crater", "Geomorphology"), ("Overturned rim layers", "Structural geology"), ("Iron fragments", "Meteoritics"),
                       ("Coesite", "Mineralogy"), ("Test-explosion craters", "Analogy"), ("No volcanic rock", "Petrology")]),
    "dinosaurs": (["An asteroid impact at Chicxulub", "66 million years ago"],
                  [("Disappearing fossils", "Paleontology"), ("Worldwide clay layer", "Stratigraphy"), ("Iridium", "Geochemistry"),
                   ("Shocked quartz", "Mineralogy"), ("Glass spherules", "Petrology"), ("Buried crater", "Geophysics")]),
    "mitochondria": (["Mitochondria descend from", "free-living bacteria"],
                     [("Their own DNA", "Molecular biology"), ("Bacterial ribosomes", "Biochemistry"), ("Dividing in two", "Cell biology"),
                      ("Two membranes", "Cell biology"), ("Gene sequences", "Phylogenetics"), ("Partnerships today", "Analogy")]),
}


def conv_map(slug):
    import math
    center, ev = CONV[slug]
    parts = ""
    for i, (name, field) in enumerate(ev):
        a = math.radians(-90 + i * 60)
        cx, cy = 380 + 275 * math.cos(a), 260 + 185 * math.sin(a)
        ax, ay = 380 + 150 * math.cos(a), 260 + 62 * math.sin(a)
        bx, by = cx - 92 * math.cos(a), cy - 34 * math.sin(a)
        parts += (f'<line class="cm-arrow" x1="{bx:.0f}" y1="{by:.0f}" x2="{ax:.0f}" y2="{ay:.0f}" marker-end="url(#cm-head-{slug})"/>'
                  f'<rect class="cm-box" x="{cx-95:.0f}" y="{cy-32:.0f}" width="190" height="64" rx="4"/>'
                  f'<rect class="cm-swatch" x="{cx-95:.0f}" y="{cy-32:.0f}" width="8" height="64"/>'
                  f'<text class="cm-name" x="{cx-78:.0f}" y="{cy-4:.0f}">{name}</text>'
                  f'<text class="cm-field" x="{cx-78:.0f}" y="{cy+17:.0f}">{field}</text>')
    label = f"Evidence convergence map: {', '.join(n for n, _ in ev)}, each pointing to the conclusion: {' '.join(center)}."
    return f"""<figure class="conv-figure">
      <svg viewBox="0 0 760 520" role="img" aria-label="{label}">
        <defs><marker id="cm-head-{slug}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="cm-head"/></marker></defs>
        {parts}
        <ellipse class="cm-center" cx="380" cy="260" rx="150" ry="62"/>
        <text class="cm-center-text" x="380" y="255" text-anchor="middle">{center[0]}</text>
        <text class="cm-center-text" x="380" y="279" text-anchor="middle">{center[1]}</text>
      </svg>
      <figcaption>Independent lines of evidence, from different fields, all pointing to the same conclusion. Students can build a map like this with the <a href="{{r}}templates.html">blank template</a>.</figcaption>
    </figure>"""


def specimen_grid(slug, body):
    """Turn the bullet list under 'The traces' into a grid of specimen cards."""
    import re
    from cards import CARDS
    m = re.search(r'(<h2>The traces</h2>\s*(?:<p>.*?</p>\s*)?)<ul>(.*?)</ul>', body, re.S)
    if not m:
        return body
    lis = re.findall(r'<li>(.*?)</li>', m.group(2), re.S)
    specimens = []
    if lis and all(li.strip().startswith("<strong>") for li in lis):
        for li in lis:
            t = re.match(r'\s*<strong>(.*?)</strong>\s*(.*)', li, re.S)
            specimens.append((t.group(1).rstrip('.'), t.group(2).strip()))
    else:
        specimens = [(name, text) for name, text, _ in CARDS[slug][1]]
    cards = "".join(f'<li class="specimen"><h3>{n}</h3><p>{t}</p></li>' for n, t in specimens)
    return body[:m.start()] + m.group(1) + f'<ul class="specimens">{cards}</ul>' + body[m.end():]


def case(page, slug, title, dek, hero, hero_alt, items, body, description, hero_figure=None, hero_caption=""):
    items = items + [("Classroom materials", f'<a href="{{r}}downloads/{slug}-student.pdf">Student handout (PDF)</a><br><a href="{{r}}cases/{slug}-cards.html">Printable evidence cards</a><br><a href="{{r}}templates.html">Blank charts and maps</a>')]
    body = specimen_grid(slug, body)
    if "<h2>Reasoning at work</h2>" in body:
        body = body.replace("<h2>Reasoning at work</h2>", "<h2>The evidence, converging</h2>\n" + conv_map(slug) + "\n    <h2>Reasoning at work</h2>", 1)
    fig = hero_figure or f'<figure class="case-photo"><img src="{hero}" alt="{hero_alt}">{f"<figcaption>{hero_caption}</figcaption>" if hero_caption else ""}</figure>'
    page(f"cases/{slug}.html", f"{title} | Teaching the Historical Sciences", f"""
<div class="theme-{slug}">
<div class="case-top">
  <div class="case-intro">
    <p class="crumb"><a href="{{r}}cases/index.html">Case studies</a></p>
    <h1>{title}</h1>
    <p class="dek">{dek}</p>
    {deeptime(slug)}
  </div>
  {fig}
</div>
<div class="rock-band" aria-hidden="true"></div>
<div class="article">
  <div class="body">
{body}
  </div>
  {glance(items)}
</div>
</div>
""", section="cases/index.html", description=description)


def annotated(src, alt, notes, caption, w, h):
    """A photo with field-notebook labels. notes: (x, y, label_x, label_y, text) in image pixels."""
    lines, labels, items = "", "", ""
    for x, y, lx, ly, text in notes:
        lines += f'<line x1="{lx}" y1="{ly}" x2="{x}" y2="{y}"/><circle cx="{x}" cy="{y}" r="5"/>'
        labels += f'<span class="anno" style="left:{lx / w * 100:.1f}%;top:{ly / h * 100:.1f}%">{text}</span>'
        items += f"<li>{text}</li>"
    return f"""<figure class="case-photo annotated wide-figure">
    <div class="anno-wrap">
      <img src="{src}" alt="{alt}">
      <svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">{lines}</svg>
      {labels}
    </div>
    <ul class="anno-list">{items}</ul>
    <figcaption>{caption}</figcaption>
  </figure>"""


def figure(src, alt, caption, cls="wide-figure"):
    return f'<figure class="{cls}"><img src="{src}" alt="{alt}" loading="lazy"><figcaption>{caption}</figcaption></figure>'


def build(page):
    what_are(page)
    cascadia(page)
    mitochondria(page)
    dinosaurs(page)
    scablands(page)
    meteor(page)
    classroom(page)
    many_ways(page)


# ===================================================================== What are

TOOLS = [
    ("retrodiction", "Retrodiction: reasoning from traces back to causes",
     "{WIKI}2/2b/Tiktaalik_roseae_life_restor.jpg",
     "Illustration of Tiktaalik, a fish with sturdy fins, resting in shallow water",
     "Tiktaalik roseae. Illustration: Zina Deretsky, National Science Foundation (public domain).",
     "Retrodiction means inferring what must have happened in the past from evidence in the present. It also works forward: if a past event really happened, it should have left other traces we haven't found yet, so scientists go looking for them.",
     "In the 2000s, paleontologists reasoned that if fish evolved into four-legged land animals, there should be in-between forms in rocks of just the right age and type. They searched 375-million-year-old river deposits in the Canadian Arctic and found <em>Tiktaalik</em>, a fish with a neck, sturdy fins, and wrist-like bones.",
     "Ask \"If this really happened, what else would we expect to find?\" before you show them more evidence."),
    ("abduction", "Abduction: inference to the best explanation",
     KPG, "A thin dark layer of rock between lighter layers, with a hand for scale",
     "The Cretaceous&ndash;Paleogene boundary. Photo: Federal Highway Administration (public domain).",
     "Abduction means asking which possible explanation best accounts for the evidence we have. It's how scientists move from puzzling observations to a hypothesis worth testing.",
     "In 1980, scientists found a thin clay layer at the boundary where dinosaur fossils disappear, unusually rich in iridium, an element rare on Earth's surface but common in asteroids. The best explanation they could find was a massive asteroid impact.",
     "Have students list every explanation they can think of, then ask which one explains the most evidence with the fewest extra assumptions."),
    ("consilience", "Consilience: many lines of evidence pointing the same way",
     "{USGS}media/images/Sediment%20core%20with%20tsunami%20deposit%20detail%20annotated.png",
     "A sediment core with a labeled sand layer left by a tsunami",
     "Sediment core with a tsunami deposit, Salmon River estuary, Oregon. USGS (public domain).",
     "Consilience happens when independent kinds of evidence, gathered in different ways by different people, all point to the same conclusion. It's one of the strongest forms of support in all of science, because it would be very unlikely for unrelated evidence to agree by coincidence.",
     "The date of the last great Cascadia earthquake, January 1700, rests on drowned forests whose tree rings stop in 1699, buried marsh soils and tsunami sand along the coast, written records of a mysterious tsunami in Japan, and oral histories from Indigenous peoples of the Pacific Northwest.",
     "Keep an \"evidence convergence map\" on the wall: the explanation in the center, with each new line of evidence drawn as an arrow pointing to it."),
    ("hypotheses", "Multiple working hypotheses: keeping more than one idea alive",
     "{WIKI}9/95/Eugene_Shoemaker_at_Meteor_Crater_1.jpg",
     "Geologist Eugene Shoemaker standing on the rim of Meteor Crater",
     "Eugene Shoemaker at Meteor Crater. USGS (public domain).",
     "Geologist T. C. Chamberlin argued in 1890 that scientists should develop several competing explanations at once, instead of falling in love with their first idea. Each hypothesis suggests different evidence to look for, and that sharpens the investigation.",
     "In 1891, USGS geologist G. K. Gilbert studied the giant crater near Winslow, Arizona, and concluded it was probably a volcanic steam explosion. Others argued it was caused by an impact. In 1960, Eugene Shoemaker and colleagues found coesite there, a form of silica that only forms under extreme pressures, and Meteor Crater became the first crater on Earth confirmed as an impact site.",
     "Post a \"competing hypotheses\" chart at the start of a unit and add evidence for or against each idea as the unit goes on. Resist declaring a winner too early."),
    ("models", "Model-based reasoning: building and testing models of the past",
     SUBSIDENCE, "Three-panel diagram showing a coastal marsh dropping, a tsunami spreading sand, and tidal silt burying it",
     "Subsidence and tsunami sand, Salmon River estuary. USGS, modified from Atwater et al. (2005) (public domain).",
     "Scientists build models (diagrams, computer simulations, family trees of species) that represent how a past event or process might have worked. Then they check whether the model's predictions match the real evidence.",
     "Scientists modeled how a tsunami would cross the Pacific from different-sized earthquakes off the Pacific Northwest. Only a quake of about magnitude 9 produced waves as large as those recorded in Japan in 1700. The diagram is a model too: it lays out the sequence scientists infer at Oregon's Salmon River estuary, where the land dropped, a tsunami spread sand across the marsh, and tidal silt later buried it.",
     "Have students draw a model of what they think happened, then revise it as new evidence comes in. The revisions are the learning."),
    ("analogy", "Analogical reasoning: using the present to understand the past",
     "{USGS}thumbnails/image/Sidebar2_DrownedForestAlaska-1.jpg",
     "Dead trees standing in a tidal marsh in Alaska",
     "Forest drowned by the 1964 earthquake, Girdwood, Alaska. USGS (public domain).",
     "Scientists use processes they can observe today as analogs for past events. Since we can't watch the past, we study similar things happening now.",
     "To understand Cascadia, geologists studied the 1964 Alaska earthquake, where they could see coastal land drop suddenly and saltwater kill forests, like the drowned forest at Girdwood. That gave them a living example of what to look for along the Washington coast.",
     "Ask \"Where could we see something like this happening today?\" Ripples on a beach or in a stream are an analog for ripple marks in ancient sandstone."),
    ("narrative", "Narrative reasoning: building a causal story",
     OPENSTAX, "Diagram of an ancestral cell taking in bacteria that become mitochondria and chloroplasts",
     "Endosymbiotic theory. Diagram: OpenStax Biology (CC BY 4.0).",
     "Historical explanations often take the form of a story: a sequence of events, each causing the next. A good scientific narrative has to fit every piece of evidence in the right order, and each step has to be physically possible.",
     "The story of endosymbiosis runs like this. A large cell engulfed a bacterium, the bacterium survived inside it, and over many generations the two became dependent on each other until the bacterium became a mitochondrion. Each step is backed by evidence, such as mitochondria having their own DNA and dividing on their own like bacteria.",
     "Have students sequence events on a timeline and justify each link with a piece of evidence. \"Because...\" is the key word."),
]


def what_are(page):
    tools = ""
    for _id, title, img, alt, cap, what, action, students in TOOLS:
        tools += f"""
  <article class="tool" id="{_id}">
    {figure(img, alt, cap, "tool-figure")}
    <div>
      <h3>{title}</h3>
      <p><strong>What it is.</strong> {what}</p>
      <p><strong>In action.</strong> {action}</p>
      <p><strong>With students.</strong> {students}</p>
    </div>
  </article>"""

    compare = table(
        ["", "Experimental sciences", "Historical sciences"],
        [["Typical question", "What happens when...? (general patterns and laws)", "What happened here, and why? (particular past events)"],
         ["Can you rerun it?", "Yes. Set up the conditions and repeat.", "No. The event happened once."],
         ["Main evidence", "Results of controlled experiments", "Traces left in the present: fossils, rock layers, DNA, records"],
         ["How ideas are tested", "Manipulate variables and see whether predictions hold", "Look for new traces each explanation predicts, and see which explanation fits all the evidence best"],
         ["What makes a conclusion strong", "Results that can be replicated", "Many independent lines of evidence pointing to the same answer"],
         ["Example fields", "Much of chemistry, physics, and lab biology", "Geology, paleontology, evolutionary biology, cosmology, climate science"]])

    page("historical-sciences.html", "What are the historical sciences? | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>What are the historical sciences?</h1>
  <p class="dek">How scientists build strong knowledge about events no one saw and no one can repeat.</p>
</div>
<div class="prose">
  <p>Some scientific questions can be answered by setting up an experiment: change one variable, control the others, and see what happens. But many of science's biggest questions can't be. How did the Grand Canyon form? Why did the dinosaurs disappear? Where did the structures inside our cells come from? When did the last great earthquake strike the Pacific Northwest?</p>
  <p>These questions are about particular events in the past. They happened once, and we can't rerun them. Fields that tackle questions like these, including geology, paleontology, evolutionary biology, cosmology, climate science, and archaeology, are often called the historical sciences.</p>
  <p>Historical scientists work like detectives with a very large toolkit. They start from traces, the evidence the past left behind in rocks, fossils, DNA, ice, starlight, and even human records and stories. Then they reason backward to the causes that best explain those traces. This kind of reasoning is different from experimental reasoning, but it's not weaker. It has its own strategies for testing ideas and its own standards for what counts as strong evidence.</p>

  <h2>Two ways of doing science</h2>
  {compare}
  <p>One important caution: this table is a simplification. Real fields mix both kinds of reasoning. Geologists run lab experiments on how sediments settle; physicists reconstruct the early universe from its traces. The point isn't to sort sciences into two boxes. It's to see that science has more than one way of knowing, and that each has its own logic and its own rigor.</p>

  <h2>The reasoning toolkit</h2>
  <p>Historical scientists rely on a set of reasoning strategies. None of them is unique to the historical sciences, but together they make it possible to build strong conclusions about the past. For each one, you'll find what it is, an example of it in action, and what it looks like with students.</p>
</div>
<div class="tools">{tools}
</div>
<div class="prose">
  <h2>"But you can't test the past!"</h2>
  <p>This is one of the most common objections to the historical sciences, and one of the most misunderstood. Historical scientists can't rerun the past, but they test their ideas all the time. Here's how.</p>
  <p><strong>They predict evidence no one has found yet.</strong> If an explanation is right, it implies there should be traces we haven't seen. <em>Tiktaalik</em> was found because scientists predicted where and in what kind of rock to look. After the asteroid impact hypothesis was proposed in 1980, scientists predicted a huge crater of the right age must exist somewhere. Around 1990, they identified it: the Chicxulub crater, buried beneath Mexico's Yucat&aacute;n Peninsula.</p>
  {figure(CHICXULUB, "Shaded relief map of the Yucatan Peninsula with a faint curved trough marking the buried crater rim", "The rim of the buried Chicxulub crater shows up as a faint curved trough on the Yucat&aacute;n Peninsula. NASA/JPL (public domain).")}
  <p><strong>They look for a smoking gun.</strong> Big past events leave many traces, and some of those traces can only be explained by one hypothesis. Philosopher Carol Cleland calls these smoking guns. Finding one, like the high-pressure mineral coesite at Meteor Crater, can settle a debate.</p>
  <p><strong>They demand consilience.</strong> A single piece of evidence might be misleading. But when fossils, rock layers, DNA, and radiometric dating all tell the same story, the explanation becomes extremely hard to doubt.</p>
  <p>Historical science doesn't produce weaker knowledge than experimental science. It produces knowledge in a different way, and some of its conclusions, like the age of Earth or the shared ancestry of all living things, are among the most strongly supported ideas in science.</p>

  <h2>Why this matters for your students</h2>
  {figure("{USGS}media/images/USGS%20scientists%20SeanPaul%20La%20Selle%20and%20Jason%20Padgett%20collecting%20sediment%20cores%20at%20the%20Salmon%20River%20estuary%2C%20Oregon.png", "Two scientists collecting sediment cores in a tidal marsh", "USGS scientists SeanPaul La Selle and Jason Padgett collecting sediment cores at the Salmon River estuary, Oregon. USGS (public domain).")}
  <p>When students learn that science only means experiments, they may conclude that evolution, Earth's history, or climate science are "just theories" or guesses. Understanding how historical scientists reason helps students:</p>
  <ul>
    <li>see the full range of how science builds knowledge</li>
    <li>evaluate claims about the past, from natural hazards to climate change</li>
    <li>recognize that careful reasoning from evidence is rigorous, even without a lab</li>
    <li>appreciate that many communities, including Indigenous peoples, have long kept careful knowledge of past events</li>
  </ul>

  <h2>Want to go deeper?</h2>
  <ul class="sources">
    <li>Cleland, C. E. (2002). Methodological and epistemic differences between historical science and experimental science. <em>Philosophy of Science, 69</em>(3), 474&ndash;496.</li>
    <li>Currie, A. (2018). <em>Rock, bone, and ruin: An optimist's guide to the historical sciences.</em> MIT Press.</li>
    <li>Gray, R. (2014). The distinction between experimental and historical sciences as a framework for improving classroom inquiry. <em>Science Education, 98</em>(2), 327&ndash;341.</li>
    <li>Gray, R. E. (2025). Reconstructing the past: Scientific reasoning in the historical sciences through the lens of endosymbiotic theory. <em>Science &amp; Education.</em></li>
    <li>Gray, R. E. (2026). Beyond representation: Epistemic justice in science education through the historical sciences and Indigenous knowledge. <em>Science &amp; Education.</em></li>
  </ul>
</div>
""", description="An introduction to the historical sciences and the reasoning strategies scientists use to know the past.")


# ===================================================================== Cascadia

def cascadia(page):
    alts = table(
        ["Hypothesis", "What it predicts", "What the evidence showed"],
        [["Cascadia slips gradually and doesn't produce giant earthquakes.", "No sudden drops in land level; no tsunami deposits.", "Buried soils show sudden subsidence at many sites, repeated over thousands of years."],
         ["The soils were buried slowly by rising sea level, not by sudden subsidence.", "A gradual change from forest to marsh to tidal flat.", "The contacts are sharp, and plants are buried still rooted in place, which points to a sudden drop."],
         ["The sand layers came from storms, not a tsunami.", "Sand only near the shore, in patches.", "The sand extends well inland up rivers and appears at the same level across many estuaries."],
         ["The Japanese tsunami came from somewhere else in the Pacific.", "A big earthquake recorded elsewhere around January 1700.", "By process of elimination, comparing timing and wave heights with other Pacific tsunamis, Cascadia is the most likely source."],
         ["A series of smaller earthquakes over years or decades, not one giant rupture.", "Different death dates for trees at different sites.", "Still debated, though the tree rings and the size of the Japanese tsunami favor one very large event."]])

    body = f"""
    <h2>The puzzle</h2>
    <p>Off the coast of the Pacific Northwest, the Juan de Fuca Plate slides beneath North America along a fault called the Cascadia Subduction Zone, which runs about 1,000 kilometers from northern California to Vancouver Island. Elsewhere in the world, subduction zones like this one produce the largest earthquakes on Earth: Chile in 1960, Alaska in 1964, Sumatra in 2004, Japan in 2011.</p>
    <p>But Cascadia seemed quiet. In the roughly two centuries of written records kept by settlers in the region, no great earthquake had struck there. Through most of the 20th century, scientists thought Cascadia could produce earthquakes no larger than about magnitude 7.5.</p>
    <p>Then geologists began noticing strange things along the coast. In several river estuaries in Washington, forests of dead trees stood in tidal marshes, killed by saltwater. Dig into the riverbanks, and there were old forest and marsh soils buried under layers of tidal mud, as if the land had suddenly dropped. What happened here, and when?</p>
    {figure("{USGS}thumbnails/image/CascadiaSubductionCartoon.jpg", "Block diagram of the Juan de Fuca Plate sliding beneath North America", "The Cascadia Subduction Zone. USGS (public domain).")}

    <h2>The traces</h2>
    <p>Scientists eventually assembled several independent lines of evidence.</p>
    <ul>
      <li><strong>Buried soils.</strong> In estuaries along the Washington and Oregon coasts, geologist Brian Atwater and others found marsh and forest soils abruptly buried by tidal mud: the signature of land that dropped suddenly by a meter or more, so tides flooded areas that had been above high water. Many sites show several buried soils stacked on top of each other, suggesting the same thing has happened again and again.</li>
      <li><strong>Sand sheets.</strong> Directly on top of the youngest buried soil, many sites have a thin layer of sand carried inland from the ocean, often with tiny marine organisms in it. That's what a tsunami leaves behind.</li>
      <li><strong>Ghost forests.</strong> Western red cedars killed by saltwater still stand in tidal marshes, such as along the Copalis River in Washington. Tree-ring scientist David Yamaguchi and colleagues found that the dead trees grew normally through the 1699 growing season and never started the 1700 season. They died sometime between late 1699 and spring 1700.</li>
      <li><strong>Japanese written records.</strong> Merchants, villagers, and local officials along Japan's Pacific coast recorded a tsunami on January 27 and 28, 1700, that flooded fields and destroyed houses, with no earthquake felt anywhere in Japan. It became known as an "orphan tsunami": a wave with no known parent earthquake.</li>
      <li><strong>Indigenous oral histories.</strong> Many Indigenous nations along the coast, from northern California to Vancouver Island, have long told of great shaking and flooding from the sea. Researchers who compiled these accounts found that counting back the generations in several of them places the event around 1700.</li>
      <li><strong>Offshore turbidites.</strong> Cores from the deep seafloor contain layers of underwater landslide debris set off by strong shaking. Together with the onshore record, they show that at least 19 great earthquakes have ruptured most of the Cascadia coast in the past 10,000 years or so.</li>
    </ul>
    {figure(SUBSIDENCE, "Three-panel diagram showing a coastal marsh dropping, a tsunami spreading sand, and tidal silt burying it", "How sudden subsidence and a tsunami leave a buried soil capped by sand. USGS, modified from Atwater et al. (2005) (public domain).")}

    <h2>Competing explanations</h2>
    <p>Scientists didn't accept the giant-earthquake explanation right away. Several alternatives were taken seriously.</p>
    {alts}

    <h2>How the evidence came together</h2>
    <p>Each line of evidence on its own left room for doubt. Radiocarbon dating of the buried soils could only narrow the date to within a few decades of 1700. Oral histories gave approximate timing in generations. Tree rings narrowed it to a single winter. But none of them alone could give an exact date.</p>
    <p>The Japanese records closed the gap. In 1996, seismologist Kenji Satake and colleagues worked backward from the tsunami's arrival in Japan. A tsunami takes about 10 hours to cross the Pacific from Cascadia, and because the waves were recorded at the same hour in two towns about 30 kilometers apart, the timing could be pinned down: an earthquake at about 9 p.m. on January 26, 1700, Pacific time. That fit the tree-ring evidence exactly.</p>
    <p>Satake's team also asked how big an earthquake it would take to produce waves as high as those recorded in Japan. The answer was around magnitude 9, meaning the fault likely ruptured along much of its roughly 1,000-kilometer length. Later computer models, like the Pacific Tsunami Warning Center animation below, show how such a tsunami would spread across the ocean.</p>
    <div class="video"><iframe src="https://www.youtube-nocookie.com/embed/4W2iUl0VB8c" title="Tsunami forecast model animation: Cascadia 1700" loading="lazy" allowfullscreen></iframe></div>
    <p class="credit">Animation: NOAA/NWS Pacific Tsunami Warning Center.</p>
    <p>The strength of the conclusion comes from consilience: tree-ring scientists, geologists, seismologists, historians reading Edo-period documents, and Indigenous communities passing down their histories each arrived at the same event from completely different directions.</p>

    <h2>Reasoning at work</h2>
    <ul>
      <li><strong>Analogical reasoning:</strong> Scientists used Alaska in 1964 and Chile in 1960, where they had seen coastlines drop and forests drown, to know what traces to look for in Cascadia. In 1984, seismologists Thomas Heaton and Hiroo Kanamori also argued by analogy that Cascadia looked like other subduction zones that produce giant earthquakes.</li>
      <li><strong>Retrodiction:</strong> If one great earthquake struck the whole coast, the same buried soil and sand sheet should appear at estuaries from California to British Columbia. Scientists went looking, and found them.</li>
      <li><strong>Multiple working hypotheses:</strong> Gradual slip, sea-level rise, storms, a distant source, and a series of smaller earthquakes were all tested against the evidence.</li>
      <li><strong>Model-based reasoning:</strong> Tsunami models linked the wave heights in Japan to the size of the earthquake.</li>
      <li><strong>Consilience:</strong> Independent lines of evidence point to one event on one date.</li>
    </ul>

    <div class="callout">
      <h3>Knowledge that was there all along</h3>
      <p>Indigenous peoples of the Pacific Northwest coast did not need the scientific investigations of the 1980s and 1990s to know that great earthquakes and floods strike their coast. That knowledge was carried in oral histories, place names, and practices for generations. When scientists finally took these accounts seriously, they found them consistent with the geological record.</p>
      <p>This case is a powerful example for students of how knowledge about the past can be held and passed on in more than one way. When teaching it, present oral histories as knowledge held by specific nations, not as "legends" that science later "confirmed." Where possible, use accounts shared publicly by the nations themselves.</p>
      <p><a href="{{r}}many-ways.html">Explore this idea further</a></p>
    </div>

    <h2>What's still debated</h2>
    <ul>
      <li><strong>One earthquake or several?</strong> Most evidence points to a single full-length rupture, but some scientists think a sequence of large earthquakes over a short span could explain parts of the record.</li>
      <li><strong>Exactly how big?</strong> Estimates range from about magnitude 8.7 to 9.2, depending on how the fault slipped.</li>
      <li><strong>How often?</strong> At one well-studied site in Washington, the record shows seven great earthquakes in about 3,500 years. The intervals between them average about 500 years but range from a few centuries to a millennium, and the southern part of the fault may rupture on its own more often.</li>
      <li><strong>When is the next one?</strong> No one can say. USGS estimates a 10 to 15 percent chance of a full-length, magnitude 9 Cascadia earthquake in the next 50 years. What the past tells us is that it will happen, which is why coastal communities in Oregon and Washington now have tsunami evacuation routes and building codes designed for it.</li>
    </ul>
    {figure("{USGS}thumbnails/image/Cars%20Sign.jpg", "A tsunami evacuation route sign beside a coastal road", "Tsunami evacuation route sign, Nehalem, Oregon. Photo: Nathan Wood, USGS (public domain).")}

    <h2>In the classroom</h2>
    <p><strong>Driving question:</strong> "What happened on the Pacific Northwest coast, and how could we possibly know?"</p>
    <ol>
      <li><strong>Start with the puzzle.</strong> Show the ghost forest photo with no explanation. Ask students what they notice, what they wonder, and what could have killed these trees.</li>
      <li><strong>Generate hypotheses.</strong> List every explanation students propose on a competing hypotheses chart. Keep it up for the whole unit.</li>
      <li><strong>Introduce evidence one line at a time.</strong> Use evidence cards: buried soils, sand sheets, tree rings, Japanese records, oral histories, offshore turbidites. After each one, students update the chart. Which ideas does it support? Which does it rule out?</li>
      <li><strong>Build a convergence map.</strong> Put the best explanation in the center and draw each line of evidence as an arrow pointing to it. Which arrow is strongest on its own? Why is the set of arrows stronger than any one?</li>
      <li><strong>Revise a model.</strong> Students draw a before-and-after model of the coastline, then revise it as evidence comes in.</li>
      <li><strong>Connect to the present.</strong> What does this past event mean for people living on the coast today? Look at a real tsunami evacuation map from Oregon or Washington, and discuss what a 10 to 15 percent chance in 50 years means.</li>
    </ol>
    <h3>NGSS connections</h3>
    <ul>
      <li><strong>MS-ESS2-2:</strong> Construct an explanation based on evidence for how geoscience processes have changed Earth's surface at varying time and spatial scales.</li>
      <li><strong>MS-ESS3-2:</strong> Analyze and interpret data on natural hazards to forecast future catastrophic events and inform the development of technologies to mitigate their effects.</li>
      <li><strong>HS-ESS3-1:</strong> Construct an explanation based on evidence for how the availability of natural resources, occurrence of natural hazards, and changes in climate have influenced human activity.</li>
      <li><strong>Practices:</strong> constructing explanations, engaging in argument from evidence, analyzing and interpreting data, developing and using models.</li>
    </ul>
    <h3>Common student ideas to watch for</h3>
    <ul>
      <li><em>"Scientists must have a record of it somewhere."</em> Part of the payoff is realizing there was no written record in North America at all.</li>
      <li><em>"Stories aren't evidence."</em> A chance to discuss what makes oral histories reliable, and why scientists came to rely on them.</li>
      <li><em>"If it happened in 1700, it won't happen again for a long time."</em> Intervals are irregular, and the time since 1700 is already within the range of past intervals.</li>
    </ul>

    <h2>Sources and further reading</h2>
    <ul class="sources">
      <li>Atwater, B. F. (1987). Evidence for great Holocene earthquakes along the outer coast of Washington State. <em>Science, 236</em>(4804), 942&ndash;944.</li>
      <li>Atwater, B. F., Musumi-Rokkaku, S., Satake, K., Tsuji, Y., Ueda, K., &amp; Yamaguchi, D. K. (2015). <em>The orphan tsunami of 1700: Japanese clues to a parent earthquake in North America</em> (2nd ed.). USGS Professional Paper 1707. Free online from USGS.</li>
      <li>Gray, R. E. (2026). Beyond representation: Epistemic justice in science education through the historical sciences and Indigenous knowledge. <em>Science &amp; Education.</em></li>
      <li>Heaton, T. H., &amp; Kanamori, H. (1984). Seismic potential associated with subduction in the northwestern United States. <em>Bulletin of the Seismological Society of America, 74</em>(3), 933&ndash;941.</li>
      <li>Ludwin, R. S., Dennis, R., Carver, D., McMillan, A. D., Losey, R., Clague, J., Jonientz-Trisler, C., Bowechop, J., Wray, J., &amp; James, K. (2005). Dating the 1700 Cascadia earthquake: Great coastal earthquakes in Native stories. <em>Seismological Research Letters, 76</em>(2), 140&ndash;148.</li>
      <li>Satake, K., Shimazaki, K., Tsuji, Y., &amp; Ueda, K. (1996). Time and size of a giant earthquake in Cascadia inferred from Japanese tsunami records of January 1700. <em>Nature, 379</em>, 246&ndash;249.</li>
      <li>Yamaguchi, D. K., Atwater, B. F., Bunker, D. E., Benson, B. E., &amp; Reid, M. S. (1997). Tree-ring dating the 1700 Cascadia earthquake. <em>Nature, 389</em>, 922&ndash;923.</li>
    </ul>
    <p class="credit">Image credits: Copalis River ghost forest (banner), USGS. Cascadia Subduction Zone diagram, USGS. Subsidence and tsunami sand diagram, USGS, modified from Atwater et al. (2005). Tsunami evacuation route sign, Nathan Wood, USGS. All public domain.</p>
"""
    case(page, "cascadia", "The 1700 Cascadia earthquake",
         "How scientists dated an earthquake no one in North America wrote down.",
         "{USGS}thumbnails/image/trees.jpg",
         "Dead cedar trees standing in a tidal marsh along the Copalis River, Washington",
         [("The question", "Did a giant earthquake strike the Pacific Northwest, and when?"),
          ("The answer", "About 9 p.m. on January 26, 1700, around magnitude 9"),
          ("Fields", "Geology, seismology, tree-ring dating, history, Indigenous oral tradition"),
          ("Key strategies", "Consilience, retrodiction, analogical reasoning, model-based reasoning, multiple working hypotheses"),
          ("Best for", "Middle school Earth science, high school Earth and environmental science, natural hazards units"),
          ("Big idea", "No single piece of evidence could prove the earthquake happened. Many independent lines of evidence, gathered by different people in different ways, all pointed to the same date.")],
         body, "How scientists dated the 1700 Cascadia earthquake from ghost forests, buried soils, Japanese records, and Indigenous oral histories.",
         hero_figure=annotated("{USGS}thumbnails/image/trees.jpg",
                               "Dead cedar trees standing in a grassy tidal marsh, with a geologist in an orange vest for scale",
                               [(385, 150, 388, 18, "Dead western red cedars. Their last tree rings grew in 1699."),
                                (525, 372, 296, 312, "Tidal marsh. This ground was forest until it suddenly dropped in 1700."),
                                (196, 312, 232, 272, "Geologist, for scale")],
                               "Ghost forest along the Copalis River, Washington. Photo: USGS (public domain).", 600, 410))


# ===================================================================== Mitochondria

def mitochondria(page):
    alts = table(
        ["Explanation", "What it claims", "What it predicts"],
        [["Autogenous origin", "Mitochondria formed from membranes inside an ancestral cell", "Mitochondrial genes should group with the cell's own nuclear genes"],
         ["Endosymbiosis", "Mitochondria descend from bacteria that lived inside a host cell", "Mitochondrial genes should group with bacterial genes, and mitochondria should share other bacterial features"]])
    body = f"""
    <h2>The puzzle</h2>
    <p>Mitochondria are strange for a cell part. They have their own DNA, separate from the DNA in the nucleus. They divide on their own schedule by splitting in two. They're wrapped in two membranes, not one. Biologists noticed these oddities over many decades. The question was what kind of history could explain all of them at once.</p>

    <h2>The traces</h2>
    <ul>
      <li>Mitochondria carry their own small, circular DNA, like a bacterial chromosome.</li>
      <li>Their ribosomes resemble bacterial ribosomes more than the ribosomes in the rest of the cell.</li>
      <li>They reproduce by splitting, much like bacterial cell division.</li>
      <li>Their inner membrane resembles a bacterial membrane.</li>
      <li>When scientists compare mitochondrial genes with the genes of living bacteria, the closest relatives belong to a group called the alphaproteobacteria.</li>
    </ul>

    <h2>Competing explanations</h2>
    {alts}

    <h2>How the evidence came together</h2>
    <p>The idea that some cell parts were once independent organisms goes back to the early 1900s, but it stayed on the fringe of biology for decades. In 1967, Lynn Margulis (then publishing as Lynn Sagan) brought the scattered evidence together into a single argument. Her reasoning was abductive: endosymbiosis explained a whole set of strange features that otherwise made no sense.</p>
    <p>Many biologists stayed skeptical. The decisive test came when gene sequencing became possible in the 1970s and 1980s. If endosymbiosis were right, mitochondrial genes should look bacterial, not like the genes in the cell's own nucleus. They did, and they pointed to a specific group of bacteria. Today, independent lines of evidence from cell structure, reproduction, biochemistry, and DNA all converge on the same answer.</p>
    {figure(OPENSTAX, "Diagram of an ancestral cell taking in bacteria that become mitochondria and chloroplasts", "Endosymbiotic theory. Diagram: OpenStax Biology (CC BY 4.0).")}
    <div class="callout">
      <h3>The story in one picture</h3>
      <p>Endosymbiotic theory is an explanation with a plot. An ancestral host cell takes in a bacterium. The bacterium survives inside it instead of being digested. Over many generations, the two become dependent on each other, and most of the bacterium's genes move to the host's nucleus. What remains is the mitochondrion. A similar event later gave plants and algae their chloroplasts.</p>
      <p>This is narrative reasoning: each step has to be possible on its own, and the whole sequence has to account for every trace we can still see.</p>
    </div>

    <h2>Reasoning at work</h2>
    <ul>
      <li><strong>Abduction:</strong> Margulis asked which history best explains features no one could otherwise account for.</li>
      <li><strong>Retrodiction:</strong> If mitochondria were once bacteria, their genes should still carry a bacterial signature. Scientists checked, and they do.</li>
      <li><strong>Consilience:</strong> Structure, reproduction, biochemistry, and gene sequences all point the same way.</li>
      <li><strong>Analogical reasoning:</strong> Living examples of bacteria that live inside other cells show that such partnerships can form and last.</li>
      <li><strong>Narrative reasoning:</strong> The explanation is a sequence of events (engulfment, survival, dependence, integration), and every step has to hold up.</li>
    </ul>

    <h2>What's still debated</h2>
    <ul>
      <li><strong>When did it happen?</strong> Scientists disagree about whether mitochondria arrived early or late in the origin of complex cells. In "mito-late" views, much of the cell's complexity came first. In "mito-early" views, the partnership itself drove that complexity.</li>
      <li><strong>Who was the host?</strong> The host's identity is still debated. The 2015 discovery of the Asgard archaea, close relatives of complex cells, has strengthened the idea that the host was an archaeon and raised new questions about how complex it was.</li>
      <li><strong>Was it friendly?</strong> Some researchers argue the relationship began as exploitation, with the bacterium as a parasite or as prey, rather than as cooperation.</li>
    </ul>

    <h2>In the classroom</h2>
    <p><strong>Driving question:</strong> "Why does a part of your cell have its own DNA?"</p>
    <ol>
      <li>Show an electron micrograph of mitochondria and list their strange features.</li>
      <li>Have students propose explanations for those features.</li>
      <li>Use "What traces would we expect to find if...?" to predict what each explanation says about mitochondrial genes.</li>
      <li>Reveal the sequencing evidence.</li>
      <li>Finish with an evidence convergence map.</li>
    </ol>

    <h2>Sources</h2>
    <ul class="sources">
      <li>Archibald, J. (2014). <em>One plus one equals one: Symbiosis and the evolution of complex life.</em> Oxford University Press.</li>
      <li>Gray, M. W., Burger, G., &amp; Lang, B. F. (1999). Mitochondrial evolution. <em>Science, 283</em>(5407), 1476&ndash;1481.</li>
      <li>Gray, R. E. (2025). Reconstructing the past: Scientific reasoning in the historical sciences through the lens of endosymbiotic theory. <em>Science &amp; Education.</em></li>
      <li>Pittis, A. A., &amp; Gabald&oacute;n, T. (2016). Late acquisition of mitochondria by a host with chimaeric prokaryotic ancestry. <em>Nature, 531</em>, 101&ndash;104.</li>
      <li>Sagan, L. (1967). On the origin of mitosing cells. <em>Journal of Theoretical Biology, 14</em>(3), 225&ndash;274.</li>
    </ul>
    <p class="credit">Image credits: Mitochondria, mammalian lung (banner), Louisa Howard, Dartmouth Electron Microscope Facility (public domain). Endosymbiotic theory diagram, OpenStax Biology (CC BY 4.0).</p>
"""
    case(page, "mitochondria", "The origin of mitochondria",
         "How a partnership between cells, 1.5 to 2 billion years ago, left its signature inside every cell in your body.",
         "{WIKI}0/0c/Mitochondria,_mammalian_lung_-_TEM.jpg",
         "Electron micrograph of two mitochondria with folded inner membranes",
         [("The question", "Where did mitochondria come from?"),
          ("The answer", "They descend from free-living bacteria that came to live inside another cell and never left."),
          ("Main fields", "Cell biology, biochemistry, molecular phylogenetics"),
          ("Best for", "Middle or high school life science"),
          ("NGSS", "HS-LS4-1, HS-LS1-2, MS-LS1-2")],
         body, "How scientists worked out that mitochondria were once free-living bacteria, and how to teach the case.")


# ===================================================================== Dinosaurs

def dinosaurs(page):
    alts = table(
        ["Explanation", "What it claims", "What it predicts"],
        [["Asteroid impact", "A large impact caused rapid, global devastation", "Iridium, shocked minerals, a crater of the right age, and an abrupt extinction"],
         ["Deccan volcanism", "Massive eruptions in India changed the climate over a longer period", "Extinctions spread out over time, tied to pulses of eruption"],
         ["Both", "Volcanism stressed ecosystems, and the impact delivered the final blow", "Some decline before the boundary, then a sudden drop at the boundary"]])
    body = f"""
    <h2>The puzzle</h2>
    <p>At the end of the Cretaceous period, the non-bird dinosaurs, the ammonites, and many other groups of living things vanish from the fossil record. For most of the twentieth century, scientists proposed dozens of explanations, from climate change to disease to competition with mammals. None of them could be tested very well.</p>

    <h2>The traces</h2>
    <ul>
      <li>A thin clay layer at the Cretaceous&ndash;Paleogene boundary, found in rocks around the world</li>
      <li>An unusually high amount of the element iridium in that clay</li>
      <li>Shocked quartz and tiny glass spherules in the boundary layer</li>
      <li>A buried crater about 180 km across on Mexico's Yucat&aacute;n Peninsula</li>
      <li>Enormous lava flows in India, the Deccan Traps, erupted around the same time</li>
    </ul>

    <h2>Competing explanations</h2>
    {alts}

    <h2>How the evidence came together</h2>
    <ol class="timeline">
      <li><span class="when">1980: Iridium</span>In the late 1970s, geologist Walter Alvarez was studying a thin clay layer at the Cretaceous&ndash;Paleogene boundary near Gubbio, Italy. He wanted to know how long the layer took to form. His father, the Nobel Prize&ndash;winning physicist Luis Alvarez, suggested measuring iridium, which falls to Earth in meteorite dust at a fairly steady rate. The clay held far more iridium than expected. Iridium is rare in Earth's crust but common in asteroids, so the team, with chemists Frank Asaro and Helen Michel, proposed in 1980 that a large asteroid had struck the Earth.</li>
      <li><span class="when">1980s: More traces</span>The proposal set off a long, sometimes bitter controversy. But other traces kept turning up in the boundary layer, including shocked quartz, which forms under the extreme pressures of an impact, and tiny glass spherules made of melted and splashed rock.</li>
      <li><span class="when">1991: The crater</span>An impact large enough to cause a global extinction should have left a crater. In 1991, Alan Hildebrand, William Boynton, and colleagues identified the buried Chicxulub structure on Mexico's Yucat&aacute;n Peninsula as the likely impact site. Earlier geophysical surveys by an oil company had picked up hints of it.</li>
      <li><span class="when">2010: A consensus</span>An international team of 41 scientists reviewed the evidence and concluded that the Chicxulub impact best explains the extinction.</li>
    </ol>
    {figure(KPG, "A thin dark layer of rock between lighter layers, with a hand for scale", "The Cretaceous&ndash;Paleogene boundary, with a hand for scale. The layer that records one of the biggest events in the history of life is about as thick as a finger. Photo: Federal Highway Administration (public domain).")}
    <p>That thinness is itself evidence. A layer laid down quickly, everywhere at once, fits a sudden catastrophe better than a slow decline.</p>

    <h2>Reasoning at work</h2>
    <ul>
      <li><strong>Abduction:</strong> The Alvarez team asked what could explain so much iridium in a single thin layer.</li>
      <li><strong>Retrodiction:</strong> An impact big enough to cause a global extinction should have left a crater of the right age. Scientists went looking and found one.</li>
      <li><strong>Consilience:</strong> Geochemistry (iridium), mineralogy (shocked quartz), geophysics (the buried crater), and the fossil record all point to the same event.</li>
      <li><strong>Multiple working hypotheses:</strong> The volcanism hypothesis is still being tested alongside the impact hypothesis.</li>
      <li><strong>Narrative reasoning:</strong> Scientists reconstruct a sequence of consequences, from the impact to global darkness and cooling to the collapse of food webs.</li>
    </ul>

    <h2>What's still debated</h2>
    <ul>
      <li><strong>How much did volcanism matter?</strong> Not everyone accepted the 2010 consensus. Some scientists, led by paleontologist Gerta Keller, argue that the Deccan Traps eruptions in India played the main role in a more gradual extinction.</li>
      <li><strong>A one-two punch?</strong> A growing number of scientists favor a combined explanation: Deccan volcanism stressed ecosystems, and the Chicxulub impact delivered the final blow. Pinning down the exact timing of the eruptions is key to testing this idea.</li>
    </ul>
    <p>This case shows students that a strong scientific consensus can still leave open questions about the details, and that those questions are where much of the current research happens.</p>

    <h2>In the classroom</h2>
    <p><strong>Driving question:</strong> "How can a layer of clay thinner than your finger tell us what killed the dinosaurs?"</p>
    <ol>
      <li>Show the boundary photo and ask what students notice.</li>
      <li>Introduce the iridium measurement and ask what could explain it.</li>
      <li>Have students predict what an impact should leave behind, and what volcanism should leave behind.</li>
      <li>Reveal the evidence piece by piece: shocked quartz, spherules, the Chicxulub crater.</li>
      <li>End with the volcanism debate, using a competing hypotheses chart.</li>
    </ol>

    <h2>Sources</h2>
    <ul class="sources">
      <li>Alvarez, L. W., Alvarez, W., Asaro, F., &amp; Michel, H. V. (1980). Extraterrestrial cause for the Cretaceous-Tertiary extinction. <em>Science, 208</em>(4448), 1095&ndash;1108.</li>
      <li>Alvarez, W. (1997). <em>T. rex and the crater of doom.</em> Princeton University Press.</li>
      <li>Hildebrand, A. R., et al. (1991). Chicxulub crater: A possible Cretaceous/Tertiary boundary impact crater on the Yucat&aacute;n Peninsula, Mexico. <em>Geology, 19</em>(9), 867&ndash;871.</li>
      <li>Schulte, P., et al. (2010). The Chicxulub asteroid impact and mass extinction at the Cretaceous-Paleogene boundary. <em>Science, 327</em>(5970), 1214&ndash;1218.</li>
    </ul>
    <p class="credit">Image credits: Shaded relief of the Yucat&aacute;n Peninsula showing the Chicxulub crater rim (banner), NASA/JPL. K-Pg boundary, Federal Highway Administration. Both public domain.</p>
"""
    case(page, "dinosaurs", "The end of the dinosaurs",
         "A thin layer of clay, a buried crater, and a debate that isn't quite over.",
         CHICXULUB,
         "Shaded relief map of the Yucatan Peninsula, Mexico",
         [("The question", "What caused the mass extinction 66 million years ago that ended the age of dinosaurs?"),
          ("The leading answer", "An asteroid impact at Chicxulub, Mexico, with ongoing debate about the role of massive volcanic eruptions in India"),
          ("Main fields", "Geology, geochemistry, paleontology, planetary science"),
          ("Best for", "High school, or advanced middle school"),
          ("NGSS", "MS-LS4-1, MS-ESS1-4, HS-LS4-5, HS-ESS2-7")],
         body, "How scientists worked out what ended the age of dinosaurs, and how to teach the case.")


# ===================================================================== Classroom

def classroom(page):
    ngss = table(
        ["Standard", "What students do", "Reasoning strategies"],
        [["MS-ESS1-4", "Explain how rock strata are used to organize Earth's 4.6-billion-year history into the geologic time scale", "Retrodiction, narrative reasoning"],
         ["MS-ESS2-2", "Explain how geoscience processes have changed Earth's surface at very different scales of time and space", "Analogical reasoning, model-based reasoning"],
         ["MS-ESS2-3", "Use fossils, rocks, continental shapes, and seafloor structures as evidence of past plate motions", "Consilience"],
         ["MS-ESS3-2", "Use data on natural hazards to forecast future catastrophic events and inform mitigation", "Retrodiction, model-based reasoning"],
         ["MS-LS4-1", "Analyze and interpret patterns in the fossil record to document the history of life", "Analogical reasoning, narrative reasoning"],
         ["MS-LS4-2", "Use anatomical similarities and differences to infer evolutionary relationships", "Abduction, consilience"],
         ["HS-LS4-1", "Communicate how multiple lines of empirical evidence support common ancestry and evolution", "Consilience"],
         ["HS-ESS1-2", "Explain the Big Bang theory using astronomical evidence such as light spectra and the composition of matter", "Abduction, retrodiction"],
         ["HS-ESS1-6", "Use ancient Earth materials, meteorites, and other planetary surfaces to construct an account of Earth's early history", "Consilience, analogical reasoning"],
         ["HS-ESS3-1", "Explain how natural resources, natural hazards, and climate change have influenced human activity", "Narrative reasoning, multiple working hypotheses"]], "compare codes")
    ideas = table(
        ["What students often say", "Building on it"],
        [["\"Real science needs an experiment.\"", "Experiments are powerful, but they aren't the only way to test ideas. Ask what experiment could tell us why the dinosaurs died out, then look at how scientists actually answered that question."],
         ["\"No one was there, so we can't really know.\"", "No one watches a star form from start to finish either, yet astronomers study it by reasoning from the evidence they can observe. Ask what makes some explanations of the past better supported than others."],
         ["\"It's just a theory, so it's a guess.\"", "Well-supported explanations of the past are tested against many independent lines of evidence. Use an evidence convergence map to show why agreement across fields matters."],
         ["\"Scientists keep changing their minds, so why trust them?\"", "Revision in light of new evidence is a strength. Show how the Cascadia explanation grew stronger as each new line of evidence was added."],
         ["\"The past must have worked differently.\"", "Sometimes conditions were different, but the underlying processes were the same. Compare ancient ripple marks or layers with ones forming today."]])

    page("classroom.html", "In the classroom | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>In the classroom</h1>
  <p class="dek">Routines, standards, and assessment ideas for bringing historical reasoning into your science classroom.</p>
</div>
<div class="hero-image">
  <img src="{{USGS}}thumbnails/image/Grand%20Canyon%20Rocks_0.jpg" alt="Black-and-white photograph of layered rock in the Grand Canyon">
</div>
<div class="prose">
  <p>Historical reasoning isn't a separate unit. It's a way of thinking students can practice whenever they ask how we know what happened in the past, whether in Earth science, life science, or space science. The routines below are short, repeatable, and work with almost any case. Each one makes a strategy from the <a href="{{r}}historical-sciences.html">reasoning toolkit</a> visible to students.</p>
  <p><strong>Printable materials:</strong> every case has a set of evidence cards to cut out and hand out one at a time, and there are <a href="{{r}}templates.html">blank templates</a> for the competing hypotheses chart and the evidence convergence map.</p>

  <h2>Teaching routines</h2>
  <ol class="routines">
    <li><h3>Historical or experimental?</h3>
      <p>Give small groups a stack of cards, each describing a real scientific question, such as "Does fertilizer increase bean plant growth?" or "What caused the dinosaurs to go extinct?" Groups sort the cards into questions answered mainly by experiments and questions answered mainly by reasoning from traces, then explain their choices. Expect debate. Many real questions use both, and that's the point.</p>
      <p><em>Good for:</em> opening a unit, and surfacing the common idea that experiments are the only real science.</p></li>
    <li><h3>"What traces would we expect to find if...?"</h3>
      <p>Before showing any evidence, pose a hypothesis and ask what it predicts. "If a giant earthquake struck the Pacific Northwest 300 years ago, what would we expect to find today?" Students list the traces they'd expect (drowned trees, buried soils, sand layers, records of a tsunami somewhere else), then compare their list with what scientists actually found. This is retrodiction, and it shows students that hypotheses about the past make testable predictions.</p></li>
    <li><h3>Competing hypotheses chart</h3>
      <p>Keep a running chart with one column for each hypothesis and one row for each piece of evidence. Students mark whether each piece of evidence supports a hypothesis, contradicts it, or doesn't help tell them apart. The chart keeps multiple working hypotheses in play and stops the class from settling too early on the first idea that fits.</p></li>
    <li><h3>Evidence convergence map</h3>
      <p>Have students draw each independent line of evidence as an arrow pointing toward the explanation it supports. When arrows from very different sources (tree rings, sediment layers, written records from another continent) point to the same conclusion, students can see consilience at work and explain why that agreement is more convincing than any single line of evidence.</p></li>
    <li><h3>Model, then revise</h3>
      <p>Ask students to draw an initial model that explains a puzzling trace, then revise it as new evidence arrives. Keeping every version shows how explanations of the past are built and improved over time. This routine draws on model-based inquiry, in which students develop, test, and revise models of phenomena. For full units built this way, see <em>Model-Based Inquiry in Biology</em> (NSTA Press, 2023).</p></li>
    <li><h3>Trace of the Month</h3>
      <p>Once a month, post a single photo of a trace from the past with no explanation. Students write what they notice, what they think happened, and what other evidence would help them decide. At the end of the month, reveal what scientists think and how they know.</p>
      {figure("{USGS}thumbnails/image/Glen%20Canyon18.jpg", "A block of sandstone with ripple marks on its surface", "Ripple marks in Jurassic sandstone of the Carmel Formation near Page, Arizona. USGS Geology and Ecology of National Parks (public domain).")}
      <p>These ripple marks make a good first trace. Did water or wind make them, and how could we tell? (Hint: compare them with ripples forming today on a beach or a dune. That's analogical reasoning.)</p></li>
  </ol>

  <h2>Start with a case</h2>
  <p>These routines work best with a real puzzle. Each <a href="{{r}}cases/index.html">case study</a> includes a driving question, a suggested sequence, and NGSS connections. The <a href="{{r}}cases/cascadia.html">1700 Cascadia earthquake</a> is a good first case: the traces are vivid, the competing explanations are easy to state, and the evidence comes from tree rings, mud layers, Indigenous oral histories, and written records from Japan. For an Arizona connection, try <a href="{{r}}cases/meteor-crater.html">Meteor Crater</a>.</p>

  <h2>Connecting to the NGSS</h2>
  <p>The NGSS don't use the phrase "historical sciences," but many performance expectations ask students to reason about the past from present-day evidence. The table lists some of the clearest fits and the reasoning strategies each one calls on.</p>
  {ngss}
  <h3>Two standards that say it outright</h3>
  <p><strong>MS-LS4-1</strong> asks students to analyze the fossil record "under the assumption that natural laws operate today as in the past." That assumption is the foundation of analogical reasoning, written right into the standard. It's worth making explicit with students: why is it reasonable to assume ripples formed the same way 170 million years ago as they do today?</p>
  <p><strong>MS-ESS3-2</strong> rests on a disciplinary core idea stating that mapping the history of natural hazards in a region, combined with an understanding of related geologic forces, can help forecast the locations and likelihoods of future events. In other words, historical reasoning is the forecasting method. Cascadia is a perfect example.</p>
  <p>The NGSS also name the idea behind this whole site. One of the nature of science themes in Appendix H is that "Scientific Investigations Use a Variety of Methods." Historical reasoning is one of those methods, and these routines give students a way to see it.</p>

  <h2>Common student ideas</h2>
  <p>Students bring ideas about science and the past that are reasonable starting points but incomplete. Here are some you're likely to hear, and ways to build on them.</p>
  {ideas}

  <h2>Assessing historical reasoning</h2>
  <p>You can assess historical reasoning the same way you assess any scientific practice: by asking students to use it. These prompts work with any case.</p>
  <ul>
    <li><strong>Retrodiction.</strong> "If this hypothesis were true, what traces would we expect to find? Which of them have we found?"</li>
    <li><strong>Competing explanations.</strong> "Name two explanations scientists considered. What evidence helped them choose between them?"</li>
    <li><strong>Consilience.</strong> "Which two lines of evidence are the most independent of each other? Why does their agreement matter?"</li>
    <li><strong>Analogy.</strong> "What process happening today helps us explain this trace? How confident should we be that it worked the same way in the past?"</li>
    <li><strong>Uncertainty.</strong> "What part of this explanation is still debated? What new evidence would help settle it?"</li>
    <li><strong>Transfer.</strong> "Here's a trace you haven't seen before. Propose two explanations and describe the evidence that would tell them apart."</li>
  </ul>
  <p>Strong answers name specific evidence, explain how it connects to the explanation, and acknowledge what remains uncertain. Students don't need to use the formal names of the strategies to reason well.</p>

  <div class="callout">
    <h3>A note on teaching contested topics</h3>
    <p>Some historical sciences, especially evolution and the age of the Earth, can feel controversial to students and families. Focusing on <em>how</em> scientists know, not just <em>what</em> they've concluded, often helps. Students can examine the evidence and reasoning for themselves, and the question shifts from "Do you believe this?" to "What does the evidence support, and how strongly?" Starting with less charged cases, such as Cascadia or Meteor Crater, lets students practice the reasoning before applying it to topics that may feel more personal.</p>
    <p><a href="{{r}}pushback.html">When students push back: responses to common challenges</a></p>
  </div>
  <p class="credit">Image credits: Grand Canyon rock layers (banner) and Glen Canyon ripple marks, USGS Geology and Ecology of National Parks. Both public domain.</p>
</div>
""", description="Classroom routines, NGSS connections, and assessment ideas for teaching historical reasoning.")


# ===================================================================== Many ways

def many_ways(page):
    cards = [
        ("{USGS}thumbnails/image/trees.jpg", "Dead cedar trees standing in a tidal marsh", "Cascadia, 1700",
         "<p>Makah, Quileute, Huu-ay-aht, Yurok, and other nations along the Pacific Northwest coast tell of violent shaking and great floods from the sea, including accounts of a struggle between Thunderbird and Whale. Ruth Ludwin and her colleagues showed how these stories fit the geological evidence for the great earthquake and tsunami of January 1700.</p><p><a href=\"{r}cases/cascadia.html\">Read the full case</a></p>"),
        ("https://pubs.usgs.gov/of/1997/of97-487/site/craterlake.jpg", "Crater Lake and Wizard Island seen from the caldera rim", "Mount Mazama, 7,700 years ago",
         "<p>Mount Mazama erupted and collapsed about 7,700 years ago, forming the caldera that holds Crater Lake, called Giiwas by the Klamath. Klamath oral tradition tells of a battle between Llao, a spirit of the world below, and Skell, a spirit of the world above, that ended when Llao's mountain fell in on itself. Many scholars see in these accounts a memory of the eruption. Sandals found beneath Mazama ash at Fort Rock Cave show that people were living in the region at the time.</p>"),
        ("{WIKI}9/98/2004IndianOceanTsunami.jpg", "Map of the Indian Ocean showing tsunami travel times in hours from the 2004 earthquake", "Smong, Simeulue Island",
         "<p>After a deadly tsunami struck Simeulue Island, Indonesia, in 1907, survivors passed down a lesson through stories, songs, and lullabies: when the ground shakes hard and the sea pulls back, run to high ground. They called the wave <em>smong</em>. When the 2004 Indian Ocean tsunami arrived, people ran. Only 7 of the island's 78,128 people died, while more than 160,000 died in neighboring Aceh.</p>"),
    ]
    card_html = "".join(f"""
    <article class="story">
      <img src="{img}" alt="{alt}" loading="lazy">
      <h3>{title}</h3>
      {text}
    </article>""" for img, alt, title, text in cards)

    page("many-ways.html", "Many ways of knowing the past | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>Many ways of knowing the past</h1>
  <p class="dek">Oral histories, Indigenous knowledge, and what counts as evidence about the past.</p>
</div>
<div class="hero-image">
  <img src="{{USGS}}vhp_img1264.jpg" alt="Aerial view of Crater Lake, Oregon, a deep blue lake filling a volcanic caldera">
</div>
<div class="prose">
  <p>Western science isn't the only tradition that keeps careful records of the past. Many Indigenous communities hold oral histories that describe earthquakes, eruptions, floods, and tsunamis, sometimes long before scientists pieced together the same events from rocks and sediments. This page is about what those histories can teach us, and about how we talk about them in science classrooms.</p>
  <p>Two hierarchies often shape how students learn to think about evidence. The first ranks the experimental sciences above the historical sciences, as if reasoning from traces were second-rate. The second ranks written, Western scientific records above oral and Indigenous knowledge. The rest of this site pushes back on the first. This page pushes back on the second.</p>

  <h2>Why this is about justice</h2>
  <p>The philosopher Miranda Fricker uses the term <strong>epistemic injustice</strong> for wrongs done to people in their capacity as knowers. <em>Testimonial injustice</em> happens when someone's word is given less credibility because of prejudice about who they are. <em>Hermeneutical injustice</em> happens when a group lacks the shared concepts needed to make sense of its experience, often because that group was shut out of the places where those concepts were made.</p>
  <p>Both apply to the history of science. For a long time, Indigenous accounts of past events were dismissed as myth, even when they described real events with remarkable accuracy. Taking these accounts seriously as records of the past isn't only more respectful. It's better science.</p>

  <h2>Oral histories as records of the past</h2>
  <p>Here are three places where oral histories and scientific evidence tell the story of the same event.</p>
</div>
<div class="stories">{card_html}
</div>
<div class="prose">
  <div class="callout">
    <h3>More than a source of data</h3>
    <p>It's tempting to treat oral histories as just another line of evidence, useful when they confirm what scientists found. That misses something important. These histories are part of living knowledge systems, with their own ways of observing, remembering, and teaching. The smong story didn't only record a past event. It told people what to do, and it saved lives. Respecting these traditions means valuing them on their own terms, not only when they agree with Western science.</p>
  </div>

  <h2>Teaching respectfully</h2>
  <ul>
    <li><strong>Name specific nations.</strong> Say "Makah" or "Klamath," not just "Native Americans." Use the names communities use for themselves and for their places.</li>
    <li><strong>Use the present tense.</strong> Indigenous nations and their knowledge systems are living and ongoing, not only part of the past.</li>
    <li><strong>Be careful with "myth" and "legend."</strong> These words can suggest a story is less true. "Oral history" or "oral tradition" is usually a better choice.</li>
    <li><strong>Use what communities have chosen to share.</strong> Some stories are meant only for certain people, places, or seasons. Rely on published accounts and materials created by or with Indigenous communities.</li>
    <li><strong>Invite, don't extract.</strong> When possible, invite local Indigenous educators or knowledge holders to share with your class, and compensate them for their time and expertise.</li>
    <li><strong>Start close to home.</strong> Learn whose land your school is on and whether those nations have shared knowledge about local landscapes and events.</li>
  </ul>

  <h2>In the classroom</h2>
  <ul>
    <li>After students work through the Cascadia case, ask: "What did the oral histories tell us that the geology couldn't? What did the geology tell us that the oral histories couldn't?"</li>
    <li>Compare smong with modern tsunami evacuation signs. What makes a warning work? Why did a story succeed where many warning systems fail?</li>
    <li>Discuss: Why might scientists in the past have dismissed these accounts? What would they have needed to change in order to take them seriously?</li>
    <li>For a broader framework, see Bang and Medin (2010) on bringing multiple ways of knowing into science learning.</li>
  </ul>

  <h3>A work in progress</h3>
  <p>This page is still growing. If you're an Indigenous educator or community member and see something that should be changed, added, or removed, we would be grateful to hear from you. Please email Ron Gray at <a href="mailto:ron.gray@nau.edu">ron.gray@nau.edu</a>.</p>

  <h2>Want to go deeper?</h2>
  <ul class="sources">
    <li>Bang, M., &amp; Medin, D. (2010). Cultural processes in science education: Supporting the navigation of multiple epistemologies. <em>Science Education, 94</em>(6), 1008&ndash;1026.</li>
    <li>Cajete, G. (2000). <em>Native science: Natural laws of interdependence.</em> Clear Light Publishers.</li>
    <li>Fricker, M. (2007). <em>Epistemic injustice: Power and the ethics of knowing.</em> Oxford University Press.</li>
    <li>Gray, R. E. (2026). Beyond representation: Epistemic justice in science education through the historical sciences and Indigenous knowledge. <em>Science &amp; Education.</em></li>
    <li>Ludwin, R. S., et al. (2005). Dating the 1700 Cascadia earthquake: Great coastal earthquakes in native stories. <em>Seismological Research Letters, 76</em>(2), 140&ndash;148.</li>
    <li>McAdoo, B. G., Dengler, L., Prasetya, G., &amp; Titov, V. (2006). Smong: How an oral history saved thousands on Indonesia's Simeulue Island during the December 2004 and March 2005 tsunamis. <em>Earthquake Spectra, 22</em>(S3), S661&ndash;S669.</li>
    <li>Medina, J. (2012). <em>The epistemology of resistance.</em> Oxford University Press.</li>
    <li>Nunn, P. (2018). <em>The edge of memory: Ancient stories, oral tradition and the post-glacial world.</em> Bloomsbury Sigma.</li>
  </ul>
  <p class="credit">Image credits: Crater Lake aerial view (banner), Mike Doukas, USGS. Copalis ghost forest, USGS. Crater Lake and Wizard Island, David E. Wieprecht, USGS. 2004 Indian Ocean tsunami travel time map, NOAA. All public domain.</p>
</div>
""", description="Oral histories, Indigenous knowledge, and epistemic justice in teaching the historical sciences.")


# ===================================================================== Channeled Scablands

def scablands(page):
    alts = table(
        ["Explanation", "What it claims", "What the evidence showed"],
        [["Slow erosion by ordinary rivers", "Rivers and streams carved the channels gradually over very long times", "The channels, dry waterfalls, and gravel bars are far larger than any ordinary river could make, and many channels have no river at all"],
         ["Glaciers", "Ice sheets scraped out the channels", "Many of the features are shaped by flowing water, and much of the scabland lies beyond where the ice sheets reached"],
         ["One great flood (Bretz, 1923)", "A single catastrophic flood swept across the plateau", "Explained the landforms, but Bretz couldn't say where so much water came from"],
         ["Many floods from glacial Lake Missoula", "An ice-dammed lake in Montana filled and burst again and again", "Giant ripples, the lake's old shorelines, and dozens of stacked flood layers separated by non-flood sediment"]])
    body = f"""
    <h2>The puzzle</h2>
    <p>Eastern Washington is dry country, covered in rich, wind-blown soil over dark volcanic basalt. But cut into that landscape is something strange: a branching maze of deep canyons with no rivers in them, cliffs shaped like enormous waterfalls with no water flowing over them, long tracts where the soil has been stripped away down to bare rock, and huge mounds of gravel. Geologist J Harlen Bretz named this landscape the Channeled Scabland.</p>
    <p>In the early 1900s, most geologists explained landscapes with slow, gradual processes acting over long stretches of time. The idea that the present is the key to the past, and that the processes we see today are enough to explain the rocks, had been a foundation of geology since the 1800s. So when Bretz looked at the scablands and saw the work of a flood bigger than anything in human experience, he was proposing something most of his colleagues considered unscientific.</p>
    {annotated("{USGS}thumbnails/image/gc19.jpg", "Basalt cliffs curving around a set of lakes at Dry Falls", [(250, 150, 30, 18, "Cliffs of the former waterfall, about 350 feet high"), (610, 120, 540, 18, "The lip of the falls, where the floodwater poured over"), (110, 285, 24, 470, "Plunge pools, scoured out where the water crashed down")], "Dry Falls, Washington: the cliffs of an ancient waterfall about 3 miles wide. USGS Geology and Ecology of National Parks (public domain).", 800, 600)}

    <h2>The traces</h2>
    <ul>
      <li><strong>Dry coulees.</strong> Deep canyons cut into basalt, such as the Grand Coulee, many with no river in them today.</li>
      <li><strong>Dry Falls.</strong> A 350-foot-high, 3-mile-wide set of scalloped cliffs where water once poured over, with a lake at the base that marks the old plunge pool.</li>
      <li><strong>Scoured basalt.</strong> Long, branching tracts where the soil has been stripped away, leaving bare, broken rock.</li>
      <li><strong>Giant current ripples.</strong> In western Montana and in the scablands, ridges of gravel tens of feet high, spaced like the ripples in a sandy streambed.</li>
      <li><strong>Stranded boulders.</strong> Boulders of rock that doesn't belong in the region, carried far from their source.</li>
      <li><strong>Old shorelines.</strong> Horizontal lines etched into the hills around Missoula, Montana, marking the levels of a lake that no longer exists.</li>
      <li><strong>Stacked flood layers.</strong> In valleys of southern Washington, about 40 layers of flood-laid sand and silt, stacked one on top of another.</li>
    </ul>

    <h2>Competing explanations</h2>
    {alts}

    <h2>How the evidence came together</h2>
    <ol class="timeline">
      <li><span class="when">1923: An outrageous hypothesis</span>After two summers of fieldwork, Bretz published his conclusion that a catastrophic flood had carved the coulees, dry waterfalls, and scoured basalt. He argued that no other explanation fit the evidence. But he had a serious problem: he couldn't say where the water came from.</li>
      <li><span class="when">1927: A hostile reception</span>Bretz presented his evidence to geologists at a meeting in Washington, D.C. Many of the field's leaders rejected it, proposing other explanations instead. Bretz didn't back down.</li>
      <li><span class="when">1925 to the 1940s: Finding the water</span>USGS geologist Joseph Pardee had suggested to Bretz in 1925 that a draining glacial lake could supply that much water. Pardee kept working, and in the early 1940s he reported giant current ripples of gravel, 30 to 50 feet high, in western Montana. They showed that water had once rushed out of glacial Lake Missoula, a lake held back by an ice dam, at enormous speed. At its largest, the lake held more than 500 cubic miles of water.</li>
      <li><span class="when">1950s to 1979: Vindication</span>As more geologists saw the evidence for themselves, including giant ripples in the scablands, the consensus shifted to Bretz's side. In 1979, in his 90s, he received the Penrose Medal, the Geological Society of America's highest award.</li>
      <li><span class="when">1980: Not one flood, but many</span>USGS geologist Richard Waitt argued that each of the roughly 40 stacked flood layers in southern Washington records a separate flood. Thin layers of wind-blown dust and volcanic ash between them show that time passed between floods. His explanation: the ice dam failed whenever the lake grew deep enough to float it, the lake drained, the ice advanced again, and the lake refilled within decades. Lake Missoula emptied dozens of times.</li>
    </ol>

    <div class="callout">
      <h3>Catastrophe, explained</h3>
      <p>Geologists resisted Bretz partly because his flood seemed to break a basic rule of geology: explain the past with processes we can see working today. Waitt's work resolved the tension in a surprising way. Glacial outburst floods still happen today, in places like Iceland, where meltwater builds up under or behind ice until the ice gives way. The Missoula floods were the same kind of event, only far bigger, repeated again and again. The catastrophe turned out to follow ordinary physical rules after all.</p>
      <p>This makes the Scablands a great case for asking students: when should scientists stick with a well-established principle, and when should strong evidence make them question it?</p>
    </div>

    <h2>Reasoning at work</h2>
    <ul>
      <li><strong>Abduction:</strong> Bretz asked what single explanation could account for all the strange landforms at once.</li>
      <li><strong>Multiple working hypotheses:</strong> Slow river erosion, glaciers, one great flood, and many floods were all weighed against the evidence.</li>
      <li><strong>Retrodiction:</strong> If enormous floods poured out of Lake Missoula, they should have left traces where the water drained, such as giant ripples. Pardee found them.</li>
      <li><strong>Analogical reasoning:</strong> Ordinary ripples in streams helped geologists recognize the giant ripples. Modern glacial outburst floods in Iceland helped explain how an ice-dammed lake could empty again and again.</li>
      <li><strong>Checking assumptions:</strong> The assumption that the past must have worked slowly made it hard for geologists to see what the scablands were telling them.</li>
    </ul>

    <h2>What's still debated</h2>
    <ul>
      <li><strong>How many floods, and how big?</strong> Most geologists now accept that there were dozens of floods, but how many there were and how large each one was are still being worked out.</li>
      <li><strong>Earlier ice ages.</strong> The scablands also hold traces of floods from earlier glacial periods, but their source, timing, and size are still poorly understood.</li>
      <li><strong>Exact timing.</strong> Most estimates place the last series of floods roughly 18,000 to 15,000 years ago, and refining those dates is ongoing work.</li>
    </ul>

    <h2>In the classroom</h2>
    <p><strong>Driving question:</strong> "What could carve canyons in a desert where no rivers flow?"</p>
    <ol>
      <li>Show the satellite image and the Dry Falls photo with no explanation. Ask what students notice and wonder.</li>
      <li>Have students propose explanations and start a competing hypotheses chart.</li>
      <li>Introduce the evidence cards one at a time and update the chart.</li>
      <li>Stage the 1927 debate. Assign some students to argue for slow, gradual erosion using the best arguments of the time. What was the strongest objection to Bretz? (Where did the water come from?)</li>
      <li>Reveal Pardee's giant ripples and glacial Lake Missoula.</li>
      <li>Look at the stacked flood layers. One flood or many? What would each answer predict?</li>
      <li>Discuss: Were Bretz's critics being bad scientists? What should it take to overturn a well-established idea?</li>
    </ol>
    <p><em>Extension:</em> In a stream table, compare what a slow trickle and a sudden release of water do to the same sediment. Treat it as analogical reasoning about the process, not as a recreation of the floods.</p>

    <h2>Sources</h2>
    <ul class="sources">
      <li>Baker, V. R. (2022). J Harlen Bretz (1882&ndash;1981): Outrageous geological hypothesizer. <em>GSA Today, 32</em>(5).</li>
      <li>Bretz, J H. (1923). The Channeled Scablands of the Columbia Plateau. <em>Journal of Geology, 31</em>(8), 617&ndash;649.</li>
      <li>National Park Service. <em>Ice Age Floods National Geologic Trail.</em> nps.gov/iafl</li>
      <li>Pardee, J. T. (1942). Unusual currents in glacial Lake Missoula, Montana. <em>Geological Society of America Bulletin, 53</em>(11), 1569&ndash;1600.</li>
      <li>Soennichsen, J. (2008). <em>Bretz's flood: The remarkable story of a rebel geologist and the world's greatest flood.</em> Sasquatch Books.</li>
      <li>Waitt, R. B. (1980). About forty last-glacial Lake Missoula j&ouml;kulhlaups through southern Washington. <em>Journal of Geology, 88</em>(6). https://doi.org/10.1086/628553</li>
      <li>Waitt, R. B. (1985). Case for periodic, colossal j&ouml;kulhlaups from Pleistocene glacial Lake Missoula. <em>Geological Society of America Bulletin, 96</em>(10), 1271&ndash;1286.</li>
    </ul>
    <p class="credit">Image credits: Lower Grand Coulee below Dry Falls (banner), NPS/Dunbar, via NPGallery. Dry Falls, USGS Geology and Ecology of National Parks. Both public domain.</p>
"""
    case(page, "scablands", "The Channeled Scablands",
         "A landscape too strange for its time, a geologist who wouldn't back down, and a lake that emptied dozens of times.",
         "{r}assets/img/scablands-lower-grand-coulee.jpg",
         "A wide, flat-floored canyon with basalt cliffs on both sides and only a small stream winding through it",
         [("The question", "What carved the dry canyons, giant waterfalls, and bare rock of eastern Washington?"),
          ("The answer", "Dozens of enormous floods from glacial Lake Missoula at the end of the last ice age"),
          ("Main fields", "Geology, geomorphology, hydrology"),
          ("Best for", "Middle or high school Earth science"),
          ("NGSS", "MS-ESS2-2, HS-ESS2-5")],
         body, "How geologists came to accept that giant Ice Age floods carved the Channeled Scablands, and how to teach the case.",
         hero_caption="Lower Grand Coulee, just below Dry Falls. A small stream winds along the floor of a canyon carved by floodwater. Photo: NPS/Dunbar (public domain).")


# ===================================================================== Meteor Crater

METEOR_BODY = '''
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
'''


def meteor(page):
    case(page, "meteor-crater", "Meteor Crater",
         "A hole in the Arizona desert, a famous geologist's wrong answer, and the mineral that settled it.",
         "{USGS}thumbnails/image/hwb00352.jpg",
         "Black-and-white aerial photograph of Meteor Crater with a road leading to its rim",
         [("The question", "What made the giant crater east of Flagstaff, Arizona?"),
          ("The answer", "An iron meteorite impact about 50,000 years ago"),
          ("Main fields", "Geology, mineralogy, planetary science"),
          ("Best for", "Middle or high school Earth and space science"),
          ("NGSS", "HS-ESS1-6, MS-ESS1-4, MS-ESS2-2")],
         METEOR_BODY, "How scientists worked out what made Meteor Crater in Arizona, and how to teach the case.",
         hero_figure=annotated("{USGS}thumbnails/image/hwb00352.jpg",
                               "Black-and-white aerial photograph of Meteor Crater with a road and buildings at its rim",
                               [(330, 212, 300, 70, "Raised rim, about 45 m above the plain"),
                                (430, 300, 560, 250, "Crater floor, about 170 m below the rim"),
                                (590, 370, 600, 450, "Hummocky ground of debris thrown out of the crater"),
                                (215, 332, 30, 420, "Buildings and road, for scale")],
                               "Aerial view of Meteor Crater. Photo: USGS (public domain).", 800, 628))
