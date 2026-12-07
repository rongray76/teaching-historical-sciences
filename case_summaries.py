"""Short "If you only have five minutes" summaries shown at the top of each case page."""

SUMMARY = {
    "cascadia": "In the 1980s, geologists found drowned forests and buried marsh soils along the Pacific Northwest coast, signs that the land had suddenly dropped. Tree rings, tsunami sand, Indigenous oral histories, and Japanese records of an &ldquo;orphan tsunami&rdquo; came together to date a magnitude 9 earthquake to about 9 p.m. on January 26, 1700. Teach it for consilience: no single clue proves the date, but together they pin it to one winter night.",
    "scablands": "Eastern Washington is cut by dry canyons and dry waterfalls. In 1923, J Harlen Bretz argued that a giant flood carved them, and most geologists rejected the idea for decades because it seemed to break the rule that the past worked like the present. Giant ripples and stacked flood layers later showed that an ice-dammed lake in Montana burst again and again. Teach it for multiple working hypotheses and for when to question a well-established principle.",
    "marsupial-lion": "Australia&rsquo;s extinct &ldquo;marsupial lion&rdquo; has no living match, so scientists had to work out how it lived from bones alone. Over 160 years it was pictured as a plant-eater, a bone-cracker, a runner, and finally a stocky, hard-biting ambush hunter that could climb, as bite-force models, claw marks in a cave, and complete skeletons arrived. Teach it for reasoning from analogy, and for what to do when the best comparison animal no longer exists.",
    "meteor-crater": "A bowl in the Arizona desert, ringed with iron fragments, could have come from a volcano, a steam explosion, or an impact. In 1891 G. K. Gilbert tested all three carefully and chose steam, because he assumed an impacting meteorite would stay buried under the crater. The discovery of coesite in 1960 settled it as an impact. Teach it for testing hypotheses side by side, and for how one hidden assumption can mislead good reasoning.",
    "whales": "Whales clearly came from land mammals, but which ones? Fossils from Pakistan and India showed whales with legs, teeth pointed to an extinct group called mesonychids, and DNA pointed to hippos. In 2001, early whale ankle bones with the double-pulley shape of hippos and their relatives settled it. Teach it for retrodiction: a prediction about the past that could have failed, and didn&rsquo;t.",
    "dinosaurs": "A thin clay layer at the end of the age of dinosaurs holds far more iridium than the rocks around it. In 1980 the Alvarez team proposed an asteroid impact, and over the next decade shocked quartz, glass beads, and finally the buried Chicxulub crater turned up. Scientists still debate how much huge volcanic eruptions in India contributed. Teach it for how one case uses every strategy in the toolkit.",
    "mitochondria": "Mitochondria have their own DNA, bacteria-like ribosomes, two membranes, and divide on their own. In 1967 Lynn Margulis argued that they descend from bacteria that once lived inside another cell, and gene sequences later showed which bacteria. Teach it for abduction and narrative reasoning: one history that explains many odd features at once.",
    "age-of-earth": "No rock survives from Earth&rsquo;s birth, so how can we know its age? In 1956 Clair Patterson used lead in meteorites to show that Earth is about 4.55 billion years old, after building one of the first ultra-clean labs to keep stray lead out. That contamination led him to show that leaded gasoline was polluting the planet. Teach it for model-based inference and for checking the assumptions behind a comparison.",
    "big-bang": "By 1948, two models could explain why galaxies are moving apart: a universe that began hot and dense, and a Steady State universe with no beginning. Radio counts, quasars, the amount of helium, and finally a faint microwave glow found in 1965 favored a hot beginning. Teach it for multiple working hypotheses and retrodiction at the largest scale there is.",
}


def section(slug):
    text = SUMMARY.get(slug)
    if not text:
        return ""
    return f"""<aside class="callout five-min" aria-label="Five-minute summary">
      <h2>If you only have five minutes</h2>
      <p>{text}</p>
    </aside>
    """
