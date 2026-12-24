# -*- coding: utf-8 -*-
"""
P8: small tails from the P7 review (2026-12-24).
1. "30%%" -> "30%" in the small-brands and low-moq form bullets (plus pre-existing "100%%" CSS typo
   on the tools pages and the ES size chart).
2. "start lowest" fixed: shorts (12.50-14.50) are the lowest band, then women's jeans (13.97-19.12).
3. Sedex article: contextual body links to /private-label/ and /low-moq-denim-manufacturer/,
   plus private-label in the end list.
4. Home Jeans card: women's 13.97-19.12 (upper bound added).
5. Day wording standardised: garment sample splits = "working days" everywhere; trim mould/sample
   = "5-7 working days"; small-brands FAQ/meta and DMC sampling rows brought in line.
6. low-moq end list: renamed the blog item so it cannot be mistaken for a self-link.
"""
import datetime
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
LOG = []
TODAY = "2026-12-24"


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label=""):
    t = rd(rel)
    if old not in t:
        LOG.append("MISSING %-40s %s" % (rel, (label or old)[:56].replace("\n", " ")))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok      %-40s %s" % (rel, (label or old)[:50]))
    return 1


def main():
    # ---------- 1. double percent
    for rel in ("denim-manufacturer-for-small-brands/index.html", "low-moq-denim-manufacturer/index.html"):
        rep(rel, "the 30%% deposit; 30/70, FOB Shenzhen", "the 30% deposit; 30/70, FOB Shenzhen", "30%% -> 30%")
    for rel in ("tools/index.html", "tools/denim-size-chart/index.html", "es/tabla-de-tallas-vaquero/index.html"):
        t = rd(rel)
        if "100%%" in t:
            wr(rel, t.replace("100%%", "100%"))
            LOG.append("ok      %-40s 100%% -> 100%% (CSS typo)" % rel)

    # ---------- 2. lowest band
    for rel in ("index.html", "private-label/index.html"):
        rep(rel,
            "women's jeans start lowest at USD 13.97; shirts sit at 14.80&ndash;18.80",
            "shorts start lowest at USD 12.50&ndash;14.50, then women's jeans at USD 13.97&ndash;19.12; shirts sit at 14.80&ndash;18.80",
            "lowest band: shorts -> women's jeans")
    rep("low-moq-denim-manufacturer/index.html",
        "Women's jeans start lowest at USD 13.97; shirts sit at 14.80&ndash;18.80",
        "Shorts start lowest at USD 12.50&ndash;14.50, then women's jeans at USD 13.97; shirts sit at 14.80&ndash;18.80",
        "low-moq note lowest band")

    # ---------- 3. Sedex inline links + end list
    rep("blog/sedex-audited-factory-china-verify/index.html",
        "If a supplier cannot produce both, the audit is a marketing asset rather than a management system.</p>",
        "If a supplier cannot produce both, the audit is a marketing asset rather than a management system.</p>\n"
        "<p>If you are assembling a first range while you check the audit: <a href=\"/private-label/\">private label</a> covers the labels, patches, hangtags and packaging, and <a href=\"/low-moq-denim-manufacturer/\">low MOQ denim manufacturing</a> covers the 150-piece minimum, price bands and timeline.</p>",
        "Sedex inline links")
    rep("blog/sedex-audited-factory-china-verify/index.html",
        '<li><a href="/low-moq-denim-manufacturer/">Low MOQ denim manufacturing</a> &mdash; what a first order at 150 pieces costs and how long it takes</li>',
        '<li><a href="/low-moq-denim-manufacturer/">Low MOQ denim manufacturing</a> &mdash; what a first order at 150 pieces costs and how long it takes</li>\n'
        '        <li><a href="/private-label/">Private label</a> &mdash; labels, patches, hangtags and packaging</li>',
        "Sedex list private label")

    # ---------- 4. home jeans card upper bound
    rep("index.html",
        "<b>Women's from USD 13.97 · Men's USD 18–26</b> / pc · MOQ 150",
        "<b>Women's USD 13.97–19.12 · Men's USD 18–26</b> / pc · MOQ 150",
        "home jeans card upper bound")

    # ---------- 5. day wording (all pages)
    n = {"5&ndash;7 days": 0, "5-7 days": 0, "7-10 days": 0, "15-20 days": 0, "7&ndash;10 days": 0,
         "15&ndash;20 days": 0, "15&ndash;20 new wash": 0}
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        o = t
        t = t.replace("5&ndash;7 days", "5&ndash;7 working days")
        t = t.replace("5-7 days", "5-7 working days")
        t = t.replace("5&ndash;7 day</strong>", "5&ndash;7 working-day</strong>")
        t = t.replace("7-10 days", "7-10 working days")
        t = t.replace("15-20 days", "15-20 working days")
        t = t.replace("7&ndash;10 days", "7&ndash;10 working days")
        t = t.replace("15&ndash;20 days", "15&ndash;20 working days")
        t = t.replace("15&ndash;20 new wash", "15&ndash;20 working days new wash")
        t = t.replace("for a simple sample or 15-20 with a new wash", "for a simple sample or 15-20 working days with a new wash")
        if t != o:
            io.open(f, "w", encoding="utf-8", newline="\n").write(t)
            n["5&ndash;7 days"] += 1
    LOG.append("ok      day wording: files touched %d" % n["5&ndash;7 days"])

    # ---------- 6. low-moq where-next blog label
    rep("low-moq-denim-manufacturer/index.html",
        '<li><a href="/blog/low-moq-denim-manufacturing-150-pieces/">Low MOQ denim at 150 pieces</a> &mdash; what is realistic</li>',
        '<li><a href="/blog/low-moq-denim-manufacturing-150-pieces/">Low MOQ guide: what 150 pieces buys (blog)</a> &mdash; what is realistic</li>',
        "low-moq list: blog label")

    # ---------- sitemap timestamp
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    wr("sitemap.xml", sm)
    LOG.append("ok      sitemap lastmod -> %s (%d)" % (now, k))

    print("\n".join(LOG))
    print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))

    # ---------- verify
    pages = glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
    allt = {f: io.open(f, encoding="utf-8", errors="ignore").read() for f in pages}
    print("\n-- checks --")
    print("30%% (non-CSS) left:", [os.path.relpath(f, ROOT) for f, t in allt.items() if re.search(r"30%%", t)])
    print("'start lowest' contexts:")
    for f, t in allt.items():
        for m in re.finditer(r"[Ww]omen's jeans start lowest|shorts start lowest|Shorts start lowest", t):
            print("   ", os.path.relpath(f, ROOT), "::", re.sub(r"\s+", " ", t[max(0, m.start() - 80):m.start() + 110])[:190])
            break
    print("home jeans card:", "Women's USD 13.97–19.12 · Men's USD 18–26" in allt[os.path.join(ROOT, "index.html")])
    sd = allt[os.path.join(ROOT, "blog", "sedex-audited-factory-china-verify", "index.html")]
    print("sedex private-label body link:", 'href="/private-label/">private label</a>' in sd,
          "| low-moq body link:", 'href="/low-moq-denim-manufacturer/">low MOQ denim manufacturing</a>' in sd)
    bad = []
    for f, t in allt.items():
        for pat in ("5&ndash;7 days", "5-7 days", "7-10 days", "15-20 days", "7&ndash;10 days", "15&ndash;20 days"):
            if pat in t:
                bad.append((os.path.relpath(f, ROOT), pat))
    print("day-wording leftovers:", bad if bad else "none")
    for f in ("jeans/index.html", "denim-manufacturer-china/index.html", "denim-manufacturer-for-small-brands/index.html",
              "low-moq-denim-manufacturer/index.html", "private-label/index.html", "faq/index.html"):
        t = allt[os.path.join(ROOT, f)]
        for m in list(re.finditer(r"7-10 working days|15-20 working days|5-7 working days|5&ndash;7 working days", t))[:2]:
            print("  ", f, "::", re.sub(r"\s+", " ", t[max(0, m.start() - 60):m.start() + 70])[:150])
    lm = allt[os.path.join(ROOT, "low-moq-denim-manufacturer", "index.html")]
    body = lm[lm.find("<main"):lm.find("</main>")]
    print("low-moq self hrefs in main:", len(re.findall(r'href="/low-moq-denim-manufacturer/"', body)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
