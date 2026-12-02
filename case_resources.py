"""Free videos and podcasts for each case. A case with no entry gets no section.

Each entry: (kind, title, url, meta, note)
  kind: "Video" or "Audio"
  meta: length and source, e.g. "5 min, PBS Eons"
  note: one sentence on what it adds for teachers
"""

RESOURCES = {
    "cascadia": [
        ("Video", "The Case of the Orphan Tsunami and the Ghost Forest", "https://viewspace.org/video_library/videos/522",
         "4 min, ViewSpace (Space Telescope Science Institute and NASA Earth Observatory)",
         "A short, clear telling of how the ghost forests and the Japanese records were matched. A good opener."),
        ("Video", "Scientists Solve the Mystery of a 300-Year-Old Megaquake", "https://www.pbs.org/video/scientists-solve-the-mystery-of-a-300-year-old-megaquake-g7mnga",
         "14 min, PBS Overview",
         "How tree rings, soil layers, and international collaboration pinned down the date, and what the region is doing to prepare."),
        ("Video", "The Next Big Earthquake Could Sink Parts of the Pacific Northwest", "https://www.pbs.org/video/the-next-big-earthquake-could-sink-parts-of-the-pacific-northwest-kciqof",
         "5 min, NOVA",
         "Connects the 1700 earthquake to the hazard today. Useful for the &ldquo;why it matters&rdquo; discussion."),
    ],
    "scablands": [
        ("Video", "The Unbelievable Story of Earth's Most Epic Flood", "https://www.pbs.org/video/the-unbelievable-story-of-earths-most-epic-flood-fyxzsd",
         "PBS, It's Okay to Be Smart",
         "A road trip through the flood landscape, from the shoreline of Glacial Lake Missoula to the dry falls of the Scablands."),
        ("Video", "Earth's History Is Hidden in These Strange Maps", "https://www.pbs.org/video/earths-history-is-hidden-in-these-strange-maps-1hesiq",
         "10 min, PBS",
         "How lidar reveals flood features Bretz could only guess at, starting from the map that first caught his eye."),
        ("Video", "Drumheller Channels", "https://www.pbs.org/video/drumheller-channels-pqiz4t",
         "6 min, Nick on the Rocks (Cascade PBS)",
         "Geologist Nick Zentner reads the evidence in a maze of flood-carved canyons. Good for practicing &ldquo;what would a river leave versus a flood?&rdquo;"),
    ],
    "meteor-crater": [
        ("Video", "Gene Shoemaker at Meteor Crater", "https://www.open.edu/openlearn/mod/oucontent/view.php?id=69108&amp;section=3.6",
         "Short clip with transcript, Open University OpenLearn",
         "Shoemaker himself, filmed at the crater in 1997, on why it mattered as the first proven impact crater and why geologists resisted the idea."),
        ("Audio", "Land Lines: Meteor Crater", "https://www.knau.org/post/land-lines-meteor-crater",
         "KNAU Arizona Public Radio",
         "A short radio piece on Gilbert's steam explosion idea, Barringer's long search for the meteorite, and Shoemaker's evidence."),
    ],
    "age-of-earth": [
        ("Video", "How Do We Know How Old the Earth Is?", "https://www.pbs.org/video/how-do-we-know-how-old-the-earth-is-wyfagz",
         "4 min, Reactions (American Chemical Society, on PBS)",
         "A quick chemistry-first explanation of radiometric dating. A good opener for a chemistry class."),
        ("Video", "How We Know The Earth Is Ancient", "https://www.pbs.org/video/how-we-know-the-earth-is-ancient-codtoq",
         "14 min, PBS",
         "The long history of attempts to date the Earth, from cooling rates to radioactivity. Good teacher background."),
        ("Video", "The Man Who Accidentally Killed the Most People in History", "https://www.youtube.com/watch?v=IV3dnLzthDA",
         "25 min, Veritasium (YouTube)",
         "The story of leaded gasoline and Patterson&rsquo;s fight against it, with audio from his 1995 interview. The title is dramatic; preview it first."),
        ("Audio", "Heavy Metal", "https://radiolab.org/podcast/heavy-metal",
         "Radiolab (WNYC)",
         "A podcast episode on Patterson, the clean room, and the lead in all of us."),
        ("Audio", "In Our Time: Ageing the Earth", "https://www.bbc.co.uk/programmes/p005493g",
         "BBC Radio 4 (2003)",
         "Geologists on how the age of the Earth was worked out and how deep time is divided. For teacher background."),
    ],
    "marsupial-lion": [
        ("Video", "When A Marsupial Became An Apex Predator", "https://www.pbs.org/video/thylacoleo-is-the-missing-australian-apex-predator-yru7wo",
         "10 min, PBS Eons",
         "How a family of plant-eating marsupials produced Australia's top predator, with good views of the skull and teeth. A strong opener."),
    ],
    "whales": [
        ("Video", "When Whales Walked", "https://www.pbs.org/video/when-whales-walked-jjfimk/",
         "5 min, PBS Eons",
         "A quick tour of how whales went from walking on land to living in the open ocean. A good opener or recap."),
        ("Video", "The Whale That Could Walk", "https://www.pbs.org/video/the-whale-that-could-walk-dianii",
         "3 min, NOVA",
         "How the ear bone identified <em>Pakicetus</em> as a whale, and what its legs showed. Pairs with Clue 1."),
        ("Audio", "In Our Time: The Whale, a History", "https://www.bbc.co.uk/programmes/b00kfqm6",
         "42 min, BBC Radio 4 (2009)",
         "A geneticist and a paleontologist talk through how fossils and molecules combined to reveal the story. For teacher background."),
    ],
    "dinosaurs": [
        ("Video", "How We Figured Out an Asteroid Killed the Dinosaurs", "https://www.pbs.org/video/how-we-figured-out-an-asteroid-killed-the-dinosaurs-eqbvjk",
         "11 min, PBS Eons",
         "The history of the idea, from the wild early hypotheses to iridium and the crater. Closely follows this case."),
        ("Video", "Inside the Vault Where They Keep the Dinosaur Apocalypse", "https://www.pbs.org/video/inside-the-vault-where-they-keep-the-dinosaur-apocalypse-qqzg4o",
         "23 min, PBS It's Okay to Be Smart",
         "A geologist who studied the crater walks through what the rocks show about the impact, moment by moment."),
        ("Audio", "In Our Time: The KT Boundary", "https://www.bbc.co.uk/programmes/p003k9d0",
         "42 min, BBC Radio 4 (2005)",
         "Geologists and a paleontologist on the thin boundary layer found worldwide and what it records. For teacher background."),
        ("Audio", "The Life Scientific: Steve Brusatte", "https://www.bbc.co.uk/programmes/m0015499",
         "40 min, BBC Radio 4",
         "A paleontologist on why the dinosaurs died out and the mammals survived."),
    ],
    "mitochondria": [
        ("Video", "How Two Microbes Changed History", "https://www.pbs.org/video/how-two-microbes-changed-history-mnwo8g",
         "8 min, PBS Eons",
         "The partnership, more than two billion years ago, in which one microbe came to live inside another and never left."),
        ("Audio", "In Our Time: Mitochondria", "https://www.bbc.co.uk/programmes/m001md34",
         "52 min, BBC Radio 4 (2023)",
         "Nick Lane and two other biologists on where mitochondria came from and why they still carry their own DNA. For teacher background."),
    ],
    "big-bang": [
        ("Video", "The Cosmic Afterglow", "https://www.pbs.org/video/its-okay-be-smart-cosmic-afterglow",
         "3 min, PBS It's Okay to Be Smart",
         "Penzias and Wilson's accidental discovery, told quickly. Pairs with the clue about the microwave hiss."),
        ("Video", "Secrets of the Cosmic Microwave Background", "https://www.pbs.org/video/secrets-of-the-cosmic-microwave-background-syapjk",
         "14 min, PBS Space Time",
         "What the microwave background is and why it fits a hot, dense early universe. Best for high school."),
        ("Video", "Why the Big Bang Definitely Happened", "https://www.pbs.org/video/pbs-space-time-big-bang",
         "PBS Space Time",
         "How far back the evidence lets us push with confidence, and where the open questions begin. For advanced students or teacher background."),
    ],
}


def section(slug):
    items = RESOURCES.get(slug)
    if not items:
        return ""
    lis = ""
    for kind, title, url, meta, note in items:
        lis += (f'\n      <li class="res-{kind.lower()}"><span class="res-kind">{kind}</span>'
                f'<a class="res-title" href="{url}">{title}</a>'
                f'<span class="res-meta">{meta}</span><span class="res-note">{note}</span></li>')
    return f"""
    <h2 id="watch">Watch and listen</h2>
    <p class="res-intro">Free videos and podcasts that go with this case. Preview before showing in class; streaming availability on PBS and the BBC can change. BBC programmes also play in most podcast apps.</p>
    <ul class="resources">{lis}
    </ul>
"""
