"""The Spanish landing page, es/index.html: one door to every Spanish material on the site.

Lists the K-5 activity sheets and poster (elementary.es_section), the nine cases (handout PDF and Word, evidence cards), the six classroom sheets,
the blank templates, and the toolkit poster with the seven strategies.
Teacher notes, keys and case pages stay in English; each item links to its English page.
"""
import classroom_es
import elementary
import hs_pages
from students_es import ES


def _cases(finder):
    out = ""
    for row in finder:  # build.FINDER: slug, layer class, ...
        slug, layer = row[0], row[1]
        e = ES[slug]
        out += f"""<li class="es-case">
  <img src="{{r}}assets/img/strata/{layer}.jpg" alt="" loading="lazy">
  <div>
    <h3>{e['title']}</h3>
    <p class="es-q">{e['question']}</p>
    <p class="es-links">Hoja del estudiante: <a href="{{r}}downloads/{slug}-student-es.pdf">PDF</a> &middot;
      <a href="{{r}}downloads/word/{slug}-student-es.docx">Word</a><br>
      <a href="{{r}}cases/{slug}-cards-es.html">Tarjetas de evidencia</a> &middot;
      <a href="{{r}}cases/{slug}.html" hreflang="en">P&aacute;gina del caso <span class="es-en">(en ingl&eacute;s)</span></a></p>
  </div>
</li>"""
    return out


def _sheets():
    out = ""
    for slug, en, title, pdf, _what in classroom_es.SHEETS:
        out += f"""<li><a class="es-sheet" href="{{r}}resources/{slug}.html">{title}</a>
  <span class="es-links"><a href="{{r}}downloads/{pdf}">PDF</a> &middot; <a href="{{r}}downloads/word/{classroom_es.word_name(pdf)}">Word</a> &middot;
  <a href="{{r}}resources/{en}.html" hreflang="en">notas para el docente <span class="es-en">(en ingl&eacute;s)</span></a></span></li>"""
    return out


def _strategies():
    return "".join(
        f'<li><a href="{{r}}toolkit/{s[0]}.html" hreflang="en"><strong>{classroom_es.ES_N[s[0]]}</strong></a>'
        f'<span>{classroom_es.ES_Q[s[0]]}</span>'
        f'<span class="es-links">P&oacute;ster: <a href="{{r}}downloads/{s[0]}-poster-es.pdf">carta</a> &middot; '
        f'<a href="{{r}}downloads/{s[0]}-poster-es-11x17.pdf">11&times;17</a></span></li>' for s in hs_pages.STRATEGIES)


def build(page, finder):
    page("es/index.html", "Materiales en español | Teaching the Historical Sciences", f"""
<div lang="es">
<div class="case-head">
  <p class="crumb"><a href="{{r}}index.html" hreflang="en">Inicio <span class="es-en">(en ingl&eacute;s)</span></a></p>
  <h1>Materiales en espa&ntilde;ol</h1>
  <p class="dek">&iquest;C&oacute;mo podemos saber qu&eacute; pas&oacute; cuando nadie estuvo all&iacute; para verlo? Aqu&iacute; est&aacute;n todos los materiales en espa&ntilde;ol del sitio, de kinder a 12.&ordm; grado: hojas para estudiantes, tarjetas de evidencia, plantillas y p&oacute;steres. Son gratuitos para usar y adaptar en clase.</p>
  <p class="es-jump">Ir a: <a href="#primaria">Primaria (kinder a 5.&ordm; grado)</a> &middot; <a href="#casos">6.&ordm; a 12.&ordm; grado</a></p>
</div>
<div class="es-wrap">
<aside class="callout es-note">
  <p><strong>Para docentes:</strong> aqu&iacute; est&aacute;n los materiales para estudiantes en espa&ntilde;ol. Las notas para el docente, las claves de respuestas, las p&aacute;ginas de los casos y las p&aacute;ginas de las estrategias est&aacute;n en ingl&eacute;s; cada material enlaza a su versi&oacute;n en ingl&eacute;s. La traducci&oacute;n la hizo Claude y todav&iacute;a falta que la revise un docente de ciencias hispanohablante. Las correcciones son bienvenidas en <a href="mailto:ron.gray@nau.edu">ron.gray@nau.edu</a>.</p>
</aside>

{elementary.es_section()}

<h2 id="casos">6.&ordm; a 12.&ordm; grado: nueve casos</h2>
<p>Cada caso es un misterio cient&iacute;fico real. La hoja del estudiante (cuatro p&aacute;ginas) presenta la pregunta, las pistas y las explicaciones en competencia; las tarjetas de evidencia se imprimen y se recortan para trabajar en grupos. Los casos van del m&aacute;s reciente al m&aacute;s antiguo.</p>
<ul class="es-cases">{_cases(finder)}</ul>

<h2 id="estrategias">6.&ordm; a 12.&ordm; grado: siete maneras de razonar sobre el pasado</h2>
<div class="es-poster">
  <a href="{{r}}downloads/toolkit-poster-es.pdf"><img src="{{r}}assets/img/toolkit-poster-es-thumb.png" alt="Miniatura del p&oacute;ster con las siete estrategias, cada una con una foto y su pregunta" width="150"></a>
  <div>
    <p>Los cient&iacute;ficos que estudian el pasado usan estas estrategias. Cada una viene con una pregunta que los estudiantes pueden hacerse. No son pasos: se usan en cualquier orden.</p>
    <p class="es-links">P&oacute;ster para el sal&oacute;n: <a href="{{r}}downloads/toolkit-poster-es.pdf">tama&ntilde;o carta</a> &middot; <a href="{{r}}downloads/toolkit-poster-es-11x17.pdf">11&times;17</a></p>
  </div>
</div>
<ul class="es-strategies">{_strategies()}</ul>
<p class="es-small">Cada estrategia tiene su propio p&oacute;ster en espa&ntilde;ol y su propia p&aacute;gina, en ingl&eacute;s.</p>

<h2 id="aula">6.&ordm; a 12.&ordm; grado: hojas para el aula</h2>
<p>Rutinas que funcionan con cualquier caso. Cada hoja tiene versi&oacute;n web, PDF y Word (se abre tambi&eacute;n en Google Docs).</p>
<ul class="es-sheets">{_sheets()}</ul>

<h2 id="plantillas">6.&ordm; a 12.&ordm; grado: plantillas</h2>
<p><a href="{{r}}templates-es.html">Tabla de hip&oacute;tesis en competencia y mapa de convergencia de evidencias</a>, listas para imprimir.</p>
</div>
</div>
""", description="Spanish student materials for grades K-12: elementary activity sheets, case handouts, evidence cards, classroom sheets, templates and posters.", lang="es")
