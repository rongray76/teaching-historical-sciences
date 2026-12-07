"""Case: How whales got their flippers."""

from pages import table, case

HERO = "{r}assets/img/humpback-breaching-nps.jpg"


def trees():
    """Two competing family trees, drawn as simple cladograms."""
    # Hand-built paths are clearer than a general layout routine for two small trees.
    def build(x0, title, order, pairs, note):
        top, step = 54, 32
        out = f'<text class="ct-title" x="{x0}" y="22">{title}</text>'
        pos = {}
        for i, (lab, hl) in enumerate(order):
            y = top + i * step
            out += f'<text class="ct-leaf{" hl" if hl else ""}" x="{x0 + 132}" y="{y + 5}">{lab}</text>'
            pos[lab] = (x0 + 124, y)
        for name, (a, b, nx) in pairs:
            (xa, ya), (xb, yb) = pos[a], pos[b]
            X = x0 + nx
            out += f'<path class="ct-line" d="M{xa},{ya} H{X} V{yb} H{xb}"/>'
            pos[name] = (X, (ya + yb) / 2)
        for i, line in enumerate(note):
            out += f'<text class="ct-note" x="{x0}" y="{top + len(order) * step + 4 + i * 17}">{line}</text>'
        return out

    a = build(0, "Idea 1: whales came from mesonychids",
              [("Whales", True), ("Mesonychids (extinct)", False), ("Hippos", False), ("Pigs", False), ("Cows and deer", False)],
              [("m", ("Whales", "Mesonychids (extinct)", 96)), ("h", ("Hippos", "Pigs", 96)), ("hp", ("h", "Cows and deer", 66)),
               ("root", ("m", "hp", 30))],
              ["Based mainly on similar teeth.", "Whales sit outside the hoofed", "mammals with even toes."])
    b = build(380, "Idea 2: whales are hoofed mammals",
              [("Whales", True), ("Hippos", False), ("Cows and deer", False), ("Pigs", False), ("Mesonychids (extinct)", False)],
              [("wh", ("Whales", "Hippos", 96)), ("wc", ("wh", "Cows and deer", 66)), ("wp", ("wc", "Pigs", 46)),
               ("root", ("wp", "Mesonychids (extinct)", 22))],
              ["Supported by DNA in the 1990s.", "Whales sit inside the even-toed", "hoofed mammals, next to hippos."])
    return f"""<figure class="ct-figure">
      <svg viewBox="0 0 720 270" role="img" aria-label="Two competing family trees. In the first, whales branch off with extinct mesonychids, outside the group of even-toed hoofed mammals such as hippos, pigs, cows and deer. In the second, whales sit inside the even-toed hoofed mammals, as the closest relatives of hippos.">
        {a}{b}
      </svg>
      <figcaption>Two family trees that made different predictions. Simplified diagram: Teaching the Historical Sciences.</figcaption>
    </figure>"""


def habitats():
    """Where early whales and their relatives lived, from land to open sea, over time."""
    rows = ["Land", "Shallow fresh water", "Coastal seas", "Open ocean"]
    animals = [  # name, millions of years ago, row (0-3, can be fractional), note
        ("Pakicetus", 50, 0.35, "walked on land, waded in streams"),
        ("Indohyus", 48, 1.0, "a small hoofed cousin that waded"),
        ("Ambulocetus", 48, 1.85, "big feet, swam and walked"),
        ("Rodhocetus", 46.5, 2.4, "mostly in the water"),
        ("Basilosaurus", 40, 3.0, "fully aquatic, tiny hind legs"),
    ]
    x0, x1, y0, rh = 150, 700, 30, 58

    def X(mya):
        return x0 + (52 - mya) / (52 - 36) * (x1 - x0)
    out = ""
    for i, r in enumerate(rows):
        y = y0 + i * rh
        out += f'<rect class="hb-band b{i}" x="{x0}" y="{y}" width="{x1 - x0}" height="{rh}"/>'
        out += f'<text class="hb-row" x="{x0 - 10}" y="{y + rh / 2 + 5}" text-anchor="end">{r}</text>'
    for mya in (50, 45, 40):
        out += f'<text class="hb-tick" x="{X(mya):.0f}" y="{y0 + 4 * rh + 20}" text-anchor="middle">{mya} million years ago</text>'
    for name, mya, row, note in animals:
        cx, cy = X(mya), y0 + row * rh + rh / 2
        anchor = "end" if mya < 42 else "start"
        dx = -12 if anchor == "end" else 12
        out += f'<circle class="hb-dot{" cousin" if name == "Indohyus" else ""}" cx="{cx:.0f}" cy="{cy:.0f}" r="8"/>'
        out += f'<text class="hb-name" x="{cx + dx:.0f}" y="{cy - 2:.0f}" text-anchor="{anchor}">{name}</text>'
        out += f'<text class="hb-note" x="{cx + dx:.0f}" y="{cy + 13:.0f}" text-anchor="{anchor}">{note}</text>'
    return f"""<figure class="hb-figure">
      <svg viewBox="0 0 720 {y0 + 4 * rh + 30}" role="img" aria-label="Chart of where early whales lived over time. Pakicetus, about 50 million years ago, lived on land and waded in streams. Indohyus, a hoofed cousin about 48 million years ago, waded in shallow water. Ambulocetus, about 48 million years ago, lived in shallow coastal water. Rodhocetus, about 47 million years ago, lived mostly in the water. Basilosaurus, about 40 million years ago, lived in the open ocean.">
        {out}
      </svg>
      <figcaption>From land to sea in about ten million years. Positions are approximate, and these animals are relatives on the family tree, not a straight line of ancestors. The open circle is <em>Indohyus</em>, a close cousin of whales. Diagram: Teaching the Historical Sciences.</figcaption>
    </figure>"""


W = "{WIKI}"
BY = '<a href="https://creativecommons.org/licenses/by/{v}/">CC BY {v}</a>'
BYSA = '<a href="https://creativecommons.org/licenses/by-sa/{v}/">CC BY-SA {v}</a>'

# name, age and place, fossil image, fossil alt, fossil credit, fit, restoration image (or None), what it shows
ANCESTORS = [
    ("<em>Pakicetus</em>", "About 50 million years ago · Pakistan",
     W + "9/9c/Pakicetus_attocki_mounted_cast.png",
     "Mounted skeleton of Pakicetus in a museum: a long-legged, dog-sized animal with a long skull and tail",
     "Skeleton cast, Natural History Museum of Los Angeles County. Photo: Eric Polk, " + BYSA.format(v="4.0"), "cover",
     W + "3/34/Pakicetus_BW.jpg",
     "A long-legged land animal about the size of a large dog. Only its thick ear bone and its teeth gave it away as a whale. Its skeleton shows a runner that probably waded in shallow streams."),
    ("<em>Indohyus</em>", "About 48 million years ago · India",
     W + "1/1c/Indohyus_and_raccoon.jpg",
     "A fossil Indohyus skull, brown and cracked, beside a pale modern raccoon skull of similar size",
     "<em>Indohyus</em> skull (left) beside a raccoon skull (right); the box marks the ear region. Photo: Akrasia25, " + BYSA.format(v="4.0"), "cover",
     W + "9/9b/Indohyus_BW.jpg",
     "A raccoon-sized hoofed mammal, not a whale but a close cousin. It has the whale's thick ear bone, and its heavy leg bones suggest it waded to stay safe or feed."),
    ("<em>Ambulocetus</em>", "About 48 million years ago · Pakistan",
     W + "b/bc/Pakicetus_Ambulocetus_Skeletons_comparison.jpg",
     "Two reconstructed skeletons on black: the large Ambulocetus above, with a crocodile-like skull and big feet, and the smaller, slender Pakicetus below",
     "<em>Ambulocetus</em> (top) and <em>Pakicetus</em> (bottom). Image: Hans Thewissen, " + BY.format(v="2.0"), "contain",
     W + "e/e6/Ambulocetus_BW.jpg",
     "The “walking whale that swims,” about the size of a sea lion. It had strong legs and huge hind feet, so it could still walk on land, but it probably swam by paddling with its feet and flexing its back."),
    ("<em>Rodhocetus</em>", "About 47 million years ago · Pakistan",
     W + "a/a3/FMNH_Rodhocetus.jpg",
     "Fossil casts of a Rodhocetus skull, long and toothy, and its hip bones on museum stands",
     "Skull and hip bones, Field Museum, Chicago. Photo: Zissoudisctrucker, " + BYSA.format(v="4.0"), "cover",
     W + "5/58/Rhodocetus_BW.jpg",
     "A whale that spent most of its time in the sea. Its hip bones still joined its backbone, so it could probably haul itself onto land, much like a seal. Its ankle bones, found in 2001, have the double-pulley shape."),
    ("<em>Dorudon</em> and <em>Basilosaurus</em>", "About 40 million years ago · Egypt and the southern U.S.",
     W + "1/1d/Dorudon_fossil_at_Wadi_El-Hitan%2C_Egypt%2C_March_2008.jpg",
     "A long fossil whale skeleton lying on the desert floor at Wadi Al-Hitan, Egypt, its backbone and ribs exposed in the sand",
     "<em>Dorudon</em> skeleton where it was found, Wadi Al-Hitan, Egypt. Photo: Further to Fly, " + BYSA.format(v="2.0"), "cover",
     None,
     "Fully ocean-going whales. Their tiny hind legs, with knees and toes, no longer touched the backbone and could not have held them up. Wadi Al-Hitan, “Valley of the Whales,” was a shallow sea; today it is desert, scattered with their skeletons."),
]


def ancestors():
    cards = ""
    for name, when, img, alt, credit, fit, art, text in ANCESTORS:
        art_html = (f'<img class="anc-art" src="{art}" alt="" loading="lazy">' if art else "")
        cards += f"""
      <li class="anc">
        <figure class="anc-photo{' contain' if fit == 'contain' else ''}"><img src="{img}" alt="{alt}" loading="lazy"{' style="object-position: 15% 50%"' if 'Rodhocetus' in img else ''}></figure>
        <div class="anc-body">
          <h3>{name}</h3>
          <p class="anc-when">{when}</p>
          <p>{text}</p>
          {art_html}
          <p class="anc-credit">{credit}</p>
        </div>
      </li>"""
    return f"""
    <h2 id="early-whales">Meet the early whales</h2>
    <p>Here are the fossils behind the story, from oldest to youngest. They aren't a single line of ancestors. Each is a relative on a branching family tree, and together they show how the body changed as whales moved into the sea.</p>
    <ol class="ancestors">{cards}
    </ol>
    <p class="callout"><strong>Bones, then a model.</strong> The color drawings are artists' restorations, made by Nobu Tamura (<a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>). They're models built from the bones: the skeleton sets the shape, but fur, skin color, and ears are informed guesses. Ask students what in each drawing comes from the fossil, and what the artist had to imagine.</p>
"""


def build(page):
    alts = table(
        ["Explanation", "What it claims", "What it predicts"],
        [["Mesonychid ancestry", "Whales descend from mesonychids, an extinct group of meat-eating hoofed mammals with teeth much like early whales'", "Early whales should have mesonychid-like ankles; whales' DNA should place them outside the even-toed hoofed mammals"],
         ["Even-toed hoofed mammal ancestry", "Whales descend from artiodactyls, the even-toed hoofed mammals that include hippos, pigs, cows, and deer", "Early whales should have the artiodactyls' distinctive ankle bone; DNA should place whales among the artiodactyls"]])

    body = f"""
    <h2>The puzzle</h2>
    <p>Whales and dolphins live their whole lives in water, and they look a lot like fish. But they breathe air, nurse their young, and have the bones of a four-legged mammal hidden inside their flippers. By the late 1800s, naturalists who accepted evolution agreed that whales must have descended from land mammals.</p>
    <p>That raises two questions. Which land mammals were whales' ancestors? And how did a land animal become a creature of the open ocean? For more than a century, the fossils needed to answer those questions were missing. Every fossil whale anyone found already looked a lot like a modern whale.</p>

    <h2>The traces</h2>
    <ul>
      <li><strong>A whale's ear bone.</strong> Whales have a thick, dense wall of bone around the middle ear called the involucrum. No other living mammal has one. In 1981, Philip Gingerich and Donald Russell recognized a skull from Pakistan, about 50 million years old, as an early whale because of that ear bone. They named it <em>Pakicetus</em>.</li>
      <li><strong>A “king lizard” with tiny legs.</strong> In 1834, Richard Harlan named a giant fossil from Louisiana <em>Basilosaurus</em>, “king lizard,” thinking it was a sea reptile. A few years later, Richard Owen saw that its teeth were a mammal's: it was an early whale. In 1990, skeletons from Egypt showed that <em>Basilosaurus</em> had tiny hind legs, complete with knees and toes.</li>
      <li><strong>A walking whale.</strong> In 1994, Hans Thewissen and colleagues described <em>Ambulocetus</em>, the “walking whale that swims,” from rocks in Pakistan about 48 million years old. It had a whale-like skull, strong legs, and large feet.</li>
      <li><strong>Legs in embryos.</strong> Early in development, dolphin embryos grow hind limb buds, the beginnings of legs. Around the fifth week, the buds stop growing and disappear.</li>
      <li><strong>Clues in DNA.</strong> In the 1990s, several teams compared the DNA of whales with other mammals. Again and again, whales grouped with the even-toed hoofed mammals, and especially with hippos.</li>
      <li><strong>A double-pulley ankle.</strong> Even-toed hoofed mammals have a distinctive ankle bone, the astragalus, shaped like a double pulley. No other mammals have one. For years, no early whale had been found with its ankle bones preserved.</li>
      <li><strong>A small, wading cousin.</strong> In 2007, Thewissen's team described <em>Indohyus</em>, a raccoon-sized hoofed mammal from India about 48 million years old. It had the whale's thick ear bone and heavy leg bones like those of animals that wade.</li>
    </ul>

    <h2>Competing explanations</h2>
    <p>By the 1990s, two family trees were on the table, and they made different predictions.</p>
    {alts}
    {trees()}

    <h2>How the evidence came together</h2>
    <ol class="timeline">
      <li><span class="when">1834 to 1839: The “king lizard”</span>The first fossil whale known to science was mistaken for a giant reptile. Its double-rooted teeth, a mammal feature, revealed what it really was. But like other fossil whales found over the next century, it was already a sea creature, and it said little about where whales came from.</li>
      <li><span class="when">1966: A hypothesis from teeth</span>Paleontologist Leigh Van Valen noticed that the triangular cheek teeth of early whales looked like those of mesonychids, an extinct group of meat-eating hoofed mammals. For the next three decades, most paleontologists accepted mesonychids as the likely relatives of whales.</li>
      <li><span class="when">1981 to 1994: Whales with legs</span>Fossils from Pakistan and India, near the shores of an ancient sea called the Tethys, began to fill the gap. <em>Pakicetus</em> was identified by its ear. <em>Ambulocetus</em> and <em>Rodhocetus</em> showed whales with working legs. In 1990, <em>Basilosaurus</em> turned out to have tiny hind legs. The fossils showed how whales moved into the water, but they still didn't settle who their relatives were.</li>
      <li><span class="when">1990s: The DNA disagrees</span>Molecular biologists, including Masato Nikaido, Norihiro Okada, and their colleagues, studied short stretches of DNA that get copied and inserted into the genome. Once inserted, they stay put, so animals that share the same insertions share an ancestor. In 1999, they reported insertions found only in whales and hippos. The DNA said whales belong inside the even-toed hoofed mammals, right next to hippos. Many paleontologists were skeptical. The fossils and the molecules disagreed.</li>
      <li><span class="when">2001: The ankle settles it</span>Paleontologists had long hoped that an early whale ankle would settle the question. In September 2001, two teams reported early whale skeletons with ankle bones, one led by Thewissen and one by Gingerich. All of them had the double-pulley ankle of the even-toed hoofed mammals. Gingerich, who had supported the mesonychid idea, changed his mind. The fossils now agreed with the DNA.</li>
      <li><span class="when">2007: A wading cousin</span><em>Indohyus</em>, a small hoofed mammal with a whale's ear bone, turned out to be whales' closest known relative. Its heavy bones suggest it waded in water, so whales' relatives may have taken to the water before whales themselves evolved.</li>
    </ol>
    {ancestors()}
    {habitats()}
    <p>Developmental biology added one more line of evidence. In 2006, Thewissen and colleagues showed that dolphin embryos start hind limbs in the normal mammal way, but key genes that keep a limb growing switch off, and the buds disappear. The legs are still there in the instructions; they just never finish.</p>

    <h2>Reasoning at work</h2>
    <ul><li><strong>Placeholder:</strong> replaced by the strategy cards.</li></ul>

    <h2>What's still debated</h2>
    <ul>
      <li><strong>Where are the hippo ancestors?</strong> DNA says hippos are whales' closest living relatives, but the oldest known hippo fossils are millions of years younger than the first whales. Scientists are still searching for the fossils that connect the two lines.</li>
      <li><strong>How did the first whales live?</strong> Researchers disagree about how much time animals like <em>Pakicetus</em> spent on land and how much in the water. Chemical clues in their teeth suggest they drank fresh water.</li>
      <li><strong>Which fossils are closest?</strong> <em>Indohyus</em> and its relatives are the leading candidates for whales' closest cousins, but new finds could change the picture.</li>
    </ul>
    <p class="callout"><strong>A common student idea.</strong> The animals in this story weren't a single line of ancestors, each turning into the next. They were relatives on a branching family tree. <em>Indohyus</em>, for example, is a cousin of whales, not their great-great-grandparent.</p>

    <h2>In the classroom</h2>
    <p><strong>Driving question:</strong> “How can we figure out which land animals whales came from?”</p>
    <ol>
      <li>Show a whale skeleton or a diagram of the bones in a flipper. Ask what students notice, and what kind of animal those bones remind them of.</li>
      <li>Introduce the two competing family trees and ask what evidence would tell them apart.</li>
      <li>Release the evidence in rounds: the ear bone, walking whales, the DNA, then the ankle. After the DNA round, pause: fossils point one way and molecules another. What should scientists do?</li>
      <li>Reveal the 2001 ankle bones and discuss why one small bone could carry so much weight.</li>
      <li>End with the hippo puzzle as a live question.</li>
    </ol>

    <h2>Sources</h2>
    <ul class="sources">
      <li>Gingerich, P. D., Haq, M. ul, Zalmout, I. S., Khan, I. H., &amp; Malkani, M. S. (2001). Origin of whales from early artiodactyls: Hands and feet of Eocene Protocetidae from Pakistan. <em>Science, 293</em>, 2239&ndash;2242.</li>
      <li>Gingerich, P. D., Smith, B. H., &amp; Simons, E. L. (1990). Hind limbs of Eocene <em>Basilosaurus</em>: Evidence of feet in whales. <em>Science, 249</em>, 154&ndash;157.</li>
      <li>Nikaido, M., Rooney, A. P., &amp; Okada, N. (1999). Phylogenetic relationships among cetartiodactyls based on insertions of short and long interspersed elements: Hippopotamuses are the closest extant relatives of whales. <em>Proceedings of the National Academy of Sciences, 96</em>(18), 10261&ndash;10266.</li>
      <li>Thewissen, J. G. M., Cohn, M. J., Stevens, L. S., Bajpai, S., Heyning, J., &amp; Horton, W. E., Jr. (2006). Developmental basis for hind-limb loss in dolphins and origin of the cetacean bodyplan. <em>Proceedings of the National Academy of Sciences, 103</em>(22), 8414&ndash;8418.</li>
      <li>Thewissen, J. G. M., Cooper, L. N., Clementz, M. T., Bajpai, S., &amp; Tiwari, B. N. (2007). Whales originated from aquatic artiodactyls in the Eocene epoch of India. <em>Nature, 450</em>, 1190&ndash;1194.</li>
      <li>Thewissen, J. G. M., et al. (2009). From land to water: The origin of whales, dolphins, and porpoises. <em>Evolution: Education and Outreach, 2</em>, 272&ndash;288. (Free to read.)</li>
      <li>Thewissen, J. G. M., Hussain, S. T., &amp; Arif, M. (1994). Fossil evidence for the origin of aquatic locomotion in archaeocete whales. <em>Science, 263</em>, 210&ndash;212.</li>
      <li>Thewissen, J. G. M., Williams, E. M., Roe, L. J., &amp; Hussain, S. T. (2001). Skeletons of terrestrial cetaceans and the relationship of whales to artiodactyls. <em>Nature, 413</em>, 277&ndash;281.</li>
    </ul>
    <p class="credit">Image credits: Humpback whale breaching (banner), National Park Service (public domain). Early whale photos as credited above, via Wikimedia Commons. Restorations of <em>Pakicetus</em>, <em>Indohyus</em>, <em>Ambulocetus</em>, and <em>Rodhocetus</em>: Nobu Tamura, CC BY 3.0, via Wikimedia Commons. Diagrams: Teaching the Historical Sciences.</p>
"""
    case(page, "whales", "How whales got their flippers",
         "A sea creature with a land mammal's bones, fossils and DNA that disagreed, and one small ankle bone that settled it.",
         HERO,
         "A humpback whale leaping out of the ocean, one long flipper raised",
         [("The question", "Which land mammals did whales come from, and how did they move into the sea?"),
          ("The answer", "Whales descend from even-toed hoofed mammals; their closest living relatives are hippos"),
          ("Main fields", "Paleontology, molecular biology, comparative anatomy, developmental biology"),
          ("Best for", "Middle or high school life science"),
          ("NGSS", "MS-LS4-1, MS-LS4-2, MS-LS4-3, HS-LS4-1")],
         body, "How scientists worked out where whales came from, using fossils, DNA, and embryos, and how to teach the case.",
         hero_caption="A humpback whale breaching. Inside each long flipper are the same bones as in your arm and hand. Photo: National Park Service (public domain).")
