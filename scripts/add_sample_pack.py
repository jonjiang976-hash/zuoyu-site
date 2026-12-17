# -*- coding: utf-8 -*-
"""
"What comes with a sample" - turn the scattered sample deliverables into one honest list,
and answer the photo / AI-image / copywriting question on the FAQ page.

Facts used (all already published on the site, no new promises):
- one sample per style, pattern making + grading inside the sample fee (USD 45 simple / USD 100 complex)
- "Physical sample, measurement report against your size chart, daylight photographs" (sampling section)
- wash approved against a physical reference kept on site
- test reports held: SMETA (ZC/ZS/ZAA), CPSIA GCC, RoHS, azo report
- tolerances: ±0.5 cm body, ±0.3 cm shoulder
"""
import datetime
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
MOQ = os.path.join(ROOT, "moq-sampling-tooling", "index.html")
FAQ = os.path.join(ROOT, "faq", "index.html")
SITEMAP = os.path.join(ROOT, "sitemap.xml")

SECTION = """<section><div class="wrap">
    <h2>What comes with a sample</h2>
    <p>Everything below travels with the sample or is sent with the measurement report. It is not an extra service - it is what the USD 45 or USD 100 sample fee already covers.</p>
    <table class="fact-table">
      <caption>Sample deliverables</caption>
      <tbody>
        <tr><th>The sample itself</th><td>One sewn sample per style, made to your tech pack or reference garment, in your base size. Pattern making and grading are inside the sample fee, not billed on top.</td></tr>
        <tr><th>Measurement report</th><td>Graded measurements in centimetres against your size chart, with the tolerances we hold the bulk to: &plusmn;0.5 cm on body measurements, &plusmn;0.3 cm on shoulder width.</td></tr>
        <tr><th>Daylight photographs</th><td>Flat-lay and detail photographs of the sample, taken in the sample room in daylight. Reference photos to check the sample against your tech pack - not campaign photography.</td></tr>
        <tr><th>Wash reference</th><td>The approved wash is sealed against a physical reference kept on site, so a repeat order is matched to the swatch rather than to a photograph.</td></tr>
        <tr><th>Fabric and consumption</th><td>Fabric weight and composition, and the consumption per piece we quote from (marker efficiency 78-89% depending on the size range).</td></tr>
        <tr><th>Packing specification</th><td>Carton count and quantity per carton for the order, so the freight line in the quotation can be checked.</td></tr>
        <tr><th>Test reports we hold</th><td>SMETA 4-pillar audit (audit ZAA600231250, site ZS1000118641, company ZC5000099737), US CPSIA GCC BYT26080342, RoHS MTL24120600306R01, azo dye report NACCDC24025539. Copies on request.</td></tr>
      </tbody>
    </table>
    <p><strong>What a sample does not include:</strong> studio or lifestyle photography, AI model imagery, listing copywriting, or design development beyond your tech pack. Those are not what a factory is good at, and we would rather say so than sell them badly. If you need images for a launch, the daylight photographs above are the honest base: a local studio or a modeller will do better than a factory, and if you use AI imagery, label it as AI-generated and do not let it change the fit, colour or wash of the actual sample.</p>
  </div></section>

  """

FAQ_ITEMS = [
    ("What do I receive with a sample?",
     "One sewn sample, a measurement report against your size chart with our tolerances, daylight photographs of the "
     "sample, the sealed wash reference, fabric and consumption figures, the packing specification, and copies of the "
     "test reports we hold on request. All of that is inside the USD 45 (simple) or USD 100 (complex) sample fee."),
    ("Do you provide product photos, AI model images or listing copy?",
     "We send daylight flat-lay and detail photographs of the sample with the measurement report - enough to check the "
     "sample and to draft a listing. We do not run studio campaigns, AI model imagery or copywriting as a service. For a "
     "campaign, a local studio or an AI tool is a better fit than a factory; if AI imagery is used, label it as "
     "AI-generated and base it on the real sample photos rather than changing fit, colour or wash."),
]


def add_faq_schema(html, items, label):
    out = html
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', html, re.S):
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
        if faq is None:
            continue
        names = {x.get("name") for x in faq.get("mainEntity", [])}
        added = 0
        for q, a in items:
            if q in names:
                continue
            faq.setdefault("mainEntity", []).append(
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
            added += 1
        if added:
            out = out[:m.start(2)] + json.dumps(data, ensure_ascii=False, indent=1) + out[m.end(2):]
            print("  %s: schema FAQ added %d" % (label, added))
        break
    return out


def main():
    for p in (MOQ, FAQ):
        if not os.path.isfile(p):
            print("missing:", p)
            return 1

    # 1. MOQ page: new section
    moq = io.open(MOQ, encoding="utf-8").read()
    if "What comes with a sample" not in moq:
        anchor = "<h2>Tooling and one-off costs</h2>"
        idx = moq.find(anchor)
        if idx < 0:
            print("WARNING: tooling anchor not found")
        else:
            sec = moq.rfind("<section>", 0, idx)
            if sec < 0:
                print("WARNING: section start not found")
            else:
                moq = moq[:sec] + SECTION + moq[sec:]
                print("moq page: section inserted")
    else:
        print("moq page: section already present")
    moq = add_faq_schema(moq, FAQ_ITEMS[:0], "moq")  # no FAQ items on this page
    io.open(MOQ, "w", encoding="utf-8", newline="\n").write(moq)
    print("moq page bytes:", len(moq))

    # 2. FAQ page: two new questions
    faq = io.open(FAQ, encoding="utf-8").read()
    for q, a in FAQ_ITEMS:
        if q in faq:
            continue
        anchor = '<p class="note" style="margin-top:2rem">Still unanswered?'
        idx = faq.find(anchor)
        if idx < 0:
            print("WARNING: FAQ anchor not found")
            break
        insert = '      <details><summary>%s</summary><p>%s</p></details>\n\n      ' % (q, a)
        faq = faq[:idx] + insert + faq[idx:]
        print("faq page: added -", q)
    faq = add_faq_schema(faq, FAQ_ITEMS, "faq")
    io.open(FAQ, "w", encoding="utf-8", newline="\n").write(faq)
    print("faq page bytes:", len(faq))

    # 3. sitemap lastmod
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if os.path.isfile(SITEMAP):
        sm = io.open(SITEMAP, encoding="utf-8").read()
        for rel in ("/moq-sampling-tooling/", "/faq/"):
            pat = r'(<loc>https://zuoyugarment\.com%s</loc>\s*<lastmod>)([^<]*)(</lastmod>)' % re.escape(rel)
            sm, n = re.subn(pat, lambda m: m.group(1) + today + m.group(3), sm, count=1)
            if n:
                print("sitemap lastmod bumped:", rel)
        io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)

    # verify
    moq2 = io.open(MOQ, encoding="utf-8").read()
    faq2 = io.open(FAQ, encoding="utf-8").read()
    print("\nmoq: section=%s | table=%s" % ("What comes with a sample" in moq2,
                                           "Sample deliverables" in moq2))
    print("faq: new Qs=%s" % all(q in faq2 for q, _ in FAQ_ITEMS), "| details=%d" % faq2.count("<details"))
    for f, label in ((MOQ, "moq"), (FAQ, "faq")):
        t = io.open(f, encoding="utf-8").read()
        ok = True
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            try:
                json.loads(m.group(1))
            except Exception as exc:                        # noqa: BLE001
                ok = False
                print("JSON-LD invalid in", label, str(exc)[:50])
        print("JSON-LD valid (%s): %s" % (label, ok))
    return 0


if __name__ == "__main__":
    sys.exit(main())
