"""Case: Big Bang or Steady State?"""

from pages import table, figure, case

WMAP = "{r}assets/img/wmap-9yr-microwave-sky.jpg"
FIRAS = "{r}assets/img/cobe-firas-spectrum.jpg"


def two_models():
    """Simple diagram: the same patch of space at three times, in each model."""
    import random
    random.seed(7)
    base = [(random.uniform(0.12, 0.88), random.uniform(0.15, 0.85)) for _ in range(9)]
    extra = [(random.uniform(0.08, 0.92), random.uniform(0.1, 0.9)) for _ in range(22)]
    W, H, gap, left = 168, 112, 22, 150
    rows = [("Big Bang", ["Galaxies spread apart and the universe thins out.", "Long ago, it was denser and hotter."]),
            ("Steady State", ["Galaxies spread apart, but new galaxies form in", "the gaps, so the universe always looks the same."])]
    labels = ["Long ago", "Today", "Far future"]
    out = ""
    for c in range(3):
        out += f'<text class="tm-col" x="{left + c * (W + gap) + W / 2:.0f}" y="18" text-anchor="middle">{labels[c]}</text>'
    for r, (name, note) in enumerate(rows):
        y0 = 30 + r * (H + 30)
        out += f'<text class="tm-row" x="0" y="{y0 + 28}">{name}</text>'
        out += "".join(f'<text class="tm-note" x="0" y="{y0 + 54 + i * 18}">{line}</text>' for i, line in enumerate(_wrap(note)))
        for c in range(3):
            x0 = left + c * (W + gap)
            scale = [0.42, 0.72, 1.0][c]
            out += f'<rect class="tm-box" x="{x0}" y="{y0}" width="{W}" height="{H}"/>'
            cx, cy = x0 + W / 2, y0 + H / 2
            for (u, v) in base:
                out += f'<circle class="tm-gal" cx="{cx + (u - 0.5) * W * scale:.1f}" cy="{cy + (v - 0.5) * H * scale:.1f}" r="5"/>'
            if r == 1:
                for (u, v) in extra[:[0, 7, 14][c]]:
                    out += f'<circle class="tm-new" cx="{x0 + u * W:.1f}" cy="{y0 + v * H:.1f}" r="5"/>'
    ky = 30 + 2 * (H + 30) + 6
    return f"""<figure class="tm-figure">
      <svg viewBox="0 0 720 {ky + 12}" role="img" aria-label="Two models of an expanding universe. In the Big Bang model, the same galaxies spread apart over time, so the universe was denser in the past. In the Steady State model, the galaxies spread apart but new ones form in the gaps, so the universe always looks the same.">
        {out}
        <circle class="tm-gal" cx="{left + 6}" cy="{ky}" r="5"/><text class="tm-key" x="{left + 18}" y="{ky + 4}">Original galaxies</text>
        <circle class="tm-new" cx="{left + 170}" cy="{ky}" r="5"/><text class="tm-key" x="{left + 182}" y="{ky + 4}">New galaxies (Steady State only)</text>
      </svg>
      <figcaption>Both models agree that galaxies are moving apart. They disagree about the past. Diagram: Teaching the Historical Sciences.</figcaption>
    </figure>"""


def _wrap(lines):
    # notes are given pre-split; each is further wrapped to fit the left column
    import textwrap
    out = []
    for line in lines:
        out += textwrap.wrap(line, 20)
    return out


def build(page):
    alts = table(
        ["Explanation", "What it claims", "What it predicts"],
        [["Big Bang", "The universe began in a hot, dense state and has been expanding and cooling ever since", "The distant (and so earlier) universe looked different from today; light elements like helium were made in the first minutes; a faint glow left over from the hot beginning should fill the sky"],
         ["Steady State", "The universe has always looked the same. As it expands, new matter is created to fill the gaps", "Galaxies near and far should look alike on average; all elements were made in stars; no leftover glow"],
         ["“Tired light”", "Galaxies aren't really moving apart; light loses energy as it travels long distances", "No expansion, so no hot beginning and no leftover glow"]])

    body = f"""
    <h2>The puzzle</h2>
    <p>In the late 1920s, astronomers found that distant galaxies are moving away from us, and the farther away a galaxy is, the faster it is moving. Georges Lema&icirc;tre proposed in 1927 that the universe is expanding, and Edwin Hubble's measurements in 1929 made the pattern hard to ignore.</p>
    <p>An expanding universe raises an obvious question about the past. If galaxies are moving apart today, what was the universe like long ago? By 1948 there were two serious answers. One said that if you run the expansion backward, everything was once packed together in a hot, dense state, and the universe has been expanding and cooling ever since. The other, proposed by Hermann Bondi, Thomas Gold, and Fred Hoyle, said the universe has always looked the same: as it expands, new matter is slowly created to fill the gaps, so it has no beginning at all.</p>
    <p>Both explanations fit the expanding universe. No one could rerun the history of the cosmos to see which was right. How could anyone decide?</p>
    {two_models()}

    <h2>The traces</h2>
    <p>The evidence came from very different places: telescopes, radio antennas, nuclear physics, and eventually a satellite.</p>
    <ul>
      <li><strong>Galaxies moving apart.</strong> The light from distant galaxies is shifted toward the red end of the spectrum, and the shift grows with distance. Both models accepted this; it was the starting point.</li>
      <li><strong>An age problem.</strong> Hubble's early measurements of the expansion rate implied the universe was only about 2 billion years old. But radioactive dating already showed Earth's rocks were older than that. A universe younger than its own planets was a serious problem for a hot beginning, and the Steady State avoided it.</li>
      <li><strong>Radio galaxies counted.</strong> In the 1950s, radio astronomers led by Martin Ryle at Cambridge counted faint and bright radio sources across the sky. They found more faint, distant sources than a never-changing universe should have. Because light takes time to travel, distant sources are seen as they were long ago, so the universe seemed to have been different in the past.</li>
      <li><strong>Quasars.</strong> In the early 1960s, astronomers discovered quasars, extremely bright objects found only at great distances. None are nearby. Something common in the distant past is missing today.</li>
      <li><strong>Helium everywhere.</strong> About a quarter of the ordinary matter in the universe, by mass, is helium, even in very old stars. Stars make helium, but not nearly that much in the time available.</li>
      <li><strong>A hiss from every direction.</strong> In 1964 and 1965, Arno Penzias and Robert Wilson at Bell Labs found a faint microwave signal, equivalent to a temperature of about 3.5 degrees above absolute zero, coming equally from every direction in the sky, in every season.</li>
      <li><strong>A perfect curve.</strong> In 1990, NASA's COBE satellite measured the spectrum of that microwave glow and found it matched, almost perfectly, the pattern of light given off by a glowing object at a single temperature: about 2.73 kelvins.</li>
    </ul>

    <h2>Competing explanations</h2>
    {alts}

    <h2>How the evidence came together</h2>
    <ol class="timeline">
      <li><span class="when">1948: Two models, and a prediction</span>George Gamow and his student Ralph Alpher worked out how the lightest elements could have formed in a hot early universe. That same year, Alpher and Robert Herman predicted that the heat of that beginning should still be around as a faint glow filling all of space, cooled by the expansion to about 5 degrees above absolute zero. Experts at the time thought such a faint glow could never be detected, and the prediction was largely forgotten. Also in 1948, Bondi, Gold, and Hoyle published the Steady State model. In a 1949 radio talk, Hoyle coined the name “Big Bang” for the rival idea.</li>
      <li><span class="when">1950s: The age problem fades</span>In 1952, Walter Baade found that astronomers had been underestimating the brightness of a key type of star used to measure distances. Galaxies were farther away than thought, so the universe was older. The age problem, one of the Steady State's strongest arguments, began to shrink.</li>
      <li><span class="when">1950s to 1961: Counting radio sources</span>Ryle's radio counts suggested the distant universe was different from the nearby one. Steady State supporters challenged the data, and the argument was bitter. But by about 1961, most cosmologists thought the counts had ruled out a never-changing universe. The discovery of quasars in the early 1960s added to the case.</li>
      <li><span class="when">1964: The helium problem</span>Fred Hoyle, the Steady State's leading champion, and Roger Tayler published “The Mystery of the Cosmic Helium Abundance,” showing that a hot early universe could account for the large amount of helium. They left open another possible source, enormous objects they called supermassive stars, but even the Steady State&rsquo;s champion was now taking a hot beginning seriously.</li>
      <li><span class="when">1964 to 1965: The hiss</span>Penzias and Wilson were trying to use a giant horn antenna in Holmdel, New Jersey, for radio astronomy, but a faint, steady hiss wouldn't go away. They checked their equipment, pointed the antenna in different directions, and even removed the pigeons nesting inside it and cleaned out their droppings. The noise remained. Meanwhile, at nearby Princeton University, Robert Dicke, Jim Peebles, Peter Roll, and David Wilkinson were building an instrument to search for exactly this kind of glow. When Penzias called, Dicke reportedly hung up and told his team, “Boys, we've been scooped.” The two groups published back-to-back papers in 1965, one reporting the measurement and one explaining it. Penzias and Wilson shared the 1978 Nobel Prize in Physics.</li>
      <li><span class="when">1990: A perfect fit</span>NASA's Cosmic Background Explorer (COBE) measured the glow's spectrum from space. It matched the curve expected from a hot beginning almost exactly, at about 2.73 kelvins (later measurements refined this to 2.725). In 1992, COBE also detected tiny temperature differences across the sky, the seeds of later galaxies. John Mather and George Smoot shared the 2006 Nobel Prize in Physics for this work.</li>
    </ol>
    {figure(FIRAS, "Graph of the cosmic microwave background spectrum from COBE: a smooth curve rising to a peak and falling off, labeled theory and observation agree", "The spectrum of the cosmic microwave background measured by COBE. The measurements fall right on the curve predicted for a glow left over from a hot beginning. NASA/COBE Science Team (public domain).")}
    <p>The trace had been there all along. In 1941, the Canadian astronomer Andrew McKellar studied molecules in space and calculated that something was warming them to about 2.3 degrees above absolute zero. No one connected that number to the history of the universe until after 1965. A trace only becomes evidence when someone has an explanation that makes sense of it.</p>

    <h2>Reasoning at work</h2>
    <ul><li><strong>Placeholder:</strong> replaced by the strategy cards.</li></ul>

    <h2>What's still debated</h2>
    <ul>
      <li><strong>How fast is the universe expanding?</strong> The expansion rate calculated from the microwave background doesn't match the rate measured from nearby galaxies, and the gap has held up as measurements have improved. Astronomers call this the Hubble tension. It may point to a measurement problem, or to something missing from our picture of the universe.</li>
      <li><strong>The very first moments.</strong> The Big Bang theory describes how the universe expanded and cooled from a hot, dense state. What set that off, and what happened in the tiniest fraction of the first second, are still open questions.</li>
      <li><strong>The holdouts.</strong> Hoyle and a few colleagues kept working on modified versions of the Steady State for decades. Almost no cosmologists accept them today, but their objections pushed others to test the Big Bang more carefully.</li>
    </ul>
    <p class="callout"><strong>A common student idea.</strong> The Big Bang wasn't an explosion that happened at one place in space and sent galaxies flying outward. It was an expansion of space itself, everywhere at once. That's why the leftover glow comes from every direction equally.</p>

    <h2>In the classroom</h2>
    <p><strong>Driving question:</strong> “Did the universe have a beginning, and how could anyone tell?”</p>
    <ol>
      <li>Show the two-models diagram. Ask students what each model says the universe looked like long ago, and what traces each would leave.</li>
      <li>Start a competing hypotheses chart with both models (and “tired light,” if you like).</li>
      <li>Release the evidence in rounds, roughly as it arrived: galaxies moving apart, the age problem, radio counts and quasars, helium, the hiss, the COBE spectrum. After each round, ask which model it supports, and whether it could rest on a wrong assumption.</li>
      <li>Pause at the age problem. It counted against the Big Bang for twenty years. Ask students what they would have concluded in 1950.</li>
      <li>Tell the story of the pigeons and the phone call, then ask: why did Penzias and Wilson need someone else to explain what they had found?</li>
      <li>End with the Hubble tension as a live question.</li>
    </ol>

    <h2>Sources</h2>
    <ul class="sources">
      <li>Alpher, R. A., &amp; Herman, R. (1948). Evolution of the universe. <em>Nature, 162</em>, 774&ndash;775.</li>
      <li>Bondi, H., &amp; Gold, T. (1948). The steady-state theory of the expanding universe. <em>Monthly Notices of the Royal Astronomical Society, 108</em>, 252.</li>
      <li>Dicke, R. H., Peebles, P. J. E., Roll, P. G., &amp; Wilkinson, D. T. (1965). Cosmic black-body radiation. <em>The Astrophysical Journal, 142</em>, 414&ndash;419.</li>
      <li>Hoyle, F., &amp; Tayler, R. J. (1964). The mystery of the cosmic helium abundance. <em>Nature, 203</em>, 1108&ndash;1110.</li>
      <li>Kragh, H. (1996). <em>Cosmology and controversy: The historical development of two theories of the universe.</em> Princeton University Press.</li>
      <li>Mather, J. C., et al. (1990). A preliminary measurement of the cosmic microwave background spectrum by the Cosmic Background Explorer (COBE) satellite. <em>The Astrophysical Journal, 354</em>, L37&ndash;L40.</li>
      <li>Penzias, A. A., &amp; Wilson, R. W. (1965). A measurement of excess antenna temperature at 4080 Mc/s. <em>The Astrophysical Journal, 142</em>, 419&ndash;421.</li>
    </ul>
    <p class="credit">Image credits: Nine-year microwave sky (banner), NASA/WMAP Science Team. COBE spectrum, NASA/COBE Science Team. Both public domain.</p>
"""
    case(page, "big-bang", "Big Bang or Steady State?",
         "Two pictures of the universe, a hiss no one could get rid of, and the oldest light there is.",
         WMAP,
         "Oval map of the whole sky in microwaves, speckled with tiny warmer and cooler spots",
         [("The question", "Did the universe have a beginning, or has it always looked the same?"),
          ("The answer", "The universe expanded from a hot, dense state about 13.8 billion years ago"),
          ("Main fields", "Astronomy, radio astronomy, nuclear physics, space science"),
          ("Best for", "High school, adaptable to grade 8"),
          ("NGSS", "HS-ESS1-2, HS-ESS1-3")],
         body, "How astronomers decided between the Big Bang and the Steady State, and how to teach the case.",
         hero_caption="The whole sky in microwaves, from nine years of NASA's WMAP satellite. The tiny temperature differences in the leftover glow from the early universe are the seeds of later galaxies. NASA/WMAP Science Team (public domain).")
