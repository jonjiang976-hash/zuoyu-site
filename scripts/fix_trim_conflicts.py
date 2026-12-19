# -*- coding: utf-8 -*-
"""
Trim conflicts fixes (third-party review + owner's answers, 19 Dec 2026):
- Woven label: blog body said "150 pieces is fine for woven labels" - 2,000 is the rule everywhere now.
- Hangtags: 2,000 pieces minimum; cost quoted per design (no mould).
- Leather patch: 150 pieces per pattern, combinable across colours and styles that share the same pattern.
- MOQ tooling table: horizontal scroll with a minimum width on phones so the Notes column is readable.
- Home price note: mention the trim minimums and link to the MOQ page.
"""
import datetime
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
FAQ = os.path.join(ROOT, "faq", "index.html")
MOQ = os.path.join(ROOT, "moq-sampling-tooling", "index.html")
DMC = os.path.join(ROOT, "denim-manufacturer-china", "index.html")
PLB = os.path.join(ROOT, "blog", "private-label-oem-odm", "index.html")
HOME = os.path.join(ROOT, "index.html")
CSS = os.path.join(ROOT, "assets", "style.css")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LOG = []


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label=""):
    t = rd(rel)
    if old not in t:
        LOG.append("MISSING %-36s %s" % (rel, (label or old)[:64].replace("\n", " ")))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok      %-36s %s" % (rel, (label or old)[:58]))
    return 1


# ============================================================ FAQ page
faq = rd("faq/index.html")

# visible intro
rep("faq/index.html",
    "<p>Three trims, three sets of numbers. All of them are trim minimums, separate from the garment minimum of 150 pieces per style per colour.</p>",
    "<p>Custom trims have their own minimums, separate from the garment minimum of 150 pieces per style per colour.</p>",
    "FAQ trim intro")
# leather patch row
rep("faq/index.html",
    "<tr><th>Custom leather patches</th><td><strong>150 pieces</strong> minimum per pattern &middot; mould <strong>USD 30</strong> per pattern</td></tr>",
    "<tr><th>Custom leather patches</th><td><strong>150 pieces</strong> minimum per pattern &mdash; combinable across colours and styles of the same pattern &middot; mould <strong>USD 30</strong> per pattern</td></tr>",
    "FAQ patch row")
# add hangtag row after woven labels row
rep("faq/index.html",
    "<tr><th>Custom woven labels</th><td><strong>2,000 pieces</strong> minimum &middot; <strong>USD 50 total</strong> per 2,000 pieces</td></tr>",
    "<tr><th>Custom woven labels</th><td><strong>2,000 pieces</strong> minimum &middot; <strong>USD 50 total</strong> per 2,000 pieces</td></tr>\n            <tr><th>Custom hangtags</th><td><strong>2,000 pieces</strong> minimum &middot; cost quoted per design</td></tr>",
    "FAQ hangtag row")
# closing paragraph
rep("faq/index.html",
    "Because the button and woven label minimum is 2,000 pieces while the garment minimum is 150, a first order will leave you with button or label stock to carry over to the next style; leather patches follow the garment minimum at 150 pieces per pattern. That is the trim minimum, not a mistake.",
    "Because buttons, woven labels and hangtags start at 2,000 pieces while the garment minimum is 150, a first order will leave you with button, label or hangtag stock to carry over to the next style. Leather patches start at 150 pieces per pattern, matching the garment run; a patch pattern can be combined across colours and styles, so the 150 does not have to come from one colourway.",
    "FAQ closing paragraph")
# schema
rep("faq/index.html",
    "Custom buttons: 2,000 pieces minimum per pattern, mould USD 80 per pattern. Custom woven labels: 2,000 pieces minimum, USD 50 total per 2,000 pieces. Custom leather patches: 150 pieces minimum per pattern, mould USD 30 per pattern. The button and patch moulds are one-off: not credited against the bulk invoice, and a reorder of the same pattern does not pay them again. Mould or sample takes 5-7 days. These trim minimums sit alongside the garment minimum of 150 pieces per style per colour; because the trim minimum is higher, a first order leaves button, label or patch stock to carry over to the next style.",
    "Custom buttons: 2,000 pieces minimum per pattern, mould USD 80 per pattern. Custom woven labels: 2,000 pieces minimum, USD 50 total per 2,000 pieces. Custom hangtags: 2,000 pieces minimum, cost quoted per design. Custom leather patches: 150 pieces minimum per pattern, combinable across colours and styles that share the same pattern, mould USD 30 per pattern. The button and patch moulds are one-off: not credited against the bulk invoice, and a reorder of the same pattern does not pay them again. Mould or sample takes 5-7 days. Buttons, woven labels and hangtags start at 2,000 pieces, so a first order leaves stock to carry over; leather patches match the garment minimum of 150.",
    "FAQ schema text")

# ============================================================ MOQ page
moq = rd("moq-sampling-tooling/index.html")
rep("moq-sampling-tooling/index.html",
    "Trim minimums and tooling: custom buttons <strong>2,000 pieces</strong> per pattern, mould <strong>USD 80</strong> per pattern; leather patches <strong>150 pieces</strong> per pattern, mould <strong>USD 30</strong> per pattern; woven labels <strong>2,000 pieces</strong>, <strong>USD 50 total</strong> per 2,000 pieces. Button and patch moulds are charged once per pattern.",
    "Trim minimums and tooling: custom buttons <strong>2,000 pieces</strong> per pattern, mould <strong>USD 80</strong> per pattern; woven labels and hangtags <strong>2,000 pieces</strong> (labels <strong>USD 50 total</strong> per 2,000 pieces; hangtags quoted per design); leather patches <strong>150 pieces</strong> per pattern, combinable across colours and styles of the same pattern, mould <strong>USD 30</strong> per pattern. Button and patch moulds are charged once per pattern.",
    "moq short answer")
rep("moq-sampling-tooling/index.html",
    "The button and patch moulds are charged once per pattern and are not repeated on a reorder; woven labels are costed as a total per 2,000 pieces.",
    "The button and patch moulds are charged once per pattern and are not repeated on a reorder; woven labels are costed as a total per 2,000 pieces, and hangtags are quoted per design.",
    "moq table intro")
rep("moq-sampling-tooling/index.html",
    '<td>Jacron or leather patch shape and emboss; minimum 150 pieces per pattern</td>',
    '<td>Jacron or leather patch shape and emboss; minimum 150 pieces per pattern, combinable across colours and styles of the same pattern</td>',
    "moq patch row")
rep("moq-sampling-tooling/index.html",
    '<tr><th>Stock trims</th>',
    '<tr><th>Custom hangtag</th><td><strong>2,000</strong> pieces minimum</td><td>Cost quoted per design; no mould</td></tr>\n        <tr><th>Stock trims</th>',
    "moq hangtag row")
rep("moq-sampling-tooling/index.html",
    "Note the trim minimums: 2,000 pieces for buttons and labels; leather patches follow the garment minimum at 150 pieces per pattern. A 150-piece garment run therefore buys button and label stock for several styles; leather patches match the run, and the button and patch unit costs come in the trims line of the quotation.",
    "Note the trim minimums: 2,000 pieces for buttons, woven labels and hangtags; leather patches 150 pieces per pattern, combinable across colours and styles of the same pattern. A 150-piece garment run therefore buys button, label and hangtag stock for several styles; leather patches match the run, and the button and patch unit costs come in the trims line of the quotation.",
    "moq paragraph")
rep("moq-sampling-tooling/index.html",
    "No. Button moulds (USD 80) and leather patch moulds (USD 30) are charged once per pattern; a reorder of the same pattern does not pay them again. Woven labels are USD 50 total per 2,000 pieces. Trim minimums: 2,000 pieces for buttons and labels; leather patches follow the garment minimum of 150 pieces per pattern.",
    "No. Button moulds (USD 80) and leather patch moulds (USD 30) are charged once per pattern; a reorder of the same pattern does not pay them again. Woven labels are USD 50 total per 2,000 pieces; hangtags are quoted per design. Trim minimums: 2,000 pieces for buttons, woven labels and hangtags; leather patches 150 pieces per pattern, combinable across colours and styles of the same pattern.",
    "moq FAQ answer")

# wrap the tooling table in a horizontal scroller + anchor id on the heading
moq = rd("moq-sampling-tooling/index.html")
if 'class="trims-scroll"' not in moq:
    moq = moq.replace("<h2>Tooling and one-off costs</h2>", '<h2 id="tooling">Tooling and one-off costs</h2>', 1)
    m = re.search(r'<table class="fact-table">\s*<caption>One-off tooling costs</caption>', moq)
    if m:
        start = m.start()
        end = moq.find("</table>", start)
        if end > 0:
            end += len("</table>")
            table = moq[start:end]
            moq = moq[:start] + '<div class="table-scroll trims-scroll" style="overflow-x:auto">' + table + "</div>" + moq[end:]
            LOG.append("ok      moq: tooling table wrapped in trims-scroll")
    else:
        LOG.append("MISSING moq tooling table anchor")
wr("moq-sampling-tooling/index.html", moq)

# ============================================================ DMC row
rep("denim-manufacturer-china/index.html",
    "Button mould <strong>USD 80</strong> per pattern (minimum 2,000 pieces), leather patch mould <strong>USD 30</strong> per pattern (minimum 150 pieces), woven labels <strong>USD 50 total per 2,000 pieces</strong>. Moulds not repeated on reorder.",
    "Button mould <strong>USD 80</strong> per pattern (minimum 2,000 pieces), leather patch mould <strong>USD 30</strong> per pattern (minimum 150 pieces, combinable across colours and styles of the same pattern), woven labels <strong>USD 50 total per 2,000 pieces</strong>, hangtags <strong>2,000 pieces minimum</strong> (quoted per design). Moulds not repeated on reorder.",
    "dmc tooling row")

# ============================================================ private-label blog
rep("blog/private-label-oem-odm/index.html",
    "Minimum quantities apply to labels too. 150 pieces is fine for woven labels; small runs of custom printed hangtags often have their own minimum.",
    'Minimum quantities apply to trims too. Woven labels and buttons start at 2,000 pieces (woven labels USD 50 total per 2,000); hangtags start at 2,000 pieces and are quoted per design; leather patches start at 150 pieces per pattern, combinable across colours and styles of the same pattern. The full trim table is on the <a href="/moq-sampling-tooling/#tooling">MOQ page</a>.',
    "private-label blog body")
rep("blog/private-label-oem-odm/index.html",
    "Custom buttons and woven labels carry a 2,000-piece trim minimum, leather patches follow the garment minimum of 150 pieces per pattern (button mould USD 80 and patch mould USD 30 per pattern; woven labels USD 50 total per 2,000 pieces), and hangtags may have their own minimum too. None of them changes the garment minimum.",
    "Custom buttons, woven labels and hangtags carry a 2,000-piece trim minimum; leather patches start at 150 pieces per pattern, combinable across colours and styles of the same pattern (button mould USD 80 and patch mould USD 30 per pattern; woven labels USD 50 total per 2,000 pieces; hangtags quoted per design). None of them changes the garment minimum.",
    "private-label blog FAQ")

# ============================================================ Home: trim minimums note
rep("index.html",
    "and the eyelet lace-up jacket sits at the top of the jacket range because of the eyelet, tie and bow work.</p>",
    'and the eyelet lace-up jacket sits at the top of the jacket range because of the eyelet, tie and bow work. Custom trims carry their own minimums &mdash; buttons, woven labels and hangtags 2,000 pieces, leather patches 150 per pattern &mdash; listed on the <a href="/moq-sampling-tooling/#tooling">MOQ page</a>.</p>',
    "home trims note")

# ============================================================ CSS: trims scroll min width
css = io.open(CSS, encoding="utf-8").read()
if "trims-scroll" not in css:
    css = css.rstrip() + "\n@media (max-width:700px){.trims-scroll>.fact-table{min-width:540px}}\n"
    io.open(CSS, "w", encoding="utf-8", newline="\n").write(css)
    LOG.append("ok      style.css: trims-scroll min-width")

# ============================================================ sitemap timestamp
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
sm = rd("sitemap.xml")
sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
wr("sitemap.xml", sm)
LOG.append("ok      sitemap lastmod -> %s (%d)" % (now, k))

print("\n".join(LOG))
print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))
faq2 = rd("faq/index.html")
print("FAQ: details", faq2.count("<details"), "| schema Qs", len(re.findall(r'"@type": "Question"', faq2)),
      "| hangtag row", "Custom hangtags" in faq2, "| combinable", "combinable across colours" in faq2)
print("blog: old 150 sentence left:", "150 pieces is fine for woven labels" in rd("blog/private-label-oem-odm/index.html"))
print("MOQ: hangtag row:", "Custom hangtag" in rd("moq-sampling-tooling/index.html"),
      "| trims-scroll:", 'trims-scroll' in rd("moq-sampling-tooling/index.html"),
      "| #tooling:", 'id="tooling"' in rd("moq-sampling-tooling/index.html"))
bad = []
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', faq2, re.S):
    try:
        json.loads(m.group(1))
    except Exception as exc:                                # noqa: BLE001
        bad.append(str(exc)[:40])
print("FAQ JSON-LD:", bad if bad else "valid")
