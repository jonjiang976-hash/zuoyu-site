# -*- coding: utf-8 -*-
"""
P0 fixes from the 18 Dec review. Decisions confirmed by the owner:
- MOQ: 150 pcs per style PER COLOUR; two colours = 300 pcs.
- Price bands INCLUDE the wash (wash development / heavy hand placement quoted separately).
- Monthly capacity: 90,000 pieces.
- Reply within 1 working day; costed quotation within 2 working days.
- Men's band starts higher than women's because of heavier denim / more wash steps.
"""
import datetime
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LOG = []


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, required=True):
    t = rd(rel)
    if old not in t:
        if required:
            LOG.append("MISSING  %-42s %s" % (rel, old[:70].replace("\n", " ")))
        return False
    wr(rel, t.replace(old, new))
    LOG.append("ok       %-42s %s" % (rel, old[:60].replace("\n", " ")))
    return True


def rep_all(pattern, old, new, label=""):
    n = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        if old in t:
            t = t.replace(old, new)
            io.open(f, "w", encoding="utf-8", newline="\n").write(t)
            n += 1
    LOG.append("ok*%-3d   ALL %s" % (n, label or old[:60]))


def resub(rel, pattern, repl, label, flags=re.S):
    t = rd(rel)
    t2, n = re.subn(pattern, repl, t, flags=flags)
    if n == 0:
        LOG.append("MISSING  %-42s regex %s" % (rel, label))
        return
    wr(rel, t2)
    LOG.append("ok x%d    %-42s %s" % (n, rel, label))


# ---------------------------------------------------------------- 1. MOQ
MOQ_RE = (r"150 pieces per style(?: per colour)?\. The per-colour minimum is quoted with the style; "
          r"adding a colour to an existing style does not reset the style minimum\."
          r"(?: The per-colour minimum is quoted with the style[;—] we (?:will not hide|do not hide) a colour minimum inside the style minimum\.|"
          r" If your range needs several colours, the per-colour minimum is quoted with the style — we will not hide a colour minimum inside the style minimum\.)?")
MOQ_NEW = ("150 pieces per style per colour. A two-colour style is therefore 150 + 150 = 300 pieces, "
           "and a three-colour style is 450. Adding a colour to an existing style means another 150 pieces "
           "in that colour — the minimum is not shared across colours.")
for rel in ("index.html", "faq/index.html"):
    resub(rel, MOQ_RE, MOQ_NEW, "MOQ answer")
# leftover duplicate sentence from the old FAQ wording
rep_all(None, " The per-colour minimum is quoted with the style — we do not hide a colour minimum inside the style minimum.", "", "MOQ leftover sentence")
rep_all(None, "Wash development is priced separately in the quotation.",
        "Wash development is priced separately in the quotation; the standard wash programme is included in the band.",
        "FAQ cost answer wash clarification")

# ---------------------------------------------------------------- 2. wash
rep_all(None, "No. The band above is the garment; wash is quoted as its own line because its cost depends on how many process steps the finish needs.",
        "Yes. Every price band is FOB Shenzhen and includes the wash: stone, enzyme, laser whiskers and ozone finish. A new wash development or heavy hand placement is quoted as its own line, because the cost depends on how many process steps it needs.",
        "wide-leg wash FAQ")
rep_all(None, "we will quote the placement work separately from the base wash.",
        "the base wash is included in the band; heavy placement work or hand distressing is quoted separately.",
        "jeans wash FAQ")
rep_all(None, "with the wash option priced separately.",
        "itemised line by line — fabric, wash, trims and FOB.",
        "home steps wash wording")

# ---------------------------------------------------------------- 3. reply time / forms
rep_all(None, "Get a written quote in one working day", "Get a reply in one working day", "form heading")
rep_all(None, "Send the style, quantity and wash. We answer with fabric and consumption, wash cost, trims and FOB shown as separate lines.",
        "Send the style, quantity and wash. We reply within one working day; a costed quotation follows within two working days, with fabric, wash, trims and FOB shown as separate lines.",
        "form lede")

# ---------------------------------------------------------------- 4. CTA + tech pack
rep_all(None, '<a class="btn btn-primary" href="/contact/">Send a tech pack</a>',
        '<a class="btn btn-primary" href="/contact/">Start a brief</a>', "hero CTA")
rep_all(None, "Send a tech pack. Get a costed quotation in 2 working days.",
        "Start a brief. Get a costed quotation in 2 working days.", "home bottom CTA")
rep_all(None, "Send a tech pack or a question", "Send a brief or a question", "contact H1")
rep_all(None, "Send a tech pack or a reference garment", "Send a brief or a reference garment", "moq CTA heading")
rep_all(None, 'Prefer email? Write to <a href="mailto:sales2zuoyu@aliyun.com">sales2zuoyu@aliyun.com</a> or WhatsApp <a href="https://wa.me/8613827005889">+86 138 2700 5889</a>.</p>',
        'Prefer email? Write to <a href="mailto:sales2zuoyu@aliyun.com">sales2zuoyu@aliyun.com</a> or WhatsApp <a href="https://wa.me/8613827005889">+86 138 2700 5889</a>. Tech pack or reference photos? Email them to the same address &mdash; PDF, Excel or images.</p>',
        "form tech-pack note")
rep("contact/index.html",
    "If your brief is incomplete, we will tell you what is missing instead of quoting a number we cannot hold.</p>",
    "If your brief is incomplete, we will tell you what is missing instead of quoting a number we cannot hold. Tech pack or reference photos? Email them to <a href=\"mailto:sales2zuoyu@aliyun.com\">sales2zuoyu@aliyun.com</a> after you submit &mdash; PDF, Excel or images all work.</p>",
    "contact tech-pack note")

# ---------------------------------------------------------------- 5. categories
rep("contact/index.html", "<option>Jacket &amp; skirt sets</option>",
    "<option>Jacket &amp; skirt sets</option>\n        <option>Denim skirts</option>\n        <option>Denim shorts</option>",
    "contact category options")
rep("contact/index.html", "<tr><th>Languages</th><td>English, Mandarin</td></tr>",
    "<tr><th>Languages</th><td>English, Mandarin (the team); guides also in Spanish, French and Dutch</td></tr>",
    "contact languages")

# ---------------------------------------------------------------- 6. capacity
rep("capabilities/index.html", '<div class="stat"><b>four sewing lines</b><span>pcs / month</span></div>',
    '<div class="stat"><b>90,000</b><span>pcs / month</span></div>', "capacity stat")
rep("capabilities/index.html", "4 sewing lines, pieces per month across jeans, jackets, skirts and dresses.",
    "4 sewing lines, 90,000 pieces per month across jeans, jackets, skirts and dresses.", "capacity row")
rep("denim-manufacturer-china/index.html", "Monthly capacity is roughly 40,000 to 60,000 pieces depending on wash intensity",
    "Monthly capacity is about 90,000 pieces depending on wash intensity", "dmc capacity")

# ---------------------------------------------------------------- 7. prototype notes
for rel in ("privacy-policy/index.html", "terms/index.html"):
    resub(rel, r'<p class="note"><strong>Prototype note:</strong>.*?</p>', "", "prototype note removed")

# ---------------------------------------------------------------- 8. counts
rep_all(None, "Twelve guides, written by the people who quote the work",
        "Fourteen guides, written by the people who quote the work", "guides count")
rep_all(None, "Twelve questions, answered with numbers instead of adjectives.",
        "Fourteen questions, answered with numbers instead of adjectives.", "FAQ count")

# ---------------------------------------------------------------- 9. category + cards
rep("denim-jackets-and-skirts/index.html", '<p class="eyebrow">Category 02</p>',
    '<p class="eyebrow">Category 02 &amp; 03</p>', "category 02/03 label")
rep("index.html", "<h3>Denim dresses</h3>", "<h3>Denim dresses &amp; skirts</h3>", "card 03 title")
rep("index.html", "<p class=\"spec\">Pinafore · overall · shirt dress<br>EU 34–46</p>",
    "<p class=\"spec\">Pinafore · shirt dress · mini to maxi skirt<br>EU 34–46</p>", "card 03 spec")
rep("index.html",
    "<p>Denim pinafore and overall dresses, shirt dresses, slip-bib and tailored styles, with wash and hardware programmes developed in-house.</p>",
    "<p>Denim pinafore and overall dresses, shirt dresses, slip-bib and tailored styles, plus mini, midi and maxi denim skirts — wash and hardware programmes developed in-house.</p>",
    "card 03 text")
rep("index.html", '<div class="card-foot"><a href="/denim-dresses/">Denim dresses</a></div>',
    '<div class="card-foot"><a href="/denim-dresses/">Denim dresses</a> &middot; <a href="/custom-long-denim-skirt/">Denim skirts</a></div>',
    "card 03 links")
rep("index.html", "custom jeans, denim jackets, denim skirts and denim dresses for brand owners",
    "custom jeans, denim jackets, denim dresses, denim skirts and denim shirts for brand owners", "hero product list")

# price/wash note after product cards
t = rd("index.html")
if "Bands overlap because the price follows" not in t:
    anchor = '<div class="card-foot"><a href="/denim-shirts/">Denim shirts</a></div>'
    i = t.find(anchor)
    j = t.find("</section>", i) if i > 0 else -1
    if j > 0:
        note = ('\n    <p class="note" style="margin-top:1.4rem">All bands are FOB Shenzhen and <strong>include the wash</strong> '
                '(stone, enzyme, laser whiskers, ozone); a new wash development or heavy hand placement is quoted as its own line. '
                'Bands overlap because the price follows fabric weight, wash steps and trims rather than the category label: '
                "men's jeans start higher than women's because they use heavier denim and more wash steps, and an eyelet jacket "
                'sits in the shirt band because the finishing work is comparable.</p>\n  ')
        t = t[:j] + note + t[j:]
        wr("index.html", t)
        LOG.append("ok       index.html price/wash note inserted")
    else:
        LOG.append("MISSING  index.html price note anchor")
else:
    LOG.append("skip     price note already present")

# ---------------------------------------------------------------- 10. cert table order (home)
t = rd("index.html")
m = re.search(r'<table class="fact-table">\s*<caption>Certification status</caption>(.*?)</table>', t, re.S)
if m:
    rows = re.findall(r"<tr>.*?</tr>", m.group(1), re.S)
    smeta = [r for r in rows if "SMETA audit (Sedex)" in r]
    rest = [r for r in rows if "SMETA audit (Sedex)" not in r]
    if smeta and rows and rows[0] is not smeta[0]:
        new_rows = smeta + rest
        new_body = "\n        " + "\n        ".join(new_rows) + "\n      "
        t = t[:m.start(1)] + new_body + t[m.end(1):]
        wr("index.html", t)
        LOG.append("ok       home cert table reordered (SMETA first)")
else:
    LOG.append("MISSING  home cert table")

# ---------------------------------------------------------------- 11. footer unify + language line
FOOT_A = "© 2026 Zuoyu Garment · Zhongshan Zuoyu Garment Co., Ltd. (中山市佐誉服饰有限公司). Registered in Zhongshan, Guangdong, China. Business registration number shared on request."
FOOT_B = "© 2026 Zuoyu Garment · Zhongshan Zuoyu Garment Co., Ltd. (中山市佐誉服饰有限公司) · Business registration number shared on request."
FOOT_N = "© 2026 Zuoyu Garment · Zhongshan Zuoyu Garment Co., Ltd. (中山市佐誉服饰有限公司) · Registered in Zhongshan, Guangdong, China · Business registration number shared on request."
LANG_BLOCK = ('<div class="wrap"><p class="note" style="margin-top:.9rem;font-size:.82rem">Prices are FOB Shenzhen and include the wash. '
              'In other languages: <a href="/es/cuanto-pesa-un-pantalon-vaquero/">Espa&ntilde;ol &mdash; peso del denim</a> &middot; '
              '<a href="/es/tabla-de-tallas-vaquero/">Espa&ntilde;ol &mdash; tabla de tallas</a> &middot; '
              '<a href="/fr/combien-pese-un-jean/">Fran&ccedil;ais &mdash; poids du jean</a> &middot; '
              '<a href="/nl/hoe-zwaar-is-een-spijkerbroek/">Nederlands &mdash; gewicht</a></p></div>\n')
n_a = n_b = n_l = 0
for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    t = io.open(f, encoding="utf-8", errors="ignore").read()
    o = t
    if FOOT_A in t:
        t = t.replace(FOOT_A, FOOT_N)
        n_a += 1
    if FOOT_B in t:
        t = t.replace(FOOT_B, FOOT_N)
        n_b += 1
    if "In other languages:" not in t and "</footer>" in t:
        t = t.replace("</footer>", LANG_BLOCK + "</footer>", 1)
        n_l += 1
    if t != o:
        io.open(f, "w", encoding="utf-8", newline="\n").write(t)
LOG.append("ok*      footers: old-A %d, old-B %d, language line added %d" % (n_a, n_b, n_l))

# ---------------------------------------------------------------- 12. sitemap lastmod
today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
sm = rd("sitemap.xml")
sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + today + m.group(2), sm)
wr("sitemap.xml", sm)
LOG.append("ok       sitemap lastmod entries -> %s (%d)" % (today, k))

# ---------------------------------------------------------------- report
miss = [l for l in LOG if l.startswith("MISSING")]
print("\n".join(LOG))
print("\n=== MISSING: %d ===" % len(miss))
# sanity checks
home = rd("index.html")
faq = rd("faq/index.html")
print("home MOQ text:", "two-colour style" in home, "| old MOQ left:", "per-colour minimum is quoted" in home)
print("faq MOQ text:", "two-colour style" in faq, "| old MOQ left:", "per-colour minimum is quoted" in faq)
print("wash-wrong left (any file):", any("wash is quoted as its own line" in io.open(f, encoding="utf-8", errors="ignore").read()
                                          for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)))
print("prototype left:", any("Prototype note" in io.open(f, encoding="utf-8", errors="ignore").read()
                             for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)))
print("capacity:", "90,000" in rd("capabilities/index.html"), "| 40,000 left:", "40,000" in rd("denim-manufacturer-china/index.html"))
print("twelve left:", any("Twelve guides" in io.open(f, encoding="utf-8", errors="ignore").read()
                          for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)))
