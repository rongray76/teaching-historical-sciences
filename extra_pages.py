"""Start here, Fit it into your units, and The research behind this site."""

from pages import table

CASE_NAMES = {
    "cascadia": "The Cascadia earthquake", "scablands": "The Channeled Scablands", "meteor-crater": "Meteor Crater",
    "marsupial-lion": "The marsupial lion",
    "whales": "How whales got their flippers", "dinosaurs": "The end of the dinosaurs",
    "mitochondria": "The origin of mitochondria", "age-of-earth": "How old is the Earth?", "big-bang": "Big Bang or Steady State?",
}


def c(slug):
    return f'<a href="{{r}}cases/{slug}.html">{CASE_NAMES[slug]}</a>'


R = {  # classroom routines and resources
    "sort": '<a href="{r}resources/card-sort.html">card sort</a>',
    "traces": '<a href="{r}resources/what-traces.html">What traces would we expect?</a>',
    "model": '<a href="{r}resources/model-revise.html">Model, then revise</a>',
    "tom": '<a href="{r}resources/trace-of-the-month.html">Trace of the Month</a>',
    "yard": '<a href="{r}resources/backyard.html">backyard case</a>',
    "exit": '<a href="{r}resources/assessment.html">exit tickets</a>',
    "method": '<a href="{r}scientific-method.html">the scientific method page</a>',
}


# ------------------------------------------------------------------ start here

def start_here(page):
    page("start-here.html", "Start here | Teaching the Historical Sciences", """
<div class="case-head">
  <h1>Start here</h1>
  <p class="dek">New to the site? Here's a short path from your first visit to your first lesson.</p>
</div>
<div class="prose">
  <p class="callout">Teaching grades K&ndash;5? Start with the <a href="{r}elementary/index.html">elementary section</a> instead: short hands-on activities, each with a student sheet in English and Spanish. The steps below are for grades 6&ndash;12.</p>
  <ol class="start-steps">
    <li>
      <h2>Get the big idea <span class="time">10 minutes</span></h2>
      <p>Some sciences answer questions with experiments. Others, like geology, paleontology, evolutionary biology, and astronomy, also reconstruct events no one saw, from the traces those events left behind. That reasoning is just as rigorous, but students rarely see it named.</p>
      <p>Read <a href="{r}historical-sciences.html">What are the historical sciences?</a> Then skim the <a href="{r}toolkit.html">reasoning toolkit</a>: seven strategies, each with a question students can learn to ask, such as &ldquo;What else could explain this?&rdquo; New words are in the <a href="{r}glossary.html">glossary</a>.</p>
    </li>
    <li>
      <h2>Pick your first case <span class="time">10 minutes</span></h2>
      <p>We suggest <a href="{r}cases/cascadia.html">the Cascadia earthquake</a>. The traces are vivid, the two competing explanations are easy to state, and the evidence comes from tree rings, buried soils, Indigenous oral histories, and written records from Japan. Meteor Crater is a good choice in Arizona. Or <a href="{r}units.html">find the case that fits a unit you're teaching</a>.</p>
      <p>Read the case page, then print the <strong>student handout</strong> (PDF or editable Word file) from its &ldquo;At a glance&rdquo; box.</p>
    </li>
    <li>
      <h2>Teach it <span class="time">two or three class periods</span></h2>
      <p>The handout follows the same arc as every case: a puzzle, students' first ideas, the clues, competing explanations, and what scientists concluded. A few moves make it work:</p>
      <ul>
        <li><strong>Keep the answer back.</strong> Hold the last page of the handout until students have written their own explanation.</li>
        <li><strong>Release clues in rounds,</strong> the way they arrived historically, so students feel the evidence change the story.</li>
        <li><strong>Ask the toolkit questions out loud:</strong> What else could explain this? If that's true, what else should we find?</li>
      </ul>
    </li>
    <li>
      <h2>Check what students learned <span class="time">5 minutes</span></h2>
      <p>Use one of the <a href="{r}resources/assessment.html">exit tickets</a>, or score students' written explanations with the four-level rubric.</p>
    </li>
    <li>
      <h2>Then make it a habit</h2>
      <p>Open the year with the <a href="{r}resources/card-sort.html">card sort</a>, post a <a href="{r}resources/trace-of-the-month.html">Trace of the Month</a>, and have students <a href="{r}resources/backyard.html">build a case from their own backyard</a>. If students say you can't do science about the past, see <a href="{r}pushback.html">When students push back</a>.</p>
    </li>
  </ol>
  <p class="callout">Everything is free to use and adapt, with no sign-up. Questions or stories from your classroom are welcome: <a href="mailto:ron.gray@nau.edu">ron.gray@nau.edu</a>.</p>
</div>
""", description="A short path for new visitors: the big idea, a first case, how to teach it, and how to check what students learned.")


# ------------------------------------------------------------------ units

UNITS = [
    ("Opening the year: what is science?", "Students' picture of science as a single method.",
     ["cascadia"], ["meteor-crater"],
     f"The {R['sort']}, then {R['method']}. Start a {R['tom']}.", "Science and Engineering Practices; NGSS Appendix H (scientific investigations use a variety of methods)"),
    ("Rocks, layers, and Earth's history", "Reading the rock record and the geologic time scale.",
     ["scablands", "dinosaurs"], ["meteor-crater", "age-of-earth"],
     f"{R['traces']}; {R['tom']} (ripple marks, Grand Canyon layers).", "MS-ESS1-4, MS-ESS2-2, HS-ESS1-6"),
    ("Weathering, erosion, and landforms", "How processes reshape Earth's surface over different times and scales.",
     ["scablands"], ["meteor-crater"],
     f"{R['model']}; a {R['yard']} from a local wash, road cut, or worn path.", "MS-ESS2-2, HS-ESS2-5"),
    ("Earthquakes, plate tectonics, and natural hazards", "Using the past record of hazards to forecast the future.",
     ["cascadia"], [],
     f"{R['model']} (worked Cascadia example); {R['traces']}.", "MS-ESS3-2, MS-ESS2-3, HS-ESS3-1"),
    ("Evolution and the fossil record", "Common ancestry, fossils, and comparing anatomy and DNA.",
     ["whales"], ["marsupial-lion", "dinosaurs", "mitochondria"],
     f"{R['traces']}; {R['model']}.", "MS-LS4-1, MS-LS4-2, MS-LS4-3, HS-LS4-1"),
    ("Extinction and changing environments", "How sudden changes in Earth systems affect life.",
     ["dinosaurs"], ["marsupial-lion", "age-of-earth"],
     f"{R['traces']}; {R['exit']} on consilience.", "HS-LS4-5, HS-ESS2-7, MS-ESS1-4"),
    ("Cells and the origins of complex life", "Cell structure, organelles, and where they came from.",
     ["mitochondria"], [],
     f"{R['model']}; {R['exit']} on abduction.", "MS-LS1-2, HS-LS1-2, HS-LS4-1"),
    ("Atoms, isotopes, and radioactive decay", "Nuclear processes and using decay as a clock.",
     ["age-of-earth"], [],
     f"{R['traces']} (the lead-pollution hypothesis).", "HS-PS1-8, HS-ESS1-6"),
    ("Human impacts and environmental chemistry", "Pollution, evidence, and public policy.",
     ["age-of-earth"], [],
     f"{R['traces']}; discuss whose evidence counted, and why.", "HS-ESS3-4, MS-ESS3-3"),
    ("The universe and its stars", "The Big Bang, cosmic evidence, and how we know.",
     ["big-bang"], [],
     f"{R['traces']}; {R['exit']} on retrodiction.", "HS-ESS1-2, HS-ESS1-3"),
]


def units(page):
    rows = []
    for name, focus, main, also, routines, ngss in UNITS:
        cases = "<br>".join(c(s) for s in main)
        if also:
            cases += '<br><span class="also">Also: ' + ", ".join(c(s) for s in also) + "</span>"
        rows.append([f"<strong>{name}</strong><br><span class='also'>{focus}</span>", cases, routines, ngss])
    t = table(["If you're teaching", "Start with", "Routines and materials", "NGSS"], rows)
    page("units.html", "Fit it into your units | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>Fit it into the units you already teach</h1>
  <p class="dek">You don't need a new unit to teach historical reasoning. Find the unit you're already planning, then use a case or routine inside it.</p>
</div>
<div class="prose wide-table">
  {t}
  <h2>Making it fit</h2>
  <ul>
    <li><strong>Short on time?</strong> Use one case's evidence cards for a single class period, or post a Trace of the Month and spend five minutes on it each week.</li>
    <li><strong>Have more time?</strong> Teach a full case over two or three periods with the student handout, then assess with the rubric.</li>
    <li><strong>Teaching grades K&ndash;5?</strong> See the <a href="{{r}}elementary/index.html">elementary activities</a>, each built from one of these cases, and the <a href="{{r}}elementary/ngss.html">K&ndash;5 NGSS connections</a>.</li>
    <li><strong>Teaching middle school?</strong> Every case except the age of the Earth works in grades 6&ndash;8. The dinosaurs and Big Bang cases are best for grade 8 and up.</li>
    <li><strong>Want students to find the traces themselves?</strong> Finish a unit by having students <a href="{{r}}resources/backyard.html">build a case from their own backyard</a>.</li>
  </ul>
  <p>Looking by subject, grade, or strategy instead? Use the filters on the <a href="{{r}}cases/index.html">case studies page</a>. For how each case connects to the NGSS in more detail, see the &ldquo;At a glance&rdquo; box on each case page and the NGSS table on <a href="{{r}}classroom.html">In the classroom</a>.</p>
</div>
""", section="classroom.html", description="Find the case or routine that fits a unit you already teach, from rocks and fossils to atoms, cells, and the universe, with NGSS connections.")


# ------------------------------------------------------------------ research

def research(page):
    page("research.html", "The research behind this site | Teaching the Historical Sciences", """
<div class="case-head">
  <h1>The research behind this site</h1>
  <p class="dek">The cases, the toolkit, and the classroom routines rest on research in science education and the philosophy of science. Here's a plain-language summary, for teachers who want the background or need to explain the approach to colleagues.</p>
</div>
<div class="prose">
  <h2>The core idea: two ways of doing science</h2>
  <p>Philosopher Carol Cleland pointed out that scientists test hypotheses in two broad ways. In <strong>experimental science</strong>, a researcher controls conditions and repeats a test to see whether a predicted result happens. In <strong>historical science</strong>, a researcher explains a past event that can't be repeated. They propose several competing hypotheses, then search the present for a trace, a &ldquo;smoking gun,&rdquo; that one hypothesis predicts and the others don't. Cleland argues that neither approach is more rigorous than the other. Each fits the kind of question being asked.</p>
  <p>Adrian Currie adds that historical scientists succeed by being &ldquo;methodological omnivores.&rdquo; He introduced the term in a 2015 paper on how paleontologists reconstructed Australia&rsquo;s extinct &ldquo;marsupial lion&rdquo; from a few skeletons: they combine fossils, chemistry, models, analogies with the present, and anything else that can shed light on the past, often building new tools for a single question. The same paper describes <strong>investigative scaffolding</strong>: some evidence only becomes relevant once an earlier hypothesis is in place, so people tend to underestimate how much the past has left behind. The <a href="{r}toolkit.html">reasoning toolkit</a> names seven of the strategies historical scientists use, and explains <a href="{r}toolkit.html#scaffolding">scaffolding</a>.</p>

  <h2>Ron Gray's research</h2>
  <h3>Classroom inquiry is mostly experiments (2014)</h3>
  <p>Inquiry in secondary science classrooms leans heavily on experiments, even though fields such as evolutionary biology, cosmology, and paleontology aren't justified mainly by experimental methods. As a result, students rarely experience how those sciences work. Gray (2014) proposes using the distinction between experimental and historical science as a framework that teachers can use to look at their own inquiry practices and to bring more of science's methods into the classroom.</p>
  <h3>How teachers argue in each kind of science (2014)</h3>
  <p>Gray and Kang (2014) observed four experienced high school teachers through units on experimental topics and units on historical topics, and analyzed the arguments they presented to students. The arguments were fairly simple in structure, but they reflected the two different modes of inquiry in recognizable ways. That suggests teachers already have a starting point, and that making the difference explicit could help students reason more like scientists in each mode.</p>
  <h3>The reasoning strategies (2025)</h3>
  <p>Using the history of endosymbiotic theory, the idea that mitochondria were once free-living bacteria, Gray (2026) describes the reasoning strategies historical scientists use, such as retrodiction, consilience of evidence, and multiple working hypotheses. These are the strategies in the toolkit and in every case's &ldquo;Reasoning strategies&rdquo; section. The <a href="{r}cases/mitochondria.html">mitochondria case</a> comes from this paper.</p>
  <h3>Historical sciences and Indigenous knowledge (2026)</h3>
  <p>Gray (2026) connects the historical sciences with Indigenous knowledge and epistemic justice, the question of whose ways of knowing count as knowledge. Oral histories, like those about the Cascadia earthquake and the eruption that formed Crater Lake, are records of the past in their own right. See <a href="{r}many-ways.html">Many ways of knowing the past</a>.</p>

  <h2>Connections to the NGSS</h2>
  <p>The NGSS describe science as a set of practices, in the plural, and one of the nature of science themes in Appendix H is that scientific investigations use a variety of methods. Many performance expectations, from MS-ESS1-4 (the geologic time scale) to HS-LS4-1 (evidence for common ancestry), ask students to explain the past from present-day evidence. The historical sciences give students a way to do that well. For more, see <a href="{r}scientific-method.html">What about &ldquo;the scientific method&rdquo;?</a> and the NGSS table on <a href="{r}classroom.html">In the classroom</a>.</p>

  <h2>If you need to explain the approach</h2>
  <p>A few points that may help with a principal, department, or curriculum committee:</p>
  <ul>
    <li>It doesn't replace experiments. It adds the other half of how science works, which students meet in geology, evolution, and astronomy anyway.</li>
    <li>It is built on the NGSS practices: asking questions, constructing explanations, arguing from evidence, and developing and using models.</li>
    <li>It gives students a principled answer to &ldquo;you weren't there, so how do you know?&rdquo;, a challenge teachers of evolution and Earth history hear often.</li>
    <li>It is free, uses real cases from the scientific literature, and every source is listed on each case page.</li>
  </ul>

  <h2>References</h2>
  <ul class="sources">
    <li>Cleland, C. E. (2001). Historical science, experimental science, and the scientific method. <em>Geology, 29</em>(11), 987&ndash;990.</li>
    <li>Cleland, C. E. (2002). Methodological and epistemic differences between historical science and experimental science. <em>Philosophy of Science, 69</em>(3), 474&ndash;496. <a href="https://doi.org/10.1086/342455">doi.org/10.1086/342455</a></li>
    <li>Currie, A. (2015). Marsupial lions and methodological omnivory: Function, success and reconstruction in paleobiology. <em>Biology &amp; Philosophy, 30</em>(2), 187&ndash;209. <a href="https://doi.org/10.1007/s10539-014-9470-y">doi.org/10.1007/s10539-014-9470-y</a></li>
    <li>Currie, A. (2018). <em>Rock, bone, and ruin: An optimist's guide to the historical sciences.</em> MIT Press.</li>
    <li>Gray, R. (2014). The distinction between experimental and historical sciences as a framework for improving classroom inquiry. <em>Science Education, 98</em>(2), 327&ndash;341. <a href="https://doi.org/10.1002/sce.21098">doi.org/10.1002/sce.21098</a></li>
    <li>Gray, R., &amp; Kang, N.-H. (2014). The structure of scientific arguments by secondary science teachers: Comparison of experimental and historical science topics. <em>International Journal of Science Education, 36</em>(1), 46&ndash;65. <a href="https://doi.org/10.1080/09500693.2012.715779">doi.org/10.1080/09500693.2012.715779</a></li>
    <li>Gray, R. E. (2026). Reconstructing the past: Scientific reasoning in the historical sciences through the lens of endosymbiotic theory. <em>Science &amp; Education, 35</em>(4), 997&ndash;1016. <a href="https://doi.org/10.1007/s11191-025-00664-x">doi.org/10.1007/s11191-025-00664-x</a></li>
    <li>Gray, R. E. (2026). Beyond representation: Epistemic justice in science education through the historical sciences and Indigenous knowledge. <em>Science &amp; Education.</em> <a href="https://doi.org/10.1007/s11191-026-00728-6">doi.org/10.1007/s11191-026-00728-6</a></li>
    <li>National Research Council. (2012). <em>A framework for K&ndash;12 science education: Practices, crosscutting concepts, and core ideas.</em> National Academies Press.</li>
  </ul>
  <p>For more books and articles, see <a href="{r}reading.html">Readings</a>. To cite this site, see <a href="{r}about.html">About</a>.</p>
</div>
""", section="about.html", description="A plain-language summary of the research in science education and philosophy of science behind the site, with references.")


# ------------------------------------------------------------------ professional learning

def professional_learning(page):
    page("professional-learning.html", "Professional learning | Teaching the Historical Sciences", """
<div class="case-head">
  <p><a href="{r}about.html">About</a></p>
  <h1>Professional learning</h1>
  <p class="dek">Workshops for science teachers, coaches, and districts on teaching the historical sciences: how scientists reason about the past, and how to bring that reasoning into K&ndash;12 classrooms.</p>
</div>
<div class="prose">
  <h2>What a workshop looks like</h2>
  <p>Teachers learn the way their students will. They work through a real case as learners, sorting evidence, weighing competing explanations, and arguing about what happened, then step back to look at the reasoning they used and how to teach it. Every session uses the free cases and materials on this site, so teachers leave with everything they need to teach the next week.</p>

  <h2>Topics</h2>
  <p>Workshops are built from these topics, chosen to fit your goals:</p>
  <ul class="pl-topics">
    <li><strong>The other half of science.</strong> What the historical sciences are, how they differ from experimental science, and why it matters for students' understanding of science.</li>
    <li><strong>The reasoning toolkit.</strong> Seven strategies scientists use to reason about the past, such as multiple working hypotheses, retrodiction, and consilience of evidence, and the questions that make each one visible to students.</li>
    <li><strong>Teaching a case.</strong> Experiencing a case as learners, then planning how to release evidence, run discussions, and keep the answer back.</li>
    <li><strong>Building your own case.</strong> Finding traces of the past in your own community and turning them into investigations, including <a href="{r}resources/backyard.html">backyard cases</a> students can explore themselves.</li>
    <li><strong>Assessing historical reasoning.</strong> Exit tickets, a rubric, and looking together at student work.</li>
    <li><strong>When students push back.</strong> Responding to &ldquo;you weren't there, so how do you know?&rdquo; in units on evolution, Earth history, and the age of the universe.</li>
    <li><strong>Many ways of knowing the past.</strong> How the historical sciences and Indigenous knowledge can each inform our understanding of the past, and how to bring both into the classroom respectfully.</li>
    <li><strong>Connecting to the NGSS.</strong> Using the historical sciences to address the science and engineering practices and performance expectations in Earth, life, and space science.</li>
  </ul>

  <h2>Formats</h2>
  <div class="pl-formats">
    <div><h3>Conference session</h3><p>60 to 90 minutes. A hands-on taste: one case and the reasoning toolkit.</p></div>
    <div><h3>One-day workshop</h3><p>Two cases, the toolkit, and planning time to adapt materials for your classes.</p></div>
    <div><h3>Two- or three-day institute</h3><p>Deeper work on the toolkit, assessment, and designing your own local case, with time to plan a unit.</p></div>
    <div><h3>Virtual sessions</h3><p>Shorter online sessions, alone or as follow-up during the school year.</p></div>
  </div>
  <p>Workshops can be held at your school or district, and adapted for elementary, middle school, high school, or mixed groups. They also work well for teacher educators and methods courses preparing new science teachers.</p>

  <h2>Who it's for</h2>
  <p>Science teachers in grades 6&ndash;12, elementary teachers who teach science, instructional coaches, curriculum specialists, district science leaders, and teacher educators.</p>

  <h2>Who leads it</h2>
  <p>Workshops are led by Ron Gray, J. Lawrence Walkup Distinguished Professor and Chair of the Department of STEM Education at Northern Arizona University and a former middle school science teacher. His research on the historical sciences in science education is the basis for this site. See <a href="{r}research.html">The research behind this site</a>.</p>

  <h2>Plan a workshop</h2>
  <p>Email <a href="mailto:ron.gray@nau.edu?subject=Professional%20learning%20request">ron.gray@nau.edu</a> with your timeline, goals, the grade levels and number of participants, and whether you'd like an in-person or virtual session. You'll get a proposal and a quote. Costs usually include a workshop fee and, for in-person sessions, travel.</p>

  <h2>On your own, for free</h2>
  <p>Everything on this site is free, and it works well for a professional learning community or a self-guided study. One way to do it in four meetings:</p>
  <ol>
    <li><strong>The big idea.</strong> Before meeting, read <a href="{r}historical-sciences.html">What are the historical sciences?</a> Together, do the <a href="{r}resources/card-sort.html">card sort</a> yourselves and discuss where your own units fall.</li>
    <li><strong>A case as learners.</strong> Work through a case's student handout as students would, then look at the <a href="{r}toolkit.html">reasoning toolkit</a> and name the strategies you used.</li>
    <li><strong>Teach it.</strong> Each member teaches a case or routine. Bring back student work and score it together with the <a href="{r}resources/assessment.html">rubric</a>.</li>
    <li><strong>Make it local.</strong> Plan a <a href="{r}resources/backyard.html">backyard case</a> for your community, and decide where historical reasoning fits in your units using <a href="{r}units.html">Fit it into your units</a>.</li>
  </ol>
</div>
""", section="about.html", description="Workshops and professional learning on teaching the historical sciences for K-12 science teachers, coaches, and districts, plus a free four-meeting plan for teacher groups.")



# ------------------------------------------------------------------ glossary

GLOSSARY = [
    ("Abduction", "Reasoning from puzzling evidence to the explanation that best accounts for it. Philosophers sometimes reserve the word for coming up with a hypothesis, and call choosing among hypotheses <em>inference to the best explanation</em>.", "toolkit/abduction.html"),
    ("Assumption", "Something taken as true in order to reason from a trace to a conclusion, such as how fast a clock ticks or how a mineral forms. Many wrong turns in the cases on this site came from an assumption, not from bad evidence.", None),
    ("Consilience of evidence", "Independent lines of evidence, from different methods or fields, pointing to the same answer. The word comes from William Whewell (1840). Agreement counts only if the lines are truly independent.", "toolkit/consilience.html"),
    ("Convergence map", "A diagram with an explanation in the center and an arrow for each line of evidence that supports it. A good way to ask which arrows are strongest and which depend on each other.", "templates.html"),
    ("Experimental science", "Science that tests ideas by setting up conditions and making something happen, again and again, while controlling other variables.", "historical-sciences.html"),
    ("Half-life", "The time it takes for half of the atoms of a radioactive element to decay into another element. Uranium-238&rsquo;s half-life is about 4.5 billion years; carbon-14&rsquo;s is about 5,730 years.", "cases/age-of-earth.html"),
    ("Historical science", "Science that explains what we observe today by working out the particular past events that caused it, from the traces those events left. Geology, paleontology, evolutionary biology, cosmology, and archaeology all do this.", "historical-sciences.html"),
    ("Hypothesis", "A proposed explanation that can be checked against evidence. In the historical sciences, a hypothesis is usually about what happened and why.", None),
    ("Inference", "A conclusion reached by reasoning from evidence, rather than seen directly. &ldquo;The land dropped suddenly&rdquo; is an inference; &ldquo;the soil is buried under tidal mud&rdquo; is an observation.", None),
    ("Investigative scaffolding", "Philosopher Adrian Currie&rsquo;s term for earlier findings that make later clues meaningful. A clue can mean nothing until a hypothesis gives it a job to do.", "toolkit.html#scaffolding"),
    ("Methodological omnivore", "Currie&rsquo;s description of historical scientists: they use whatever tools help, from fieldwork and lab experiments to computer models and comparisons with living things.", "toolkit.html"),
    ("Model", "A simplified account of how something works or how a trace formed, used to reason, calculate, and test. A drawing, a physical model, an equation, and a computer simulation can all be models.", "toolkit/models.html"),
    ("Model-based inference", "Using models to connect traces to the past events that made them, and checking that the models work.", "toolkit/models.html"),
    ("Multiple working hypotheses", "Keeping several explanations in play and testing them against each other, instead of committing early to a favorite. Described by geologist T. C. Chamberlin in 1890.", "toolkit/hypotheses.html"),
    ("Narrative reasoning", "Building one coherent, causally sensible story that fits every piece of evidence in the right order.", "toolkit/narrative.html"),
    ("Observation", "What can be seen or measured directly, such as a layer of sand or a tree ring. Students often offer a conclusion as if it were an observation.", None),
    ("Oral history", "Knowledge about the past passed down by speaking, story, and song. Many Indigenous oral histories record real events, such as the 1700 Cascadia earthquake.", "many-ways.html"),
    ("Proxy", "A trace that stands in for something no one measured at the time, such as air bubbles in ice standing in for ancient air, or tree-ring width standing in for past rainfall.", "toolkit/models.html"),
    ("Reasoning from analogy", "Using processes we can observe today to understand similar events in the past, while asking where the comparison breaks down.", "toolkit/analogy.html"),
    ("Retrodiction", "Testing an explanation of the past by working out what traces it implies, then looking for them. Some writers use the word for any inference from the present to the past.", "toolkit/retrodiction.html"),
    ("Smoking gun", "Philosopher Carol Cleland&rsquo;s term for a trace that clearly singles out one hypothesis, such as coesite at Meteor Crater. A smoking gun is only as good as what we know about how the trace forms.", "toolkit.html#smoking-guns"),
    ("Theory", "In science, a well-tested explanation that ties many observations together, such as plate tectonics or evolution. Not a hunch.", "pushback.html"),
    ("Trace", "Anything a past event left behind that we can study today: a fossil, a rock layer, a crater, a chemical signature, a written record.", "historical-sciences.html"),
    ("Uniformitarianism", "The principle that &ldquo;the present is the key to the past.&rdquo; It packs together two ideas: that the same laws of nature worked in the past (which geologists rely on), and that change always happened at today&rsquo;s slow rates (which the Channeled Scablands showed isn&rsquo;t always true).", "cases/scablands.html"),
]


def glossary(page):
    items = ""
    for term, text, link in GLOSSARY:
        more = f' <a href="{{r}}{link}">More</a>' if link else ""
        items += f'\n    <dt id="{term.lower().replace(" ", "-")}">{term}</dt>\n    <dd>{text}{more}</dd>'
    page("glossary.html", "Glossary | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>Glossary</h1>
  <p class="dek">The words this site uses for reasoning about the past, in plain language.</p>
</div>
<div class="prose">
  <dl class="glossary">{items}
  </dl>
</div>
""", description="Plain-language definitions of the terms used on this site: retrodiction, consilience, abduction, smoking gun, trace, proxy, and more.")


def build(page):
    glossary(page)
    professional_learning(page)
    start_here(page)
    units(page)
    research(page)
