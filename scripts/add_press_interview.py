# -*- coding: utf-8 -*-
"""
Add the Fibre2Fashion interview to the site:
- a "Press" section on /about/ with the interview link and Fibre2Fashion's own summary
- Organization JSON-LD gains subjectOf -> the interview article (entity signal for AI)
- llms.txt gains a Press entry
- sitemap lastmod for /about/ bumped
"""
import datetime
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.getcwd()
ABOUT = os.path.join(ROOT, "about", "index.html")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LLMS = os.path.join(ROOT, "llms.txt")

INTERVIEW = ("https://www.fibre2fashion.com/interviews/industry-speak/"
             "zhongshan-zuoyu-garment-co-ltd/jon-jiang/14559/")
TITLE = "Jon Jiang | Co-founder | Zhongshan Zuoyu Garment Co. Ltd."

SECTION = """<section>
      <div class="wrap">
        <div class="section-head">
          <span class="kicker">Press</span>
          <h2>In the press</h2>
        </div>
        <p><strong>Fibre2Fashion &mdash; Industry Speak, December 2026.</strong> Our co-founder Jon Jiang was interviewed by Fibre2Fashion, the textile and apparel trade portal, about small-batch denim manufacturing, in-house washing and what a 150-piece order really costs.</p>
        <p>Fibre2Fashion summarises the company as: <em>&ldquo;makes denim with in-house cutting, sewing and laundry, using laser, ozone and enzymes to cut impact.&rdquo;</em></p>
        <p><a href="%s" target="_blank" rel="noopener">Read the interview on Fibre2Fashion &rarr;</a></p>
      </div>
    </section>

    """ % INTERVIEW

PRESS_LLMS = """## Press

- [Fibre2Fashion interview: Jon Jiang, Co-founder](%s) - Industry Speak, December 2026. Covers small-batch denim, in-house washing and 150-piece order costs.

""" % INTERVIEW


def main():
    if not os.path.isfile(ABOUT):
        print("missing about page")
        return 1
    h = io.open(ABOUT, encoding="utf-8").read()

    # 1. visible section before the "Entity / Company details" section
    if "In the press" not in h:
        anchor = '<span class="kicker">Entity</span>'
        idx = h.find(anchor)
        if idx < 0:
            print("WARNING: Entity anchor not found")
        else:
            sec = h.rfind("<section>", 0, idx)
            if sec < 0:
                print("WARNING: section start not found")
            else:
                h = h[:sec] + SECTION + h[sec:]
                print("press section added at", sec)
    else:
        print("press section already present")

    # 2. Organization JSON-LD: subjectOf
    changed = False
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S):
        body = m.group(2)
        if '"@type": "Organization"' not in body:
            continue
        try:
            data = json.loads(body)
        except Exception:                                   # noqa: BLE001
            print("WARNING: organization JSON parse failed")
            break
        if "subjectOf" not in data:
            data["subjectOf"] = [{
                "@type": "Article",
                "headline": TITLE,
                "url": INTERVIEW,
                "datePublished": "2026-12-15",
                "publisher": {"@type": "Organization", "name": "Fibre2Fashion",
                              "url": "https://www.fibre2fashion.com/"},
            }]
            h = h[:m.start(2)] + json.dumps(data, ensure_ascii=False, indent=2) + h[m.end(2):]
            changed = True
            print("Organization schema: subjectOf added")
        break

    # 2b. terminology: ZAA is the audit reference, not the site reference
    old_term = "SMETA audit (Sedex reference ZAA600231250)"
    new_term = ("SMETA 4-pillar audit (audit reference ZAA600231250, site ZS1000118641, "
                "company ZC5000099737)")
    if old_term in h and "audit reference ZAA600231250, site" not in h:
        h = h.replace(old_term, new_term)
        print("terminology fixed: audit/site/company references")

    io.open(ABOUT, "w", encoding="utf-8", newline="\n").write(h)
    print("about page bytes:", len(h))
    # 3. llms.txt
    if os.path.isfile(LLMS):
        t = io.open(LLMS, encoding="utf-8").read()
        if "## Press" not in t:
            if "## Products" in t:
                t = t.replace("## Products", PRESS_LLMS + "## Products", 1)
            else:
                t = t.rstrip() + "\n\n" + PRESS_LLMS
            io.open(LLMS, "w", encoding="utf-8", newline="\n").write(t)
            print("llms.txt: Press section added")

    # 4. sitemap lastmod
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if os.path.isfile(SITEMAP):
        sm = io.open(SITEMAP, encoding="utf-8").read()
        sm, n = re.subn(r'(<loc>https://zuoyugarment\.com/about/</loc>\s*<lastmod>)([^<]*)(</lastmod>)',
                        lambda m: m.group(1) + today + m.group(3), sm, count=1)
        if n:
            io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)
            print("sitemap: /about/ lastmod bumped")

    # verify
    out = io.open(ABOUT, encoding="utf-8").read()
    print("\ninterview link:", INTERVIEW in out, "| Press section:", "In the press" in out)
    ok = True
    for mm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', out, re.S):
        try:
            json.loads(mm.group(1))
        except Exception as exc:                            # noqa: BLE001
            ok = False
            print("JSON-LD invalid:", str(exc)[:50])
    print("JSON-LD all valid:", ok)
    return 0


if __name__ == "__main__":
    sys.exit(main())
