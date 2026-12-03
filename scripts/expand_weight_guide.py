# -*- coding: utf-8 -*-
"""
Turn /blog/denim-weight-guide/ into the page that answers "how much do jeans weigh".

Search Console shows this one article collecting 55 impressions in three days across
eight phrasings ("how much do jeans weigh", "how much do blue jeans weigh",
"how many pounds are jeans" at position 8, "10 oz denim"...) while sitting at
average position 26. The article answers the question in one paragraph and then moves
on. This adds the two tables those searchers want: weight by size and weight by fabric,
plus the freight consequence.
"""
import io
import json
import os
import re
import sys

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "blog", "denim-weight-guide", "index.html")

STYLE = """<style>
  .wt-table{width:auto;max-width:100%;border-collapse:collapse;margin:1rem 0 1.6rem}
  .wt-table caption{caption-side:top;text-align:left;font-size:.82rem;color:#666;padding:.2rem 0 .55rem}
  .wt-table th,.wt-table td{padding:.42rem .7rem;border-bottom:1px solid #e3e3dd;text-align:left;white-space:nowrap;font-size:.9rem;font-variant-numeric:tabular-nums}
  .wt-table tbody th{font-weight:600}
</style>
"""

BLOCK = """<h2>How much do jeans weigh at each size?</h2>
<p>The same 12-13 oz fabric gives a different figure at every waist size, because there is more cloth in a W38 than a W28. These are finished garment weights for our standard five-pocket block, weighed after wash:</p>
<table class="wt-table">
  <caption>Finished jeans, 12-13 oz denim, after wash.</caption>
  <tbody>
    <tr><th>Size</th><th>Waist (cm)</th><th>Garment weight</th><th>In pounds</th></tr>
    <tr><th>W28</th><td>71&ndash;73</td><td>580&ndash;630 g</td><td>1.3&ndash;1.4 lb</td></tr>
    <tr><th>W30</th><td>76&ndash;78</td><td>610&ndash;660 g</td><td>1.35&ndash;1.45 lb</td></tr>
    <tr><th>W32</th><td>81&ndash;83</td><td>640&ndash;690 g</td><td>1.4&ndash;1.5 lb</td></tr>
    <tr><th>W34</th><td>86&ndash;88</td><td>670&ndash;720 g</td><td>1.5&ndash;1.6 lb</td></tr>
    <tr><th>W36</th><td>91&ndash;93</td><td>700&ndash;760 g</td><td>1.55&ndash;1.65 lb</td></tr>
    <tr><th>W38</th><td>96&ndash;98</td><td>730&ndash;790 g</td><td>1.6&ndash;1.75 lb</td></tr>
    <tr><th>W40</th><td>101&ndash;103</td><td>760&ndash;830 g</td><td>1.7&ndash;1.8 lb</td></tr>
  </tbody>
</table>
<h2>How much does the fabric weight change it?</h2>
<p>More than the size does. The same cut in two fabrics differs by roughly a third, which is why the weight of the cloth - not the style - is the number to ask a factory for:</p>
<table class="wt-table">
  <caption>One five-pocket block at a 32-inch waist, by fabric weight.</caption>
  <tbody>
    <tr><th>Fabric</th><th>g/m&sup2;</th><th>Garment weight</th><th>In pounds</th></tr>
    <tr><th>8 oz</th><td>271</td><td>420&ndash;470 g</td><td>0.9&ndash;1.0 lb</td></tr>
    <tr><th>10 oz</th><td>339</td><td>520&ndash;580 g</td><td>1.15&ndash;1.3 lb</td></tr>
    <tr><th>12 oz</th><td>407</td><td>620&ndash;680 g</td><td>1.35&ndash;1.5 lb</td></tr>
    <tr><th>14 oz</th><td>475</td><td>720&ndash;790 g</td><td>1.6&ndash;1.75 lb</td></tr>
    <tr><th>16 oz</th><td>543</td><td>820&ndash;900 g</td><td>1.8&ndash;2.0 lb</td></tr>
  </tbody>
</table>
<p>This is where weight stops being a hand-feel decision and becomes a cost line. A 1,500-piece order of 14 oz jeans weighs about 1.1 tonnes before the cartons; the same order in 10 oz is under a tonne. Carton count, container fill and freight per piece all move with it &mdash; the <a href="/tools/#carton">carton and container tool</a> turns that into a number per piece. For the measurements behind each size, see the <a href="/tools/denim-size-chart/">denim size chart</a>.</p>
"""


def main():
    if not os.path.isfile(PAGE):
        print("missing", PAGE)
        return 1
    s = io.open(PAGE, encoding="utf-8").read()
    before = s

    # style
    if "wt-table" not in s:
        s = s.replace("</head>", STYLE + "</head>", 1)

    # content block, before the existing weight table section
    if "How much do jeans weigh at each size?" not in s:
        anchor = "<h2>The weights we run, and what they are for</h2>"
        if anchor in s:
            s = s.replace(anchor, BLOCK + anchor, 1)
            print("weight tables inserted")
        else:
            print("WARNING: anchor not found")

    if s != before:
        io.open(PAGE, "w", encoding="utf-8", newline="\n").write(s)
        print("page updated | bytes:", len(s))
    else:
        print("page unchanged")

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
    print("h2 count:", len(re.findall(r"<h2", t)))
    print("wt tables:", t.count('class="wt-table"'))
    print("links to tools:", t.count('href="/tools/#carton"'), t.count('href="/tools/denim-size-chart/"'))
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
