"""Spanish versions of the student-facing classroom sheets (hojas para estudiantes en español).

Translation by Claude, December 2026, in Latin American Spanish, addressing students as "tú",
matching students_es.py. Needs review by a native speaker who teaches science before wide use.

Teacher notes and keys stay in English on the English pages. Each Spanish page is
resources/<slug>-es.html, printed by tools/make_resource_pdfs.py to downloads/<name>-es.pdf,
and exported to Word by tools/export_docx_data.py (downloads/word/<name>-es.docx).
"""
import classroom_resources as cr

FOOT = ("Teaching the Historical Sciences &middot; teachingthehistoricalsciences.com &middot; "
        "Se puede copiar y adaptar libremente para uso no comercial (CC BY-NC 4.0). Traducci&oacute;n al espa&ntilde;ol.")
NAME = "Nombre: ________________________________ &nbsp;&nbsp; Fecha: ______________"

# slug, English slug, Spanish title, PDF name, one-line English description (for the English pages)
SHEETS = [
    ("card-sort-es", "card-sort", "&iquest;Hist&oacute;rica o experimental? Tarjetas para clasificar",
     "card-sort-historical-or-experimental-es.pdf", "the 18 question cards"),
    ("what-traces-es", "what-traces", "&iquest;Qu&eacute; huellas esperar&iacute;amos encontrar?",
     "what-traces-would-we-expect-es.pdf", "the student sheet and the eight starting hypotheses"),
    ("model-revise-es", "model-revise", "Modelar y revisar", "model-then-revise-es.pdf", "the student sheet"),
    ("trace-of-the-month-es", "trace-of-the-month", "La huella del mes", "trace-of-the-month-response-sheet-es.pdf",
     "the nine traces with reveals, and the response sheet"),
    ("assessment-es", "assessment", "Boletos de salida y r&uacute;brica", "assessing-historical-reasoning-es.pdf",
     "the exit tickets and the rubric"),
    ("backyard-es", "backyard", "Un caso en tu propio vecindario: hoja de planificaci&oacute;n",
     "build-a-backyard-case-es.pdf", "the planning sheet"),
]
BY_EN = {en: (slug, title, pdf, what) for slug, en, title, pdf, what in SHEETS}


def word_name(pdf):
    return cr.WORD[pdf.replace("-es.pdf", ".pdf")].replace(".docx", "-es.docx")


STRATEGY = {
    "Multiple working hypotheses": "Hip&oacute;tesis de trabajo m&uacute;ltiples",
    "Retrodiction": "Retrodicci&oacute;n",
    "Consilience of evidence": "Convergencia de evidencias",
    "Reasoning from analogy": "Razonamiento por analog&iacute;a",
    "Abduction": "Abducci&oacute;n",
    "Model-based inference": "Inferencia basada en modelos",
    "Narrative reasoning": "Razonamiento narrativo",
    "Uncertainty": "Incertidumbre",
}

# ------------------------------------------------------------------ card sort (cards only; the key stays in English)
CARDS = [
    "&iquest;Qu&eacute; caus&oacute; la desaparici&oacute;n de los dinosaurios?",
    "&iquest;La temperatura del agua cambia la rapidez con que se disuelve el az&uacute;car?",
    "&iquest;C&oacute;mo influye el gas atrapado en lo explosiva que es una erupci&oacute;n de magma?",
    "&iquest;Qu&eacute; edad tiene la Tierra?",
    "&iquest;Cu&aacute;ndo llegaron las primeras personas a Am&eacute;rica?",
    "&iquest;Las cochinillas prefieren lugares h&uacute;medos o lugares secos?",
    "&iquest;C&oacute;mo se form&oacute; el Gran Ca&ntilde;&oacute;n?",
    "&iquest;El fertilizante hace que las plantas de frijol crezcan m&aacute;s altas?",
    "&iquest;Pueden las bacterias evolucionar para resistir un antibi&oacute;tico?",
    "&iquest;Qu&eacute; form&oacute; el Cr&aacute;ter del Meteoro?",
    "&iquest;C&oacute;mo cambia la inclinaci&oacute;n de una rampa la rapidez con que rueda una pelota?",
    "&iquest;De d&oacute;nde vino la Luna?",
    "&iquest;Cu&aacute;ndo ocurri&oacute; el &uacute;ltimo terremoto gigante en el noroeste del Pac&iacute;fico?",
    "&iquest;C&oacute;mo viajan los tsunamis a trav&eacute;s de un oc&eacute;ano?",
    "&iquest;Qu&eacute; tan fr&iacute;a era la Tierra durante la &uacute;ltima edad de hielo?",
    "&iquest;Qu&eacute; marca de toallas de papel absorbe m&aacute;s agua?",
    "&iquest;Un medicamento nuevo baja la presi&oacute;n arterial?",
    "&iquest;De qu&eacute; animales terrestres provienen las ballenas?",
]
assert len(CARDS) == len(cr.CARDS)
PILES = ("Experimental", "Hist&oacute;rica")
CARD_NOTE = ("Recorta por las l&iacute;neas punteadas. Clasifica cada pregunta en uno de dos grupos. "
             "<strong>Experimental:</strong> pregunta c&oacute;mo funciona algo en general, y podemos ponerlo a prueba con experimentos. "
             "<strong>Hist&oacute;rica:</strong> pregunta por algo que ocurri&oacute; en el pasado, y la respondemos razonando a partir de las huellas que dej&oacute;.")

# ------------------------------------------------------------------ what traces
HYP = {  # case slug: (case title, hypothesis)
    "cascadia": ("El terremoto de Cascadia de 1700", "un terremoto gigante sacudi&oacute; la costa del noroeste del Pac&iacute;fico hace unos 300 a&ntilde;os"),
    "scablands": ("Los Channeled Scablands", "una inundaci&oacute;n enorme arras&oacute; el este del estado de Washington"),
    "marsupial-lion": ("El le&oacute;n marsupial", "el le&oacute;n marsupial era un cazador al acecho que pod&iacute;a trepar"),
    "meteor-crater": ("El Cr&aacute;ter del Meteoro", "un meteorito de hierro choc&oacute; contra el desierto del norte de Arizona"),
    "whales": ("C&oacute;mo las ballenas obtuvieron sus aletas", "las ballenas evolucionaron a partir de mam&iacute;feros terrestres"),
    "dinosaurs": ("El fin de los dinosaurios", "el impacto de un asteroide puso fin a la era de los dinosaurios"),
    "mitochondria": ("El origen de las mitocondrias", "las mitocondrias fueron alguna vez bacterias de vida libre"),
    "age-of-earth": ("&iquest;Qu&eacute; edad tiene la Tierra?", "la mayor parte del plomo que hay hoy en las personas viene de la contaminaci&oacute;n"),
    "big-bang": ("&iquest;Big Bang o Estado Estacionario?", "el universo comenz&oacute; caliente y denso, y se ha estado expandiendo desde entonces"),
}
assert set(HYP) == {p[0] for p in cr.PROMPTS}
WT = dict(
    hyp="La hip&oacute;tesis", si="Si", then="entonces hoy deber&iacute;amos encontrar estas huellas",
    th=("Huella que esperamos encontrar", "&iquest;D&oacute;nde buscar&iacute;amos?", "&iquest;La encontraron los cient&iacute;ficos? (s&iacute; / no / todav&iacute;a no)"),
    gun="La prueba decisiva",
    gun_q="&iquest;Cu&aacute;l de las huellas que esperas ser&iacute;a la m&aacute;s dif&iacute;cil de explicar de otra manera? &iquest;Por qu&eacute;?",
    other="Otra explicaci&oacute;n",
    other_q="Nombra una explicaci&oacute;n diferente. &iquest;Cu&aacute;les de tus huellas predecir&iacute;a <em>tambi&eacute;n</em>? &iquest;Cu&aacute;les no?",
    list_h="Hip&oacute;tesis para cada caso",
    list_p="Tu docente elegir&aacute; una. Antes de ver cualquier evidencia, predice las huellas que deber&iacute;a haber dejado.",
    q="&iquest;qu&eacute; huellas esperar&iacute;amos encontrar hoy?",
)

# ------------------------------------------------------------------ model, then revise
MR = dict(
    trace="La huella misteriosa:",
    rounds=[("Modelo 1: nuestra primera idea", "&iquest;Qu&eacute; pas&oacute;? Dib&uacute;jalo. Rotula lo que no se puede ver y usa flechas para mostrar qu&eacute; caus&oacute; qu&eacute;."),
            ("Modelo 2: despu&eacute;s de nueva evidencia", "&iquest;Qu&eacute; evidencia nueva recibiste? Cambia tu dibujo para que concuerde con ella."),
            ("Modelo 3: nuestra mejor explicaci&oacute;n por ahora", "&iquest;Qu&eacute; cambi&oacute; esta vez, y por qu&eacute;?")],
    ev="Evidencia que explica este modelo:",
    back="Mirando hacia atr&aacute;s",
    back_q="&iquest;Qu&eacute; evidencia cambi&oacute; m&aacute;s tu manera de pensar? &iquest;Qu&eacute; nueva evidencia te har&iacute;a cambiar tu modelo otra vez?",
)

# ------------------------------------------------------------------ trace of the month
MONTHS = {"September": "Septiembre", "October": "Octubre", "November": "Noviembre", "December": "Diciembre",
          "January": "Enero", "February": "Febrero", "March": "Marzo", "April": "Abril", "May": "Mayo"}
TRACES = [  # alt, credit, question, reveal paragraphs, link label
    ("Un bloque de arenisca con marcas de ondulaci&oacute;n en la superficie",
     "Marcas de ondulaci&oacute;n en arenisca cerca de Page, Arizona. USGS Geology and Ecology of National Parks (dominio p&uacute;blico).",
     "Estas ondulaciones est&aacute;n en roca s&oacute;lida. &iquest;Qu&eacute; las form&oacute;, y c&oacute;mo podr&iacute;amos saberlo?",
     ["Hoy se forman ondulaciones dondequiera que el agua o el viento empujan arena suelta: en las playas, en los arroyos y en las dunas. Si hay ondulaciones congeladas en la roca, esa roca fue alguna vez arena suelta que se movi&oacute;, y luego qued&oacute; enterrada y se endureci&oacute;.",
      "Estas est&aacute;n en la Formaci&oacute;n Carmel, una arenisca de unos 170 millones de a&ntilde;os. Los ge&oacute;logos distinguen las ondulaciones hechas por el agua de las hechas por el viento comparando su forma y separaci&oacute;n con las que se forman hoy, y observando las rocas y los f&oacute;siles que las rodean."],
     "Razonamiento por analog&iacute;a"),
    ("Troncos grises de &aacute;rboles muertos de pie en un pantano costero verde",
     "Bosque fantasma junto al r&iacute;o Copalis, Washington. USGS (dominio p&uacute;blico).",
     "Estos &aacute;rboles murieron de pie, todos m&aacute;s o menos al mismo tiempo, en un pantano junto al mar. &iquest;Qu&eacute; pudo haberlos matado?",
     ["En enero de 1700, un terremoto gigante en la zona de subducci&oacute;n de Cascadia hundi&oacute; de repente partes de la costa. El agua del mar inund&oacute; el bosque, y la sal mat&oacute; a los &aacute;rboles.",
      "Los cient&iacute;ficos lo saben por los suelos enterrados y la arena de tsunami bajo el pantano, por los anillos de los &aacute;rboles, que muestran que murieron entre las temporadas de crecimiento de 1699 y 1700, y por registros japoneses de un tsunami que lleg&oacute; sin que se sintiera ning&uacute;n terremoto en Jap&oacute;n."],
     "El caso de Cascadia"),
    ("Fotograf&iacute;a a&eacute;rea de un cr&aacute;ter grande y redondo en un desierto plano",
     "El Cr&aacute;ter del Meteoro, Arizona, visto desde el aire. USGS (dominio p&uacute;blico).",
     "&iquest;Qu&eacute; podr&iacute;a hacer un agujero as&iacute; en medio de un desierto plano?",
     ["Hab&iacute;a dos explicaciones en competencia: una explosi&oacute;n de vapor causada por el calor volc&aacute;nico subterr&aacute;neo, o el impacto de un meteorito venido del espacio.",
      "Gan&oacute; la explicaci&oacute;n del impacto. Hay fragmentos de hierro esparcidos alrededor del cr&aacute;ter, las capas de roca del borde est&aacute;n volteadas, y en 1960 los cient&iacute;ficos encontraron coesita, una forma del cuarzo que solo se forma bajo una presi&oacute;n enorme. El impacto ocurri&oacute; hace unos 50,000 a&ntilde;os."],
     "El caso del Cr&aacute;ter del Meteoro"),
    ("Una mano junto a una capa delgada y clara de roca entre capas m&aacute;s oscuras",
     "Una capa l&iacute;mite delgada en un corte de carretera, con una mano como escala. Federal Highway Administration (dominio p&uacute;blico).",
     "&iquest;Por qu&eacute; hay una capa delgada de roca diferente entre las capas m&aacute;s gruesas? &iquest;Qu&eacute; podr&iacute;a formar una sola capa delgada como esta?",
     ["Este es el l&iacute;mite entre los per&iacute;odos Cret&aacute;cico y Pale&oacute;geno, hace 66 millones de a&ntilde;os, cuando desaparecieron los dinosaurios (excepto las aves). La arcilla delgada contiene cantidades poco comunes de iridio, un elemento escaso en la corteza terrestre pero mucho m&aacute;s abundante en muchos asteroides.",
      "La misma capa se encuentra en todo el mundo. Junto con el cuarzo de impacto, las cuentas vidriosas de roca fundida y el cr&aacute;ter enterrado de Chicxulub en M&eacute;xico, apunta al impacto de un asteroide."],
     "El caso del fin de los dinosaurios"),
    ("Una secci&oacute;n de un n&uacute;cleo de hielo iluminada, con bandas claras y oscuras",
     "Secci&oacute;n del n&uacute;cleo de hielo GISP2 de Groenlandia, iluminada desde abajo. Anthony Gow, USACE y NOAA (dominio p&uacute;blico).",
     "Este es un cilindro de hielo perforado desde lo profundo de la capa de hielo de Groenlandia. &iquest;Qu&eacute; podr&iacute;an ser las bandas claras y oscuras?",
     ["Cada par de bandas, una clara y una oscura, es un a&ntilde;o de nieve: la nieve del verano se ve distinta de la del invierno. Contar las bandas, como contar los anillos de un &aacute;rbol, permite fechar el hielo.",
      "El hielo tambi&eacute;n atrapa burbujas de aire, polvo, ceniza y sustancias qu&iacute;micas del a&ntilde;o en que cay&oacute;. El equipo de Clair Patterson us&oacute; capas como estas para mostrar que el plomo en el aire aument&oacute; unas 200 veces despu&eacute;s de que empez&oacute; a usarse la gasolina con plomo."],
     "El caso de la edad de la Tierra"),
    ("El f&oacute;sil de un trilobites, un animal ovalado con el cuerpo segmentado, junto a una barra de escala",
     "Un f&oacute;sil de trilobites. NPS/Megan Norr (dominio p&uacute;blico).",
     "&iquest;Qu&eacute; tipo de animal era este, y d&oacute;nde crees que viv&iacute;a?",
     ["Es un trilobites, un pariente extinto de los insectos, los cangrejos y las ara&ntilde;as de hoy. Los trilobites vivieron desde hace unos 520 millones de a&ntilde;os hasta hace unos 252 millones de a&ntilde;os.",
      "Los cient&iacute;ficos deducen c&oacute;mo viv&iacute;an compar&aacute;ndolos con animales actuales de forma parecida, como los cangrejos herradura y las cochinillas. Los trilobites se encuentran en rocas que se formaron en el mar, junto a otros animales marinos, as&iacute; que viv&iacute;an en el oc&eacute;ano."],
     "Razonamiento por analog&iacute;a"),
    ("Un ca&ntilde;&oacute;n profundo y seco con lagos en el fondo, en un paisaje &aacute;rido",
     "Lower Grand Coulee, Washington. National Park Service (dominio p&uacute;blico).",
     "Este ca&ntilde;&oacute;n est&aacute; en una parte seca de Washington donde no hay ning&uacute;n r&iacute;o grande. &iquest;Qu&eacute; pudo haberlo excavado?",
     ["Inundaciones gigantes y repetidas al final de la &uacute;ltima edad de hielo. Una presa de hielo reten&iacute;a el lago glacial Missoula, en Montana. Cuando la presa se romp&iacute;a, el lago se vaciaba a trav&eacute;s del este de Washington en cuesti&oacute;n de d&iacute;as.",
      "El ge&oacute;logo J Harlen Bretz propuso la idea de la inundaci&oacute;n en la d&eacute;cada de 1920, y la mayor&iacute;a de los ge&oacute;logos la rechaz&oacute; durante d&eacute;cadas. Las ondulaciones gigantes, las cascadas secas y las antiguas orillas del lago terminaron por convencerlos."],
     "El caso de los Channeled Scablands"),
    ("Un lago azul profundo dentro de un cr&aacute;ter volc&aacute;nico redondo, con una isla",
     "Crater Lake y Wizard Island, Oreg&oacute;n. David E. Wieprecht, USGS (dominio p&uacute;blico).",
     "&iquest;Por qu&eacute; hay un lago profundo y redondo en la cima de esta monta&ntilde;a?",
     ["Hace unos 7,700 a&ntilde;os, un volc&aacute;n llamado monte Mazama hizo erupci&oacute;n y se hundi&oacute; sobre s&iacute; mismo, dejando una enorme hondonada que se llen&oacute; con lluvia y nieve. Su ceniza se encuentra en gran parte del noroeste del Pac&iacute;fico.",
      "La tradici&oacute;n oral del pueblo klamath cuenta de una batalla entre dos esp&iacute;ritus que termin&oacute; cuando una monta&ntilde;a se derrumb&oacute; sobre s&iacute; misma, y unas sandalias encontradas bajo la ceniza muestran que hab&iacute;a gente viviendo cerca en esa &eacute;poca."],
     "Conocimiento ind&iacute;gena"),
    ("Fotograf&iacute;a en blanco y negro de roca en capas en el Gran Ca&ntilde;&oacute;n",
     "Roca en capas en el Gran Ca&ntilde;&oacute;n. USGS Geology and Ecology of National Parks (dominio p&uacute;blico).",
     "&iquest;Cu&aacute;l de estas capas se form&oacute; primero? &iquest;C&oacute;mo lo sabes?",
     ["En capas como estas, las de abajo se formaron primero y las de arriba se formaron despu&eacute;s. El cient&iacute;fico dan&eacute;s Nicol&aacute;s Steno describi&oacute; esta regla, la superposici&oacute;n, en 1669.",
      "Leer las capas de abajo hacia arriba cuenta una historia: mares, playas, desiertos y r&iacute;os que llegaron y se fueron. Faltan algunos cap&iacute;tulos, donde las capas se desgastaron antes de que se formaran otras nuevas encima."],
     "Razonamiento narrativo"),
]
assert len(TRACES) == len(cr.TRACES)
TOM = dict(
    trace="Huella", reveal="Revelar: lo que piensan los cient&iacute;ficos", strat="Estrategia", more="M&aacute;s (en ingl&eacute;s)",
    sheet="Respuestas", label="La huella del mes &nbsp; #____ &nbsp;&nbsp; Nombre: ______________________________",
    qs=["&iquest;Qu&eacute; observas?", "&iquest;Qu&eacute; crees que pas&oacute;? &iquest;Por qu&eacute;?",
        "&iquest;Qu&eacute; otra evidencia te ayudar&iacute;a a decidir?", "Despu&eacute;s de la revelaci&oacute;n: &iquest;qu&eacute; cambi&oacute; en tu manera de pensar?"],
)

# ------------------------------------------------------------------ assessment
TICKETS = [
    "Nombra dos explicaciones que consideraron los cient&iacute;ficos en este caso. &iquest;Qu&eacute; evidencia les ayud&oacute; a elegir entre ellas? &iquest;Por qu&eacute; esa?",
    "Si la explicaci&oacute;n aceptada es correcta, nombra una huella que deber&iacute;amos esperar encontrar. &iquest;Se ha encontrado? &iquest;D&oacute;nde?",
    "Nombra dos l&iacute;neas de evidencia que vengan de campos muy diferentes. &iquest;Por qu&eacute; es m&aacute;s convincente que coincidan que cada una por separado?",
    "&iquest;Qu&eacute; proceso que ocurre hoy ayuda a explicar una huella de este caso? &iquest;Qu&eacute; tan seguros podemos estar de que funcion&oacute; igual en el pasado? &iquest;Por qu&eacute;?",
    "&iquest;Cu&aacute;l era la observaci&oacute;n desconcertante en este caso? &iquest;Qu&eacute; explicaci&oacute;n le dio sentido, y qu&eacute; m&aacute;s podr&iacute;a haberla explicado?",
    "Dibuja un modelo r&aacute;pido de lo que pas&oacute;. Rotula una parte que los cient&iacute;ficos observaron y una parte que dedujeron.",
    "Pon en orden tres sucesos de este caso. &iquest;C&oacute;mo saben los cient&iacute;ficos ese orden?",
    "&iquest;Qu&eacute; parte de esta explicaci&oacute;n todav&iacute;a se debate? &iquest;Qu&eacute; nueva evidencia ayudar&iacute;a a resolverlo?",
]
assert len(TICKETS) == len(cr.TICKETS)
TICKET_FOOT = "Nombre: ______________ &nbsp; Caso: ______________"
RUBRIC_HEAD = ("", "4 &middot; S&oacute;lido", "3 &middot; En desarrollo", "2 &middot; Inicial", "1 &middot; Todav&iacute;a no")
RUBRIC = [
    ("Evidencia", "Nombra evidencia espec&iacute;fica y explica c&oacute;mo se conecta con la explicaci&oacute;n.",
     "Nombra evidencia espec&iacute;fica, pero la conexi&oacute;n con la explicaci&oacute;n no est&aacute; clara o falta en parte.",
     "Se refiere a la evidencia en t&eacute;rminos generales (&ldquo;los f&oacute;siles lo muestran&rdquo;).",
     "Da una explicaci&oacute;n sin evidencia, o con evidencia que no tiene relaci&oacute;n."),
    ("Otras explicaciones", "Describe otra explicaci&oacute;n y dice qu&eacute; evidencia va en su contra.",
     "Nombra otra explicaci&oacute;n, pero no dice por qu&eacute; se descart&oacute;.",
     "Menciona que hab&iacute;a otras ideas sin nombrar ninguna.",
     "Trata la explicaci&oacute;n como la &uacute;nica posible."),
    ("Estrategia de razonamiento", "Usa una estrategia (como la retrodicci&oacute;n o la convergencia de evidencias) correctamente y explica por qu&eacute; hace m&aacute;s fuerte la conclusi&oacute;n.",
     "Usa una estrategia correctamente, pero no explica por qu&eacute; importa.",
     "Nombra una estrategia, pero la aplica de forma vaga o incorrecta.",
     "No usa ninguna estrategia reconocible."),
    ("Incertidumbre", "Dice qu&eacute; sigue siendo incierto y qu&eacute; nueva evidencia podr&iacute;a ayudar.",
     "Dice que algo es incierto, pero no qu&eacute; ayudar&iacute;a.",
     "Trata todo como completamente seguro o imposible de saber.",
     "No menciona la incertidumbre."),
]
AS = dict(
    tickets="Boletos de salida",
    tickets_p="Recorta los boletos. No hace falta usar los nombres formales de las estrategias para razonar bien.",
    rubric="R&uacute;brica: explicar lo que pas&oacute; en el pasado",
    rubric_p="Sirve para cualquier explicaci&oacute;n escrita u oral de cualquier caso.",
    sp="R&uacute;brica de un solo punto",
    sp_p="Los mismos cuatro criterios, m&aacute;s r&aacute;pida de usar. La columna del centro describe una explicaci&oacute;n s&oacute;lida. A la izquierda se anota lo que falta y a la derecha lo que va m&aacute;s all&aacute;.",
    sp_head=("Todav&iacute;a no: lo que falta", "La meta", "M&aacute;s all&aacute;: lo que va m&aacute;s lejos"),
    rubric_end="Las respuestas s&oacute;lidas nombran evidencia espec&iacute;fica, explican c&oacute;mo se conecta con la explicaci&oacute;n, toman en serio otras explicaciones y reconocen lo que sigue siendo incierto.",
)

# ------------------------------------------------------------------ backyard planning sheet
BY = dict(
    title="Nuestro caso del vecindario: hoja de planificaci&oacute;n",
    trace="La huella:", where="D&oacute;nde est&aacute;:",
    observe="Lo que observamos (no lo que creemos que lo caus&oacute;)",
    expl="Nuestras explicaciones y lo que predice cada una",
    th=("Explicaci&oacute;n posible", "Si es correcta, &iquest;qu&eacute; m&aacute;s deber&iacute;amos encontrar? &iquest;D&oacute;nde?", "Lo que encontramos"),
    other="Otra evidencia que podr&iacute;amos revisar (fotos, mapas, registros, personas, procesos que ocurren hoy)",
    best="Nuestra mejor explicaci&oacute;n, y lo que sigue siendo incierto",
)


# ------------------------------------------------------------------ pages
def _head(en_slug, title, dek, pdf):
    en_title = next(t for s, t, *_ in cr.RESOURCES if s == en_slug)
    return f"""<div class="screen-only case-head">
  <p><a href="{{r}}classroom-6-12.html" lang="en">In the classroom: grades 6&ndash;12</a> &middot; <a href="{{r}}resources/{en_slug}.html" lang="en" hreflang="en">English: {en_title}</a></p>
  <h1>{title}</h1>
  <p class="dek">{dek}</p>
  <p class="res-actions"><a class="button" href="{{r}}downloads/{pdf}">Descargar el PDF</a><a class="button secondary" href="{{r}}downloads/word/{word_name(pdf)}">Word (editable)</a><button type="button" class="print-button" onclick="window.print()">Imprimir esta p&aacute;gina</button></p>
  <p class="es-note" lang="en">Spanish translation for students. Teacher notes and keys are on the <a href="{{r}}resources/{en_slug}.html">English page</a>.</p>
</div>"""


# The seven strategies in Spanish by toolkit anchor: guiding questions and names (poster and the Spanish page)
ES_Q = {
    "hypotheses": "¿Qué más podría explicar esto?",
    "abduction": "¿Qué explicación da cuenta mejor de toda la evidencia?",
    "analogy": "¿A qué se parece esto hoy, y dónde deja de funcionar la comparación?",
    "consilience": "¿Distintos tipos de evidencia apuntan a la misma respuesta?",
    "retrodiction": "Si nuestra explicación es correcta, ¿qué deberíamos encontrar, y dónde?",
    "narrative": "¿Podemos contar una sola historia que encaje con cada pieza, en el orden correcto?",
    "models": "¿Qué modelo conecta esta huella con lo que nos dice, y cómo sabemos que el modelo funciona?",
}
ES_N = {"hypotheses": "Hipótesis de trabajo múltiples", "abduction": "Abducción", "analogy": "Razonamiento por analogía",
        "consilience": "Convergencia de evidencias", "retrodiction": "Retrodicción", "narrative": "Razonamiento narrativo",
        "models": "Inferencia basada en modelos"}


def _name():
    return f'<p class="name-line">{NAME}</p>'


def _foot():
    return f'<p class="tpl-foot">{FOOT}</p>'


def link_es(en_slug):
    """The 'En español' line for an English resource page."""
    slug, title, pdf, what = BY_EN[en_slug]
    return (f'<p class="res-es screen-only"><span lang="es">En espa&ntilde;ol:</span> {what} '
            f'(<a href="{{r}}resources/{slug}.html" hreflang="es">web</a> &middot; '
            f'<a href="{{r}}downloads/{pdf}" hreflang="es">PDF</a> &middot; '
            f'<a href="{{r}}downloads/word/{word_name(pdf)}" hreflang="es">Word</a>)</p>')


def card_sort(page):
    letters = "ABCDEFGHIJKLMNOPQR"
    cards = "".join(f'<li class="q-card"><span class="q-id">{letters[i]}</span>{t}</li>' for i, t in enumerate(CARDS))
    piles = "".join(f'<li class="pile-card">{p}</li>' for p in PILES)
    page("resources/card-sort-es.html", "¿Histórica o experimental? Tarjetas | Teaching the Historical Sciences", f"""
{_head("card-sort", SHEETS[0][2], "Dieciocho preguntas cient&iacute;ficas reales para recortar y clasificar.", SHEETS[0][3])}
<section class="template">
  <h2>Preguntas para clasificar</h2>
  <p class="template-key">{CARD_NOTE}</p>
  <ul class="pile-cards">{piles}</ul>
  <ul class="q-cards">{cards}</ul>
  {_foot()}
</section>
""", section="classroom.html", description="Spanish version of the card sort's question cards.", lang="es")


def what_traces(page):
    rows = "".join("<tr><td></td><td></td><td></td></tr>" for _ in range(5))
    hyps = "".join(f'<li><h3>{t}</h3><p class="hyp">{WT["si"]} {h}, {WT["q"]}</p></li>' for t, h in HYP.values())
    th = "".join(f'<th scope="col">{h}</th>' for h in WT["th"])
    page("resources/what-traces-es.html", "¿Qué huellas esperaríamos encontrar? | Teaching the Historical Sciences", f"""
{_head("what-traces", SHEETS[1][2], "Antes de ver la evidencia, predice las huellas que deber&iacute;a haber dejado lo que pas&oacute;. Luego compara tus predicciones con lo que encontraron los cient&iacute;ficos.", SHEETS[1][3])}
<section class="template">
  <h2>{SHEETS[1][2]}</h2>
  {_name()}
  <p class="tpl-label">{WT["hyp"]}</p>
  <p class="fill-in">{WT["si"]} <span class="blank"></span></p>
  <p class="tpl-label">{WT["then"]}</p>
  <table class="hyp-chart traces-chart"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>
  <p class="tpl-label">{WT["gun"]}</p>
  <p>{WT["gun_q"]}</p>
  <div class="write-lines"></div>
  <p class="tpl-label">{WT["other"]}</p>
  <p>{WT["other_q"]}</p>
  <div class="write-lines"></div>
  {_foot()}
</section>
<section class="template">
  <h2>{WT["list_h"]}</h2>
  <p class="template-key">{WT["list_p"]}</p>
  <ol class="prompt-list">{hyps}</ol>
  {_foot()}
</section>
""", section="classroom.html", description="Spanish version of the What traces would we expect to find? student sheet.", lang="es")


def model_revise(page):
    rounds = "".join(f"""<div class="model-round"><p class="tpl-label">{t}</p><p class="mr-prompt">{p}</p><div class="draw-box"></div>
        <p class="mr-ev">{MR["ev"]} _________________________________________</p></div>""" for t, p in MR["rounds"])
    page("resources/model-revise-es.html", "Modelar y revisar | Teaching the Historical Sciences", f"""
{_head("model-revise", SHEETS[2][2], "Dibuja un modelo que explique una huella misteriosa y rev&iacute;salo dos veces cuando llegue nueva evidencia.", SHEETS[2][3])}
<section class="template">
  <h2>{SHEETS[2][2]}</h2>
  {_name()}
  <p class="fill-in">{MR["trace"]} <span class="blank"></span></p>
  <div class="model-rounds">{rounds}</div>
  <p class="tpl-label">{MR["back"]}</p>
  <p>{MR["back_q"]}</p>
  <div class="write-lines"></div>
  {_foot()}
</section>
""", section="classroom.html", description="Spanish version of the Model, then revise student sheet.", lang="es")


def trace_of_the_month(page):
    items = ""
    for i, ((mo, img, *_rest), (alt, credit, q, reveal, label)) in enumerate(zip(cr.TRACES, TRACES), 1):
        href, strat = cr.TRACES[i - 1][6][0], cr.TRACES[i - 1][7]
        rev = "".join(f"<p>{p}</p>" for p in reveal)
        items += f"""<article class="tom" id="trace-{i}">
    <p class="tom-month">{TOM["trace"]} {i} &middot; {MONTHS[mo]}</p>
    <figure><img src="{img}" alt="{alt}" loading="lazy"><figcaption>{credit}</figcaption></figure>
    <p class="tom-q">{q}</p>
    <details class="tom-reveal"><summary>{TOM["reveal"]}</summary>{rev}
      <p class="tom-link">{TOM["strat"]}: {STRATEGY[strat]}. {TOM["more"]}: <a href="{{r}}{href}" hreflang="en">{label}</a></p></details>
  </article>"""
    qs = "".join(f'<p class="tom-sheet-q">{q}</p><div class="write-lines short"></div>' for q in TOM["qs"])
    half = f'<div class="tom-half"><p class="tpl-label">{TOM["label"]}</p>{qs}</div>'
    page("resources/trace-of-the-month-es.html", "La huella del mes | Teaching the Historical Sciences", f"""
{_head("trace-of-the-month", SHEETS[3][2], "Nueve huellas del pasado, una para cada mes del a&ntilde;o escolar. Observa la foto, piensa en la pregunta y, al final del mes, abre la revelaci&oacute;n.", SHEETS[3][3])}
<div class="screen-only tom-list">
  {items}
</div>
<section class="template print-only">
  <h2>La huella del mes: {TOM["sheet"].lower()}</h2>
  {half}
  <div class="cut-line"></div>
  {half}
</section>
""", section="classroom.html", description="Spanish version of Trace of the Month: nine traces with reveals, and the response sheet.", lang="es")


def assessment(page):
    tickets = "".join(f'<li class="ticket"><p class="tpl-label">{STRATEGY[s]}</p><p>{q}</p><div class="write-lines short"></div><p class="t-name">{TICKET_FOOT}</p></li>'
                      for (s, _), q in zip(cr.TICKETS, TICKETS))
    head = "".join(f'<th scope="col">{h}</th>' for h in RUBRIC_HEAD)
    rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in RUBRIC)
    page("resources/assessment-es.html", "Boletos de salida y rúbrica | Teaching the Historical Sciences", f"""
{_head("assessment", SHEETS[4][2], "Boletos de salida para cada estrategia de razonamiento, una r&uacute;brica de cuatro niveles y una r&uacute;brica de un solo punto.", SHEETS[4][3])}
<section class="template">
  <h2>{AS["tickets"]}</h2>
  <p class="template-key">{AS["tickets_p"]}</p>
  <ul class="tickets">{tickets}</ul>
  {_foot()}
</section>
<section class="template">
  <h2>{AS["rubric"]}</h2>
  <p class="template-key">{AS["rubric_p"]}</p>
  <table class="key-table rubric"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>
  <p class="template-key">{AS["rubric_end"]}</p>
  {_foot()}
</section>
<section class="template" id="single-point">
  <h2>{AS["sp"]}</h2>
  <p class="template-key">{AS["sp_p"]}</p>
  {_name()}
  <table class="key-table rubric single-point"><thead><tr>{"".join(f'<th scope="col">{h}</th>' for h in AS["sp_head"])}</tr></thead><tbody>{cr.single_point_rows(RUBRIC)}</tbody></table>
  {_foot()}
</section>
""", section="classroom.html", description="Spanish version of the exit tickets and rubrics.", lang="es")


def backyard(page):
    rows = "".join("<tr><td></td><td></td><td></td></tr>" for _ in range(3))
    th = "".join(f'<th scope="col">{h}</th>' for h in BY["th"])
    page("resources/backyard-es.html", "Un caso en tu propio vecindario | Teaching the Historical Sciences", f"""
{_head("backyard", SHEETS[5][2], "Cada lugar guarda huellas de su pasado. Usa esta hoja para investigar una cerca de tu escuela, como lo hacen los cient&iacute;ficos.", SHEETS[5][3])}
<section class="template">
  <h2>{BY["title"]}</h2>
  {_name()}
  <p class="fill-in">{BY["trace"]} <span class="blank"></span></p>
  <p class="fill-in">{BY["where"]} <span class="blank"></span></p>
  <p class="tpl-label">{BY["observe"]}</p>
  <div class="write-lines short"></div>
  <p class="tpl-label">{BY["expl"]}</p>
  <table class="hyp-chart traces-chart"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>
  <p class="tpl-label">{BY["other"]}</p>
  <div class="write-lines short"></div>
  <p class="tpl-label">{BY["best"]}</p>
  <div class="write-lines"></div>
  {_foot()}
</section>
""", section="classroom.html", description="Spanish version of the backyard case planning sheet.", lang="es")


def build(page):
    card_sort(page)
    what_traces(page)
    model_revise(page)
    trace_of_the_month(page)
    assessment(page)
    backyard(page)
