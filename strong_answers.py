"""'What a strong answer includes': teacher notes for the 'Your explanation' prompt on each student handout.

STRONG[slug] = (what a strong explanation includes, what to watch for)
Rendered on each case page by pages.case(), just before Watch and listen / Sources.
"""

STRONG = {
    "cascadia": (
        ["Chooses one giant earthquake, followed by a tsunami.",
         "Uses the sharp change from soil to tidal mud, and plants buried still rooted, as signs that the land dropped suddenly, not slowly.",
         "Uses the sand sheets on top of the buried soils as signs of a tsunami.",
         "Uses timing to show it was one event: tree rings in the ghost forests, the Japanese records of a tsunami in January 1700 with no earthquake felt in Japan, and buried soils of the same age at estuaries along hundreds of miles of coast.",
         "Explains why the others fit less well: slow sinking can&rsquo;t kill a forest all at once, and several smaller earthquakes don&rsquo;t fit one date along hundreds of miles of coast.",
         "Treats Indigenous oral histories as evidence that agrees with the rest."],
        ["Listing clues without saying what each one shows (&ldquo;the trees died&rdquo;).",
         "Reading the stacked buried soils as evidence against an earthquake. They point to earlier earthquakes, which is why another one is expected.",
         "Leaving out uncertainty, such as when the next earthquake will come."]),
    "scablands": (
        ["Chooses giant floods, and ideally many of them, using the stacked flood layers to tell many floods from one.",
         "Uses features ordinary rivers don&rsquo;t make: dry coulees, Dry Falls, bare scoured basalt and giant ripples.",
         "Explains the stranded boulders as rocks carried in floodwater, often frozen in icebergs.",
         "Explains why rivers and glaciers fit less well: no river is big enough, and glaciers don&rsquo;t leave giant ripples or dry waterfalls.",
         "Credits students who ask where so much water came from (a lake dammed by ice, Glacial Lake Missoula)."],
        ["Stopping at &ldquo;a flood&rdquo; without using the stacked layers to decide between one flood and many.",
         "Treating Bretz&rsquo;s critics as foolish. Their objection (where would that much water come from?) was a fair question that later evidence answered."]),
    "meteor-crater": (
        ["Chooses a meteorite impact.",
         "Uses the overturned rim layers and the iron fragments scattered around the crater.",
         "Uses the absence of volcanic rock to rule out an eruption.",
         "Uses coesite as the deciding clue: it forms only at pressures far higher than a steam explosion can produce.",
         "Explains Gilbert&rsquo;s 1891 result: he predicted a buried iron mass, didn&rsquo;t find one, and concluded steam explosion. The prediction rested on an assumption (that the meteorite survived whole) that turned out to be wrong."],
        ["Treating a volcanic eruption and a steam explosion as the same explanation.",
         "Calling Gilbert wrong without noticing that his reasoning was careful. The lesson is about checking assumptions, not about who was smart."]),
    "big-bang": (
        ["Chooses a Big Bang: a hot, dense beginning, with the universe expanding since.",
         "Uses the hiss from every direction (1965) and its perfect curve (1990) as leftover heat that the Big Bang predicted and Steady State did not.",
         "Uses radio galaxy counts and quasars to show the universe looked different long ago, which Steady State says can&rsquo;t happen.",
         "Uses the amount of helium, more than stars alone could have made.",
         "Notes that galaxies moving apart fits both models, so it can&rsquo;t decide between them, and that the age problem was resolved."],
        ["Saying the redshift of galaxies proves the Big Bang on its own.",
         "Describing the Big Bang as an explosion of matter into empty space, rather than the expansion of space itself."]),
    "age-of-earth": (
        ["Chooses billions of years, about 4.5 billion.",
         "Explains the uranium clocks: uranium turns into lead at known, steady rates, and two separate clocks agreeing is a check.",
         "Uses the meteorites lining up on one line, with the Meteor Crater iron as the starting lead, to get an age.",
         "Uses Earth&rsquo;s lead fitting the same line as evidence that Earth formed at the same time as the meteorites.",
         "Names an assumption, such as steady decay rates or meteorites forming alongside Earth.",
         "Keeps the Greenland snow and ancient bones separate: they show lead pollution, the problem Patterson had to solve to measure the age at all."],
        ["Saying carbon dating gives the age of the Earth. Carbon-14 only reaches back about 50,000 years.",
         "Treating Kelvin&rsquo;s estimate as foolish rather than as good reasoning from what was known before radioactivity."]),
    "marsupial-lion": (
        ["Chooses an ambush hunter that could climb.",
         "Uses the blade-like teeth and the powerful bite to show it ate meat.",
         "Uses the leg proportions to show it wasn&rsquo;t built for long chases.",
         "Uses the twisting forearm, the claw marks in the cave and the stiff tail as separate lines of evidence for climbing.",
         "Uses the bones in the same cave (few tooth marks) to argue against a bone-cracking scavenger.",
         "Says what is still uncertain, such as how it killed its prey or how much time it spent in trees."],
        ["Reasoning from the name: &ldquo;It&rsquo;s a lion, so it hunted like a lion.&rdquo;",
         "Treating the 1988 &ldquo;runner&rdquo; idea as a mistake. It was a reasonable conclusion that new evidence, found after 2016, improved."]),
    "whales": (
        ["Chooses even-toed hoofed mammals, the group that includes hippos, pigs and deer.",
         "Uses the thick ear bone to show which fossils are early whales.",
         "Uses the king lizard with legs, the walking whale and the wading cousin as steps from land to sea.",
         "Uses the shared DNA insertions linking whales and hippos.",
         "Uses the double-pulley ankle (2001) as the deciding clue: it is a feature of even-toed hoofed mammals that mesonychids lack.",
         "Explains that the mesonychid idea came from similar teeth, which turned out to be misleading."],
        ["Saying whales came from hippos. Hippos are whales&rsquo; closest living relatives, cousins rather than ancestors.",
         "Leaning on one clue, such as limb buds in embryos, which show whales had legged ancestors but not which ones."]),
    "dinosaurs": (
        ["Chooses an asteroid impact.",
         "Uses the iridium in the thin clay layer found worldwide: iridium is rare in Earth&rsquo;s crust but far more concentrated in many asteroids.",
         "Uses shocked quartz and glass spherules as signs of an impact.",
         "Uses the buried crater of the right size and age as the deciding clue.",
         "Uses the fossils stopping at the same level worldwide as a sign of a sudden event.",
         "Deals with the Deccan Traps: they were erupting around the same time and may have added to the crisis, which is still debated."],
        ["Saying the asteroid hit the dinosaurs. The damage came from what the impact did to the whole planet.",
         "Dismissing the volcanoes without evidence, or treating the debate as settled when it isn&rsquo;t."]),
    "mitochondria": (
        ["Chooses once free-living bacteria, taken in by a larger cell long ago.",
         "Uses the circular DNA and the bacterial-style ribosomes.",
         "Uses dividing in two the way bacteria do, and the two membranes (the outer one from being taken in).",
         "Uses the gene sequences that match a particular group of bacteria.",
         "Uses partnerships between living cells today as evidence that this can happen.",
         "Explains why &ldquo;made by the cell&rdquo; fits less well: it doesn&rsquo;t explain why mitochondria carry bacteria-like DNA and divide on their own."],
        ["Telling the story (&ldquo;a cell swallowed a bacterium&rdquo;) without tying it to any clue.",
         "Treating one feature as proof. The case is strong because many separate features point the same way."]),
}


def section(slug):
    if slug not in STRONG:
        return ""
    inc, watch = STRONG[slug]
    return f"""
    <h2 id="strong-answer">What a strong answer includes</h2>
    <p>For the &ldquo;Your explanation&rdquo; prompt on the student handout, where students choose the best-supported explanation, use at least three clues, and say why the others fit less well. Score it with the <a href="{{r}}resources/assessment.html#rubric">rubric</a> or the quicker <a href="{{r}}resources/assessment.html#single-point">single-point rubric</a>.</p>
    <div class="strong-answer">
      <div><h3>A strong explanation</h3><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul></div>
      <div class="watch"><h3>Watch for</h3><ul>{"".join(f"<li>{x}</li>" for x in watch)}</ul></div>
    </div>
"""
