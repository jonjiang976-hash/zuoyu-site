# -*- coding: utf-8 -*-
"""
Align the Chinese legal entity across the site:
- Chinese legal name 中山市佐誉服饰有限公司 on the About page, in the footer of every page,
  in the Organization schema (homepage + about) and in llms.txt.
- LinkedIn profile added to sameAs (ChatGPT already found it; link it properly).
- llms.txt: fix the old "Sedex reference ZAA..." wording, add interview + LinkedIn, bump date.
Confirmed by the owner on 17 Dec 2026; matches the factory sign and the address in
Tianyancha (大涌镇青岗社区白蕉围涌横路168号六层).
"""
import datetime
import glob
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
HOME = os.path.join(ROOT, "index.html")
ABOUT = os.path.join(ROOT, "about", "index.html")
LLMS = os.path.join(ROOT, "llms.txt")
SITEMAP = os.path.join(ROOT, "sitemap.xml")

CN = "中山市佐誉服饰有限公司"
EN = "Zhongshan Zuoyu Garment Co., Ltd."
LINKEDIN = "https://www.linkedin.com/in/zuoyugarment/"
INTERVIEW = ("https://www.fibre2fashion.com/interviews/industry-speak/"
             "zhongshan-zuoyu-garment-co-ltd/jon-jiang/14559/")
FOOTER_OLD = EN + " · Business registration number shared on request."
FOOTER_NEW = EN + " (" + CN + ") · Business registration number shared on request."


def patch_schema(html, label):
    out = html
    n = 0
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', html, re.S):
        body = m.group(2)
        if '"Organization"' not in body:
            continue
        try:
            data = json.loads(body)
        except Exception:                                   # noqa: BLE001
            print("  %s: JSON parse failed" % label)
            continue
        changed = False

        def walk(o):
            nonlocal changed
            if isinstance(o, dict):
                if o.get("@type") == "Organization" and o.get("@id", "").endswith("#organization"):
                    # name stays the short brand; legalName becomes the registered Chinese entity;
                    # the English registered name moves to alternateName
                    if o.get("legalName") != CN:
                        o["alternateName"] = EN
                        o["legalName"] = CN
                        changed = True
                    same = o.get("sameAs")
                    if isinstance(same, list):
                        if LINKEDIN not in same:
                            same.append(LINKEDIN)
                            changed = True
                    elif same is None:
                        o["sameAs"] = [LINKEDIN]
                        changed = True
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        walk(data)
        if changed:
            out = out[:m.start(2)] + json.dumps(data, ensure_ascii=False, indent=1) + out[m.end(2):]
            n += 1
    print("  %s: organization schema updated (%d block(s))" % (label, n))
    return out


def main():
    if not os.path.isfile(HOME) or not os.path.isfile(ABOUT):
        print("missing pages")
        return 1

    # 1. Homepage schema
    home = io.open(HOME, encoding="utf-8").read()
    home = patch_schema(home, "home")
    io.open(HOME, "w", encoding="utf-8", newline="\n").write(home)

    # 2. About page: schema + visible registered-name row
    about = io.open(ABOUT, encoding="utf-8").read()
    about = patch_schema(about, "about")
    old_row = "<tr><th>Registered name</th><td>%s</td></tr>" % EN
    new_row = "<tr><th>Registered name</th><td>%s<br><span lang=\"zh-CN\">%s</span></td></tr>" % (EN, CN)
    if old_row in about:
        about = about.replace(old_row, new_row, 1)
        print("about: registered name row updated")
    elif CN not in about:
        print("WARNING: registered name row not found")
    io.open(ABOUT, "w", encoding="utf-8", newline="\n").write(about)

    # 3. Footer on every page (two footer templates exist)
    LEGACY_OLD = "© 2026 Zuoyu Garment. Registered in Zhongshan, Guangdong, China."
    LEGACY_NEW = ("© 2026 Zuoyu Garment · " + EN + " (" + CN + "). Registered in Zhongshan, "
                  "Guangdong, China.")
    SMETA_OLD = "SMETA audited (Sedex ZAA600231250) · US CPSIA GCC · RoHS."
    SMETA_NEW = ("SMETA 4-pillar audit ZAA600231250 · site ZS1000118641 · company ZC5000099737 · "
                 "US CPSIA GCC · RoHS.")
    n_footer = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        orig = t
        if FOOTER_OLD in t:
            t = t.replace(FOOTER_OLD, FOOTER_NEW)
        if LEGACY_OLD in t:
            t = t.replace(LEGACY_OLD, LEGACY_NEW)
        if SMETA_OLD in t:
            t = t.replace(SMETA_OLD, SMETA_NEW)
        if t != orig:
            io.open(f, "w", encoding="utf-8", newline="\n").write(t)
            n_footer += 1
    print("footer updated on %d pages" % n_footer)

    # 4. llms.txt
    if os.path.isfile(LLMS):
        t = io.open(LLMS, encoding="utf-8").read()
        t = t.replace("SMETA audited (Sedex reference ZAA600231250)",
                      "SMETA 4-pillar audit (audit reference ZAA600231250, site reference ZS1000118641, "
                      "company reference ZC5000099737, SGS-China, 21 September 2026)")
        t = t.replace("SMETA 4-pillar audit (Sedex reference ZAA600231250)",
                      "SMETA 4-pillar audit (audit reference ZAA600231250, site reference ZS1000118641, "
                      "company reference ZC5000099737, SGS-China, 21 September 2026)")
        if CN not in t:
            t = t.replace("\n\nLast updated:", "\n\n- Chinese legal name: %s\n- LinkedIn (co-founder Jon Jiang): %s\n"
                          "- Interview: %s (Fibre2Fashion, December 2026)\n\nLast updated:"
                          % (CN, LINKEDIN, INTERVIEW), 1)
        t = re.sub(r"Last updated: 2026-12-\d\d", "Last updated: 2026-12-17", t)
        io.open(LLMS, "w", encoding="utf-8", newline="\n").write(t)
        print("llms.txt updated: legal name=%s linkedin=%s" % (CN in t, LINKEDIN in t))

    # 5. sitemap lastmod
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if os.path.isfile(SITEMAP):
        sm = io.open(SITEMAP, encoding="utf-8").read()
        for rel in ("/", "/about/"):
            pat = r'(<loc>https://zuoyugarment\.com%s</loc>\s*<lastmod>)([^<]*)(</lastmod>)' % re.escape(rel)
            sm, n = re.subn(pat, lambda m: m.group(1) + today + m.group(3), sm, count=1)
            if n:
                print("sitemap lastmod bumped:", rel)
        io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)

    # verify
    print("\n--- verify ---")
    for f, label in ((HOME, "home"), (ABOUT, "about")):
        t = io.open(f, encoding="utf-8").read()
        print("%s: CN=%s | legalName=%s | LinkedIn=%s | footer=%s" %
              (label, CN in t, '\\u4e2d\\u5c71' in t or CN in t, LINKEDIN in t, CN in t))
    for f in (HOME, ABOUT):
        t = io.open(f, encoding="utf-8").read()
        ok = True
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            try:
                json.loads(m.group(1))
            except Exception as exc:                        # noqa: BLE001
                ok = False
                print("JSON-LD invalid in", f, str(exc)[:50])
        print("JSON-LD valid in %s: %s" % (os.path.basename(f), ok))
    about = io.open(ABOUT, encoding="utf-8").read()
    i = about.find("Registered name")
    print("row:", re.sub(r"\s+", " ", about[i:i + 180]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
