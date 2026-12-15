"""One page per reasoning strategy (toolkit/<anchor>.html), plus the hub's strategy cards.

The core text for each strategy (what it is, in science, with students, watch out, NGSS) lives in
hs_pages.STRATEGIES. This module adds what the one-page toolkit had no room for: sentence starters,
a classroom moment from one case, how it differs from its nearest neighbor, the matching exit ticket,
and how the strategy shows up in each case (text from case_reasoning.REASONING, spotlights first).
Strategies stay in the book's order; they are not grouped or numbered.
"""

from pages import figure

# anchor: dict(stems, moment=(case slug, case title, text), confused=(other anchor, text))
EXTRA = {
    "hypotheses": dict(
        stems=["Another explanation could be&hellip;",
               "If it were ___, we&rsquo;d expect to find ___. If it were ___, we&rsquo;d expect ___.",
               "We can&rsquo;t rule out ___ yet, because&hellip;",
               "We crossed out ___ because the trace ___ doesn&rsquo;t fit it."],
        moment=("meteor-crater", "Meteor Crater",
                "Put two explanations on the board: a steam explosion and an iron meteorite. Then hand out Gilbert&rsquo;s 1891 survey results, which found no buried iron and a rim that held about as much rock as the hole. Most students will cross out the meteorite, just as Gilbert did. Later, reveal the iron fragments, the flipped rim layers, and the coesite found in 1960. The impact idea comes back. Ask: what made it reasonable to cross it out, and what should crossing out require?"),
        confused=("Abduction", "toolkit/abduction.html", "Multiple working hypotheses keeps several explanations alive and tests each one. Abduction weighs them and picks the one that best explains everything so far. Real investigations go back and forth between the two: generate, test, choose, and generate again when new evidence arrives."),
    ),
    "abduction": dict(
        stems=["The explanation that accounts for the most evidence is ___, because&hellip;",
               "___ explains the ___, but it can&rsquo;t explain the ___.",
               "Our best explanation so far is ___. It would change if we found&hellip;",
               "What would have to be true for this evidence to make sense?"],
        moment=("dinosaurs", "The end of the dinosaurs",
                "Hand out a single clue: a thin clay layer, found around the world at the level where dinosaur fossils stop, packed with iridium, a metal rare in Earth&rsquo;s crust but far more concentrated in many meteorites. Ask groups what could explain all three facts at once: thin, worldwide, and rich in iridium. List every idea, then ask which explains the most with the fewest loose ends. Students are doing what the Alvarez team did in 1980."),
        confused=("Retrodiction", "toolkit/retrodiction.html", "Abduction runs from evidence to explanation: what best explains what we see? Retrodiction runs the other way, from an explanation to evidence no one has found yet: if that explanation is right, what else should be out there? The asteroid idea came from abduction; the search for its crater was retrodiction."),
    ),
    "analogy": dict(
        stems=["This is like ___ today, because&hellip;",
               "Today we can watch ___, so in the past&hellip;",
               "The comparison breaks down because&hellip;",
               "Is there anything alive or happening today that really matches this?"],
        moment=("marsupial-lion", "The marsupial lion",
                "Show students the marsupial lion&rsquo;s limb proportions alongside a Tasmanian devil&rsquo;s and a koala&rsquo;s. Ask which living animal it&rsquo;s most like, and what that suggests about how it moved. Then ask the harder question: is anything alive today really built like this animal? When the claw marks and the complete skeleton arrive, students see how a reasonable comparison can still point the wrong way."),
        confused=("Model-based inference", "toolkit/models.html", "An analogy borrows a similar case from today: a modern earthquake, a living animal, a stream ripple. A model is a worked-out account of how a trace forms, often built from many analogies plus physics or chemistry. Analogies suggest; models let you calculate and test."),
    ),
    "consilience": dict(
        stems=["___ and ___ come from completely different kinds of evidence, and both point to&hellip;",
               "Even without ___, we would still have&hellip;",
               "These two lines aren&rsquo;t really independent, because&hellip;",
               "Which line of evidence, if it disappeared, would change our confidence most?"],
        moment=("cascadia", "The Cascadia earthquake",
                "Give each group a different line of evidence: ghost-forest tree rings, Japanese tsunami records, buried soils and sand, or Indigenous oral histories. Each group works out what its evidence says about when the event happened. Then put every group&rsquo;s answer on one timeline at the front of the room. Students see unrelated evidence, gathered by different people with different methods, land on the same moment around 1700."),
        confused=("A smoking gun", "toolkit.html#smoking-guns", "Consilience is many independent lines of evidence agreeing. A smoking gun is a single trace that only one explanation can produce. Cases are often settled by both: the dinosaur impact had a consilience of worldwide clues, and shocked quartz acted as a smoking gun."),
    ),
    "retrodiction": dict(
        stems=["If ___ happened, then we should find ___ in ___.",
               "Scientists looked for ___, and they found / didn&rsquo;t find it.",
               "Not finding it might mean ___, or it might mean ___.",
               "Where would be the best place to look, and why there?"],
        moment=("whales", "How whales got their flippers",
                "Before the 2001 ankle bones, stop and ask: if whales really are even-toed hoofed mammals, like hippos and deer, what should an early whale&rsquo;s ankle look like? Show a deer&rsquo;s double-pulley ankle bone. Students commit to a prediction in writing. Then reveal the fossils. A prediction about the past that could have failed, and didn&rsquo;t, is one of the strongest moments in any case."),
        confused=("Prediction in experiments", None, "Retrodiction is not the same as the prediction students know from experiments, which is about what will happen next time. A retrodiction is about traces left by something that already happened. It also differs from abduction: abduction proposes an explanation for evidence in hand, and retrodiction tests that explanation by saying what else should exist."),
    ),
    "narrative": dict(
        stems=["First ___, then ___, because&hellip;",
               "This trace fits the story at the point where&hellip;",
               "The story has a gap here, where&hellip;",
               "What evidence tells us the order?"],
        moment=("mitochondria", "The origin of mitochondria",
                "Give students the steps of the endosymbiosis story on separate strips: a cell takes in a bacterium, the bacterium survives, the two come to depend on each other, most of the bacterium&rsquo;s genes move to the nucleus. Students put them in order and tape the evidence cards next to the step each one supports. Any step with no card beside it is a gap in the story, and a question for further research."),
        confused=("A just-so story", None, "Narrative reasoning ties many pieces of evidence into one sequence of causes and events. That is different from a &ldquo;just-so story,&rdquo; which only sounds right. In a good historical narrative, every link has a trace behind it, and the order of events is itself supported by evidence."),
    ),
    "models": dict(
        stems=["Our model says ___ forms when&hellip;",
               "We trust the model because&hellip;",
               "If the model is wrong about ___, then our conclusion&hellip;",
               "What does the model assume that we can&rsquo;t see directly?"],
        moment=("age-of-earth", "How old is the Earth?",
                "Model radioactive decay with coins or candies: each round, remove the ones that land face down and count what&rsquo;s left. Students graph the results and see a steady half-life. Then ask what this model assumes when scientists use it to date a meteorite: that the rate never changes, and that nothing added or removed lead along the way. That second assumption is exactly where Clair Patterson&rsquo;s contamination problem came in."),
        confused=("Reasoning from analogy", "toolkit/analogy.html", "A model is more than an analogy. An analogy says &ldquo;this is like that.&rdquo; A model spells out how a trace is produced, step by step or with numbers, so it can be checked: does it reproduce what we observe today? Models are often built from analogies, and they inherit the analogy&rsquo;s weak spots."),
    ),
}

TITLES = {"meteor-crater": "Meteor Crater", "cascadia": "The 1700 Cascadia earthquake", "scablands": "The Channeled Scablands",
          "dinosaurs": "The end of the dinosaurs", "mitochondria": "The origin of mitochondria", "big-bang": "Big Bang or Steady State?",
          "whales": "How whales got their flippers", "age-of-earth": "How old is the Earth?", "marsupial-lion": "The marsupial lion"}


def _ticket(name):
    import classroom_resources as cr
    for s, q in cr.TICKETS:
        if s == name:
            return q
    return None


def _cases(anchor):
    from case_reasoning import REASONING
    spot, used = [], []
    for slug, (sp, items, _) in REASONING.items():
        for a, text in items:
            if a == anchor:
                (spot if anchor in sp else used).append((slug, text))
    out = ""
    for slug, text in spot + used:
        tag = '<span class="spot-tag">Spotlight</span>' if any(s == slug for s, _ in spot) else ""
        out += f'<li><p class="sc-head"><a href="{{r}}cases/{slug}.html#strategy-{anchor}">{TITLES[slug]}</a>{tag}</p><p>{text}</p></li>'
    return out, len(spot), len(spot) + len(used)


# "What it looks like": (a beginning use, a stronger use, what changed), by anchor
LOOKS = {'hypotheses': ('It was a volcano.', 'It could have been a volcano, a steam explosion or a meteorite. A volcano would leave lava rock, and there isn&rsquo;t any, so I&rsquo;m setting that one aside for now.', 'The stronger answer keeps several explanations alive and uses evidence to rule one out.'), 'abduction': ('There&rsquo;s iridium, so an asteroid did it.', 'Iridium is rare in Earth&rsquo;s crust but far more concentrated in asteroids, so an impact would explain the spike. Volcanoes can bring up some iridium too, so I&rsquo;d want another clue, like shocked quartz.', 'The stronger answer says what the explanation accounts for, and what else might account for it.'), 'analogy': ('It looks like a lion, so it hunted like a lion.', 'Its forearm could twist like a koala&rsquo;s, so it may have climbed. But it was far heavier than a koala, so the comparison only goes so far.', 'The stronger answer compares a specific feature and says where the comparison breaks down.'), 'consilience': ('The sand layers prove there was a tsunami.', 'The sand layers, the tree rings and the Japanese records come from geology, biology and history, and all three point to January 1700. It would be a big coincidence for them to agree by chance.', 'The stronger answer draws on evidence of different kinds and explains why their agreement matters.'), 'retrodiction': ('Whales came from land animals, so they used to have legs.', 'If whales came from even-toed hoofed mammals, early whales should have ankles with a double-pulley shape. Fossils found in 2001 had exactly that.', 'The stronger answer makes a prediction that could have failed, then checks it.'), 'narrative': ('A cell ate a bacterium and it turned into a mitochondrion.', 'First a larger cell took in a bacterium without digesting it. Over many generations the bacterium handed genes to its host and could no longer live alone. The two membranes and the leftover bacterial DNA are traces of those steps.', 'The stronger answer puts events in order and ties each step to a trace.'), 'models': ('Radioactive dating shows the Earth is 4.5 billion years old.', 'The model assumes uranium decays at a steady rate and that meteorites formed at the same time as Earth. If those hold, the lead gives about 4.5 billion years, and two separate uranium clocks agreeing is a check on the model.', 'The stronger answer names the model&rsquo;s assumptions and how the result was checked.')}


def strategy_page(page, i, s, strategies):
    anchor, name, q, short, img, alt, cap, what, sci, cls, watch, practice, _see = s
    x = EXTRA[anchor]
    prev = strategies[i - 1] if i > 0 else None
    nxt = strategies[i + 1] if i < len(strategies) - 1 else None
    stems = "".join(f"<li>{t}</li>" for t in x["stems"])
    mslug, mtitle, mtext = x["moment"]
    clabel, chref, ctext = x["confused"]
    clabel_html = f'<a href="{{r}}{chref}">{clabel}</a>' if chref else clabel
    ticket = _ticket(name)
    cases, nspot, nall = _cases(anchor)
    from case_reasoning import REASONING
    ncases = len(REASONING)
    pn = '<nav class="sp-pager" aria-label="Other strategies">'
    pn += f'<a class="prev" href="{{r}}toolkit/{prev[0]}.html"><span>Previous</span>{prev[1]}</a>' if prev else '<span></span>'
    pn += f'<a class="hub" href="{{r}}toolkit.html">All seven strategies</a>'
    pn += f'<a class="next" href="{{r}}toolkit/{nxt[0]}.html"><span>Next</span>{nxt[1]}</a>' if nxt else '<span></span>'
    pn += "</nav>"
    cur = ' aria-current="page"'
    others = "".join(f'<a href="{{r}}toolkit/{t[0]}.html"{cur if t[0] == anchor else ""}>{t[1]}</a>' for t in strategies)
    page(f"toolkit/{anchor}.html", f"{name} | The reasoning toolkit | Teaching the Historical Sciences", f"""
<div class="case-head sp-head">
  <p class="crumb"><a href="{{r}}toolkit.html">The reasoning toolkit</a></p>
  <h1>{name}</h1>
  <p class="sp-question">&ldquo;{q}&rdquo;</p>
  <p class="dek">{short}</p>
  <nav class="jump sp-others" aria-label="The seven strategies">{others}</nav>
</div>
<div class="tools">
  <article class="tool strategy" id="{anchor}">
    {figure(img, alt, cap, "tool-figure")}
    <div>
      <h2 class="sp-h">What it is</h2>
      <p>{what}</p>
      <h2 class="sp-h">In science</h2>
      <p>{sci}</p>
      <h2 class="sp-h">With students</h2>
      <p>{cls}</p>
      <h2 class="sp-h">Watch out</h2>
      <p>{watch}</p>
      <p class="smeta"><strong>NGSS practices it supports:</strong> {practice}</p>
    </div>
  </article>
</div>
<div class="prose sp-body">
  <h2>What it sounds like</h2>
  <p>Sentence starters students can use when they reason this way. Post them, or put them on table cards.</p>
  <ul class="sp-stems">{stems}</ul>

  <aside class="poster-callout" id="poster">
    <a href="{{r}}downloads/{anchor}-poster.pdf"><img src="{{r}}assets/img/posters/{anchor}-poster-thumb.png" alt="Thumbnail of the {name} poster" width="150"></a>
    <div>
      <h2>Put it on your wall</h2>
      <p>A one-page poster for this strategy: its question, how it works, three cases, sentence starters, and what to watch out for. Print it on letter paper or as a large 11&times;17 poster.</p>
      <p class="res-actions"><a class="button" href="{{r}}downloads/{anchor}-poster.pdf">Poster (letter)</a><a class="button secondary" href="{{r}}downloads/{anchor}-poster-11x17.pdf">Poster (11&times;17)</a></p>
      <p class="res-es"><span lang="es">En espa&ntilde;ol:</span> <a href="{{r}}downloads/{anchor}-poster-es.pdf" hreflang="es">carta</a> &middot; <a href="{{r}}downloads/{anchor}-poster-es-11x17.pdf" hreflang="es">11&times;17</a></p>
    </div>
  </aside>

  <h2>What it looks like</h2>
  <p>Two student answers using this strategy, one just starting out and one stronger.</p>
  <div class="sp-looks">
    <div><p class="sp-look-label">Beginning</p><p>&ldquo;{LOOKS[anchor][0]}&rdquo;</p></div>
    <div class="stronger"><p class="sp-look-label">Stronger</p><p>&ldquo;{LOOKS[anchor][1]}&rdquo;</p></div>
  </div>
  <p class="sp-look-why">{LOOKS[anchor][2]}</p>

  <h2>A classroom moment</h2>
  <p class="sp-moment-case">From <a href="{{r}}cases/{mslug}.html">{mtitle}</a></p>
  <p>{mtext}</p>

  <h2>Not to be confused with</h2>
  <p class="callout"><strong>{clabel_html}.</strong> {ctext}</p>

  {f'<h2>Check understanding</h2><p>The exit ticket for this strategy, from <a href="{{r}}resources/assessment.html">Assessing historical reasoning</a>. It works with any case.</p><blockquote class="sp-ticket">{ticket}</blockquote>' if ticket else ''}

  <h2 id="cases">In the cases</h2>
  <p>{name} is a spotlight strategy in {nspot} {'case' if nspot == 1 else 'cases'} and appears in {nall} of the {ncases}. Here is how it shows up in each, spotlights first.</p>
  <ul class="sp-cases">{cases}</ul>
  {pn}
</div>
""", section="toolkit.html", description=f"{name}, a reasoning strategy of the historical sciences: what it is, how scientists use it, how to teach it, and where it appears in the case studies.")


def hub_cards(strategies):
    out = ""
    for s in strategies:
        anchor, name, q, short, img, alt = s[:6]
        out += f"""
    <li class="tk-card" id="{anchor}"><a href="{{r}}toolkit/{anchor}.html">
      <span class="tk-img"><img src="{img}" alt="" loading="lazy"></span>
      <span class="tk-body"><span class="tk-name">{name}</span><span class="tk-q">&ldquo;{q}&rdquo;</span><span class="tk-short">{short}</span><span class="tk-go">Read more</span></span>
    </a></li>"""
    return f'<ol class="tk-cards">{out}\n  </ol>'


def build_pages(page, strategies):
    for i, s in enumerate(strategies):
        strategy_page(page, i, s, strategies)
