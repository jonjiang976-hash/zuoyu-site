# -*- coding: utf-8 -*-
"""
Custom trims: minimums and mould costs (owner's numbers, 19 Dec 2026 - supersedes the earlier $80 label/patch version).

- Custom buttons: 2,000 pcs minimum, mould USD 80 per pattern, one-off, not repeated on reorder.
- Custom woven labels: 2,000 pcs minimum, USD 50 total per 2,000 pcs.
- Custom leather patches: 150 pcs minimum, mould USD 30 per pattern, one-off.
- Mould / sample: 5-7 days; moulds not credited against bulk.
Updates: FAQ (visible + schema, count 16) + MOQ page tooling table + DMC page + private-label blog + sitemap.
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


# ---------------------------------------------------------------- 1. FAQ page
FAQ_ITEM = """<details><summary>What are the minimums and mould costs for custom buttons, labels and patches?</summary>
        <p>Three trims, three sets of numbers. All of them are trim minimums, separate from the garment minimum of 150 pieces per style per colour.</p>
        <div class="table-scroll" style="overflow-x:auto"><table class="fact-table">
          <caption>Custom trims: minimums and one-off costs</caption>
          <tbody>
            <tr><th>Custom buttons</th><td><strong>2,000 pieces</strong> minimum per pattern &middot; mould <strong>USD 80</strong> per pattern</td></tr>
            <tr><th>Custom woven labels</th><td><strong>2,000 pieces</strong> minimum &middot; <strong>USD 50 total</strong> per 2,000 pieces</td></tr>
            <tr><th>Custom leather patches</th><td><strong>150 pieces</strong> minimum per pattern &middot; mould <strong>USD 30</strong> per pattern</td></tr>
          </tbody>
        </table></div>
        <p>The button and patch moulds are one-off: they are not credited against the bulk invoice, and a reorder of the same pattern does not pay them again. Mould or sample takes <strong>5&ndash;7 days</strong>.</p>
        <p>Because the button and woven label minimum is 2,000 pieces while the garment minimum is 150, a first order will leave you with button or label stock to carry over to the next style; leather patches follow the garment minimum at 150 pieces per pattern. That is the trim minimum, not a mistake.</p>
      </details>

      """
FAQ_ANSWER = ("Custom buttons: 2,000 pieces minimum per pattern, mould USD 80 per pattern. Custom woven labels: "
              "2,000 pieces minimum, USD 50 total per 2,000 pieces. Custom leather patches: 150 pieces minimum per "
              "pattern, mould USD 30 per pattern. The button and patch moulds are one-off: not credited against the "
              "bulk invoice, and a reorder of the same pattern does not pay them again. Mould or sample takes 5-7 days. "
              "These trim minimums sit alongside the garment minimum of 150 pieces per style per colour; because the "
              "trim minimum is higher, a first order leaves button, label or patch stock to carry over to the next style.")

faq = rd("faq/index.html")
if "What are the minimums and mould costs for custom buttons, labels and patches?" not in faq:
    anchor = '<details><summary>How much does a sample cost, and how long does it take?</summary>'
    i = faq.find(anchor)
    if i < 0:
        LOG.append("MISSING FAQ sample-cost anchor")
    else:
        j = faq.find("</details>", i)
        k = j + len("</details>")
        nl = faq.find("\n", k)
        faq = faq[:nl + 1] + "      " + FAQ_ITEM + faq[nl + 1:]
        LOG.append("ok      FAQ: trim minimums item inserted")
else:
    LOG.append("skip    FAQ trim item present")

done = False
for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', faq, re.S):
    if "FAQPage" not in m.group(2):
        continue
    data = json.loads(m.group(2))
    found = []

    def walk(o):
        if isinstance(o, dict):
            if o.get("@type") == "FAQPage":
                found.append(o)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(data)
    if found:
        names = {x.get("name") for x in found[0].get("mainEntity", [])}
        qname = "What are the minimums and mould costs for custom buttons, labels and patches?"
        if qname not in names:
            found[0].setdefault("mainEntity", []).append({
                "@type": "Question", "name": qname,
                "acceptedAnswer": {"@type": "Answer", "text": FAQ_ANSWER}})
            faq = faq[:m.start(2)] + json.dumps(data, ensure_ascii=False, indent=1) + faq[m.end(2):]
            LOG.append("ok      FAQ: schema item added")
        else:
            LOG.append("skip    FAQ schema present")
        done = True
        break
if not done:
    LOG.append("MISSING FAQ schema block")

if "Fifteen questions, answered with numbers" in faq:
    faq = faq.replace("Fifteen questions, answered with numbers", "Sixteen questions, answered with numbers")
    LOG.append("ok      FAQ: count -> Sixteen questions")
wr("faq/index.html", faq)

# ---------------------------------------------------------------- 2. MOQ page
rep("moq-sampling-tooling/index.html",
    "Tooling is charged once per design: buttons <strong>USD 80</strong> per specification, main label <strong>USD 40</strong>, leather patch die <strong>USD 80</strong>.",
    "Trim minimums and tooling: custom buttons <strong>2,000 pieces</strong> per pattern, mould <strong>USD 80</strong> per pattern; leather patches <strong>150 pieces</strong> per pattern, mould <strong>USD 30</strong> per pattern; woven labels <strong>2,000 pieces</strong>, <strong>USD 50 total</strong> per 2,000 pieces. Button and patch moulds are charged once per pattern.",
    "moq short answer")
rep("moq-sampling-tooling/index.html",
    "Tooling is not machinery. For a first collection it is a mould, a plate or a die for a trim you want to own. All three below are charged once per design and are not repeated on a reorder.",
    "Tooling is not machinery. For a first collection it is a mould for a trim you want to own. The button and patch moulds are charged once per pattern and are not repeated on a reorder; woven labels are costed as a total per 2,000 pieces.",
    "moq table intro")
rep("moq-sampling-tooling/index.html",
    '<tr><th>Custom button mould</th><td><strong>USD 80</strong> per specification</td><td>Size and finish together count as one specification</td></tr>',
    '<tr><th>Custom button mould</th><td><strong>USD 80</strong> per pattern</td><td>Size and finish together count as one pattern; minimum 2,000 pieces per pattern</td></tr>',
    "moq button row")
rep("moq-sampling-tooling/index.html",
    '<tr><th>Custom main label</th><td><strong>USD 40</strong></td><td>Woven or printed; one plate per design</td></tr>',
    '<tr><th>Custom woven label</th><td><strong>USD 50 total</strong> per 2,000 pieces</td><td>Woven or printed; minimum 2,000 pieces</td></tr>',
    "moq label row")
rep("moq-sampling-tooling/index.html",
    '<tr><th>Leather patch die</th><td><strong>USD 80</strong></td><td>Jacron or leather patch shape and emboss</td></tr>',
    '<tr><th>Leather patch mould</th><td><strong>USD 30</strong> per pattern</td><td>Jacron or leather patch shape and emboss; minimum 150 pieces per pattern</td></tr>',
    "moq patch row")
rep("moq-sampling-tooling/index.html",
    "A 900-piece capsule using stock trims therefore carries no tooling at all. Add roughly USD 200 if you want a custom button, a woven main label and a leather patch on one style.",
    "A 900-piece capsule using stock trims therefore carries no tooling at all. Add USD 110 in moulds (button USD 80 + leather patch USD 30) and USD 50 for 2,000 woven labels if you want all three on one style. Note the trim minimums: 2,000 pieces for buttons and labels; leather patches follow the garment minimum at 150 pieces per pattern. A 150-piece garment run therefore buys button and label stock for several styles; leather patches match the run, and the button and patch unit costs come in the trims line of the quotation.",
    "moq table paragraph")
rep("moq-sampling-tooling/index.html",
    "No. Button moulds, label plates and leather patch dies are charged once per design; repeat orders of the same design do not pay them again.",
    "No. Button moulds (USD 80) and leather patch moulds (USD 30) are charged once per pattern; a reorder of the same pattern does not pay them again. Woven labels are USD 50 total per 2,000 pieces. Trim minimums: 2,000 pieces for buttons and labels; leather patches follow the garment minimum of 150 pieces per pattern.",
    "moq FAQ tooling answer")

# ---------------------------------------------------------------- 3. DMC tooling row
rep("denim-manufacturer-china/index.html",
    "Button mould <strong>USD 80</strong> per specification, main label <strong>USD 40</strong>, leather patch die <strong>USD 80</strong>. Not repeated on reorder.",
    "Button mould <strong>USD 80</strong> per pattern (minimum 2,000 pieces), leather patch mould <strong>USD 30</strong> per pattern (minimum 150 pieces), woven labels <strong>USD 50 total per 2,000 pieces</strong>. Moulds not repeated on reorder.",
    "dmc tooling row")

# ---------------------------------------------------------------- 4. private-label blog
t = rd("blog/private-label-oem-odm/index.html")
old = "Custom labels and hangtags may carry their own minimums, but they do not change the garment minimum."
new = ("Custom buttons and woven labels carry a 2,000-piece trim minimum, leather patches follow the garment minimum of 150 pieces per pattern (button mould "
       "USD 80 and patch mould USD 30 per pattern; woven labels USD 50 total per 2,000 pieces), and hangtags may have "
       "their own minimum too. None of them changes the garment minimum.")
if old in t:
    t = t.replace(old, new)
    wr("blog/private-label-oem-odm/index.html", t)
    LOG.append("ok      private-label blog: trim minimums")
else:
    LOG.append("MISSING private-label blog sentence")

# ---------------------------------------------------------------- 5. sitemap timestamp
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
sm = rd("sitemap.xml")
sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
wr("sitemap.xml", sm)
LOG.append("ok      sitemap lastmod -> %s (%d)" % (now, k))

print("\n".join(LOG))
print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))
faq2 = rd("faq/index.html")
moq2 = rd("moq-sampling-tooling/index.html")
print("FAQ details:", faq2.count("<details"), "| schema Qs:", len(re.findall(r'"@type": "Question"', faq2)),
      "| Sixteen:", "Sixteen questions" in faq2, "| item:", "Custom woven labels" in faq2 and "2,000 pieces" in faq2)
print("MOQ: main label 40 left:", "main label <strong>USD 40</strong>" in moq2, "| new rows:",
      "Custom button mould" in moq2 and "Custom woven label" in moq2 and "Leather patch mould" in moq2)
bad = []
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', faq2, re.S):
    try:
        json.loads(m.group(1))
    except Exception as exc:                                # noqa: BLE001
        bad.append(str(exc)[:40])
print("FAQ JSON-LD:", bad if bad else "valid")
