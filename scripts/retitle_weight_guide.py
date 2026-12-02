# -*- coding: utf-8 -*-
"""
Retitle the denim weight guide to match the question people actually type.

Search Console (last 3 days): 22 impressions at average position 26.5 with zero
clicks. The queries are "how much does a pair of jeans weigh" (23) and "how much do
jeans weigh" (24) - the title never used that phrasing.

Same play as the shrinkage article, which moved from 11 to 4.5 after its retitle.
"""
import io
import json
import os
import re
import sys

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "blog", "denim-weight-guide", "index.html")

NEW_TITLE = "Denim Weight: How Much Do Jeans Weigh? 10-16 oz | Zuoyu"
NEW_DESC = ("A pair of jeans in 12-14 oz denim weighs about 600-800 g. What 10, 12, 14 and "
            "16 oz fabric changes for drape, shrinkage and wash - a factory guide from Zuoyu.")
OG_TITLE = "Denim Weight: How Much Do Jeans Weigh? 10-16 oz"


def main():
    if not os.path.isfile(PAGE):
        print("missing", PAGE)
        return 1
    s = io.open(PAGE, encoding="utf-8").read()
    before = s

    old_title = re.search(r"<title>(.*?)</title>", s).group(1)
    s = s.replace("<title>%s</title>" % old_title, "<title>%s</title>" % NEW_TITLE, 1)

    # og:title / twitter:title
    s = re.sub(r'<meta property="og:title" content="[^"]*">',
               '<meta property="og:title" content="%s">' % OG_TITLE, s, count=1)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">',
               '<meta name="twitter:title" content="%s">' % OG_TITLE, s, count=1)

    # meta description
    s = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % NEW_DESC, s, count=1)

    if s != before:
        io.open(PAGE, "w", encoding="utf-8", newline="\n").write(s)
        print("weight guide retitled")
        print("  old title:", old_title)
        print("  new title:", NEW_TITLE, "(%d chars)" % len(NEW_TITLE))
        print("  new desc (%d chars): %s" % (len(NEW_DESC), NEW_DESC))
    else:
        print("nothing changed - check the markup")

    # lastmod
    import datetime
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    sm_path = os.path.join(ROOT, "sitemap.xml")
    if os.path.isfile(sm_path):
        sm = io.open(sm_path, encoding="utf-8").read()
        sm, n = re.subn(r'(<loc>https://zuoyugarment\.com/blog/denim-weight-guide/</loc>\s*<lastmod>)([^<]*)(</lastmod>)',
                        lambda m: m.group(1) + today + m.group(3), sm, count=1)
        if n:
            io.open(sm_path, "w", encoding="utf-8", newline="\n").write(sm)
            print("lastmod bumped ->", today)

    # verify
    t = io.open(PAGE, encoding="utf-8").read()
    print("\ntitle now:", re.search(r"<title>(.*?)</title>", t).group(1))
    print("desc now :", re.search(r'<meta name="description" content="([^"]*)"', t).group(1))
    print("h2 'how much does a pair of jeans weigh':",
          "How much does a pair of jeans weigh?" in t)
    bad = []
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            json.loads(blk)
        except Exception as exc:                                # noqa: BLE001
            bad.append(str(exc)[:50])
    print("JSON-LD:", bad if bad else "valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
