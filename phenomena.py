"""Phenomena page: short entries grouped by school subject, details in a pop-up."""
import math, random
from pathlib import Path

IMG = Path(__file__).parent / "assets/img/phenomena"

STRATS = {"hypotheses": "Multiple working hypotheses", "abduction": "Abduction", "analogy": "Reasoning from analogy",
          "consilience": "Consilience of evidence", "retrodiction": "Retrodiction",
          "narrative": "Narrative reasoning", "models": "Model-based inference"}

FIELDS = [("biology", "Biology", "Fossils, bodies, and genes as records of life&rsquo;s past."),
          ("chemistry", "Chemistry", "Elements and isotopes that carry clues about what happened."),
          ("earth-space", "Earth and space science", "Rocks, layers, and light from a changing planet and universe."),
          ("physics", "Physics", "Motion, energy, and decay as ways to read the past.")]

PHENOMENA = [
 dict(slug="egg-thief", field="biology", title="A dinosaur on a nest of eggs", codes="LS1.B, LS4.A", img="nest.svg",
  alt="Drawing of long fossil eggs lying in a ring in red sandstone, with a few ribs and backbones on top",
  credit="Drawing, not to scale.",
  q="What was this dinosaur doing when it died?",
  what=["In 1923, fossil hunters in Mongolia&rsquo;s Gobi Desert found a new kind of dinosaur lying on top of about 15 long, narrow eggs. It had a toothless beak and died about 75 million years ago.",
        "The most common dinosaur nearby was <em>Protoceratops</em>, a plant-eater about the size of a sheep. The team assumed the eggs belonged to it. So why was a different animal on the nest?"],
  ideas=["It was stealing the eggs.", "It was sitting on its own eggs.", "The animal and the eggs ended up together by chance."],
  known=["In 1924 the animal was named <em>Oviraptor</em>, or &ldquo;egg thief.&rdquo; The name fit the evidence people had. But no one had seen inside the eggs.",
         "In 1993, a team at another Gobi site found the same kind of egg with a tiny skeleton inside. It wasn&rsquo;t a <em>Protoceratops</em>. It was a close relative of <em>Oviraptor</em>. Skeletons of related dinosaurs were also found sitting on nests, with their arms spread over the eggs. The &ldquo;thief&rdquo; was most likely a parent.",
         "<strong>Still open:</strong> whether the parent on the nest was the mother or the father."],
  strategies=["hypotheses", "retrodiction"],
  links=[("https://www.amnh.org/explore/ology/ology-cards/019-oviraptor-philoceratops", "Who are you calling an egg thief?", "American Museum of Natural History, student card"),
         ("https://embryo.asu.edu/pages/oviraptor-philoceratops-dinosaurs", "Oviraptor philoceratops dinosaurs", "Embryo Project, Arizona State University")]),
 dict(slug="coral-calendar", field="earth-space", title="Too many lines on a fossil coral", codes="ESS1.B, ESS1.C", img="coral.svg",
  alt="Drawing of a horn-shaped fossil coral with thick bands, and a close-up of the fine lines between two bands",
  credit="Drawing, not to scale.",
  q="Why would an ancient coral have about 400 growth lines for each year instead of about 365?",
  what=["Some corals keep a diary. They add a thin line of skeleton each day and a thicker band each year. Count the thin lines between two thick bands on a living coral, and you get about 360, close to the number of days in a year.",
        "In 1963, paleontologist John Wells reported counts from corals that lived more than 380 million years ago. He found about 400 lines in each yearly band."],
  ideas=["The year was longer back then.", "The days were shorter, so more of them fit in a year.", "Ancient corals grew differently, or the lines aren&rsquo;t daily."],
  known=["The best explanation is that days were shorter. There&rsquo;s no sign that Earth&rsquo;s trip around the Sun has changed much, so 400 days in a year means days of about 22 hours.",
         "Physicists had already predicted this for a different reason. The Moon&rsquo;s pull on the oceans creates tides, and the tides act like a weak brake on Earth&rsquo;s spin. Two separate lines of evidence, fossils and physics, pointed the same way.",
         "<strong>Still open:</strong> exactly how long the day was. The lines are hard to count, and not every fine line on a coral marks one day."],
  strategies=["analogy", "consilience"],
  links=[("https://www.digitalatlasofancientlife.org/learn/cnidaria/anthozoa/rugosa/", "Rugose corals", "Digital Atlas of Ancient Life, with 3D fossils to turn and zoom"),
         ("https://priweb.org/blog-post/john-wells-and-coral-geochronometry", "John W. Wells and coral geochronometry", "Paleontological Research Institution")]),
 dict(slug="missing-uranium", field="chemistry", title="The mine with missing uranium", codes="PS1.C", img="uranium.svg",
  alt="Drawing of tilted rock layers with dark pockets of ore, and two labels: uranium-235 everywhere else, 0.720 percent; at Oklo, 0.717 percent",
  credit="Drawing, not to scale.",
  q="Where did the uranium-235 go?",
  what=["Uranium comes in more than one form, or isotope. In natural uranium, a rare one called uranium-235 always makes up the same share: 0.720 percent. That&rsquo;s true across Earth&rsquo;s crust, in Moon rocks, and in meteorites.",
        "In 1972, a worker at a nuclear fuel plant in France tested ore from the Oklo mine in Gabon, in Africa. It had 0.717 percent. That sounds tiny, but it alarmed officials, because uranium-235 can be used to make bombs. When scientists tested more of the ore, about 200 kilograms seemed to be missing from one part of the mine."],
  ideas=["The measurement was wrong.", "Someone took it, or mixed in used nuclear fuel.", "Something in the ground used it up."],
  known=["The ore was natural, and it held the leftovers of nuclear fission: lighter elements made when uranium atoms split. The best explanation is that about two billion years ago, parts of the deposit became natural nuclear reactors. The missing uranium-235 had been used up as fuel.",
         "Could that happen in rock? Uranium-235 decays faster than ordinary uranium, so there was more of it back then: about 3 percent, close to the level in modern reactor fuel. Water seeping through the ore helped keep the reaction going. When the water boiled away, the reaction stopped until the rock cooled and water returned.",
         "<strong>Worth telling students:</strong> scientists had suggested in the 1950s that natural reactors were possible, years before anyone found one."],
  strategies=["abduction", "retrodiction"],
  links=[("https://www.scientificamerican.com/blog/guest-blog/natures-nuclear-reactors-the-2-billion-year-old-natural-fission-reactors-in-gabon-western-africa/", "Nature&rsquo;s nuclear reactors", "Scientific American guest blog"),
         ("https://iaea.org/node/51357", "The Oklo natural reactor", "International Atomic Energy Agency")]),
 dict(slug="tree-ring-spike", field="physics", title="A strange year in the tree rings", codes="PS1.C, ESS1.A", img="../remote/wiki-tree-rings.jpg",
  alt="The cut end of a log in a forest, showing dozens of growth rings",
  credit="A recently cut log, not one of the trees in the study. Photo: Arnoldius, via Wikimedia Commons (CC BY-SA 2.5).",
  q="What happened to Earth in the year 774 or 775?",
  what=["Trees add a ring each year, and each ring locks in carbon from that year&rsquo;s air. A little of it is radioactive carbon-14, which forms when high-energy radiation from space hits the upper atmosphere.",
        "In 2012, physicist Fusa Miyake and her team measured carbon-14 in old Japanese cedars, almost ring by ring. Between 774 and 775 it jumped by about 1.2 percent, roughly 20 times the usual change from year to year. The same jump later turned up in trees from around the world."],
  ideas=["A star exploded nearby.", "The Sun had a huge outburst.", "Something odd happened to those trees, not to the whole planet."],
  known=["Something sent a burst of high-energy radiation at Earth. Trees on different continents recorded it, and so did ice in the Arctic and Antarctica, which holds a different radioactive element, beryllium-10, from the same time.",
         "Miyake&rsquo;s team first argued that neither a solar flare nor a nearby exploding star was likely. As more evidence came in, most researchers came to favor the Sun: an outburst far larger than any measured in modern times.",
         "<strong>Still open:</strong> what the Sun actually did. A 2022 study questioned whether one giant flare fits the data and suggested a longer storm."],
  strategies=["hypotheses", "consilience"],
  links=[("https://theconversation.com/radioactive-traces-in-tree-rings-reveal-earths-history-of-unexplained-radiation-storms-193080", "Radioactive traces in tree rings", "The Conversation, by a member of the 2022 study team"),
         ("https://lighthouse.mq.edu.au/article/2026/august-2026/how-ancient-trees-are-warning-us-about-the-next-enormous-solar-storm", "How ancient trees are warning us about the next enormous solar storm", "Macquarie University")]),

 dict(slug="missing-chromosomes", field="biology", title="The missing pair of chromosomes", codes="LS3.A, LS4.A", img="chromosomes.svg",
  alt="Drawing of two sets of chromosome pairs: 24 pairs labeled chimpanzee, gorilla, orangutan, and 23 pairs labeled human",
  credit="Simplified drawing. Real chromosomes vary much more in size and shape.",
  q="Why do humans have one pair fewer than the other great apes?",
  what=["Chimpanzees, gorillas, and orangutans all have 48 chromosomes, or 24 pairs. Humans have 46, or 23 pairs. Other evidence says we share an ancestor with these apes.",
        "Losing a whole pair of chromosomes would mean losing a great many genes, which is usually fatal. So where did the other pair go?"],
  ideas=["Humans lost a pair, and somehow survived.", "The other apes each gained a pair.", "Two chromosomes joined into one."],
  known=["If two chromosomes had joined end to end, the joined one should carry clues. Chromosomes have special DNA at their tips, called telomeres, and one pinched spot, called a centromere. So look for leftover tip DNA in the middle, and signs of a second centromere.",
         "Human chromosome 2 has both. In 1991, researchers reported the tip DNA, with two ends meeting head to head, right where a join would put it. The rest of the chromosome also lines up with two separate chromosomes in the other apes. No pair was lost. Two became one.",
         "<strong>Still open:</strong> exactly how the extra centromere was shut down or removed."],
  strategies=["consilience", "retrodiction"],
  links=[("https://www.mun.ca/biology/scarr/Human_Ape_chromosomes.htm", "Chromosomal differences between humans and great apes", "Memorial University, with a side-by-side picture"),
         ("https://pmc.ncbi.nlm.nih.gov/articles/PMC52649", "Origin of human chromosome 2", "the original 1991 paper, free to read")]),
 dict(slug="striped-rocks", field="chemistry", title="Rocks with rusty stripes", codes="PS1.B, ESS2.E", img="bands.svg",
  alt="Drawing of a rock face with wavy red and dark gray stripes",
  credit="Drawing, not to scale.",
  q="How did so much iron end up in stripes on the seafloor?",
  what=["Some of the oldest rocks on Earth are striped. Layers rich in iron alternate with layers that have very little. They&rsquo;re called banded iron formations, and in places the layers run for kilometers. Much of the iron we mine comes from them.",
        "They formed on the floor of ancient oceans, and most of the largest are around 2.5 billion years old. Here&rsquo;s the puzzle: today&rsquo;s oceans hold almost no dissolved iron, and rocks like these are very rare in later times."],
  ideas=["Iron-rich mud washed in from land, again and again.", "Volcanoes added the iron in bursts.", "Something in the water turned dissolved iron into solid rust."],
  known=["Iron dissolves in water that has no oxygen. Add oxygen, and it turns into solid minerals, much like rust, and sinks. The early oceans had little oxygen and a lot of dissolved iron.",
         "In the usual explanation, tiny living things called cyanobacteria began making oxygen by photosynthesis. The oxygen reacted with the iron, and the iron settled to the seafloor. Once most of the iron was used up, oxygen could build up in the air. The rocks are a record of life changing the planet.",
         "<strong>Still open:</strong> a good deal. Scientists still debate what made the stripes, and how much of the iron was changed by oxygen and how much by microbes directly."],
  strategies=["abduction", "models"],
  links=[("https://nhm.ac.uk/discover/the-heavy-metal-rock-bands-charting-life-on-early-earth.html", "The heavy metal rock bands charting life on early Earth", "Natural History Museum, London"),
         ("https://www.amnh.org/exhibitions/permanent/planet-earth/how-has-the-earth-evolved/banded-iron-formation", "Banded iron formation", "American Museum of Natural History")]),
 dict(slug="everest-fossils", field="earth-space", title="Sea creatures on top of the world", codes="ESS1.C, ESS2.B", img="everest.svg",
  alt="Drawing of a snowy mountain with tilted rock layers, and a close-up of shell and sea lily fragments from the top layer",
  credit="Drawing, not to scale.",
  q="How did sea animals get to the top of Mount Everest?",
  what=["The top of Mount Everest is gray limestone. Under a microscope, it shows broken pieces of sea animals: trilobites, sea lilies, and small shelled creatures. They lived about 470 million years ago.",
        "The summit is more than 8,800 meters above the sea, and hundreds of kilometers from the nearest coast."],
  ideas=["The sea was once deep enough to cover the mountain.", "Someone or something carried the fossils up.", "The seafloor itself was lifted up."],
  known=["The fossils aren&rsquo;t lying on the mountain. They&rsquo;re part of the rock. Limestone like this forms today in shallow, sunlit seas, so the summit began as a seafloor, off the coast of what is now India.",
         "Much later, India moved north and ran into Asia. The collision began roughly 50 to 60 million years ago. It folded, stacked, and lifted the old seafloor to make the Himalayas. The mountain is far younger than the rock at its top.",
         "<strong>Still open:</strong> exactly when the collision began, and how it unfolded."],
  strategies=["analogy", "narrative"],
  links=[("https://montana.edu/everest/facts/summit-limestone.html", "Summit limestone", "Montana State University"),
         ("https://eos.org/features/how-to-build-the-worlds-highest-mountain", "How to build the world&rsquo;s highest mountain", "Eos, American Geophysical Union")]),
 dict(slug="moving-rocks", field="physics", title="The rocks that moved by themselves", codes="PS2.A, ESS2.C", img="playa.svg",
  alt="Drawing of rocks on a flat, cracked lakebed, each at the end of a long track",
  credit="Drawing, not to scale.",
  q="What pushed these heavy rocks across a flat desert floor?",
  what=["Racetrack Playa is a dry lakebed in Death Valley, California. Hundreds of rocks sit on it, some as heavy as 320 kilograms. Behind many of them are long tracks in the dried mud, as if they had been dragged. Nothing around them shows what did the dragging.",
        "People have puzzled over the tracks for about a century. The rocks can sit still for ten years or more, and no one had ever seen one move."],
  ideas=["Strong winds blew them when the mud was slick.", "Ice carried or pushed them.", "People or animals moved them as a prank."],
  known=["In 2013, researchers had tracking units in rocks on the lakebed when a few inches of water covered it and froze overnight. In the morning sun, the ice broke into big floating sheets, less than a quarter inch thick. A light breeze pushed the ice, and the ice pushed the rocks through the soft mud. They saw it happen.",
         "A thin sheet of ice doesn&rsquo;t look strong enough, but it&rsquo;s wide. The wind pushes on a large area, and the wet mud is slippery. Some earlier ideas had called for thick ice or very strong winds. Neither was needed.",
         "<strong>Worth asking students:</strong> does seeing it happen once explain all the older tracks? What would you look for?"],
  strategies=["hypotheses", "analogy"],
  links=[("https://www.nps.gov/deva/learn/news/racetrack.htm", "Mysterious sailing stones seen in action", "National Park Service"),
         ("https://www.npr.org/2014/08/28/343681708/an-icy-solution-to-the-mystery-of-the-slithering-stones", "An icy solution to the mystery of the slithering stones", "NPR, audio and transcript")]),
 dict(slug="magnetic-stripes", field="physics", title="Zebra stripes on the seafloor", codes="PS2.B, ESS2.B", img="stripes.svg",
  alt="Drawing of a seafloor map with dark and light stripes that mirror each other on both sides of a red ridge line",
  credit="Simplified drawing. Real maps are less regular.",
  q="Why is the seafloor magnetized in stripes that match on both sides of a ridge?",
  what=["In the 1950s, ships towing magnetic sensors found something no one expected. The rock of the ocean floor has a striped magnetic pattern, like a zebra. In some stripes the magnetism adds to Earth&rsquo;s field. In the next, it works against it.",
        "Later maps showed something stranger. On each side of an undersea mountain ridge, the stripes are mirror images."],
  ideas=["The stripes are different kinds of rock.", "Earth&rsquo;s magnetic field got stronger and weaker over time.", "Earth&rsquo;s magnetic field flipped, and the rock kept a record."],
  known=["Lava holds tiny magnetic minerals. As it cools, they line up with Earth&rsquo;s magnetic field and lock in place. Rocks on land had already shown that the field flips now and then, so that north becomes south.",
         "In 1963, Fred Vine and Drummond Matthews put the pieces together. New seafloor forms at the ridge, records the field, then splits and moves away on both sides. Each flip starts a new pair of stripes. Lawrence Morley in Canada had the same idea, but journals had turned his paper down as too speculative.",
         "The stripes became some of the strongest evidence that the seafloor spreads and the continents move."],
  strategies=["consilience", "models"],
  links=[("https://pubs.usgs.gov/gip/dynamic/stripes.html", "Magnetic stripes and isotopic clocks", "U.S. Geological Survey"),
         ("https://geolsoc.org.uk/Plate-Tectonics/Chap1-Pioneers-of-Plate-Tectonics/Vine-and-Matthews", "Frederick Vine and Drummond Matthews", "The Geological Society, London")]),
]


def draw_uranium():
    r = random.Random(7); o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 560" font-family="Archivo, Helvetica, Arial, sans-serif"><rect width="900" height="560" fill="#b9855a"/><g transform="rotate(-14 450 280)">']
    y = -200
    for c, h in zip(["#c99a6b","#a8744c","#d3ab7d","#b9855a","#8f6243","#cda274","#a8744c","#c4925f","#9c6b47","#d3ab7d"], [90,55,75,60,150,60,80,55,90,200]):
        o.append(f'<rect x="-200" y="{y}" width="1300" height="{h+1}" fill="{c}"/>')
        if c == "#8f6243": oy = y+h/2
        y += h
    for _ in range(500):
        o.append(f'<circle cx="{r.uniform(-150,1050):.0f}" cy="{r.uniform(-150,720):.0f}" r="{r.uniform(.8,2.6):.1f}" fill="#5f3f2a" opacity=".3"/>')
    for cx, w, k in [(120,120,40),(430,150,48),(760,110,38)]:
        o.append(f'<path d="M{cx-w} {oy+6:.0f}Q{cx-w*.5:.0f} {oy-k*1.7:.0f} {cx+w*.2:.0f} {oy-k:.0f}T{cx+w} {oy:.0f}Q{cx+w*.4:.0f} {oy+k*1.8:.0f} {cx-w*.2:.0f} {oy+k:.0f}T{cx-w} {oy+6:.0f}Z" fill="#23262a"/>')
        for _ in range(16):
            o.append(f'<circle cx="{cx+r.uniform(-w*.55,w*.55):.0f}" cy="{oy+r.uniform(-k*.55,k*.55):.0f}" r="{r.uniform(2,6):.1f}" fill="#d8b23c"/>')
    o.append('</g>')
    for x, a, b in [(150, "Everywhere else", "0.720%"), (480, "Oklo", "0.717%")]:
        o.append(f'<rect x="{x}" y="318" width="270" height="118" fill="#fff"/><text x="{x+135}" y="354" text-anchor="middle" font-size="24" fill="#4b5860">{a}</text><text x="{x+135}" y="414" text-anchor="middle" font-size="54" font-weight="700" fill="#1f2a30">{b}</text>')
    return "".join(o) + "</svg>"


# Cards that open a full case page. Questions match the case finder; titles avoid giving away the answer.
CASES = [
 ("biology", "whales", "Whales with legs", "Why do some ancient whale fossils have legs?", "LS4.A", "remote/wiki-pakicetus-mounted-cast-lacm.jpg"),
 ("biology", "marsupial-lion", "A skull full of strange teeth", "How can we tell how an animal hunted when no one has ever seen one alive?", "LS2.A, LS4.A", "remote/wiki-thylacoleo-skull-museums-victoria.jpg"),
 ("biology", "mitochondria", "DNA in an unexpected place", "Why do tiny parts of your cells carry their own DNA?", "LS1.A, LS4.A", "remote/wiki-mitochondria-mammalian-lung-tem.jpg"),
 ("chemistry", "age-of-earth", "How old is the Earth?", "How can a meteorite and a lab with no dust tell us the age of the Earth?", "PS1.C, ESS1.C", "remote/wiki-gisp2-ice-core-1837m.jpg"),
 ("earth-space", "cascadia", "The ghost forest", "Why did a whole forest die standing up, all at the same time?", "ESS2.A, ESS3.B", "remote/usgs-trees.jpg"),
 ("earth-space", "scablands", "Waterfalls with no water", "Why does dry eastern Washington have giant ripples and waterfalls with no water?", "ESS2.A, ESS2.C", "remote/usgs-gc19.jpg"),
 ("earth-space", "meteor-crater", "A hole in the desert", "What could punch a hole almost a mile wide in a flat desert?", "ESS1.C, ESS2.A", "remote/usgs-hwb00352.jpg"),
 ("earth-space", "dinosaurs", "A thin layer of clay", "Why is a thin layer of clay full of a metal that is rare on Earth?", "ESS1.C, LS4.C", "remote/fhwa-82357-f1a-k-pg-boundary-with-hand-for-scale.jpg"),
 ("physics", "big-bang", "A glow across the whole sky", "Why does the whole sky glow with faint microwaves?", "PS4.B, ESS1.A", "wmap-9yr-microwave-sky.jpg"),
]


def draw_nest():
    r = random.Random(4); o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 560"><rect width="900" height="560" fill="#c98d62"/>']
    for _ in range(420):
        o.append(f'<circle cx="{r.uniform(0,900):.0f}" cy="{r.uniform(0,560):.0f}" r="{r.uniform(.8,3.2):.1f}" fill="{r.choice(["#a96d46","#e0ad82","#8f5838"])}" opacity=".5"/>')
    o.append('<ellipse cx="450" cy="285" rx="345" ry="235" fill="#a76a45" opacity=".55"/><ellipse cx="450" cy="280" rx="150" ry="95" fill="#d09a70"/>')
    n = 14
    for i in range(n):
        a = 2*math.pi*i/n + r.uniform(-.05,.05); x, y = 450+235*math.cos(a), 282+158*math.sin(a)
        d = math.degrees(math.atan2(158*math.sin(a), 235*math.cos(a))) + r.uniform(-7,7)
        o.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({d:.0f})"><ellipse cx="4" cy="8" rx="76" ry="29" fill="#6f4029" opacity=".55"/><ellipse rx="74" ry="27" fill="#e9dcc3" stroke="#6b4a35" stroke-width="2"/>')
        for k in (-15,-7,1,9,17):
            w = 70*math.sqrt(1-(k/27)**2)*.88
            o.append(f'<path d="M{-w:.0f} {k}Q0 {k*1.25:.0f} {w:.0f} {k}" fill="none" stroke="#b79f7c" stroke-width="2" stroke-dasharray="{r.randint(9,20)} {r.randint(4,8)}"/>')
        o.append(f'<path d="M{r.randint(-40,-10)} -25l12 14 -7 11 15 13" fill="none" stroke="#7a5a42" stroke-width="2"/></g>')
    # part of a backbone with ribs
    pts = [(330+i*21, 268+26*math.sin(i/3.2)) for i in range(12)]
    for i, (x, y) in enumerate(pts[1:10]):
        L = 74 - abs(i-4)*8
        for s in (-1, 1):
            o.append(f'<path d="M{x:.0f} {y:.0f}q{-6+i} {s*L*.55:.0f} {-24+i*2} {s*L:.0f}" fill="none" stroke="#5e4332" stroke-width="10" stroke-linecap="round"/><path d="M{x:.0f} {y:.0f}q{-6+i} {s*L*.55:.0f} {-24+i*2} {s*L:.0f}" fill="none" stroke="#f3ead6" stroke-width="6" stroke-linecap="round"/>')
    for x, y in pts:
        o.append(f'<rect x="{x-9:.0f}" y="{y-11:.0f}" width="17" height="22" rx="6" fill="#f3ead6" stroke="#5e4332" stroke-width="2"/>')
    return "".join(o) + "</svg>"


def draw_coral():
    # curved horn: centre line is an arc, radius grows from tip to cup
    def P(t):
        a = math.radians(200 - 95*t); return 470+330*math.cos(a), 470-330*math.sin(a)
    def edge(t, s):
        x, y = P(t); x2, y2 = P(t+.002); L = math.hypot(x2-x, y2-y); nx, ny = -(y2-y)/L, (x2-x)/L
        w = 8 + 100*t**.8 + 5*math.sin(t*2*math.pi*7); return x+s*w*nx, y+s*w*ny
    T = [i/140 for i in range(141)]
    f = lambda q: " ".join(f"{x:.1f},{y:.1f}" for x, y in q)
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 560"><rect width="900" height="560" fill="#3e4a5c"/>']
    o.append(f'<polygon points="{f([edge(t,1) for t in T]+[edge(t,-1) for t in reversed(T)])}" fill="#d5c6a6" stroke="#1f2a30" stroke-width="3"/>')
    def ring(t, w, c):
        (x1,y1),(x2,y2) = edge(t,1), edge(t,-1); mx,my = P(max(t-.035-.05*t,0))
        o.append(f'<path d="M{x1:.1f} {y1:.1f}Q{mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{c}" stroke-width="{w}"/>')
    for i in range(4, 98): ring(i/98, .9, "#96835f")
    for i in range(1, 7): ring((i+.75)/7, 5, "#7b6746")
    (x1,y1),(x2,y2) = edge(1,1), edge(1,-1); cx,cy=(x1+x2)/2,(y1+y2)/2
    ang = math.degrees(math.atan2(y2-y1,x2-x1)); R = math.hypot(x2-x1,y2-y1)/2
    o.append(f'<g transform="translate({cx:.0f} {cy:.0f}) rotate({ang:.0f})"><ellipse rx="{R:.0f}" ry="34" fill="#8d7a58" stroke="#1f2a30" stroke-width="3"/>')
    for k in range(36):
        a = 2*math.pi*k/36; o.append(f'<path d="M{R*.3*math.cos(a):.0f} {10*math.sin(a):.0f}L{R*.95*math.cos(a):.0f} {32*math.sin(a):.0f}" stroke="#e6dabd" stroke-width="2"/>')
    o.append('</g>')
    # close-up
    sx, sy = P(.55)
    o.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="30" fill="none" stroke="#fff" stroke-width="4"/><path d="M{sx+28:.0f} {sy+12:.0f}L508 335" stroke="#fff" stroke-width="3"/>')
    o.append('<clipPath id="c"><circle cx="660" cy="350" r="165"/></clipPath><g clip-path="url(#c)"><rect x="490" y="180" width="340" height="340" fill="#d5c6a6"/>')
    r = random.Random(2)
    for i in range(44):
        y = 184+i*8; o.append(f'<path d="M490 {y+r.uniform(-1,1):.1f}Q660 {y+22+r.uniform(-1.5,1.5):.1f} 830 {y}" fill="none" stroke="#96835f" stroke-width="{r.uniform(1.6,2.8):.1f}"/>')
    for y in (232, 436): o.append(f'<path d="M490 {y}Q660 {y+22} 830 {y}" fill="none" stroke="#7b6746" stroke-width="15"/>')
    o.append('</g><circle cx="660" cy="350" r="165" fill="none" stroke="#fff" stroke-width="5"/>')
    return "".join(o) + "</svg>"


SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 560" font-family="Archivo, Helvetica, Arial, sans-serif">'


def draw_chromosomes():
    o = [SVG, '<rect width="900" height="560" fill="#24435c"/>']
    for x0, n, lab in [(55, 24, "Other great apes: 24 pairs"), (485, 23, "Humans: 23 pairs")]:
        o.append(f'<text x="{x0+180}" y="118" text-anchor="middle" font-size="27" font-weight="700" fill="#fff">{lab}</text>')
        for i in range(n):
            x, y = x0+(i % 8)*48, 150+(i//8)*100; L = 74-(i//8)*16-(i % 8)*1.2
            for dx in (0, 17):
                o.append(f'<rect x="{x+dx}" y="{y}" width="12" height="{L*.4:.0f}" rx="6" fill="#f0c9a0"/><rect x="{x+dx}" y="{y+L*.4+1:.0f}" width="12" height="{L*.6:.0f}" rx="6" fill="#f0c9a0"/><rect x="{x+dx}" y="{y+L*.62:.0f}" width="12" height="6" fill="#c0704f"/><rect x="{x+dx}" y="{y+L*.2:.0f}" width="12" height="4" fill="#c0704f"/>')
    o.append('<path d="M450 95V440" stroke="#6d8aa0" stroke-width="2"/>')
    return "".join(o) + "</svg>"


def draw_bands():
    r = random.Random(3); o = [SVG, '<rect width="900" height="560" fill="#7d2e24"/>']; y = -60; k = 0
    cols = ["#8f3527", "#3c3f45", "#b04a33", "#2d3036", "#9c3f2c", "#5a5d63"]
    f = lambda x, y: y + 24*math.sin(x/125+.6) + 11*math.sin(x/52+y/140) + x*.05
    while y < 640:
        h = r.choice([7, 11, 16, 24, 34]); xs = range(0, 921, 20)
        top = " ".join(f"{x},{f(x,y):.1f}" for x in xs); bot = " ".join(f"{x},{f(x,y+h)+1:.1f}" for x in reversed(xs))
        o.append(f'<polygon points="{top} {bot}" fill="{cols[k%6]}"/>'); y += h; k += 1
    for _ in range(260):
        x, yy = r.uniform(0, 900), r.uniform(0, 560); o.append(f'<path d="M{x:.0f} {yy:.0f}h{r.uniform(8,40):.0f}" stroke="#fff" opacity=".1"/>')
    return "".join(o) + "</svg>"


def draw_everest():
    o = [SVG, '<rect width="900" height="560" fill="#8fb7d3"/><polygon points="0,420 130,300 240,390 330,330 900,470 900,560 0,560" fill="#6f8fa8"/>',
         '<clipPath id="m"><polygon points="20,560 150,410 215,360 300,215 345,170 390,120 425,165 470,205 560,330 640,390 790,560"/></clipPath><g clip-path="url(#m)"><rect width="900" height="560" fill="#6b6460"/>']
    for y, h, c in [(60, 130, "#b9b8b2"), (190, 34, "#d9b869"), (224, 80, "#857b74"), (304, 60, "#6b6460"), (364, 90, "#7c716a"), (454, 180, "#5a5350")]:
        o.append(f'<polygon points="0,{y+45} 900,{y-65} 900,{y+h-64} 0,{y+h+46}" fill="{c}"/>')
    o.append('<path d="M390 120L345 170 300 215 215 360 150 410 20 560H120L235 420 290 350 330 270 372 250Z" fill="#fff" opacity=".8"/><path d="M425 165l25 95 60 70 40 120 60 110h40l-60-140-75-110-40-90z" fill="#fff" opacity=".55"/></g>')
    o.append('<path d="M405 148L548 190" stroke="#fff" stroke-width="4"/><circle cx="398" cy="146" r="15" fill="none" stroke="#fff" stroke-width="4"/><clipPath id="z"><circle cx="685" cy="240" r="145"/></clipPath><g clip-path="url(#z)"><rect x="530" y="90" width="320" height="310" fill="#a5a49d"/>')
    r = random.Random(5)
    for _ in range(170):
        o.append(f'<circle cx="{r.uniform(535,835):.0f}" cy="{r.uniform(95,390):.0f}" r="{r.uniform(2,6):.1f}" fill="{r.choice(["#8c8b84","#bdbcb4","#77766f"])}"/>')
    for x, y, q in [(625, 170, 24), (755, 200, 19), (640, 320, 18), (720, 335, 27), (585, 255, 15)]:  # sea lily stem pieces
        o.append(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#efe9d8" stroke="#55524b" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{q*.3:.0f}" fill="#77766f"/>')
        for a in range(0, 360, 30):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); o.append(f'<path d="M{x+q*.5*c:.1f} {y+q*.5*s:.1f}L{x+q*.88*c:.1f} {y+q*.88*s:.1f}" stroke="#8c867a" stroke-width="2"/>')
    o.append('<g fill="none" stroke="#efe9d8" stroke-width="8" stroke-linecap="round"><path d="M668 262q34-46 70-6"/><path d="M690 128q30 22 62 6"/><path d="M768 290q26-22 40-54"/></g></g><circle cx="685" cy="240" r="145" fill="none" stroke="#fff" stroke-width="5"/>')
    return "".join(o) + "</svg>"


def draw_playa():
    r = random.Random(9); o = [SVG, '<rect width="900" height="560" fill="#cfe0e8"/><polygon points="0,130 120,70 230,115 360,50 500,120 640,60 770,110 900,75 900,170 0,170" fill="#8b7c78"/><rect y="160" width="900" height="400" fill="#d8c3a0"/>']
    P = lambda x, d: (450+(x-450)*(.25+d*1.15), 160+400*d**1.35)  # simple perspective
    for i in range(16):
        for j in range(26):
            a = [(j*70-430+(35 if i % 2 else 0)+r.uniform(-10, 10), i/15)]
            x = a[0][0]; d = i/15; q = [P(x, d), P(x+35, min(d+.022, 1.1)), P(x+70, d), P(x+35, min(d+.022, 1.1)), P(x+35+r.uniform(-8, 8), d+.066)]
            o.append(f'<polyline points="{" ".join(f"{u:.0f},{v:.0f}" for u, v in q)}" fill="none" stroke="#a98f6b" stroke-width="{.6+d*2:.1f}"/>')
    for pts, w, s in [([(200, 1.08), (260, .8), (330, .62), (420, .5)], 34, 1.0), ([(560, 1.08), (600, .85), (650, .68), (760, .55)], 30, .85), ([(480, .5), (520, .4), (590, .3)], 12, .4)]:
        q = [P(*p) for p in pts]
        for a, b in zip(q, q[1:]):
            k = (a[1]-100)/460
            for c, ww in [("#a78a64", w*k+6), ("#bfa57d", w*k)]:
                o.append(f'<path d="M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}" stroke="{c}" stroke-width="{ww:.0f}" stroke-linecap="round"/>')
        x, y = q[-1]
        o.append(f'<g transform="translate({x:.0f} {y:.0f}) scale({s})"><ellipse cx="14" cy="18" rx="62" ry="14" fill="#8d7450" opacity=".6"/><polygon points="-48,14 -40,-24 -12,-46 24,-40 50,-12 46,16 0,24" fill="#5b5350"/><polygon points="-40,-24 -12,-46 24,-40 6,-18" fill="#857a75"/><polygon points="24,-40 50,-12 46,16 6,-18" fill="#463f3d"/></g>')
    return "".join(o) + "</svg>"


def draw_stripes():
    r = random.Random(6); o = [SVG, '<rect width="900" height="560" fill="#e9eef0"/>']; ys = range(-20, 600, 40)
    off = [26*math.sin(y/90)+r.uniform(-7, 7) for y in ys]; edges = [0, 42, 70, 128, 150, 205, 270, 296, 350, 420, 445, 520]
    for i in range(0, len(edges)-1, 2):
        a, b = edges[i], edges[i+1]
        for s in (-1, 1):
            L = " ".join(f"{450+q+s*a*1.02:.0f},{y}" for y, q in zip(ys, off)); R = " ".join(f"{450+q+s*b*1.02:.0f},{y}" for y, q in reversed(list(zip(ys, off))))
            o.append(f'<polygon points="{L} {R}" fill="#26323a"/>')
    c = " ".join(f"{450+q:.0f},{y}" for y, q in zip(ys, off))
    o.append(f'<polyline points="{c}" fill="none" stroke="#fff" stroke-width="16"/><polyline points="{c}" fill="none" stroke="#d2452f" stroke-width="9"/>')
    return "".join(o) + "</svg>"


CSS = """
<style>
.ph-intro { padding-bottom: 0; }
.wrap.act-section { padding-top: 0.5rem; padding-bottom: 0; }
.ph-grid button.ph-card { display: flex; flex-direction: column; width: 100%; height: 100%; padding: 0; text-align: left; border: 1px solid var(--rule); background: #fff; color: var(--ink); font: inherit; cursor: pointer; }
.ph-grid .ph-card:hover { border-color: var(--ink); }
.ph-grid .ph-card:hover .ac-name { text-decoration: underline; text-underline-offset: 0.18em; }
.act-grid.ph-grid img { height: 200px; }
.ph-tag { display: inline-block; margin-left: .4rem; padding: .05rem .5rem; border-radius: 999px; background: var(--ink); color: #fff; font-weight: 650; }
.ph-empty { font-family: var(--font-head); color: var(--ink-soft); border: 1px dashed var(--rule); padding: 1rem; margin: 0 0 2.6rem; }
.wrap.ph-credits { padding-top: 0; padding-bottom: 2.5rem; margin: 0 auto; }
.ph-more { font-family: var(--font-head); font-weight: 650; font-size: 0.95rem; color: var(--field-blue); padding: 0 1rem 1rem; margin-top: auto; }
.ph-dialog { width: min(760px, 94vw); max-height: 90vh; border: 0; border-radius: 6px; padding: 0; color: var(--ink); background: #fff; box-shadow: 0 20px 60px rgba(0,0,0,.35); overflow-y: auto; }
.ph-dialog::backdrop { background: rgba(31,42,48,.6); }
.ph-dialog .sd-head { position: sticky; top: 0; z-index: 1; }
.ph-dialog .sd-head p { margin: 0; font-family: var(--font-head); font-size: .95rem; }
.ph-dialog .sd-close { min-width: 44px; min-height: 44px; }
.ph-dialog img { width: 100%; max-height: 340px; object-fit: cover; }
.ph-body { padding: 0 1.6rem 1.6rem; }
.ph-body h2 { margin: 1.2rem 0 .3rem; }
.ph-body .ph-q { font-size: 1.2rem; line-height: 1.45; color: var(--ink-soft); }
.ph-body h3 { margin-top: 1.4rem; }
.ph-body ul { padding-left: 1.3rem; margin: 0 0 1rem; }
.ph-answer { background: var(--stone); padding: 1rem 1.2rem; margin: 1.4rem 0; }
.ph-answer summary { cursor: pointer; font-family: var(--font-head); font-weight: 650; color: var(--field-blue); }
.ph-answer p:first-of-type { margin-top: .9rem; }
.ph-answer p:last-child { margin-bottom: 0; }
@media (max-width: 640px) { .act-grid.ph-grid { grid-template-columns: 1fr; } .act-grid.ph-grid img { height: 210px; } .ph-body { padding: 0 1.1rem 1.2rem; } }
</style>"""

JS = """
<script>
{
  const show = id => { const d = document.getElementById(id); if (d && d.matches('.ph-dialog') && !d.open) d.showModal(); };
  document.querySelectorAll('button.ph-card').forEach(b => b.addEventListener('click', () => { show(b.dataset.open); history.replaceState(null, '', '#' + b.dataset.open); }));
  document.querySelectorAll('.ph-dialog').forEach(d => {
    d.querySelector('.sd-close').addEventListener('click', () => d.close());
    d.addEventListener('click', e => { if (e.target === d) d.close(); });
    d.addEventListener('close', () => { d.querySelector('.ph-answer').open = false; d.scrollTop = 0; history.replaceState(null, '', location.pathname + location.search); });
  });
  const go = () => show(location.hash.slice(1));
  addEventListener('hashchange', go); go();
}
</script>"""


def build(page):
    IMG.mkdir(parents=True, exist_ok=True)
    (IMG / "nest.svg").write_text(draw_nest()); (IMG / "coral.svg").write_text(draw_coral()); (IMG / "uranium.svg").write_text(draw_uranium())
    for n, d in [("chromosomes", draw_chromosomes), ("bands", draw_bands), ("everest", draw_everest), ("playa", draw_playa), ("stripes", draw_stripes)]:
        (IMG / f"{n}.svg").write_text(d())
    ps = lambda xs: "".join(f"<p>{x}</p>" for x in xs)
    secs, dialogs = "", ""
    for fid, name, dek in FIELDS:
        cards = ""
        for p in (x for x in PHENOMENA if x["field"] == fid):
            src = f'assets/img/phenomena/{p["img"]}'.replace('phenomena/../', '')
            cards += (f'<li><button type="button" class="ph-card" data-open="{p["slug"]}" aria-haspopup="dialog"><img src="{src}" alt="">'
                      f'<span class="ac-meta">{p["codes"]}</span><span class="ac-name">{p["title"]}</span>'
                      f'<span class="ac-q">{p["q"]}</span><span class="ph-more">Read more</span></button></li>')
            strat = "".join(f'<a class="chip" href="toolkit/{s}.html">{STRATS[s]}</a>' for s in p["strategies"])
            links = "".join(f'<li><a href="{u}">{t}</a> ({w})</li>' for u, t, w in p["links"])
            dialogs += f"""
<dialog class="ph-dialog" id="{p['slug']}" aria-labelledby="{p['slug']}-h">
  <div class="sd-head"><p>{name}</p><button type="button" class="sd-close" aria-label="Close">&times;</button></div>
  <img src="{src}" alt="{p['alt']}">
  <div class="ph-body">
    <p class="credit">{p['credit']}</p>
    <h2 id="{p['slug']}-h">{p['title']}</h2>
    <p class="ph-q">{p['q']}</p>
    {ps(p['what'])}
    <h3>Ideas students might propose</h3>
    <ul>{"".join(f"<li>{i}</li>" for i in p['ideas'])}</ul>
    <details class="ph-answer"><summary>What scientists concluded</summary>{ps(p['known'])}</details>
    <h3>Reasoning strategies to highlight</h3>
    <div class="chips">{strat}</div>
    <h3>Learn more</h3>
    <ul>{links}</ul>
    <p class="credit">NGSS disciplinary core ideas: {p['codes']}</p>
  </div>
</dialog>"""
        for f, slug, title, q, codes, img in CASES:
            if f == fid:
                cards += (f'<li><a class="ph-card" href="cases/{slug}.html"><img src="assets/img/{img}" alt="" loading="lazy">'
                          f'<span class="ac-meta">{codes} <span class="ph-tag">Full case study</span></span><span class="ac-name">{title}</span>'
                          f'<span class="ac-q">{q}</span><span class="ph-more">Open the case</span></a></li>')
        grid = f'<ul class="act-grid ph-grid">{cards}</ul>' if cards else '<p class="ph-empty">Entries to come.</p>'
        secs += f'<section class="wrap act-section" id="{fid}" aria-labelledby="{fid}-h"><h2 id="{fid}-h">{name}</h2><p class="act-dek">{dek}</p>{grid}</section>'
    body = CSS + f"""
<div class="case-head">
  <p class="crumb"><a href="classroom.html">In the classroom</a></p>
  <h1>Phenomena from the past</h1>
  <p class="dek">Real puzzles from the historical sciences, ready to anchor your next lesson or unit.</p>
</div>
<div class="prose ph-intro">
  <p>Science ideas mean more to students when they&rsquo;re trying to figure something out. That&rsquo;s why it matters to anchor instruction in a real phenomenon: something that happened in the world, that students can observe, and that needs explaining. The phenomenon gives them a reason to learn the science ideas, and something to come back to as their explanations improve.</p>
  <p>The historical sciences are full of good ones. The event is over, but it left traces students can see for themselves, and the first explanation that comes to mind is often not the last one standing. Here are some to get you started, organized by subject. Some open a short entry you can read in a couple of minutes. Cards marked &ldquo;Full case study&rdquo; go to a complete case, with a student handout and evidence cards.</p>
</div>
{secs}
<p class="wrap credit ph-credits">Photos on the case cards: <em>Pakicetus</em> cast, Eric Polk (CC BY-SA 4.0); marsupial lion skull, David Hocking, Museums Victoria (CC BY 4.0); mitochondria, Louisa Howard, Dartmouth Electron Microscope Facility; ice core, Anthony Gow, USACE/NOAA; ghost forest, Dry Falls, and Meteor Crater, USGS; boundary clay, Federal Highway Administration; microwave sky, NASA/WMAP Science Team. Public domain except where noted. Photos are cropped.</p>
{dialogs}{JS}"""
    page("phenomena.html", "Phenomena from the Past | Teaching the Historical Sciences", body, section="classroom.html",
         description="Real phenomena from the historical sciences to anchor lessons and units in biology, chemistry, Earth and space science, and physics.")
