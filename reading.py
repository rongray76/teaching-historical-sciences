"""Books and articles page."""

# Each entry: (citation HTML, why read it, link URL or "", link label, free to read?)

BOOKS = [
    ("The essentials", "Start here. Stephen Jay Gould wrote the classic accounts of why history matters in science, and Adrian Currie has done more than anyone to explain how the historical sciences actually work.", [
        ("Gould, S. J. (1989). <em>Wonderful life: The Burgess Shale and the nature of history.</em> W. W. Norton.",
         "The strange fossils of the Burgess Shale, and how they were reinterpreted, become Gould's case for contingency: replay the history of life and you would get a different result. The best book-length argument that history is a different kind of explanation, not a lesser one.",
         "", "", False),
        ("Gould, S. J. (1987). <em>Time's arrow, time's cycle: Myth and metaphor in the discovery of geological time.</em> Harvard University Press.",
         "How Burnet, Hutton, and Lyell came to think about deep time, and why the textbook version of that story gets them wrong. Useful background for anyone who teaches uniformitarianism.",
         "", "", False),
        ("Currie, A. (2018). <em>Rock, bone, and ruin: An optimist's guide to the historical sciences.</em> MIT Press.",
         "The central book for this site. Currie argues that geologists, paleontologists, and archaeologists succeed because they are \"methodological omnivores,\" combining every kind of evidence and technique they can find. Rich case studies, including sauropod size and Snowball Earth.",
         "https://mitpress.mit.edu/9780262037266/rock-bone-and-ruin/", "Publisher's page", False),
        ("Currie, A. (2019). <em>Scientific knowledge and the deep past: History matters.</em> Cambridge University Press.",
         "A short, readable introduction to Currie's ideas, built around Cretaceous paleontology. A good first Currie book if <em>Rock, Bone, and Ruin</em> feels like a big commitment. The author's preprint is free online.",
         "https://philsci-archive.pitt.edu/16081/", "Free preprint", True),
        ("Currie, A. M. (2026). <em>The science of lost worlds.</em> With illustrations by J. Robins. University of Calgary Press.",
         "Currie's newest book asks how scientists understand a past that is not just distant but strange, with different creatures, environments, and rules. Told with the help of an illustrated guide, Prof. Ichthy. The publisher offers it free to read, as the full book or chapter by chapter.",
         "https://ucp.manifoldapp.org/projects/9781773857138/resource-collection/download-by-chapter-b4cd2736-99bf-4757-be7d-c7fd66cf8465", "Free from the publisher", True),
    ]),
    ("More philosophy and history", "", [
        ("Turner, D. (2007). <em>Making prehistory: Historical science and the scientific realism debate.</em> Cambridge University Press.",
         "Can we really know the deep past, or do scientists in some sense construct it? A careful philosophical treatment, with chapters on dinosaur colors and Snowball Earth.",
         "", "", False),
        ("Turner, D. (2011). <em>Paleontology: A philosophical introduction.</em> Cambridge University Press.",
         "A clear, jargon-free introduction to the big questions paleontology raises. Written for non-specialists.",
         "", "", False),
        ("Rudwick, M. J. S. (2014). <em>Earth's deep history: How it was discovered and why it matters.</em> University of Chicago Press.",
         "The leading historian of geology tells how people came to see that Earth's history is not only long but eventful. A good antidote to the simple science-versus-religion story.",
         "", "", False),
        ("Kragh, H. (1996). <em>Cosmology and controversy: The historical development of two theories of the universe.</em> Princeton University Press.",
         "The standard history of the Big Bang and Steady State debate, from the 1940s to the cosmic microwave background. Kragh shows how both sides argued about evidence, method, and what counts as a scientific theory. Background for the <a href=\"{r}cases/big-bang.html\">Big Bang or Steady State?</a> case.",
         "", "", False),
    ]),
    ("Discovery stories", "Book-length versions of cases on this site, told by the scientists who did the work.", [
        ("Alvarez, W. (1997). <em>T. rex and the crater of doom.</em> Princeton University Press.",
         "One of the four scientists behind the impact hypothesis tells the story of iridium, shocked quartz, and the search for the crater. Pairs with the <a href=\"{r}cases/dinosaurs.html\">end of the dinosaurs</a> case.",
         "", "", False),
        ("Atwater, B. F., Musumi-Rokkaku, S., Satake, K., Tsuji, Y., Ueda, K., &amp; Yamaguchi, D. K. (2005). <em>The orphan tsunami of 1700: Japanese clues to a parent earthquake in North America</em> (USGS Professional Paper 1707). U.S. Geological Survey.",
         "The full detective story behind the <a href=\"{r}cases/cascadia.html\">Cascadia case</a>, with photos, maps, and translations of the original Japanese records. Free from the USGS.",
         "https://pubs.usgs.gov/publication/pp1707", "Free from USGS", True),
        ("Thewissen, J. G. M. (2014). <em>The walking whales: From land to water in eight million years.</em> University of California Press.",
         "The paleontologist who found <em>Ambulocetus</em> and <em>Indohyus</em> tells the story from the field: digging in Pakistan and India, reading ear bones and ankles, and piecing together how whales went to sea. Pairs with the <a href=\"{r}cases/whales.html\">whale case</a>.",
         "", "", False),
    ]),
]

ARTICLES = [
    ("The philosophy of the historical sciences", "", [
        ("Cleland, C. E. (2001). Historical science, experimental science, and the scientific method. <em>Geology, 29</em>(11), 987&ndash;990.",
         "The short, readable paper that put the distinction on the map for geoscientists. Cleland argues that historical scientists hunt for a \"smoking gun\" among competing hypotheses, and that this method is no less rigorous than experiment. The best single article to start with.",
         "", "", False),
        ("Cleland, C. E. (2002). Methodological and epistemic differences between historical science and experimental science. <em>Philosophy of Science, 69</em>(3), 474&ndash;496.",
         "The fuller philosophical version of the 2001 argument, grounding the difference between the two kinds of science in a time asymmetry of nature.",
         "https://doi.org/10.1086/342455", "Journal page", False),
        ("Cleland, C. E. (2011). Prediction and explanation in historical natural science. <em>The British Journal for the Philosophy of Science, 62</em>(3), 551&ndash;582.",
         "What role prediction plays when the events you study are already over.",
         "https://doi.org/10.1093/bjps/axq024", "Journal page", False),
        ("Currie, A. (2015). Marsupial lions and methodological omnivory: Function, success and reconstruction in paleobiology. <em>Biology &amp; Philosophy, 30</em>(2), 187&ndash;209.",
         "Where Currie introduced \"methodological omnivores,\" through the story of how paleontologists worked out how Australia's extinct marsupial lion moved, hunted, and killed. Also describes \"investigative scaffolding\": evidence that only matters once an earlier hypothesis is in place. A reply to the worry that too little of the past survives to know it.",
         "https://doi.org/10.1007/s10539-014-9470-y", "Journal page", False),
        ("Gould, S. J. (1986). Evolution and the triumph of homology, or why history matters. <em>American Scientist, 74</em>, 60&ndash;69.",
         "Gould's essay on what makes historical explanation distinctive, and why evolutionary biology depends on it.",
         "", "", False),
        ("Gould, S. J. (1981, May). Evolution as fact and theory. <em>Discover.</em> Reprinted in <em>Hen's teeth and horse's toes</em> (W. W. Norton).",
         "A short classic on \"just a theory.\" Gould explains why conclusions that rest on inference, rather than direct observation, can be just as secure. Useful when students push back on evolution or deep time.",
         "", "", False),
        ("Frodeman, R. (1995). Geological reasoning: Geology as an interpretive and historical science. <em>GSA Bulletin, 107</em>(8), 960&ndash;968.",
         "Argues that geology is not a watered-down physics but has its own distinctive ways of reasoning.",
         "", "", False),
        ("Chamberlin, T. C. (1890). The method of multiple working hypotheses. <em>Science, 15</em>(366), 92&ndash;96. Reprinted in <em>Science, 148</em>(3671), 754&ndash;759 (1965).",
         "The classic case for keeping several explanations alive at once instead of falling in love with one. Still one of the best things to read with students.",
         "https://www.whoi.edu/cms/files/chamberlin65sci_72744.pdf", "Free PDF of the 1965 reprint", True),
    ]),
    ("Science education research", "", [
        ("Gray, R. (2014). The distinction between experimental and historical sciences as a framework for improving classroom inquiry. <em>Science Education, 98</em>(2), 327&ndash;341.",
         "Why school inquiry leans so heavily on experiments, and how the historical sciences can broaden what students learn about how science works.",
         "https://doi.org/10.1002/sce.21098", "Journal page", False),
        ("Gray, R., &amp; Kang, N. H. (2014). The structure of scientific arguments by secondary science teachers: Comparison of experimental and historical science topics. <em>International Journal of Science Education, 36</em>(1), 46&ndash;65.",
         "A study of four high school teachers showing how classroom arguments differed between experimental and historical topics.",
         "https://doi.org/10.1080/09500693.2012.715779", "Journal page", False),
        ("Gray, R. E. (2026). Reconstructing the past: Scientific reasoning in the historical sciences through the lens of endosymbiotic theory. <em>Science &amp; Education, 35</em>(4), 997&ndash;1016.",
         "The reasoning strategies used throughout this site, from retrodiction to multiple working hypotheses, traced through the history of the idea that mitochondria were once bacteria. Pairs with the <a href=\"{r}cases/mitochondria.html\">mitochondria case</a>.",
         "https://doi.org/10.1007/s11191-025-00664-x", "Journal page", False),
        ("Gray, R. E. (2026). Beyond representation: Epistemic justice in science education through the historical sciences and Indigenous knowledge. <em>Science &amp; Education.</em>",
         "How treating experiment as the only standard of rigor sidelines both the historical sciences and Indigenous knowledge, and what to do about it. The basis for the <a href=\"{r}many-ways.html\">Indigenous knowledge</a> page.",
         "https://doi.org/10.1007/s11191-026-00728-6", "Journal page", False),
        ("Dodick, J., &amp; Orion, N. (2003). Geology as an historical science: Its perception within science and the education system. <em>Science &amp; Education, 12</em>(2), 197&ndash;211.",
         "How geology's historical character is overlooked, both in science and in schools.",
         "", "", False),
        ("Dodick, J., Argamon, S., &amp; Chase, P. (2009). Understanding scientific methodology in the historical and experimental sciences via language analysis. <em>Science &amp; Education, 18</em>(8), 985&ndash;1004.",
         "Historical and experimental scientists even write differently. This study of journal articles shows how, and draws lessons for teaching.",
         "https://doi.org/10.1007/s11191-008-9146-6", "Journal page", False),
        ("Ault, C. R., Jr., &amp; Dodick, J. (2010). Tracking the footprints puzzle: The problematic persistence of science-as-process in teaching the nature and culture of science. <em>Science Education, 94</em>(6), 1092&ndash;1122.",
         "A critique of teaching science as a set of general process skills, arguing that each discipline's own concepts, such as extinction and geologic time, are tools of inquiry.",
         "https://doi.org/10.1002/sce.20398", "Journal page", False),
    ]),
    ("For general readers", "", [
        ("Schulz, K. (2015, July 20). The really big one. <em>The New Yorker.</em>",
         "The Pulitzer Prize&ndash;winning feature on the Cascadia subduction zone, including how scientists pieced together the 1700 earthquake. A gripping read for teachers and older students.",
         "https://www.newyorker.com/magazine/2015/07/20/the-really-big-one", "Read at The New Yorker", False),
    ]),
]


def _section(groups):
    out = ""
    for heading, intro, items in groups:
        out += f'\n  <h3>{heading}</h3>'
        if intro:
            out += f'\n  <p class="group-intro">{intro}</p>'
        out += '\n  <ul class="reading">'
        for cite, note, url, label, free in items:
            tag = '<span class="free">Free to read</span>' if free else ""
            link = f'<a class="ref-link" href="{url}">{label}</a>' if url else ""
            foot = f'<p class="ref-foot">{tag}{link}</p>' if (tag or link) else ""
            out += f'\n    <li><p class="cite">{cite}</p><p class="note">{note}</p>{foot}</li>'
        out += '\n  </ul>'
    return out


def build(page):
    page("reading.html", "Books and articles | Teaching the Historical Sciences", f"""
<div class="case-head">
  <h1>Books and articles</h1>
  <p class="dek">Where to go deeper: the scientists, philosophers, historians, and education researchers whose work this site draws on.</p>
</div>
<div class="prose reading-page">
  <p>Each entry has a sentence or two on why it's worth your time. If you're new to these ideas, start with Cleland's 2001 article and either Gould's <em>Wonderful Life</em> or Currie's <em>Scientific Knowledge and the Deep Past</em>.</p>

  <h2>Books</h2>{_section(BOOKS)}

  <h2>Articles</h2>{_section(ARTICLES)}

  <p class="suggest">Know a book or article that belongs here? Email <a href="mailto:ron.gray@nau.edu">ron.gray@nau.edu</a>.</p>
</div>
""", description="Books and articles on the historical sciences and how to teach them, from Stephen Jay Gould and Adrian Currie to science education research.")
