# -*- coding: utf-8 -*-
"""
P13: vendor-file CTA on the verification pages (third-party suggestion, 2026-12-29).

Third-party data: at least 3 visitors reached the certification / size-chart pages
but did not submit. Those pages are read at the "verify the supplier" stage, so the
bottom of the page should make the next step explicit.

Added / updated CTA (same offer everywhere; wording order tailored to the page):
  "Need the SMETA report, GCC or a size chart for your vendor file?"
  -> mailto:sales2zuoyu@aliyun.com (pre-filled subject), "we reply within 1 working day".
  Facts: SMETA references + CAPR on request; US CPSIA GCC; RoHS certificates;
  business licence and bank details in one vendor-file package; size chart checked
  against our blocks before sampling.

Pages:
  1. /factory-certifications/  - replace the existing "Request documents" CTA (docs first).
  2. /tools/denim-size-chart/   - replace the existing "Send us your size chart" CTA (fit first).
  3. /blog/sedex-audited-factory-china-verify/ - add a CTA after </article> (docs first).
  4. /tools/                    - add a CTA after "Where to go next" (docs first).

Also fixes two pre-existing stylesheet problems exposed by the new CTA:
  - .cta-strip kept its two-column grid at every width (only .cta collapsed at
    <=1000px), so on a 390px screen the heading was squeezed into ~172px. Add the
    same single-column rule for .cta-strip at <=1000px.
  - links inside .cta p / .cta-strip p used the default dark indigo (#12283f) on the
    dark navy strip (#0a1724), i.e. almost invisible. Make them white and underlined.
Bump style.css?v=5 -> v=6 on every page so the changed stylesheet is not served
from cache.

Sitemap: 50 URLs unchanged; all lastmod values bumped (every page's HTML changed
because of the CSS version string).
"""
import datetime
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
LOG = []

MAILTO = ("mailto:sales2zuoyu@aliyun.com?subject=Vendor%20file%20request"
          "%20%E2%80%94%20SMETA%20%2F%20GCC%20%2F%20size%20chart")
MAILTO_HTML = MAILTO.replace("&", "&amp;")

HEADING = "Need the SMETA report, GCC or a size chart for your vendor file?"

# Docs-first wording: certifications page, Sedex article, tools hub.
BODY_DOCS = (
    'Write to <a href="%s">sales2zuoyu@aliyun.com</a> &mdash; we reply within 1 working day. '
    "We send the SMETA references and the CAPR on request, plus the US CPSIA GCC, RoHS "
    "certificates, business licence and bank details as one vendor-file package. For fit, "
    "send the size chart you sell against and we confirm which rows our blocks cover before sampling."
) % MAILTO_HTML

# Fit-first wording: the size-chart page itself (keeps the original "re-blocking" promise).
BODY_FIT = (
    'Write to <a href="%s">sales2zuoyu@aliyun.com</a> &mdash; we reply within 1 working day. '
    "Send the chart you sell against and we confirm which rows our blocks cover before sampling "
    "&mdash; and flag any row that needs re-blocking. For the vendor file, we send the SMETA "
    "references and the CAPR on request, plus the US CPSIA GCC, RoHS certificates, business "
    "licence and bank details."
) % MAILTO_HTML

FC = "factory-certifications/index.html"
SC = "tools/denim-size-chart/index.html"
SD = "blog/sedex-audited-factory-china-verify/index.html"
TL = "tools/index.html"


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label=""):
    t = rd(rel)
    n = t.count(old)
    if n != 1:
        LOG.append("MISSING(%d) %-42s %s" % (n, rel, (label or old)[:48]))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok         %-42s %s" % (rel, (label or old)[:48]))
    return 1


def inner(heading, body):
    """The two inner lines of an existing cta-strip (4-space indent)."""
    return (
        "    <div><h2>%s</h2><p>%s</p></div>\n"
        '    <a class="btn btn-ghost" href="%s">Email us</a>'
    ) % (heading, body, MAILTO_HTML)


def section(heading, body):
    """A full cta-strip section, indented two spaces (inserted before </main>)."""
    return (
        '  <section class="cta-strip"><div class="wrap">\n'
        "%s\n"
        "  </div></section>\n"
    ) % inner(heading, body)


def main():
    # ---------- 1. /factory-certifications/ : replace the old documents CTA
    rep(FC,
        '    <div><h2>Need documents for a vendor onboarding form?</h2><p>We will send the SMETA report (ZAA600231250), the GCC and RoHS certificates, the business licence and bank details in one package.</p></div>\n'
        '    <a class="btn btn-ghost" href="/contact/">Request documents</a>',
        inner(HEADING, BODY_DOCS),
        "certifications: vendor-file CTA")

    # ---------- 2. /tools/denim-size-chart/ : replace the old size-chart CTA
    rep(SC,
        '    <div><h2>Send us your size chart</h2><p>Attach the chart you sell against and we will confirm which rows our blocks cover before sampling &mdash; and flag any row that needs re-blocking.</p></div>\n'
        '    <a class="btn btn-ghost" href="/contact/">Start a brief</a>',
        inner(HEADING, BODY_FIT),
        "size chart: vendor-file CTA")

    # ---------- 3. Sedex article: insert CTA between </article> and </main>
    rep(SD,
        "  </article>\n</main>",
        "  </article>\n\n" + section(HEADING, BODY_DOCS) + "</main>",
        "sedex article: insert CTA")

    # ---------- 4. /tools/ : insert CTA after "Where to go next", before the note
    rep(TL,
        '  </div></section>\n<p class="note" style="margin-top:1.5rem">Looking for the factory behind these tools?',
        '  </div></section>\n\n' + section(HEADING, BODY_DOCS) +
        '<p class="note" style="margin-top:1.5rem">Looking for the factory behind these tools?',
        "tools hub: insert CTA")

    # ---------- 5. stylesheet: collapse .cta-strip on <=1000px like .cta
    rep("assets/style.css",
        "  .cta .wrap{grid-template-columns:1fr}\n  .cta .btn{justify-self:start}\n}",
        "  .cta .wrap{grid-template-columns:1fr}\n  .cta .btn{justify-self:start}\n"
        "  .cta-strip .wrap{grid-template-columns:1fr}\n  .cta-strip .btn{justify-self:start}\n}",
        "style.css: cta-strip mobile rule")

    # ---------- 6. stylesheet: readable inline links on the dark CTA strips
    rep("assets/style.css",
        ".cta p,.cta-strip p{color:#b8c8d8;margin:0;max-width:52ch}",
        ".cta p,.cta-strip p{color:#b8c8d8;margin:0;max-width:52ch}\n"
        ".cta p a,.cta-strip p a{color:#fff;text-decoration:underline}\n"
        ".cta p a:hover,.cta-strip p a:hover{color:var(--copper-soft)}",
        "style.css: CTA inline-link contrast")

    # ---------- 7. bump stylesheet version on every HTML page (cache bust)
    bumped = 0
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "scripts")]
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            t = io.open(p, encoding="utf-8", errors="ignore").read()
            if "style.css?v=5" in t:
                io.open(p, "w", encoding="utf-8", newline="\n").write(t.replace("style.css?v=5", "style.css?v=6"))
                bumped += 1
    LOG.append("ok         style.css?v=5 -> v=6 in %d HTML pages" % bumped)

    # ---------- 8. sitemap lastmod (URL count unchanged)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    wr("sitemap.xml", sm)
    LOG.append("ok         sitemap: %d urls, lastmod %s (%d)" % (sm.count("<loc>"), now, k))

    print("\n".join(LOG))
    print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))

    # ---------- verify
    print("\n-- checks --")
    for rel in (FC, SC, SD, TL):
        t = rd(rel)
        i = t.find('<section class="cta-strip">')
        ok = (t.count(HEADING) == 1 and 'href="%s"' % MAILTO_HTML in t and "same-day" not in t)
        print("%-46s cta-strips=%d heading=%d mailto=%d same-day=%s" % (
            rel, t.count('<section class="cta-strip">'), t.count(HEADING),
            t.count('href="%s"' % MAILTO_HTML), "same-day" in t))
        # section order sanity: CTA should sit near the end of <main>
        print("    cta pos=%d of %d | before </main>=%s" % (i, len(t), i < t.find("</main>")))
    css = rd("assets/style.css")
    print("cta-strip single-col rule:", css.count(".cta-strip .wrap{grid-template-columns:1fr}"))
    print("cta inline-link rule:", css.count(".cta p a,.cta-strip p a{color:#fff;text-decoration:underline}"))
    bad = []
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != ".git"]
        for f in files:
            if f.endswith(".html"):
                p = os.path.join(root, f)
                t = io.open(p, encoding="utf-8", errors="ignore").read()
                if "style.css?v=5" in t:
                    bad.append(os.path.relpath(p, ROOT))
    print("pages still at v=5:", bad)
    sm = rd("sitemap.xml")
    print("sitemap urls:", sm.count("<loc>"), "| xhtml:link:", "xhtml:link" in sm,
          "| lastmod sample:", re.findall(r"<lastmod>([^<]+)</lastmod>", sm)[:1])
    return 0


if __name__ == "__main__":
    sys.exit(main())
