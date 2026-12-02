"""Case: The marsupial lion (Thylacoleo carnifex). How did it live and hunt?

Sources checked Dec 2026: Finch & Freedman 1988; Wroe et al. 2005; Wroe 2008; Wells et al. 2009;
Goswami et al. 2011; Arman & Prideaux 2016; Figueirido et al. 2016; Wells & Camens 2018; Janis 2024.
Philosophical framing from Currie 2015 (methodological omnivory, investigative scaffolding).
"""

from pages import table, case

W = "{WIKI}"
HERO = W + "f/f4/Thylacoleo_skeleton_in_Naracoorte_Caves.jpg"
SKULL = W + "b/b4/Thylacoleo_carnifex_skull.jpg"
RECON = W + "0/06/Thylacoleo_skeleton_diagram.tiff"
TAMURA = W + "3/33/Thylacoleo_BW.jpg"
CLAWS = "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fsrep21372/MediaObjects/41598_2016_Article_BFsrep21372_Fig2_HTML.jpg"
BY4 = '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>'
BY3 = '<a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>'


def gallery():
    return f"""
    <h2 id="bones">The bones, and two models</h2>
    <div class="lion-figs">
      <figure><img src="{SKULL}" alt="A fossil skull and lower jaw of the marsupial lion on a black background, with large front teeth and long blade-shaped cheek teeth" loading="lazy">
        <figcaption>Skull and lower jaw. Where a lion has fangs, the marsupial lion has big front teeth (incisors). Behind them, each side of the jaw has one long, blade-shaped cheek tooth. Photo: David Hocking, Museums Victoria, {BY4}.</figcaption></figure>
      <figure><img src="{RECON}" alt="Two side-view drawings of the marsupial lion skeleton: a gray reconstruction above, and below, a black body outline with the skeleton inside it and a long, thick tail" loading="lazy">
        <figcaption>The first reconstruction of the whole skeleton, from new cave finds, with the body outline below. Notice the long, thick tail. Wells and Camens (2018), <em>PLOS ONE</em>, {BY4}.</figcaption></figure>
    </div>
    <div class="lion-figs">
      <figure><img src="{TAMURA}" alt="An artist's color drawing of the marsupial lion: a stocky, greenish-brown animal with a striped back, big front teeth, and a long tail" loading="lazy">
        <figcaption>An artist's restoration. The skeleton sets the shape; the color, stripes, ears, and fur are guesses. Nobu Tamura, {BY3}.</figcaption></figure>
      <div class="callout lion-note">
        <p><strong>Compare the two models.</strong> The skeleton in the banner at the top of this page was mounted before a complete tail had ever been found, so its tail is short. The 2018 reconstruction, built from new skeletons found in caves, shows a tail about half as long as the backbone. Ask students: what did the museum have to guess, and what changed when new bones turned up?</p>
      </div>
    </div>"""


def claws():
    return f"""
    <figure class="wide-figure"><img src="{CLAWS}" alt="Five close-up photos of cave walls and boulders covered in sets of parallel scratch marks, each with a green scale bar" loading="lazy">
      <figcaption>Claw-marked surfaces in Tight Entrance Cave, Western Australia. Arman and Prideaux (2016), <em>Scientific Reports</em>, Figure 2, {BY4}.</figcaption></figure>"""


def build(page):
    alts = table(
        ["Explanation", "What it claims", "What it predicts"],
        [["A plant-eater", "Its relatives (wombats, koalas, possums, kangaroos) eat plants, and so did it", "Teeth worn by grinding plants; no sign of meat-eating"],
         ["A scavenger or bone-cracker", "It fed mostly on carcasses and crushed bones, like a hyena", "Cheek teeth built for crushing; its tooth marks on bones where it fed"],
         ["A running hunter", "It chased prey across open country, like a lion or wolf", "Long, slim legs built for speed; little sign of climbing"],
         ["An ambush hunter that climbed", "It waited under cover, grabbed prey with its forelimbs, and could climb", "Flexible forearms; strong grasping claws; signs of climbing; a body braced for grappling"]])

    body = f"""
    <h2>The puzzle</h2>
    <p>Until about 40,000 years ago, Australia was home to giant kangaroos, plant-eaters as big as a rhinoceros, and a predator unlike anything alive today. In 1859, the anatomist Richard Owen studied a broken skull sent to London from Victoria, Australia. He named its owner <em>Thylacoleo carnifex</em>, &ldquo;pouched lion, the executioner.&rdquo;</p>
    <p>It was a strange lion. It was a marsupial, which means it raised its young in a pouch. Its relatives, the wombats, koalas, possums, and kangaroos, all eat plants. It had only tiny canine teeth. Instead it had large front teeth and a pair of enormous blade-shaped cheek teeth. No one has ever seen one alive. So how could anyone figure out what it ate, how it moved, and how it hunted?</p>

    <h2>The traces</h2>
    <ul>
      <li><strong>Blade-like cheek teeth.</strong> Each side of the jaw has one huge, flattened cheek tooth with a long cutting edge. The upper and lower blades slide past each other like the blades of scissors. Their wear shows that they sliced through flesh.</li>
      <li><strong>An enormous bite.</strong> In 2005, Stephen Wroe and colleagues estimated bite force from the size of the jaw muscles and the shape of the skull, treating the jaw like a lever. For its body size, the marsupial lion had the strongest bite of any mammal they studied, living or extinct.</li>
      <li><strong>A dog-like skull.</strong> When scientists compared the shapes of many carnivore skulls, the marsupial lion's fell among the dog-like meat specialists, not among the cats.</li>
      <li><strong>Limb proportions.</strong> In 1988, the anatomists Finch and Freedman measured a nearly complete skeleton from Moree, New South Wales. Its front and back legs were almost the same length. Among living marsupials, its proportions were most like the Tasmanian devil's.</li>
      <li><strong>A grasping thumb and a flexible elbow.</strong> Each thumb was partly opposable and carried a large, hooked claw. In 2016, a study of elbow joints found that its forearm could twist more like a primate's than like any other meat-eater's.</li>
      <li><strong>Claw marks in a cave.</strong> Tight Entrance Cave in Western Australia is covered with thousands of scratch marks, some up to 3.3 meters up steep rock. The widest-spaced sets are farther apart than the claws of any other animal known from the cave could make.</li>
      <li><strong>A stiff, bracing tail.</strong> New skeletons found in caves in South Australia and Western Australia included the first complete tail. It was long, thick, and stiff, with strong muscle attachments.</li>
    </ul>

    <h2>Competing explanations</h2>
    <p>Over 160 years, scientists have proposed four main pictures of how the marsupial lion lived.</p>
    {alts}

    <h2>How the evidence came together</h2>
    <ol class="timeline">
      <li><span class="when">1859: A pouched lion</span>Richard Owen saw the huge cutting teeth and called the animal a fierce meat-eater, a &ldquo;lion.&rdquo; Other anatomists disagreed. In 1868, William Flower argued that its teeth looked more like those of rat-kangaroos, small plant-eating marsupials, and that it may have eaten plants.</li>
      <li><span class="when">1960s to 1980s: Settling the diet</span>In 1966, a nearly complete skeleton turned up near Moree, New South Wales, and others were found in caves. By the early 1980s, studies of its teeth and jaws had convinced most scientists that it ate meat. Since then, the herbivore and scavenger ideas have faded.</li>
      <li><span class="when">1988: A runner?</span>Finch and Freedman compared its limb proportions with those of living marsupials and placental carnivores. Its numbers matched a slow to medium-speed runner. Some proportions also resembled the koala's, but they reasoned that an animal this heavy couldn't climb the way a koala does. So they concluded it was a runner that pounced on prey and used its long forelimbs to hold food.</li>
      <li><span class="when">2005 to 2011: The bite and the skull</span>Wroe and colleagues estimated its bite force and found it was extraordinary for its size. Computer models of the skull suggested its blade teeth could make deep, fast wounds. A study of skull shapes placed it with dog-like meat specialists. The meat-eating picture grew stronger.</li>
      <li><span class="when">2009 to 2016: Signs of climbing</span>A study of its feet suggested it could climb. In 2016, two independent studies pointed the same way. Its elbows allowed a primate-like twist of the forearm, good for grabbing and holding. And in Tight Entrance Cave, Samuel Arman and Gavin Prideaux matched thousands of claw marks to the marsupial lion by comparing them with claw marks made by living animals and a model of its paw. Many marks were high on steep rock. Many were small, made by young animals, which suggests the cave was a place to raise young.</li>
      <li><span class="when">2018: The whole skeleton</span>Roderick Wells and Aaron Camens described new cave skeletons with the first complete tail and the collarbones. The stiff tail could brace the body like a third leg, freeing the forelimbs for climbing or holding prey. Overall, the skeleton was most like a scaled-up Tasmanian devil: a stocky hunter that could climb, though probably not one that lived in trees.</li>
    </ol>
    {gallery()}
    {claws()}
    <p>Today most researchers picture a stocky, powerful predator that hunted from cover rather than chasing prey over long distances, grabbed with its forelimbs, had an extraordinary bite, and could climb. The 1988 runner picture has been revised. But the earlier work wasn't wasted: the limb measurements are still part of the evidence, and the new clues make sense only alongside them.</p>

    <h2>Reasoning at work</h2>
    <ul><li><strong>Placeholder:</strong> replaced by the strategy cards.</li></ul>

    <p class="callout"><strong>A philosopher's example.</strong> In 2015, philosopher Adrian Currie used the marsupial lion to show how historical scientists build &ldquo;purpose-built&rdquo; tools, like bite-force models and limb ratios, to squeeze evidence out of a few bones. He called them <a href="{{r}}research.html">methodological omnivores</a>. At the time, Currie found the case for a runner convincing. Since then, new evidence has changed that part of the picture, much as his idea of <a href="{{r}}toolkit.html#scaffolding">investigative scaffolding</a> would predict: clues like claw marks in a cave became meaningful once earlier work had narrowed the question to &ldquo;runner or climber?&rdquo;</p>

    <h2>What's still debated</h2>
    <ul>
      <li><strong>How did it kill?</strong> Three ideas compete: deep wounds from its blade-like cheek teeth, a powerful throat bite, or slashing with its large thumb claw. Critics of the claw idea point out that the claw may have been too small to kill large prey. One paleontologist, Christine Janis, has called the killing method &ldquo;unknown, and indeed unknowable.&rdquo; Is she right, or will new evidence settle it?</li>
      <li><strong>How much did it climb?</strong> The cave marks and skeleton show it could climb rock and probably trees. Whether it ambushed prey from trees is still uncertain.</li>
      <li><strong>Why did it disappear?</strong> The marsupial lion vanished around 40,000 years ago, along with much of Australia's giant animal life. Scientists still debate how much was due to a drying climate and how much to people, who had arrived in Australia by then.</li>
    </ul>
    <p class="callout"><strong>A common student idea.</strong> Names can mislead. The marsupial lion isn't a lion, or even closely related to cats. It evolved from plant-eating marsupials and ended up with a different set of tools for the same job: big front teeth instead of fangs, blade-like cheek teeth, and a grasping thumb claw. Similar ways of life don't require similar ancestors.</p>

    <h2>In the classroom</h2>
    <p><strong>Driving question:</strong> &ldquo;How can we figure out how an animal lived, when no one has ever seen one alive?&rdquo;</p>
    <ol>
      <li>Show the skull photo and ask: plant-eater or meat-eater? What in the skull makes you think so?</li>
      <li>Introduce the four competing explanations. For each, ask what the skeleton and other traces should look like if it were true.</li>
      <li>Release the evidence in rounds: teeth and bite force, then limb proportions, then the elbow, claw marks, and tail. After the limb round, pause. Most students, like the scientists in 1988, will lean toward &ldquo;runner.&rdquo;</li>
      <li>Reveal the claw marks and the complete skeleton. Discuss: what changed, and why wasn't the earlier conclusion foolish?</li>
      <li>End with the killing debate. Is Janis right that we can never know?</li>
    </ol>
    <p><strong>For middle school,</strong> keep the focus on &ldquo;runner or climber?&rdquo; Students can compare limb proportions with simple ratios: are the front and back legs about the same length, as in runners, or are the back legs much longer, as in leapers? <strong>For high school,</strong> add the bite force comparison, the jaw as a lever, and the killing debate.</p>

    <h2>Sources</h2>
    <ul class="sources">
      <li>Arman, S. D., &amp; Prideaux, G. J. (2016). Behaviour of the Pleistocene marsupial lion deduced from claw marks in a southwestern Australian cave. <em>Scientific Reports, 6</em>, 21372. <a href="https://doi.org/10.1038/srep21372">doi.org/10.1038/srep21372</a> (Free to read.)</li>
      <li>Currie, A. (2015). Marsupial lions and methodological omnivory: Function, success and reconstruction in paleobiology. <em>Biology &amp; Philosophy, 30</em>(2), 187&ndash;209.</li>
      <li>Figueirido, B., Mart&iacute;n-Serra, A., &amp; Janis, C. M. (2016). Ecomorphological determinations in the absence of living analogues: The predatory behavior of the marsupial lion (<em>Thylacoleo carnifex</em>) as revealed by elbow joint morphology. <em>Paleobiology, 42</em>(3), 508&ndash;531.</li>
      <li>Finch, M. E., &amp; Freedman, L. (1988). Functional morphology of the limbs of <em>Thylacoleo carnifex</em> Owen (Thylacoleonidae, Marsupialia). <em>Australian Journal of Zoology, 36</em>, 251&ndash;272.</li>
      <li>Goswami, A., Milne, N., &amp; Wroe, S. (2011). Biting through constraints: Cranial morphology, disparity and convergence across living and fossil carnivorous mammals. <em>Proceedings of the Royal Society B, 278</em>, 1831&ndash;1839.</li>
      <li>Janis, C. M. (2024). Who was the real sabertooth predator: <em>Thylacosmilus</em> or <em>Thylacoleo</em>? <em>The Anatomical Record.</em> <a href="https://doi.org/10.1002/ar.25444">doi.org/10.1002/ar.25444</a> (Free to read.)</li>
      <li>Wells, R. T., &amp; Camens, A. B. (2018). New skeletal material sheds light on the palaeobiology of the Pleistocene marsupial carnivore, <em>Thylacoleo carnifex</em>. <em>PLOS ONE, 13</em>(12), e0208020. <a href="https://doi.org/10.1371/journal.pone.0208020">doi.org/10.1371/journal.pone.0208020</a> (Free to read.)</li>
      <li>Wells, R. T., Murray, P. F., &amp; Bourne, S. J. (2009). Pedal morphology of the marsupial lion <em>Thylacoleo carnifex</em> (Diprotodontia: Thylacoleonidae) from the Pleistocene of Australia. <em>Journal of Vertebrate Paleontology, 29</em>(4), 1335&ndash;1340.</li>
      <li>Wroe, S. (2008). Cranial mechanics compared in extinct marsupial and extant African lions using a finite-element approach. <em>Journal of Zoology, 274</em>(4), 332&ndash;339.</li>
      <li>Wroe, S., McHenry, C., &amp; Thomason, J. (2005). Bite club: Comparative bite force in big biting mammals and the prediction of predatory behaviour in fossil taxa. <em>Proceedings of the Royal Society B, 272</em>, 619&ndash;625.</li>
    </ul>
    <p class="credit">Image credits: Marsupial lion skeleton in Victoria Fossil Cave, Naracoorte Caves National Park (banner), photo by Karora (public domain), via Wikimedia Commons. Skull: David Hocking, Museums Victoria, CC BY 4.0. Skeleton reconstruction: Wells and Camens (2018), CC BY 4.0. Claw marks: Arman and Prideaux (2016), CC BY 4.0. Restoration: Nobu Tamura, CC BY 3.0, via Wikimedia Commons.</p>
"""
    case(page, "marsupial-lion", "The marsupial lion",
         "A predator no one has seen alive, a skull full of strange teeth, and claw marks in a cave that changed the picture of how it lived.",
         HERO,
         "A mounted marsupial lion skeleton crouching in a dimly lit cave, its large shadow cast on the rock wall behind it",
         [("The question", "How did Australia's extinct “marsupial lion” live and hunt?"),
          ("The answer", "A stocky, flesh-eating hunter with an enormous bite that could climb and probably hunted from cover; how it killed is still debated"),
          ("Main fields", "Paleontology, comparative anatomy, biomechanics, trace fossils"),
          ("Best for", "Middle or high school life science"),
          ("NGSS", "MS-LS4-1, MS-LS4-2, MS-LS2-2, HS-LS4-1, HS-LS4-5")],
         body, "How scientists worked out how Australia's extinct marsupial lion lived and hunted, using teeth, bite force, limbs, elbows, a tail, and claw marks in a cave.",
         hero_caption="A marsupial lion skeleton in Victoria Fossil Cave, Naracoorte Caves National Park, South Australia. Photo: Karora (public domain).")
