# -*- coding: utf-8 -*-
"""
Spanish version of the denim size chart: /es/tabla-de-tallas-vaquero/

Why this page: the English size-chart page gets 34 impressions in three days at
position 22, and Spanish demand is already visible (the weight page query). The
tables are numeric, so translation is cheap and the page can rank in a market
where almost no factory publishes Spanish size data.

Reuses the English page's table markup (headers translated), the size finder and
its stylesheet, then links the two languages with hreflang.
"""
import datetime
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.getcwd()
JEANS = os.path.join(ROOT, "jeans", "index.html")
EN_PAGE = os.path.join(ROOT, "tools", "denim-size-chart", "index.html")
ES_DIR = os.path.join(ROOT, "es", "tabla-de-tallas-vaquero")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LLMS = os.path.join(ROOT, "llms.txt")

EN_URL = "https://zuoyugarment.com/tools/denim-size-chart/"
ES_URL = "https://zuoyugarment.com/es/tabla-de-tallas-vaquero/"
WEIGHT_ES = "https://zuoyugarment.com/es/cuanto-pesa-un-pantalon-vaquero/"

TITLE = "Tabla de tallas de vaqueros: EU, US, UK y Japón"
DESC = ("Tabla de tallas de vaqueros con medidas del cuerpo en centímetros y conversión EU, US, "
        "UK y Japón para seis categorías, más cómo medir y la tolerancia de nuestra base.")

HEADERS = {
    "EU": "EU", "US": "US", "UK": "UK", "JP": "JP", "Letter": "Talla",
    "Bust": "Pecho", "Chest": "Pecho", "Waist": "Cintura", "Hip": "Cadera",
    "Shoulder": "Hombro", "Back length": "Largo espalda", "Thigh": "Muslo",
    "Knee": "Rodilla", "Front rise": "Tiro delantero", "Leg opening": "Boca de pierna",
    "Inseam": "Entrepierna", "Inseam options": "Opciones de entrepierna",
    "Lengths (cm)": "Largos (cm)", "Inseam (cm)": "Entrepierna (cm)", "W size": "Talla W",
    "Measurement": "Medida", "Increment per size": "Incremento por talla",
    "Tolerance": "Tolerancia", "Shoulder width": "Ancho de hombro",
    "Chest / bust": "Pecho", "Inseam": "Entrepierna",
}

CAPTIONS = {
    "Increments and tolerances of our base blocks":
        "Incrementos y tolerancias de nuestras bases de patrón",
    "Body measurements in cm. Bust, waist, shoulder width and back length.":
        "Medidas del cuerpo en cm: pecho, cintura, ancho de hombro y largo de espalda.",
    "Body measurements in cm. Inseam is the regular/long split we grade to; front rise is measured from the crotch seam to the top of the waistband.":
        "Medidas del cuerpo en cm. La entrepierna es la división regular/largo con la que escalamos; "
        "el tiro delantero se mide desde la costura de la horcajadura hasta la parte superior de la pretina.",
    "Waist and hip in cm; inseam options 3 / 5 / 7 inch (8 / 13 / 18 cm).":
        "Cintura y cadera en cm; opciones de entrepierna 3 / 5 / 7 pulgadas (8 / 13 / 18 cm).",
    "Waist and hip in cm; lengths for mini / above knee / midi / maxi.":
        "Cintura y cadera en cm; largos mini / sobre rodilla / midi / maxi.",
    "Body measurements in cm. Chest, waist, shoulder width and back length.":
        "Medidas del cuerpo en cm: pecho, cintura, ancho de hombro y largo de espalda.",
    "Body measurements in cm. Thigh, knee and leg opening are garment measurements taken flat and doubled; inseam options are 30 / 32 / 34 inch.":
        "Medidas del cuerpo en cm. Muslo, rodilla y boca de pierna son medidas de la prenda tomadas "
        "en plano y duplicadas; las opciones de entrepierna son 30 / 32 / 34 pulgadas.",
    "The four size systems side by side, at the sizes people ask about most.":
        "Los cuatro sistemas de talla lado a lado, en las tallas más consultadas.",
    "Women's bottoms and dresses": "Partes de abajo y vestidos de mujer",
    "Men's jeans (waist sizes)": "Vaqueros de hombre (tallas de cintura)",
}

CATEGORIES = [
    ("topsw", "Mujer: partes de arriba y chaquetas", "tbl-topsw"),
    ("trouserw", "Mujer: pantalones y vaqueros", "tbl-trouserw"),
    ("shortsw", "Mujer: shorts", "tbl-shortsw"),
    ("skirtw", "Mujer: faldas", "tbl-skirtw"),
    ("topsm", "Hombre: partes de arriba y chaquetas", "tbl-topsm"),
    ("denimm", "Hombre: vaqueros (tallas W)", "tbl-denimm"),
]

FAQ = [
    ("¿Hay una guía de tallas para cada categoría?",
     "Las seis tablas de esta página son la guía: mujer (partes de arriba, pantalones, shorts y "
     "faldas) y hombre (partes de arriba y vaqueros), cada una con conversión EU, US, UK y Japón y "
     "medidas del cuerpo en centímetros. La guía de un modelo concreto se entrega con la cotización, "
     "escalada desde estas bases a tu tabla."),
    ("¿Cuál es la diferencia entre tabla de tallas y guía de tallas?",
     "La guía explica cómo medir; la tabla da los números. Esta página es las dos cosas: las notas "
     "bajo cada tabla indican por dónde pasar la cinta, y las filas dan los centímetros con los que "
     "comparar."),
    ("¿De qué tabla de tallas escala una fábrica china?",
     "Escalamos desde nuestras propias bases de patrón y publicamos las conversiones EU, US, UK y "
     "Japón con medidas del cuerpo en centímetros para seis categorías. Las tallas de letra no "
     "tienen definición internacional oficial, así que la tabla de la marca prevalece sobre la nuestra."),
    ("¿Por qué la misma talla de letra queda distinta entre marcas?",
     "Las tallas de letra no están normalizadas y cada marca mueve su base de patrón. Compara las "
     "medidas del cuerpo en centímetros con tu propia tabla, no la letra."),
    ("¿Cortáis con vuestra tabla o con la nuestra?",
     "Con la tuya. Estas tablas son el punto de partida de la cotización y el rango al que podemos "
     "escalar sin rehacer la base. Si tu tabla cae entre dos filas, escalamos a la tuya."),
    ("¿Cuál es la tolerancia del escalado?",
     "Unos 0,5 cm en medidas del cuerpo y 0,3 cm en ancho de hombro, medido sobre la muestra sellada "
     "antes de producir. Si la muestra se sale de tolerancia, volvemos a cortar antes del bulk."),
]


def translate_headers(block, all_cells=False):
    def repl(m):
        inner = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        es = HEADERS.get(inner)
        return "<th>%s</th>" % (es if es else inner)
    block = re.sub(r"<thead>(.*?)</thead>",
                   lambda m: "<thead>" + re.sub(r"<th[^>]*>(.*?)</th>", repl, m.group(1), flags=re.S) + "</thead>",
                   block, flags=re.S)
    if "<thead>" not in block or all_cells:
        block = re.sub(r"<th[^>]*>(.*?)</th>", repl, block, flags=re.S)
    for en, es in CAPTIONS.items():
        block = block.replace(">%s<" % en, ">%s<" % es)
    block = block.replace("regular / long split", "regular / largo")
    return block


def build(header, footer, style, finder_js, tables):
    tables_html = ""
    for _, label, tid in CATEGORIES:
        tables_html += '<h3>%s</h3>\n<div class="table-scroll">%s</div>\n' % (label, tables[tid])

    faq_html = "".join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in FAQ)
    graph = [
        {"@type": "WebPage", "name": TITLE, "description": DESC, "inLanguage": "es",
         "url": ES_URL, "mainEntityOfPage": ES_URL,
         "publisher": {"@id": "https://zuoyugarment.com/#organization"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://zuoyugarment.com/"},
            {"@type": "ListItem", "position": 2, "name": "Herramientas", "item": "https://zuoyugarment.com/tools/"},
            {"@type": "ListItem", "position": 3, "name": "Tabla de tallas", "item": ES_URL}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph},
                    ensure_ascii=False, separators=(",", ":"))

    return """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s | Zuoyu Garment</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#12283f">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="%(es)s">
<link rel="alternate" hreflang="es" href="%(es)s">
<link rel="alternate" hreflang="en" href="%(en)s">
<link rel="alternate" hreflang="x-default" href="%(en)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Zuoyu Garment">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(es)s">
<meta property="og:locale" content="es_ES">
<link rel="stylesheet" href="/assets/style.css">
<style>
%(style)s
</style>
<script type="application/ld+json">%(ld)s</script>
</head>
<body>
%(header)s
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Migas de pan"><a href="/">Inicio</a><span>/</span><a href="/tools/">Herramientas</a><span>/</span>Tabla de tallas</nav></div>
  <div class="page-head"><div class="wrap">
    <p class="eyebrow">Herramienta de tallas</p>
    <h1>Tabla de tallas de vaqueros: EU, US, UK y Japón</h1>
    <p class="lede" style="max-width:70ch">Medidas del cuerpo en centímetros para seis categorías, con conversión entre sistemas. Si tu talla cae entre dos filas, cortamos con tu tabla, no con la nuestra.</p>
    <p class="langbar">Idiomas: English &middot; <strong>Español</strong></p>
  </div></div>

  <section><div class="wrap">
    <div class="toolbox" style="max-width:640px;margin:1.2rem 0">
      <label for="sz-cat">Buscar una talla</label>
      <select id="sz-cat">
        <option value="topsw" selected>Mujer &mdash; partes de arriba y chaquetas</option>
        <option value="trouserw">Mujer &mdash; pantalones y vaqueros</option>
        <option value="shortsw">Mujer &mdash; shorts</option>
        <option value="skirtw">Mujer &mdash; faldas</option>
        <option value="topsm">Hombre &mdash; partes de arriba y chaquetas</option>
        <option value="denimm">Hombre &mdash; vaqueros (tallas W)</option>
      </select>
      <label for="sz-q">Talla en cualquier sistema (p. ej. 38, 6, M, W32, 11)</label>
      <input id="sz-q" type="text" placeholder="38">
      <button id="sz-showall" type="button">Mostrar todas las tablas</button>
      <div id="sz-out" class="out"><div><span>Coincidencia</span><b id="sz-match">&mdash;</b></div></div>
    </div>

    <h2>Tablas por categoría</h2>
    %(tables)s

    <h2>Cómo medir</h2>
    <ul>
      <li><strong>Pecho</strong> &mdash; por la parte más llena, cinta horizontal bajo las axilas, brazos abajo.</li>
      <li><strong>Cintura</strong> &mdash; en el punto más estrecho del torso, medido sobre el cuerpo y no sobre la pretina.</li>
      <li><strong>Cadera</strong> &mdash; por la parte más llena del asiento, unos 18&ndash;20 cm por debajo de la cintura.</li>
      <li><strong>Entrepierna</strong> &mdash; desde la costura de la horcajadura hasta el bajo deseado, de pie y sin zapatos.</li>
      <li><strong>Largo de espalda</strong> &mdash; desde el punto central de la nuca hasta el bajo, sin estirar el tejido.</li>
    </ul>

    <h2>Tolerancias de nuestra base</h2>
    <p>Una base de patrón por categoría, escalada hacia arriba y hacia abajo. Los incrementos son los que usa nuestro departamento de patronaje; las tolerancias son las que exigimos a la muestra sellada antes del bulk.</p>
    %(grading)s

    <div class="divider-label">Preguntas frecuentes</div>
    %(faq)s

    <p>Esta es la versión en español de nuestra <a href="%(en)s">tabla de tallas en inglés</a>. Si buscas el peso, consulta la <a href="%(weightes)s">guía de peso del denim en español</a>; para una cotización con tabla de tallas de tu marca, <a href="/contact/">escríbenos</a>.</p>
  </div></section>

  <section class="cta-strip"><div class="wrap">
    <div><h2>¿Necesitas una tabla de tallas para tu marca?</h2><p>Envíanos tu tabla o una prenda de referencia: te decimos si podemos escalar sin rehacer la base.</p></div>
    <a class="btn btn-ghost" href="/contact/">Pedir cotización</a>
  </div></section>
</main>
%(footer)s
<script>
%(finder_js)s
</script>
</body>
</html>
""" % {"title": TITLE, "desc": DESC, "es": ES_URL, "en": EN_URL, "weightes": WEIGHT_ES,
       "style": style, "ld": ld, "header": header, "footer": footer,
       "tables": tables_html, "grading": tables["_grading"], "faq": faq_html,
       "finder_js": finder_js}


def main():
    for p in (JEANS, EN_PAGE):
        if not os.path.isfile(p):
            print("missing:", p)
            return 1
    jeans = io.open(JEANS, encoding="utf-8").read()
    header = re.search(r'<header class="site-head">.*?</header>', jeans, re.S).group(0)
    footer = re.search(r'<footer class="site-foot">.*?</footer>', jeans, re.S).group(0)

    en = io.open(EN_PAGE, encoding="utf-8").read()
    style = re.findall(r"<style[^>]*>(.*?)</style>", en, re.S)[0]
    finder_js = None
    for m in re.finditer(r"<script>(.*?)</script>", en, re.S):
        if "sz-cat" in m.group(1):
            finder_js = m.group(1)
            break
    if not finder_js:
        print("finder script not found")
        return 1
    # Spanish strings inside the finder
    finder_js = finder_js.replace(
        '{topsw:"Women tops", trouserw:"Women trousers", shortsw:"Women shorts",\n                  skirtw:"Women skirts", topsm:"Men tops", denimm:"Men jeans"}',
        '{topsw:"partes de arriba de mujer", trouserw:"pantalones de mujer", shortsw:"shorts de mujer", skirtw:"faldas de mujer", topsm:"partes de arriba de hombre", denimm:"vaqueros de hombre"}')
    finder_js = finder_js.replace(
        '"Type a size to see the full conversion, or scroll to the " + (KEYWORDS[id] || "") + " table."',
        '"Escribe una talla para ver la conversión completa, o baja hasta la tabla de " + (KEYWORDS[id] || "") + "."')
    finder_js = finder_js.replace(
        '"No " + v + " in the " + (KEYWORDS[id] || "chosen") + " table - try another category or another size system."',
        '"No hay " + v + " en la tabla de " + (KEYWORDS[id] || "la categoría elegida") + " - prueba otra categoría u otro sistema de talla."')
    finder_js = finder_js.replace('head[i] === "W size" ? "" : head[i] + " "',
                                  'head[i] === "Talla W" ? "" : head[i] + " "')

    tables = {}
    for tid in [c[2] for c in CATEGORIES] + ["_grading"]:
        if tid == "_grading":
            m = re.search(r'<table class="fact-table">.*?</table>', en, re.S)
        else:
            m = re.search(r'<table[^>]*id="%s".*?</table>' % tid, en, re.S)
        if not m:
            print("table not found:", tid)
            return 1
        tables[tid] = translate_headers(m.group(0), all_cells=(tid == "_grading"))
    print("tables translated:", len(tables) - 1)

    os.makedirs(ES_DIR, exist_ok=True)
    page = build(header, footer, style, finder_js, tables)
    io.open(os.path.join(ES_DIR, "index.html"), "w", encoding="utf-8", newline="\n").write(page)
    print("wrote ES size chart:", len(page), "bytes")

    # link from the English page
    if 'hreflang="es"' not in en:
        en = en.replace('<link rel="canonical" href="%s">' % EN_URL,
                        '<link rel="canonical" href="%s">\n<link rel="alternate" hreflang="es" href="%s">\n'
                        '<link rel="alternate" hreflang="x-default" href="%s">' % (EN_URL, ES_URL, EN_URL), 1)
        print("EN page: hreflang added")
    if ES_URL not in en:
        anchor = '<p class="eyebrow">'
        note = ('<p class="langbar">Languages: English &middot; <a href="%s">Espa&ntilde;ol</a></p>\n' % ES_URL)
        i = en.find("</h1>")
        if i > 0:
            j = en.find("\n", i)
            en = en[:j + 1] + note + en[j + 1:]
            print("EN page: Spanish link added")
    io.open(EN_PAGE, "w", encoding="utf-8", newline="\n").write(en)
    print("EN page bytes:", len(en))

    # sitemap + llms
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if os.path.isfile(SITEMAP):
        sm = io.open(SITEMAP, encoding="utf-8").read()
        if ES_URL not in sm:
            sm = sm.replace("</urlset>",
                            '  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>'
                            % (ES_URL, today))
            print("sitemap: ES size chart added")
        sm, n = re.subn(r'(<loc>https://zuoyugarment\.com/tools/denim-size-chart/</loc>\s*<lastmod>)([^<]*)(</lastmod>)',
                        lambda m: m.group(1) + today + m.group(3), sm, count=1)
        if n:
            print("sitemap: EN size chart lastmod bumped")
        io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)
        print("sitemap urls:", sm.count("<loc>"))
    if os.path.isfile(LLMS):
        t = io.open(LLMS, encoding="utf-8").read()
        if "tabla-de-tallas-vaquero" not in t:
            line = ("- [Tabla de tallas de vaqueros](%s): tabla en español con EU, US, UK y Japón, "
                    "medidas en cm y cómo medir.\n" % ES_URL)
            t = t.replace("## Español", "## Español\n" + line, 1)
            io.open(LLMS, "w", encoding="utf-8", newline="\n").write(t)
            print("llms.txt: ES size chart added")

    # verify
    out = io.open(os.path.join(ES_DIR, "index.html"), encoding="utf-8").read()
    print("\nES h1:", re.search(r"<h1>(.*?)</h1>", out).group(1))
    print("tables:", out.count('class="size-table"') + out.count("size-table"),
          "| details:", out.count("<details"))
    bad = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', out, re.S):
        try:
            json.loads(m.group(1))
        except Exception as exc:                            # noqa: BLE001
            bad.append(str(exc)[:40])
    print("JSON-LD:", bad if bad else "valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
