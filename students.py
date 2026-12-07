"""Student handouts for each case, printed to PDF by make_pdfs.py."""

from cards import CARDS
from local_images import localize

USGS = "https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/"

STUDENT = {
    "age-of-earth": dict(
        title="The Clock in a Meteorite",
        question="How old is the Earth?",
        img="../assets/img/remote/usgs-meteor-crater-floor-view.jpg",
        alt="The floor and walls of Meteor Crater in Arizona",
        credit="Meteor Crater, Arizona, where pieces of the Canyon Diablo meteorite were found. Photo: USGS (public domain).",
        story=[
            "No rock survives from the day the Earth was born. Over billions of years, the planet's surface has been melted, worn down, and recycled again and again. So how could anyone figure out how old the Earth is?",
            "Some elements are radioactive. Over time, their atoms change into other elements at a steady rate, like a clock. Uranium slowly turns into lead. If you can measure how much lead the uranium has made, you can tell how long the clock has been running.",
            "In the late 1940s, a young chemist named Clair Patterson set out to read that clock. His teacher told him it would be easy. It wasn't.",
        ],
        explanations=[
            ("Tens of millions of years", "In the 1800s, Lord Kelvin calculated how long a hot young Earth would take to cool to today's temperature."),
            ("Billions of years", "Radioactive elements in rocks act like clocks, and some rocks seemed far older than Kelvin's estimate."),
        ],
        conclusion=[
            "Patterson couldn't find rock from Earth's birth, so he used meteorites, pieces of space rock that formed at the same time as the Earth. One came from Meteor Crater in Arizona.",
            "First he had to solve a big problem. His samples kept showing far too much lead, because lead was everywhere: in the air, the dust, and even his hair. He built one of the first ultra-clean laboratories to keep it out. In 1956 he announced that the meteorites, and the Earth, are about 4.5 billion years old. That answer still stands.",
            "Then Patterson asked a new question: where was all that lead coming from? Old ice from Greenland and ancient bones held far less lead than today. Most of the lead came from leaded gasoline. Patterson spent years arguing against the lead industry. Leaded gasoline was phased out, and the lead in Americans' blood dropped by more than 90 percent.",
        ],
        debated="The Earth took millions of years to build up from smaller pieces. Exactly when did it finish forming? Scientists are still working to pin that down.",
        words=[("isotope", "a form of an element with a different number of neutrons"), ("radioactive decay", "when an unstable atom changes into a different atom"),
               ("half-life", "the time it takes for half of a radioactive sample to decay"), ("meteorite", "a rock from space that lands on Earth"),
               ("contamination", "something unwanted that gets mixed into a sample")],
    ),
    "marsupial-lion": dict(
        title="The Lion That Wasn't",
        question="How did Australia's \u201cmarsupial lion\u201d live and hunt?",
        img="https://upload.wikimedia.org/wikipedia/commons/b/b4/Thylacoleo_carnifex_skull.jpg",
        alt="A fossil skull and lower jaw with big front teeth and long blade-shaped cheek teeth",
        credit="Skull and lower jaw of the marsupial lion. Photo: David Hocking, Museums Victoria (CC BY 4.0).",
        story=[
            "Until about 40,000 years ago, Australia was home to giant kangaroos, plant-eaters as big as a rhinoceros, and a predator unlike anything alive today. Scientists call it Thylacoleo carnifex, the \u201cmarsupial lion.\u201d",
            "It wasn't really a lion. It was a marsupial, an animal that raises its young in a pouch, and its relatives, like wombats and koalas, eat plants. It weighed about 100 kilograms, about as much as a lioness. Its skull had tiny canine teeth but big front teeth and enormous blade-shaped cheek teeth.",
            "No one has ever seen one alive. All scientists have are bones, teeth, and a few other traces. So how can they figure out what it ate, how it moved, and how it hunted?",
        ],
        explanations=[
            ("A plant-eater", "Like its relatives, it ate plants."),
            ("A scavenger", "It ate dead animals and cracked their bones, like a hyena."),
            ("A running hunter", "It chased prey across open country, like a lion or a wolf."),
            ("An ambush hunter that climbed", "It waited under cover, grabbed prey with its front legs, and could climb."),
        ],
        conclusion=[
            "Scientists have long agreed that the marsupial lion ate meat. Its blade-like teeth sliced flesh, and its bite was extraordinary for its size.",
            "In 1988, scientists compared its leg proportions with living animals and concluded it was a runner. An animal this heavy, they reasoned, couldn't climb the way a koala does.",
            "Then new evidence changed the picture. In 2016, studies of its elbows and of claw marks high on cave walls showed it could grab and climb. In 2018, the first complete tail showed it could brace itself like a Tasmanian devil. Today most scientists picture a stocky hunter that grabbed prey with its front legs and could climb.",
        ],
        gallery=dict(
            title="New evidence, new models",
            items=[
                ("https://upload.wikimedia.org/wikipedia/commons/0/06/Thylacoleo_skeleton_diagram.tiff", "The whole skeleton", "First reconstructed in 2018. Notice the long, thick tail."),
                ("https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fsrep21372/MediaObjects/41598_2016_Article_BFsrep21372_Fig2_HTML.jpg", "Claw marks", "Scratches on the walls of Tight Entrance Cave, Western Australia."),
                ("https://upload.wikimedia.org/wikipedia/commons/3/33/Thylacoleo_BW.jpg", "A restoration", "An artist's model. The color and fur are guesses."),
            ],
            credit="Skeleton: Wells and Camens (2018), CC BY 4.0. Claw marks: Arman and Prideaux (2016), CC BY 4.0. Restoration: Nobu Tamura, CC BY 3.0.",
        ),
        debated="How did it kill: with its blade-like teeth, a throat bite, or its thumb claw? One scientist says we may never know. Scientists also still debate why it disappeared.",
        words=[("marsupial", "a mammal that raises its young in a pouch, like a kangaroo"), ("predator", "an animal that hunts and eats other animals"),
               ("prey", "an animal that is hunted and eaten"), ("fossil", "the remains or traces of a living thing from long ago"),
               ("opposable thumb", "a thumb that can press against the other fingers to grab things")],
    ),
    "whales": dict(
        title="From Land to Sea",
        question="Which land animals did whales come from?",
        img="../assets/img/humpback-breaching-nps.jpg",
        alt="A humpback whale leaping out of the ocean",
        credit="A humpback whale breaching. Photo: National Park Service (public domain).",
        story=[
            "Whales and dolphins spend their whole lives in the water, and they look a lot like fish. But they are mammals. They breathe air, they nurse their young, and inside their flippers are the same bones you have in your arm and hand.",
            "Scientists have long thought that whales must have come from animals that lived on land. But which ones? And how could a land animal end up living in the open ocean? For more than a hundred years, every fossil whale anyone found already looked a lot like a modern whale.",
            "By the 1990s, scientists had two main ideas about which land animals were whales' relatives. How could they figure out which idea was right?",
        ],
        explanations=[
            ("Mesonychids", "Whales came from an extinct group of meat-eating hoofed animals whose teeth looked a lot like early whales' teeth."),
            ("Even-toed hoofed mammals", "Whales came from the group of hoofed animals that includes hippos, pigs, cows, and deer."),
        ],
        conclusion=[
            "Starting in the 1980s, scientists working in Pakistan and India found fossils of early whales with legs. Some walked on land and waded in streams. Others, like Ambulocetus, the \u201cwalking whale,\u201d lived along the shore. Later whales lived in the open ocean but still had tiny hind legs.",
            "In the 1990s, DNA studies said whales' closest living relatives are hippos. Many fossil experts were not convinced, because the idea that whales came from mesonychids was based on their teeth.",
            "Then, in 2001, two teams found early whale skeletons with ankle bones. The ankles had the double-pulley shape found only in even-toed hoofed mammals. One of the scientists who had supported the mesonychid idea changed his mind. The fossils and the DNA finally agreed: whales are even-toed hoofed mammals, and their closest living relatives are hippos.",
        ],
        gallery=dict(
            title="Some of the early whales",
            items=[
                ("https://upload.wikimedia.org/wikipedia/commons/3/34/Pakicetus_BW.jpg", "Pakicetus", "About 50 million years ago. Lived on land and waded in streams."),
                ("https://upload.wikimedia.org/wikipedia/commons/e/e6/Ambulocetus_BW.jpg", "Ambulocetus", "About 48 million years ago. Walked on land and swam along the shore."),
                ("https://upload.wikimedia.org/wikipedia/commons/5/58/Rhodocetus_BW.jpg", "Rodhocetus", "About 47 million years ago. Lived mostly in the sea."),
                ("https://upload.wikimedia.org/wikipedia/commons/1/1d/Dorudon_fossil_at_Wadi_El-Hitan%2C_Egypt%2C_March_2008.jpg", "Dorudon", "About 40 million years ago. Lived in the open ocean. Its skeleton still lies in the Egyptian desert."),
            ],
            credit="The first three are artists' drawings based on fossils, by Nobu Tamura (CC BY 3.0); skin and fur are guesses. Dorudon fossil photo: Further to Fly (CC BY-SA 2.0). All via Wikimedia Commons.",
        ),
        debated="The oldest hippo fossils are millions of years younger than the first whales. Where are the fossils that connect them? Scientists are still searching.",
        words=[("mammal", "an animal with hair that breathes air and feeds its young milk"), ("fossil", "the remains or traces of a living thing from long ago"),
               ("ancestor", "a relative that lived long before"), ("embryo", "an animal in its earliest stage of development, before birth"),
               ("DNA", "the chemical instructions inside every cell")],
    ),
    "big-bang": dict(
        title="The Hiss From Everywhere",
        question="Did the universe have a beginning?",
        img="../assets/img/wmap-9yr-microwave-sky.jpg",
        alt="Oval map of the whole sky in microwaves, speckled with warmer and cooler spots",
        credit="The whole sky in microwaves, measured by NASA's WMAP satellite. NASA/WMAP Science Team (public domain).",
        story=[
            "In the late 1920s, astronomers discovered something surprising. Galaxies far away from us are moving away, and the farther away a galaxy is, the faster it moves. The universe is getting bigger.",
            "That raised a big question about the past. If galaxies are spreading apart today, what was the universe like long ago? By 1948, scientists had two very different answers. One said everything was once packed together, hot and dense, and the universe has been expanding and cooling ever since. The other said the universe has always looked the same. As it expands, new matter slowly appears to fill the gaps, so it never had a beginning.",
            "Nobody can go back and watch the universe's history. So how could scientists decide which idea was right?",
        ],
        explanations=[
            ("Big Bang", "The universe began hot and dense and has been expanding and cooling ever since."),
            ("Steady State", "The universe has always looked the same. New matter forms as it expands, so it has no beginning."),
        ],
        conclusion=[
            "In 1948, Ralph Alpher and Robert Herman predicted that if the universe began hot, a faint glow from that beginning should still fill the sky. Most people thought it would be too faint to ever detect, and the idea was forgotten.",
            "Meanwhile, evidence piled up that the universe had changed over time. Radio telescopes found more distant galaxies than a never-changing universe should have. Quasars turned up only far away, in the distant past. And the amount of helium matched what a hot beginning would make.",
            "Then, in 1965, Arno Penzias and Robert Wilson found a faint hiss coming from every direction in the sky. They even removed pigeons from their antenna, but the hiss stayed. Scientists at nearby Princeton, who were building an instrument to search for the glow, realized what it was. In 1990, a NASA satellite showed the glow had exactly the pattern a hot beginning predicts. Today, scientists agree the universe expanded from a hot, dense state about 13.8 billion years ago.",
        ],
        debated="How fast is the universe expanding? Two of the best ways to measure it give different answers, and scientists don't yet know why.",
        words=[("galaxy", "a huge group of billions of stars"), ("expand", "to get bigger and spread out"),
               ("microwaves", "a kind of light our eyes can't see"), ("helium", "a light gas, the second most common element in the universe"),
               ("spectrum", "the pattern of light spread out by color or wavelength")],
    ),
    "meteor-crater": dict(
        title="The Crater in the Desert",
        question="What made a giant hole in the Arizona desert?",
        img=USGS + "thumbnails/image/hwb00352.jpg",
        alt="Black-and-white aerial photograph of Meteor Crater",
        credit="Meteor Crater from the air. Photo: USGS (public domain).",
        story=[
            "About 37 miles east of Flagstaff, Arizona, there is a giant bowl in the flat desert. It is about 1.2 kilometers (three-quarters of a mile) across and about 170 meters (560 feet) deep. A rim of broken rock rises around it, higher than the land nearby.",
            "Chunks of iron are scattered across the desert around the bowl. But there are also volcanoes not far to the west. Volcanoes can make craters too.",
            "Nobody saw this crater form. It happened long before anyone wrote things down. So how could scientists figure out what made it?",
        ],
        explanations=[
            ("A volcanic eruption", "Lava or a volcanic vent blasted out the crater."),
            ("A steam explosion", "Hot magma underground heated water until it exploded."),
            ("A meteorite impact", "A large meteorite from space hit the ground and blasted out the crater."),
        ],
        conclusion=[
            "Scientists argued about this crater for about 70 years. In 1891, geologist Grove Karl Gilbert tested the meteorite idea. He predicted that a buried mass of iron would show up in a magnetic survey. It didn't, so he decided the crater came from a steam explosion.",
            "Mining engineer Daniel Barringer disagreed. Starting in 1903, he spent 27 years drilling for the buried iron. He never found it.",
            "The answer came in 1960. Scientists found coesite in the crater's rocks. Coesite only forms under enormous pressure, far more than a steam explosion can make. They also realized that a meteorite hitting at very high speed would mostly vaporize, which explains why there is no giant chunk of iron underground. Today, scientists agree that an iron meteorite hit here about 50,000 years ago.",
        ],
        debated="How big was the meteorite? Estimates range from about 30 meters across to 50 meters or more, depending on how fast it was going and how much of it vaporized.",
        words=[("crater", "a bowl-shaped hole in the ground"), ("meteorite", "a rock or piece of metal from space that reaches the ground"),
               ("magma", "melted rock underground"), ("coesite", "a mineral that forms only under extremely high pressure"),
               ("vaporize", "to turn into gas")],
    ),
    "cascadia": dict(
        title="The Orphan Tsunami",
        question="What happened along the Pacific Northwest coast about 300 years ago?",
        img=USGS + "thumbnails/image/trees.jpg",
        alt="Dead cedar trees standing in a tidal marsh, with a geologist for scale",
        credit="A ghost forest of dead cedars in a Washington marsh. Photo: USGS (public domain).",
        story=[
            "Along the coast of Washington and Oregon, two pieces of Earth's crust meet. The ocean plate slides slowly under North America. In other parts of the world, places like this have produced the biggest earthquakes ever recorded.",
            "But for a long time, the Pacific Northwest seemed quiet. Settlers had kept written records there for about 200 years, and none of them described a giant earthquake. Many scientists thought the area could not produce one.",
            "Then geologists noticed strange things along the coast. Forests of dead trees stood in salty marshes. Old soils were buried under layers of mud, as if the land had suddenly dropped. Something had happened here. What was it, and when?",
        ],
        explanations=[
            ("Slow changes", "The land sank slowly over many years, and storms washed sand onto the shore. No giant earthquake."),
            ("One giant earthquake", "A huge earthquake made the land drop suddenly and sent a tsunami onto the coast."),
            ("Several smaller earthquakes", "A series of smaller earthquakes over many years caused the changes."),
        ],
        conclusion=[
            "Each clue on its own left room for doubt. Together, they point to one answer.",
            "Tree rings showed the cedars died between the end of the 1699 growing season and spring 1700. Indigenous nations along the coast had long told of great shaking and floods from the sea. And in Japan, people recorded a tsunami in January 1700 with no earthquake felt nearby, an \"orphan tsunami.\"",
            "In 1996, scientists worked backward from when the waves reached Japan. They found that a magnitude 9 earthquake struck the Cascadia coast at about 9 p.m. on January 26, 1700. Scientists from many different fields, and Indigenous communities, all arrived at the same event from different directions.",
        ],
        debated="Was it one earthquake or a few big ones close together? Most evidence points to one, but some scientists aren't sure. And no one can say when the next one will come, only that it will.",
        words=[("tsunami", "a series of huge ocean waves, often caused by an earthquake under the sea"), ("plate", "a giant slab of Earth's outer layer"),
               ("estuary", "where a river meets the sea"), ("tree rings", "yearly growth layers inside a tree trunk"),
               ("oral history", "knowledge passed down by telling, from one generation to the next")],
    ),
    "scablands": dict(
        title="The Dry Waterfalls",
        question="What carved giant canyons and waterfalls into a dry land?",
        img=USGS + "thumbnails/image/gc19.jpg",
        alt="Basalt cliffs curving around a set of lakes at Dry Falls, Washington",
        credit="Dry Falls, Washington. Photo: USGS (public domain).",
        story=[
            "Eastern Washington is dry country. Wheat farms cover rich soil, with dark volcanic rock underneath.",
            "But cutting through this land are strange features. There are deep canyons with no rivers in them. There are cliffs shaped like enormous waterfalls, but no water flows over them. In long strips, the soil has been stripped away down to bare rock. And there are huge hills made of gravel.",
            "In the early 1900s, a geologist named J Harlen Bretz began exploring this landscape. He called it the Channeled Scabland. What could have made it?",
        ],
        explanations=[
            ("Ordinary rivers", "Rivers and streams slowly carved the canyons over a very long time."),
            ("Glaciers", "Huge sheets of ice scraped out the canyons."),
            ("One giant flood", "A single enormous flood swept across the land all at once."),
            ("Many giant floods", "A huge lake held back by ice burst again and again, sending floods across the land."),
        ],
        conclusion=[
            "In 1923, Bretz argued that a giant flood had carved the scablands. Most geologists rejected his idea. At the time, they believed landscapes formed slowly, and a giant flood sounded unscientific. Bretz also had a big problem: where did all that water come from?",
            "Another geologist, Joseph Pardee, found the answer. During the last ice age, a wall of ice dammed a river in Montana, creating glacial Lake Missoula. In the 1940s, Pardee described giant ripples of gravel showing that water had once rushed out of the lake at enormous speed.",
            "As more geologists saw the evidence, they came around to Bretz's side. In 1979, in his 90s, he received geology's highest award. Later work showed there were not one but dozens of floods, each time the ice dam broke, roughly 18,000 to 15,000 years ago.",
        ],
        debated="Exactly how many floods were there, and how big was each one? Scientists are still working that out.",
        words=[("basalt", "dark rock formed from cooled lava"), ("coulee", "a deep, dry canyon"),
               ("glacier", "a huge, slow-moving mass of ice"), ("ice dam", "a wall of ice that blocks a river and makes a lake"),
               ("consensus", "general agreement among scientists")],
    ),
    "dinosaurs": dict(
        title="The Day the Dinosaurs Died",
        question="What wiped out the dinosaurs 66 million years ago?",
        img="https://fhwaapps.fhwa.dot.gov/bywaysp/uploads/asset_files/81484/82357_F1a%20K-Pg%20Boundary%20with%20hand%20for%20scale.jpg",
        alt="A thin dark layer of rock between lighter layers, with a hand for scale",
        credit="The rock layer from the time of the extinction, with a hand for scale. Photo: Federal Highway Administration (public domain).",
        story=[
            "For more than 150 million years, dinosaurs lived all over the Earth. Then, 66 million years ago, they disappeared. So did the ammonites, the flying reptiles called pterosaurs, and many other kinds of living things. Only one group of dinosaurs survived: the birds.",
            "For most of the 1900s, scientists suggested dozens of explanations: climate change, disease, competition with mammals, and more. But it was hard to test any of them.",
            "What could cause so many kinds of life to vanish? And what traces would that event leave behind?",
        ],
        explanations=[
            ("Slow climate change", "Earth's climate changed gradually over millions of years, and many living things couldn't adapt."),
            ("Giant volcanic eruptions", "Huge eruptions in India poured out lava and gases that changed the climate."),
            ("An asteroid impact", "A huge asteroid hit the Earth and caused worldwide destruction."),
        ],
        conclusion=[
            "In 1980, a team led by geologist Walter Alvarez and his father, physicist Luis Alvarez, found far too much iridium in the thin clay layer. Iridium is rare in Earth's crust, but many asteroids hold far more of it. They proposed that a giant asteroid had hit the Earth.",
            "Many scientists were doubtful. But the impact idea made a prediction: an asteroid that big should have left a giant crater. In 1991, scientists identified a buried crater about 180 kilometers across under Mexico's Yucatán Peninsula, the same age as the clay layer. It is called Chicxulub (CHEEK-shoo-loob).",
            "In 2010, a team of 41 scientists reviewed all the evidence and concluded that the Chicxulub impact best explains the extinction.",
        ],
        debated="How much did the volcanoes in India matter? Some scientists think the eruptions had already weakened life on Earth before the asteroid struck, and that both played a part.",
        words=[("extinction", "when a kind of living thing dies out completely"), ("asteroid", "a rocky object that orbits the Sun"),
               ("iridium", "a metal that is rare in Earth's crust but far more plentiful in many asteroids"), ("boundary", "the line between two rock layers from different times"),
               ("predict", "to say what you expect to find if an idea is true")],
    ),
    "mitochondria": dict(
        title="The Cell Within a Cell",
        question="Where did mitochondria come from?",
        img="https://upload.wikimedia.org/wikipedia/commons/0/0c/Mitochondria,_mammalian_lung_-_TEM.jpg",
        alt="Electron micrograph of two mitochondria with folded inner membranes",
        credit="Two mitochondria seen through an electron microscope. Photo: Louisa Howard, Dartmouth Electron Microscope Facility (public domain).",
        story=[
            "Inside almost every cell in your body are tiny structures called mitochondria. They release energy from food so your cells can use it.",
            "But mitochondria are strange. They have their own DNA, separate from the DNA in the cell's nucleus. They make more of themselves by splitting in two. And they are wrapped in two membranes instead of one.",
            "This happened more than a billion years ago, long before there were any animals or plants. No one could have seen it. So how can scientists figure out where mitochondria came from?",
        ],
        explanations=[
            ("Made by the cell", "Mitochondria formed from parts of the cell itself, such as folds of its membranes."),
            ("Once free-living bacteria", "Mitochondria came from bacteria that started living inside another cell and never left."),
        ],
        conclusion=[
            "The idea that mitochondria were once bacteria goes back to the early 1900s, but most biologists ignored it. In 1967, biologist Lynn Margulis brought all the clues together and argued that only this idea could explain them all. Many biologists were still doubtful.",
            "Then scientists learned to read gene sequences. If mitochondria came from bacteria, their genes should look like bacterial genes, not like the genes in the cell's nucleus. They did. They even matched one particular group of bacteria.",
            "Today, scientists agree: long ago, a bacterium began living inside another cell. Over many generations, the two came to depend on each other, and the bacterium became the mitochondrion.",
        ],
        debated="What kind of cell took in the bacterium? And did the partnership start out friendly, or was the bacterium a parasite or meant to be food?",
        words=[("mitochondria", "cell parts that release energy from food"), ("bacteria", "tiny single-celled living things"),
               ("membrane", "a thin layer that surrounds a cell or cell part"), ("gene sequence", "the order of the chemical letters in DNA"),
               ("endosymbiosis", "one living thing living inside another")],
    ),
}

CSS = """
@page { size: letter; margin: 0.6in 0.65in 0.7in; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'Literata', Georgia, serif; font-size: 11pt; line-height: 1.45; color: #1f2a30; }
h1, h2, h3, .kicker, .meta, th, .clue h3, .words dt { font-family: 'Archivo', Arial, sans-serif; }
.top { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid #1f2a30; padding-bottom: 6pt; margin-bottom: 14pt; font-family: 'Archivo', Arial, sans-serif; font-size: 10pt; }
.top .line { display: inline-block; width: 2.2in; border-bottom: 1px solid #1f2a30; }
.kicker { font-size: 10.5pt; font-weight: 600; color: #4a5a63; margin: 0 0 2pt; }
h1 { font-size: 24pt; line-height: 1.1; margin: 0 0 6pt; }
.question { font-size: 14pt; font-style: italic; margin: 0 0 12pt; }
h2 { font-size: 13.5pt; margin: 12pt 0 5pt; padding-top: 6pt; border-top: 1px solid #b9c2c6; }
figure { margin: 0 0 10pt; }
figure img { width: 100%; height: 1.8in; object-fit: cover; display: block; border: 1px solid #1f2a30; }
figcaption { font-family: 'Archivo', Arial, sans-serif; font-size: 8.5pt; color: #4a5a63; margin-top: 3pt; }
p { margin: 0 0 8pt; }
.lines { margin: 4pt 0 10pt; }
.lines span { display: block; border-bottom: 1px solid #8a969c; height: 23pt; }
.break { break-before: page; }
.clues { display: grid; grid-template-columns: 1fr 1fr; gap: 9pt 12pt; }
.clue { break-inside: avoid; margin: 0 !important; border: 1px solid #1f2a30; border-top-width: 5px; padding: 7pt 10pt 4pt; margin-bottom: 9pt; }
.clue h3 { font-size: 12pt; margin: 0 0 3pt; }
.clue p { margin: 0 0 3pt; font-size: 10pt; line-height: 1.35; }
.clue .ask { font-weight: 600; }
.clue .lines span { height: 18pt; }
.many .clue p { font-size: 9.5pt; line-height: 1.3; }
.many .clue .lines span { height: 14pt; }
.many .clue h3 { font-size: 11pt; }
.many .clues { gap: 7pt 10pt; }
.many .clue { padding: 5pt 8pt 3pt; }
table { width: 100%; border-collapse: collapse; margin: 6pt 0 12pt; font-size: 10.5pt; }
th, td { border: 1px solid #1f2a30; padding: 5pt 6pt; vertical-align: top; text-align: left; }
th { background: #eef1f0; font-size: 10pt; }
td.blank { height: 1.15in; }
.four td.blank { height: 0.85in; }
td .name { font-family: 'Archivo', Arial, sans-serif; font-weight: 700; display: block; margin-bottom: 2pt; }
.help { font-size: 10.5pt; color: #4a5a63; }
.teacher-note { font-family: 'Archivo', Arial, sans-serif; font-size: 9.5pt; border: 1px dashed #1f2a30; padding: 5pt 8pt; margin-bottom: 10pt; }
.gal-h { font-size: 11.5pt; margin: 8pt 0 4pt; }
.gallery { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8pt; }
.gallery figure { margin: 0; }
.gallery img { height: 0.9in; object-fit: contain; background: #fff; border: 1px solid #b9c2c6; }
.gallery img[src*="dorudon"] { object-fit: cover; }
.gallery figcaption { font-size: 8pt; line-height: 1.3; }
.gal-credit { font-family: 'Archivo', Arial, sans-serif; font-size: 7.5pt; color: #4a5a63; margin: 4pt 0 6pt; }
.words { display: grid; grid-template-columns: max-content 1fr max-content 1fr; gap: 2pt 10pt; margin: 4pt 0 0; font-size: 9.5pt; line-height: 1.3; }
.words dt { font-weight: 700; }
.words dd { margin: 0; }
.foot { margin-top: 14pt; font-family: 'Archivo', Arial, sans-serif; font-size: 8pt; color: #4a5a63; border-top: 1px solid #b9c2c6; padding-top: 4pt; }

/* Spanish runs about 20 percent longer: tighten a little so each handout stays at four pages */
html[lang="es"] body { font-size: 10.5pt; line-height: 1.4; }
html[lang="es"] figure img { height: 1.45in; }
html[lang="es"] .lines span { height: 21pt; }
html[lang="es"] .clues { gap: 7pt 10pt; }
html[lang="es"] .clue { padding: 5pt 8pt 3pt; }
html[lang="es"] .clue h3 { font-size: 11pt; }
html[lang="es"] .clue p { font-size: 9.5pt; line-height: 1.3; }
html[lang="es"] .clue .lines span { height: 15pt; }
html[lang="es"] .many .clue p { font-size: 9pt; line-height: 1.25; }
html[lang="es"] .many .clue .lines span { height: 13pt; }
html[lang="es"] td.blank { height: 1in; }
html[lang="es"] .four td.blank { height: 0.75in; }
html[lang="es"] h2 { margin-top: 9pt; }
html[lang="es"] .gallery img { height: 0.7in; }
html[lang="es"] .gallery figcaption { font-size: 7.5pt; }
"""


def lines(n):
    return '<div class="lines">' + "<span></span>" * n + "</div>"


def gallery(d):
    g = d.get("gallery")
    if not g:
        return ""
    cells = "".join(f'<figure><img src="{img}" alt="{name}"><figcaption><strong><em>{name}</em></strong> {cap}</figcaption></figure>' for img, name, cap in g["items"])
    return f'<h3 class="gal-h">{g["title"]}</h3><div class="gallery">{cells}</div><p class="gal-credit">{g["credit"]}</p>'


UI_EN = {
    "lang": "en", "name": "Name", "date": "Date", "kicker": "A case from the historical sciences",
    "puzzle": "The puzzle", "words": "Words to know", "first_idea": "Your first idea",
    "first_idea_p": "Before you look at the clues, what do you think happened? Write your best guess.",
    "clues": "The clues",
    "clues_p": "Scientists can't go back in time. Instead, they study the traces the past left behind. Read each clue and answer its question.",
    "clue": "Clue", "weigh": "Weigh the explanations",
    "weigh_p": "Scientists considered more than one explanation. For each one, think: <em>If this explanation is true, what clues would we expect to find?</em> Then check the clues.",
    "th_expl": "Explanation", "th_fit": "Clues that fit (write clue numbers)", "th_nofit": "Clues that don't fit",
    "th_still": "Still possible? Why or why not?", "your_expl": "Your explanation",
    "your_expl_p": "Which explanation do the clues support best? Use at least three clues as evidence, and explain why the other explanations don't work as well.",
    "starters": 'Sentence starters: "I think ___ because..." &middot; "Clue ___ shows that..." &middot; "This doesn\'t fit the ___ explanation because..."',
    "teacher_note": "Teachers: you may want to hold this page until students have written their own explanation.",
    "concluded": "What scientists concluded", "debated": "Still being figured out", "think": "Think about it",
    "think_p": "How did your explanation compare with what scientists concluded? Which clue changed your thinking the most?",
    "foot": "Teaching the Historical Sciences &middot; www.teachingthehistoricalsciences.com &middot; Free to copy and adapt for noncommercial use (CC BY-NC 4.0).",
}


def handout_data(slug, lang="en"):
    """The handout's text in the given language, plus its clues and UI strings."""
    d = dict(STUDENT[slug])
    clues = CARDS[slug][1]
    ui = UI_EN
    if lang == "es":
        import students_es
        es = students_es.ES[slug]
        ui = students_es.UI
        d.update({k: v for k, v in es.items() if k not in ("clues", "gallery")})
        clues = es["clues"]
        if "gallery" in es:
            g = d["gallery"]
            d["gallery"] = dict(title=es["gallery"]["title"], credit=es["gallery"]["credit"],
                                items=[(img, n, c) for (img, _, _), (n, c) in zip(g["items"], es["gallery"]["items"])])
    return d, clues, ui


def student_html(slug, lang="en"):
    d, clue_list, u = handout_data(slug, lang)
    clues = "".join(
        f'<div class="clue"><h3>{u["clue"]} {i}: {name}</h3><p>{text}</p><p class="ask">{ask}</p>{lines(2)}</div>'
        for i, (name, text, ask) in enumerate(clue_list, 1))
    rows = "".join(
        f'<tr><td><span class="name">{n}</span>{c}</td><td class="blank"></td><td class="blank"></td><td class="blank"></td></tr>'
        for n, c in d["explanations"])
    words = "".join(f"<dt>{w}</dt><dd>{m}</dd>" for w, m in d["words"])
    story = "".join(f"<p>{p}</p>" for p in d["story"])
    concl = "".join(f"<p>{p}</p>" for p in d["conclusion"])
    foot = f'<p class="foot">{u["foot"]}</p>'
    return f"""<!DOCTYPE html><html lang="{u['lang']}"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<title>{d['title']}</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..800&family=Literata:ital,opsz,wght@0,7..72,400..700;1,7..72,400..700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="top"><span>{u['name']} <span class="line"></span></span><span>{u['date']} <span class="line" style="width:1.2in"></span></span></div>
<p class="kicker">{u['kicker']}</p>
<h1>{d['title']}</h1>
<p class="question">{d['question']}</p>
<figure><img src="{d['img']}" alt="{d['alt']}"><figcaption>{d['credit']}</figcaption></figure>
<h2>{u['puzzle']}</h2>
{story}
<h2>{u['words']}</h2>
<dl class="words">{words}</dl>
<h2>{u['first_idea']}</h2>
<p>{u['first_idea_p']}</p>
{lines(2)}

<div class="break"></div>
<h2 style="border-top:0;margin-top:0">{u['clues']}</h2>
<p>{u['clues_p']}</p>
<div class="clues{' many' if len(clue_list) > 6 else ''}">{clues}</div>

<div class="break"></div>
<h2 style="border-top:0;margin-top:0">{u['weigh']}</h2>
<p>{u['weigh_p']}</p>
<table class="{'four' if len(d['explanations']) > 3 else ''}"><thead><tr><th style="width:30%">{u['th_expl']}</th><th>{u['th_fit']}</th><th>{u['th_nofit']}</th><th style="width:17%">{u['th_still']}</th></tr></thead>
<tbody>{rows}</tbody></table>
<h2>{u['your_expl']}</h2>
<p>{u['your_expl_p']}</p>
<p class="help">{u['starters']}</p>
{lines(6)}

<div class="break"></div>
<p class="teacher-note">{u['teacher_note']}</p>
<h2 style="border-top:0;margin-top:0">{u['concluded']}</h2>
{concl}
{gallery(d)}
<h2>{u['debated']}</h2>
<p>{d['debated']}</p>
<h2>{u['think']}</h2>
<p>{u['think_p']}</p>
{lines(5)}
{foot}
</body></html>"""


def build():
    import pathlib
    out = pathlib.Path(__file__).parent / "students"
    out.mkdir(exist_ok=True)
    for slug in STUDENT:
        (out / f"{slug}.html").write_text(localize(student_html(slug), "../"), encoding="utf-8")
        (out / f"{slug}-es.html").write_text(localize(student_html(slug, "es"), "../"), encoding="utf-8")


if __name__ == "__main__":
    build()
