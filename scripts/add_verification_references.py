# -*- coding: utf-8 -*-
"""
Put the three Sedex references on the page buyers (and AI) actually check:
/factory-certifications/. Right now ZC and ZAA only appear inside the Sedex article,
whose indexed version is from 4 December - before those numbers were added.

Also adds a "verification references" table that a buyer can quote in a compliance file,
and links back to the how-to-verify guide.
"""
import datetime
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
CERTS = os.path.join(ROOT, "factory-certifications", "index.html")
SITEMAP = os.path.join(ROOT, "sitemap.xml")

BLOCK = """<h2>Verification references</h2>
<p>If you are completing a vendor onboarding file, these are the three numbers to quote. A buyer can ask us to link the site record to their own Sedex account and read the audit there, rather than relying on a PDF.</p>
<table class="fact-table">
  <caption>SMETA 4-pillar audit, full initial, by SGS-China, 21 September 2026.</caption>
  <tbody>
    <tr><th>Company reference (ZC)</th><td>ZC5000099737</td></tr>
    <tr><th>Site reference (ZS)</th><td>ZS1000118641</td></tr>
    <tr><th>Audit reference (ZAA)</th><td>ZAA600231250</td></tr>
    <tr><th>Audit type and date</th><td>SMETA 4-pillar, full initial audit, SGS-China, 21 September 2026 (semi-announced)</td></tr>
    <tr><th>Corrective actions</th><td>CAPR version 7 records five non-conformances with agreed actions; the CAPR is shared on request during onboarding</td></tr>
  </tbody>
</table>
<p class="note">What these numbers do and do not prove: a Sedex membership record is not a certification of working conditions, and SMETA does not cover product chemical safety. For the full method, including what to ask beyond the audit number, see <a href="/blog/sedex-audited-factory-china-verify/">how to verify a Sedex-audited factory</a>.</p>
"""


def main():
    if not os.path.isfile(CERTS):
        print("missing certifications page")
        return 1
    s = io.open(CERTS, encoding="utf-8").read()
    before = s

    if "Verification references" not in s:
        anchor = '<p class="note"><strong>Why this section exists:</strong>'
        if anchor in s:
            s = s.replace(anchor, BLOCK + anchor, 1)
            print("verification references block added")
        else:
            print("WARNING: anchor not found")
    else:
        print("block already present")

    if s != before:
        io.open(CERTS, "w", encoding="utf-8", newline="\n").write(s)
        print("certifications page bytes:", len(s))

    # sitemap lastmod for certs page + sedex article
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if os.path.isfile(SITEMAP):
        sm = io.open(SITEMAP, encoding="utf-8").read()
        for rel in ("/factory-certifications/", "/blog/sedex-audited-factory-china-verify/"):
            sm, n = re.subn(r'(<loc>https://zuoyugarment\.com%s</loc>\s*<lastmod>)([^<]*)(</lastmod>)'
                            % re.escape(rel), lambda m: m.group(1) + today + m.group(3), sm, count=1)
            if n:
                print("lastmod bumped:", rel)
        io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)

    # verify
    t = io.open(CERTS, encoding="utf-8").read()
    print("ZC/ZS/ZAA on certs page:", t.count("ZC5000099737"), t.count("ZS1000118641"),
          t.count("ZAA600231250"))
    bad = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            json.loads(m.group(1))
        except Exception as exc:                            # noqa: BLE001
            bad.append(str(exc)[:40])
    print("JSON-LD:", bad if bad else "valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
