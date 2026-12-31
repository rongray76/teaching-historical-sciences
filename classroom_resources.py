"""Ready-to-use classroom materials for the routines on the In the classroom page.

Each page prints cleanly (site header and intro hidden; each .template section on its own page),
and tools/make_resource_pdfs.py saves a PDF copy of each in downloads/.
"""

WORD = {"card-sort-historical-or-experimental.pdf": "card-sort-historical-or-experimental.docx",
        "what-traces-would-we-expect.pdf": "what-traces-would-we-expect.docx",
        "model-then-revise.pdf": "model-then-revise.docx",
        "trace-of-the-month-response-sheet.pdf": "trace-of-the-month.docx",
        "assessing-historical-reasoning.pdf": "assessing-historical-reasoning.docx",
        "build-a-backyard-case.pdf": "build-a-backyard-case.docx"}

RESOURCES = [
    # slug, title, PDF file name, one-line description
    ("card-sort", "Historical or experimental? Card sort", "card-sort-historical-or-experimental.pdf",
     "18 question cards to cut out and sort, with a teacher key."),
    ("what-traces", "What traces would we expect to find?", "what-traces-would-we-expect.pdf",
     "A student retrodiction sheet, plus a starting hypothesis and answer notes for every case."),
    ("model-revise", "Model, then revise", "model-then-revise.pdf",
     "A three-round modeling sheet and teacher notes, with a worked example from Cascadia."),
    ("trace-of-the-month", "Trace of the Month", "trace-of-the-month-response-sheet.pdf",
     "Nine photos of traces from the past to project, one per school month, with reveals and a response sheet."),
    ("assessment", "Assessing historical reasoning", "assessing-historical-reasoning.pdf",
     "Exit tickets for each reasoning strategy, a four-level rubric and a single-point rubric."),
    ("backyard", "Build a case from your own backyard", "build-a-backyard-case.pdf",
     "A guide, planning sheet and rubric for turning a local trace into a student investigation."),
]


def _head(title, dek, pdf):
    return f"""<div class="screen-only case-head">
  <p><a href="{{r}}classroom-6-12.html">In the classroom: grades 6&ndash;12</a></p>
  <h1>{title}</h1>
  <p class="dek">{dek}</p>
  <p class="res-actions"><a class="button" href="{{r}}downloads/{pdf}">Download the PDF</a><a class="button secondary" href="{{r}}downloads/word/{WORD[pdf]}">Word (editable)</a><button type="button" class="print-button" onclick="window.print()">Print this page</button></p>
  {_es(pdf)}
</div>"""


def _es(pdf):
    import classroom_es
    slug = next(s for s, _, p, _ in RESOURCES if p == pdf)
    return classroom_es.link_es(slug)


def _name_line():
    return '<p class="name-line">Name: ________________________________ &nbsp;&nbsp; Date: ______________</p>'


def _foot():
    return '<p class="tpl-foot">Teaching the Historical Sciences &middot; teachingthehistoricalsciences.com &middot; Free to copy and adapt for noncommercial use (CC BY-NC 4.0).</p>'


# ------------------------------------------------------------------ card sort

CARDS = [
    # text, key (E, H), teacher note; order is shuffled on purpose, and classroom_es.CARDS must match it
    ("What caused the dinosaurs to die out?", "H", "A one-time event 66 million years ago. Scientists test explanations with traces: a worldwide layer rich in iridium, shocked quartz, and a buried crater."),
    ("Does water temperature change how fast sugar dissolves?", "E", "Easy to test directly, as many times as you like."),
    ("How does trapped gas change how explosively magma erupts?", "E", "Scientists can vary the gas in melted rock, or in a model, and compare the results."),
    ("How old is the Earth?", "H", "Patterson made careful lab measurements, but the question is about a past event. See the age of the Earth case."),
    ("When did people first arrive in the Americas?", "H", "Answered from archaeological sites, dated artifacts, ancient DNA, and footprints."),
    ("Do pill bugs prefer damp places or dry places?", "E", "A choice experiment students can run in class."),
    ("How did the Grand Canyon form?", "H", "It formed once, over a long history. Geologists also measure how fast rivers erode rock today and use that to reason about the past."),
    ("Does fertilizer make bean plants grow taller?", "E", "A classic controlled experiment: change one variable, hold the others constant, repeat."),
    ("Can bacteria evolve to resist an antibiotic?", "E", "Scientists can watch it happen in the lab, generation after generation. Asking how one hospital&rsquo;s outbreak began would be historical."),
    ("What made Meteor Crater?", "H", "It was a one-time event. Shoemaker&rsquo;s comparison with nuclear test craters helped him read the traces, but the question is about what happened there. See the Meteor Crater case."),
    ("How does the steepness of a ramp change how fast a ball rolls?", "E", "Repeatable, with a variable students can change."),
    ("Where did the Moon come from?", "H", "No one can replay the Moon&rsquo;s formation. Scientists compare Moon rocks with Earth rocks and use computer models of collisions."),
    ("When did the last giant earthquake strike the Pacific Northwest?", "H", "Answered with ghost forests, buried soils, tree rings, and Japanese tsunami records. See the Cascadia case."),
    ("How do tsunamis travel across an ocean?", "E", "This is about how tsunamis behave in general. Scientists test ideas in wave tanks and with computer models, then check them against real tsunamis. Expect some debate, since no one can run a trial at ocean scale."),
    ("How cold was Earth during the last ice age?", "H", "No one can rerun the ice age. Scientists use traces such as ice cores, pollen, and ocean sediments. Lab experiments help them read those traces."),
    ("Which brand of paper towel soaks up the most water?", "E", "A fair test with controlled conditions."),
    ("Does a new medicine lower blood pressure?", "E", "Answered with controlled trials that compare patients who get the medicine with patients who don&rsquo;t."),
    ("Which land animals did whales come from?", "H", "Answered with fossils, DNA, and anatomy. See the whale case."),
]


def card_sort(page):
    letters = "ABCDEFGHIJKLMNOPQR"
    cards = "".join(f'<li class="q-card"><span class="q-id">{letters[i]}</span>{t}</li>' for i, (t, _, _) in enumerate(CARDS))
    names = {"E": "Experimental", "H": "Historical"}
    key_rows = "".join(f'<tr><td class="kid">{letters[i]}</td><td>{t}</td><td class="kk">{names[k]}</td><td>{n}</td></tr>' for i, (t, k, n) in enumerate(CARDS))
    pdf = RESOURCES[0][2]
    page("resources/card-sort.html", "Historical or experimental? Card sort | Teaching the Historical Sciences", f"""
{_head("Historical or experimental? A card sort", "Eighteen real scientific questions to cut out and sort. Groups decide which are experimental questions and which are historical ones, then defend their choices.", pdf)}
<section class="template">
  <h2>How to run it</h2>
  <ol class="tpl-steps">
    <li>Print the cards (one set per group of three or four) and cut them apart.</li>
    <li>Ask groups to sort every card into one of two piles. <strong>Experimental:</strong> the question asks how something works in general, and we can test it by running trials. <strong>Historical:</strong> the question asks about something that happened in the past, and we answer it by reasoning from the traces it left.</li>
    <li>Circulate and listen for cards groups argue about. If a group says &ldquo;this one is both,&rdquo; ask: &ldquo;Is the question about something that happened, or about how something works?&rdquo; Have them choose a pile and give their reason.</li>
    <li>Discuss as a class using the questions below, then share the teacher key. Accept well-argued disagreements.</li>
  </ol>
  <h3>Discussion questions</h3>
  <ul>
    <li>Which card was hardest to place? Why?</li>
    <li>What can an experiment do that reasoning from traces can&rsquo;t? What can reasoning from traces do that an experiment can&rsquo;t?</li>
    <li>For one historical question, how could scientists test their answer without an experiment? (What traces would they look for?)</li>
    <li>Pick a historical card. How could an experiment help answer it, even though it can&rsquo;t replay the event?</li>
    <li>Is a historical question less scientific than an experimental one? What would make an answer to either kind trustworthy?</li>
  </ul>
  <p class="template-key">Good for opening a unit, and for surfacing the common idea that experiments are the only real science. Pairs with <a href="{{r}}scientific-method.html">What about &ldquo;the scientific method&rdquo;?</a></p>
  {_foot()}
</section>
<section class="template">
  <h2>Question cards</h2>
  <p class="template-key">Cut along the dashed lines. One set per group.</p>
  <ul class="q-cards">{cards}</ul>
  {_foot()}
</section>
<section class="template">
  <h2>Teacher key</h2>
  <p class="template-key">Sort by the question, not the tools. Scientists often use experiments to help answer historical questions, but the question is still about the past.</p>
  <table class="key-table sort-key"><thead><tr><th scope="col"></th><th scope="col">Question</th><th scope="col">Pile</th><th scope="col">Why</th></tr></thead><tbody>{key_rows}</tbody></table>
  {_foot()}
</section>
""", section="classroom.html", description="A printable card sort: which scientific questions are experimental, and which are historical, answered by reasoning from traces of the past?")


# ------------------------------------------------------------------ what traces

PROMPTS = [
    # case slug, case title, hypothesis, expected traces, what scientists found
    ("cascadia", "The 1700 Cascadia earthquake", "a giant earthquake struck the Pacific Northwest coast about 300 years ago",
     "Coastal land that suddenly dropped: drowned forests and marsh soils buried under mud. Sand washed inland by a tsunami. Trees along the coast that all died in the same year. A tsunami recorded somewhere else around the Pacific.",
     "All of these: ghost forests and buried soils along the coast, tsunami sand layers, tree rings showing the trees died between the 1699 and 1700 growing seasons, and Japanese records of a tsunami with no local earthquake in January 1700."),
    ("scablands", "The Channeled Scablands", "an enormous flood swept across eastern Washington",
     "Giant ripple marks. Huge boulders carried far from where they started. Dry waterfalls and channels cut across hills. A source for that much water.",
     "Giant current ripples, boulders carried by ice and water, Dry Falls, and the shorelines of Glacial Lake Missoula, an ice-dammed lake that drained again and again."),
    ("marsupial-lion", "The marsupial lion", "the marsupial lion was an ambush hunter that could climb",
     "Forelimbs built for grabbing and holding, not just running. Strong claws. Signs of climbing, such as claw marks high on rock or features of the feet and hips. Few signs of bone-cracking.",
     "All of these: a primate-like twisting forearm and large thumb claws, thousands of claw marks up to 3.3 meters high on steep cave rock, a stiff tail for bracing, and almost no marsupial lion tooth marks on the bones in its cave. How it killed is still debated."),
    ("meteor-crater", "Meteor Crater", "an iron meteorite struck the desert in northern Arizona",
     "Pieces of iron around the crater. Rock layers bent up and flipped over at the rim. Minerals that only form under very high pressure. A large buried mass of iron.",
     "Iron fragments, overturned layers at the rim, and coesite, a high-pressure form of quartz. But no large buried mass: most of the meteorite vaporized or broke apart on impact. A prediction that failed taught scientists something too."),
    ("whales", "How whales got their flippers", "whales evolved from land mammals",
     "Older fossil whales with legs, in rocks near ancient coasts. Leftover leg bones in living whales, or legs that start to grow in embryos. DNA linking whales to a group of land mammals.",
     "All of these: walking whales from Pakistan and India, tiny hind legs in Basilosaurus, limb buds in dolphin embryos, and DNA linking whales to hippos."),
    ("dinosaurs", "The end of the dinosaurs", "an asteroid impact ended the age of the dinosaurs",
     "A thin layer, found worldwide, rich in a metal far more plentiful in asteroids than in Earth&rsquo;s crust. Quartz grains shocked by a huge blast. Tiny glassy beads of melted rock. A crater of the right age.",
     "All of these: the iridium-rich boundary clay, shocked quartz, glassy spherules, and in 1991, the buried Chicxulub crater in Mexico, dated to the same time."),
    ("mitochondria", "The origin of mitochondria", "mitochondria were once free-living bacteria",
     "Mitochondria with their own DNA, arranged like bacteria&rsquo;s. Ribosomes like bacteria&rsquo;s. A double membrane. Mitochondria that divide by splitting, as bacteria do.",
     "All of these. Mitochondrial DNA is most similar to that of a group of bacteria called alphaproteobacteria."),
    ("age-of-earth", "How old is the Earth?", "most of the lead in people today comes from pollution",
     "Very old ice and ancient bones with far less lead than today. Lead in snow rising as leaded gasoline came into use. Lead falling after leaded gasoline was removed.",
     "All three: Greenland snow about 200 times higher than ancient ice, ancient Peruvian bones with hundreds of times less lead, and steep drops in lead in snow and in people&rsquo;s blood after the phase-out."),
    ("big-bang", "Big Bang or Steady State?", "the universe began hot and dense and has been expanding ever since",
     "A faint leftover glow coming from every direction in the sky. About one quarter of ordinary matter made of helium. Distant galaxies, seen as they were long ago, looking different from nearby ones.",
     "All three: the cosmic microwave background discovered in 1965, the helium abundance, and distant quasars and young galaxies."),
]


def what_traces(page):
    rows = "".join("<tr><td></td><td></td><td></td></tr>" for _ in range(5))
    prompts = "".join(
        f'<li><h3><a href="{{r}}cases/{s}.html">{t}</a></h3><p class="hyp">If {h}, what traces would we expect to find today?</p>'
        f'<p><strong>Students might predict:</strong> {e}</p><p><strong>What scientists found:</strong> {f}</p></li>'
        for s, t, h, e, f in PROMPTS)
    pdf = RESOURCES[1][2]
    page("resources/what-traces.html", "What traces would we expect to find? | Teaching the Historical Sciences", f"""
{_head("What traces would we expect to find?", "A retrodiction routine. Before showing any evidence, pose a hypothesis about the past and have students predict the traces it should have left. Then compare their predictions with what scientists actually found.", pdf)}
<section class="template">
  <h2>What traces would we expect to find?</h2>
  {_name_line()}
  <p class="tpl-label">The hypothesis</p>
  <p class="fill-in">If <span class="blank"></span></p>
  <p class="tpl-label">then today we should find these traces</p>
  <table class="hyp-chart traces-chart"><thead><tr><th scope="col">Trace we expect to find</th><th scope="col">Where would we look?</th><th scope="col">Did scientists find it? (yes / no / not yet)</th></tr></thead><tbody>{rows}</tbody></table>
  <p class="tpl-label">Smoking gun</p>
  <p>Which of your expected traces would be hardest to explain any other way? Why?</p>
  <div class="write-lines"></div>
  <p class="tpl-label">Another explanation</p>
  <p>Name a different explanation. Which of your traces would it <em>also</em> predict? Which would it not?</p>
  <div class="write-lines"></div>
  {_foot()}
</section>
<section class="template">
  <h2>Teacher notes: a starting hypothesis for every case</h2>
  <p class="template-key">Read the hypothesis aloud and give students a few minutes to predict before showing evidence. Their lists don&rsquo;t need to match these. Strong predictions are specific and say where to look. When a prediction fails, as at Meteor Crater, talk about what scientists learned from it.</p>
  <ol class="prompt-list">{prompts}</ol>
  {_foot()}
</section>
""", section="classroom.html", description="A printable retrodiction sheet, with a starting hypothesis and answer notes for every case.")


# ------------------------------------------------------------------ model, then revise

def model_revise(page):
    pdf = RESOURCES[2][2]
    rounds = ""
    for n, (title, prompt) in enumerate([
            ("Model 1: our first idea", "What happened? Draw it. Label what you can&rsquo;t see, and use arrows to show what caused what."),
            ("Model 2: after new evidence", "What new evidence did you get? Change your drawing to fit it."),
            ("Model 3: our best explanation now", "What changed this time, and why?")], 1):
        rounds += f"""<div class="model-round"><p class="tpl-label">{title}</p><p class="mr-prompt">{prompt}</p><div class="draw-box"></div>
        <p class="mr-ev">Evidence this model explains: _____________________________________________</p></div>"""
    page("resources/model-revise.html", "Model, then revise | Teaching the Historical Sciences", f"""
{_head("Model, then revise", "Students draw a model that explains a puzzling trace, then revise it twice as new evidence arrives. Keeping every version shows how explanations of the past are built and improved.", pdf)}
<section class="template">
  <h2>Model, then revise</h2>
  {_name_line()}
  <p class="fill-in">The puzzling trace: <span class="blank"></span></p>
  <div class="model-rounds">{rounds}</div>
  <p class="tpl-label">Looking back</p>
  <p>Which piece of evidence changed your thinking most? What new evidence would make you change your model again?</p>
  <div class="write-lines"></div>
  {_foot()}
</section>
<section class="template">
  <h2>Teacher notes</h2>
  <h3>How to run it</h3>
  <ol class="tpl-steps">
    <li><strong>Show one puzzling trace,</strong> such as a photo, with no explanation. Students draw Model 1 in pairs. A model here is a labeled drawing that shows what happened and why, including parts no one can see, like ground sinking or a flood upstream.</li>
    <li><strong>Release new evidence</strong> after students commit to a first model. Ask: does your model explain this? If not, what has to change? Students draw Model 2 in the next box. They don&rsquo;t erase Model 1.</li>
    <li><strong>Release a final piece of evidence</strong> and repeat for Model 3. End with a short gallery walk: which models changed the most, and why?</li>
  </ol>
  <h3>What to listen for</h3>
  <ul>
    <li>Students pointing to specific evidence when they change something (&ldquo;We added a tsunami because of the sand layer&rdquo;).</li>
    <li>Students saying which parts of their model they&rsquo;re sure of and which are still guesses.</li>
    <li>Students keeping a part of an earlier model that still fits, instead of starting over.</li>
  </ul>
  <h3>A worked example: Cascadia</h3>
  <ol class="tpl-steps">
    <li><strong>Trace:</strong> a photo of the ghost forest along the Copalis River in Washington, with dead cedars standing in a tidal marsh. Common first models: a drought, a disease, a fire, or slowly rising seawater.</li>
    <li><strong>New evidence:</strong> a core of marsh mud showing an old forest soil buried suddenly under tidal mud, with a layer of sand on top. Many students now add the ground dropping all at once, and a wave from the sea.</li>
    <li><strong>New evidence:</strong> tree rings showing the trees died between the 1699 and 1700 growing seasons, and Japanese records of a tsunami in January 1700 with no earthquake felt in Japan. Students connect the coast of Washington to the far side of the Pacific: one giant earthquake.</li>
  </ol>
  <p class="template-key">The same three-round pattern works with every case. Use the evidence cards for each case to decide what to release in each round. Rounds matter because some evidence only makes sense once a first model is on the table, what philosopher Adrian Currie calls investigative scaffolding. In the Cascadia example, the Japanese records mean little until students have proposed a sudden drop and a wave. This routine draws on model-based inquiry; for full units built this way, see <em>Model-Based Inquiry in Biology</em> (NSTA Press, 2023).</p>
  {_foot()}
</section>
""", section="classroom.html", description="A printable three-round modeling sheet with teacher notes and a worked Cascadia example.")


# ------------------------------------------------------------------ trace of the month

TRACES = [
    # month, image url, alt, credit, question, reveal paragraphs (list), link (href, label), strategy
    ("September", "{USGS}thumbnails/image/Glen%20Canyon18.jpg", "A block of sandstone with ripple marks on its surface",
     "Ripple marks in sandstone near Page, Arizona. USGS Geology and Ecology of National Parks (public domain).",
     "These ripples are in solid rock. What made them, and how could we tell?",
     ["Ripples form today wherever moving water or wind pushes loose sand: on beaches, in streams, and on dunes. Ripples frozen in rock mean the rock was once loose sand that was moved, then buried and hardened.",
      "These are in the Carmel Formation, sandstone about 170 million years old. Geologists tell water ripples from wind ripples by comparing their shape and spacing with ripples forming today, and by looking at the rocks and fossils around them."],
     ("toolkit/analogy.html", "Reasoning from analogy in the toolkit"), "Reasoning from analogy"),
    ("October", "{USGS}thumbnails/image/trees.jpg", "Dead gray tree trunks standing in a green coastal marsh",
     "Ghost forest along the Copalis River, Washington. USGS (public domain).",
     "These trees died standing up, all at about the same time, in a marsh by the sea. What could have killed them?",
     ["In January 1700, a giant earthquake on the Cascadia Subduction Zone suddenly dropped parts of the coast. Seawater flooded the forest, and the salt killed the trees.",
      "Scientists know because of buried soils and tsunami sand under the marsh, tree rings that show the trees died between the 1699 and 1700 growing seasons, and Japanese records of a tsunami that arrived with no earthquake felt in Japan."],
     ("cases/cascadia.html", "The Cascadia case"), "Consilience of evidence"),
    ("November", "{USGS}thumbnails/image/hwb00352.jpg", "An aerial photograph of a large, round crater in a flat desert",
     "Meteor Crater, Arizona, from the air. USGS (public domain).",
     "What could make a hole like this in the middle of a flat desert?",
     ["Two explanations competed: a steam explosion from volcanic heat underground, or the impact of a meteorite from space.",
      "The impact explanation won. Iron fragments are scattered around the crater, rock layers at the rim are flipped over, and in 1960 scientists found coesite, a form of quartz that only forms under enormous pressure. The impact happened about 50,000 years ago."],
     ("cases/meteor-crater.html", "The Meteor Crater case"), "Multiple working hypotheses"),
    ("December", "https://fhwaapps.fhwa.dot.gov/bywaysp/uploads/asset_files/81484/82357_F1a%20K-Pg%20Boundary%20with%20hand%20for%20scale.jpg",
     "A hand next to a thin pale layer of rock between darker rock layers",
     "A thin boundary layer in a road cut, with a hand for scale. Federal Highway Administration (public domain).",
     "Why is there a thin layer of different rock between the thicker layers? What could make one thin layer like this?",
     ["This is the boundary between the Cretaceous and Paleogene periods, 66 million years ago, when the dinosaurs (except birds) disappeared. The thin clay holds unusual amounts of iridium, an element rare in Earth&rsquo;s crust but far more concentrated in many asteroids.",
      "The same layer is found around the world. With shocked quartz, glassy beads of melted rock, and the buried Chicxulub crater in Mexico, it points to an asteroid impact."],
     ("cases/dinosaurs.html", "The end of the dinosaurs case"), "Retrodiction"),
    ("January", "{WIKI}b/bc/GISP2D1837_crop.jpg", "A glowing section of an ice core with light and dark bands",
     "Section of the GISP2 Greenland ice core, lit from below. Anthony Gow, USACE and NOAA (public domain).",
     "This is a cylinder of ice drilled from deep in the Greenland ice sheet. What might the light and dark bands be?",
     ["Each pair of light and dark bands is one year of snow: summer snow and winter snow look different. Counting the bands, like counting tree rings, dates the ice.",
      "The ice also traps air bubbles, dust, ash, and chemicals from the year it fell. Clair Patterson&rsquo;s team used layers like these to show that lead in the air rose about 200-fold after leaded gasoline came into use."],
     ("cases/age-of-earth.html", "The age of the Earth case"), "Narrative reasoning"),
    ("February", "{USGS}thumbnails/image/trilobite%201.jpg", "A fossil of a trilobite, an oval animal with a segmented body, next to a scale bar",
     "A trilobite fossil. NPS/Megan Norr (public domain).",
     "What kind of animal was this, and where do you think it lived?",
     ["This is a trilobite, an extinct relative of today&rsquo;s insects, crabs, and spiders. Trilobites lived from about 520 million years ago until about 252 million years ago.",
      "Scientists infer how they lived by comparing them with living animals that have similar body plans, such as horseshoe crabs and pill bugs. Trilobites are found in rocks formed in the sea, alongside other sea creatures, so they lived in the ocean."],
     ("toolkit/analogy.html", "Reasoning from analogy in the toolkit"), "Reasoning from analogy"),
    ("March", "{r}assets/img/scablands-lower-grand-coulee.jpg", "A deep, dry canyon with lakes on its floor, in a dry landscape",
     "Lower Grand Coulee, Washington. National Park Service (public domain).",
     "This canyon is in a dry part of Washington with no large river. What could have carved it?",
     ["Repeated giant floods at the end of the last ice age. An ice dam held back Glacial Lake Missoula in Montana. When the dam broke, the lake drained across eastern Washington in days.",
      "Geologist J Harlen Bretz proposed the flood idea in the 1920s, and most geologists rejected it for decades. Giant ripple marks, dry waterfalls, and the old lake&rsquo;s shorelines eventually won them over."],
     ("cases/scablands.html", "The Channeled Scablands case"), "Multiple working hypotheses"),
    ("April", "https://pubs.usgs.gov/of/1997/of97-487/site/craterlake.jpg", "A deep blue lake inside a round volcanic crater, with an island",
     "Crater Lake and Wizard Island, Oregon. David E. Wieprecht, USGS (public domain).",
     "Why is there a deep, round lake on top of this mountain?",
     ["About 7,700 years ago, a volcano called Mount Mazama erupted and collapsed into itself, leaving a huge bowl that filled with rain and snow. Its ash is found across much of the Pacific Northwest.",
      "Klamath oral tradition tells of a battle between two spirits that ended when a mountain fell in on itself, and sandals found under the ash show people lived nearby at the time."],
     ("many-ways.html", "Indigenous knowledge"), "Consilience of evidence"),
    ("May", "{USGS}thumbnails/image/Grand%20Canyon%20Rocks_0.jpg", "Black-and-white photograph of layered rock in the Grand Canyon",
     "Layered rock in the Grand Canyon. USGS Geology and Ecology of National Parks (public domain).",
     "Which of these layers formed first? How do you know?",
     ["In layers like these, the ones at the bottom formed first and the ones on top formed later. The Danish scientist Nicolas Steno described this rule of superposition in 1669.",
      "Reading the layers from bottom to top tells a story: seas, beaches, deserts, and rivers that came and went. Some chapters are missing, where layers were worn away before new ones formed on top."],
     ("toolkit/narrative.html", "Narrative reasoning in the toolkit"), "Narrative reasoning"),
]


def trace_of_the_month(page):
    items = ""
    for i, (mo, img, alt, credit, q, reveal, (href, label), strat) in enumerate(TRACES, 1):
        rev = "".join(f"<p>{p}</p>" for p in reveal)
        items += f"""<article class="tom" id="trace-{i}">
    <p class="tom-month">Trace {i} &middot; {mo}</p>
    <figure><img src="{img}" alt="{alt}" loading="lazy"><figcaption>{credit}</figcaption></figure>
    <p class="tom-q">{q}</p>
    <details class="tom-reveal"><summary>Reveal: what scientists think</summary>{rev}
      <p class="tom-link">Strategy: {strat}. More: <a href="{{r}}{href}">{label}</a></p></details>
  </article>"""
    half = """<div class="tom-half">
    <p class="tpl-label">Trace of the Month &nbsp; #____ &nbsp;&nbsp; Name: ______________________________</p>
    <p class="tom-sheet-q">What do you notice?</p><div class="write-lines short"></div>
    <p class="tom-sheet-q">What do you think happened? Why?</p><div class="write-lines short"></div>
    <p class="tom-sheet-q">What other evidence would help you decide?</p><div class="write-lines short"></div>
    <p class="tom-sheet-q">After the reveal: what changed in your thinking?</p><div class="write-lines short"></div>
  </div>"""
    pdf = RESOURCES[3][2]
    page("resources/trace-of-the-month.html", "Trace of the Month | Teaching the Historical Sciences", f"""
{_head("Trace of the Month", "Nine traces from the past, one for each school month. Project the photo and the question, leave it up for the month, and collect students&rsquo; ideas. At the end of the month, open the reveal.", pdf)}
<div class="screen-only prose">
  <h2>How to run it</h2>
  <ol>
    <li>At the start of the month, project the trace or post a printout with the question. Don&rsquo;t say what it is.</li>
    <li>Students fill in the first three parts of the response sheet (two per page) during the month, or add sticky notes to a class board.</li>
    <li>At the end of the month, open the reveal, discuss what scientists think and how they know, and have students finish the last part of the sheet.</li>
  </ol>
  <p>The traces are in a suggested order, but any order works. Each one connects to a case or a strategy from the <a href="{{r}}toolkit.html">reasoning toolkit</a>.</p>
</div>
<div class="screen-only tom-list">
  {items}
</div>
<section class="template print-only">
  <h2>Trace of the Month: response sheet</h2>
  {half}
  <div class="cut-line"></div>
  {half}
</section>
""", section="classroom.html", description="Nine photos of traces from the past to project, one per school month, with reveals and a student response sheet.")


# ------------------------------------------------------------------ assessment

TICKETS = [
    ("Multiple working hypotheses", "Name two explanations scientists considered for this case. What one piece of evidence helped them choose between them? Why that piece?"),
    ("Retrodiction", "If the accepted explanation is true, name one trace we should expect to find. Has it been found? Where?"),
    ("Consilience of evidence", "Name two lines of evidence that come from very different fields. Why is their agreement more convincing than either one alone?"),
    ("Reasoning from analogy", "What process happening today helps explain a trace in this case? How confident should we be that it worked the same way in the past? Why?"),
    ("Abduction", "What was the puzzling observation in this case? What explanation made it make sense, and what else could have explained it?"),
    ("Model-based inference", "Draw a quick model of what happened. Label one part that scientists observed and one part they inferred."),
    ("Narrative reasoning", "Put three events from this case in order. How do scientists know the order?"),
    ("Uncertainty", "What part of this explanation is still debated? What new evidence would help settle it?"),
]


# Four-level rubric: (criterion, strong, developing, beginning, not yet)
RUBRIC = [("Evidence", "Names specific evidence and explains how it connects to the explanation.", "Names specific evidence, but the connection to the explanation is unclear or partly missing.", "Refers to evidence in general terms (&ldquo;the fossils show it&rdquo;).", "Gives an explanation with no evidence, or evidence that doesn&rsquo;t relate to it."),
          ("Alternatives", "Describes another explanation and says what evidence counts against it.", "Names another explanation but doesn&rsquo;t say why it was set aside.", "Mentions that other ideas existed without naming one.", "Treats the explanation as the only possible one."),
          ("Reasoning strategy", "Uses a strategy (such as retrodiction or consilience) correctly and explains why it makes the conclusion stronger.", "Uses a strategy correctly but doesn&rsquo;t explain why it matters.", "Names a strategy but applies it loosely or incorrectly.", "Doesn&rsquo;t use a recognizable strategy."),
          ("Uncertainty", "Says what is still uncertain and what new evidence could help.", "Says something is uncertain but not what would help.", "Treats everything as either certain or unknowable.", "Doesn&rsquo;t address uncertainty.")]

# Single-point rubric: each criterion with its "strong" description (RUBRIC column 1)


def single_point_rows(rubric):
    return "".join(f'<tr><td class="sp-blank"></td><td><strong>{r[0]}</strong><br>{r[1]}</td><td class="sp-blank"></td></tr>' for r in rubric)


def assessment(page):
    tickets = "".join(f'<li class="ticket"><p class="tpl-label">{s}</p><p>{q}</p><div class="write-lines short"></div><p class="t-name">Name: ______________ &nbsp; Case: ______________</p></li>' for s, q in TICKETS)
    rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in RUBRIC)
    pdf = RESOURCES[4][2]
    page("resources/assessment.html", "Assessing historical reasoning | Teaching the Historical Sciences", f"""
{_head("Assessing historical reasoning", "Exit tickets for each reasoning strategy, plus a four-level rubric and a quicker single-point rubric for any written explanation. All of them work with every case.", pdf)}
<section class="template">
  <h2>Exit tickets</h2>
  <p class="template-key">Four tickets per page. Cut them apart and use one or two at the end of a lesson. Students don&rsquo;t need to use the formal names of the strategies to reason well.</p>
  <ul class="tickets">{tickets}</ul>
  {_foot()}
</section>
<section class="template" id="rubric">
  <h2>Rubric: explaining what happened in the past</h2>
  <p class="template-key">Use with a written or spoken explanation for any case, such as the &ldquo;Your explanation&rdquo; section of the student handouts.</p>
  <table class="key-table rubric"><thead><tr><th scope="col"></th><th scope="col">4 &middot; Strong</th><th scope="col">3 &middot; Developing</th><th scope="col">2 &middot; Beginning</th><th scope="col">1 &middot; Not yet</th></tr></thead><tbody>{rows}</tbody></table>
  <p class="template-key">Strong answers name specific evidence, explain how it connects to the explanation, take alternatives seriously, and acknowledge what remains uncertain. Each case page also lists <a href="{{r}}cases/index.html">what a strong answer includes</a> for that case.</p>
  {_foot()}
</section>
<section class="template" id="single-point">
  <h2>Single-point rubric</h2>
  <p class="template-key">The same four criteria, quicker to use. The middle column describes a strong explanation. Write what&rsquo;s missing on the left and what goes beyond on the right. It leaves room for feedback students can act on.</p>
  {_name_line()}
  <table class="key-table rubric single-point"><thead><tr><th scope="col">Not there yet: what&rsquo;s missing</th><th scope="col">The goal</th><th scope="col">Going further: what goes beyond</th></tr></thead><tbody>{single_point_rows(RUBRIC)}</tbody></table>
  {_foot()}
</section>
""", section="classroom.html", description="Exit tickets for each reasoning strategy, a four-level rubric and a single-point rubric for explanations of the past.")


# ------------------------------------------------------------------ backyard case

PLACES = [
    ("Around the school", ["Cracks in pavement or walls", "Worn paths across the grass", "Rust or water stains", "A tree stump with rings", "Dried mud cracks after rain", "Faded or peeling paint"]),
    ("In the neighborhood", ["Layered rock in a road cut", "A dry wash or stream bank after a flood", "Weathered gravestones with dates", "An old building with bricked-up windows", "A tree that grew around a fence or sign", "A pile of rocks or boulders that seems out of place"]),
    ("Farther afield", ["A cinder cone or old lava flow", "Ripple marks or cross-bedding in sandstone", "Fossils in a quarry wall or building stone", "A dry lake bed or old shoreline", "A canyon or valley with no river in it", "Old photos or maps of a place that has changed"]),
]

STEPS = [
    ("Find a trace", "Look for something that is the way it is because of something that happened before anyone was watching. A good trace is puzzling, safe to visit, and something students can see more of. Photos count."),
    ("Describe before explaining", "Have students list what they observe (shapes, colors, sizes, where it is, what's nearby) before they say what caused it. Sort observations from inferences."),
    ("Propose several explanations", "Ask for at least three. Include a silly one if it helps. The goal is to keep more than one possibility alive, the way geologist T. C. Chamberlin urged with &ldquo;multiple working hypotheses.&rdquo;"),
    ("Predict what else you'd find", "For each explanation ask: if this is what happened, what else should we find, and where? Look for a prediction that one explanation makes and the others don't. That's a possible smoking gun."),
    ("Go and look", "Return to the site, take measurements and photos, or check other sources: old photos and maps, historical aerial imagery, local newspapers, and people who have lived nearby a long time. Processes happening today are evidence too. Watch the next rainstorm or measure how fast something wears away."),
    ("Weigh the evidence and tell the story", "Which explanation fits best? Which evidence was most convincing? What is still uncertain, and what would settle it? Students write or present their explanation. The rubric below follows these six steps."),
]


# Backyard case rubric, one row per step: (criterion, strong, developing, beginning, not yet)
BY_RUBRIC = [
    ("Observations", "Describes the trace in detail (size, shape, location, surroundings) and keeps observations separate from explanations.", "Describes the trace, but mixes some explanations in with the observations.", "Gives a brief or general description.", "Jumps straight to a cause without describing the trace."),
    ("Explanations", "Proposes at least three possible explanations and takes each one seriously.", "Proposes two or three, but treats one as the answer from the start.", "Proposes one explanation and mentions others only in passing.", "Proposes a single explanation."),
    ("Predictions", "For each explanation, says what else should be found and where, including at least one prediction that tells the explanations apart.", "Makes predictions for most explanations, but none that clearly tell them apart.", "Makes a vague prediction (&ldquo;there would be more evidence&rdquo;).", "Makes no predictions."),
    ("New evidence", "Gathers new evidence from more than one kind of source (measurements, photos, records, people, processes happening now) and records it carefully.", "Gathers new evidence from one kind of source.", "Relies mostly on what was noticed on the first visit.", "Gathers no new evidence."),
    ("Weighing the evidence", "Chooses the explanation that best fits all the evidence, says which evidence was most convincing, and explains why the others were set aside.", "Chooses an explanation that fits the evidence, but doesn&rsquo;t say why the others were set aside.", "Chooses an explanation that fits some evidence and ignores evidence against it.", "Chooses an explanation without connecting it to the evidence."),
    ("Uncertainty", "Says what is still uncertain and what evidence would settle it.", "Says something is uncertain but not what would help.", "Treats the conclusion as certain, or as impossible to know.", "Doesn&rsquo;t address uncertainty."),
]


def backyard(page):
    places = "".join(f"<div><h3>{h}</h3><ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul></div>" for h, items in PLACES)
    steps = "".join(f"<li><strong>{h}.</strong> {t}</li>" for h, t in STEPS)
    rows = "".join("<tr><td></td><td></td><td></td></tr>" for _ in range(3))
    by_rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in BY_RUBRIC)
    pdf = RESOURCES[5][2]
    page("resources/backyard.html", "Build a case from your own backyard | Teaching the Historical Sciences", f"""
{_head("Build a case from your own backyard", "Every place has traces of its past. Here's how to help students find one near school and investigate it the way historical scientists do, plus a planning sheet they can fill in and a rubric for the finished case.", pdf)}
<div class="screen-only prose">
  <h2>Why a local case?</h2>
  <p>The cases on this site are big, famous puzzles. A local trace is smaller, but students can go and look at it, measure it, and collect new evidence themselves. That's the moment historical reasoning stops being something scientists did and becomes something students can do.</p>
  <h2>Where to look</h2>
  <div class="yard-places">{places}</div>
  <h2>Six steps</h2>
  <ol class="yard-steps">{steps}</ol>
  <h2>A worked example: weathered gravestones</h2>
  <p>A cemetery is a natural laboratory, because each stone is labeled with a date. Students notice that some stones are crisp and others are worn smooth. Explanations might include age, the type of stone, which way the stone faces, or acid rain. Each predicts something different: if age is the cause, older stones of the same rock should be more worn; if rock type matters, marble should be more worn than granite of the same age. Students record dates, rock types, and how readable each stone is, then look for the pattern. They can then use what they learned to estimate the age of an unlabeled stone. That's reasoning from analogy, the same move geologists make when they use rates measured today to date the past.</p>
  <h2>Safety and respect</h2>
  <ul>
    <li>Visit only places where you have permission, and keep students away from traffic, cliffs, and unstable banks. Photos and virtual field trips work well too.</li>
    <li>In cemeteries, be respectful: no rubbing, climbing, or leaning on stones.</li>
    <li>Leave fossils, rocks, and artifacts where you find them in parks and public lands. Archaeological sites and artifacts on public and tribal lands are protected by law.</li>
    <li>Places often have Indigenous names and histories. Learn them from local tribal nations' own sources, and treat oral histories as knowledge, not as stories to collect. See <a href="{{r}}many-ways.html">Many ways of knowing the past</a>.</li>
  </ul>
  <p>For ideas about rates you can measure, see <a href="{{r}}toolkit/analogy.html">reasoning from analogy</a> in the toolkit. To assess the finished case, use the <a href="#backyard-rubric">backyard case rubric</a> below.</p>
</div>
<section class="template">
  <h2>Our backyard case: planning sheet</h2>
  {_name_line()}
  <p class="fill-in">The trace: <span class="blank"></span></p>
  <p class="fill-in">Where it is: <span class="blank"></span></p>
  <p class="tpl-label">What we observe (not what we think caused it)</p>
  <div class="write-lines short"></div>
  <p class="tpl-label">Our explanations and what each one predicts</p>
  <table class="hyp-chart traces-chart"><thead><tr><th scope="col">Possible explanation</th><th scope="col">If this is true, what else should we find? Where?</th><th scope="col">What we found</th></tr></thead><tbody>{rows}</tbody></table>
  <p class="tpl-label">Other evidence we could check (photos, maps, records, people, processes happening now)</p>
  <div class="write-lines short"></div>
  <p class="tpl-label">Our best explanation, and what is still uncertain</p>
  <div class="write-lines"></div>
  {_foot()}
</section>
<section class="template" id="backyard-rubric">
  <h2>Backyard case rubric</h2>
  <p class="template-key">One row for each step of the investigation. Share it with students at the start so they know what a strong case looks like.</p>
  {_name_line()}
  <table class="key-table rubric"><thead><tr><th scope="col"></th><th scope="col">4 &middot; Strong</th><th scope="col">3 &middot; Developing</th><th scope="col">2 &middot; Beginning</th><th scope="col">1 &middot; Not yet</th></tr></thead><tbody>{by_rows}</tbody></table>
  {_foot()}
</section>
""", section="classroom.html", description="A guide for helping students find a trace of the past near school and investigate it like historical scientists, with a printable planning sheet and rubric.")


def build(page):
    import classroom_es
    classroom_es.build(page)
    card_sort(page)
    what_traces(page)
    model_revise(page)
    trace_of_the_month(page)
    assessment(page)
    backyard(page)
