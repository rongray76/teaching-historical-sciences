"""One-page classroom poster for each reasoning strategy (letter, English).

Run: python3 tools/make_strategy_posters.py
Writes downloads/<anchor>-poster.pdf and assets/img/posters/<anchor>-poster-thumb.png for each
strategy in hs_pages.STRATEGIES. Each poster: the strategy's question, how it works, three cases,
sentence starters and a "watch out" note, in the style of the seven-strategy poster
(tools/make_poster.py). The strategies are not numbered: they are not steps.
Text is shortened from the strategy pages (toolkit_pages.py, hs_pages.py); keep them in step.
"""
import pathlib
import subprocess
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from hs_pages import STRATEGIES  # noqa: E402

COLORS = ["#9b3d23", "#2b5c8a", "#a8741a", "#4a6b2f", "#1f6f78", "#6b3a5e", "#8a4b2a"]
H = "font-family: Archivo, Arial, sans-serif"

# f: strategy anchor; img: file under assets/img; fit: cover (photo) or contain (diagram)
POSTERS = [
dict(f='hypotheses',name='Multiple working hypotheses',h1=50,color='#9b3d23',
 dfn='Keeping several explanations in play and testing each one against the evidence.',
 q='What else could explain this?',
 img='remote/usgs-hwb00352.jpg',alt='Aerial view of Meteor Crater, a large bowl-shaped crater in flat desert',
 caphead='Three explanations, one crater.',cap='In 1891, G. K. Gilbert tested a volcano, a steam explosion and an impact side by side. His tests seemed to rule out the impact, so he chose steam. Later evidence brought the impact back.',
 steps=['List every explanation you can think of.','Ask what traces each one would leave.','Cross one out only when a trace rules it out.'],
 out=[('One left?','Hold it lightly. New evidence can reopen the list.'),('None fit?','Add one that no one has tried yet.')],
 cases=[('A guard against favorites','In 1890, geologist T. C. Chamberlin urged scientists to hold several hypotheses at once, so as not to fall in love with one idea.'),
        ('Big Bang or Steady State?','For nearly twenty years, two models of the universe were tested side by side, with observations designed to tell them apart.'),
        ('The Channeled Scablands','Slow rivers, glaciers, one great flood or many floods: each was weighed against the channels, gravel and giant ripples.')],
 say=['Another explanation could be ___.','If it were ___, we would expect to find ___.','We crossed out ___ because ___ doesn&#39;t fit it.'],
 watch='The method can only choose among the explanations on the list. If the right one was never considered, or a test rests on a wrong assumption, it can still go wrong. That is what happened to Gilbert.',
 credit='Image: Aerial view of Meteor Crater, Arizona. Photo: USGS (public domain).'),
dict(f='abduction',name='Abduction',color='#2b5c8a',
 dfn='Reasoning from puzzling evidence to the explanation that best accounts for it.',
 q='Which explanation best accounts for all of the evidence?',
 img='remote/fhwa-82357-f1a-k-pg-boundary-with-hand-for-scale.jpg',alt='A hand beside a thin pale layer of clay in a rock outcrop, the Cretaceous-Paleogene boundary',
 caphead='A puzzling layer.',cap='In 1980, the Alvarez team found far too much iridium in a thin clay layer where dinosaur fossils disappear. An asteroid impact would explain it, so they proposed one.',
 steps=['Start with what is puzzling.','Ask what would make all of it make sense.','Choose the one with the fewest loose ends.'],
 out=[('Best so far?','Say what evidence would change your mind.'),('Loose ends?','Look for another clue, or another explanation.')],
 cases=[('Drifting continents','Alfred Wegener proposed that continents had moved, to explain matching fossils and rocks on opposite sides of the ocean.'),
        ('Meteor Crater','Once scientists knew a fast meteorite mostly vaporizes, an impact explained it all: iron fragments, an overturned rim, no volcanic rock.'),
        ('The origin of mitochondria','In 1967, Lynn Margulis argued that bacterial ancestry explained their oddities: their own DNA, bacteria-like ribosomes, two membranes.')],
 say=['The explanation that accounts for the most is ___.','___ explains the ___, but not the ___.','Our best explanation would change if we found ___.'],
 watch='&ldquo;Best&rdquo; means best of the explanations considered, given the evidence so far. New traces can change which explanation is best.',
 credit='Image: The Cretaceous-Paleogene boundary. Photo: Federal Highway Administration (public domain).'),
dict(f='analogy',name='Reasoning from analogy',h1=54,color='#a8741a',
 dfn='Using processes we can observe today to understand similar events in the past.',
 q='What does this remind us of today, and where does the comparison break down?',
 img='remote/usgs-sidebar2-drownedforestalaska-1.jpg',alt='Dead gray tree trunks standing in a tidal marsh in front of snowy mountains',
 caphead='A present-day key.',cap='The 1964 Alaska earthquake dropped coastal land and drowned forests like this one. It showed geologists what traces to look for along the Cascadia coast.',
 steps=['Find something similar happening today.','Ask what it shows about the past.','Ask where the comparison breaks down.'],
 out=[('It holds?','The present helps explain the past.'),('It breaks?','Often where the most interesting science is.')],
 cases=[('The Channeled Scablands','Ripples in ordinary streams helped geologists recognize giant gravel ripples left by floods from an ice-dammed lake.'),
        ('The marsupial lion','Scientists compared its limbs with Tasmanian devils and koalas, and its claw marks with marks left by living animals.'),
        ('How old is the Earth?','No rock survives from Earth&#39;s birth, so Clair Patterson studied meteorites, made of the same material at the same time.')],
 say=['This is like ___ today, because ___.','Today we can watch ___, so in the past ___.','The comparison breaks down because ___.'],
 watch='The past is often strange, with conditions that have no match today. Because no flood today is that big, a giant flood once seemed unscientific. It was real.',
 credit='Image: Forest drowned by the 1964 earthquake, Girdwood, Alaska. USGS (public domain).'),
dict(f='consilience',name='Consilience of evidence',h1=52,color='#4a6b2f',
 dfn='Bringing together independent lines of evidence that point to the same answer.',
 q='Do different kinds of evidence point to the same answer?',
 img='remote/usgs-sediment-core-with-tsunami-deposit-detail-annotated.jpg',pos='center 45%',alt='Sediment core beside a tape measure, labeled tidal silt, tsunami sand and marsh peat',
 caphead='One line of many.',cap='Tsunami sand buried in an Oregon marsh is one of several independent lines of evidence for a great Cascadia earthquake in January 1700.',
 steps=['Gather evidence from different fields.','Check that each line is truly independent.','See whether they point the same way.'],
 out=[('They agree?','Coincidence becomes very unlikely.'),('They clash?','Recheck the evidence, or the explanation.')],
 cases=[('The 1700 Cascadia earthquake','Tree rings that stop in 1699, buried soils, Japanese tsunami records and Indigenous oral histories all point to one great earthquake.'),
        ('Plate tectonics','Matching fossils, rock formations, magnetism recorded in rocks and seafloor spreading all pointed in one direction.'),
        ('How whales got their flippers','Ear bones, walking whale fossils, embryos, DNA and ankle bones come from different fields, and all point the same way.')],
 say=['___ and ___ are different kinds of evidence, and both point to ___.','Even without ___, we would still have ___.','These aren&#39;t really independent, because ___.'],
 watch='Agreement only counts if the lines of evidence are truly independent. Several traces that rest on the same assumption are not as strong as they look.',
 credit='Image: Sediment core with a tsunami deposit, Salmon River estuary, Oregon. USGS (public domain).'),
dict(f='retrodiction',name='Retrodiction',color='#1f6f78',
 dfn='Testing an explanation of the past by predicting its traces, then looking.',
 q='If our explanation is right, what should we find, and where?',
 img='remote/wiki-tiktaalik-roseae-life-restor.jpg',alt='Life restoration of Tiktaalik roseae, a fish with sturdy fins, at the edge of shallow water',
 caphead='Predicted, then found.',cap='If fish became four-legged animals in shallow fresh water, fossils should lie in rocks of the right age and type. Searching the Canadian Arctic, scientists found Tiktaalik, a fish with wrist bones.',
 steps=['Start with an explanation.','Ask what traces it implies, and where.','Go and look.'],
 out=[('Found it?','Stronger, because it could have failed.'),('Not found?','Rethink, or the traces may be gone.')],
 cases=[('The end of the dinosaurs','A killer impact should have left a crater of the right age. In 1991, scientists identified the buried Chicxulub crater in Mexico.'),
        ('The glow of the Big Bang','In 1948, Alpher and Herman reasoned that a hot beginning should leave a faint glow in the sky. It was found in 1965.'),
        ('Whales with ankles','If whales came from hoofed mammals, early whales should have double-pulley ankles. Fossils found in 2001 had exactly that.')],
 say=['If ___ happened, we should find ___ in ___.','We looked for ___ and found / didn&#39;t find it.','Not finding it might mean ___, or ___.'],
 watch='This is not the prediction from experiments, about what will happen next time. The event is over; we predict what its traces will show.',
 credit='Image: Tiktaalik roseae, life restoration by Zina Deretsky, National Science Foundation (public domain).'),
dict(f='narrative',name='Narrative reasoning',h1=64,color='#6b3a5e',
 dfn='Building one coherent, causally sensible story that fits every piece of evidence.',
 q='Can we tell one story that fits every piece, in the right order?',
 img='remote/wiki-endosymbiotic-theory-diagram-openstax.png',fit='contain',alt='Diagram of endosymbiosis: a large cell takes in a bacterium, which becomes a mitochondrion over time',
 caphead='A story in steps.',cap='A large cell took in a bacterium, the bacterium survived, and over many generations the two came to depend on each other. Each step needs a trace behind it.',
 steps=['Put the evidence on one timeline.','Link each event to the next with &ldquo;because.&rdquo;','Look for links with no trace behind them.'],
 out=[('Every link has a trace?','The account is strong.'),('A gap?','That is a question for more research.')],
 cases=[('The 1700 Cascadia earthquake','The land drops, a tsunami floods the marshes, the cedars die, and about ten hours later the waves reach Japan.'),
        ('How old is the Earth?','Ice and bones tell the history of lead in people: low for ages, rising with smelting, soaring with leaded gasoline, then falling.'),
        ('How whales got their flippers','Small hoofed animals that waded, early whales that walked and swam, then fully aquatic whales whose hind legs shrank.')],
 say=['First ___, then ___, because ___.','This trace fits the story where ___.','The story has a gap here, where ___.'],
 watch='A good story can feel more convincing than its evidence. Ask whose records count, too: Indigenous oral histories of the Cascadia earthquake were long dismissed as myth.',
 credit='Image: Endosymbiotic theory. Diagram: OpenStax Biology (CC BY 4.0).'),
dict(f='models',name='Model-based inference',h1=56,color='#8a4b2a',
 dfn='Using models to connect traces to the past events that made them.',
 q='What model connects this trace to what it tells us, and how do we know the model works?',
 img='remote/usgs-subsidence-and-tsunami-sand-diagram.png',fit='contain',alt='Diagram: land sinks during an earthquake, a tsunami covers it with sand, and the layers are later buried',
 caphead='Reading a trace through a model.',cap='This model of how land sinks and a tsunami leaves a sand sheet is what lets geologists read a thin layer of sand as a great earthquake.',
 steps=['Ask how the trace was made.','Build a model of that process.','Check the model against what we can see today.'],
 out=[('It matches?','Use it to read the past.'),('It misleads?','Find the assumption that went wrong.')],
 cases=[('The 1700 Cascadia earthquake','Tsunami models showed that only an earthquake of about magnitude 9 could send waves as high as those recorded in Japan.'),
        ('Ice cores','Bubbles in Antarctic ice hold air 800,000 years old. Reading them depends on models of how snow becomes ice.'),
        ('How old is the Earth?','Patterson used a model of how lead builds up as uranium decays to work back to when the meteorites formed.')],
 say=['Our model says ___ forms when ___.','We trust the model because ___.','If the model is wrong about ___, then ___.'],
 watch='Models simplify, and a model that is wrong about how a trace forms will mislead. Lord Kelvin&#39;s estimate of the age of the Earth went wrong for exactly this reason.',
 credit='Image: Subsidence and tsunami sand, Salmon River estuary. USGS, modified from Atwater et al. (2005) (public domain).'),
]


def step(n, t):
    return (f'<div style="display: flex; gap: 10px; align-items: flex-start"><div style="flex: none; width: 24px; height: 24px; '
            f'border-radius: 12px; background: var(--c); color: #fff; {H}; font-size: 13px; font-weight: 700; display: flex; '
            f'align-items: center; justify-content: center">{n}</div><div style="font-size: 14px; line-height: 1.4">{t}</div></div>')


def case(t, x, last=False):
    b = "" if last else "; padding-bottom: 12px; border-bottom: 1px solid #d5dad8"
    return (f'<div style="display: flex; flex-direction: column; gap: 4px{b}"><div style="{H}; font-size: 14.5px; font-weight: 700">{t}</div>'
            f'<div style="font-size: 14px; line-height: 1.45">{x}</div></div>')


def html(d):
    c = d["color"]
    fit, pos = d.get("fit", "cover"), d.get("pos", "center")
    imgbg = "background: #fff; border: 1px solid #d5dad8; box-sizing: border-box; " if fit == "contain" else ""
    src = "../assets/img/" + d["img"]
    steps = "".join(step(i + 1, t) for i, t in enumerate(d["steps"]))
    cases = "".join(case(t, x, i == 2) for i, (t, x) in enumerate(d["cases"]))
    says = "".join(f'<div style="font-size: 14.5px; line-height: 1.5">{s}</div>' for s in d["say"])
    band = "".join(f'<div style="flex: 1; background: {k}"></div>' for k in COLORS)
    (o1h, o1), (o2h, o2) = d["out"]
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&family=Literata:ital,opsz,wght@0,7..72,400..700;1,7..72,400..700&display=swap" rel="stylesheet">
<style>@page {{ size: 8.5in 11in; margin: 0; }} body {{ margin: 0; }} * {{ box-sizing: border-box; }}</style></head><body>
<div id="poster" style="--c: {c}; width: 816px; height: 1056px; background: #fff; display: flex; flex-direction: column; font-family: Literata, Georgia, serif; color: #1f2a30; overflow: hidden">
<div style="background: #1f2a30; padding: 34px 56px 24px; display: flex; flex-direction: column; gap: 8px">
<div style="{H}; font-size: 13px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: #c3ccd0">Teaching the Historical Sciences · The reasoning toolkit</div>
<h1 style="margin: 4px 0 0; {H}; font-weight: 700; font-size: {d.get('h1', 68)}px; line-height: 1; letter-spacing: -0.01em; color: #fff">{d['name']}</h1>
<p style="margin: 6px 0 0; font-size: 17px; line-height: 1.45; color: #dfe5e7; max-width: 640px">{d['dfn']}</p>
</div>
<div style="display: flex; height: 8px">{band}</div>
<div style="background: var(--c); padding: 18px 56px 20px; display: flex; flex-direction: column; gap: 4px">
<div style="{H}; font-size: 12px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #f1ede6">The question to ask</div>
<p style="margin: 0; font-size: 29px; line-height: 1.3; font-style: italic; color: #fff">{d['q']}</p>
</div>
<div style="flex: 1; padding: 26px 56px 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 32px; min-height: 0">
<div style="display: flex; flex-direction: column; gap: 14px">
<figure style="margin: 0; display: flex; flex-direction: column; gap: 8px">
<img src="{src}" alt="{d['alt']}" style="{imgbg}width: 100%; height: 160px; object-fit: {fit}; object-position: {pos}; display: block">
<figcaption style="font-size: 13.5px; line-height: 1.45; color: #4b5860"><strong style="{H}; color: #1f2a30">{d['caphead']}</strong> {d['cap']}</figcaption>
</figure>
<div style="background: #f3f0ea; padding: 16px 18px; display: flex; flex-direction: column; gap: 10px">
<div style="{H}; font-size: 16px; font-weight: 700; color: var(--c)">How it works</div>
{steps}
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin-top: 2px">
<div style="background: #fff; border-top: 3px solid var(--c); padding: 8px 10px; font-size: 13px; line-height: 1.4"><strong style="{H}">{o1h}</strong> {o1}</div>
<div style="background: #fff; border-top: 3px solid #9a9b92; padding: 8px 10px; font-size: 13px; line-height: 1.4"><strong style="{H}">{o2h}</strong> {o2}</div>
</div>
</div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px">
<div style="{H}; font-size: 16px; font-weight: 700; color: var(--c)">In the historical sciences</div>
{cases}
<div style="border: 2px solid var(--c); padding: 14px 16px; display: flex; flex-direction: column; gap: 6px; margin-top: 4px">
<div style="{H}; font-size: 16px; font-weight: 700; color: var(--c)">Try saying</div>
{says}
</div>
</div>
</div>
<div style="margin: 18px 56px 0; padding: 12px 16px; background: #eef1f0; font-size: 13.5px; line-height: 1.45"><strong style="{H}; color: #1f2a30">Watch out.</strong> {d['watch']}</div>
<div style="padding: 14px 56px 22px; display: flex; flex-direction: column; gap: 4px; font-size: 11.5px; line-height: 1.4; color: #4b5860">
<div>{d['credit']}</div>
<div>teachingthehistoricalsciences.com/toolkit · Free to copy and adapt for noncommercial use (CC BY-NC 4.0)</div>
</div>
</div></body></html>"""


def main():
    order = [s[0] for s in STRATEGIES]
    by = {d["f"]: d for d in POSTERS}
    assert sorted(order) == sorted(by), "one poster per strategy"
    out = ROOT / "poster"
    out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 816, "height": 1056})
        for anchor in order:
            d = by[anchor]
            f = out / f"{anchor}-poster.html"
            f.write_text(html(d), encoding="utf-8")
            pg.goto(f.as_uri(), wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(400)
            over = pg.evaluate("""() => { const r = document.getElementById('poster'); let bad = [];
                for (const el of r.querySelectorAll('*')) { const b = el.getBoundingClientRect();
                  if (b.bottom > 1056.5 || b.right > 816.5) bad.push(el.tagName + ' ' + (el.textContent||'').slice(0, 40)); }
                return bad; }""")
            if over:
                print("WARNING overflow in", anchor, over[:3])
            name = f"{anchor}-poster.pdf"
            pg.pdf(path=str(ROOT / "downloads" / name), width="8.5in", height="11in", print_background=True,
                   margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            subprocess.run(["pdftoppm", "-png", "-r", "40", "-singlefile", str(ROOT / "downloads" / name),
                            str(ROOT / "assets/img/posters" / f"{anchor}-poster-thumb")], check=True)
            print("wrote", name)
        b.close()


if __name__ == "__main__":
    main()
