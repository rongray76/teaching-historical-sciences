"""Case: How old is the Earth? Clair Patterson, a meteorite from Meteor Crater, and the lead in everything."""
import math

from pages import table, case, figure

HERO = "{WIKI}b/bc/GISP2D1837_crop.jpg"
CRATER = "{USGS}media/images/Meteor_Crater_floor_view.jpg"


def estimates():
    """Estimates of Earth's age over time, on a log scale."""
    rows = [  # year, who and how, low, high (years), label
        ("1862", "Kelvin: how fast a hot Earth cools", 2e7, 4e8, "20 to 400 million"),
        ("1897", "Kelvin, revised", 2e7, 4e7, "20 to 40 million"),
        ("1899", "Joly: salt building up in the oceans", 9e7, 9e7, "about 90 million"),
        ("1913", "Holmes: radioactive decay in the oldest rocks", 1.6e9, 1.6e9, "at least 1.6 billion"),
        ("1956", "Patterson: lead in meteorites", 4.55e9, 4.55e9, "4.55 billion"),
    ]
    x0, x1, lo, hi = 330, 700, 1e7, 1e10
    X = lambda y: x0 + (math.log10(y) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (x1 - x0)
    out = ""
    for v, lab in [(1e7, "10 million"), (1e8, "100 million"), (1e9, "1 billion"), (1e10, "10 billion")]:
        out += f'<line class="es-grid" x1="{X(v):.1f}" y1="34" x2="{X(v):.1f}" y2="268"/><text class="es-tick" x="{X(v):.1f}" y="24" text-anchor="{'end' if v == 1e10 else 'middle'}">{lab}</text>'
    for i, (yr, who, a, b, lab) in enumerate(rows):
        y = 62 + i * 46
        last = i == len(rows) - 1
        out += f'<text class="es-year" x="0" y="{y + 5}">{yr}</text><text class="es-who" x="46" y="{y + 5}">{who}</text>'
        if a == b:
            out += f'<circle class="es-dot{" now" if last else ""}" cx="{X(a):.1f}" cy="{y}" r="{8 if last else 6}"/>'
        else:
            out += f'<rect class="es-bar" x="{X(a):.1f}" y="{y - 6}" width="{X(b) - X(a):.1f}" height="12" rx="6"/>'
        tx = X(b) + 12
        anchor = "start"
        if tx > 640:
            tx, anchor = X(a) - 12, "end"
        out += f'<text class="es-val{" now" if last else ""}" x="{tx:.1f}" y="{y - 12 if anchor == "end" else y + 5}" text-anchor="{anchor}">{lab}</text>'
    return f"""<figure class="es-figure">
      <svg viewBox="0 0 720 280" role="img" aria-label="Estimates of the age of the Earth over time, on a scale from 10 million to 10 billion years. Kelvin in 1862 estimated 20 to 400 million years, and in 1897 narrowed it to 20 to 40 million. Joly in 1899 estimated about 90 million from salt in the oceans. Holmes in 1913 found rocks at least 1.6 billion years old. Patterson in 1956 measured 4.55 billion years.">
        {out}
      </svg>
      <figcaption>How estimates of Earth&rsquo;s age changed. Each step on the scale is ten times the one before. Diagram: Teaching the Historical Sciences.</figcaption>
    </figure>"""


def clocks():
    """Two uranium clocks ticking at different rates."""
    x0, w = 250, 420

    def bar(y, parent, daughter, half, left, note):
        lw = w * left
        out = (f'<text class="ck-name" x="0" y="{y - 4}">{parent} &rarr; {daughter}</text>'
               f'<text class="ck-half" x="0" y="{y + 16}">Half-life: {half}</text>'
               f'<rect class="ck-u" x="{x0}" y="{y - 22}" width="{lw:.1f}" height="34"/>'
               f'<rect class="ck-pb" x="{x0 + lw:.1f}" y="{y - 22}" width="{w - lw:.1f}" height="34"/>'
               f'<text class="ck-note" x="{x0}" y="{y + 32}">{note}</text>')
        if lw > 80:
            out += f'<text class="ck-in light" x="{x0 + 10}" y="{y}">uranium</text>'
        out += f'<text class="ck-in" x="{x0 + lw + 10:.1f}" y="{y}">lead</text>'
        return out
    a = bar(56, "Uranium-238", "lead-206", "about 4.5 billion years", 0.494, "About half is left.")
    b = bar(140, "Uranium-235", "lead-207", "about 700 million years", 0.0113, "About 99 percent has become lead.")
    return f"""<figure class="ck-figure">
      <svg viewBox="0 0 720 190" role="img" aria-label="Two uranium clocks in one rock. After 4.55 billion years, about half of the uranium-238 has decayed to lead-206, but about 99 percent of the uranium-235 has decayed to lead-207.">
        <text class="ck-title" x="{x0}" y="16">After 4.55 billion years</text>
        {a}{b}
      </svg>
      <figcaption>Two clocks in one rock. Uranium-235 runs out much faster than uranium-238, so the ratio of lead-207 to lead-206 changes in a known way over time. Patterson used that ratio as his clock. Diagram: Teaching the Historical Sciences.</figcaption>
    </figure>"""


def snow():
    """Lead in Greenland snow, relative to ancient levels."""
    rows = [("About 800 BCE", 1, "1&times; (ancient ice)"), ("Mid-1960s", 200, "about 200&times;"), ("Late 1980s", 200 / 7.5, "about 27&times;")]
    x0, w = 150, 520
    out = ""
    for i, (lab, v, txt) in enumerate(rows):
        y = 40 + i * 50
        bw = max(w * v / 200, 3)
        out += (f'<text class="sn-lab" x="0" y="{y + 5}">{lab}</text>'
                f'<rect class="sn-bar{" peak" if v == 200 else ""}" x="{x0}" y="{y - 14}" width="{bw:.1f}" height="28"/>'
                + (f'<text class="sn-val in" x="{x0 + bw - 10:.1f}" y="{y + 5}" text-anchor="end">{txt}</text>' if v == 200 else f'<text class="sn-val" x="{x0 + bw + 10:.1f}" y="{y + 5}">{txt}</text>'))
    return f"""<figure class="sn-figure">
      <svg viewBox="0 0 720 170" role="img" aria-label="Lead in Greenland snow compared with ancient ice. By the mid-1960s it was about 200 times the ancient level. By the late 1980s, after leaded gasoline was cut back, it had fallen by about seven and a half times, to about 27 times the ancient level.">
        {out}
      </svg>
      <figcaption>Lead in Greenland snow, compared with ice from about 800 BCE. Approximate, from Murozumi, Chow, and Patterson (1969) and Boutron and colleagues (1991). Diagram: Teaching the Historical Sciences.</figcaption>
    </figure>"""


def build(page):
    alts = table(
        ["Explanation", "What it claims", "What it predicts"],
        [["Lead in people is natural", "Humans have always carried about this much lead. Today&rsquo;s levels are normal and safe. (Robert Kehoe, the lead industry&rsquo;s leading scientist)",
          "Ancient people and remote places should have about as much lead as people today. Lead in polar snow should not change much over time."],
         ["Most lead in people is pollution", "Mining, smelting, and above all leaded gasoline have raised lead far above natural levels. (Clair Patterson)",
          "Old ice and ancient bones should hold far less lead. Lead in snow should rise with the use of leaded gasoline, and fall if it is removed."]])

    body = f"""
    <h2>The puzzle</h2>
    <p>How old is the Earth? By 1900, scientists agreed it was very old, but their estimates ranged from tens of millions of years to billions. The problem is that no rock survives from the Earth&rsquo;s birth. The planet&rsquo;s surface has been melted, eroded, and recycled again and again. So how could anyone measure the age of something whose first chapter has been erased?</p>
    <p>In the late 1940s, a young chemist named Clair Patterson took on the problem. His adviser, Harrison Brown, told him it would be easy. It took Patterson years, and the answer led him to a second discovery that changed the air we all breathe.</p>
    {figure(CRATER, "The floor and walls of Meteor Crater in Arizona", "Meteor Crater, Arizona. Iron fragments of the meteorite that made it, the Canyon Diablo meteorite, became the key to Earth&rsquo;s age. USGS (public domain).")}

    <h2>The traces</h2>
    <ul>
      <li><strong>A meteorite from Meteor Crater.</strong> Iron fragments of the Canyon Diablo meteorite, which made Meteor Crater about 50,000 years ago. Patterson used small nodules of iron sulfide, called troilite, from inside the iron. Troilite holds almost no uranium, so the lead in it has not changed since the solar system formed. It is a sample of starting lead.</li>
      <li><strong>Two uranium clocks.</strong> Uranium-238 slowly decays into lead-206, with a half-life of about 4.5 billion years. Uranium-235 decays into lead-207 much faster, with a half-life of about 700 million years. The two clocks tick at different rates, so the mix of lead they leave behind records how much time has passed.</li>
      <li><strong>Lead everywhere.</strong> Patterson&rsquo;s samples kept showing far more lead than they should. Lead was in the air, the dust, the glassware, the chemicals, and even his own hair.</li>
      <li><strong>Lead from stony meteorites.</strong> Stony meteorites contain uranium, so their lead had picked up extra lead-206 and lead-207 over time. Plotted together with the iron meteorite, the samples fell on a single straight line, and the slope of that line gave their age.</li>
      <li><strong>Earth&rsquo;s own lead.</strong> Lead from modern ocean sediment, a mix of lead from across the Earth&rsquo;s surface, fell on the very same line as the meteorites.</li>
      <li><strong>Lead in Greenland snow.</strong> Snow piles up in yearly layers on the Greenland ice sheet. Patterson&rsquo;s team found that recent snow held about 200 times as much lead as ice that fell nearly 3,000 years ago.</li>
      <li><strong>Lead in ancient bones.</strong> Bones of people buried in Peru about 1,600 years ago held hundreds of times less lead than the bones of people living in the United States and England in the 1970s.</li>
    </ul>

    <h2>Competing explanations</h2>
    <p>The age of the Earth turned out to be the first half of the story. While cleaning lead out of his lab, Patterson became convinced that the lead in his samples, and in people, was pollution. The leading expert on lead and health disagreed. Their two explanations made different predictions about the past.</p>
    {alts}

    <h2>How the evidence came together</h2>
    <ol class="timeline">
      <li><span class="when">1862 to 1913: Clocks that kept changing</span>Lord Kelvin calculated how long a hot young Earth would take to cool, and got tens of millions of years. John Joly estimated about 90 million years from the salt in the oceans. Then radioactivity was discovered, and in 1913 Arthur Holmes used it to show that some rocks were at least 1.6 billion years old. By the 1940s, estimates based on lead had reached about 3 billion years, but they rested on bold assumptions.</li>
      <li><span class="when">1921 to 1923: Lead goes into gasoline</span>Thomas Midgley, working at General Motors, found that a lead compound, tetraethyl lead, stopped car engines from knocking. Leaded gasoline went on sale in 1923, and its use grew for the next fifty years.</li>
      <li><span class="when">Late 1940s: &ldquo;Duck soup&rdquo;</span>At the University of Chicago, Harrison Brown gave Patterson the job of measuring tiny amounts of lead in rock crystals. Brown expected it to be simple. Instead, Patterson&rsquo;s numbers were wildly wrong, because lead from the lab itself kept getting into his samples. He began building one of the first ultra-clean laboratories: scrubbed surfaces, filtered air, and specially purified chemicals.</li>
      <li><span class="when">1953 to 1956: The age of the Earth</span>At Caltech, working in his clean lab, Patterson measured lead from the Canyon Diablo meteorite and from stony meteorites. In 1956 he reported that meteorites have one age, about 4.55 billion years, give or take 70 million, and that three independent methods agreed. Because Earth&rsquo;s own lead fell on the same line, he concluded that the Earth and the meteorites formed at the same time. That age has held up ever since.</li>
      <li><span class="when">1960s: Where is all this lead coming from?</span>Patterson measured lead in seawater and mountain snow and found far more near the surface than deeper down, as if it were falling from the sky. In 1965 he argued that the air of the Northern Hemisphere held about 1,000 times the natural amount of lead, and pointed to leaded gasoline. Robert Kehoe, the lead industry&rsquo;s leading scientist, rejected the claim. In 1966 Senate hearings, Kehoe testified that there was no evidence leaded gasoline was a danger to public health.</li>
      <li><span class="when">1969 to 1979: Testing the past</span>If the lead was pollution, then older samples should be cleaner. In 1969, Patterson&rsquo;s team showed that lead in Greenland snow had risen about 200-fold since ancient times. In 1979, bones of ancient Peruvians showed hundreds of times less lead than modern bones.</li>
      <li><span class="when">1970s to 1996: Getting the lead out</span>The Clean Air Act of 1970 led the Environmental Protection Agency to begin phasing lead out of gasoline in the 1970s. The phase-out finished on January 1, 1996, when leaded gasoline was banned for cars and trucks in the United States.</li>
      <li><span class="when">After the phase-out: A prediction confirmed</span>If leaded gasoline was the main source, removing it should make the lead go away. It did. By the late 1980s, lead in Greenland snow had already fallen by about seven and a half times. In the United States, the average amount of lead in people&rsquo;s blood fell by more than 90 percent between the late 1970s and 2016.</li>
    </ol>
    {estimates()}
    {clocks()}
    {snow()}

    <h2>Reasoning at work</h2>
    <ul><li><strong>Placeholder:</strong> replaced by the strategy cards.</li></ul>

    <h2>What&rsquo;s still debated</h2>
    <ul>
      <li><strong>When exactly did Earth form?</strong> Patterson dated the material Earth is made of. The planet itself took tens of millions of years to build up, so scientists still work to pin down when it finished forming. The oldest grains in meteorites are about 4.57 billion years old. The oldest known crystals from Earth itself, tiny zircons from Western Australia, are about 4.4 billion years old.</li>
      <li><strong>How much lead is safe?</strong> The Centers for Disease Control and Prevention says no safe level of lead in children&rsquo;s blood has been identified. Researchers still study the effects of low levels of lead on health and learning.</li>
      <li><strong>Where is lead still coming from?</strong> Leaded gasoline is gone from cars, but lead remains in old paint, old water pipes, and soil near busy roads, and some small airplanes still burn leaded fuel.</li>
    </ul>
    <p class="callout"><strong>A common student idea.</strong> Many students think scientists use carbon dating to find the age of the Earth. Carbon-14 has a half-life of only about 5,730 years, so it works only for things up to about 50,000 years old, and only for things that were once alive. Dating rocks billions of years old takes elements with much longer half-lives, like uranium.</p>

    <h2>In the classroom</h2>
    <p><strong>Driving question:</strong> &ldquo;How can we figure out how old the Earth is if no rock survives from its birth?&rdquo;</p>
    <ol>
      <li>Ask students how they would find the age of something with no birth certificate. Collect their ideas, then share Kelvin&rsquo;s cooling estimate and ask what he might have missed.</li>
      <li>Model radioactive decay with a half-life activity (pennies or two-sided counters work well). Then run two &ldquo;clocks&rdquo; at different rates and ask how the pair could tell time.</li>
      <li>Introduce the meteorite. Why would a piece of space rock tell us about the Earth? What do we have to assume?</li>
      <li>Tell the contamination story. Ask: what would happen to an age measurement if extra lead got into the sample? Have students design ways to keep a sample clean.</li>
      <li>Shift to the second question. Present the two explanations for lead in people, and have students predict what old ice and ancient bones should show under each. Then reveal the evidence, including what happened after leaded gasoline was removed.</li>
    </ol>

    <h2>Sources</h2>
    <ul class="sources">
      <li>Boutron, C. F., G&ouml;rlach, U., Candelone, J.-P., Bolshov, M. A., &amp; Delmas, R. J. (1991). Decrease in anthropogenic lead, cadmium and zinc in Greenland snows since the late 1960s. <em>Nature, 353</em>, 153&ndash;156.</li>
      <li>Dignam, T., Kaufmann, R. B., LeStourgeon, L., &amp; Brown, M. J. (2019). Control of lead sources in the United States, 1970&ndash;2017: Public health progress and current challenges to eliminating lead exposure. <em>Journal of Public Health Management and Practice, 25</em>(Suppl. 1), S13&ndash;S22. (Free to read.)</li>
      <li>Ericson, J. E., Shirahata, H., &amp; Patterson, C. C. (1979). Skeletal concentrations of lead in ancient Peruvians. <em>New England Journal of Medicine, 300</em>(17), 946&ndash;951.</li>
      <li>Murozumi, M., Chow, T. J., &amp; Patterson, C. (1969). Chemical concentrations of pollutant lead aerosols, terrestrial dusts and sea salts in Greenland and Antarctic snow strata. <em>Geochimica et Cosmochimica Acta, 33</em>, 1247&ndash;1294.</li>
      <li>Needleman, H. L. (1998). Clair Patterson and Robert Kehoe: Two views of lead toxicity. <em>Environmental Research, 78</em>, 79&ndash;85.</li>
      <li>Patterson, C. (1956). Age of meteorites and the earth. <em>Geochimica et Cosmochimica Acta, 10</em>, 230&ndash;237.</li>
      <li>Patterson, C. C. (1965). Contaminated and natural lead environments of man. <em>Archives of Environmental Health, 11</em>, 344&ndash;360.</li>
      <li>Patterson, C. C. (1997). Duck soup and lead [oral history, edited]. <em>Engineering &amp; Science, 60</em>(1). Caltech. (Free to read.)</li>
      <li>Tilton, G. R. (1998). Clair Cameron Patterson, 1922&ndash;1995. <em>Biographical Memoirs of the National Academy of Sciences.</em> (Free to read.)</li>
      <li>U.S. Environmental Protection Agency. (1996, January 29). EPA takes final step in phaseout of leaded gasoline [Press release].</li>
    </ul>
    <p class="credit">Image credits: Section of the GISP2 Greenland ice core showing yearly layers (banner), Anthony Gow, U.S. Army Corps of Engineers and NOAA (public domain). Meteor Crater floor, USGS (public domain). Diagrams: Teaching the Historical Sciences.</p>
"""
    case(page, "age-of-earth", "How old is the Earth?",
         "A meteorite from Meteor Crater, a laboratory full of lead, and the chemist who dated the planet and then took on the lead industry.",
         HERO,
         "A glowing section of an ice core, with light and dark bands marking yearly layers of snow",
         [("The question", "How old is the Earth, and where did all the lead come from?"),
          ("The answer", "About 4.5 billion years; most of the lead in people and the environment came from human activity, especially leaded gasoline"),
          ("Main fields", "Geochemistry, nuclear chemistry, environmental science, public health"),
          ("Best for", "High school chemistry or Earth science"),
          ("NGSS", "HS-PS1-8, HS-ESS1-6, HS-ESS3-4")],
         body, "How Clair Patterson measured the age of the Earth with lead from a meteorite, discovered lead pollution everywhere, and how to teach the case.",
         hero_caption="A section of the Greenland ice core, lit from below. Each pair of light and dark bands is one year of snow. Patterson&rsquo;s team read the history of lead pollution in layers like these. Photo: Anthony Gow, U.S. Army Corps of Engineers and NOAA (public domain).")
