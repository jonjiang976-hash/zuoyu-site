# -*- coding: utf-8 -*-
"""
Two fixes in one patch:

1. Point the certifications page and the EU checklist article at the new
   /blog/sedex-audited-factory-china-verify/ page.
2. Fix a contradiction on /factory-certifications/: the status table says OEKO-TEX is
   NOT held, while the "how to verify us" list told buyers to ask for an OEKO-TEX
   certificate number - which reads as if we hold it.
"""
import io
import json
import os
import re
import sys

ROOT = os.getcwd()
CERTS = os.path.join(ROOT, "factory-certifications", "index.html")
EUCHECK = os.path.join(ROOT, "blog", "denim-orders-european-buyer-checklist", "index.html")
NEW_URL = "/blog/sedex-audited-factory-china-verify/"

OLD_STEP = ("<li>Ask for the OEKO-TEX certificate number and check the certificate type "
            "and the covered articles, not just the logo.</li>")
NEW_STEP = ("<li>Ask which product certificates they hold, and which articles are listed on "
            "each one. We do not hold OEKO-TEX Standard 100 - a logo is not a certificate, and "
            "the certificate number is what a buyer has to be able to look up.</li>")

SEDEX_LINE = ('<p class="note"><strong>How to check a Sedex claim:</strong> we wrote the full '
              'method as a buyer guide &mdash; <a href="%s">Sedex-audited factory in China: how '
              'to verify</a> &mdash; including what SMETA does not cover.</p>\n' % NEW_URL)

EU_ITEM = ('<li><a href="%s">Sedex-audited factory in China: how to verify</a> &mdash; the site '
           'reference, the CAPR and what SMETA does not cover</li>' % NEW_URL)


def main():
    changed = []

    # 1. certifications page
    if os.path.isfile(CERTS):
        s = io.open(CERTS, encoding="utf-8").read()
        before = s
        if OLD_STEP in s:
            s = s.replace(OLD_STEP, NEW_STEP, 1)
            print("fixed the OEKO-TEX contradiction")
        if NEW_URL not in s:
            anchor = ('<p class="note"><strong>Why this section exists:</strong>')
            if anchor in s:
                s = s.replace(anchor, SEDEX_LINE + anchor, 1)
                print("added link to the Sedex guide")
            else:
                print("WARNING: note anchor not found on certifications page")
        if s != before:
            io.open(CERTS, "w", encoding="utf-8", newline="\n").write(s)
            changed.append("factory-certifications/")
    else:
        print("missing factory-certifications/index.html")

    # 2. EU checklist article
    if os.path.isfile(EUCHECK):
        s = io.open(EUCHECK, encoding="utf-8").read()
        if NEW_URL not in s:
            m = re.search(r'(<h2>Where to go next</h2>\s*<ul>)(.*?)(</ul>)', s, re.S)
            if m:
                s = s[:m.end(2)] + "\n<li>" + EU_ITEM[4:] + s[m.end(2):]
                io.open(EUCHECK, "w", encoding="utf-8", newline="\n").write(s)
                changed.append("blog/denim-orders-european-buyer-checklist/")
                print("added link from the EU checklist")
            else:
                print("WARNING: where-to-go-next list not found in EU checklist")
    else:
        print("missing EU checklist")

    print("pages changed:", changed)

    # 3. sitemap lastmod
    import datetime
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    sm_path = os.path.join(ROOT, "sitemap.xml")
    if os.path.isfile(sm_path):
        sm = io.open(sm_path, encoding="utf-8").read()
        for rel in ("/factory-certifications/", "/blog/denim-orders-european-buyer-checklist/"):
            sm, n = re.subn(r'(<loc>https://zuoyugarment\.com%s</loc>\s*<lastmod>)([^<]*)(</lastmod>)'
                            % re.escape(rel),
                            lambda m: m.group(1) + today + m.group(3), sm, count=1)
            if n:
                print("lastmod bumped:", rel)
        io.open(sm_path, "w", encoding="utf-8", newline="\n").write(sm)

    # 4. verify
    for p in (CERTS, EUCHECK):
        if not os.path.isfile(p):
            continue
        t = io.open(p, encoding="utf-8").read()
        bad = []
        for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            try:
                json.loads(blk)
            except Exception as exc:                            # noqa: BLE001
                bad.append(str(exc)[:40])
        print(os.path.relpath(p, ROOT),
              "| sedex link:", NEW_URL in t,
              "| oeko-fix:", "We do not hold OEKO-TEX Standard 100 - a logo" in t,
              "| JSON-LD:", "valid" if not bad else bad)
    return 0


if __name__ == "__main__":
    sys.exit(main())
