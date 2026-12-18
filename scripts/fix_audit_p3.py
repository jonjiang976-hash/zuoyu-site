# -*- coding: utf-8 -*-
"""
P3: round-three leftovers.
1. style.css cache-bust (?v=3) - the reviewer's blank menu square and clipped nav were new HTML
   (hamburger button) + old cached CSS. Same for the WhatsApp button and the French tables.
2. Menu button: three dark bars + the word "Menu"; nav is vertical on phones (already, once CSS loads).
3. WhatsApp: icon-only round button on phones (46px), smaller footprint; body already has bottom padding.
4. French/weight tables on very narrow screens: tighter font/padding + scroll wrapper; global rule.
5. Language entry in the header nav: ES / FR / NL next to the main links (in the hamburger menu on phones).
6. Heading hierarchy: hidden H2 before the first H3 on /blog/ and /cases/.
"""
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
CSS = os.path.join(ROOT, "assets", "style.css")
LOG = []


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


# ---------------- 1. stylesheet cache-bust + 2. menu button markup + 3. WA markup + 5. lang switch
OLD_BTN = ('<button type="button" class="nav-toggle" aria-label="Menu" aria-expanded="false" '
           'aria-controls="site-nav"><span></span><span></span><span></span></button> ')
NEW_BTN = ('<button type="button" class="nav-toggle" aria-label="Menu" aria-expanded="false" '
           'aria-controls="site-nav"><span class="nav-toggle-bars"><span></span><span></span><span></span></span>'
           '<span class="nav-toggle-txt">Menu</span></button> ')
WA_OLD = '<a class="wa" href="https://wa.me/8613827005889">WhatsApp us</a>'
WA_SVG = ('<svg class="wa-ico" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
          '<path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38c1.45.79 '
          '3.08 1.21 4.79 1.21h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2zm0 1.67c2.2 '
          '0 4.26.86 5.82 2.42a8.2 8.2 0 0 1 2.41 5.82c0 4.54-3.7 8.24-8.24 8.24h-.01c-1.54 0-3.05-.41-4.36-1.19l-.31-.18-3.12.'
          '82.83-3.04-.2-.32a8.2 8.2 0 0 1-1.26-4.37c0-4.54 3.7-8.24 8.25-8.24zm-3.6 4.2c-.17 0-.44.06-.67.31-.23.25-.88.86-.88 '
          '2.1 0 1.24.9 2.44 1.03 2.61.13.17 1.75 2.8 4.32 3.82 2.13.84 2.57.68 3.03.64.46-.04 1.49-.61 1.7-1.2.21-.59.21-1.1.15-'
          '1.2-.06-.11-.23-.17-.48-.29-.25-.13-1.49-.73-1.72-.82-.23-.08-.4-.13-.57.13-.17.25-.65.82-.8.99-.15.17-.29.19-.54.06-.25-.13'
          '-1.06-.39-2.02-1.25-.75-.66-1.25-1.48-1.4-1.73-.15-.25-.02-.39.11-.51.11-.11.25-.29.38-.44.13-.15.17-.25.25-.42.08-.17.04'
          '-.31-.02-.44-.06-.13-.56-1.36-.77-1.86-.2-.48-.41-.42-.57-.43h-.47z"/></svg>'
          '<span class="wa-txt">WhatsApp us</span>')
WA_NEW = ('<a class="wa" href="https://wa.me/8613827005889" aria-label="WhatsApp us">'
          + WA_SVG + '</a>')
LANG = ('<span class="lang-switch" aria-label="Guides in other languages">'
        '<a href="/es/cuanto-pesa-un-pantalon-vaquero/" hreflang="es" lang="es" title="Guía en español">ES</a>'
        '<a href="/fr/combien-pese-un-jean/" hreflang="fr" lang="fr" title="Guide en français">FR</a>'
        '<a href="/nl/hoe-zwaar-is-een-spijkerbroek/" hreflang="nl" lang="nl" title="Gids in het Nederlands">NL</a>'
        '</span>')

n_css = n_btn = n_wa = n_lang = 0
for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    t = io.open(f, encoding="utf-8", errors="ignore").read()
    o = t
    t = t.replace('<link rel="stylesheet" href="/assets/style.css">', '<link rel="stylesheet" href="/assets/style.css?v=3">')
    if OLD_BTN in t:
        t = t.replace(OLD_BTN, NEW_BTN)
        n_btn += 1
    if WA_OLD in t:
        t = t.replace(WA_OLD, WA_NEW)
        n_wa += 1
    if 'class="lang-switch"' not in t:
        m = re.search(r'<nav class="nav" id="site-nav"[^>]*>', t)
        if m:
            end = t.find("</nav>", m.end())
            if end > 0:
                # insert before </nav>, with a little spacing
                t = t[:end] + LANG + t[end:]
                n_lang += 1
    if t != o:
        io.open(f, "w", encoding="utf-8", newline="\n").write(t)
LOG.append("ok  pages: btn %d, wa %d, lang %d" % (n_btn, n_wa, n_lang))

# ---------------- 6. heading hierarchy: hidden H2 on /blog/ and /cases/
H2_STYLE = ('position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;'
            'clip:rect(0,0,0,0);white-space:nowrap;border:0')
for rel, label in (("blog/index.html", "Denim sourcing guides"), ("cases/index.html", "Denim OEM case notes")):
    t = rd(rel)
    if 'class="sr-only-h2"' in t:
        LOG.append("skip %s hidden h2 present" % rel)
        continue
    body_start = t.find("<main")
    i = t.find("<h3", body_start)
    if body_start > 0 and i > 0:
        h2 = '<h2 class="sr-only-h2" style="%s">%s</h2>\n' % (H2_STYLE, label)
        t = t[:i] + h2 + t[i:]
        wr(rel, t)
        LOG.append("ok  %s: hidden H2 added before first H3" % rel)
    else:
        LOG.append("MISSING %s h3 anchor" % rel)

# ---------------- CSS
css = io.open(CSS, encoding="utf-8").read()
EXTRA = """
/* ---------- audit P3: menu button, icon-only WhatsApp, header languages, narrow tables ---------- */
.nav-toggle .nav-toggle-bars{width:auto!important;height:auto!important;background:transparent!important;margin:0!important;display:inline-flex!important}
.nav-toggle .nav-toggle-bars>span{display:block;width:18px;height:2.5px;background:#12283f;border-radius:1px;margin:0 auto}
.nav-toggle .nav-toggle-txt{width:auto!important;height:auto!important;background:transparent!important;margin:0!important;display:inline!important}
.nav-toggle-bars{display:inline-flex;flex-direction:column;justify-content:center;gap:4px}
.wa{display:inline-flex;align-items:center;gap:.45rem}
.wa-ico{width:17px;height:17px;flex:0 0 auto;display:block}
.lang-switch{margin-left:1.1rem;padding-left:.9rem;border-left:1px solid var(--line,#dcdcd4);display:inline-flex;align-items:center;gap:.55rem;font-size:.76rem;font-weight:700;letter-spacing:.06em}
.lang-switch a{color:var(--ink-2,#555);text-decoration:none;border:0;padding:0}
.lang-switch a:hover{color:var(--ink,#12283f);text-decoration:underline}
@media (max-width:700px){
  .nav-toggle{display:inline-flex;flex-direction:row;align-items:center;justify-content:center;gap:.45rem;width:auto;height:38px;margin-left:auto;padding:0 .7rem;border:1px solid #12283f;border-radius:6px;background:#fff;cursor:pointer}
  .nav-toggle-txt{font-size:.74rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#12283f}
  .site-head.nav-open .nav{gap:0}
  .site-head.nav-open .lang-switch{margin:.45rem 0 0;padding:.5rem 0 0;border-left:0;border-top:1px solid #ecece6;gap:.9rem;font-size:.82rem}
  .wa{padding:.55rem;width:46px;height:46px;justify-content:center;border-radius:50%;gap:0}
  .wa-txt{display:none}
  .wa-ico{width:22px;height:22px}
  .table-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
}
@media (max-width:420px){
  .wt-table th,.wt-table td{padding:.26rem .3rem!important;font-size:.73rem!important}
  .wt-table caption{font-size:.68rem!important}
}
"""
if "audit P3: menu button" not in css:
    css = css.rstrip() + "\n" + EXTRA
    io.open(CSS, "w", encoding="utf-8", newline="\n").write(css)
    LOG.append("ok  style.css P3 block appended")
else:
    LOG.append("skip style.css P3 block present")

# ---------------- sitemap: timestamped lastmod so Google sees a same-day change
import datetime
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
sm_path = os.path.join(ROOT, "sitemap.xml")
if os.path.isfile(sm_path):
    sm = io.open(sm_path, encoding="utf-8").read()
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    io.open(sm_path, "w", encoding="utf-8", newline="\n").write(sm)
    LOG.append("ok  sitemap lastmod -> %s (%d entries)" % (now, k))

print("\n".join(LOG))
home = rd("index.html")
print("\nverify:")
print("  css v3:", 'style.css?v=3' in home, "| menu text:", 'nav-toggle-txt' in home, "| wa icon:", 'wa-ico' in home,
      "| lang switch:", 'lang-switch' in home)
print("  hidden h2:", 'sr-only-h2' in rd("blog/index.html"), 'sr-only-h2' in rd("cases/index.html"))
