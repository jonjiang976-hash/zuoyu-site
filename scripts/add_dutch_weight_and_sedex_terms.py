# -*- coding: utf-8 -*-
"""
Two jobs in one patch:
A) Dutch weight page /nl/hoe-zwaar-is-een-spijkerbroek/ - the Dutch query
   "hoe zwaar is een spijkerbroek" appeared in Search Console (position 74).
   Adds nl to the hreflang cluster and the visible language bars of en/es/fr.
B) Optimise the Sedex article for the new query "china sedex audit":
   title, H1, meta description, opening answer, and two extra FAQs (visible + schema).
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
FR_PAGE = os.path.join(ROOT, "fr", "combien-pese-un-jean", "index.html")
SEDEX = os.path.join(ROOT, "blog", "sedex-audited-factory-china-verify", "index.html")
NL_DIR = os.path.join(ROOT, "nl", "hoe-zwaar-is-een-spijkerbroek")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LLMS = os.path.join(ROOT, "llms.txt")

EN_URL = "https://zuoyugarment.com/blog/denim-weight-guide/"
ES_URL = "https://zuoyugarment.com/es/cuanto-pesa-un-pantalon-vaquero/"
FR_URL = "https://zuoyugarment.com/fr/combien-pese-un-jean/"
NL_URL = "https://zuoyugarment.com/nl/hoe-zwaar-is-een-spijkerbroek/"

TITLE = "Hoe zwaar is een spijkerbroek? Gids van een fabriek"
DESC = ("Hoe zwaar is een spijkerbroek? 580-830 g in 12-13 oz, afhankelijk van maat en stof. "
        "Tabellen in gram en pond, plus het effect op vracht. Gids van een fabriek.")

FAQ = [
    ("Hoe zwaar is een spijkerbroek?",
     "In 12-13 oz denim weegt een spijkerbroek tussen 580 en 830 gram, afhankelijk van de maat: "
     "ongeveer 580-630 g in W28 en 760-830 g in W40. Een broek in 10 oz weegt eerder 520-580 g; "
     "een 16 oz raw broek kan boven 900 g komen."),
    ("Hoeveel pond weegt een spijkerbroek?",
     "Ongeveer 1,3 tot 1,8 pond in 12-13 oz denim, afhankelijk van de maat. Een broek in 16 oz "
     "kan 2 pond halen."),
    ("Verandert het gewicht na het wassen?",
     "Weinig. Een gewassen kledingstuk verliest enkele grammen finishing en losse vezel, en is "
     "zwaarder als het nat is. Gebruik voor vracht en dozen het droge gewicht van het afgewerkte "
     "kledingstuk."),
    ("Hoe zwaar is een herenspijkerbroek?",
     "Dezelfde band: een W32 in 12-13 oz weegt ongeveer 640-690 g (1,4-1,5 pond). Wat het gewicht "
     "verandert, is de stof en de maat, niet het model."),
]

SIZES = [("W28", "71-73", "580-630 g", "1,3-1,4 lb"), ("W30", "76-78", "610-660 g", "1,35-1,45 lb"),
         ("W32", "81-83", "640-690 g", "1,4-1,5 lb"), ("W34", "86-88", "670-720 g", "1,5-1,6 lb"),
         ("W36", "91-93", "700-760 g", "1,55-1,65 lb"), ("W38", "96-98", "730-790 g", "1,6-1,75 lb"),
         ("W40", "101-103", "760-830 g", "1,7-1,8 lb")]
FABRICS = [("8 oz", "271", "420-470 g", "0,9-1,0 lb"), ("10 oz", "339", "520-580 g", "1,15-1,3 lb"),
           ("12 oz", "407", "620-680 g", "1,35-1,5 lb"), ("14 oz", "475", "720-790 g", "1,6-1,75 lb"),
           ("16 oz", "543", "820-900 g", "1,8-2,0 lb")]

STYLE = """  .wt-table{width:auto;max-width:100%;border-collapse:collapse;margin:1rem 0 1.6rem}
  .wt-table caption{caption-side:top;text-align:left;font-size:.82rem;color:#666;padding:.2rem 0 .55rem}
  .wt-table th,.wt-table td{padding:.42rem .7rem;border-bottom:1px solid #e3e3dd;text-align:left;white-space:nowrap;font-size:.9rem;font-variant-numeric:tabular-nums}
  .wt-table tbody th{font-weight:600}
  .table-scroll{overflow-x:auto}
  .langbar{font-size:.85rem;color:#666;margin:.6rem 0 1.2rem}
  .langbar a{color:#12283f}
"""

SEDEX_FAQ = [
    ("How do I check a China Sedex audit?",
     "Ask the factory for three references: the company reference (ZC), the site reference (ZS) and "
     "the audit reference (ZAA) printed on the SMETA report. Then ask them to share the site record "
     "with your own Sedex account and open the audit and CAPR there. A PDF or a logo is not enough, "
     "and a ZAA number alone does not prove you can access the record."),
    ("What is the difference between a Sedex audit and a SMETA audit?",
     "Sedex is the platform that holds the record; SMETA is the audit methodology, carried out by an "
     "affiliate audit company in a 2-pillar or 4-pillar scope. So there is no 'Sedex certificate': "
     "the audit is a SMETA audit, and what you open on Sedex is the site record and its CAPR."),
]


def table(rows, headers, caption):
    body = "".join("<tr><th>%s</th><td>%s</td><td>%s</td><td>%s</td></tr>" % r for r in rows)
    head = "".join("<th>%s</th>" % h for h in headers)
    return ('<div class="table-scroll"><table class="wt-table"><caption>%s</caption>'
            '<tbody><tr>%s</tr>%s</tbody></table></div>' % (caption, head, body))


def build_nl(header, footer):
    faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in FAQ)
    graph = [
        {"@type": "Article", "headline": TITLE, "description": DESC, "inLanguage": "nl",
         "mainEntityOfPage": NL_URL, "author": {"@type": "Person", "name": "Jon Jiang"},
         "publisher": {"@id": "https://zuoyugarment.com/#organization"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://zuoyugarment.com/"},
            {"@type": "ListItem", "position": 2, "name": "Hoe zwaar is een spijkerbroek?", "item": NL_URL}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False,
                    separators=(",", ":"))
    return """<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s | Zuoyu Garment</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#12283f">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="%(nl)s">
<link rel="alternate" hreflang="nl" href="%(nl)s">
<link rel="alternate" hreflang="en" href="%(en)s">
<link rel="alternate" hreflang="es" href="%(es)s">
<link rel="alternate" hreflang="fr" href="%(fr)s">
<link rel="alternate" hreflang="x-default" href="%(en)s">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Zuoyu Garment">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(nl)s">
<meta property="og:locale" content="nl_NL">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">%(ld)s</script>
<style>
%(style)s
</style>
</head>
<body>
%(header)s
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Kruimelpad"><a href="/">Home</a><span>/</span>Gidsen</nav></div>
  <div class="page-head"><div class="wrap">
    <p class="eyebrow">Fabrieksgids</p>
    <h1>Hoe zwaar is een spijkerbroek?</h1>
    <p class="lede" style="max-width:70ch">Dat hangt van twee dingen af: het gewicht van de stof en de maat. In 12-13 oz denim weegt een spijkerbroek tussen <strong>580 en 830 gram</strong> (1,3-1,8 pond), afhankelijk van de maat. Een broek in 10 oz weegt eerder 520-580 g; een 16 oz raw broek kan boven 900 g komen.</p>
    <p class="langbar">Talen: <a href="%(en)s">English</a> &middot; <a href="%(es)s">Espa&ntilde;ol</a> &middot; <a href="%(fr)s">Fran&ccedil;ais</a> &middot; <strong>Nederlands</strong></p>
  </div></div>

  <section><div class="wrap">
    <h2>Gewicht per maat</h2>
    <p>Dit zijn gewichten van het afgewerkte kledingstuk, gewogen na het wassen, op ons basispatroon met vijf zakken in 12-13 oz denim:</p>
    %(size_table)s
    <h2>Gewicht per stof</h2>
    <p>De stof weegt zwaarder dan de maat in het eindverschil. Hetzelfde patroon in twee verschillende stoffen scheelt ongeveer een derde:</p>
    %(fabric_table)s
    <h2>Waarom het gewicht telt</h2>
    <p>In productie wordt gewicht een kostprijsregel. Een order van 1.500 broeken in 14 oz weegt ongeveer 1,1 ton v&oacute;&oacute;r de dozen; dezelfde order in 10 oz blijft onder een ton. Dat verandert het aantal dozen, de containerbelading en de vracht per stuk &mdash; de <a href="/tools/#carton">tool voor dozen en containers</a> zet het om in een getal per stuk.</p>
    <h2>Hoe wij meten</h2>
    <p>Wij wegen het afgewerkte kledingstuk droog, na het wassen, omdat finishing en vocht het resultaat veranderen. Voor een tech pack leggen we ook de tolerantie vast: in onze productie is die &plusmn;5&#37; per maat.</p>
    <p>Dit is de Nederlandse versie van onze <a href="%(en)s">gids over het gewicht van denim</a>. Voor de maten per maat, bekijk de <a href="/tools/denim-size-chart/">maattabel</a>; voor een offerte met het gewicht van je order, <a href="/contact/">schrijf ons</a>.</p>
    <div class="divider-label">Veelgestelde vragen</div>
    %(faq)s
  </div></section>

  <section class="cta-strip"><div class="wrap">
    <div><h2>Heb je het echte gewicht van je order nodig?</h2><p>Stuur ons de tech pack of een referentiekledingstuk: we geven verbruik, gewicht en vracht per stuk.</p></div>
    <a class="btn btn-ghost" href="/contact/">Vraag een offerte</a>
  </div></section>
</main>
%(footer)s
</body>
</html>
""" % {"title": TITLE, "desc": DESC, "nl": NL_URL, "en": EN_URL, "es": ES_URL, "fr": FR_URL,
       "ld": ld, "style": STYLE, "header": header, "footer": footer,
       "size_table": table(SIZES, ["Maat", "Taille (cm)", "Gewicht van de broek", "In pond"],
                           "Afgewerkt kledingstuk, 12-13 oz denim, na het wassen."),
       "fabric_table": table(FABRICS, ["Stof", "g/m²", "Gewicht van de broek", "In pond"],
                             "Zelfde patroon, maat 32 inch, per stofgewicht."),
       "faq": faq_html}


def add_hreflang(s, page_url, code, url):
    canon = '<link rel="canonical" href="%s">' % page_url
    tag = '<link rel="alternate" hreflang="%s" href="%s">' % (code, url)
    if tag in s or canon not in s:
        return s
    return s.replace(canon, canon + "\n" + tag, 1)


def patch_langbars(en, es, fr):
    # EN note: add Nederlands
    if "Nederlands" not in en and "Other languages" in en:
        en = en.replace('Guide en fran&ccedil;ais</a></p>',
                        'Guide en fran&ccedil;ais</a> &middot; <a href="%s">Nederlands</a></p>' % NL_URL, 1)
    if "Nederlands" not in es and "Idiomas" in es:
        es = es.replace('Fran&ccedil;ais</a></p>',
                        'Fran&ccedil;ais</a> &middot; <a href="%s">Nederlands</a></p>' % NL_URL, 1)
    if "Nederlands" not in fr and "Langues" in fr:
        fr = re.sub(r"&middot; <strong>Fran[^<]*</strong>",
                    '&middot; <a href="%s">Nederlands</a> &middot; <strong>Fran&ccedil;ais</strong>' % NL_URL,
                    fr, count=1)
    return en, es, fr


def patch_sedex(s):
    old_title = "<title>Verify a Sedex-Audited Factory in China | Zuoyu Garment</title>"
    new_title = "<title>China Sedex Audit: How to Verify a Factory | Zuoyu Garment</title>"
    if old_title in s:
        s = s.replace(old_title, new_title, 1)
        print("  sedex: title updated")
    old_desc = ("How to verify a sedex audited clothing factory in china: what SMETA covers, what the "
                "site reference proves, and five steps that separate a real audit from a logo.")
    new_desc = ("A China Sedex audit is checked in your own account, not on a logo: the ZC, ZS and "
                "ZAA references to ask for, the CAPR, and five red flags to test.")
    if old_desc in s:
        s = s.replace(old_desc, new_desc)
        print("  sedex: meta description updated")
    if "<h1>Verify a Sedex-Audited Factory in China</h1>" in s:
        s = s.replace("<h1>Verify a Sedex-Audited Factory in China</h1>",
                      "<h1>China Sedex audit: how to verify a factory</h1>", 1)
        s = s.replace("Verify a Sedex-Audited Factory in China</nav>", "China Sedex audit</nav>", 1)
        print("  sedex: H1 updated")
    if "A Sedex claim is verifiable in five steps" in s:
        s = s.replace("A Sedex claim is verifiable in five steps",
                      "A China Sedex audit is verifiable in five steps", 1)
        print("  sedex: opening answer updated")

    # visible FAQs
    for q, a in SEDEX_FAQ:
        if q in s:
            continue
        anchor = '<div class="divider-label">Buyer questions</div>'
        idx = s.find(anchor)
        if idx > 0:
            pos = s.find("</details>", idx)
            if pos > 0:
                insert = pos + len("</details>")
                s = s[:insert] + '\n        <details><summary>%s</summary><p>%s</p></details>' % (q, a) + s[insert:]
                print("  sedex: visible FAQ added -", q)

    # schema
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S):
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
            for q, a in SEDEX_FAQ:
                if q in names:
                    continue
                faq.setdefault("mainEntity", []).append(
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
                added += 1
            s = s[:m.start(2)] + json.dumps(data, ensure_ascii=False, indent=2) + s[m.end(2):]
            print("  sedex: schema FAQ added:", added)
        break
    return s


def main():
    for p in (JEANS, EN_PAGE, ES_PAGE, FR_PAGE, SEDEX):
        if not os.path.isfile(p):
            print("missing:", p)
            return 1
    jeans = io.open(JEANS, encoding="utf-8").read()
    header = re.search(r'<header class="site-head">.*?</header>', jeans, re.S).group(0)
    footer = re.search(r'<footer class="site-foot">.*?</footer>', jeans, re.S).group(0)

    os.makedirs(NL_DIR, exist_ok=True)
    nl = build_nl(header, footer)
    io.open(os.path.join(NL_DIR, "index.html"), "w", encoding="utf-8", newline="\n").write(nl)
    print("wrote NL page:", len(nl), "bytes")

    en = io.open(EN_PAGE, encoding="utf-8").read()
    es = io.open(ES_PAGE, encoding="utf-8").read()
    fr = io.open(FR_PAGE, encoding="utf-8").read()
    en = add_hreflang(en, EN_URL, "nl", NL_URL)
    es = add_hreflang(es, ES_URL, "nl", NL_URL)
    fr = add_hreflang(fr, FR_URL, "nl", NL_URL)
    en, es, fr = patch_langbars(en, es, fr)
    io.open(EN_PAGE, "w", encoding="utf-8", newline="\n").write(en)
    io.open(ES_PAGE, "w", encoding="utf-8", newline="\n").write(es)
    io.open(FR_PAGE, "w", encoding="utf-8", newline="\n").write(fr)
    print("language pages updated:", "nl" in en and "Nederlands" in en, "nl" in es and "Nederlands" in es,
          "nl" in fr and "Nederlands" in fr)

    sed = io.open(SEDEX, encoding="utf-8").read()
    sed = patch_sedex(sed)
    io.open(SEDEX, "w", encoding="utf-8", newline="\n").write(sed)
    print("sedex page bytes:", len(sed))

    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if os.path.isfile(SITEMAP):
        sm = io.open(SITEMAP, encoding="utf-8").read()
        if NL_URL not in sm:
            sm = sm.replace("</urlset>",
                            '  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>'
                            % (NL_URL, today))
            print("sitemap: NL page added")
        for rel in ("/blog/denim-weight-guide/", "/es/cuanto-pesa-un-pantalon-vaquero/",
                    "/fr/combien-pese-un-jean/", "/blog/sedex-audited-factory-china-verify/",
                    "/factory-certifications/"):
            sm, n = re.subn(r'(<loc>https://zuoyugarment\.com%s</loc>\s*<lastmod>)([^<]*)(</lastmod>)'
                            % re.escape(rel), lambda m: m.group(1) + today + m.group(3), sm, count=1)
            if n:
                print("sitemap lastmod bumped:", rel)
        io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)
        print("sitemap urls:", sm.count("<loc>"))

    if os.path.isfile(LLMS):
        t = io.open(LLMS, encoding="utf-8").read()
        if "/nl/" not in t:
            line = ("- [Hoe zwaar is een spijkerbroek?](%s): Nederlandse gids - gewicht per maat en "
                    "per stof, in gram en pond.\n" % NL_URL)
            if "## Français" in t:
                t = t.replace("## Français", "## Nederlands\n" + line + "\n## Français", 1)
            else:
                t = t.replace("## Products", "## Nederlands\n" + line + "\n## Products", 1)
            io.open(LLMS, "w", encoding="utf-8", newline="\n").write(t)
            print("llms.txt: NL entry added")

    # verify
    nl2 = io.open(os.path.join(NL_DIR, "index.html"), encoding="utf-8").read()
    print("\nNL h1:", re.search(r"<h1>(.*?)</h1>", nl2).group(1))
    bad = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', nl2, re.S):
        try:
            json.loads(m.group(1))
        except Exception as exc:                            # noqa: BLE001
            bad.append(str(exc)[:40])
    print("NL JSON-LD:", bad if bad else "valid", "| hreflang:", nl2.count('hreflang="nl"'),
          nl2.count('hreflang="en"'), nl2.count('hreflang="es"'), nl2.count('hreflang="fr"'))
    s2 = io.open(SEDEX, encoding="utf-8").read()
    print("sedex: h1 =", re.search(r"<h1>(.*?)</h1>", s2).group(1))
    print("sedex: China Sedex audit mentions =", s2.count("China Sedex audit"),
          "| details =", s2.count("<details"))
    bad2 = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s2, re.S):
        try:
            json.loads(m.group(1))
        except Exception as exc:                            # noqa: BLE001
            bad2.append(str(exc)[:40])
    print("sedex JSON-LD:", bad2 if bad2 else "valid",
          "| schema questions:", len(re.findall(r'"@type": "Question"', s2)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
