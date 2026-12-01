"""What about "the scientific method"? A teacher-facing page on the five-step poster."""
from pages import table

POSTER_STEPS = ["Ask a question", "Form a hypothesis", "Do an experiment", "Analyze the data", "Draw a conclusion"]


def _poster():
    steps = "".join(f'<li><span>{i}</span>{s}</li>' for i, s in enumerate(POSTER_STEPS, 1))
    return f"""<figure class="poster-fig">
    <div class="poster" aria-hidden="true"><p class="poster-title">The Scientific Method</p><ol>{steps}</ol></div>
    <figcaption>The poster in many science classrooms. It isn&rsquo;t wrong about everything, but it describes one kind of investigation as if it were all of science.</figcaption>
  </figure>"""


def build(page):
    compare = table(
        ["The poster says", "What scientists actually do"],
        [
            ["Science follows a fixed order of steps.",
             "Scientists move back and forth among many activities: observing, questioning, modeling, arguing, testing, revising. Where they start and what comes next depend on the problem."],
            ["The experiment is how ideas get tested.",
             "Experiments are one powerful way. Geologists, paleontologists, and astronomers also test ideas by predicting traces no one has found yet and going to look, as when the dinosaur impact idea predicted a buried crater."],
            ["One hypothesis at a time.",
             "Scientists often keep several explanations in play and let the evidence decide among them, as Gilbert did at Meteor Crater."],
            ["A conclusion ends the process.",
             "Conclusions stay open to new evidence. Bretz&rsquo;s flood idea was rejected for decades before new evidence won it acceptance."],
            ["A scientist works through the steps alone.",
             "Science is a community activity. Ideas are argued over, checked, and built on by many people, sometimes over generations."],
        ])
    page("scientific-method.html", "What about “the scientific method”? | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>What about &ldquo;the scientific method&rdquo;?</h1>
  <p class="dek">The five-step poster is in many science classrooms. Here is where it came from, what it leaves out, and what to teach instead.</p>
</div>
<div class="prose">
  {_poster()}

  <h2>A useful idea that became a recipe</h2>
  <p>Most of us learned science as a sequence: ask a question, form a hypothesis, run an experiment, analyze the data, draw a conclusion. The poster gets one important thing right. Science tests ideas against evidence. But it presents a single kind of investigation, the controlled experiment, as if it were the way all science works.</p>
  <p>Scientists don&rsquo;t follow one method. The National Research Council made this point when it wrote the framework behind the Next Generation Science Standards. It chose to describe science as a set of <em>practices</em>, in the plural, partly to avoid the mistaken impression that there is one approach common to all science, a single &ldquo;scientific method.&rdquo; In reality, it says, practicing scientists use a broad range of methods.</p>

  <h2>Where the steps came from</h2>
  <p>The tidy list didn&rsquo;t come from scientists describing their work. It came largely from education. In his 1910 book <em>How We Think</em>, the philosopher John Dewey described how people work through a problem: noticing a difficulty, pinning it down, suggesting a solution, reasoning out what would follow, and checking it against further observation. Dewey meant it as a picture of thoughtful problem solving in general. As historian of science education John Rudolph has shown, textbook writers and teachers turned that passage into a fixed procedure for doing science, and it hardened into the poster we know.</p>
  <p>Rudolph describes the result as a &ldquo;facile stereotype of some non-existent, singular scientific method.&rdquo; His book <em>How We Teach Science</em> (2019) tells the full story of how the process of science has been portrayed in American schools over the past 150 years.</p>

  <h2>What the poster leaves out</h2>
  {compare}

  <h2>Why this matters for the historical sciences</h2>
  <p>If science means running an experiment, then geology, paleontology, evolutionary biology, and cosmology look like second-class science. No one can rerun the end of the dinosaurs or the 1700 Cascadia earthquake. Students who have only seen the poster can reasonably conclude that conclusions about the past are guesses, or &ldquo;just a theory.&rdquo;</p>
  <p>Philosopher Carol Cleland makes the case that historical science is not a weaker version of experimental science but a different way of testing ideas. Experimental scientists test a hypothesis by controlling conditions and trying to make something happen. Historical scientists test competing hypotheses by searching for traces that only one of them would explain: Cleland&rsquo;s &ldquo;smoking gun.&rdquo; Both are rigorous. Both test ideas against the world. The <a href="{{r}}historical-sciences.html">historical sciences page</a> explains this in more detail, and the <a href="{{r}}toolkit.html">reasoning toolkit</a> describes seven strategies historical scientists use instead of a fixed set of steps.</p>
  <p>The toolkit isn&rsquo;t a new poster with seven steps. The strategies overlap, and scientists use them together and in no set order.</p>

  <h2>In your classroom</h2>
  <ul>
    <li><strong>Keep the logic, drop the recipe.</strong> The core idea on the poster is worth keeping: we test ideas against evidence. What students should let go of is the idea that there is one fixed order or one kind of test.</li>
    <li><strong>Put something else on the wall.</strong> Post the eight NGSS science and engineering practices, the <a href="{{r}}toolkit.html">toolkit questions</a> (&ldquo;What else could explain this?&rdquo; &ldquo;If our explanation is right, what should we find?&rdquo;), or the University of California Museum of Paleontology&rsquo;s <a href="https://undsci.berkeley.edu/understanding-science-101/how-science-works/the-real-process-of-science/">&ldquo;How science works&rdquo; flowchart</a>, which shows science as a web of activities rather than a line.</li>
    <li><strong>Test the poster against a real case.</strong> Give students the five steps and a case such as <a href="{{r}}cases/cascadia.html">the 1700 Cascadia earthquake</a>. Ask: which steps did the scientists actually do? Which didn&rsquo;t fit? What did they do that isn&rsquo;t on the poster? Students usually find that the most important moves, like matching ghost forests to Japanese tsunami records, aren&rsquo;t on it at all.</li>
    <li><strong>Trace a scientist&rsquo;s path.</strong> The Understanding Science site has a <a href="https://undsci.berkeley.edu/lessons/pdfs/introducing_flowchart_hs.pdf">free lesson</a> in which students plot Walter Alvarez&rsquo;s work on the dinosaur extinction onto the flowchart. It pairs well with <a href="{{r}}cases/dinosaurs.html">our dinosaur case</a>.</li>
    <li><strong>If your school or science fair requires the steps,</strong> treat them as one way to <em>report</em> an investigation, not a description of how it went. Ask students to add a short &ldquo;how we really figured it out&rdquo; reflection, and allow projects that test ideas with observations and traces, not only experiments.</li>
  </ul>

  <div class="callout">
    <h3>When a student says, &ldquo;But you can&rsquo;t do an experiment on the past&rdquo;</h3>
    <p>That conclusion follows naturally from the poster, so it deserves a real answer. See <a href="{{r}}pushback.html">When students push back</a> for ways to respond.</p>
  </div>

  <h2>Go deeper</h2>
  <ul class="sources">
    <li>Rudolph, J. L. (2019). <em>How we teach science: What&rsquo;s changed, and why it matters.</em> Harvard University Press.</li>
    <li>Rudolph, J. L. (2007). An inconvenient truth about science education. <em>Teachers College Record</em> (online, ID 13216).</li>
    <li>Dewey, J. (1910). <em>How we think.</em> D. C. Heath.</li>
    <li>Cleland, C. E. (2001). Historical science, experimental science, and the scientific method. <em>Geology, 29</em>(11), 987&ndash;990.</li>
    <li>Gray, R. (2014). The distinction between experimental and historical sciences as a framework for improving classroom inquiry. <em>Science Education, 98</em>(2), 327&ndash;341.</li>
    <li>National Research Council. (2012). <em>A framework for K&ndash;12 science education: Practices, crosscutting concepts, and core ideas</em> (Chapter 3). National Academies Press. <a href="https://www.nationalacademies.org/read/13165/chapter/7">Free to read online</a>.</li>
    <li>Bacolor, R., Peterman, T., Chowning, J., &amp; Bell, P. (2015). <em>Why focus on science and engineering practices, and not &ldquo;inquiry&rdquo;? Why is &ldquo;the scientific method&rdquo; mistaken?</em> STEM Teaching Tools Brief 32. <a href="http://stemteachingtools.org/brief/32">stemteachingtools.org/brief/32</a></li>
    <li>University of California Museum of Paleontology. <em>Understanding Science: How science works.</em> <a href="https://undsci.berkeley.edu/understanding-science-101/how-science-works/">undsci.berkeley.edu</a></li>
  </ul>
</div>
""", section="classroom.html",
         description="Where the five-step scientific method came from, what it leaves out, and what to teach instead, especially for the historical sciences.")
