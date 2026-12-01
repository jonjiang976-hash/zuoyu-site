# -*- coding: utf-8 -*-
"""
Two micro-optimisations aimed at queries the site already ranks for but does not win.

1. /blog/denim-shrinkage-explained/ ranks ~6 for "do denim shirts shrink" with 37
   impressions and zero clicks - the title does not contain the words people search.
2. /tools/denim-size-chart/ already shows for "denim size guide" (74) and
   "size 8 jeans in inches" (26); adding the phrase and a direct answer targets both.
"""
import io
import json
import os
import re
import sys

ROOT = os.getcwd()
SHRINK = os.path.join(ROOT, "blog", "denim-shrinkage-explained", "index.html")
SIZECHART = os.path.join(ROOT, "tools", "denim-size-chart", "index.html")

NEW_TITLE = "Do Denim Shirts Shrink? Denim Shrinkage Explained | Zuoyu"
NEW_DESC = ("Do denim shirts shrink? Yes - 2-3% in length on the first wash. How denim "
            "shrinkage is measured, the numbers to put in a tech pack, and how we cut for it.")

SIZE_SECTION = """  <section><div class="wrap">
    <h2>What is size 8 jeans in inches?</h2>
    <p>In our women's blocks, <strong>US 8 is EU 40, UK 12 and JP 13</strong>: waist 74&ndash;76 cm, hip 100&ndash;102 cm. In inches that is roughly a <strong>29&ndash;30 inch waist</strong> and a <strong>39&ndash;40 inch hip</strong>.</p>
    <p>If a label gives a single inch number for jeans, it is the waist in inches &mdash; not the US size. A US 8 is not eight inches of anything. That is why the same woman can be a US 8 in one brand and a US 10 in another: the number is a market code, while the inch figure is a measurement.</p>
    <table class="fact-table size-table" style="margin-top:1rem">
      <caption>The four size systems side by side, at the sizes people ask about most.</caption>
      <tbody>
        <tr><th>US</th><th>EU</th><th>UK</th><th>JP</th><th>Waist (cm)</th><th>Waist (in)</th><th>Hip (cm)</th><th>Hip (in)</th></tr>
        <tr><th>US 4</th><td>36</td><td>8</td><td>9</td><td>66&ndash;68</td><td>26&ndash;27</td><td>92&ndash;94</td><td>36&ndash;37</td></tr>
        <tr><th>US 6</th><td>38</td><td>10</td><td>11</td><td>70&ndash;72</td><td>27.5&ndash;28.5</td><td>96&ndash;98</td><td>38&ndash;38.5</td></tr>
        <tr><th>US 8</th><td>40</td><td>12</td><td>13</td><td>74&ndash;76</td><td>29&ndash;30</td><td>100&ndash;102</td><td>39.5&ndash;40</td></tr>
        <tr><th>US 10</th><td>42</td><td>14</td><td>15</td><td>78&ndash;80</td><td>30.5&ndash;31.5</td><td>104&ndash;106</td><td>41&ndash;41.5</td></tr>
        <tr><th>US 12</th><td>44</td><td>16</td><td>17</td><td>82&ndash;84</td><td>32&ndash;33</td><td>108&ndash;110</td><td>42.5&ndash;43</td></tr>
      </tbody>
    </table>
  </div></section>

"""


def main():
    changed = []

    # ---------------- shrinkage article title ----------------
    if os.path.isfile(SHRINK):
        s = io.open(SHRINK, encoding="utf-8").read()
        before = s
        s = s.replace("<title>Denim Shrinkage Explained | Zuoyu Garment</title>",
                      "<title>%s</title>" % NEW_TITLE, 1)
        s = s.replace('<meta property="og:title" content="Denim Shrinkage Explained">',
                      '<meta property="og:title" content="Do Denim Shirts Shrink? Denim Shrinkage Explained">', 1)
        s = re.sub(r'<meta name="description" content="Why denim shrinks[^"]*">',
                   '<meta name="description" content="%s">' % NEW_DESC, s, count=1)
        if s != before:
            io.open(SHRINK, "w", encoding="utf-8", newline="\n").write(s)
            changed.append("blog/denim-shrinkage-explained/")
            print("title + description updated")
    else:
        print("missing shrinkage page")

    # ---------------- size chart: size-8 answer + size guide phrase ----------------
    if os.path.isfile(SIZECHART):
        s = io.open(SIZECHART, encoding="utf-8").read()
        before = s
        if "size 8 jeans in inches" not in s.lower():
            anchor = '  <section><div class="wrap">\n    <h2>How to measure</h2>'
            if anchor in s:
                s = s.replace(anchor, SIZE_SECTION + anchor, 1)
                print("size-8 answer section added")
            else:
                print("WARNING: how-to-measure anchor not found")
        # mention "denim size guide" once in the lede
        lede_old = ('Body measurements in centimetres for six garment categories, graded from our base blocks.')
        lede_new = ('The denim size guide we grade from: body measurements in centimetres for six garment categories.')
        if lede_old in s:
            s = s.replace(lede_old, lede_new, 1)
            print("lede now names the denim size guide")
        if s != before:
            io.open(SIZECHART, "w", encoding="utf-8", newline="\n").write(s)
            changed.append("tools/denim-size-chart/")
    else:
        print("missing size chart page")

    print("pages changed:", changed)

    # ---------------- sitemap lastmod ----------------
    import datetime
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    sm_path = os.path.join(ROOT, "sitemap.xml")
    if os.path.isfile(sm_path):
        sm = io.open(sm_path, encoding="utf-8").read()
        for rel in ("/blog/denim-shrinkage-explained/", "/tools/denim-size-chart/"):
            sm, n = re.subn(r'(<loc>https://zuoyugarment\.com%s</loc>\s*<lastmod>)([^<]*)(</lastmod>)'
                            % re.escape(rel),
                            lambda m: m.group(1) + today + m.group(3), sm, count=1)
            if n:
                print("lastmod bumped:", rel)
        io.open(sm_path, "w", encoding="utf-8", newline="\n").write(sm)

    # ---------------- verify ----------------
    if os.path.isfile(SHRINK):
        s = io.open(SHRINK, encoding="utf-8").read()
        t = re.search(r"<title>(.*?)</title>", s).group(1)
        d = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
        print("\nshrinkage title (%d): %s" % (len(t), t))
        print("shrinkage desc  (%d): %s" % (len(d), d))
    if os.path.isfile(SIZECHART):
        s = io.open(SIZECHART, encoding="utf-8").read()
        print("size chart: has size-8 section:", "size 8 jeans in inches" in s.lower(),
              "| has 'denim size guide':", "denim size guide" in s.lower(),
              "| h2 count:", len(re.findall(r"<h2", s)))
        bad = []
        for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                json.loads(blk)
            except Exception as exc:                            # noqa: BLE001
                bad.append(str(exc)[:50])
        print("size chart JSON-LD:", bad if bad else "valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
