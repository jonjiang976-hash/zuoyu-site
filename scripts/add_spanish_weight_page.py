# -*- coding: utf-8 -*-
"""
1) Add a Spanish page for the query Google is already showing us:
   "cuanto pesa un pantalon vaquero" - 9 impressions in three days at position 67.
2) Add the two missing questions to the English weight article:
   men's jeans weight and trousers weight.
3) Cross-link the two languages with hreflang, and add the Spanish URL to sitemap + llms.txt.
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
WEIGHT = os.path.join(ROOT, "blog", "denim-weight-guide", "index.html")
ES_DIR = os.path.join(ROOT, "es", "cuanto-pesa-un-pantalon-vaquero")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LLMS = os.path.join(ROOT, "llms.txt")

ES_URL = "https://zuoyugarment.com/es/cuanto-pesa-un-pantalon-vaquero/"
EN_URL = "https://zuoyugarment.com/blog/denim-weight-guide/"

TITLE = "¿Cuánto pesa un pantalón vaquero? Guía de una fábrica"
DESC = ("Cuánto pesa un pantalón vaquero según el tejido y la talla: 580-830 g en 12-13 oz, "
        "con tablas en gramos y libras y el efecto en el flete. Guía de fábrica.")

FAQ = [
    ("¿Cuánto pesa un pantalón vaquero?",
     "En denim de 12-13 oz, un pantalón vaquero pesa entre 580 y 830 gramos según la talla: "
     "unos 580-630 g en la W28 y 760-830 g en la W40. Un vaquero de 10 oz ronda los 520-580 g, "
     "y uno de 16 oz crudo puede superar los 900 g."),
    ("¿Cuánto pesa un pantalón vaquero en libras?",
     "Aproximadamente 1,3-1,8 libras en denim de 12-13 oz, según la talla. Un vaquero de 16 oz "
     "puede llegar a 2 libras."),
    ("¿Cambia el peso después del lavado?",
     "Muy poco. La prenda lavada pierde unos gramos de apresto y fibra suelta, y pesa más "
     "mientras está húmeda. Para calcular flete y cajas conviene usar el peso seco de la prenda "
     "terminada."),
    ("¿Cuánto pesa un vaquero de hombre?",
     "El mismo rango: un W32 en 12-13 oz pesa unos 640-690 g (1,4-1,5 lb). Lo que cambia el peso "
     "es el tejido y la talla, no el modelo."),
]

SIZES = [
    ("W28", "71-73", "580-630 g", "1,3-1,4 lb"),
    ("W30", "76-78", "610-660 g", "1,35-1,45 lb"),
    ("W32", "81-83", "640-690 g", "1,4-1,5 lb"),
    ("W34", "86-88", "670-720 g", "1,5-1,6 lb"),
    ("W36", "91-93", "700-760 g", "1,55-1,65 lb"),
    ("W38", "96-98", "730-790 g", "1,6-1,75 lb"),
    ("W40", "101-103", "760-830 g", "1,7-1,8 lb"),
]
FABRICS = [
    ("8 oz", "271", "420-470 g", "0,9-1,0 lb"),
    ("10 oz", "339", "520-580 g", "1,15-1,3 lb"),
    ("12 oz", "407", "620-680 g", "1,35-1,5 lb"),
    ("14 oz", "475", "720-790 g", "1,6-1,75 lb"),
    ("16 oz", "543", "820-900 g", "1,8-2,0 lb"),
]

STYLE = """  .wt-table{width:auto;max-width:100%;border-collapse:collapse;margin:1rem 0 1.6rem}
  .wt-table caption{caption-side:top;text-align:left;font-size:.82rem;color:#666;padding:.2rem 0 .55rem}
  .wt-table th,.wt-table td{padding:.42rem .7rem;border-bottom:1px solid #e3e3dd;text-align:left;white-space:nowrap;font-size:.9rem;font-variant-numeric:tabular-nums}
  .wt-table tbody th{font-weight:600}
  .table-scroll{overflow-x:auto}
"""


def table(rows, headers, caption):
    body = "".join(
        '<tr><th>%s</th><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows)
    head = "".join("<th>%s</th>" % h for h in headers)
    return ('<div class="table-scroll"><table class="wt-table">'
            '<caption>%s</caption><tbody><tr>%s</tr>%s</tbody></table></div>'
            % (caption, head, body))


def build_page(header, footer):
    faq_html = "".join(
        '<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in FAQ)
    faq_json = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    graph = [
        {"@type": "Article", "headline": TITLE, "description": DESC,
         "inLanguage": "es", "mainEntityOfPage": ES_URL,
         "author": {"@type": "Person", "name": "Jon Jiang"},
         "publisher": {"@id": "https://zuoyugarment.com/#organization"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://zuoyugarment.com/"},
            {"@type": "ListItem", "position": 2, "name": "¿Cuánto pesa un pantalón vaquero?", "item": ES_URL}]},
        faq_json,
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
<meta property="og:type" content="article">
<meta property="og:site_name" content="Zuoyu Garment">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(es)s">
<meta property="og:locale" content="es_ES">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">%(ld)s</script>
<style>
%(style)s
</style>
</head>
<body>
%(header)s
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Migas de pan"><a href="/">Inicio</a><span>/</span>Guías</nav></div>
  <div class="page-head"><div class="wrap">
    <p class="eyebrow">Guía de fábrica</p>
    <h1>¿Cuánto pesa un pantalón vaquero?</h1>
    <p class="lede" style="max-width:70ch">Depende de dos cosas: el peso del tejido y la talla. En denim de 12-13 oz, un pantalón vaquero pesa entre <strong>580 y 830 gramos</strong> (1,3-1,8 libras) según la talla. Un vaquero de 10 oz ronda los 520-580 g; uno de 16 oz crudo puede pasar de 900 g.</p>
  </div></div>

  <section><div class="wrap">
    <h2>Peso por talla</h2>
    <p>Las cifras son de prenda terminada, pesada después del lavado, en nuestro patrón base de cinco bolsillos con denim de 12-13 oz:</p>
    %(size_table)s
    <h2>Peso según el tejido</h2>
    <p>El tejido pesa más que la talla en la diferencia final. El mismo corte en dos tejidos distintos cambia aproximadamente un tercio:</p>
    %(fabric_table)s
    <h2>Por qué importa el peso</h2>
    <p>En producción el peso se convierte en una línea de coste. Un pedido de 1.500 pantalones en 14 oz pesa alrededor de 1,1 toneladas antes de las cajas; el mismo pedido en 10 oz no llega a una tonelada. Eso mueve el número de cajas, el llenado del contenedor y el flete por pieza &mdash; la <a href="/tools/#carton">herramienta de cajas y contenedores</a> lo convierte en un número por unidad.</p>
    <h2>Cómo lo medimos</h2>
    <p>Pesamos la prenda terminada y seca, después del lavado, porque el apresto y la humedad cambian el resultado. Para una ficha técnica conviene fijar también la tolerancia: en nuestra producción es de &plusmn;5&#37; por talla.</p>
    <p>Esta es la versión en español de nuestra <a href="%(en)s">guía de peso del denim</a>. Para las medidas por talla, consulta la <a href="/tools/denim-size-chart/">tabla de tallas</a>; para una cotización con el peso de tu pedido, <a href="/contact/">escríbenos</a>.</p>
    <div class="divider-label">Preguntas frecuentes</div>
    %(faq)s
  </div></section>

  <section class="cta-strip"><div class="wrap">
    <div><h2>¿Necesitas el peso real de tu pedido?</h2><p>Envíanos la ficha técnica o una prenda de referencia y te damos consumo, peso y flete por pieza.</p></div>
    <a class="btn btn-ghost" href="/contact/">Pedir cotización</a>
  </div></section>
</main>
%(footer)s
</body>
</html>
""" % {"title": TITLE, "desc": DESC, "es": ES_URL, "en": EN_URL, "ld": ld,
       "style": STYLE, "header": header, "footer": footer,
       "size_table": table(SIZES, ["Talla", "Cintura (cm)", "Peso de la prenda", "En libras"],
                           "Prenda terminada, denim 12-13 oz, después del lavado."),
       "fabric_table": table(FABRICS, ["Tejido", "g/m²", "Peso de la prenda", "En libras"],
                             "Mismo patrón, cintura 32 pulgadas, por peso de tejido."),
       "faq": faq_html}


def main():
    if not os.path.isfile(JEANS) or not os.path.isfile(WEIGHT):
        print("missing source pages")
        return 1
    jeans = io.open(JEANS, encoding="utf-8").read()
    header = re.search(r'<header class="site-head">.*?</header>', jeans, re.S).group(0)
    footer = re.search(r'<footer class="site-foot">.*?</footer>', jeans, re.S).group(0)

    os.makedirs(ES_DIR, exist_ok=True)
    page = build_page(header, footer)
    io.open(os.path.join(ES_DIR, "index.html"), "w", encoding="utf-8", newline="\n").write(page)
    print("wrote es page:", len(page), "bytes")

    # ---------- English page: hreflang + Spanish link + 2 new FAQs ----------
    s = io.open(WEIGHT, encoding="utf-8").read()
    if 'hreflang="es"' not in s:
        s = s.replace('<link rel="canonical" href="https://zuoyugarment.com/blog/denim-weight-guide/">',
                      '<link rel="canonical" href="https://zuoyugarment.com/blog/denim-weight-guide/">\n'
                      '<link rel="alternate" hreflang="es" href="%s">\n'
                      '<link rel="alternate" hreflang="x-default" href="%s">' % (ES_URL, EN_URL), 1)
        print("en page: hreflang added")

    if ES_URL not in s:
        anchor = "<h2>Where to go next</h2>"
        note = ('<p class="note"><a href="%s">&iquest;Cu&aacute;nto pesa un pantal&oacute;n vaquero? '
                'Esta gu&iacute;a en espa&ntilde;ol</a></p>\n' % ES_URL)
        s = s.replace(anchor, note + anchor, 1)
        print("en page: Spanish link added")

    new_faq = [
        ("How much do men's jeans weigh?",
         "A men's pair in 12-13 oz denim weighs about 580-830 g depending on waist size: 640-690 g "
         "at W32 and 760-830 g at W40."),
        ("How much does a pair of trousers weigh?",
         "In denim, the same range as jeans: 520-580 g in 10 oz and 720-790 g in 14 oz at a "
         "32-inch waist. In lighter trouser cloth the weight follows the fabric, not the style."),
    ]
    for q, a in new_faq:
        if q not in s:
            pos = s.rfind("</details>")
            if pos > 0:
                insert = pos + len("</details>")
                s = s[:insert] + '\n        <details><summary>%s</summary><p>%s</p></details>' % (q, a) + s[insert:]
                print("en page: visible FAQ added -", q)

    # schema sync
    scripts = list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S))
    for m in scripts:
        if "FAQPage" not in m.group(2):
            continue
        data = json.loads(m.group(2))
        faq = None

        def walk(o):
            nonlocal faq
            if isinstance(o, dict):
                if o.get("@type") == "FAQPage":
                    faq = o
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        walk(data)
        if faq:
            names = {x.get("name") for x in faq.get("mainEntity", [])}
            added = 0
            for q, a in new_faq:
                if q in names:
                    continue
                faq.setdefault("mainEntity", []).append(
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": a}})
                added += 1
            s = s[:m.start(2)] + json.dumps(data, ensure_ascii=False, indent=2) + s[m.end(2):]
            print("en page: schema FAQ added:", added)
        break

    io.open(WEIGHT, "w", encoding="utf-8", newline="\n").write(s)
    print("en page bytes:", len(s))

    # ---------- sitemap ----------
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if os.path.isfile(SITEMAP):
        sm = io.open(SITEMAP, encoding="utf-8").read()
        if ES_URL not in sm:
            sm = sm.replace("</urlset>",
                            '  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>'
                            % (ES_URL, today))
            print("sitemap: es page added")
        sm, n = re.subn(r'(<loc>https://zuoyugarment\.com/blog/denim-weight-guide/</loc>\s*<lastmod>)([^<]*)(</lastmod>)',
                        lambda m: m.group(1) + today + m.group(3), sm, count=1)
        if n:
            print("sitemap: weight guide lastmod bumped")
        io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)
        print("sitemap urls:", sm.count("<loc>"))

    # ---------- llms.txt ----------
    if os.path.isfile(LLMS):
        t = io.open(LLMS, encoding="utf-8").read()
        if "/es/" not in t:
            line = ("- [¿Cuánto pesa un pantalón vaquero?](%s): guía en español - peso por talla y "
                    "por tejido, en gramos y libras.\n" % ES_URL)
            t = t.replace("## Products", "## Español\n" + line + "\n## Products", 1)
            io.open(LLMS, "w", encoding="utf-8", newline="\n").write(t)
            print("llms.txt: Spanish entry added")

    # ---------- verify ----------
    es = io.open(os.path.join(ES_DIR, "index.html"), encoding="utf-8").read()
    print("\nes page h1:", re.search(r"<h1>(.*?)</h1>", es).group(1))
    bad = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', es, re.S):
        try:
            json.loads(m.group(1))
        except Exception as exc:                                # noqa: BLE001
            bad.append(str(exc)[:40])
    print("es JSON-LD:", bad if bad else "valid")
    w = io.open(WEIGHT, encoding="utf-8").read()
    print("en page: hreflang", 'hreflang="es"' in w, "| es link", ES_URL in w,
          "| visible FAQ", w.count("<details"), "| schema FAQs",
          len(re.findall(r'"@type":"Question"', w.replace(" ", ""))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
