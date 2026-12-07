# -*- coding: utf-8 -*-
"""
Two things the 12-07 report asked for, adapted to what the pages already have:

Both articles already carry FAQPage schema and a visible FAQ block, so nothing needs to be
invented there. What *is* missing:

1. The weight article's FAQ answers four questions and misses the phrasings Google is
   actually showing us: pounds, kilograms, "blue jeans", and whether the weight changes
   after washing. Add those four - visible block and JSON-LD kept in sync.
2. The weight article carries 204 impressions a week and ranks 24.5, but only three pages
   link to it internally. The jeans and denim-shirts category pages are the natural places.
"""
import io
import json
import os
import re
import sys

ROOT = os.getcwd()
WEIGHT = os.path.join(ROOT, "blog", "denim-weight-guide", "index.html")
JEANS = os.path.join(ROOT, "jeans", "index.html")
SHIRTS = os.path.join(ROOT, "denim-shirts", "index.html")

NEW_FAQ = [
    ("How much do jeans weigh in pounds?",
     "A pair of jeans in 12-13 oz denim weighs roughly 1.3-1.8 lb, depending on waist size: "
     "about 1.3-1.4 lb at W28 and 1.7-1.8 lb at W40. A heavyweight 16 oz raw pair can pass 2 lb."),
    ("How much do jeans weigh in kg?",
     "About 0.6-0.8 kg for a pair in 12-13 oz denim at a 32-inch waist. The same cut in 10 oz "
     "is nearer 0.5 kg, and a 16 oz raw pair can reach 0.9 kg."),
    ("How much do blue jeans weigh?",
     "The same as any other colour of the same fabric: colour does not change the weight. What "
     "changes it is the fabric weight and the size - a 10 oz pair and a 14 oz pair of the same "
     "cut differ by roughly a third."),
    ("Does the weight change after washing?",
     "Only slightly. A garment-washed pair loses a few grams of surface size and loose fibre, "
     "and feels heavier while damp. For freight and carton calculations, use the dry finished "
     "weight."),
]

LINK_JEANS = '<a href="/blog/denim-weight-guide/">denim weight guide</a>'
LINK_SHIRTS = '<a href="/blog/denim-weight-guide/">denim weight guide</a>'


def add_visible_faq(s):
    """Append <details> blocks after the last existing one."""
    if NEW_FAQ[0][0] in s:
        print("visible FAQ already extended")
        return s
    pos = s.rfind("</details>")
    if pos < 0:
        print("WARNING: no <details> found")
        return s
    insert_at = pos + len("</details>")
    block = "".join(
        '\n        <details><summary>%s</summary><p>%s</p></details>' % (q, a)
        for q, a in NEW_FAQ)
    print("visible FAQ: adding", len(NEW_FAQ), "items")
    return s[:insert_at] + block + s[insert_at:]


def add_schema_faq(s):
    """Append the same questions to the FAQPage JSON-LD so markup matches the page."""
    scripts = list(re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S))
    for i, m in enumerate(scripts):
        if "FAQPage" not in m.group(2):
            continue
        try:
            data = json.loads(m.group(2))
        except Exception as exc:                                # noqa: BLE001
            print("JSON-LD parse failed:", str(exc)[:60])
            return s
        faq = None

        def walk(o):
            nonlocal faq
            if isinstance(o, dict):
                if o.get("@type") == "FAQPage":
                    faq = o
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        walk(data)
        if not faq:
            print("FAQPage node not found")
            return s
        existing = {q.get("name") for q in faq.get("mainEntity", [])}
        added = 0
        for q, a in NEW_FAQ:
            if q in existing:
                continue
            faq.setdefault("mainEntity", []).append(
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}})
            added += 1
        print("schema FAQ: adding", added, "items")
        new_blob = json.dumps(data, ensure_ascii=False, indent=2)
        return s[:m.start(2)] + new_blob + s[m.end(2):]
    print("WARNING: no FAQPage JSON-LD found")
    return s


def add_related_link(path, label):
    if not os.path.isfile(path):
        print("missing", os.path.relpath(path, ROOT))
        return False
    s = io.open(path, encoding="utf-8").read()
    if "/blog/denim-weight-guide/" in s:
        print(os.path.relpath(path, ROOT), ": link already present")
        return False
    m = re.search(r'(<p style="margin-top:2rem">Related:.*?)(</p>)', s, re.S)
    if not m:
        print(os.path.relpath(path, ROOT), ": Related line not found")
        return False
    s = s[:m.end(1)] + " &middot; " + label + " " + s[m.end(1):]
    io.open(path, "w", encoding="utf-8", newline="\n").write(s)
    print(os.path.relpath(path, ROOT), ": added related link")
    return True


def main():
    if not os.path.isfile(WEIGHT):
        print("missing weight guide")
        return 1
    s = io.open(WEIGHT, encoding="utf-8").read()
    s = add_visible_faq(s)
    s = add_schema_faq(s)
    io.open(WEIGHT, "w", encoding="utf-8", newline="\n").write(s)
    print("weight guide bytes:", len(s))

    add_related_link(JEANS, LINK_JEANS)
    add_related_link(SHIRTS, LINK_SHIRTS)

    # sitemap lastmod
    import datetime
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    sm_path = os.path.join(ROOT, "sitemap.xml")
    if os.path.isfile(sm_path):
        sm = io.open(sm_path, encoding="utf-8").read()
        for rel in ("/blog/denim-weight-guide/", "/jeans/", "/denim-shirts/"):
            sm, n = re.subn(r'(<loc>https://zuoyugarment\.com%s</loc>\s*<lastmod>)([^<]*)(</lastmod>)'
                            % re.escape(rel),
                            lambda m: m.group(1) + today + m.group(3), sm, count=1)
            if n:
                print("lastmod bumped:", rel)
        io.open(sm_path, "w", encoding="utf-8", newline="\n").write(sm)

    # verify
    t = io.open(WEIGHT, encoding="utf-8").read()
    print("\\nvisible FAQ blocks:", t.count("<details"))
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        if "FAQPage" in m.group(1):
            d = json.loads(m.group(1))
            def count(o):
                if isinstance(o, dict):
                    if o.get("@type") == "FAQPage":
                        return len(o.get("mainEntity", []))
                    return sum(count(v) for v in o.values())
                if isinstance(o, list):
                    return sum(count(v) for v in o)
                return 0
            print("schema FAQ questions:", count(d))
    bad = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            json.loads(m.group(1))
        except Exception as exc:                                # noqa: BLE001
            bad.append(str(exc)[:40])
    print("JSON-LD:", bad if bad else "valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
