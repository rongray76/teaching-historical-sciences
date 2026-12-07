"""Printable evidence cards for each case, plus blank classroom templates."""

CARDS = {
    "cascadia": ("The 1700 Cascadia earthquake", [
        ("Buried soils", "Along the Washington and Oregon coasts, old forest and marsh soils lie under layers of tidal mud. The change from soil to mud is sharp, and some plants are buried still rooted in place. Many sites show several buried soils stacked on top of each other.", "What would make land suddenly drop below the reach of the tides?"),
        ("Sand sheets", "Directly on top of the youngest buried soil, many sites have a thin layer of sand carried inland from the ocean. The sand often contains tiny marine organisms.", "What kinds of events can carry ocean sand far inland?"),
        ("Ghost forests", "Dead western red cedars still stand in tidal marshes along rivers such as the Copalis in Washington. Their tree rings show they grew normally through 1699 and never started growing in 1700.", "What does this tell you about when the trees died?"),
        ("Japanese written records", "Villagers and officials along Japan's Pacific coast recorded a tsunami on January 27 and 28, 1700, that flooded fields and destroyed houses. No one in Japan felt an earthquake.", "If no earthquake was felt in Japan, where could the wave have come from?"),
        ("Indigenous oral histories", "Many Indigenous nations along the coast, from northern California to Vancouver Island, have long told of violent shaking and great floods from the sea. Counting back the generations in several accounts places the event around 1700.", "How do these accounts fit with the other evidence?"),
        ("Offshore turbidites", "Cores from the deep seafloor off the Pacific Northwest contain layers of underwater landslide debris. Strong shaking can set off these landslides. The layers show many great earthquakes over the past 10,000 years.", "Why would scientists look for evidence on the seafloor, far from shore?"),
    ]),
    "scablands": ("The Channeled Scablands", [
        ("Dry coulees", "Deep canyons are cut into the basalt of eastern Washington, but many have no river in them today. Some are hundreds of feet deep and miles long.", "What could carve a canyon where no river flows?"),
        ("Dry Falls", "A cliff about 350 feet high and 3 miles wide has scalloped edges like a waterfall, with a lake at its base like a plunge pool. No water flows over it.", "How much water would it take to make a waterfall this size?"),
        ("Bare basalt", "Across much of the region, rich wind-blown soil covers the land. In long, branching tracts, the soil is stripped away, leaving bare, broken rock.", "What could remove soil in long strips across the landscape?"),
        ("Giant ripples", "In western Montana, gravel ridges up to 30 to 50 feet high are spaced like the small ripples you see in a sandy streambed.", "What makes ripples in a stream? What would it take to make ripples this big?"),
        ("Stranded boulders", "Large boulders of rock that doesn't belong in eastern Washington sit on hilltops and valley floors, far from where that rock is found.", "How could boulders travel hundreds of miles and end up on high ground?"),
        ("Stacked flood layers", "In valleys of southern Washington, about 40 layers of sand and silt are stacked on top of each other. Each layer grades from coarse at the bottom to fine at the top, and thin layers of wind-blown dust and volcanic ash separate some of them.", "Do these layers record one flood or many? How could you tell?"),
    ]),
    "meteor-crater": ("Meteor Crater", [
        ("The crater's shape", "A bowl about 1.2 km across and 170 m deep sits in the flat desert east of Flagstaff, surrounded by a rim that rises about 45 m above the plain.", "What kinds of events make round holes in the ground?"),
        ("Overturned rim layers", "The rock layers in the rim are bent upward. On top of them lies debris from the same layers, stacked in reverse order.", "What would flip rock layers upside down?"),
        ("Iron fragments", "Chunks of iron meteorite are scattered across the plain around the crater.", "Is it a coincidence that meteorites are found here?"),
        ("No volcanic rock", "There is no lava or other volcanic rock inside the crater, even though a volcanic field lies just to the west.", "Which explanations does this rule out?"),
        ("Gilbert's surveys (1891)", "A magnetic survey found no large mass of iron under the crater. And the volume of the crater was about equal to the volume of debris on the rim.", "If a giant iron meteorite made the crater, what did Gilbert expect to find? Why?"),
        ("Coesite (1960)", "The crater's sandstone contains coesite, a form of silica that forms only at extremely high pressures. Before 1960, it had been known only from the lab.", "What kind of event could create pressures that high?"),
    ]),
    "big-bang": ("Big Bang or Steady State?", [
        ("Galaxies moving apart", "Light from distant galaxies is shifted toward red. The farther away a galaxy is, the bigger the shift: galaxies are moving away from us.", "If galaxies are moving apart today, what was the universe like long ago?"),
        ("An age problem (1930s)", "Early measurements of the expansion suggested the universe was only about 2 billion years old. But Earth's rocks were known to be older.", "Which explanation does this support? Could the measurement be wrong?"),
        ("Radio galaxy counts (1950s)", "Radio astronomers found more faint, distant radio sources than expected. Distant sources are seen as they were long ago.", "If the universe always looked the same, what would you expect to see far away?"),
        ("Quasars (1960s)", "Quasars are extremely bright objects found only very far away, which means only in the distant past. None are nearby.", "What does it mean if something was common long ago but is missing today?"),
        ("Helium everywhere", "About a quarter of ordinary matter, by mass, is helium, even in very old stars. Stars make helium, but not nearly that much.", "Where could all that helium have come from?"),
        ("A hiss from every direction (1965)", "An antenna picked up a faint microwave signal, about 3 degrees above absolute zero, coming equally from every direction in every season.", "What could produce a signal that comes from everywhere at once?"),
        ("A perfect curve (1990)", "A satellite measured the glow's spectrum. It almost exactly matched the light from a glowing object at one temperature: about 2.73 kelvins.", "What kind of source gives off light with exactly this pattern?"),
    ]),
    "age-of-earth": ("How old is the Earth?", [
        ("A meteorite from Meteor Crater", "Small nodules of iron sulfide inside iron meteorites hold almost no uranium, so their lead hasn't changed since the solar system formed.", "Why would a space rock tell us about the Earth? What must we assume?"),
        ("Two uranium clocks", "Uranium-238 decays to lead-206 (half-life about 4.5 billion years). Uranium-235 decays to lead-207 (about 700 million years).", "How could two clocks ticking at different rates tell time together?"),
        ("Lead everywhere", "Patterson's samples showed far too much lead. It was in the air, the dust, the glassware, and even his hair.", "What would extra lead do to an age measurement? How could you keep it out?"),
        ("Meteorites on one line", "Lead from iron and stony meteorites fell on one straight line, giving an age of about 4.55 billion years.", "What does it mean that very different meteorites give the same age?"),
        ("Earth's lead fits too", "Lead from ocean sediment, a mix of lead from the Earth's surface, fell on the same line as the meteorites.", "What does this suggest about when the Earth formed?"),
        ("Lead in Greenland snow (1969)", "Recent snow held about 200 times as much lead as ice that fell nearly 3,000 years ago.", "Why would new snow hold so much more lead than ancient ice?"),
        ("Lead in ancient bones (1979)", "Bones of people buried in Peru 1,600 years ago held hundreds of times less lead than modern bones.", "What does this suggest about where the lead in modern bones came from?"),
    ]),
    "marsupial-lion": ("The marsupial lion", [
        ("Strange teeth", "Instead of long fangs, it had big front teeth and one long, blade-shaped cheek tooth on each side of each jaw. The upper and lower blades slid past each other like scissors.", "What kind of food are blades like these good for?"),
        ("A powerful bite", "Scientists estimated its bite force from the size of its jaw muscles and the shape of its skull, treating the jaw like a lever. For its size, it had the strongest bite of any mammal they studied.", "What does a very strong bite suggest about the size of its prey?"),
        ("Leg proportions", "Its front and back legs were almost the same length, as in many running animals. Among living marsupials, its proportions were closest to the Tasmanian devil's, but a few matched the koala's.", "Which explanation does this support? Could it be read another way?"),
        ("A twisting forearm", "Each thumb was partly opposable and carried a big hooked claw. Its elbow let the forearm twist much like a monkey's, more than in any other meat-eating mammal.", "What could an animal do with forearms like these?"),
        ("Claw marks in a cave (2016)", "A cave in Western Australia has thousands of scratch marks, some 3.3 meters up steep rock. The widest marks match only a marsupial lion's paw. Many smaller marks were made by young animals.", "What do the marks suggest about how it moved and where it raised its young?"),
        ("Bones in the same cave", "Of more than 10,000 animal bones found in that cave, only 2 had marks that might have come from marsupial lion teeth.", "If it cracked bones like a hyena, what would you expect to find?"),
        ("A tail like a third leg (2018)", "The first complete tail was long, thick, and stiff. It could brace the body like a third leg, as a Tasmanian devil's tail does, leaving the front legs free.", "Why would a hunter want its front legs free?"),
    ]),
    "whales": ("How whales got their flippers", [
        ("A whale's ear bone", "Whales have a thick wall of bone around the middle ear. No other living mammal has one. A 50-million-year-old skull from Pakistan has it too.", "What does it mean when two animals share a feature no other animal has?"),
        ("A \u201cking lizard\u201d with legs", "A giant fossil first named as a sea reptile turned out to be an early whale. Later skeletons showed tiny hind legs, with knees and toes.", "Why would an animal that lived in the sea have tiny legs?"),
        ("A walking whale (1994)", "A 48-million-year-old fossil from Pakistan has a whale-like skull, strong legs, and large feet. It lived along the shore of an ancient sea.", "What kind of life fits an animal built like this?"),
        ("Limb buds in embryos", "Dolphin embryos begin to grow hind limb buds, the start of legs. A few weeks later, the buds stop growing and disappear.", "Why would a dolphin start to grow legs it never uses?"),
        ("Shared DNA insertions (1999)", "Some stretches of DNA get copied into new spots in the genome and stay there. Whales and hippos share insertions that no other animals have.", "What does a shared insertion suggest about two animals' history?"),
        ("A double-pulley ankle (2001)", "Even-toed hoofed mammals, like hippos, pigs, and deer, have an ankle bone shaped like a double pulley. Early whale skeletons have it too.", "Which family tree does this support? Why does one bone matter so much?"),
        ("A wading cousin (2007)", "A raccoon-sized hoofed mammal from India, 48 million years old, had the whale's thick ear bone and heavy leg bones, like animals that wade.", "What might whales' relatives have been doing before whales existed?"),
    ]),
    "dinosaurs": ("The end of the dinosaurs", [
        ("Disappearing fossils", "In rock layers around the world, fossils of non-bird dinosaurs, ammonites, and many other groups stop at the same level, 66 million years ago.", "What kinds of events could affect life all over the world at once?"),
        ("A thin clay layer", "At that same level, in rocks around the world, there is a thin layer of clay, in places about as thick as a finger.", "What does a thin layer found everywhere suggest about how fast it formed?"),
        ("Iridium", "The clay contains far more of the element iridium than the rocks above and below it. Iridium is rare in Earth's crust but far more concentrated in many asteroids.", "Where could all that iridium have come from?"),
        ("Shocked quartz", "Grains of quartz in the boundary layer have sets of microscopic lines that form only under extreme pressure.", "What kind of event creates pressures that high?"),
        ("Glass spherules", "The boundary layer contains tiny beads of glass, made of rock that melted, splashed, and cooled.", "What could melt rock and throw it into the air?"),
        ("A buried crater", "Beneath Mexico's Yucat&aacute;n Peninsula lies a buried crater about 180 km across, the same age as the boundary layer.", "How does this fit with the other evidence?"),
        ("The Deccan Traps", "In India, enormous lava flows piled up layer after layer, erupting around the same time as the extinction.", "Could volcanoes explain the extinction too? What would you need to know?"),
    ]),
    "mitochondria": ("The origin of mitochondria", [
        ("Their own DNA", "Mitochondria carry their own small, circular DNA, separate from the DNA in the cell's nucleus. Bacteria also have circular DNA.", "Why would one part of a cell have its own DNA?"),
        ("Their own ribosomes", "Mitochondria make some of their own proteins using ribosomes that resemble bacterial ribosomes more than the ribosomes elsewhere in the cell.", "What could explain this resemblance?"),
        ("Dividing in two", "Mitochondria aren't built from scratch. They reproduce by growing and splitting in two, much like bacteria do.", "What does this suggest about where mitochondria came from?"),
        ("Two membranes", "Mitochondria are wrapped in two membranes. The inner one resembles a bacterial membrane.", "How might a structure end up with two membranes?"),
        ("Gene sequences", "When scientists compare mitochondrial genes with the genes of living things, the closest matches are a group of bacteria called alphaproteobacteria.", "If mitochondria formed from parts of the cell itself, what would you expect instead?"),
        ("Partnerships today", "Some bacteria live inside the cells of other organisms today. For example, aphids carry bacteria inside special cells, and neither can survive well without the other.", "How does this help us imagine what might have happened long ago?"),
    ]),
}


ES_UI = dict(
    think="Piensa:", back="Volver al caso (en ingl&eacute;s)", h1="Tarjetas de evidencia",
    dek="Imprime las tarjetas, rec&oacute;rtalas y rep&aacute;rtelas una a la vez mientras los estudiantes construyen y revisan sus explicaciones.",
    print="Imprimir las tarjetas", tpl="Tablas y mapas en blanco para usar con ellas",
    note="Spanish translation for students, from the Spanish student handout. The English cards are",
)


def cards_page(page, slug, lang="en"):
    title, cards = CARDS[slug]
    if lang == "es":
        import classroom_es
        import students_es
        title, cards = classroom_es.HYP[slug][0], students_es.ES[slug]["clues"]
        u = ES_UI
        think, path = u["think"], f"cases/{slug}-cards-es.html"
        head = f"""<div class="screen-only case-head">
  <p class="crumb"><a href="{{r}}cases/{slug}.html" lang="en">{u["back"]}</a> &middot; <a href="{{r}}cases/{slug}-cards.html" lang="en" hreflang="en">English cards</a></p>
  <h1>{u["h1"]}: {title}</h1>
  <p class="dek">{u["dek"]}</p>
  <p><button type="button" class="print-button" onclick="window.print()">{u["print"]}</button> &nbsp; <a href="{{r}}templates-es.html">{u["tpl"]}</a></p>
  <p class="es-note" lang="en">{u["note"]} <a href="{{r}}cases/{slug}-cards.html">here</a>.</p>
</div>"""
        ptitle, desc = f"Tarjetas de evidencia: {title}", f"Spanish evidence cards for the {CARDS[slug][0]} case."
    else:
        think, path = "Think about it:", f"cases/{slug}-cards.html"
        head = f"""<div class="screen-only case-head">
  <p class="crumb"><a href="{{r}}cases/{slug}.html">Back to the case</a></p>
  <h1>Evidence cards: {title}</h1>
  <p class="dek">Print these, cut them apart, and hand them out one at a time as students build and revise their explanations.</p>
  <p><button type="button" class="print-button" onclick="window.print()">Print the cards</button> &nbsp; <a href="{{r}}templates.html">Blank charts and maps to use with them</a></p>
  <p class="res-es"><span lang="es">En espa&ntilde;ol:</span> <a href="{{r}}cases/{slug}-cards-es.html" hreflang="es">Spanish evidence cards</a></p>
</div>"""
        ptitle, desc = f"Evidence cards: {title}", f"Printable evidence cards for the {title} case."
    items = "".join(f"""
    <article class="evidence-card">
      <p class="card-case">{title}</p>
      <h2>{name}</h2>
      <p>{text}</p>
      <p class="card-ask"><strong>{think}</strong> {ask}</p>
    </article>""" for name, text, ask in cards)
    page(path, f"{ptitle} | Teaching the Historical Sciences", f"""
{head}
<div class="card-sheet">{items}
</div>
""", section="cases/index.html", description=desc, lang=lang)


TPL = {
    "en": dict(path="templates.html", title="Classroom templates", dek="Blank charts to print and use with any case. Each prints on its own page.",
               print="Print both templates", chart="Competing hypotheses chart", case="Case", names="Names",
               key="For each piece of evidence, mark each hypothesis: <strong>+</strong> supports it &nbsp; <strong>&minus;</strong> contradicts it &nbsp; <strong>?</strong> doesn't help tell them apart",
               ev="Evidence", hyp="Hypothesis", q="Which hypothesis does the evidence support best so far? What evidence would help you decide?",
               map="Evidence convergence map",
               mapkey="Write the best explanation in the center. Write one independent line of evidence in each box. Which arrow is strongest on its own? Why is the whole set stronger than any one arrow?",
               evbox="Evidence:", best="Our best explanation:",
               aria="Blank map with a central oval for the explanation and six boxes for evidence, each with an arrow pointing to the center"),
    "es": dict(path="templates-es.html", title="Plantillas para la clase", dek="Tablas en blanco para imprimir y usar con cualquier caso. Cada una se imprime en su propia p&aacute;gina.",
               print="Imprimir las dos plantillas", chart="Tabla de hip&oacute;tesis en competencia", case="Caso", names="Nombres",
               key="Para cada evidencia, marca cada hip&oacute;tesis: <strong>+</strong> la apoya &nbsp; <strong>&minus;</strong> la contradice &nbsp; <strong>?</strong> no ayuda a distinguirlas",
               ev="Evidencia", hyp="Hip&oacute;tesis", q="&iquest;Qu&eacute; hip&oacute;tesis apoya mejor la evidencia hasta ahora? &iquest;Qu&eacute; evidencia te ayudar&iacute;a a decidir?",
               map="Mapa de convergencia de evidencias",
               mapkey="Escribe la mejor explicaci&oacute;n en el centro. Escribe una l&iacute;nea de evidencia independiente en cada recuadro. &iquest;Qu&eacute; flecha es la m&aacute;s fuerte por s&iacute; sola? &iquest;Por qu&eacute; el conjunto completo es m&aacute;s fuerte que cualquier flecha sola?",
               evbox="Evidencia:", best="Nuestra mejor explicaci&oacute;n:",
               aria="Mapa en blanco con un &oacute;valo central para la explicaci&oacute;n y seis recuadros para la evidencia, cada uno con una flecha hacia el centro"),
}


def templates_page(page, lang="en"):
    t = TPL[lang]
    rows = "".join("<tr><td></td><td></td><td></td><td></td><td></td></tr>" for _ in range(9))
    boxes = ""
    import math
    for i in range(6):
        a = math.radians(-90 + i * 60)
        cx, cy = 400 + 290 * math.cos(a), 300 + 210 * math.sin(a)
        ax, ay = 400 + 120 * math.cos(a), 300 + 75 * math.sin(a)
        bx, by = cx - 95 * math.cos(a), cy - 45 * math.sin(a)
        boxes += f'<line x1="{bx:.0f}" y1="{by:.0f}" x2="{ax:.0f}" y2="{ay:.0f}" stroke="#1f2a30" stroke-width="2" marker-end="url(#arrow)"/>'
        boxes += f'<rect x="{cx-95:.0f}" y="{cy-40:.0f}" width="190" height="80" rx="6" fill="#fff" stroke="#1f2a30" stroke-width="1.5"/>'
        boxes += f'<text x="{cx-85:.0f}" y="{cy-22:.0f}" font-family="Archivo, Arial" font-size="13" fill="#4b5860">{t['evbox']}</text>'
    hyps = "".join(f'<th scope="col">{t['hyp']} {x}:</th>' for x in "ABCD")
    other = ('<p class="res-es"><span lang="es">En espa&ntilde;ol:</span> <a href="{r}templates-es.html" hreflang="es">Spanish templates</a></p>' if lang == "en"
             else '<p class="es-note" lang="en">Spanish version. <a href="{r}templates.html">English templates</a>.</p>')
    page(t["path"], f"{t['title']} | Teaching the Historical Sciences", f"""
<div class="screen-only case-head">
  <h1>{t['title']}</h1>
  <p class="dek">{t['dek']}</p>
  <p><button type="button" class="print-button" onclick="window.print()">{t['print']}</button></p>
  {other}
</div>
<section class="template">
  <h2>{t['chart']}</h2>
  <p>{t['case']}: ______________________________ &nbsp;&nbsp; {t['names']}: ______________________________</p>
  <p class="template-key">{t['key']}</p>
  <table class="hyp-chart">
    <thead><tr><th scope="col">{t['ev']}</th>{hyps}</tr></thead>
    <tbody>{rows}</tbody>
  </table>
  <p>{t['q']}</p>
  <div class="write-lines"></div>
</section>
<section class="template" id="map">
  <h2>{t['map']}</h2>
  <p>{t['case']}: ______________________________ &nbsp;&nbsp; {t['names']}: ______________________________</p>
  <p class="template-key">{t['mapkey']}</p>
  <svg class="conv-map" viewBox="0 0 800 600" role="img" aria-label="{t['aria']}">
    <defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1f2a30"/></marker></defs>
    {boxes}
    <ellipse cx="400" cy="300" rx="120" ry="75" fill="#eef1f0" stroke="#1f2a30" stroke-width="2"/>
    <text x="400" y="270" text-anchor="middle" font-family="Archivo, Arial" font-size="14" fill="#4b5860">{t['best']}</text>
  </svg>
</section>
""", section="classroom.html", description="Printable competing hypotheses chart and evidence convergence map." + (" (Spanish)" if lang == "es" else ""), lang=lang)


def build(page):
    for slug in CARDS:
        cards_page(page, slug)
        cards_page(page, slug, "es")
    templates_page(page)
    templates_page(page, "es")
