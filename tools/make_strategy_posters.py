"""One-page classroom poster for each reasoning strategy: English and Spanish, letter and 11x17.

Run: python3 tools/make_strategy_posters.py
Writes downloads/<anchor>-poster[-es][-11x17].pdf and letter thumbnails in assets/img/posters/ for each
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
from classroom_es import ES_Q, ES_N  # noqa: E402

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

# Spanish text by anchor (student-facing; Claude's translation, awaiting native-speaker review).
# Names and questions come from classroom_es (ES_N, ES_Q), as on the seven-strategy poster.
LABELS = {
    "en": dict(top="Teaching the Historical Sciences · The reasoning toolkit", question="The question to ask",
               how="How it works", cases="In the historical sciences", say="Try saying", watch="Watch out.",
               foot="teachingthehistoricalsciences.com/toolkit · Free to copy and adapt for noncommercial use (CC BY-NC 4.0)"),
    "es": dict(top="Teaching the Historical Sciences · Maneras de razonar sobre el pasado", question="La pregunta clave",
               how="Cómo funciona", cases="En las ciencias históricas", say="Para empezar", watch="Cuidado.",
               foot="teachingthehistoricalsciences.com · Se puede copiar y adaptar para uso no comercial (CC BY-NC 4.0). Traducción al español."),
}
ES = {
"hypotheses": dict(h1=46,
 dfn="Mantener varias explicaciones en juego y poner a prueba cada una con la evidencia.",
 alt="Vista aérea del Cráter del Meteoro, un gran cráter en forma de tazón en un desierto plano",
 caphead="Tres explicaciones, un cráter.", cap="En 1891, G. K. Gilbert puso a prueba un volcán, una explosión de vapor y un impacto, lado a lado. Sus pruebas parecían descartar el impacto, así que eligió el vapor. Evidencia posterior devolvió el impacto a la lista.",
 steps=["Haz una lista de todas las explicaciones posibles.", "Pregunta qué huellas dejaría cada una.", "Tacha una solo cuando una huella la descarte."],
 out=[("¿Queda una?", "Tómala con cautela. Nueva evidencia puede reabrir la lista."), ("¿Ninguna encaja?", "Agrega una que nadie haya probado.")],
 cases=[("Un freno a las favoritas", "En 1890, el geólogo T. C. Chamberlin pidió mantener varias hipótesis a la vez, para no enamorarse de una sola idea."),
        ("¿Big Bang o estado estacionario?", "Durante casi veinte años se pusieron a prueba dos modelos del universo, con observaciones pensadas para distinguirlos."),
        ("Las Channeled Scablands", "Ríos lentos, glaciares, una gran inundación o muchas: cada idea se comparó con los canales, la grava y las ondulaciones gigantes.")],
 say=["Otra explicación podría ser ___.", "Si fuera ___, esperaríamos encontrar ___.", "Tachamos ___ porque ___ no encaja."],
 watch="El método solo puede elegir entre las explicaciones de la lista. Si la correcta nunca se consideró, o una prueba se basa en una suposición equivocada, puede fallar. Eso le pasó a Gilbert.",
 credit="Imagen: vista aérea del Cráter del Meteoro, Arizona. Foto: USGS (dominio público)."),
"abduction": dict(
 dfn="Razonar desde una evidencia desconcertante hasta la explicación que mejor da cuenta de ella.",
 alt="Una mano junto a una delgada capa clara de arcilla en una roca, el límite Cretácico-Paleógeno",
 caphead="Una capa desconcertante.", cap="En 1980, el equipo de Alvarez halló demasiado iridio en una delgada capa de arcilla, justo donde desaparecen los fósiles de dinosaurios. Un impacto de asteroide lo explicaría, así que lo propusieron.",
 steps=["Empieza por lo que desconcierta.", "Pregunta qué haría que todo tenga sentido.", "Elige la que deje menos cabos sueltos."],
 out=[("¿La mejor por ahora?", "Di qué evidencia te haría cambiar de idea."), ("¿Cabos sueltos?", "Busca otra pista, u otra explicación.")],
 cases=[("Continentes a la deriva", "Alfred Wegener propuso que los continentes se habían movido, para explicar fósiles y rocas iguales a ambos lados del océano."),
        ("El Cráter del Meteoro", "Al saberse que un meteorito rápido casi se vaporiza, un impacto lo explicó todo: hierro, un borde volteado, ninguna roca volcánica."),
        ("El origen de las mitocondrias", "En 1967, Lynn Margulis propuso que un ancestro bacteriano explicaba sus rarezas: su propio ADN, ribosomas de bacteria, dos membranas.")],
 say=["La explicación que da cuenta de más evidencia es ___.", "___ explica ___, pero no ___.", "Cambiaríamos de idea si encontráramos ___."],
 watch="&ldquo;La mejor&rdquo; significa la mejor de las explicaciones consideradas, con la evidencia que hay hasta ahora. Nuevas huellas pueden cambiar cuál es la mejor.",
 credit="Imagen: el límite Cretácico-Paleógeno. Foto: Federal Highway Administration de EE. UU. (dominio público)."),
"analogy": dict(h1=54,
 dfn="Usar procesos que podemos observar hoy para entender sucesos parecidos del pasado.",
 alt="Troncos muertos y grises de pie en un pantano costero, frente a montañas nevadas",
 caphead="Una clave del presente.", cap="El terremoto de Alaska de 1964 hundió la tierra de la costa y ahogó bosques como este. Mostró a los geólogos qué huellas buscar en la costa de Cascadia.",
 steps=["Busca algo parecido que ocurra hoy.", "Pregunta qué muestra sobre el pasado.", "Pregunta dónde falla la comparación."],
 out=[("¿Funciona?", "El presente ayuda a explicar el pasado."), ("¿Falla?", "Ahí suele estar la ciencia más interesante.")],
 cases=[("Las Channeled Scablands", "Las ondulaciones de los arroyos ayudaron a reconocer ondulaciones gigantes de grava, dejadas por un lago represado por hielo."),
        ("El león marsupial", "Se compararon sus patas con las del demonio de Tasmania y el koala, y sus marcas de garras con las de animales vivos."),
        ("¿Qué edad tiene la Tierra?", "No queda roca del nacimiento de la Tierra, así que Clair Patterson estudió meteoritos, hechos del mismo material al mismo tiempo.")],
 say=["Esto se parece a ___ de hoy, porque ___.", "Hoy podemos ver ___, así que antes ___.", "La comparación falla porque ___."],
 watch="El pasado suele ser extraño, con condiciones sin igual hoy. Como ninguna inundación actual es tan grande, una inundación gigante pareció poco científica. Pero ocurrió.",
 credit="Imagen: bosque ahogado por el terremoto de 1964, Girdwood, Alaska. USGS (dominio público)."),
"consilience": dict(h1=52,
 dfn="Reunir líneas de evidencia independientes que apuntan a la misma respuesta.",
 alt="Núcleo de sedimento junto a una cinta métrica, con capas de limo, arena de tsunami y turba",
 caphead="Una línea entre muchas.", cap="La arena de tsunami enterrada en un pantano de Oregón es una de varias líneas de evidencia independientes de un gran terremoto en Cascadia en enero de 1700.",
 steps=["Reúne evidencia de distintos campos.", "Comprueba que cada línea sea independiente.", "Mira si todas apuntan al mismo lado."],
 out=[("¿Coinciden?", "Una casualidad se vuelve muy improbable."), ("¿Chocan?", "Revisa la evidencia, o la explicación.")],
 cases=[("El terremoto de Cascadia de 1700", "Anillos de árboles que terminan en 1699, suelos enterrados, registros japoneses e historias orales indígenas apuntan a un solo terremoto."),
        ("La tectónica de placas", "Fósiles y rocas que coinciden, el magnetismo de las rocas y la expansión del fondo marino apuntaban en la misma dirección."),
        ("El origen de las ballenas", "Huesos del oído, ballenas que caminaban, embriones, ADN y huesos del tobillo vienen de campos distintos, y apuntan igual.")],
 say=["___ y ___ son evidencias distintas, y ambas apuntan a ___.", "Aun sin ___, todavía tendríamos ___.", "No son independientes de verdad, porque ___."],
 watch="La coincidencia solo cuenta si las líneas de evidencia son independientes de verdad. Varias huellas que dependen de la misma suposición no son tan fuertes como parecen.",
 credit="Imagen: núcleo de sedimento con un depósito de tsunami, estuario del río Salmon, Oregón. USGS (dominio público)."),
"retrodiction": dict(
 dfn="Poner a prueba una explicación del pasado prediciendo sus huellas, y luego buscándolas.",
 alt="Reconstrucción de Tiktaalik roseae, un pez con aletas robustas, en la orilla de aguas poco profundas",
 caphead="Predicho, y luego encontrado.", cap="Si los peces pasaron a ser animales de cuatro patas en aguas dulces poco profundas, habría fósiles en rocas de la edad y el tipo correctos. En el Ártico canadiense se halló Tiktaalik, un pez con huesos de muñeca.",
 steps=["Empieza con una explicación.", "Pregunta qué huellas implica, y dónde.", "Ve a buscarlas."],
 out=[("¿Encontrada?", "Más fuerte, porque pudo haber fallado."), ("¿No encontrada?", "Repiénsala, o quizás se borraron.")],
 cases=[("El fin de los dinosaurios", "Un impacto mortal debió dejar un cráter de la edad correcta. En 1991 se identificó el cráter enterrado de Chicxulub, en México."),
        ("El resplandor del Big Bang", "En 1948, Alpher y Herman razonaron que un comienzo caliente dejaría un débil resplandor en el cielo. Se encontró en 1965."),
        ("Ballenas con tobillos", "Si las ballenas vienen de mamíferos con pezuñas, las primeras debían tener tobillos de doble polea. Fósiles de 2001 los tenían.")],
 say=["Si ocurrió ___, encontraríamos ___ en ___.", "Buscamos ___ y lo encontramos / no.", "No encontrarlo podría significar ___, o ___."],
 watch="No es la predicción de los experimentos, sobre lo que pasará la próxima vez. El suceso ya terminó; predecimos lo que mostrarán sus huellas.",
 credit="Imagen: Tiktaalik roseae, reconstrucción (un modelo) de Zina Deretsky, National Science Foundation (dominio público)."),
"narrative": dict(h1=60,
 dfn="Construir una sola historia coherente, con causas que tengan sentido, que encaje con cada pieza de evidencia.",
 alt="Diagrama de la endosimbiosis: una célula grande engulle una bacteria, que con el tiempo se vuelve una mitocondria",
 caphead="Una historia en pasos.", cap="Una célula grande engulló una bacteria, la bacteria sobrevivió y, con muchas generaciones, las dos llegaron a depender una de la otra. Cada paso necesita una huella detrás.",
 steps=["Pon la evidencia en una línea de tiempo.", "Une cada suceso al siguiente con &ldquo;porque&rdquo;.", "Busca eslabones sin una huella detrás."],
 out=[("¿Cada eslabón con huella?", "La historia es sólida."), ("¿Un hueco?", "Es una pregunta para investigar.")],
 cases=[("El terremoto de Cascadia de 1700", "La tierra se hunde, un tsunami inunda los pantanos, los cedros mueren y unas diez horas después las olas llegan a Japón."),
        ("¿Qué edad tiene la Tierra?", "El hielo y los huesos cuentan la historia del plomo en las personas: bajo por siglos, en alza con la fundición y la gasolina, y luego en baja."),
        ("El origen de las ballenas", "Animales con pezuñas que vadeaban, ballenas que caminaban y nadaban, y luego ballenas acuáticas con patas traseras cada vez menores.")],
 say=["Primero ___, luego ___, porque ___.", "Esta huella encaja en la historia cuando ___.", "La historia tiene un hueco aquí: ___."],
 watch="Una buena historia puede parecer más convincente que su evidencia. Pregunta qué registros cuentan: las historias orales indígenas del terremoto de Cascadia se descartaron por mucho tiempo como mitos.",
 credit="Imagen: teoría endosimbiótica. Diagrama: OpenStax Biology (CC BY 4.0)."),
"models": dict(h1=50,
 dfn="Usar modelos para conectar las huellas con los sucesos del pasado que las produjeron.",
 alt="Diagrama: la tierra se hunde en un terremoto, un tsunami la cubre de arena y las capas quedan enterradas",
 caphead="Leer una huella con un modelo.", cap="Este modelo de cómo se hunde la tierra y un tsunami deja una capa de arena permite a los geólogos leer una delgada capa de arena como un gran terremoto.",
 steps=["Pregunta cómo se formó la huella.", "Construye un modelo de ese proceso.", "Compara el modelo con lo que vemos hoy."],
 out=[("¿Coincide?", "Úsalo para leer el pasado."), ("¿Engaña?", "Busca la suposición que falló.")],
 cases=[("El terremoto de Cascadia de 1700", "Modelos de tsunami mostraron que solo un terremoto de magnitud cercana a 9 enviaría olas tan altas como las registradas en Japón."),
        ("Núcleos de hielo", "Las burbujas del hielo antártico guardan aire de hace 800 000 años. Leerlas depende de modelos de cómo la nieve se vuelve hielo."),
        ("¿Qué edad tiene la Tierra?", "Patterson usó un modelo de cómo se acumula el plomo al desintegrarse el uranio para calcular cuándo se formaron los meteoritos.")],
 say=["Nuestro modelo dice que ___ se forma cuando ___.", "Confiamos en el modelo porque ___.", "Si el modelo se equivoca en ___, entonces ___."],
 watch="Los modelos simplifican, y un modelo equivocado sobre cómo se forma una huella nos engañará. El cálculo de Lord Kelvin de la edad de la Tierra falló justo por eso.",
 credit="Imagen: hundimiento y arena de tsunami, estuario del río Salmon. USGS, modificado de Atwater et al. (2005) (dominio público)."),
}


def step(n, t):
    return (f'<div style="display: flex; gap: 10px; align-items: flex-start"><div style="flex: none; width: 24px; height: 24px; '
            f'border-radius: 12px; background: var(--c); color: #fff; {H}; font-size: 13px; font-weight: 700; display: flex; '
            f'align-items: center; justify-content: center">{n}</div><div style="font-size: 14px; line-height: 1.4">{t}</div></div>')


def case(t, x, last=False):
    b = "" if last else "; padding-bottom: 12px; border-bottom: 1px solid #d5dad8"
    return (f'<div style="display: flex; flex-direction: column; gap: 4px{b}"><div style="{H}; font-size: 14.5px; font-weight: 700">{t}</div>'
            f'<div style="font-size: 14px; line-height: 1.45">{x}</div></div>')


def html(d, lang="en", tall=False):
    L = LABELS[lang]
    if lang == "es":
        d = {**d, **ES[d["f"]], "name": ES_N[d["f"]], "q": ES_Q[d["f"]]}
    H_PX = 1261 if tall else 1056  # 11x17 is laid out at letter width, then scaled up
    img_h = 370 if tall else 160
    c = d["color"]
    fit, pos = d.get("fit", "cover"), d.get("pos", "center")
    imgbg = "background: #fff; border: 1px solid #d5dad8; box-sizing: border-box; " if fit == "contain" else ""
    src = "../assets/img/" + d["img"]
    steps = "".join(step(i + 1, t) for i, t in enumerate(d["steps"]))
    cases = "".join(case(t, x, i == 2) for i, (t, x) in enumerate(d["cases"]))
    says = "".join(f'<div style="font-size: 14.5px; line-height: 1.5">{s}</div>' for s in d["say"])
    band = "".join(f'<div style="flex: 1; background: {k}"></div>' for k in COLORS)
    (o1h, o1), (o2h, o2) = d["out"]
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&family=Literata:ital,opsz,wght@0,7..72,400..700;1,7..72,400..700&display=swap" rel="stylesheet">
<style>body {{ margin: 0; }} * {{ box-sizing: border-box; }}</style></head><body>
<div id="poster" style="--c: {c}; width: 816px; height: {H_PX}px; background: #fff; display: flex; flex-direction: column; font-family: Literata, Georgia, serif; color: #1f2a30; overflow: hidden">
<div style="background: #1f2a30; padding: 34px 56px 24px; display: flex; flex-direction: column; gap: 8px">
<div style="{H}; font-size: 13px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: #c3ccd0">{L["top"]}</div>
<h1 style="margin: 4px 0 0; {H}; font-weight: 700; font-size: {d.get('h1', 68)}px; line-height: 1; letter-spacing: -0.01em; color: #fff">{d['name']}</h1>
<p style="margin: 6px 0 0; font-size: 17px; line-height: 1.45; color: #dfe5e7; max-width: 640px">{d['dfn']}</p>
</div>
<div style="display: flex; height: 8px">{band}</div>
<div style="background: var(--c); padding: 18px 56px 20px; display: flex; flex-direction: column; gap: 4px">
<div style="{H}; font-size: 12px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #f1ede6">{L["question"]}</div>
<p style="margin: 0; font-size: 29px; line-height: 1.3; font-style: italic; color: #fff">{d['q']}</p>
</div>
<div style="flex: 1; padding: 26px 56px 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 32px; min-height: 0">
<div style="display: flex; flex-direction: column; gap: 14px">
<figure style="margin: 0; display: flex; flex-direction: column; gap: 8px">
<img src="{src}" alt="{d['alt']}" style="{imgbg}width: 100%; height: {img_h}px; object-fit: {fit}; object-position: {pos}; display: block">
<figcaption style="font-size: 13.5px; line-height: 1.45; color: #4b5860"><strong style="{H}; color: #1f2a30">{d['caphead']}</strong> {d['cap']}</figcaption>
</figure>
<div style="background: #f3f0ea; padding: 16px 18px; display: flex; flex-direction: column; gap: 10px">
<div style="{H}; font-size: 16px; font-weight: 700; color: var(--c)">{L["how"]}</div>
{steps}
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin-top: 2px">
<div style="background: #fff; border-top: 3px solid var(--c); padding: 8px 10px; font-size: 13px; line-height: 1.4"><strong style="{H}">{o1h}</strong> {o1}</div>
<div style="background: #fff; border-top: 3px solid #9a9b92; padding: 8px 10px; font-size: 13px; line-height: 1.4"><strong style="{H}">{o2h}</strong> {o2}</div>
</div>
</div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px">
<div style="{H}; font-size: 16px; font-weight: 700; color: var(--c)">{L["cases"]}</div>
{cases}
<div style="border: 2px solid var(--c); padding: 14px 16px; display: flex; flex-direction: column; gap: 6px; margin-top: 4px">
<div style="{H}; font-size: 16px; font-weight: 700; color: var(--c)">{L["say"]}</div>
{says}
</div>
</div>
</div>
<div style="margin: 18px 56px 0; padding: 12px 16px; background: #eef1f0; font-size: 13.5px; line-height: 1.45"><strong style="{H}; color: #1f2a30">{L["watch"]}</strong> {d['watch']}</div>
<div style="padding: 14px 56px 22px; display: flex; flex-direction: column; gap: 4px; font-size: 11.5px; line-height: 1.4; color: #4b5860">
<div>{d['credit']}</div>
<div>{L["foot"]}</div>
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
        jobs = [("en", False, ""), ("en", True, "-11x17"), ("es", False, "-es"), ("es", True, "-es-11x17")]
        for anchor in order:
            for lang, tall, suffix in jobs:
                d = by[anchor]
                h = 1261 if tall else 1056
                f = out / f"{anchor}-poster{suffix}.html"
                f.write_text(html(d, lang, tall), encoding="utf-8")
                pg.set_viewport_size({"width": 816, "height": h})
                pg.goto(f.as_uri(), wait_until="networkidle")
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(300)
                over = pg.evaluate("""(h) => { const r = document.getElementById('poster'); let bad = [];
                    for (const el of r.querySelectorAll('*')) { const b = el.getBoundingClientRect();
                      if (b.bottom > h + 0.5 || b.right > 816.5) bad.push(el.tagName + ' ' + (el.textContent||'').slice(0, 40)); }
                    return bad; }""", h)
                if over:
                    print("WARNING overflow in", anchor, suffix, over[:3])
                name = f"{anchor}-poster{suffix}.pdf"
                w_in, h_in, scale = ("11in", "17in", 11 / 8.5) if tall else ("8.5in", "11in", 1)
                pg.pdf(path=str(ROOT / "downloads" / name), width=w_in, height=h_in, scale=scale, print_background=True,
                       margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
                if not tall:
                    subprocess.run(["pdftoppm", "-png", "-r", "40", "-singlefile", str(ROOT / "downloads" / name),
                                    str(ROOT / "assets/img/posters" / f"{anchor}-poster{suffix}-thumb")], check=True)
                print("wrote", name)
        b.close()


if __name__ == "__main__":
    main()
