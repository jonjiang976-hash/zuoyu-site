# -*- coding: utf-8 -*-
"""
/private-label/ follow-up fixes (third-party review, 19 Dec 2026):
1. Mobile Menu did nothing on this page: the page had the button but not the toggle JS -> add it,
   plus the standard tail (evt.js, consent banner, GA init, floating WhatsApp button).
2. Sample lead time: add the "10-15 days is the blended planning range" sentence (matches FAQ/jeans).
3. Add Capacity (around 90,000/month, deliverable, wash-dependent) and a 2-column category price-band
   table with the category links in the first column (internal links + no cramped 3-column layout).
4. WhatsApp: button now present on this page; safe-area positioning + layer promotion; CSS cache-bust -> v=4.
5. Trim table: 2 columns (Trim | Minimum and cost) so the cost text is not squeezed into a narrow third
   column; brand-asset and garment-terms tables stay plain 2-column (they already fit on phones).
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
PL = os.path.join(ROOT, "private-label", "index.html")
CSS = os.path.join(ROOT, "assets", "style.css")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LOG = []


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


GA_INIT = """<script> (function(){ window.dataLayer=window.dataLayer||[]; window.gtag=window.gtag||function(){dataLayer.push(arguments);}; window.zyLoadGA=function(){ if(window.__zyGA)return; window.__zyGA=1; gtag('js', new Date()); gtag('config', 'G-84LSV4ZPY2'); var s=document.createElement('script'); s.async=true; s.src='https://www.googletagmanager.com/gtag/js?id=G-84LSV4ZPY2'; document.head.appendChild(s); }; try{ if(localStorage.getItem('zy_consent')==='granted'){ window.zyLoadGA(); } }catch(e){} })(); </script>
"""

TAIL = """<a class="wa" href="https://wa.me/8613827005889" aria-label="WhatsApp us"><svg class="wa-ico" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38c1.45.79 3.08 1.21 4.79 1.21h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2zm0 1.67c2.2 0 4.26.86 5.82 2.42a8.2 8.2 0 0 1 2.41 5.82c0 4.54-3.7 8.24-8.24 8.24h-.01c-1.54 0-3.05-.41-4.36-1.19l-.31-.18-3.12.82.83-3.04-.2-.32a8.2 8.2 0 0 1-1.26-4.37c0-4.54 3.7-8.24 8.25-8.24zm-3.6 4.2c-.17 0-.44.06-.67.31-.23.25-.88.86-.88 2.1 0 1.24.9 2.44 1.03 2.61.13.17 1.75 2.8 4.32 3.82 2.13.84 2.57.68 3.03.64.46-.04 1.49-.61 1.7-1.2.21-.59.21-1.1.15-1.2-.06-.11-.23-.17-.48-.29-.25-.13-1.49-.73-1.72-.82-.23-.08-.4-.13-.57.13-.17.25-.65.82-.8.99-.15.17-.29.19-.54.06-.25-.13-1.06-.39-2.02-1.25-.75-.66-1.25-1.48-1.4-1.73-.15-.25-.02-.39.11-.51.11-.11.25-.29.38-.44.13-.15.17-.25.25-.42.08-.17.04-.31-.02-.44-.06-.13-.56-1.36-.77-1.86-.2-.48-.41-.42-.57-.43h-.47z"/></svg><span class="wa-txt">WhatsApp us</span></a>
<script src="/assets/evt.js?v=2" defer></script>
<div id="zy-consent" class="zy-consent" style="display:none" role="dialog" aria-label="Cookie choice">
  <div class="zy-consent-txt"><strong>Cookies.</strong> This site counts visits without cookies. With your permission it also uses Google Analytics to see which pages help buyers &mdash; no ads, no data sold. <a href="/privacy-policy/">Privacy policy</a></div>
  <div class="zy-consent-btns">
    <button type="button" id="zy-consent-no">Essential only</button>
    <button type="button" id="zy-consent-yes">Allow analytics</button>
  </div>
</div>
<style>
.zy-consent{position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:920px;margin:0 auto;background:#12283f;color:#fff;padding:14px 18px;border-radius:8px;display:flex;gap:14px;flex-wrap:wrap;align-items:center;font-size:.9rem;line-height:1.45;box-shadow:0 8px 28px rgba(0,0,0,.28)}
.zy-consent-txt{flex:1 1 380px}
.zy-consent a{color:#fff;text-decoration:underline}
.zy-consent-btns{display:flex;gap:8px;flex:0 0 auto}
.zy-consent button{font:inherit;font-size:.85rem;padding:.5rem .9rem;border-radius:4px;cursor:pointer;border:1px solid #fff;background:transparent;color:#fff}
.zy-consent button#zy-consent-yes{background:#fff;color:#12283f;font-weight:600}
@media(max-width:560px){.zy-consent{left:10px;right:10px;bottom:10px;padding:12px 14px;gap:10px}.zy-consent-btns{width:100%}.zy-consent-btns button{flex:1 1 0}}
</style>
<script>
(function(){
  var box=document.getElementById('zy-consent');
  if(!box)return;
  function choice(){try{return localStorage.getItem('zy_consent');}catch(e){return null;}}
  function show(){box.style.display='flex';document.documentElement.classList.add('zy-consent-open');}
  function hide(){box.style.display='none';document.documentElement.classList.remove('zy-consent-open');}
  function set(v){
    try{localStorage.setItem('zy_consent',v);}catch(e){}
    if(v==='granted'&&window.zyLoadGA){window.zyLoadGA();}
    hide();
  }
  var yes=document.getElementById('zy-consent-yes'), no=document.getElementById('zy-consent-no');
  if(yes)yes.addEventListener('click',function(){set('granted');});
  if(no)no.addEventListener('click',function(){set('denied');});
  window.zyCookieSettings=function(){show();};
  if(!choice()){show();}
})();
</script>
<script>(function(){var h=document.querySelector('.site-head'),b=h&&h.querySelector('.nav-toggle');if(!h||!b)return;b.addEventListener('click',function(){var o=h.classList.toggle('nav-open');b.setAttribute('aria-expanded',o?'true':'false');});Array.prototype.forEach.call(h.querySelectorAll('.nav a'),function(a){a.addEventListener('click',function(){h.classList.remove('nav-open');b.setAttribute('aria-expanded','false');});});})();</script>
"""

PRICE_SECTION = """<h2>Capacity and price bands</h2>
    <p>Four sewing lines, around <strong>90,000 pieces a month deliverable</strong> (wash-dependent), across jeans, jackets, dresses, skirts and shirts. Bands are <strong>FOB Shenzhen and include the wash</strong>; a new wash development or heavy hand placement is quoted as its own line, and custom trims are quoted separately above.</p>
    <table class="fact-table">
      <caption>Price bands by category (FOB Shenzhen, wash included)</caption>
      <thead><tr><th>Category (linked to the range)</th><th>Band (USD per piece)</th></tr></thead>
      <tbody>
        <tr><th><a href="/jeans/">Women's jeans</a></th><td>from 13.97 (13.97&ndash;19.12)</td></tr>
        <tr><th><a href="/jeans/">Men's jeans</a></th><td>18&ndash;26</td></tr>
        <tr><th><a href="/denim-jackets/">Standard denim jackets</a></th><td>16.57&ndash;22.7</td></tr>
        <tr><th><a href="/custom-eyelet-denim-jacket/">Eyelet lace-up jacket</a></th><td>17.65&ndash;23.53</td></tr>
        <tr><th><a href="/denim-shirts/">Denim shirts</a></th><td>14.80&ndash;18.80</td></tr>
        <tr><th><a href="/denim-dresses/">Dresses &amp; skirts</a></th><td>14&ndash;19</td></tr>
        <tr><th><a href="/custom-denim-shorts/">Shorts</a></th><td>12.50&ndash;14.50</td></tr>
      </tbody>
    </table>
    <p class="note">Bands overlap because price follows fabric weight, wash steps and trims rather than the category label: men's jeans start higher than women's because they use heavier denim and more wash steps; shirts start lowest (lighter cloth, fewer operations); and the eyelet jacket sits at the top of the jacket range because of the eyelet, tie and bow work. <a href="/moq-sampling-tooling/">MOQ, sampling and tooling</a> has the full tooling table.</p>

    <h2>How a private label order runs</h2>"""

TRIMS_TABLE = """<table class="fact-table">
      <caption>Custom trims: minimums and one-off costs</caption>
      <thead><tr><th>Trim</th><th>Minimum and cost</th></tr></thead>
      <tbody>
        <tr><th>Custom buttons</th><td><strong>2,000 pieces</strong> per pattern; mould <strong>USD 80</strong> per pattern</td></tr>
        <tr><th>Custom woven labels</th><td><strong>2,000 pieces</strong>; <strong>USD 50 total</strong> per 2,000 pieces</td></tr>
        <tr><th>Custom hangtags</th><td><strong>2,000 pieces</strong> minimum; cost quoted per design; no mould</td></tr>
        <tr><th>Custom leather patches (real leather or Jacron)</th><td><strong>150 pieces per pattern</strong>, combinable across colours and styles of the same pattern; mould <strong>USD 30</strong> per pattern</td></tr>
        <tr><th>Stock buttons, rivets and labels</th><td>No minimum beyond the garment; no tooling, quoted inside the unit price</td></tr>
      </tbody>
    </table>"""


def main():
    pl = rd("private-label/index.html")

    # 1. head: GA init
    if "zyLoadGA" not in pl and "</head>" in pl:
        pl = pl.replace("</head>", GA_INIT + "</head>", 1)
        LOG.append("ok      PL: GA init added in head")

    # 1b. tail: WA button, evt.js, consent, nav toggle
    if "nav-open" not in pl:
        if "</footer>\n</body>" in pl:
            pl = pl.replace("</footer>\n</body>", "</footer>\n" + TAIL + "</body>", 1)
            LOG.append("ok      PL: tail added (WA, evt.js, consent, menu JS)")
        else:
            LOG.append("MISSING PL tail anchor")

    # 2. sampling note
    old_row = "<tr><th>Sampling</th><td>USD 45 simple (7&ndash;10 working days) or USD 100 with a new wash (15&ndash;20 working days), credited against the bulk invoice.</td></tr>"
    new_row = ("<tr><th>Sampling</th><td>USD 45 simple (7&ndash;10 working days) or USD 100 with a new wash "
               "(15&ndash;20 working days), credited against the bulk invoice. The 10&ndash;15 day figure quoted "
               "elsewhere is the blended planning range; the split above is the honest planning figure.</td></tr>")
    if old_row in pl:
        pl = pl.replace(old_row, new_row, 1)
        LOG.append("ok      PL: sampling range note")
    elif "blended planning range" not in pl:
        LOG.append("MISSING PL sampling row")

    # 3. capacity + price bands section
    if "Capacity and price bands" not in pl:
        anchor = "<h2>How a private label order runs</h2>"
        if anchor in pl:
            pl = pl.replace(anchor, PRICE_SECTION, 1)
            LOG.append("ok      PL: capacity + price bands section inserted")
        else:
            LOG.append("MISSING PL how-it-runs anchor")

    # 5. trims table -> 2 columns (Trim | Minimum and cost)
    m = re.search(r'<div class="table-scroll[^>]*><table class="fact-table"><caption>Custom trims: minimums and one-off costs</caption>.*?</table></div>', pl, re.S)
    if m:
        pl = pl[:m.start()] + TRIMS_TABLE + pl[m.end():]
        LOG.append("ok      PL: trims table -> 2 columns")
    elif "Minimum and cost" not in pl:
        LOG.append("MISSING PL trims table anchor")

    wr("private-label/index.html", pl)

    # 4. CSS: WA safe area + iOS layer
    css = rd("assets/style.css")
    if "safe-area-inset-bottom" not in css:
        css = css.rstrip() + """
/* ---------- audit P5: WhatsApp button stability (safe area + layer) ---------- */
.wa{right:calc(14px + env(safe-area-inset-right,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:55;-webkit-transform:translate3d(0,0,0);transform:translate3d(0,0,0)}
@media (max-width:700px){
  html.zy-consent-open .wa{bottom:calc(184px + env(safe-area-inset-bottom,0px))}
}
"""
        io.open(CSS, "w", encoding="utf-8", newline="\n").write(css)
        LOG.append("ok      style.css: WA safe-area + layer rules")

    n_v = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        if "/assets/style.css?v=3" in t:
            t = t.replace("/assets/style.css?v=3", "/assets/style.css?v=4")
            io.open(f, "w", encoding="utf-8", newline="\n").write(t)
            n_v += 1
    LOG.append("ok      cache-bust: style.css?v=4 on %d pages" % n_v)

    # sitemap timestamp
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    wr("sitemap.xml", sm)
    LOG.append("ok      sitemap lastmod -> %s (%d)" % (now, k))

    print("\n".join(LOG))
    t = rd("private-label/index.html")
    print("\nverify: menuJS=%s | wa=%s | evt=%s | consent=%s | capacity=%s | bands=%s | trims-scroll=%d | 2col-trims=%s | sampling=%s | v4=%s | GA=%s" %
          ("nav-open" in t, 'class="wa"' in t, "evt.js" in t, "zy-consent" in t,
           "Capacity and price bands" in t, "Women's jeans" in t and "/jeans/" in t,
           t.count("trims-scroll"), "Minimum and cost" in t, "blended planning range" in t,
           "style.css?v=4" in t, "zyLoadGA" in t))
    return 0


if __name__ == "__main__":
    sys.exit(main())
