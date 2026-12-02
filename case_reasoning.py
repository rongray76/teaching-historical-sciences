"""Reasoning strategies used in each case, linked to the toolkit."""

# slug: (spotlight anchors, [(anchor, how it shows up in this case)], assumption note or "")
REASONING = {
    "age-of-earth": (["models", "analogy"], [
        ("models", "No one can watch 4.5 billion years of decay. Patterson used a model of how lead builds up as uranium decays, with known half-lives, to work backward from today's lead to the moment the meteorites formed. The straight line his samples fell on is a prediction of that model."),
        ("analogy", "No rock survives from Earth's birth, so Patterson reasoned from something similar: meteorites, built from the same material at the same time. The comparison held up when Earth's own lead fell on the meteorite line."),
        ("retrodiction", "If lead in people came from pollution, then old ice and ancient bones should hold far less of it, and lead in new snow should fall once leaded gasoline was removed. All three predictions were checked, and all three held."),
        ("hypotheses", "Two explanations competed for the lead in people's bodies: Kehoe's \u201cnatural\u201d lead and Patterson's industrial pollution. Each predicted different things about the past, which made them testable."),
        ("consilience", "Three independent dating methods gave the meteorites one age. Later, ocean water, mountain snow, polar ice, and ancient bones all pointed the same way on lead pollution."),
        ("abduction", "When lead showed up in every sample, Patterson asked what could best explain it. Lead falling from the air, from car exhaust, explained why surface seawater and mountain snow held the most."),
        ("narrative", "Ice layers and bones let scientists tell the history of lead in people: low for most of human history, rising with ancient smelting, soaring with leaded gasoline, and falling again after it was banned."),
    ], "Every measurement here depended on keeping stray lead out. Kehoe's \u201cnormal\u201d lead levels came from people who were already exposed to industrial lead, so his baseline was contaminated. Ask students: how do you know your comparison group isn't already affected by the thing you're studying?"),
    "marsupial-lion": (["analogy", "consilience"], [
        ("analogy", "No one has seen a marsupial lion move, so scientists compared its bones with living animals whose habits are known: limb proportions with Tasmanian devils and koalas, elbows with primates and cats, claw marks with marks made by possums, devils, and wombats. Each comparison carries information from the present into the past."),
        ("consilience", "Teeth, bite force, and skull shape, studied with different methods, all point to a meat specialist. Later, elbows, cave claw marks, and a stiff, bracing tail, from three separate studies, all pointed to an animal that could climb. Agreement among independent lines is what changed the picture."),
        ("hypotheses", "Plant-eater, scavenger, running hunter, or ambush hunter that climbed: each picture predicts different teeth, limbs, and traces, so the evidence can weigh them against each other."),
        ("retrodiction", "If the marsupial lion cracked bones like a hyena, the bones in caves where it raised its young should carry its tooth marks. In Tight Entrance Cave, only two of more than 10,000 bones showed marks that might be its own, which fits a flesh specialist."),
        ("models", "Bite force can't be measured on a fossil, so scientists modeled the jaw as a lever and later built computer models of the skull to see where stresses fell. The models turn bone shape into estimates of what the animal could do."),
        ("abduction", "Thousands of scratches, some 3.3 meters up steep rock and some spaced wider than any other cave animal's claws: the explanation that accounts for all of it is a large, climbing marsupial lion, including young ones."),
    ], "Every comparison with living animals assumes the fossil animal moved like its closest match. But nothing alive today is built like the marsupial lion. In 1988, the limb ratios looked like a runner's or a koala's, and since a heavy animal couldn't climb like a koala, the answer seemed to be &ldquo;runner.&rdquo; Ask students: what if the best comparison animal no longer exists? (One 2016 study title says it directly: reasoning &ldquo;in the absence of living analogues.&rdquo;)"),
    "whales": (["consilience", "hypotheses"], [
        ("consilience", "Ear bones, walking whale fossils, tiny hind legs, embryos that start to grow legs, DNA insertions, and ankle bones come from five different fields. Once the 2001 ankles were found, all of them pointed the same way."),
        ("hypotheses", "For years, two family trees competed: whales from mesonychids, or whales from even-toed hoofed mammals. Each predicted a different ankle bone, so scientists knew exactly what fossil would tell them apart."),
        ("retrodiction", "If whales came from land mammals, there should be fossils of whales with legs, in rocks of the right age near the shores of ancient seas. Paleontologists searched Eocene rocks in Pakistan and India and found them."),
        ("abduction", "Gingerich and Russell recognized <em>Pakicetus</em> as a whale from a single feature: the thick ear bone that only whales have. One shared, unusual feature was the best explanation for an otherwise puzzling skull."),
        ("models", "Family trees are models. Building one means choosing which features to compare and how to weigh them. Fossil-based trees and DNA-based trees disagreed until new evidence brought them together."),
        ("analogy", "Heavy, dense bones in hippos, manatees, and sea otters help them stay underwater. Scientists used that comparison to infer that <em>Indohyus</em> and early whales with heavy bones spent time wading."),
        ("narrative", "Scientists tell the move from land to sea as a sequence: small hoofed animals that waded, early whales that walked and swam, and fully aquatic whales whose hind legs shrank and finally stopped growing."),
    ], "The mesonychid idea rested mostly on teeth. But similar teeth can evolve in unrelated animals that eat similar food. Ask students: which kinds of evidence might look alike for reasons other than shared ancestry?"),
    "big-bang": (["hypotheses", "retrodiction"], [
        ("hypotheses", "For nearly twenty years, two serious models of the universe were tested side by side. Each predicted different traces, so astronomers designed observations, like counting radio sources, that could tell them apart."),
        ("retrodiction", "In 1948, Alpher and Herman reasoned that if the universe began hot, a faint glow from that beginning should still fill the sky, cooled to a few degrees above absolute zero. Seventeen years later it was found, and the Princeton group was already building a detector to look for it."),
        ("abduction", "Penzias and Wilson had a signal they couldn't explain. A hot beginning was the explanation that made sense of it, and it became a smoking gun: the Steady State had no natural way to produce a glow that is the same in every direction."),
        ("consilience", "Galaxies moving apart, radio counts, quasars, the amount of helium, and the microwave background came from different instruments and different sciences. All of them point to a universe that has changed over time."),
        ("models", "Turning an antenna's hiss into a temperature required a model of every other possible source of noise, from the atmosphere to the pigeons. Reading the COBE spectrum required a model of how a glowing body gives off light."),
        ("analogy", "The leftover glow behaves like the light from a hot object that has cooled, like an electric stove burner fading from red to dark. Classroom analogies for expansion, like raisins in rising bread, help too, as long as students see where they break down."),
        ("narrative", "Scientists tell the history of the universe as a sequence: a hot, dense state; helium and other light elements forming in the first minutes; the glow released when the universe cooled enough for light to travel freely; and galaxies forming later."),
    ], "For twenty years, the age problem counted against the Big Bang. It rested on an assumption about how bright a certain kind of star is, and when Walter Baade corrected that assumption in 1952, the problem began to disappear. Ask students: when evidence counts against an idea, could the evidence itself rest on a wrong assumption?"),
    "meteor-crater": (["hypotheses", "abduction"], [
        ("hypotheses", "Gilbert tested a volcanic eruption, a steam explosion, and an impact side by side instead of chasing a favorite. When his tests seemed to rule out the impact, he called the steam explosion the only surviving explanation."),
        ("abduction", "Once scientists understood that a fast meteorite mostly vaporizes, an impact was the one explanation that accounted for everything at once: the iron fragments, the overturned rim, the missing volcanic rock, and later the coesite. Coesite acted as a smoking gun."),
        ("retrodiction", "Each hypothesis predicted traces that should still be there: volcanic rock, a buried iron mass, or minerals made by extreme pressure. Scientists went looking for each one."),
        ("models", "Gilbert's tests rested on a model of how an impact works: a large buried mass of iron, and a crater bigger than the debris on its rim. The model was wrong about what happens to a meteorite traveling at very high speed."),
        ("analogy", "Shoemaker compared Meteor Crater with craters made by nuclear test explosions, whose causes were known, and found the same structure."),
        ("consilience", "Iron fragments, overturned rim layers, the lack of volcanic rock, and coesite all point to impact."),
    ], "Gilbert’s conclusion followed logically from his evidence, but it rested on an assumption about what a meteorite leaves behind that turned out to be false. Ask students what Gilbert did well before asking what he missed."),
    "cascadia": (["consilience", "narrative"], [
        ("consilience", "Buried soils, tsunami sand, tree rings, offshore turbidites, Japanese written records, and Indigenous oral histories come from different fields and different people. All of them point to one great earthquake around 1700, and together they pin down the date."),
        ("narrative", "Scientists placed records from very different sources on one timeline: the land drops, a tsunami floods the marshes, the cedars die over the following year, and about ten hours later the waves reach Japan. Every link in the story has a trace behind it."),
        ("analogy", "Scientists used Alaska in 1964 and Chile in 1960, where they had seen coastlines drop and forests drown, to know what traces to look for in Cascadia. In 1984, seismologists Thomas Heaton and Hiroo Kanamori also argued that Cascadia looked like other subduction zones that produce giant earthquakes."),
        ("retrodiction", "If one great earthquake struck the whole coast, the same buried soil and sand sheet should appear at estuaries from California to British Columbia. Scientists went looking, and found them."),
        ("hypotheses", "Gradual slip, rising sea level, storms, a distant source for the Japanese tsunami, and a series of smaller earthquakes were all tested against the evidence."),
        ("models", "Tsunami models linked the wave heights recorded in Japan to an earthquake of about magnitude 9, rupturing much of the fault's length."),
    ], "For generations, Indigenous oral histories of the earthquake were dismissed as myth. Ask students whose records count as evidence, and why."),
    "scablands": (["hypotheses", "analogy"], [
        ("hypotheses", "Slow river erosion, glaciers, one great flood, and many floods were all weighed against the evidence. Even after Bretz’s flood was accepted, the question of one flood or many stayed open until Waitt’s work on the stacked flood layers."),
        ("analogy", "Ordinary ripples in streams helped geologists recognize the giant ripples, and modern glacial outburst floods in Iceland showed how an ice-dammed lake could empty again and again. But analogy also worked against Bretz: if the present is the key to the past, and no flood today is anywhere near this size, a giant flood seemed unscientific."),
        ("abduction", "Bretz asked what single explanation could account for all the strange landforms at once: dry canyons, dry waterfalls, bare rock, and gravel mounds."),
        ("retrodiction", "If enormous floods poured out of Lake Missoula, they should have left traces where the water drained, such as giant ripples. Pardee found them."),
        ("consilience", "Giant ripples, the lake’s old shorelines, stranded boulders, and dozens of stacked flood layers all point to repeated floods from an ice-dammed lake."),
    ], "The assumption that the past must have worked slowly made it hard for geologists to see what the scablands were telling them. Ask students what they assume about how fast things change."),
    "dinosaurs": (["retrodiction", "consilience"], [
        ("retrodiction", "An impact big enough to cause a global extinction should have left a crater of the right age. The boundary layer was much thicker near the Gulf of Mexico, which pointed where to look, and in 1991 scientists identified the buried Chicxulub crater."),
        ("consilience", "Geochemistry (iridium), mineralogy (shocked quartz), glass spherules, geophysics (the buried crater), and the fossil record all point to the same event, at sites around the world."),
        ("abduction", "The Alvarez team asked what could explain so much iridium in a single thin layer, along with the sudden disappearance of so many groups at once. An impact made sense of both."),
        ("hypotheses", "Before 1980, scientists proposed dozens of explanations. Since then, the impact has competed with massive volcanic eruptions in India, and that hypothesis is still being tested."),
        ("analogy", "Large volcanic eruptions and other present-day events helped scientists imagine a sky darkened by dust and soot, though nothing in human experience matches an impact this size."),
        ("models", "Models of the impact’s effects on sunlight, temperature, and food webs connect the traces to what happened to life."),
        ("narrative", "Scientists reconstruct a sequence of consequences, from the impact to global darkness and cooling to the collapse of food webs and the recovery afterward."),
    ], ""),
    "mitochondria": (["abduction", "narrative"], [
        ("abduction", "In 1967, Lynn Margulis argued that bacterial ancestry was the one history that explained all of mitochondria’s oddities at once: their own DNA, bacteria-like ribosomes, dividing in two, and two membranes."),
        ("narrative", "The explanation is a sequence of events: a cell takes in a bacterium, the bacterium survives, the two come to depend on each other, and most of the bacterium’s genes move to the nucleus. Every step has to be possible, and the whole story has to fit every trace."),
        ("hypotheses", "The idea that mitochondria formed from the cell’s own membranes and the idea that they were once bacteria made different predictions about gene sequences, so the two could be tested against each other."),
        ("retrodiction", "If mitochondria were once bacteria, their genes should still carry a bacterial signature. Scientists checked, and they do."),
        ("consilience", "Structure, reproduction, biochemistry, and gene sequences all point the same way."),
        ("analogy", "Living examples of bacteria that live inside other cells show that such partnerships can form and last."),
    ], ""),
}


def _strategy_info():
    from hs_pages import STRATEGIES
    return {s[0]: (s[1], s[2]) for s in STRATEGIES}


def chips(slug):
    info = _strategy_info()
    spot, items, _ = REASONING[slug]
    out = ""
    for anchor, _text in items:
        name = info[anchor][0]
        cls = "chip spot" if anchor in spot else "chip"
        out += f'<a class="{cls}" href="#strategy-{anchor}">{name}</a>'
    return f'<div class="case-strategies"><p class="cs-label">Reasoning strategies in this case</p><div class="chips">{out}</div></div>'


def glance_value(slug):
    info = _strategy_info()
    spot = REASONING[slug][0]
    return " and ".join(f'<a href="{{r}}toolkit.html#{a}">{info[a][0]}</a>' for a in spot)


def section(slug):
    info = _strategy_info()
    spot, items, note = REASONING[slug]
    cards = ""
    for anchor, text in items:
        name, q = info[anchor]
        tag = '<span class="spot-tag">Spotlight</span>' if anchor in spot else ""
        cls = "rcard spot" if anchor in spot else "rcard"
        cards += f"""
      <li class="{cls}" id="strategy-{anchor}">
        <p class="rc-head"><a href="{{r}}toolkit.html#{anchor}">{name}</a>{tag}</p>
        <p class="rc-q">“{q}”</p>
        <p>{text}</p>
      </li>"""
    spot_names = " and ".join(info[a][0].lower() for a in spot)
    note_html = f'<p class="callout"><strong>Check the assumptions.</strong> {note}</p>' if note else ""
    return f"""<h2 id="reasoning">Reasoning strategies in this case</h2>
    <p>This case spotlights <strong>{spot_names}</strong>, but like every real investigation it draws on several strategies at once. Each name links to the <a href="{{r}}toolkit.html">reasoning toolkit</a>.</p>
    <ul class="rcards">{cards}
    </ul>
    {note_html}"""
