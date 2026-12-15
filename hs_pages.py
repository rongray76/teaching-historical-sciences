"""What are the historical sciences? and The reasoning toolkit."""

from pages import table, figure, KPG, OPENSTAX, SUBSIDENCE, CHICXULUB

# (anchor, name, question, short, image, alt, caption, what, in_science, classroom, watch, practice, see_it)
STRATEGIES = [
    ("hypotheses", "Multiple working hypotheses", "What else could explain this?",
     "Keeping several explanations in play and testing each one against the evidence.",
     "{WIKI}9/95/Eugene_Shoemaker_at_Meteor_Crater_1.jpg",
     "Geologist Eugene Shoemaker standing on the rim of Meteor Crater",
     "Eugene Shoemaker at Meteor Crater. USGS (public domain).",
     "Generating several possible explanations and comparing them systematically against the evidence, instead of committing early to a single favorite.",
     "Geologist T. C. Chamberlin described this method in 1890 as a guard against falling in love with your own idea. The historical sciences rely on it heavily, because the evidence is incomplete and an early favorite can bend how every new trace is read. At Meteor Crater, G. K. Gilbert tested an impact against a steam explosion side by side. When his tests seemed to rule out the impact, he concluded the crater was a steam explosion.",
     "Keep a hypothesis board up for the whole unit. Students add explanations, predict what each would leave behind, and cross one out only when they can name the trace that ruled it out.",
     "The method can only choose among the hypotheses on the list. If the right explanation was never considered, or if the test that rules one out rests on a wrong assumption, it can still lead to a wrong answer. That is what happened to Gilbert.",
     "Planning and carrying out investigations; engaging in argument from evidence",
     [("meteor-crater", "Meteor Crater"), ("scablands", "The Channeled Scablands")]),
    ("abduction", "Abduction", "Which explanation best accounts for all of the evidence?",
     "Reasoning from puzzling evidence to the explanation that best accounts for it.",
     KPG, "A thin dark layer of rock between lighter layers, with a hand for scale",
     "The Cretaceous&ndash;Paleogene boundary. Photo: Federal Highway Administration (public domain).",
     "Reasoning backward from effects to the explanation that best accounts for them. Abduction is how historical scientists come up with explanations, and how they decide which one is most plausible when the evidence is incomplete. It is often called inference to the best explanation. Philosophers sometimes separate these two jobs: abduction in the narrow sense, as the philosopher Charles Peirce described it, means coming up with a hypothesis, and inference to the best explanation means choosing among hypotheses. Historical scientists do both, often in the same breath.",
     "In 1980, the Alvarez team found far too much iridium in a thin clay layer at the level where dinosaur fossils disappear. Iridium is rare in Earth's crust but far more concentrated in many meteorites. An asteroid impact was proposed because it would make that puzzling evidence make sense, and then it was tested further. Alfred Wegener reasoned the same way when he proposed that continents had drifted, to explain matching fossils and rocks on opposite sides of the ocean.",
     "Students weigh the hypotheses on the board against all of the evidence and argue for the one that explains the most with the fewest loose ends.",
     "\"Best\" always means best of the explanations considered, given the evidence so far. New traces can change which explanation is best.",
     "Engaging in argument from evidence; constructing explanations",
     [("dinosaurs", "The end of the dinosaurs"), ("mitochondria", "The origin of mitochondria")]),
    ("analogy", "Reasoning from analogy", "What does this remind us of today, and where does the comparison break down?",
     "Using processes we can observe today to understand similar events in the past.",
     "{USGS}thumbnails/image/Sidebar2_DrownedForestAlaska-1.jpg",
     "Dead trees standing in a tidal marsh in Alaska",
     "Forest drowned by the 1964 earthquake, Girdwood, Alaska. USGS (public domain).",
     "Using present-day causes and systems to explain similar events in the past. Geologists have long worked from the principle that \"the present is the key to the past\": today's rivers, deserts, and shorelines help explain ancient rocks, and living animals help paleontologists understand extinct ones. That principle packs together two ideas worth keeping apart. One says the same laws of nature worked in the past as today; the NGSS build it into MS-LS4-1, which asks students to read the fossil record \"under the assumption that natural laws operate today as in the past.\" The other says change has always happened at today's slow rates. Geologists rely on the first. The Channeled Scablands showed that the second isn't always true.",
     "To understand Cascadia, geologists studied the 1964 Alaska earthquake, where they had watched coastal land drop and saltwater kill forests. That told them what traces to look for along the Washington coast. In the Channeled Scablands, ripples in ordinary streams helped geologists recognize giant ripples of gravel, and modern glacial outburst floods in Iceland showed how an ice-dammed lake could empty again and again.",
     "Students use a familiar example from today, then ask where the comparison breaks down.",
     "Every analogy has limits. The past is often strange, with conditions that have no match today, and philosopher Adrian Currie has written a whole book about this problem. The places where an analogy fails are often where the most interesting science is.",
     "Constructing explanations",
     [("cascadia", "The 1700 Cascadia earthquake"), ("scablands", "The Channeled Scablands")]),
    ("consilience", "Consilience of evidence", "Do different kinds of evidence point to the same answer?",
     "Bringing together independent lines of evidence that point to the same answer.",
     "{USGS}media/images/Sediment%20core%20with%20tsunami%20deposit%20detail%20annotated.png",
     "A sediment core with a labeled sand layer left by a tsunami",
     "Sediment core with a tsunami deposit, Salmon River estuary, Oregon. USGS (public domain).",
     "Bringing together independent lines of evidence that converge on the same explanation. The term comes from the philosopher William Whewell, who in 1840 used it for the moment when an explanation built to account for one kind of fact turns out, unexpectedly, to explain a quite different kind: the inferences \"jump together.\" Today the word is often used more broadly, as it is here, for independent lines of evidence converging on one answer. Philosophers also call this convergence or triangulation. It is one of the strongest kinds of support in all of science, because unrelated evidence is very unlikely to agree by coincidence.",
     "The date of the last great Cascadia earthquake rests on drowned forests whose tree rings stop in 1699, buried marsh soils and tsunami sand, written records of a mysterious tsunami in Japan, and oral histories from Indigenous nations of the Pacific Northwest. Plate tectonics won acceptance the same way: matching fossils, rock formations, magnetism recorded in rocks, and seafloor spreading all pointed in one direction.",
     "Students gather separate lines of evidence and map how they converge. An evidence convergence map on the wall, with the explanation in the center and an arrow for each line of evidence, makes the idea visible.",
     "Agreement only counts if the lines of evidence are truly independent. Several traces that all depend on the same assumption are not as strong as they look.",
     "Constructing explanations; analyzing and interpreting data",
     [("cascadia", "The 1700 Cascadia earthquake"), ("dinosaurs", "The end of the dinosaurs")]),
    ("retrodiction", "Retrodiction", "If our explanation is right, what should we find, and where?",
     "Testing an explanation of the past by working out what traces it implies, then looking for them.",
     "{WIKI}2/2b/Tiktaalik_roseae_life_restor.jpg",
     "Illustration of Tiktaalik, a fish with sturdy fins, resting in shallow water",
     "Tiktaalik roseae. Illustration: Zina Deretsky, National Science Foundation (public domain).",
     "Testing an explanation of the past by asking what else it implies. A retrodiction is, in effect, a prediction about the past: if a hypothesis about what happened is right, then certain traces should exist, and scientists can go and look for them. (Some writers use the word more broadly, for any inference from present evidence to past events. On this site it means this testing step.)",
     "If an asteroid killed the dinosaurs, there should be a crater of the right age. In 1991, scientists identified the buried Chicxulub crater on Mexico's Yucat&aacute;n Peninsula. In the early 2000s, paleontologists reasoned that the move from fish to four-legged animals happened in shallow fresh water within a certain window of time. They searched rocks of the right age and type in the Canadian Arctic and found <em>Tiktaalik</em>, a fish with wrist bones.",
     "Before showing more evidence, ask students what else they would expect to find if an explanation were true, and where they would look.",
     "Retrodiction is not the same as the prediction students know from experiments, which is about what will happen when the conditions are set up again. Here the event is already over; what gets predicted is what its traces will show. A successful retrodiction strengthens an explanation but doesn't prove it, and a failed search may only mean the traces were erased or haven't been found yet.",
     "Asking questions; analyzing and interpreting data",
     [("dinosaurs", "The end of the dinosaurs"), ("scablands", "The Channeled Scablands"), ("mitochondria", "The origin of mitochondria")]),
    ("narrative", "Narrative reasoning", "Can we tell one story that fits every piece, in the right order?",
     "Building one coherent, causally sensible story that fits every piece of evidence.",
     OPENSTAX, "Diagram of an ancestral cell taking in bacteria that become mitochondria and chloroplasts",
     "Endosymbiotic theory. Diagram: OpenStax Biology (CC BY 4.0).",
     "Constructing a coherent, causally sensible story of past events that brings many pieces of evidence together. Narrative reasoning combines the other strategies into an account of what happened, in what order, and why.",
     "The origin of mitochondria is a story: a large cell took in a bacterium, the bacterium survived inside it, and over many generations the two came to depend on each other. Each step has to be possible on its own, and the whole sequence has to account for every trace. In the Cascadia case, Japanese tsunami records, ghost forests, tree rings, tsunami sand, and Indigenous oral histories came together into one account of a great earthquake on a single winter night.",
     "Students place evidence from very different sources on a shared timeline and build one story that accounts for all of it. \"Because...\" is the key word: each link needs a trace behind it.",
     "A good story can feel more convincing than its evidence warrants. This strategy also raises the question of whose records count as evidence. Indigenous oral histories of the Cascadia earthquake were dismissed as myth for generations, and were taken seriously only once they matched the geology. That pattern is itself worth discussing with students.",
     "Obtaining, evaluating, and communicating information",
     [("mitochondria", "The origin of mitochondria"), ("cascadia", "The 1700 Cascadia earthquake")]),
    ("models", "Model-based inference", "What model connects this trace to what it tells us, and how do we know the model works?",
     "Using models to connect traces to the past events that made them.",
     SUBSIDENCE, "Three-panel diagram showing a coastal marsh dropping, a tsunami spreading sand, and tidal silt burying it",
     "Subsidence and tsunami sand, Salmon River estuary. USGS, modified from Atwater et al. (2005) (public domain).",
     "Using conceptual or computational models to connect evidence to explanations of the past, and to test and refine those explanations. All science uses models, but historical science depends on them in a special way: every trace has to be read through a model of how it was made.",
     "Scientists modeled how a tsunami would cross the Pacific from earthquakes of different sizes off the Pacific Northwest. Only an earthquake of about magnitude 9 produced waves as high as those recorded in Japan in 1700. Ice cores work the same way. No one measured the air 800,000 years ago, but bubbles trapped in Antarctic ice did, and reading them depends on models of how snow becomes ice and when the bubbles seal. Records like these are called proxies: traces that stand in for something no one could measure at the time.",
     "Students draw or build a model of how a trace formed, check it against what they can observe, and revise it as new evidence comes in. The revisions are the learning.",
     "Models simplify, and a model that is wrong about how a trace forms will mislead. Lord Kelvin's famous estimate of the age of the Earth (see <a href=\"{r}historical-sciences.html#kelvin\">What are the historical sciences?</a>) went wrong for exactly this reason.",
     "Developing and using models; using mathematics and computational thinking",
     [("cascadia", "The 1700 Cascadia earthquake"), ("meteor-crater", "Meteor Crater")]),
]

NAME = {s[0]: s[1] for s in STRATEGIES}


def _toolkit_list():
    out = '<ul class="strategy-list">'
    for s in STRATEGIES:
        out += f'<li><a href="{{r}}toolkit/{s[0]}.html"><span class="sname">{s[1]}</span></a><span class="sdef">{s[3]}</span><span class="sq">“{s[2]}”</span></li>'
    return out + "</ul>"


def what_are(page):
    compare = table(
        ["", "Experimental sciences", "Historical sciences"],
        [["Typical question", "What happens when...? (general patterns and laws)", "What happened here, and why? (particular past events)"],
         ["Can you rerun it?", "Yes. Set up the conditions and repeat.", "No. The event happened once."],
         ["Main evidence", "Results of controlled experiments", "Traces left in the present: fossils, rock layers, DNA, records"],
         ["How ideas are tested", "Manipulate variables and see whether predictions hold", "Look for new traces each explanation predicts, and see which explanation fits all the evidence best"],
         ["What makes a conclusion strong", "Results that can be replicated", "Many independent lines of evidence pointing to the same answer"],
         ["Example fields", "Much of chemistry, physics, and lab biology", "Geology, paleontology, evolutionary biology, cosmology, climate science, archaeology"]])

    everyday = table(
        ["Who", "The traces", "The reasoning"],
        [["A doctor", "Symptoms, test results, a patient's history", "Considers several possible illnesses, then chooses a test that only one of them would explain"],
         ["An accident investigator", "Skid marks, damage, debris, recorder data", "Rebuilds the sequence of events from what was left behind and rules out rival explanations"],
         ["A wildfire investigator", "Burn patterns, charred and unburned sides of trees and posts", "Traces patterns of damage back toward where the fire started"],
         ["A car mechanic", "Sounds, leaks, worn parts", "Infers a cause from its effects, then checks where that cause should leave a mark"],
         ["A student at home", "Crumbs on the counter, an open box, a missing cookie", "Considers the suspects and looks for the evidence that points to only one of them"]])

    features = table(
        ["They...", "What it means", "An example"],
        [["Reason from traces", "Evidence comes from what past events left behind, not from rerunning the events", "Rock layers, fossils, craters, old written records"],
         ["Weigh multiple working hypotheses", "Several explanations are tested side by side until the evidence rules some out", "Impact versus steam explosion at <a href=\"{r}cases/meteor-crater.html\">Meteor Crater</a>"],
         ["Look for agreement across lines of evidence", "Independent traces that point to the same conclusion strengthen it", "Tree rings, buried soils, and Japanese records all dating the <a href=\"{r}cases/cascadia.html\">Cascadia earthquake</a>"],
         ["Borrow from the present, carefully", "Present-day processes help explain the past, but the past isn't always like the present", "Using modern glacial outburst floods to understand the <a href=\"{r}cases/scablands.html\">Scablands</a>"],
         ["Depend on models of how traces form", "Every inference rests on assumptions about how evidence was made, preserved, and found", "Kelvin's assumption about how heat moves through the Earth"]])

    standards = table(
        ["Performance expectation", "What it asks students to do", "Strategies inside it"],
        [["MS-ESS1-4", "Construct a scientific explanation based on evidence from rock strata for how the geologic time scale is used to organize Earth's 4.6-billion-year-old history", "Narrative reasoning, retrodiction, reasoning from analogy"],
         ["MS-ESS2-2", "Construct an explanation based on evidence for how geoscience processes have changed Earth's surface at varying time and spatial scales", "Abduction, multiple working hypotheses, reasoning from analogy"],
         ["MS-ESS2-3", "Analyze and interpret data on fossils, rocks, continental shapes, and seafloor structures as evidence of past plate motions", "Consilience of evidence"],
         ["MS-LS4-1", "Analyze and interpret data for patterns in the fossil record", "Retrodiction, model-based inference"],
         ["MS-ESS3-2", "Analyze and interpret data on natural hazards to forecast future catastrophic events", "Narrative reasoning, model-based inference"]])

    page("historical-sciences.html", "What are the historical sciences? | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>What are the historical sciences?</h1>
  <p class="dek">How scientists build strong knowledge about events no one saw and no one can repeat.</p>
</div>
<div class="prose">
  <p>Picture a seventh-grade class looking at a photo of a canyon wall striped with rock layers. The teacher points to a pale band near the bottom: “This layer formed on the floor of a shallow sea, hundreds of millions of years ago.” A student raises a hand. “How do they know there was a sea? Nobody was there.”</p>
  <p>It’s one of the best questions a student can ask, and the quick answers we reach for, like “scientists study the evidence,” are true but thin. They tell students <em>that</em> scientists know, not <em>how</em>. A thin answer can leave students thinking that knowledge about the past is softer or less scientific than knowledge from a lab.</p>
  <p>The sciences that study the past, including geology, paleontology, evolutionary biology, planetary science, cosmology, climate science, and archaeology, are often called the <strong>historical sciences</strong>. They have their own ways of reasoning. Those ways are as rigorous as the controlled experiment, and students can learn them.</p>

  <h2>Two ways of doing science</h2>
  <p>Ask students how science works and most will describe an experiment: ask a question, form a hypothesis, change one variable while holding the others constant, measure, and repeat. That picture describes a lot of real science. But some of science’s most important questions can’t be answered that way. No one can rerun the impact that made a crater or watch a fish’s descendants slowly crawl onto land. Those events happened once, and the only access we have to them is through what they left behind.</p>
  <p>Philosopher Carol Cleland describes this as a difference between two kinds of science. Experimental scientists test hypotheses by producing the conditions they care about in a controlled setting, again and again. Historical scientists explain what they observe today by working out the particular past events that caused it. They work from <strong>traces</strong>: a fossil, a rock layer, a crater, a chemical signature, a record kept by someone long ago.</p>
  {compare}
  <p>This table is a simplification. Real fields mix both kinds of reasoning: paleontologists run experiments, and physicists reconstruct the early universe from its traces. Neither kind of science ranks above the other. The point is that science has more than one way of knowing, and each has its own logic and its own rigor. (For where the familiar five-step &ldquo;scientific method&rdquo; came from, see <a href="{{r}}scientific-method.html">What about &ldquo;the scientific method&rdquo;?</a>)</p>

  <h2>Students already reason about the past</h2>
  <p>Historical reasoning can sound exotic, but students do it every day. Anyone who works backward from what they can see now to what must have happened earlier is reasoning about the past.</p>
  {everyday}
  <p>These examples show students that they already have the beginnings of the toolkit. A student who says “it couldn’t have been the dog, because the box was on the top shelf” is weighing competing explanations. But everyday reasoning is also where people go wrong most easily. We settle on the first explanation that comes to mind and ignore evidence that doesn’t fit. The historical sciences add discipline: they keep several explanations alive on purpose, check traces against each other, and ask hard questions about every assumption.</p>

  <h2>The past leaves a lot behind</h2>
  <p>If scientists can’t rerun the past, how can they be confident about it? Cleland points out that in some ways the past is easier to know than the future. A big event spreads its effects in many directions at once. An asteroid impact scatters fragments, crushes rock, flips rock layers, changes minerals, and leaves chemical fingerprints that end up thousands of kilometers apart. Most of those traces are eventually erased, but an event big enough to matter usually leaves more than enough for a careful investigator to find some.</p>
  <p>That is why historical scientists hunt for a <strong>smoking gun</strong>: a trace that only one of the competing explanations could have produced. Finding one, like the high-pressure mineral coesite at Meteor Crater, can settle a debate that has run for decades.</p>
  <p>Philosopher Adrian Currie calls historical scientists “methodological omnivores.” They combine whatever tools help: fieldwork and lab work, models and simulations, comparisons with living things and present-day processes, and new technologies that let old traces answer new questions. Currie also points out that some evidence only becomes meaningful once an earlier hypothesis points to it, so it is easy to underestimate how much the past has left behind.</p>

  <h2 id="kelvin">When physics reasoned about the past</h2>
  <p>Historical reasoning isn’t only for the field sciences. In 1862, the physicist William Thomson, later Lord Kelvin, set out to calculate the age of the Earth. Miners knew that the deeper you dig, the hotter it gets, so heat is flowing out of the planet. Kelvin assumed the Earth began as a molten ball and had been cooling ever since. Using the mathematics of heat flow, he worked backward from today’s rate of cooling and arrived at somewhere between 20 million and 400 million years, later narrowing it toward the low end. That was a problem for geologists, and an even bigger one for Darwin, whose theory needed far more time.</p>
  <p>Kelvin’s mathematics was sound. What went wrong was an assumption built into his model: that heat moves through the Earth only by conduction, the way it moves through a solid iron bar. In 1895, his former assistant John Perry pointed out that if the Earth’s interior could flow, even very slowly, it would carry heat up far faster, and the planet could be much older. Few people listened. (The familiar version of the story credits the discovery of radioactivity, but geophysicists have since shown that radioactive heat alone doesn’t rescue Kelvin’s calculation; the flowing interior Perry described does.) Radioactivity mattered in a different way: it gave scientists natural clocks. In 1956, Clair Patterson used lead in meteorites to calculate that the Earth is about 4.55 billion years old, an estimate that still stands.</p>
  <p class="callout">The lesson for students: every conclusion about the past rests on assumptions about how the evidence was produced and what has survived. Asking about those assumptions is thinking like a historical scientist.</p>

  <h2>What the historical sciences have in common</h2>
  <p>Geology, paleontology, evolutionary biology, archaeology, and cosmology study very different things, but their reasoning has a lot in common. Five features show up again and again.</p>
  {features}
  <p>None of these is unique to historical science. Experimental scientists also compare hypotheses and depend on assumptions about their instruments. But in the historical sciences these features sit at the center of the work, and they are visible in a way that makes them ideal for teaching.</p>

  <h2>Seven reasoning strategies</h2>
  <p>Historical scientists don’t follow a single method. They draw on a repertoire of reasoning strategies, and they use them together rather than as steps in order. Each strategy has a name and a question students can learn to ask.</p>
  {_toolkit_list()}
  <p class="next-link"><a class="button" href="{{r}}toolkit.html">Explore the reasoning toolkit</a></p>
  <p>The toolkit page explains each strategy in detail, with examples from real science, what it looks like with students, its pitfalls, and the cases on this site where you can see it at work.</p>

  <h2>“But you can’t test the past!”</h2>
  <p>This is one of the most common objections to the historical sciences, and one of the most misunderstood. Historical scientists can’t rerun the past, but they test their ideas all the time.</p>
  <p><strong>They predict evidence no one has found yet.</strong> If an explanation is right, there should be traces we haven’t seen. After the asteroid impact hypothesis was proposed in 1980, scientists reasoned that a huge crater of the right age must exist somewhere. In 1991, they identified it: the Chicxulub crater, buried beneath Mexico’s Yucat&aacute;n Peninsula. Oil-company geophysicists had detected the buried structure years earlier, but it became evidence about the dinosaurs only once the impact hypothesis gave it a meaning.</p>
  {figure(CHICXULUB, "Shaded relief map of the Yucatan Peninsula with a faint curved trough marking the buried crater rim", "The rim of the buried Chicxulub crater shows up as a faint curved trough on the Yucat&aacute;n Peninsula. NASA/JPL (public domain).")}
  <p><strong>They look for a smoking gun.</strong> Some traces can only be explained by one hypothesis. Finding one can settle a debate.</p>
  <p><strong>They demand consilience.</strong> A single piece of evidence might mislead. But when fossils, rock layers, DNA, and radiometric dating all tell the same story, the explanation becomes extremely hard to doubt.</p>
  <p><strong>They keep finding new ways to read old traces.</strong> In 1950, no one could read DNA or search for coesite, a mineral that hadn&rsquo;t yet been made in a lab. Both later became key evidence in cases on this site. Some philosophers of science, notably Derek Turner, have argued that certain questions about the past can never be answered. Philosopher Adrian Currie calls that a bad bet: historical scientists keep inventing tools that pull new evidence out of old remains, and some clues only become meaningful once an earlier hypothesis points to them.</p>
  <p>Historical science doesn’t produce weaker knowledge than experimental science. It produces knowledge in a different way, and some of its conclusions, like the age of Earth or the shared ancestry of living things, are among the best-supported ideas in science. For ways to respond when students push back, see <a href="{{r}}pushback.html">When students push back</a>.</p>

  <h2>It’s already in your standards</h2>
  <p>The Next Generation Science Standards already ask students to reason about the past, even though they rarely say so. Middle school is full of content that can only be known through historical reasoning, from the history of Earth in rock layers to the fossil record to past plate motions. Too often that content is taught as a list of conclusions, with the reasoning left out. The elementary standards start this work early, with fossils and rock layers as evidence in grades 3 and 4; see the <a href="{{r}}elementary/ngss.html">K&ndash;5 NGSS connections</a>.</p>
  {standards}
  <p>The wording of MS-ESS1-4 and MS-ESS2-2 is quoted from the standards; the others are paraphrased, so check your state’s version. The reasoning strategies don’t replace the NGSS practices. They describe how scientists think while they do them. Asking questions, planning investigations, constructing explanations, and arguing from evidence all take a distinctive form when the subject is the past. And the practices are broader than the classroom version often suggests: the NGSS Framework is clear that investigations happen in the field as well as the lab, under conditions the investigator doesn’t control. Deciding where to look for a trace that would tell two hypotheses apart is planning an investigation.</p>

  <h2>Why this matters for your students</h2>
  {figure("{USGS}media/images/USGS%20scientists%20SeanPaul%20La%20Selle%20and%20Jason%20Padgett%20collecting%20sediment%20cores%20at%20the%20Salmon%20River%20estuary%2C%20Oregon.png", "Two scientists collecting sediment cores in a tidal marsh", "USGS scientists SeanPaul La Selle and Jason Padgett collecting sediment cores at the Salmon River estuary, Oregon. USGS (public domain).")}
  <p>When students learn that science only means experiments, they may conclude that evolution, Earth’s history, or climate science are “just theories” or guesses. Understanding how historical scientists reason helps students:</p>
  <ul>
    <li>see the full range of how science builds knowledge</li>
    <li>evaluate claims about the past, from natural hazards to climate change</li>
    <li>recognize that careful reasoning from evidence is rigorous, even without a lab</li>
    <li>appreciate that many communities, including Indigenous peoples, have long kept careful knowledge of past events</li>
  </ul>
  <p>The stories of historical science, full of puzzles and of capable people who got things wrong before they got them right, also show science as a human activity that is open to argument. Some students who don’t see themselves in the laboratory picture of science may see themselves in this one.</p>

  <h2>Want to go deeper?</h2>
  <ul class="sources">
    <li>Cleland, C. E. (2002). Methodological and epistemic differences between historical science and experimental science. <em>Philosophy of Science, 69</em>(3), 474&ndash;496.</li>
    <li>Currie, A. (2015). Marsupial lions and methodological omnivory: Function, success and reconstruction in paleobiology. <em>Biology &amp; Philosophy, 30</em>(2), 187&ndash;209.</li>
    <li>Currie, A. (2018). <em>Rock, bone, and ruin: An optimist's guide to the historical sciences.</em> MIT Press.</li>
    <li>England, P., Molnar, P., &amp; Richter, F. (2007). John Perry's neglected critique of Kelvin's age for the Earth: A missed opportunity in geodynamics. <em>GSA Today, 17</em>(1), 4&ndash;9.</li>
    <li>Gray, R. (2014). The distinction between experimental and historical sciences as a framework for improving classroom inquiry. <em>Science Education, 98</em>(2), 327&ndash;341.</li>
    <li>Gray, R. E. (2026). Reconstructing the past: Scientific reasoning in the historical sciences through the lens of endosymbiotic theory. <em>Science &amp; Education, 35</em>(4), 997&ndash;1016.</li>
    <li>Gray, R. E. (2026). Beyond representation: Epistemic justice in science education through the historical sciences and Indigenous knowledge. <em>Science &amp; Education.</em></li>
    <li>NGSS Lead States. (2013). <em>Next Generation Science Standards: For states, by states.</em> National Academies Press.</li>
    <li>Turner, D. (2007). <em>Making prehistory: Historical science and the scientific realism debate.</em> Cambridge University Press.</li>
  </ul>
  <p>More on the <a href="{{r}}reading.html">Books and articles</a> page.</p>
</div>
""", description="An introduction to the historical sciences: how scientists reason about events no one saw, what these sciences share, and where they appear in the standards.")


def toolkit(page):
    import toolkit_pages
    toolkit_pages.build_pages(page, STRATEGIES)
    cards = toolkit_pages.hub_cards(STRATEGIES)
    singles = " &middot; ".join(f'<a href="{{r}}downloads/{t[0]}-poster.pdf">{t[1]}</a>' for t in STRATEGIES)

    dino = table(
        ["Strategy", "How it showed up"],
        [['<a href="{r}toolkit/hypotheses.html">Multiple working hypotheses</a>', "Before 1980, explanations ranged from gradual changes in climate and the oceans to a nearby supernova. After 1980, the impact competed especially with massive volcanic eruptions in India, the Deccan Traps."],
         ['<a href="{r}toolkit/abduction.html">Abduction</a>', "An impact was proposed because it would explain the iridium spike and the sudden disappearance of so many groups at once. Shocked quartz, made only by sudden, extreme pressure, later acted as a smoking gun."],
         ['<a href="{r}toolkit/retrodiction.html">Retrodiction</a>', "If an asteroid struck, there should be impact debris, melted glass, tsunami deposits, and a crater. In 1991, scientists identified the buried Chicxulub crater, about 180 km wide."],
         ['<a href="{r}toolkit/consilience.html">Consilience of evidence</a>', "Through the 1980s, the same iridium-rich layer turned up at sites around the world, on land and at sea, along with shocked minerals and glassy spherules."],
         ['<a href="{r}toolkit/analogy.html">Reasoning from analogy</a>', "Scientists reasoned from large volcanic eruptions and other present-day events to imagine a sky darkened by dust and soot, while recognizing that nothing in human experience matches an impact this size."],
         ['<a href="{r}toolkit/models.html">Model-based inference</a>', "Models of the impact's effects on sunlight, temperature, and food webs, along with fossil plankton and pollen read as proxies, connected the traces to what happened to life."],
         ['<a href="{r}toolkit/narrative.html">Narrative reasoning</a>', "Together, these produced a story of the event and its aftermath, from impact to recovery. The story is still being refined, and scientists still debate how much the volcanic eruptions contributed."]])

    page("toolkit.html", "The reasoning toolkit | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>The reasoning toolkit</h1>
  <p class="dek">Seven strategies historical scientists use to figure out what happened when no one was there.</p>
</div>
<div class="prose">
  <p>Most science classrooms use the language of experiments: hypotheses, variables, controls. Those ideas matter in historical science too, but they aren’t enough to describe how historical scientists actually build knowledge. These seven strategies fill the gap. Each has a proper name, a plain description, and a question students can learn to ask themselves.</p>
  <p>The names matter. A student who has a word for retrodiction is more likely to notice it in a news story about a new fossil. Students learn words like <em>photosynthesis</em> and <em>precipitation</em> every week. They can learn these too. Short definitions are in the <a href="{{r}}glossary.html">glossary</a>.</p>
  <h2>Strategies, not steps</h2>
  <p>These are not a new version of “the scientific method,” and they aren’t meant to be done in order. They overlap, and historical scientists use them together. A single investigation might weigh several hypotheses, borrow an analogy from the present, and test a retrodiction, all at once. That is why philosopher Adrian Currie calls historical scientists “methodological omnivores.” For more on where the five-step method came from, see <a href="{{r}}scientific-method.html">What about “the scientific method”?</a></p>
  <p>Each strategy has its own page, with examples from science, classroom ideas, sentence starters for students, and how it shows up in every case.</p>
</div>
<div class="tk-wrap">{cards}
</div>
<div class="prose">
  <aside class="poster-callout" id="poster">
    <a href="{{r}}downloads/toolkit-poster.pdf"><img src="{{r}}assets/img/toolkit-poster-thumb.png" alt="Thumbnail of a classroom poster showing the seven strategies, each with a photo and its question" width="150"></a>
    <div>
      <h2>Put the questions on your wall</h2>
      <p>A classroom poster of the seven strategies, each with a photo and its guiding question, in the same order as this page. Print it on letter paper or as a large 11&times;17 poster.</p>
      <p class="res-actions"><a class="button" href="{{r}}downloads/toolkit-poster.pdf">Poster (letter)</a><a class="button secondary" href="{{r}}downloads/toolkit-poster-11x17.pdf">Poster (11&times;17)</a></p>
      <p class="res-es"><span lang="es">En espa&ntilde;ol:</span> <a href="{{r}}downloads/toolkit-poster-es.pdf" hreflang="es">carta</a> &middot; <a href="{{r}}downloads/toolkit-poster-es-11x17.pdf" hreflang="es">11&times;17</a></p>
      <p class="res-es">One-page posters for each strategy: {singles}. Each strategy&rsquo;s page also has its poster at 11&times;17 and in Spanish.</p>
    </div>
  </aside>
</div>
<div class="prose">
  <aside class="callout" id="smoking-guns">
    <h3>Smoking guns: when one trace settles it</h3>
    <p>Abduction usually works by weighing many traces, most of which fit more than one explanation. Sometimes a single trace does the work. Philosopher Carol Cleland calls this a smoking gun: a trace that clearly singles out one hypothesis as the best explanation. Coesite plays this role at Meteor Crater, and iridium and shocked quartz did in the dinosaur debate.</p>
    <p>A smoking gun is only as good as what we know about how the trace forms. Coesite counted because lab work had already shown that it needs extreme pressure. Even then, context matters: coesite also forms deep inside the Earth, where one plate dives beneath another. At Meteor Crater it pointed to an impact because it turned up in sandstone at the surface.</p>
  </aside>
  <aside class="callout" id="scaffolding">
    <h3>Scaffolding: clues that only matter later</h3>
    <p>Some evidence means nothing until an earlier idea is in place. Philosopher Adrian Currie calls this <strong>investigative scaffolding</strong>. His example is Australia&rsquo;s extinct &ldquo;marsupial lion.&rdquo; Comparing its limb bones with living mammals left two possibilities: a runner like the Tasmanian devil or a climber like the koala. Only then did its size become evidence, because an animal that heavy can&rsquo;t climb the way a koala does.</p>
    <p>The cases on this site are full of scaffolds. Japanese records of a 1700 tsunami became evidence about Cascadia only after geologists found signs of a sudden great earthquake there. A whale ankle bone mattered once the question was which of two family trees was right. Searching for coesite made sense only once an impact was a serious idea. And the Chicxulub crater had been spotted by oil-company geophysicists Glen Penfield and Antonio Camargo around 1980, but no one tied it to the end of the dinosaurs until 1991. This is one reason to release evidence in rounds: students feel a clue snap into place once they have a hypothesis that needs it.</p>
  </aside>

  <h2>One case, seven strategies</h2>
  <p>Each case on this site highlights a few strategies, but real investigations use them all at once. The end of the dinosaurs shows how. In the late 1970s, geologist Walter Alvarez was studying a thin clay layer near Gubbio, Italy, at the boundary where many fossil groups disappear. With his father, physicist Luis Alvarez, and chemists Frank Asaro and Helen Michel, he found far more iridium in the clay than expected. In 1980 the team proposed that a large asteroid had struck the Earth. More than a decade of work followed that used every strategy in the toolkit.</p>
  {dino}
  <p>The search for the crater was guided by another clue: the boundary layer was only about a centimeter thick in Italy and Denmark but much thicker near the Gulf of Mexico, which pointed toward where the impact happened. Consilience and retrodiction worked together. Read the full <a href="{{r}}cases/dinosaurs.html">end of the dinosaurs</a> case.</p>

  <h2>Teaching with the toolkit</h2>
  <ul>
    <li><strong>Keep several hypotheses on the board.</strong> Resist the pull toward a quick answer. A board with several live hypotheses is a sign things are working.</li>
    <li><strong>Release evidence in rounds.</strong> Hold some traces back and introduce them later, the way they arrived historically, so students experience evidence changing a conclusion, and see clues that only make sense once a hypothesis is on the table (see <a href="#scaffolding">scaffolding</a>).</li>
    <li><strong>Ask about assumptions, not just evidence.</strong> “What were they assuming when they ran that test?” is often the most important question you can ask.</li>
    <li><strong>Separate traces from conclusions.</strong> When a student offers a conclusion as evidence, ask, “What can we actually observe?”</li>
    <li><strong>Use the names.</strong> Say retrodiction, abduction, and consilience out loud, and expect students to use them.</li>
    <li><strong>Teach with wrong turns.</strong> Gilbert concluded Meteor Crater was a steam explosion. Barringer drilled for iron that wasn’t there. These episodes show that good reasoning can still go wrong when an assumption is wrong, and how science corrects itself. Avoid the “foolish scientist” frame: students should be able to say what a scientist did well before they say what was missed.</li>
  </ul>
  <p>For printable charts that support these strategies, see the <a href="{{r}}templates.html">blank competing hypotheses chart and evidence convergence map</a>.</p>


  <h2>Sources</h2>
  <ul class="sources">
    <li>Alvarez, L. W., Alvarez, W., Asaro, F., &amp; Michel, H. V. (1980). Extraterrestrial cause for the Cretaceous-Tertiary extinction. <em>Science, 208</em>(4448), 1095&ndash;1108.</li>
    <li>Chamberlin, T. C. (1890). The method of multiple working hypotheses. <em>Science, 15</em>(366), 92&ndash;96.</li>
    <li>Cleland, C. E. (2002). Methodological and epistemic differences between historical science and experimental science. <em>Philosophy of Science, 69</em>(3), 474&ndash;496.</li>
    <li>Currie, A. (2015). Marsupial lions and methodological omnivory: Function, success and reconstruction in paleobiology. <em>Biology &amp; Philosophy, 30</em>(2), 187&ndash;209.</li>
    <li>Currie, A. (2018). <em>Rock, bone, and ruin: An optimist's guide to the historical sciences.</em> MIT Press.</li>
    <li>Currie, A. M. (2026). <em>The science of lost worlds.</em> University of Calgary Press. <a href="https://ucp.manifoldapp.org/projects/9781773857138/resource-collection/download-by-chapter-b4cd2736-99bf-4757-be7d-c7fd66cf8465">Free to read</a>.</li>
    <li>Daeschler, E. B., Shubin, N. H., &amp; Jenkins, F. A., Jr. (2006). A Devonian tetrapod-like fish and the evolution of the tetrapod body plan. <em>Nature, 440</em>, 757&ndash;763.</li>
    <li>Gray, R. (2014). The distinction between experimental and historical sciences as a framework for improving classroom inquiry. <em>Science Education, 98</em>(2), 327&ndash;341.</li>
    <li>Gray, R. E. (2026). Reconstructing the past: Scientific reasoning in the historical sciences through the lens of endosymbiotic theory. <em>Science &amp; Education, 35</em>(4), 997&ndash;1016.</li>
    <li>Hildebrand, A. R., et al. (1991). Chicxulub crater: A possible Cretaceous/Tertiary boundary impact crater on the Yucat&aacute;n Peninsula, Mexico. <em>Geology, 19</em>(9), 867&ndash;871.</li>
    <li>Whewell, W. (1840). <em>The philosophy of the inductive sciences, founded upon their history.</em> John W. Parker.</li>
  </ul>
</div>
""", description="Seven reasoning strategies of the historical sciences, from multiple working hypotheses to model-based inference, with examples and classroom ideas.")


def build(page):
    what_are(page)
    toolkit(page)
