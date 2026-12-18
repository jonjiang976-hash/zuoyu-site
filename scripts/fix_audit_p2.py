# -*- coding: utf-8 -*-
"""
P2: second review round + confirmed price bands.
- Price bands: shirts 14.80-18.80; standard jackets 16.57-22.70; eyelet jacket stays 17.65-23.53.
- MOQ wording leftovers -> per style per colour.
- Wash wording everywhere -> standard wash included in band, shown as its own line, new wash/heavy work separate.
- Capacity: around 90,000, wash-dependent.
- GRS/BSCI FAQ opening fixed.
- Home: 14 guide cards (2 added), 13.99 -> 13.97, scenario wording.
- Jeans: sampling note.
- Mobile: hamburger nav (replaces the clipped horizontal scroll), smaller header; French tables readable on phones.
"""
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
CSS = os.path.join(ROOT, "assets", "style.css")
LOG = []


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label="", required=True):
    t = rd(rel)
    if old not in t:
        if required:
            LOG.append("MISSING %-40s %s" % (rel, (label or old)[:70].replace("\n", " ")))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok      %-40s %s" % (rel, (label or old)[:60]))
    return 1


def rep_all(old, new, label="", regex=False):
    n = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        if regex:
            t2, k = re.subn(old, new, t)
        else:
            k = t.count(old)
            t2 = t.replace(old, new)
        if k:
            io.open(f, "w", encoding="utf-8", newline="\n").write(t2)
            n += k
    LOG.append("ok*%-3d  ALL %s" % (n, label or old[:60]))
    return n


# ============================================================ 1. prices
# jackets 16.57-18.67 -> 16.57-22.70 (only this band uses 18.67)
rep_all("18.67", "22.7", "jacket band 18.67 -> 22.7")
# shirts: specific files / blocks
for rel in ("denim-shirts/index.html", "blog/first-denim-collection-capsule/index.html"):
    t = rd(rel)
    t = t.replace("17.65", "14.80").replace("23.53", "18.80")
    wr(rel, t)
    LOG.append("ok      %-40s shirt band -> 14.8-18.8" % rel)
t = rd("blog/low-moq-denim-manufacturing-150-pieces/index.html")
if "shirts USD 17.65–23.53" in t:
    t = t.replace("shirts USD 17.65–23.53", "shirts USD 14.80–18.80")
    wr("blog/low-moq-denim-manufacturing-150-pieces/index.html", t)
    LOG.append("ok      low-moq blog shirt band")
# home: only the shirt card block
t = rd("index.html")
arts = list(re.finditer(r'<article class="card">.*?</article>', t, re.S))
changed = 0
for m in arts:
    blk = m.group(0)
    if "Denim shirts</h3>" in blk and "17.65" in blk:
        nb = blk.replace("17.65", "14.80").replace("23.53", "18.80")
        t = t.replace(blk, nb)
        changed += 1
wr("index.html", t)
LOG.append("ok      home shirt card replaced x%d" % changed)
# FAQ cost answer: add shirts and new bands
rep("faq/index.html",
    "Denim jackets start at USD 16.57–22.7, skirts at USD 14–19 and dresses at USD 14–19.",
    "Denim shirts run USD 14.80–18.80, denim jackets USD 16.57–22.7, skirts USD 14–19 and dresses USD 14–19.",
    "FAQ cost answer bands", required=False)

# home price/wash note
rep("index.html",
    "Bands overlap because the price follows fabric weight, wash steps and trims rather than the category label: men's jeans start higher than women's because they use heavier denim and more wash steps, and an eyelet jacket sits in the shirt band because the finishing work is comparable.",
    "Bands overlap because the price follows fabric weight, wash steps and trims rather than the category label: men's jeans start higher than women's because they use heavier denim and more wash steps; shirts start lowest (lighter cloth, fewer operations); and the eyelet lace-up jacket sits at the top of the jacket range because of the eyelet, tie and bow work.",
    "home price note")
# 13.99 -> 13.97
rep_all("13.99", "13.97", "13.99 -> 13.97")

# ============================================================ 2. MOQ leftovers
rep_all("The per-colour minimum is quoted with the style; adding a colour to an existing style does not reset the style minimum.",
        "Adding a colour means another 150 pieces in that colour — the minimum is not shared across colours.",
        "MOQ sentence", regex=False)
rep("denim-dresses/index.html", "Made to order at 150 pieces per style:", "Made to order at 150 pieces per style per colour:", "dress footer MOQ")
rep("contact/index.html", "Target quantity (pcs / style)", "Target quantity (pcs / style / colour)", "contact quantity label")
rep("how-to-order/index.html", "Adding a colour to an existing style does not reset the style minimum.", "Adding a colour means another 150 pieces in that colour — the minimum is not shared across colours.", "how-to-order MOQ")
rep("index.html", "Six styles you can order at 150 pieces", "Six styles you can order at 150 pieces per colour", "home styles heading")
rep("index.html", "at the 150-piece minimum", "at 150 pieces per style per colour", "home scenario MOQ")
rep("index.html", "The per-style meaning of the minimum: what it covers and what it blocks.",
    "The per-style, per-colour meaning of the minimum: what it covers and what it blocks.", "home guide card MOQ")

# ============================================================ 3. wash wording
rep_all("with the wash priced separately", "with the wash included in the band and shown as its own line", "wash priced separately")
rep_all("with the wash as a separate line", "with the wash included in the band and shown as its own line", "wash as a separate line")
rep_all("with hardware and wash priced as separate lines", "with hardware and wash shown as separate lines", "hardware+wash lines")
rep("index.html", "Stone, enzyme, laser and ozone compared: what each finish costs and why wash is its own line.",
    "Stone, enzyme, laser and ozone compared: what each finish costs, and why the wash is shown as its own line (it is included in the band).", "home wash guide card")
rep("index.html", "so the wash is quoted and sampled as its own line item",
    "so the wash (included in the band) is quoted and sampled as its own line item", "home scenario wash")
# blogs
rep("blog/custom-denim-jacket-moq/index.html", "<tr><th>Wash</th><td>Quoted separately, so you can see what the finish costs before you commit</td></tr>",
    "<tr><th>Wash</th><td>Included in the band, shown as its own line so you can see what the finish costs before you commit</td></tr>", "jacket moq table wash")
rep("blog/denim-finishing-guide/index.html",
    "No. Wash is quoted separately as its own line item so you can see what the finish costs before committing to a quantity.",
    "Yes, for the standard programme. The quotation shows the wash as its own line item, so you can see what the finish costs before committing to a quantity; a new wash development or heavy hand work is quoted separately.", "finishing FAQ answer")
rep("blog/denim-finishing-guide/index.html",
    "<strong>Assuming the wash is included in the unit price.</strong> We quote wash separately, on purpose: you should be able to see what the finish costs before you commit to a quantity. The unit price in the category pages is the garment; wash is a line item.",
    "<strong>Assuming every finish is included in the band.</strong> The standard programme is; a new wash development or heavy hand placement is quoted separately. The quotation still shows the wash as its own line so you can see what the finish costs before you commit to a quantity.", "finishing body wash")
rep("blog/denim-washing-costs/index.html",
    "No. We quote the garment and the wash as separate lines so you can see what the finish costs before committing to a quantity.",
    "Yes, for the standard programme. The band includes the wash, and the quotation shows it as its own line so you can see what the finish costs before committing to a quantity; a new wash development is quoted separately.", "washing FAQ answer")
rep("blog/denim-washing-costs/index.html",
    "Because wash cost is driven by process steps, laundry time and hand work, not by the garment. A separate line is the only way to compare two factories fairly.",
    "Because wash cost is driven by process steps, laundry time and hand work, not by the garment. Showing it as its own line, included in the band, is the only way to compare two factories fairly.", "washing why separate")
rep("blog/denim-factory-quote-line-items/index.html", "Why is the wash not included in the unit price?", "Is the wash included in the unit price?", "quote blog FAQ Q")
rep("blog/denim-factory-quote-line-items/index.html",
    "Because wash cost depends on process steps, laundry time and hand work, which vary per style. Keeping it as its own line is the only way to compare two factories fairly.",
    "Yes, for the standard programme (stone, enzyme, laser whiskers, ozone). The quotation still shows the wash as its own line, because cost depends on process steps, laundry time and hand work, which vary per style; a new wash development or heavy hand placement is quoted separately.", "quote blog FAQ answer")
rep("blog/denim-factory-quote-line-items/index.html", "quoted as its own line because it varies per style",
    "included in the band and shown as its own line because it varies per style", "quote blog wash line")
rep("blog/denim-factory-quote-line-items/index.html", "We quote per style with the wash, hardware and tooling as separate lines",
    "We quote per style with the wash shown as its own line (included in the band), and hardware and tooling as separate lines", "quote blog our quote")

# ============================================================ 4. capacity
rep("capabilities/index.html", '<div class="stat"><b>90,000</b><span>pcs / month</span></div>',
    '<div class="stat"><b>~90,000</b><span>pcs / month, wash-dependent</span></div>', "capacity stat")
rep("capabilities/index.html", "4 sewing lines, 90,000 pieces per month across jeans, jackets, skirts and dresses.",
    "4 sewing lines, around 90,000 pieces per month across jeans, jackets, skirts and dresses (deliverable, wash-dependent).", "capacity row")
rep("denim-manufacturer-china/index.html", "Monthly capacity is about 90,000 pieces depending on wash intensity",
    "Monthly capacity is around 90,000 pieces a month deliverable, depending on wash intensity", "dmc capacity")

# ============================================================ 5. GRS/BSCI opening
rep_all("No. We do not hold OEKO-TEX Standard 100. We are SMETA audited and hold US CPSIA GCC and RoHS certificates. We do not claim GRS or BSCI.",
        "No. We do not hold GRS or BSCI. We are SMETA audited and hold US CPSIA GCC and RoHS certificates. We do not claim GRS or BSCI.", "GRS/BSCI answer A")
rep_all("No. We do not hold OEKO-TEX Standard 100. We are SMETA audited and hold US CPSIA GCC and RoHS certificates. We do not hold GRS, amfori BSCI or ISO 9001, and we do not claim them.",
        "No. We do not hold GRS, amfori BSCI or ISO 9001. We are SMETA audited and hold US CPSIA GCC and RoHS certificates. We do not claim GRS or BSCI.", "GRS/BSCI answer B")

# ============================================================ 6. home guide cards: +2
CARDS = """        <article class="card">
          <span class="kicker">Guide</span>
          <h3><a href="/blog/sedex-audited-factory-china-verify/">Sedex, verified</a></h3>
          <p>ZC, ZS and ZAA references, the CAPR, and how to read a China factory's audit in your own account.</p>
          <div class="card-foot"><a href="/blog/sedex-audited-factory-china-verify/">Read the guide</a></div>
        </article>
        <article class="card">
          <span class="kicker">Guide</span>
          <h3><a href="/blog/denim-orders-european-buyer-checklist/">EU order checklist</a></h3>
          <p>The compliance file for a first EU order: what to ask for, and in which order.</p>
          <div class="card-foot"><a href="/blog/denim-orders-european-buyer-checklist/">Read the guide</a></div>
        </article>
"""
t = rd("index.html")
if "sedex-audited-factory-china-verify" not in t:
    anchor = '</article>\n      </div>\n      <p class="note" style="margin-top:1.5rem"><a href="/blog/">All guides</a>'
    if anchor in t:
        t = t.replace(anchor, '</article>\n' + CARDS + '      </div>\n      <p class="note" style="margin-top:1.5rem"><a href="/blog/">All guides</a>', 1)
        wr("index.html", t)
        LOG.append("ok      home: 2 guide cards added")
    else:
        LOG.append("MISSING home guide grid anchor")
else:
    LOG.append("skip    home guide cards present")

# ============================================================ 7. jeans sampling note
t = rd("jeans/index.html")
if "blended planning range" not in t:
    anchor = '<h2>Wash development, not wash guessing</h2>'
    i = t.find(anchor)
    if i > 0:
        note = ('<p class="note">Sampling lead time: the 10&ndash;15 day figure is the blended planning range. The split is '
                '7&ndash;10 working days for a simple style and 15&ndash;20 working days when a new wash is developed &mdash; '
                'the <a href="/faq/">FAQ</a> has the full table.</p>\n    ')
        t = t[:i] + note + t[i:]
        wr("jeans/index.html", t)
        LOG.append("ok      jeans: sampling note added")
    else:
        LOG.append("MISSING jeans anchor for sampling note")

# ============================================================ 8. hamburger nav
TOGGLE = ('<button type="button" class="nav-toggle" aria-label="Menu" aria-expanded="false" '
          'aria-controls="site-nav"><span></span><span></span><span></span></button> ')
NAV_JS = """<script>(function(){var h=document.querySelector('.site-head'),b=h&&h.querySelector('.nav-toggle');if(!h||!b)return;b.addEventListener('click',function(){var o=h.classList.toggle('nav-open');b.setAttribute('aria-expanded',o?'true':'false');});Array.prototype.forEach.call(h.querySelectorAll('.nav a'),function(a){a.addEventListener('click',function(){h.classList.remove('nav-open');b.setAttribute('aria-expanded','false');});});})();</script>
"""
n_btn = n_js = 0
for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    t = io.open(f, encoding="utf-8", errors="ignore").read()
    o = t
    if 'class="nav-toggle"' not in t and '<nav class="nav" aria-label="Main">' in t:
        t = t.replace('<nav class="nav" aria-label="Main">', TOGGLE + '<nav class="nav" id="site-nav" aria-label="Main">', 1)
        n_btn += 1
    if "nav-toggle" in t and "nav-open" not in t and "</body>" in t:
        t = t.replace("</body>", NAV_JS + "</body>", 1)
        n_js += 1
    if t != o:
        io.open(f, "w", encoding="utf-8", newline="\n").write(t)
LOG.append("ok      nav toggle button added on %d pages, js on %d" % (n_btn, n_js))

# ============================================================ 9. CSS: hamburger + mobile tables
css = io.open(CSS, encoding="utf-8").read()
EXTRA = """
/* ---------- audit P2: hamburger nav + mobile tables ---------- */
.nav-toggle{display:none}
@media (max-width:700px){
  .head-cta{display:none!important}
  .site-head .wrap{flex-wrap:wrap;align-items:center}
  .nav-toggle{display:inline-flex;flex-direction:column;justify-content:center;gap:4px;width:40px;height:36px;margin-left:auto;padding:0;border:1px solid #cfcfc7;border-radius:6px;background:#fff;cursor:pointer}
  .nav-toggle span{display:block;width:18px;height:2px;background:#12283f;margin:0 auto}
  .site-head .nav{display:none}
  .site-head.nav-open .nav{display:flex;flex-direction:column;flex:1 1 100%;width:100%;gap:.1rem;font-size:.9rem;padding:.15rem 0 .45rem;overflow:visible;-webkit-mask-image:none;mask-image:none}
  .site-head.nav-open .nav a{padding:.5rem 0;border-bottom:1px solid #ecece6;white-space:normal}
  .wt-table{max-width:100%}
  .wt-table th,.wt-table td{padding:.32rem .38rem!important;font-size:.78rem!important}
  .wt-table caption{font-size:.72rem!important}
  .wt-table{font-variant-numeric:tabular-nums}
}
"""
if "audit P2: hamburger nav" not in css:
    css = css.rstrip() + "\n" + EXTRA
    io.open(CSS, "w", encoding="utf-8", newline="\n").write(css)
    LOG.append("ok      style.css P2 block appended")
else:
    LOG.append("skip    style.css P2 block present")

print("\n".join(LOG))
miss = [l for l in LOG if l.startswith("MISSING")]
print("\nMISSING:", len(miss))

# verify
home = rd("index.html")
print("prices: 18.67 left:", "18.67" in "".join(rd(f) for f in ("index.html", "denim-jackets/index.html")),
      "| home shirt band 14.8:", "14.8" in home, "| eyelet keeps 17.65:", "17.65" in rd("custom-eyelet-denim-jacket/index.html"))
print("MOQ: reset-min left:", any("does not reset the style minimum" in rd(f) for f in ("jeans/index.html", "denim-dresses/index.html", "how-to-order/index.html", "denim-jackets-and-skirts/index.html")))
print("wash: 'wash priced separately' left:", any("wash priced separately" in rd(f) for f in ("jeans/index.html", "capabilities/index.html")))
print("wash: 'not included in the unit price' left:", any("not included in the unit price" in rd(f) for f in ("blog/denim-factory-quote-line-items/index.html",)))
print("GRS: OEKO opening left:", "No. We do not hold OEKO-TEX Standard 100. We are SMETA audited" in rd("index.html"))
print("home guide cards:", home.count('<article class="card">'), "| nav toggle:", 'class="nav-toggle"' in home)
print("FAQ details:", rd("faq/index.html").count("<details"))
