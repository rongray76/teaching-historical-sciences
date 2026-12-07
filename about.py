"""About page and When students push back page."""

CHALLENGES = [
    ("“Were you there? Nobody saw it, so how can anyone know?”",
     "Often a sincere question about evidence. Many students have only ever heard that science means watching something happen or running an experiment.",
     "We reason about events no one witnessed all the time. Detectives solve cases from fingerprints and footprints, and courts convict on physical evidence with no eyewitness at all. Eyewitness memory is often less reliable than the traces themselves. Historical scientists work the same way: the past left traces, and those traces can be measured, compared, and checked by anyone.",
     "Work through <a href=\"{r}cases/meteor-crater.html\">Meteor Crater</a>. No one saw the impact, yet students can see how iron fragments, overturned rock layers, and coesite rule out the alternatives. Then ask: “What would count as evidence if no one was there?”"),
    ("“It’s just a theory.”",
     "In everyday speech, a theory is a hunch. Students are using the word correctly for daily life, just not the way scientists use it.",
     "In science, a theory is a well-tested explanation that ties many observations together. Gould’s essay “Evolution as Fact and Theory” makes the point well: conclusions that rest on inference rather than direct observation can be just as secure.",
     "Have students sort statements into “observation,” “inference,” and “theory,” then find an example of each in a case they’ve studied."),
    ("“You can’t do an experiment on the past, so it isn’t real science.”",
     "School science often presents the controlled experiment as the only scientific method, so this conclusion is a reasonable one for students to reach.",
     "Historical scientists test their ideas by predicting traces no one has found yet, then going to look. If the dinosaurs died from an impact, there should be a crater of the right age somewhere. Years after the idea was proposed, the buried Chicxulub crater was found. Philosopher Carol Cleland calls evidence like this a “smoking gun.” Historical scientists also run experiments when they can, such as test explosions that make craters like Meteor Crater. See also <a href=\"{r}scientific-method.html\">What about “the scientific method”?</a>",
     "Use the <a href=\"{r}cases/dinosaurs.html\">end of the dinosaurs</a> case and stop before the crater is found. Ask students what the impact hypothesis predicts, and where they would look."),
    ("“That was millions of years ago. There can’t be enough evidence left.”",
     "A reasonable intuition. Bones rot, rocks erode, and most living things never become fossils. Some philosophers of science, notably Derek Turner, have argued that certain questions about the past can never be answered.",
     "Traces do get lost, and some questions may stay open. But philosopher Adrian Currie argues that betting against historical science is a bad bet. Scientists keep inventing new ways to pull evidence out of what survives. From a few skeletons, paleontologists worked out how Australia&rsquo;s extinct &ldquo;marsupial lion&rdquo; moved and hunted: they compared its limb proportions with living mammals, estimated its bite force by treating its jaw as a lever, and compared its skull with dogs and cats. It turned out to be less like a lion than a stocky, hard-biting hunter. And when studies of claw marks in a cave (2016) and the first complete skeletons (2018) were published, scientists learned it could climb too. See <a href=\"{r}cases/marsupial-lion.html\">the marsupial lion case</a>. And some clues only become meaningful once an earlier idea points to them, so we tend to underestimate how much evidence is out there. In 1950, no one could read DNA, yet DNA later helped settle where whales came from.",
     "Before revealing the later evidence in the <a href=\"{r}cases/whales.html\">whale case</a>, ask students to list every kind of evidence that could possibly tell us which land animals whales came from. Then compare their list with what scientists actually used. Which kinds of evidence did no one expect?"),
    ("“Scientists keep changing their minds, so why trust them now?”",
     "Students hear about reversals in the news and reasonably wonder whether today’s answer will last.",
     "Changing your mind when the evidence changes is how science corrects itself. J Harlen Bretz proposed giant floods in the 1920s and was rejected for decades. As evidence accumulated, the field came around. Some conclusions are also far more settled than others, and good science is clear about which is which.",
     "Read the <a href=\"{r}cases/scablands.html\">Channeled Scablands</a> case. Then look at the “What’s still debated” section of any case and ask: “Which parts are settled, which are open, and how can you tell?”"),
    ("“If you can’t prove it 100%, it’s just an opinion.”",
     "Students often think there are only two options: proven fact or personal opinion.",
     "Science deals in degrees of confidence, and confidence grows when independent lines of evidence agree. When tree rings, buried soils, Japanese written records, and Indigenous oral histories all point to the same great earthquake around 1700, the agreement is very hard to explain any other way.",
     "Have students build an evidence convergence map for a case (the <a href=\"{r}templates.html\">blank template</a> is printable) and discuss: “Which line of evidence, if it disappeared, would change your confidence the most?”"),
    ("“This goes against what my family believes.”",
     "This one is about identity, not evidence, and it deserves care.",
     "You don’t need to ask students to change their beliefs. Your job is to help them understand what scientists have concluded and how they reached those conclusions. Students can learn the reasoning and evaluate the evidence without being asked to give anything up. Many people of faith accept the scientific account of Earth’s history and evolution.",
     "Keep the focus on “What does the evidence support, and how strongly?” rather than “Do you believe this?” Avoid putting a student on the spot in front of the class. A private conversation usually goes better."),
]


def _challenges():
    out = ""
    for q, behind, response, move in CHALLENGES:
        out += f"""
  <section class="challenge">
    <h3>{q}</h3>
    <p><strong>What’s often behind it.</strong> {behind}</p>
    <p><strong>A response.</strong> {response}</p>
    <p class="try"><strong>Try this.</strong> {move}</p>
  </section>"""
    return out


def build(page):
    page("pushback.html", "When students push back | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>When students push back</h1>
  <p class="dek">Evolution, deep time, and climate science can draw challenges. The historical sciences give you a way to respond that focuses on evidence and reasoning, not on winning an argument.</p>
</div>
<div class="prose">
  <h2>Start from how we know</h2>
  <p>Most challenges to evolution or the age of the Earth are really questions about how anyone can know what happened in the past. That is exactly what this site is about. When students learn how historical scientists reason, many of their objections turn into good scientific questions.</p>
  <ul>
    <li><strong>Treat questions as sincere.</strong> Most students who push back are asking something real. Take the question seriously before answering it.</li>
    <li><strong>Shift from belief to evidence.</strong> Ask “What does the evidence support, and how strongly?” rather than “Do you believe this?”</li>
    <li><strong>Practice on low-stakes cases first.</strong> Students can learn to reason about the past with <a href="{{r}}cases/cascadia.html">Cascadia</a> or <a href="{{r}}cases/meteor-crater.html">Meteor Crater</a> before applying the same reasoning to topics that feel more personal.</li>
    <li><strong>Be honest about uncertainty.</strong> Every case on this site has a section on what’s still debated. Showing students what scientists don’t know makes what they do know more credible.</li>
  </ul>

  <h2>Challenges you might hear</h2>
  {_challenges()}

  <h2>If parents or administrators have concerns</h2>
  <p>Share how you teach: students examine evidence and reasoning, and they aren’t asked to give up their beliefs. It can help to point to the professional consensus. The National Science Teachers Association’s position statement on teaching evolution says administrators and school boards should support teachers as they implement curricula that emphasize evolution.</p>
  <p>If you face pressure to drop or water down these topics, the National Center for Science Education supports teachers who teach evolution, climate change, and the nature of science, and you can contact them for advice.</p>
  <ul class="sources">
    <li><a href="https://www.nsta.org/about/positions/evolution.aspx">NSTA position statement: The Teaching of Evolution</a></li>
    <li><a href="https://www.nsta.org/evolution/">NSTA questions and answers on teaching evolution</a></li>
    <li><a href="https://ncse.ngo/">National Center for Science Education</a></li>
  </ul>

  <h2>Go deeper</h2>
  <ul class="sources">
    <li>Cleland, C. E. (2001). Historical science, experimental science, and the scientific method. <em>Geology, 29</em>(11), 987&ndash;990.</li>
    <li>Currie, A. (2015). Marsupial lions and methodological omnivory: Function, success and reconstruction in paleobiology. <em>Biology &amp; Philosophy, 30</em>(2), 187&ndash;209.</li>
    <li>Gould, S. J. (1981, May). Evolution as fact and theory. <em>Discover.</em></li>
    <li>Gray, R. (2014). The distinction between experimental and historical sciences as a framework for improving classroom inquiry. <em>Science Education, 98</em>(2), 327&ndash;341.</li>
  </ul>
  <p>More on the <a href="{{r}}reading.html">Books and articles</a> page.</p>
</div>
""", description="How to respond when students challenge evolution, deep time, or other conclusions about the past, using the reasoning of the historical sciences.")

    page("about.html", "About | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>About this site</h1>
  <p class="dek">Free materials to help teachers show students how science reconstructs the past.</p>
</div>
<div class="prose">
  <h2>Why this site exists</h2>
  <p>Most school science presents one way of knowing: form a hypothesis, run a controlled experiment, repeat. Geology, paleontology, evolutionary biology, and cosmology often work differently. They reconstruct events that happened once, long ago, from the traces those events left behind. When students never see this kind of reasoning, they can come away thinking these sciences are less rigorous. This site is meant to change that, with real cases, printable classroom materials, and practical routines for grades 6&ndash;12, plus hands-on activities for grades K&ndash;5.</p>

  <h2>Who made it</h2>
  <div class="about-who">
  <figure class="about-photo">
    <img src="{{r}}assets/img/ron-gray.jpg" alt="Ron Gray standing on a rocky overlook in front of tall red sandstone cliffs" width="720" height="900">
  </figure>
  <p>Teaching the Historical Sciences was created by Ron Gray, J. Lawrence Walkup Distinguished Professor and Chair of the Department of STEM Education at Northern Arizona University and co-editor of the journal <em>Science Education</em>. Before working in teacher education, Ron taught middle school science in Salem, Oregon. He earned his doctorate at Oregon State University, where he also studied the history and philosophy of science.</p>
  </div>

  <h2>The research behind it</h2>
  <p>The site draws on three of Ron’s papers, and on philosophers of science such as Carol Cleland and Adrian Currie who have studied how the historical sciences work.</p>
  <ul class="sources">
    <li>Gray, R. (2014). The distinction between experimental and historical sciences as a framework for improving classroom inquiry. <em>Science Education, 98</em>(2), 327&ndash;341. <a href="https://doi.org/10.1002/sce.21098">doi.org/10.1002/sce.21098</a></li>
    <li>Gray, R. E. (2026). Reconstructing the past: Scientific reasoning in the historical sciences through the lens of endosymbiotic theory. <em>Science &amp; Education, 35</em>(4), 997&ndash;1016. <a href="https://doi.org/10.1007/s11191-025-00664-x">doi.org/10.1007/s11191-025-00664-x</a></li>
    <li>Gray, R. E. (2026). Beyond representation: Epistemic justice in science education through the historical sciences and Indigenous knowledge. <em>Science &amp; Education.</em> <a href="https://doi.org/10.1007/s11191-026-00728-6">doi.org/10.1007/s11191-026-00728-6</a></li>
  </ul>
  <p>The 2014 paper makes the case for bringing historical sciences into classroom inquiry. The 2025 paper describes the reasoning strategies used throughout the site, such as retrodiction, consilience, and multiple working hypotheses. The 2026 paper connects the historical sciences to Indigenous knowledge and epistemic justice. For a plain-language summary, see <a href="{{r}}research.html">The research behind this site</a>. For more, see <a href="{{r}}reading.html">Books and articles</a>.</p>

  <h2>Workshops and professional learning</h2>
  <p>Ron leads workshops for teachers, coaches, and districts, from conference sessions to multi-day institutes, in person or online. Teacher groups can also use the site on their own with a free four-meeting plan. See <a href="{{r}}professional-learning.html">Professional learning</a>.</p>

  <h2>Using and sharing the materials</h2>
  <p>Everything on this site is free for teachers. Text and classroom materials are licensed under <a href="https://creativecommons.org/licenses/by-nc/4.0/" rel="license">Creative Commons Attribution-NonCommercial 4.0</a>: you may copy, adapt, and share them for noncommercial purposes, with credit. Images are credited on each page and keep their own licenses.</p>
  <p>To cite the site:</p>
  <p class="cite-block">Gray, R. E. (2026). <em>Teaching the historical sciences.</em> https://www.teachingthehistoricalsciences.com</p>

  <h2>Get in touch</h2>
  <p>Questions, suggestions, corrections, or stories from your classroom are all welcome. Email <a href="mailto:ron.gray@nau.edu">ron.gray@nau.edu</a>.</p>
</div>
""", description="About Teaching the Historical Sciences: who made it, the research behind it, and how to use and cite the materials.")
