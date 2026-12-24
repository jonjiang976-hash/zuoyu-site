# -*- coding: utf-8 -*-
"""
Weight guide CTR + consistency fix (approved 2026-12-24).

Why: /blog/denim-weight-guide/ gets 473-1,800 impressions a week at position ~8-9 but almost no
clicks, and it carried two conflicting sets of weights (tables say 12-13 oz = 580-830 g across
W28-W40 / 640-690 g at W32; two FAQs + a second table said 780-900 g and a 120-130 kg order).

Changes:
1. Title/meta/OG/H1 now lead with "How much does a pair of jeans weigh?" and mention kg/lbs/size.
2. A "Short answer" with the kg/lb numbers sits at the top of the page.
3. All weight numbers now follow one canonical set (matches the size table, the fabric table and
   the ES/FR/NL translations): 12-13 oz = 580-830 g (1.3-1.8 lb) W28-W40, 640-690 g at W32;
   10 oz = 520-580 g; 14 oz = 720-790 g; 16 oz = 820-900 g; 150 pcs of 12 oz = ~95-105 kg.
4. The duplicate "Fabric weight to finished garment weight" table in the FAQ (which carried the
   conflicting numbers) is removed; the FAQ text points to the two tables above.
5. FAQPage schema answers updated to match; Article headline/description/dateModified updated.
"""
import datetime
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
PAGE = "blog/denim-weight-guide/index.html"
LOG = []


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(t, old, new, label):
    if old not in t:
        LOG.append("MISSING %s" % label)
        return t
    LOG.append("ok      %s" % label)
    return t.replace(old, new, 1)


NEW_TITLE = "How Much Does a Pair of Jeans Weigh? Kg &amp; Lbs by Size | Zuoyu"
NEW_META = ("How much does a pair of jeans weigh? 12\u201313 oz jeans: 580\u2013830 g (1.3\u20131.8 lb) by waist size; "
            "10 oz 520\u2013580 g; 16 oz raw 820\u2013900 g. Denim weight in kg and lb, by size.")
NEW_OG_TITLE = "How Much Does a Pair of Jeans Weigh? Denim Weight in Kg &amp; Lbs"
NEW_OG_DESC = ("How much does a pair of jeans weigh? A factory guide to denim weight: 580\u2013830 g (1.3\u20131.8 lb) "
               "for 12\u201313 oz jeans by size, 520\u2013580 g in 10 oz, 820\u2013900 g in 16 oz.")
NEW_H1 = "How Much Does a Pair of Jeans Weigh? Denim Weight Explained"

ANSWER_OLD = ("<p>Denim weight is measured in ounces per square yard, and it is the first decision that constrains everything after it: "
              "how the garment drapes, how the wash reads, how much it shrinks, and what it costs. For most brands the useful range is "
              "9-14 oz, and the choice should follow the product, not the trend.</p>")
ANSWER_NEW = ("<p><strong>Short answer:</strong> a pair of 12&ndash;13 oz jeans weighs about <strong>580&ndash;830 g "
              "(1.3&ndash;1.8 lb)</strong> across waist sizes W28&ndash;W40 &mdash; around <strong>640&ndash;690 g</strong> "
              "at a 32-inch waist. A 10 oz pair sits at 520&ndash;580 g and a 16 oz raw pair at 820&ndash;900 g. The tables "
              "below break that down by size and by fabric weight.</p>\n        "
              "<p>Denim weight is measured in ounces per square yard, and it is the first decision that constrains everything "
              "after it: how the garment drapes, how the wash reads, how much it shrinks, and what it costs. For most brands "
              "the useful range is 9&ndash;16 oz, and the choice should follow the product, not the trend.</p>")

H2_OLD = ("<p>A pair of jeans in 12-14 oz denim weighs roughly <strong>600-800 g (1.3-1.8 lb)</strong> at a 32-inch waist. "
          "A 10 oz pair sits nearer 500-600 g, and a heavyweight 16 oz raw pair can pass 900 g. The weight of the fabric, not "
          "the style, drives that number: the same cut in 10 oz and 14 oz differs by roughly a third.</p>")
H2_NEW = ("<p>A pair of jeans in 12&ndash;13 oz denim weighs roughly <strong>580&ndash;830 g (1.3&ndash;1.8 lb)</strong> "
          "across waist sizes W28&ndash;W40, and about <strong>640&ndash;690 g</strong> at a 32-inch waist. A 10 oz pair sits "
          "at 520&ndash;580 g, and a heavyweight 16 oz pair at 820&ndash;900 g. The weight of the fabric, not the style, drives "
          "that number: the same cut in 10 oz and 14 oz differs by roughly a third.</p>")

KG_OLD = ("<summary>How much does a pair of jeans weigh in kilograms?</summary><p>About 0.8 to 0.9 kg for men's five-pocket "
          "jeans in 12-13 oz denim, 0.55 to 0.75 kg for women's jeans, and 0.7 to 0.9 kg for a denim jacket. A 150-piece order "
          "of 12 oz jeans therefore weighs roughly 120 to 130 kg of product before cartons.</p></details>")
KG_NEW = ("<summary>How much does a pair of jeans weigh in kilograms?</summary><p>About 0.64 to 0.69 kg for men's five-pocket "
          "jeans in 12&ndash;13 oz denim at a 32-inch waist, and 0.58 to 0.83 kg across sizes W28&ndash;W40. A 10 oz pair is "
          "about 0.52 to 0.58 kg and a 16 oz raw pair 0.82 to 0.90 kg. A 150-piece order of 12 oz jeans therefore weighs roughly "
          "95 to 105 kg of product before cartons. Women's jeans take less cloth and run lighter at the same waist.</p></details>")

TEN_OLD = ("<summary>Does 10 oz denim mean the finished jeans weigh 10 ounces?</summary><p>No. 10 oz is the greige fabric weight "
           "per square yard, not the garment weight. A finished pair made from 10 oz denim weighs roughly 680 to 760 g for a "
           "men's 32 inch waist, and the number moves after washing because the fabric compacts and the leg length shortens.</p></details>")
TEN_NEW = ("<summary>Does 10 oz denim mean the finished jeans weigh 10 ounces?</summary><p>No. 10 oz is the greige fabric weight "
           "per square yard, not the garment weight. A finished pair made from 10 oz denim weighs roughly 520 to 580 g at a "
           "men's 32-inch waist (1.15&ndash;1.3 lb), and the number moves after washing because the fabric compacts and the leg "
           "length shortens.</p></details>")

POUNDS_OLD_START = '<h3>How much do jeans weigh in pounds and kilograms?</h3>'
POUNDS_OLD = """<h3>How much do jeans weigh in pounds and kilograms?</h3>
    <p>A pair of men's five-pocket jeans in 12&ndash;13 oz denim weighs about 800&ndash;900 g, which is 1.75&ndash;2.0 lb. The same style in 10 oz comes in near 700 g (1.5 lb), and in 14&ndash;15 oz near 1,000 g (2.2 lb). Women's jeans of the same waist run 550&ndash;750 g, and a denim jacket runs 700&ndash;900 g. Those figures are cut fabric, not the bolt, and they move by roughly 100 g per wash step because the garment loses length and weight in the laundry.</p>
    <table class="fact-table">
      <caption>Fabric weight to finished garment weight</caption>
      <thead><tr><th>Fabric weight</th><th>gsm (approx.)</th><th>Men's jeans, 32&quot; waist</th><th>Women's jeans</th><th>Typical use</th></tr></thead>
      <tbody>
        <tr><th>8&ndash;9 oz</th><td>270&ndash;305</td><td>600&ndash;680 g / 1.3&ndash;1.5 lb</td><td>480&ndash;560 g</td><td>Summer shirts, lightweight dresses</td></tr>
        <tr><th>10 oz</th><td>340</td><td>680&ndash;760 g / 1.5&ndash;1.7 lb</td><td>540&ndash;620 g</td><td>Light jeans, shirting, jumpsuits</td></tr>
        <tr><th>12 oz</th><td>405</td><td>780&ndash;860 g / 1.7&ndash;1.9 lb</td><td>600&ndash;700 g</td><td>Standard five-pocket jeans</td></tr>
        <tr><th>13&ndash;14 oz</th><td>440&ndash;475</td><td>850&ndash;1,000 g / 1.9&ndash;2.2 lb</td><td>680&ndash;780 g</td><td>Rigid jeans, trucker jackets</td></tr>
        <tr><th>15&ndash;16 oz</th><td>510&ndash;540</td><td>1,000&ndash;1,150 g / 2.2&ndash;2.5 lb</td><td>760&ndash;860 g</td><td>Raw denim, workwear</td></tr>
      </tbody>
    </table>"""
POUNDS_NEW = """<h3>How much do jeans weigh in pounds and kilograms?</h3>
    <p>A pair of men's five-pocket jeans in 12&ndash;13 oz denim weighs about <strong>640&ndash;690 g at a 32-inch waist</strong>, which is <strong>1.4&ndash;1.5 lb</strong>. Across sizes W28&ndash;W40 the same block runs <strong>580&ndash;830 g (1.3&ndash;1.8 lb)</strong>: about 1.3&ndash;1.4 lb at W28 and 1.7&ndash;1.8 lb at W40. The same block in 10 oz is 520&ndash;580 g (1.15&ndash;1.3 lb), in 14 oz 720&ndash;790 g (1.6&ndash;1.75 lb), and in 16 oz raw 820&ndash;900 g (1.8&ndash;2.0 lb). Women's jeans take less cloth and run lighter at the same waist. These are finished garment weights after wash, taken from the two tables above, and they move by roughly 100 g per wash step because the garment loses length and weight in the laundry.</p>"""

ORDER_OLD = "A 150-piece order of 12 oz jeans is roughly 120&ndash;130 kg of product plus cartons"
ORDER_NEW = "A 150-piece order of 12 oz jeans is roughly 95&ndash;105 kg of product plus cartons"

SIZE_LINK_OLD = "These are finished garment weights for our standard five-pocket block, weighed after wash:</p>"
SIZE_LINK_NEW = ("These are finished garment weights for our standard five-pocket block, weighed after wash. "
                 "For the measurements behind each size, see the <a href=\"/tools/denim-size-chart/\">denim size chart</a>:</p>")

FAQ_ANSWERS = {
    "How much does a pair of jeans weigh in kilograms?":
        "About 0.64 to 0.69 kg for men's five-pocket jeans in 12-13 oz denim at a 32-inch waist, and 0.58 to 0.83 kg across "
        "sizes W28-W40. A 10 oz pair is about 0.52 to 0.58 kg and a 16 oz raw pair 0.82 to 0.90 kg. A 150-piece order of 12 oz "
        "jeans therefore weighs roughly 95 to 105 kg of product before cartons. Women's jeans take less cloth and run lighter "
        "at the same waist.",
    "Does 10 oz denim mean the finished jeans weigh 10 ounces?":
        "No. 10 oz is the greige fabric weight per square yard, not the garment weight. A finished pair made from 10 oz denim "
        "weighs roughly 520 to 580 g at a men's 32-inch waist (1.15-1.3 lb), and the number moves after washing because the "
        "fabric compacts and the leg length shortens.",
    "How much do jeans weigh in kg?":
        "About 0.64-0.69 kg for a pair in 12-13 oz denim at a 32-inch waist (0.58-0.83 kg across W28-W40). The same cut in "
        "10 oz is nearer 0.52-0.58 kg, and a 16 oz raw pair reaches 0.82-0.90 kg.",
    "How much do jeans weigh in pounds?":
        "A pair of jeans in 12-13 oz denim weighs roughly 1.3-1.8 lb, depending on waist size: about 1.3-1.4 lb at W28 and "
        "1.7-1.8 lb at W40. A 16 oz raw pair reaches about 2 lb (1.8-2.0 lb).",
}


def main():
    t = rd(PAGE)

    # head
    t = rep(t, "<title>Denim Weight: How Much Do Jeans Weigh? 10-16 oz | Zuoyu</title>", "<title>%s</title>" % NEW_TITLE, "title")
    t = rep(t, 'content="A pair of jeans in 12-14 oz denim weighs about 600-800 g. What 10, 12, 14 and 16 oz fabric changes for drape, shrinkage and wash - a factory guide from Zuoyu."',
            'content="%s"' % NEW_META, "meta description")
    t = rep(t, 'content="Denim Weight: How Much Do Jeans Weigh? 10-16 oz"', 'content="%s"' % NEW_OG_TITLE, "og:title")
    t = rep(t, 'content="Denim weight decides drape, shrinkage, how a wash reads and what a pair of jeans costs. A factory guide to 9-14 oz denim and how to pick the weight for your product."',
            'content="%s"' % NEW_OG_DESC, "og:description")

    # breadcrumb visible + kicker + h1
    t = rep(t, '<a href="/blog/">Guides</a><span>/</span>Denim Weight Explained: What 10 oz, 12 oz and 14 oz Change for a Brand</nav>',
            '<a href="/blog/">Guides</a><span>/</span>How much does a pair of jeans weigh?</nav>', "visible breadcrumb")
    t = rep(t, '<span class="kicker">Buyer guide \u00b7 6 November 2026</span>',
            '<span class="kicker">Buyer guide &middot; updated 24 December 2026</span>', "kicker")
    t = rep(t, "<h1>Denim Weight Explained: What 10 oz, 12 oz and 14 oz Change for a Brand</h1>", "<h1>%s</h1>" % NEW_H1, "h1")

    # answer box, H2 answer, size link
    t = rep(t, ANSWER_OLD, ANSWER_NEW, "short answer box")
    t = rep(t, H2_OLD, H2_NEW, "H2 'how much does a pair of jeans weigh' answer")
    t = rep(t, SIZE_LINK_OLD, SIZE_LINK_NEW, "size section internal link")

    # visible FAQs
    t = rep(t, KG_OLD, KG_NEW, "FAQ kg visible")
    t = rep(t, TEN_OLD, TEN_NEW, "FAQ 10 oz visible")
    if POUNDS_OLD in t:
        t = t.replace(POUNDS_OLD, POUNDS_NEW, 1)
        LOG.append("ok      FAQ pounds/kg section + conflicting table replaced")
    else:
        LOG.append("MISSING FAQ pounds/kg block")
    t = rep(t, ORDER_OLD, ORDER_NEW, "FAQ order weight")

    # visible 'kg' and 'pounds' FAQ items (must match the schema text)
    kg_vis_old = "<summary>How much do jeans weigh in kg?</summary><p>About 0.6-0.8 kg for a pair in 12-13 oz denim at a 32-inch waist. The same cut in 10 oz is nearer 0.5 kg, and a 16 oz raw pair can reach 0.9 kg.</p></details>"
    kg_vis_new = "<summary>How much do jeans weigh in kg?</summary><p>About 0.64-0.69 kg for a pair in 12-13 oz denim at a 32-inch waist (0.58-0.83 kg across W28-W40). The same cut in 10 oz is 0.52-0.58 kg, and a 16 oz raw pair reaches 0.82-0.90 kg.</p></details>"
    t = rep(t, kg_vis_old, kg_vis_new, "FAQ kg visible")
    lb_vis_old = "<summary>How much do jeans weigh in pounds?</summary><p>A pair of jeans in 12-13 oz denim weighs roughly 1.3-1.8 lb, depending on waist size: about 1.3-1.4 lb at W28 and 1.7-1.8 lb at W40. A heavyweight 16 oz raw pair can pass 2 lb.</p></details>"
    lb_vis_new = "<summary>How much do jeans weigh in pounds?</summary><p>A pair of jeans in 12-13 oz denim weighs roughly 1.3-1.8 lb, depending on waist size: about 1.3-1.4 lb at W28 and 1.7-1.8 lb at W40. A 16 oz raw pair reaches about 2 lb (1.8-2.0 lb).</p></details>"
    t = rep(t, lb_vis_old, lb_vis_new, "FAQ pounds visible")

    # JSON-LD
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', t, re.S):
        try:
            data = json.loads(m.group(2))
        except Exception:                                   # noqa: BLE001
            continue
        changed = False

        def walk(o):
            nonlocal changed
            if isinstance(o, dict):
                ty = o.get("@type")
                if ty == "FAQPage":
                    for q in o.get("mainEntity", []):
                        name = q.get("name")
                        if name in FAQ_ANSWERS:
                            q.setdefault("acceptedAnswer", {})["text"] = FAQ_ANSWERS[name]
                            changed = True
                elif ty == "Article":
                    o["headline"] = "How Much Does a Pair of Jeans Weigh? Denim Weight Explained"
                    o["description"] = NEW_META
                    o["dateModified"] = "2026-12-24"
                    changed = True
                elif ty == "BreadcrumbList":
                    items = o.get("itemListElement", [])
                    if items:
                        items[-1]["name"] = "How much does a pair of jeans weigh?"
                        changed = True
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        walk(data)
        if changed:
            t = t[:m.start(2)] + json.dumps(data, ensure_ascii=False, indent=2) + t[m.end(2):]
            LOG.append("ok      JSON-LD updated")
        break

    wr(PAGE, t)

    # sitemap timestamp
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    wr("sitemap.xml", sm)
    LOG.append("ok      sitemap lastmod -> %s (%d)" % (now, k))

    print("\n".join(LOG))
    print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))
    t = rd(PAGE)
    stale = ["600-800", "800&ndash;900", "680 to 760", "680&ndash;760", "780&ndash;860", "850&ndash;1,000",
             "1,000&ndash;1,150", "120&ndash;130", "0.8 to 0.9", "500-600", "550&ndash;750", "700&ndash;900",
             "0.6-0.8", "0.5 kg", "can pass 2 lb", "Fabric weight to finished garment weight"]
    left = [s for s in stale if s in t]
    print("stale numbers left:", left if left else "none")
    print("title:", re.search(r"<title>(.*?)</title>", t).group(1))
    print("h1:", re.search(r"<h1>(.*?)</h1>", t).group(1))
    print("FAQ schema valid:", all(isinstance(json.loads(x), dict) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)))
    for kw in ("Short answer", "580&ndash;830", "520&ndash;580", "820&ndash;900", "95&ndash;105", "denim size chart"):
        print("  has", kw, ":", kw in t)
    return 0


if __name__ == "__main__":
    sys.exit(main())
