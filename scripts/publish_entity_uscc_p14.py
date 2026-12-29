# -*- coding: utf-8 -*-
"""
P14: entity / verification trust patch (after the 2026-12-29 ChatGPT answers).

ChatGPT (12-29) correctly read About + Capabilities, but:
  - it said the USCC / business licence is not published, only "on request";
  - it listed the F2F interview as "website claims / article not located";
  - it used old third-party listings (Shaxi, >100 workers, 20,000 sq ft) that
    conflict with the current 2,300 m2 / 2,300 m2, four-line, 62-staff Dayong site.

This patch (no new claims, only facts already established):
  1. /about/ "Registered entity" table: publish Unified Social Credit Code
     91442000MA53513Q09 (also public on Tianyancha), move "Business licence" to
     "Copy shared on request for vendor onboarding"; add "62 staff".
  2. /about/ In the press: exact date (published 15 December 2026) and a link to
     the lightweight F2F print view (24 KB, plain HTML).
  3. Organization JSON-LD on / and /about/: add taxID 91442000MA53513Q09.
  4. Footer on all 50 HTML pages + privacy-policy body: publish the USCC instead
     of "shared on request".
  5. llms.txt: add USCC + business licence, add ES/FR landing pages, add F2F print
     view + exact date, fix the outdated "Samples 10-15 days / USD 100" header and
     sampling-guide line to the canonical USD 45 (7-10 wd) / USD 100 (15-20 wd),
     bump Last updated.
  6. sitemap: 50 URLs unchanged; lastmod bumped on all (footer text changed).

Still pending (needs Jon's confirmation): whether/how to add a Shaxi -> Dayong
history note, and updating the old Alibaba / directory copy.
"""
import datetime
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
LOG = []
USCC = "91442000MA53513Q09"
ABOUT = "about/index.html"
HOME = "index.html"


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label=""):
    t = rd(rel)
    n = t.count(old)
    if n != 1:
        LOG.append("MISSING(%d) %-40s %s" % (n, rel, (label or old)[:46]))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok         %-40s %s" % (rel, (label or old)[:46]))
    return 1


def main():
    # ---------- 1. About table: USCC + business licence + 62 staff
    rep(ABOUT,
        "          <tr><th>Business registration no.</th><td>Shared on request for vendor onboarding</td></tr>",
        "          <tr><th>Unified Social Credit Code (USCC)</th><td>91442000MA53513Q09</td></tr>\n"
        "          <tr><th>Business licence</th><td>Copy shared on request for vendor onboarding</td></tr>",
        "about table: publish USCC")
    rep(ABOUT,
        "<tr><th>Team</th><td>Production, sample room, laundry and QC staff, all on site</td></tr>",
        "<tr><th>Team</th><td>62 staff across production, sample room, laundry and QC, all on site</td></tr>",
        "about table: 62 staff")

    # ---------- 2. About In the press: exact date + print view
    rep(ABOUT,
        "<strong>Fibre2Fashion &mdash; Industry Speak, December 2026.</strong>",
        "<strong>Fibre2Fashion &mdash; Industry Speak, published 15 December 2026.</strong>",
        "about press: exact date")
    rep(ABOUT,
        "Read the interview on Fibre2Fashion &rarr;</a></p>",
        'Read the interview on Fibre2Fashion &rarr;</a> &middot; '
        '<a href="https://www.fibre2fashion.com/interviews/printinterview.aspx?Id=14559&amp;sectionType=industry-speak" '
        'target="_blank" rel="noopener">Print view</a></p>',
        "about press: print view link")

    # ---------- 3. Organization JSON-LD taxID (home + about)
    rep(HOME,
        '   "legalName": "中山市佐誉服饰有限公司",\n   "url": "https://zuoyugarment.com/",',
        '   "legalName": "中山市佐誉服饰有限公司",\n   "taxID": "91442000MA53513Q09",\n   "url": "https://zuoyugarment.com/",',
        "home schema: taxID")
    rep(ABOUT,
        ' "legalName": "中山市佐誉服饰有限公司"\n}</script>',
        ' "legalName": "中山市佐誉服饰有限公司",\n "taxID": "91442000MA53513Q09"\n}</script>',
        "about schema: taxID")

    # ---------- 4. footer on all pages + privacy body
    old_foot = "Registered in Zhongshan, Guangdong, China · Business registration number shared on request."
    new_foot = "Registered in Zhongshan, Guangdong, China · Unified Social Credit Code 91442000MA53513Q09."
    changed_pages = 0
    changed_hits = 0
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "scripts")]
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            t = io.open(p, encoding="utf-8", errors="ignore").read()
            c = t.count(old_foot)
            if c:
                io.open(p, "w", encoding="utf-8", newline="\n").write(t.replace(old_foot, new_foot))
                changed_pages += 1
                changed_hits += c
    LOG.append("ok         footer USCC in %d pages (%d hits)" % (changed_pages, changed_hits))
    rep("privacy-policy/index.html",
        "Dayong Town, Zhongshan, Guangdong, China. Business registration number shared on request. Contact for privacy matters:",
        "Dayong Town, Zhongshan, Guangdong, China. Unified Social Credit Code 91442000MA53513Q09. Contact for privacy matters:",
        "privacy body: USCC")

    # ---------- 5. llms.txt
    LLMS = "llms.txt"
    rep(LLMS,
        "- Chinese legal name: 中山市佐誉服饰有限公司\n- LinkedIn (co-founder Jon Jiang): https://www.linkedin.com/in/zuoyugarment/",
        "- Chinese legal name: 中山市佐誉服饰有限公司\n"
        "- Unified Social Credit Code (USCC): 91442000MA53513Q09\n"
        "- Business licence: copy shared on request for vendor onboarding\n"
        "- LinkedIn (co-founder Jon Jiang): https://www.linkedin.com/in/zuoyugarment/",
        "llms: USCC + business licence")
    rep(LLMS,
        "(Fibre2Fashion, December 2026)",
        "(Fibre2Fashion, published 15 December 2026)",
        "llms: exact interview date")
    rep(LLMS,
        "Samples in 10-15 days at USD 100 per style (credited against the bulk invoice).",
        "Samples: USD 45 for a simple style (7-10 working days) or USD 100 where a new wash, print or embroidery is developed (15-20 working days); the first sample per style is credited against the bulk invoice.",
        "llms: canonical sample terms")
    rep(LLMS,
        "- [Denim sampling timeline and costs](https://zuoyugarment.com/blog/denim-sampling-timeline/): 10-15 days, USD 100 credited, and the three input failures that send a sample back.",
        "- [Denim sampling timeline and costs](https://zuoyugarment.com/blog/denim-sampling-timeline/): 7-10 working days for a simple style or 15-20 with a new wash; USD 45 or USD 100, first sample credited; and the three input failures that send a sample back.",
        "llms: sampling guide description")
    rep(LLMS,
        "- [Combien pèse un jean ?](https://zuoyugarment.com/fr/combien-pese-un-jean/) : guide en français - poids par taille et par tissu, en grammes et en livres.",
        "- [Combien pèse un jean ?](https://zuoyugarment.com/fr/combien-pese-un-jean/) : guide en français - poids par taille et par tissu, en grammes et en livres.\n"
        "- [Fabricant de jeans en marque privée](https://zuoyugarment.com/fr/fabricant-de-jeans-marque-privee/): page en français - MOQ 150 par modèle et coloris, prix FOB Shenzhen, échantillons et délais.",
        "llms: FR landing page")
    rep(LLMS,
        "- [¿Cuánto pesa un pantalón vaquero?](https://zuoyugarment.com/es/cuanto-pesa-un-pantalon-vaquero/): guía en español - peso por talla y por tejido, en gramos y libras.",
        "- [¿Cuánto pesa un pantalón vaquero?](https://zuoyugarment.com/es/cuanto-pesa-un-pantalon-vaquero/): guía en español - peso por talla y por tejido, en gramos y libras.\n\n"
        "- [Fabricante de jeans de marca privada](https://zuoyugarment.com/es/fabricante-de-jeans-marca-privada/): página en español - MOQ 150 por modelo y color, precios FOB Shenzhen, muestras y plazos.",
        "llms: ES landing page")
    rep(LLMS,
        "- [Fibre2Fashion interview: Jon Jiang, Co-founder](https://www.fibre2fashion.com/interviews/industry-speak/zhongshan-zuoyu-garment-co-ltd/jon-jiang/14559/) - Industry Speak, December 2026. Covers small-batch denim, in-house washing and 150-piece order costs.",
        "- [Fibre2Fashion interview: Jon Jiang, Co-founder](https://www.fibre2fashion.com/interviews/industry-speak/zhongshan-zuoyu-garment-co-ltd/jon-jiang/14559/) - Industry Speak, published 15 December 2026. Covers small-batch denim, in-house washing and 150-piece order costs.\n"
        "- [Fibre2Fashion interview — print view](https://www.fibre2fashion.com/interviews/printinterview.aspx?Id=14559&sectionType=industry-speak) - plain-HTML print version of the same interview.",
        "llms: press print view")
    today = datetime.date.today().isoformat()
    rep(LLMS, "Last updated: 2026-12-17", "Last updated: " + today, "llms: Last updated")

    # ---------- 6. sitemap lastmod (all pages; URL count unchanged)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    wr("sitemap.xml", sm)
    LOG.append("ok         sitemap: %d urls, lastmod %s (%d)" % (sm.count("<loc>"), now, k))

    print("\n".join(LOG))
    print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))

    # ---------- verify
    print("\n-- checks --")
    print("footer pages changed:", changed_pages, "| old footer left:", sum(
        io.open(os.path.join(r, f), encoding="utf-8", errors="ignore").read().count(old_foot)
        for r, d, fs in os.walk(ROOT) if ".git" not in r for f in fs if f.endswith(".html")))
    about = rd(ABOUT)
    print("about USCC row:", "Unified Social Credit Code (USCC)</th><td>91442000MA53513Q09" in about,
          "| licence row:", "Business licence</th><td>Copy shared on request" in about,
          "| 62 staff:", "62 staff across production" in about)
    print("about press date:", "published 15 December 2026" in about,
          "| print link:", "printinterview.aspx?Id=14559&amp;sectionType=industry-speak" in about)
    for name, rel in (("home", HOME), ("about", ABOUT)):
        t = rd(rel)
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
        ok, taxid = False, None
        for b in blocks:
            try:
                d = json.loads(b)
            except Exception:
                continue
            nodes = d.get("@graph", [d]) if isinstance(d, dict) else []
            for n in nodes:
                if isinstance(n, dict) and n.get("@type") == "Organization":
                    if n.get("taxID"):
                        ok, taxid = True, n.get("taxID")
        print("%s JSON-LD valid, Organization taxID=%s (%s)" % (name, taxid, ok))
    ll = rd(LLMS)
    print("llms USCC:", USCC in ll, "| ES landing:", "es/fabricante-de-jeans-marca-privada/" in ll,
          "| FR landing:", "fr/fabricant-de-jeans-marque-privee/" in ll,
          "| print view:", "printinterview.aspx" in ll)
    print("llms outdated 10-15 sample text left:", "Samples in 10-15 days" in ll or "10-15 days, USD 100" in ll)
    print("llms Last updated:", re.findall(r"Last updated: ([0-9-]+)", ll))
    print("privacy body USCC:", "Unified Social Credit Code 91442000MA53513Q09. Contact for privacy" in rd("privacy-policy/index.html"))
    print("sitemap urls:", rd("sitemap.xml").count("<loc>"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
