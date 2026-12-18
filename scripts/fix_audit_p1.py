# -*- coding: utf-8 -*-
"""
P1 from the 18 Dec review:
1. Mobile UI: compact header on phones, smaller h1 so it no longer clips, smaller WhatsApp button,
   bottom padding so fixed elements don't cover content, WhatsApp lifted above the consent banner,
   consent banner stacks its buttons on narrow screens, scroll-fade hint on the horizontal nav.
2. FAQ: one table that settles sample fee and sample lead time, plus a matching FAQ schema entry.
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
CSS = os.path.join(ROOT, "assets", "style.css")
FAQ = os.path.join(ROOT, "faq", "index.html")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LOG = []

MOBILE_CSS = """
/* ---------- audit P1: mobile header / hero / whatsapp / consent ---------- */
@media (max-width:700px){
  .site-head .wrap{min-height:0;padding-top:.55rem;padding-bottom:.55rem;gap:.3rem .8rem}
  .brand-mark img{height:1.55rem!important}
  .brand-sub{font-size:.56rem}
  .nav{font-size:.76rem;gap:.8rem;padding-bottom:.1rem;-webkit-mask-image:linear-gradient(to right,#000 92%,transparent);mask-image:linear-gradient(to right,#000 92%,transparent)}
  .head-cta{padding:.55rem .8rem;font-size:.66rem;letter-spacing:.07em}
  h1{font-size:2.05rem;line-height:1.07;letter-spacing:-.02em;overflow-wrap:anywhere}
  h2{font-size:1.65rem}
  .lede{font-size:1rem;line-height:1.5}
  body{padding-bottom:4.4rem}
  .wa{padding:.68rem .85rem;font-size:.74rem;right:12px;bottom:12px}
  .hero .wrap{padding-top:1.9rem;padding-bottom:2rem}
}
html.zy-consent-open .wa{bottom:112px}
@media (max-width:700px){ html.zy-consent-open .wa{bottom:184px} }
"""

CONSENT_CSS_OLD = ".zy-consent button#zy-consent-yes{background:#fff;color:#12283f;font-weight:600}\n</style>"
CONSENT_CSS_NEW = (".zy-consent button#zy-consent-yes{background:#fff;color:#12283f;font-weight:600}\n"
                   "@media(max-width:560px){.zy-consent{left:10px;right:10px;bottom:10px;padding:12px 14px;gap:10px}"
                   ".zy-consent-btns{width:100%}.zy-consent-btns button{flex:1 1 0}}\n</style>")

JS_OLD = ("  function show(){box.style.display='flex';}\n"
          "  function hide(){box.style.display='none';}")
JS_NEW = ("  function show(){box.style.display='flex';document.documentElement.classList.add('zy-consent-open');}\n"
          "  function hide(){box.style.display='none';document.documentElement.classList.remove('zy-consent-open');}")

FAQ_ITEM = """<details><summary>How much does a sample cost, and how long does it take?</summary>
        <p>Two rates, not one. A simple style is <strong>USD 45</strong> and takes <strong>7&ndash;10 working days</strong>; a style that needs a new wash, heavy distressing, print or embroidery is <strong>USD 100</strong> and takes <strong>15&ndash;20 working days</strong>. The first sample per style is credited against the bulk invoice; additional rounds are charged at the same rate and are not credited.</p>
        <div class="table-scroll"><table class="fact-table">
          <caption>Sampling at a glance</caption>
          <tbody>
            <tr><th>Simple style</th><td>USD 45 &middot; 7&ndash;10 working days</td></tr>
            <tr><th>New wash / heavy work</th><td>USD 100 &middot; 15&ndash;20 working days</td></tr>
            <tr><th>Additional round</th><td>Same rate &middot; not credited</td></tr>
            <tr><th>First sample per style</th><td>Credited against the bulk invoice</td></tr>
          </tbody>
        </table></div>
        <p>Where other pages on this site quote &ldquo;10&ndash;15 days&rdquo;, that is the blended planning range for a first sample. Use the split above when you are setting a launch date or a budget.</p>
      </details>

      """

FAQ_SCHEMA = {
    "name": "How much does a sample cost, and how long does it take?",
    "answer": ("A simple style is USD 45 and takes 7-10 working days; a style that needs a new wash, heavy "
               "distressing, print or embroidery is USD 100 and takes 15-20 working days. The first sample "
               "per style is credited against the bulk invoice; additional rounds are charged at the same "
               "rate and are not credited. Where a page quotes 10-15 days, that is the blended planning "
               "range for a first sample - use the split above to plan a launch date."),
}


def main():
    # ---------------- 1. style.css ----------------
    css = io.open(CSS, encoding="utf-8").read()
    if "audit P1: mobile header" not in css:
        css = css.rstrip() + "\n" + MOBILE_CSS
        io.open(CSS, "w", encoding="utf-8", newline="\n").write(css)
        LOG.append("ok   style.css mobile block appended")
    else:
        LOG.append("skip style.css mobile block present")

    # ---------------- 2. consent banner CSS/JS in all pages ----------------
    n_css = n_js = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        o = t
        if CONSENT_CSS_OLD in t:
            t = t.replace(CONSENT_CSS_OLD, CONSENT_CSS_NEW)
            n_css += 1
        if JS_OLD in t:
            t = t.replace(JS_OLD, JS_NEW)
            n_js += 1
        if t != o:
            io.open(f, "w", encoding="utf-8", newline="\n").write(t)
    LOG.append("ok   consent banner: css %d pages, js %d pages" % (n_css, n_js))

    # ---------------- 3. FAQ page: table item + schema + count ----------------
    faq = io.open(FAQ, encoding="utf-8").read()
    if "How much does a sample cost, and how long does it take?" not in faq:
        anchor = '<details><summary>How long does a sample take?</summary>'
        i = faq.find(anchor)
        if i < 0:
            LOG.append("MISSING FAQ anchor 'How long does a sample take?'")
        else:
            j = faq.find("</details>", i)
            k = j + len("</details>")
            # preserve indentation: insert after the closing tag plus newline
            nl = faq.find("\n", k)
            faq = faq[:nl + 1] + "      " + FAQ_ITEM + faq[nl + 1:]
            LOG.append("ok   FAQ: sample table item inserted")
    else:
        LOG.append("skip FAQ sample item present")

    # schema
    done = False
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', faq, re.S):
        if "FAQPage" not in m.group(2):
            continue
        data = json.loads(m.group(2))
        found = []

        def walk(o):
            if isinstance(o, dict):
                if o.get("@type") == "FAQPage":
                    found.append(o)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        walk(data)
        if found:
            names = {x.get("name") for x in found[0].get("mainEntity", [])}
            if FAQ_SCHEMA["name"] not in names:
                found[0].setdefault("mainEntity", []).append({
                    "@type": "Question", "name": FAQ_SCHEMA["name"],
                    "acceptedAnswer": {"@type": "Answer", "text": FAQ_SCHEMA["answer"]}})
                faq = faq[:m.start(2)] + json.dumps(data, ensure_ascii=False, indent=1) + faq[m.end(2):]
                LOG.append("ok   FAQ: schema item added")
            else:
                LOG.append("skip FAQ schema present")
            done = True
        break
    if not done:
        LOG.append("MISSING FAQ schema block")

    # count: FAQ page now has 15 questions
    if "Fourteen questions, answered with numbers" in faq:
        faq = faq.replace("Fourteen questions, answered with numbers", "Fifteen questions, answered with numbers")
        LOG.append("ok   FAQ: count -> Fifteen questions")

    io.open(FAQ, "w", encoding="utf-8", newline="\n").write(faq)

    # ---------------- 4. sitemap ----------------
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    sm = io.open(SITEMAP, encoding="utf-8").read()
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + today + m.group(2), sm)
    io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)
    LOG.append("ok   sitemap lastmod -> %s (%d)" % (today, k))

    print("\n".join(LOG))
    # verify
    home = io.open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    faq2 = io.open(FAQ, encoding="utf-8").read()
    css2 = io.open(CSS, encoding="utf-8").read()
    print("\nverify:")
    print("  css mobile block:", "audit P1: mobile header" in css2, "| consent-open wa rule:", "zy-consent-open .wa" in css2)
    print("  home consent mobile css:", "@media(max-width:560px){.zy-consent" in home, "| js toggle:", "classList.add('zy-consent-open')" in home)
    print("  FAQ details count:", faq2.count("<details"), "| sample table:", "Sampling at a glance" in faq2,
          "| schema items:", len(re.findall(r'"@type": "Question"', faq2)))
    print("  FAQ count text:", "Fifteen questions" in faq2)
    bad = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', faq2, re.S):
        try:
            json.loads(m.group(1))
        except Exception as exc:                            # noqa: BLE001
            bad.append(str(exc)[:40])
    print("  FAQ JSON-LD:", bad if bad else "valid")


if __name__ == "__main__":
    main()
