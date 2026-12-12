# -*- coding: utf-8 -*-
"""
1) Add the French weight page (/fr/combien-pese-un-jean/) - the French query
   "poids d'un jean femme" already appears in Search Console.
2) Cross-link the three language versions (EN / ES / FR) with hreflang + visible links,
   so the Spanish page (currently position 67) starts collecting internal links.
3) Sitemap + llms.txt updated.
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
EN_PAGE = os.path.join(ROOT, "blog", "denim-weight-guide", "index.html")
ES_PAGE = os.path.join(ROOT, "es", "cuanto-pesa-un-pantalon-vaquero", "index.html")
FR_DIR = os.path.join(ROOT, "fr", "combien-pese-un-jean")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LLMS = os.path.join(ROOT, "llms.txt")

EN_URL = "https://zuoyugarment.com/blog/denim-weight-guide/"
ES_URL = "https://zuoyugarment.com/es/cuanto-pesa-un-pantalon-vaquero/"
FR_URL = "https://zuoyugarment.com/fr/combien-pese-un-jean/"

TITLE = "Combien pèse un jean ? Guide d'une usine"
DESC = ("Combien pèse un jean selon le tissu et la taille : 580-830 g en 12-13 oz, avec "
        "tableaux en grammes et en livres, et l'effet sur le fret. Guide d'usine.")

FAQ = [
    ("Combien pèse un jean ?",
     "En denim 12-13 oz, un jean pèse entre 580 et 830 grammes selon la taille : environ "
     "580-630 g en W28 et 760-830 g en W40. Un jean en 10 oz pèse plutôt 520-580 g, et un "
     "jean 16 oz brut peut dépasser 900 g."),
    ("Combien pèse un jean en livres ?",
     "Environ 1,3 à 1,8 livre en denim 12-13 oz, selon la taille. Un jean en 16 oz peut "
     "atteindre 2 livres."),
    ("Le poids change-t-il après le lavage ?",
     "Très peu. Le vêtement lavé perd quelques grammes d'apprêt et de fibre libre, et pèse "
     "plus lourd lorsqu'il est humide. Pour le fret et les cartons, utilisez le poids sec du "
     "vêtement fini."),
    ("Combien pèse un jean homme ?",
     "La même fourchette : un W32 en 12-13 oz pèse environ 640-690 g (1,4-1,5 lb). Ce qui "
     "change le poids, c'est le tissu et la taille, pas le modèle."),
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
  .langbar{font-size:.85rem;color:#666;margin:.6rem 0 1.2rem}
  .langbar a{color:#12283f}
"""


def table(rows, headers, caption):
    body = "".join('<tr><th>%s</th><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows)
    head = "".join("<th>%s</th>" % h for h in headers)
    return ('<div class="table-scroll"><table class="wt-table"><caption>%s</caption>'
            '<tbody><tr>%s</tr>%s</tbody></table></div>' % (caption, head, body))


def build_fr(header, footer):
    faq_html = "".join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in FAQ)
    graph = [
        {"@type": "Article", "headline": TITLE, "description": DESC, "inLanguage": "fr",
         "mainEntityOfPage": FR_URL, "author": {"@type": "Person", "name": "Jon Jiang"},
         "publisher": {"@id": "https://zuoyugarment.com/#organization"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://zuoyugarment.com/"},
            {"@type": "ListItem", "position": 2, "name": "Combien pèse un jean ?", "item": FR_URL}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph},
                    ensure_ascii=False, separators=(",", ":"))
    return """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s | Zuoyu Garment</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#12283f">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="%(fr)s">
<link rel="alternate" hreflang="fr" href="%(fr)s">
<link rel="alternate" hreflang="en" href="%(en)s">
<link rel="alternate" hreflang="es" href="%(es)s">
<link rel="alternate" hreflang="x-default" href="%(en)s">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Zuoyu Garment">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(fr)s">
<meta property="og:locale" content="fr_FR">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">%(ld)s</script>
<style>
%(style)s
</style>
</head>
<body>
%(header)s
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Fil d'Ariane"><a href="/">Accueil</a><span>/</span>Guides</nav></div>
  <div class="page-head"><div class="wrap">
    <p class="eyebrow">Guide d'usine</p>
    <h1>Combien pèse un jean ?</h1>
    <p class="lede" style="max-width:70ch">Cela dépend de deux choses : le poids du tissu et la taille. En denim 12-13 oz, un jean pèse entre <strong>580 et 830 grammes</strong> (1,3-1,8 livre) selon la taille. Un jean en 10 oz pèse plutôt 520-580 g ; un jean 16 oz brut peut dépasser 900 g.</p>
    <p class="langbar">Langues : <a href="%(en)s">English</a> &middot; <a href="%(es)s">Español</a> &middot; <strong>Français</strong></p>
  </div></div>

  <section><div class="wrap">
    <h2>Poids par taille</h2>
    <p>Ce sont des poids de vêtement fini, pesé après lavage, sur notre patron de base cinq poches en denim 12-13 oz :</p>
    %(size_table)s
    <h2>Poids selon le tissu</h2>
    <p>Le tissu pèse plus lourd que la taille dans la différence finale. Le même patron dans deux tissus différents varie d'environ un tiers :</p>
    %(fabric_table)s
    <h2>Pourquoi le poids compte</h2>
    <p>En production, le poids devient une ligne de coût. Une commande de 1 500 jeans en 14 oz pèse environ 1,1 tonne avant les cartons ; la même commande en 10 oz reste sous la tonne. Cela change le nombre de cartons, le remplissage du conteneur et le fret par pièce &mdash; <a href="/tools/#carton">l'outil cartons et conteneurs</a> le transforme en un chiffre par unité.</p>
    <h2>Comment nous mesurons</h2>
    <p>Nous pesons le vêtement fini et sec, après lavage, parce que l'apprêt et l'humidité changent le résultat. Pour une fiche technique, il faut aussi fixer la tolérance : dans notre production, elle est de &plusmn;5&#37; par taille.</p>
    <p>Ceci est la version française de notre <a href="%(en)s">guide du poids du denim</a>. Pour les mesures par taille, consultez le <a href="/tools/denim-size-chart/">tableau des tailles</a> ; pour un chiffrage avec le poids de votre commande, <a href="/contact/">écrivez-nous</a>.</p>
    <div class="divider-label">Questions fréquentes</div>
    %(faq)s
  </div></section>

  <section class="cta-strip"><div class="wrap">
    <div><h2>Besoin du poids réel de votre commande ?</h2><p>Envoyez-nous la fiche technique ou un vêtement de référence : nous donnons consommation, poids et fret par pièce.</p></div>
    <a class="btn btn-ghost" href="/contact/">Demander un devis</a>
  </div></section>
</main>
%(footer)s
</body>
</html>
""" % {"title": TITLE, "desc": DESC, "en": EN_URL, "es": ES_URL, "fr": FR_URL, "ld": ld,
       "style": STYLE, "header": header, "footer": footer,
       "size_table": table(SIZES, ["Taille", "Tour de taille (cm)", "Poids du vêtement", "En livres"],
                           "Vêtement fini, denim 12-13 oz, après lavage."),
       "fabric_table": table(FABRICS, ["Tissu", "g/m²", "Poids du vêtement", "En livres"],
                             "Même patron, taille 32 pouces, selon le poids du tissu."),
       "faq": faq_html}


def add_hreflang(s, page_url, langs):
    """Insert the missing hreflang links after the canonical tag."""
    canon = '<link rel="canonical" href="%s">' % page_url
    if canon not in s:
        print("  canonical not found for", page_url)
        return s
    add = ""
    for code, url in langs:
        tag = '<link rel="alternate" hreflang="%s" href="%s">' % (code, url)
        if tag not in s:
            add += "\n" + tag
    if add:
        s = s.replace(canon, canon + add, 1)
        print("  hreflang added:", len(add.splitlines()))
    return s


def main():
    if not all(os.path.isfile(p) for p in (JEANS, EN_PAGE, ES_PAGE)):
        print("missing source page(s)")
        return 1
    jeans = io.open(JEANS, encoding="utf-8").read()
    header = re.search(r'<header class="site-head">.*?</header>', jeans, re.S).group(0)
    footer = re.search(r'<footer class="site-foot">.*?</footer>', jeans, re.S).group(0)

    # 1. French page
    os.makedirs(FR_DIR, exist_ok=True)
    fr = build_fr(header, footer)
    io.open(os.path.join(FR_DIR, "index.html"), "w", encoding="utf-8", newline="\n").write(fr)
    print("wrote FR page:", len(fr), "bytes")

    # 2. hreflang on EN and ES
    en = io.open(EN_PAGE, encoding="utf-8").read()
    en = add_hreflang(en, EN_URL, [("en", EN_URL), ("es", ES_URL), ("fr", FR_URL)])
    if 'Other languages' not in en:
        anchor = "<h2>Where to go next</h2>"
        note = ('<p class="note">Other languages: <a href="%s">Gu&iacute;a en espa&ntilde;ol</a> '
                '&middot; <a href="%s">Guide en fran&ccedil;ais</a></p>\n' % (ES_URL, FR_URL))
        en = en.replace(anchor, note + anchor, 1)
        print("  EN page: language links added")
    io.open(EN_PAGE, "w", encoding="utf-8", newline="\n").write(en)
    print("EN page bytes:", len(en))

    es = io.open(ES_PAGE, encoding="utf-8").read()
    es = add_hreflang(es, ES_URL, [("es", ES_URL), ("en", EN_URL), ("fr", FR_URL)])
    if "Idiomas" not in es:
        anchor2 = "<h2>Por qué importa el peso</h2>"
        bar = ('<p class="note">Idiomas: <a href="%s">English</a> &middot; '
               '<a href="%s">Fran&ccedil;ais</a></p>\n' % (EN_URL, FR_URL))
        es = es.replace(anchor2, bar + anchor2, 1)
        print("  ES page: language links added")
    io.open(ES_PAGE, "w", encoding="utf-8", newline="\n").write(es)
    print("ES page bytes:", len(es))

    # 3. sitemap
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if os.path.isfile(SITEMAP):
        sm = io.open(SITEMAP, encoding="utf-8").read()
        if FR_URL not in sm:
            sm = sm.replace("</urlset>",
                            '  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>'
                            % (FR_URL, today))
            print("sitemap: FR page added")
        for rel in ("/blog/denim-weight-guide/", "/es/cuanto-pesa-un-pantalon-vaquero/"):
            sm, n = re.subn(r'(<loc>https://zuoyugarment\.com%s</loc>\s*<lastmod>)([^<]*)(</lastmod>)'
                            % re.escape(rel), lambda m: m.group(1) + today + m.group(3), sm, count=1)
            if n:
                print("sitemap lastmod bumped:", rel)
        io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)
        print("sitemap urls:", sm.count("<loc>"))

    # 4. llms.txt
    if os.path.isfile(LLMS):
        t = io.open(LLMS, encoding="utf-8").read()
        if "/fr/" not in t:
            line = ("- [Combien pèse un jean ?](%s) : guide en français - poids par taille et "
                    "par tissu, en grammes et en livres.\n" % FR_URL)
            t = t.replace("## Español", "## Français\n" + line + "\n## Español", 1)
            if "/fr/" not in t:
                t = t.replace("## Products", "## Français\n" + line + "\n## Products", 1)
            io.open(LLMS, "w", encoding="utf-8", newline="\n").write(t)
            print("llms.txt: French entry added")

    # 5. verify
    fr2 = io.open(os.path.join(FR_DIR, "index.html"), encoding="utf-8").read()
    ok = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', fr2, re.S):
        try:
            json.loads(m.group(1))
            ok.append(True)
        except Exception as exc:                                # noqa: BLE001
            ok.append(str(exc)[:40])
    print("\nFR h1:", re.search(r"<h1>(.*?)</h1>", fr2).group(1))
    print("FR JSON-LD:", "valid" if all(x is True for x in ok) else ok)
    print("FR hreflang fr/en/es:", fr2.count('hreflang="fr"'), fr2.count('hreflang="en"'),
          fr2.count('hreflang="es"'))
    print("links: FR->EN", EN_URL in fr2, "| FR->ES", ES_URL in fr2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
