# -*- coding: utf-8 -*-
"""
P16 (v2, 2027-01-02): add official social links (Instagram + LinkedIn + Facebook).

User-confirmed accounts:
  Instagram: https://www.instagram.com/zuoyugarment/
  LinkedIn:  https://www.linkedin.com/in/zuoyugarment/ (Jon Jiang)
  Facebook:  https://www.facebook.com/zuoyugarment   (company Page confirmed 2027-01-02)

Changes:
  1. Every content page footer (50 pages): after the Made-in-China storefront link add
     Instagram, LinkedIn and Facebook links (rel="noopener me"). Idempotent: existing
     social lines immediately after the storefront link are removed and re-inserted in
     the canonical order, so it can run on top of the earlier Instagram+LinkedIn version.
  2. /about/ "Online" table row: Alibaba x2 + Instagram + LinkedIn + Facebook.
  3. Organization JSON-LD sameAs on / and /about/: Alibaba x2, Made-in-China, Instagram,
     LinkedIn, Facebook.
  4. llms.txt: add Instagram + Facebook next to the existing LinkedIn line.
  5. sitemap: 50 URLs unchanged; all lastmod bumped (footer changed on every page).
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
IG = "https://www.instagram.com/zuoyugarment/"
LI = "https://www.linkedin.com/in/zuoyugarment/"
FB = "https://www.facebook.com/zuoyugarment"
SOCIAL = [
    (IG, "Instagram &mdash; @zuoyugarment"),
    (LI, "LinkedIn &mdash; Jon Jiang"),
    (FB, "Facebook &mdash; Zuoyu Garment"),
]
ABOUT = "about/index.html"
HOME = "index.html"
LLMS = "llms.txt"


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def main():
    # ---------------------------------------------------------------- 1. footer
    changed = 0
    missing = []
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "scripts")]
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            rel = os.path.relpath(p, ROOT)
            t = io.open(p, encoding="utf-8", errors="ignore").read()
            lines = t.split("\n")
            idx = None
            for i, line in enumerate(lines):
                if "Made-in-China storefront" in line and "made-in-china.com/showroom/zuoyugarment" in line:
                    idx = i
                    break
            if idx is None:
                if rel not in ("404.html", os.path.join("blog", "moq-sampling-tooling", "index.html")):
                    missing.append(rel)
                continue
            # remove our existing social lines right after the storefront link
            j = idx + 1
            while j < len(lines) and any(u in lines[j] for u in (IG, LI, FB)):
                del lines[j]
            indent = re.match(r"([ \t]*)", lines[idx]).group(1)
            new = [indent + '<li><a href="%s" rel="noopener me">%s</a></li>' % (u, label) for u, label in SOCIAL]
            lines[idx + 1:idx + 1] = new
            io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
            changed += 1
    LOG.append("ok         footer social (IG+LI+FB) written on %d pages" % changed)
    if missing:
        LOG.append("MISSING footer anchor on: %s" % missing[:10])

    # ---------------------------------------------------------------- 2. About Online row
    t = rd(ABOUT)
    row = ('<tr><th>Online</th><td><a href="https://zuoyufashion.en.alibaba.com/" rel="noopener">Alibaba — womenswear</a> · '
           '<a href="https://zuoyumen.en.alibaba.com/" rel="noopener">Alibaba — menswear</a> · '
           '<a href="%s" rel="noopener me">Instagram</a> · <a href="%s" rel="noopener me">LinkedIn</a> · '
           '<a href="%s" rel="noopener me">Facebook</a></td></tr>') % (IG, LI, FB)
    t2, n = re.subn(r"<tr><th>Online</th><td>.*?</td></tr>", row, t, count=1, flags=re.S)
    if n == 1:
        wr(ABOUT, t2)
        LOG.append("ok         about Online row: IG + LI + FB")
    else:
        LOG.append("MISSING about Online row")

    # ---------------------------------------------------------------- 3. sameAs rebuild
    desired = ["https://zuoyufashion.en.alibaba.com/", "https://zuoyumen.en.alibaba.com/",
               "https://www.made-in-china.com/showroom/zuoyugarment", IG, LI, FB]
    pat = re.compile(r'("sameAs": \[\n)(.*?)(\n[ \t]*\])', re.S)
    for rel in (HOME, ABOUT):
        t = rd(rel)
        m = pat.search(t)
        if not m:
            LOG.append("MISSING sameAs block in %s" % rel)
            continue
        old_lines = [x for x in m.group(2).split("\n") if x.strip()]
        old_urls = []
        for line in old_lines:
            mm = re.match(r'\s*"([^"]+)",?\s*$', line)
            if mm:
                old_urls.append(mm.group(1))
        urls = list(desired)
        for u in old_urls:
            if u not in urls:
                urls.append(u)
        indent = re.match(r"([ \t]*)", old_lines[0]).group(1)
        block = ",\n".join('%s"%s"' % (indent, u) for u in urls)
        t2 = t[:m.start()] + m.group(1) + block + m.group(3) + t[m.end():]
        wr(rel, t2)
        LOG.append("ok         %s sameAs: IG + LI + FB" % rel)

    # ---------------------------------------------------------------- 4. llms.txt
    lines = rd(LLMS).split("\n")
    li_idx = next((i for i, l in enumerate(lines) if l.startswith("- LinkedIn (co-founder Jon Jiang):")), None)
    if li_idx is None:
        LOG.append("MISSING llms LinkedIn line")
    else:
        j = li_idx + 1
        while j < len(lines) and (lines[j].startswith("- Instagram:") or lines[j].startswith("- Facebook:")):
            del lines[j]
        lines[li_idx + 1:li_idx + 1] = [
            "- Instagram: https://www.instagram.com/zuoyugarment/",
            "- Facebook: https://www.facebook.com/zuoyugarment",
        ]
        wr(LLMS, "\n".join(lines))
        LOG.append("ok         llms: Instagram + Facebook")

    # ---------------------------------------------------------------- 5. sitemap
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    wr("sitemap.xml", sm)
    LOG.append("ok         sitemap: %d urls, lastmod %s (%d)" % (sm.count("<loc>"), now, k))

    print("\n".join(LOG))
    print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))

    # ---------------------------------------------------------------- checks
    print("\n-- checks --")
    cnt = {"ig": 0, "li": 0, "fb": 0}
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != ".git"]
        for f in files:
            if f.endswith(".html"):
                t = io.open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
                cnt["ig"] += (IG in t)
                cnt["li"] += (LI in t)
                cnt["fb"] += (FB in t)
    print("pages with Instagram: %d | LinkedIn: %d | Facebook: %d" % (cnt["ig"], cnt["li"], cnt["fb"]))
    home = rd(HOME); about = rd(ABOUT); llms = rd(LLMS)
    for name, t in (("home", home), ("about", about)):
        seg = t[t.find('"sameAs"'):t.find('"sameAs"') + 900]
        print("%s sameAs IG/LI/FB: %s %s %s" % (name, IG in seg, LI in seg, FB in seg))
    print("about Online row IG/LI/FB:", all(x in about for x in (IG, LI, FB)) and "Facebook</a>" in about)
    print("llms IG/LI/FB:", IG in llms, LI in llms, FB in llms)
    for rel in (HOME, ABOUT):
        t = rd(rel); ok = True
        for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            try:
                json.loads(b)
            except Exception:
                ok = False
        print("%s JSON-LD valid: %s" % (rel, ok))
    for rel in (HOME, "jeans/index.html", "es/fabricante-de-jeans-marca-privada/index.html"):
        t = rd(rel)
        i = t.find("Instagram &mdash; @zuoyugarment")
        print(rel, "footer:", re.sub(r"\s+", " ", t[i - 50:i + 470])[:380])
    print("sitemap urls:", rd("sitemap.xml").count("<loc>"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
