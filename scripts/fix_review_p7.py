# -*- coding: utf-8 -*-
"""
P7: third-party review round (2026-12-24) + the leftover small fixes.

1. Entry points: header gets a Services menu (Private label / Small brands / Low MOQ); footer gets
   Small brands + Low MOQ links; "Factory & Certifications" nav label shortened to "Certifications".
2. Titles with numbers: weight guide (580-830 g), Sedex article (ZAA/ZC refs), small brands (MOQ 150),
   capabilities (90,000/month), contact (1-day reply / 2-day quote).
3. Contextual links from info pages to commercial pages: weight guide, size chart, Sedex article.
4. Jeans page + home jeans card: women's from USD 13.97 and men's USD 18-26 (was men's only).
5. Small brands: form heading/bullets tailored to first orders; hangtag row in the cost table;
   "7-10 working days for a simple style" restored.
6. "shirts start lowest" fixed (women's jeans start lowest at 13.97); "Mould or sample 5-7 days"
   made unambiguous; 22.7 -> 22.70 everywhere; footer wash line splits standard vs development.
7. New /low-moq-denim-manufacturer/ landing page (title, price bands, timeline, trims, FAQ, form).
8. /blog/moq-sampling-tooling/ -> redirect stub to /moq-sampling-tooling/ (reviewer's URL; no internal
   link pointed there).
9. WhatsApp floating button moved into the header row on phones (no longer covers body text).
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
LOG = []
TODAY = "2026-12-24"


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    os.makedirs(os.path.dirname(os.path.join(ROOT, rel)) or ".", exist_ok=True)
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label="", required=True):
    t = rd(rel)
    if old not in t:
        if required:
            LOG.append("MISSING %-36s %s" % (rel, (label or old)[:60].replace("\n", " ")))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok      %-36s %s" % (rel, (label or old)[:56]))
    return 1


def sub(rel, pattern, new, label="", count=1, flags=re.S):
    t = rd(rel)
    t2, n = re.subn(pattern, new, t, count=count, flags=flags)
    if n == 0:
        LOG.append("MISSING %-36s %s" % (rel, (label or pattern)[:60]))
        return 0
    wr(rel, t2)
    LOG.append("ok      %-36s %s (x%d)" % (rel, (label or pattern)[:50], n))
    return n


def set_meta(rel, title=None, desc=None, og_title=None, og_desc=None, label=""):
    t = rd(rel)
    n = 0
    if title:
        t, k = re.subn(r"<title>[^<]*</title>", lambda m: "<title>%s</title>" % title, t, count=1)
        n += k
    if desc:
        t, k = re.subn(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + desc + m.group(2), t, count=1)
        n += k
    if og_title:
        t, k = re.subn(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + og_title + m.group(2), t, count=1)
        n += k
    if og_desc:
        t, k = re.subn(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + og_desc + m.group(2), t, count=1)
        n += k
    wr(rel, t)
    LOG.append("ok      %-36s meta/title updated (%d)" % (rel, n))
    return n


NAV_NEW = """<nav class="nav" id="site-nav" aria-label="Main">
    <a href="/#products">Products</a>
    <div class="nav-group">
      <a href="/private-label/" class="nav-group-link" aria-haspopup="true">Services</a>
      <div class="nav-drop" role="group" aria-label="Services">
        <a href="/private-label/">Private label</a>
        <a href="/denim-manufacturer-for-small-brands/">Small brands &amp; startups</a>
        <a href="/low-moq-denim-manufacturer/">Low MOQ (150 pcs)</a>
      </div>
    </div>
    <a href="/capabilities/">Capabilities</a>
    <a href="/factory-certifications/">Certifications</a>
    <a href="/cases/">Cases</a>
    <a href="/faq/">FAQ</a>
    <a href="/tools/">Tools</a>
    <a href="/blog/">Guides</a>
    <a href="/about/">About</a>
    <a href="/contact/">Contact</a>
  <span class="lang-switch" aria-label="Guides in other languages"><a href="/es/cuanto-pesa-un-pantalon-vaquero/" hreflang="es" lang="es" title="Guía en español">ES</a><a href="/fr/combien-pese-un-jean/" hreflang="fr" lang="fr" title="Guide en français">FR</a><a href="/nl/hoe-zwaar-is-een-spijkerbroek/" hreflang="nl" lang="nl" title="Gids in het Nederlands">NL</a></span></nav>"""

CSS_ADD = """
/* ---------- P7: services menu, header WhatsApp on phones ---------- */
.nav-group{position:relative;display:inline-flex;align-items:center}
.nav-group-link::after{content:"\\25BE";font-size:.66em;margin-left:.28em;opacity:.55;position:relative;top:-.05em}
.nav-drop{display:none;position:absolute;top:100%;left:-.7rem;min-width:226px;background:#fff;border:1px solid var(--line,#ddd);border-radius:8px;box-shadow:0 12px 30px rgba(18,38,61,.16);padding:.4rem 0;z-index:65}
.nav-group:hover .nav-drop,.nav-group:focus-within .nav-drop{display:block}
.nav-drop a{display:block;padding:.55rem .95rem;font-size:.84rem;line-height:1.35;white-space:nowrap;color:var(--ink-2,#555);border-bottom:0;text-decoration:none}
.nav-drop a:hover{background:#f6f5f1;color:var(--ink,#12283f)}
@media (max-width:700px){
  .nav-group{display:block;width:100%}
  .nav-group-link::after{content:"";margin:0}
  .nav-drop{display:block;position:static;min-width:0;border:0;border-radius:0;box-shadow:none;padding:0 0 .35rem .9rem;background:transparent}
  .nav-drop a{padding:.32rem 0;font-size:.84rem;border-bottom:1px solid #f0efe9}
  .wa{top:10px;bottom:auto;right:111px;width:38px;height:38px;padding:.3rem;z-index:56}
  .wa-ico{width:20px;height:20px}
  html.zy-consent-open .wa{bottom:auto}
}
"""


def global_changes():
    pages = glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
    n_nav = n_foot = n_wash = n_ws = n_css = 0
    for f in pages:
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        o = t
        # nav
        t = re.sub(r'<nav class="nav" id="site-nav" aria-label="Main">.*?</nav>', NAV_NEW, t, count=1, flags=re.S)
        if t != o:
            n_nav += 1
        # footer links
        if 'href="/denim-manufacturer-for-small-brands/">Small brands</a>' not in t and '<li><a href="/private-label/">Private label</a></li>' in t:
            t = t.replace('<li><a href="/private-label/">Private label</a></li>',
                          '<li><a href="/private-label/">Private label</a></li>\n      <li><a href="/denim-manufacturer-for-small-brands/">Small brands</a></li>\n      <li><a href="/low-moq-denim-manufacturer/">Low MOQ</a></li>', 1)
            n_foot += 1
        # footer wash sentence
        if "Prices are FOB Shenzhen and include the wash." in t:
            t = t.replace("Prices are FOB Shenzhen and include the wash.",
                          "Prices are FOB Shenzhen and include the standard wash (stone, enzyme, laser whiskers, ozone); new wash development or heavy hand work is quoted separately.")
            n_wash += 1
        # 22.7 -> 22.70
        t2, k = re.subn(r"22\.7(?!\d)", "22.70", t)
        n_ws += k
        t = t2
        # cache-bust
        if "style.css?v=4" in t:
            t = t.replace("style.css?v=4", "style.css?v=5")
            n_css += 1
        if t != o:
            io.open(f, "w", encoding="utf-8", newline="\n").write(t)
    LOG.append("ok      global: nav %d pages | footer links %d | footer wash %d | 22.7->22.70 x%d | css v5 %d pages" %
               (n_nav, n_foot, n_wash, n_ws, n_css))

    # shirts start lowest (home + private-label)
    for rel in ("index.html", "private-label/index.html"):
        t = rd(rel)
        old = "men's jeans start higher than women's because they use heavier denim and more wash steps; shirts start lowest (lighter cloth, fewer operations); and the eyelet"
        new = "women's jeans start lowest at USD 13.97; shirts sit at 14.80&ndash;18.80 (lighter cloth, fewer operations); men's jeans start higher than women's because they use heavier denim and more wash steps; and the eyelet"
        if old in t:
            wr(rel, t.replace(old, new, 1))
            LOG.append("ok      %-36s shirts-lowest sentence fixed" % rel)
        else:
            LOG.append("MISSING %-36s shirts-lowest sentence" % rel)

    # llms.txt 22.7 + low moq entry later
    ll = rd("llms.txt")
    ll2 = re.sub(r"22\.7(?!\d)", "22.70", ll)
    if ll2 != ll:
        wr("llms.txt", ll2)

    # CSS
    css = rd("assets/style.css")
    if "P7: services menu" not in css:
        css = css.replace("@media (min-width:701px) and (max-width:1440px){", "@media (min-width:701px) and (max-width:1600px){")
        css = css.rstrip() + "\n" + CSS_ADD
        wr("assets/style.css", css)
        LOG.append("ok      style.css: P7 block + nav breakpoint 1600")


FORM_NEW = """<style>
.adq-grid{display:grid;grid-template-columns:1fr 1.15fr;gap:2rem;align-items:start}
@media(max-width:820px){.adq-grid{grid-template-columns:1fr}}
.adq-list{margin:.4rem 0 0;padding-left:1.1rem}
.adq-list li{margin:.35rem 0}
</style>
<section id="quote"><div class="wrap">
      <div class="section-head">
        <span class="kicker">Quote</span>
        <h2>Send your first-order brief</h2>
        <p>Tell us the style, the quantity and the launch window you are working back from. We reply within one working day; a costed quotation with sample, wash, trims and tooling as separate lines follows within two working days.</p>
      </div>
      <div class="adq-grid">
        <div>
          <ul class="adq-list">
            <li><strong>Garment MOQ 150 pieces</strong> per style per colour &mdash; 2 colours = 300, 3 = 450</li>
            <li><strong>Sample USD 45</strong> simple (7&ndash;10 working days) or <strong>USD 100</strong> with a new wash (15&ndash;20); the first sample per style is credited against bulk</li>
            <li><strong>Bulk 30&ndash;35 days</strong> after sample approval and the 30%% deposit; 30/70, FOB Shenzhen</li>
            <li><strong>Bands:</strong> women's jeans from USD 13.97 &middot; men's USD 18&ndash;26 &middot; shirts 14.80&ndash;18.80 &middot; jackets 16.57&ndash;22.70 &middot; dresses &amp; skirts 14&ndash;19</li>
            <li><strong>Trims:</strong> buttons, woven labels and hangtags from 2,000 pcs; leather patches 150 per pattern, combinable across colours and styles; trim mould/sample 5&ndash;7 days</li>
          </ul>
          <p class="note">Prefer email? Write to <a href="mailto:sales2zuoyu@aliyun.com">sales2zuoyu@aliyun.com</a> or WhatsApp <a href="https://wa.me/8613827005889">+86 138 2700 5889</a>. A reference garment, a tech pack or a few photographs is enough to start; no design team needed.</p>
        </div>
        <form class="form" id="adq-form" action="/api/inquiry" method="post" novalidate>
          <div class="field">
            <label for="adq-name">Name <span class="req">*</span></label>
            <input id="adq-name" name="name" type="text" autocomplete="name" required>
          </div>
          <div class="field-row">
            <div class="field">
              <label for="adq-email">Email <span class="req">*</span></label>
              <input id="adq-email" name="email" type="email" autocomplete="email" required inputmode="email">
            </div>
            <div class="field">
              <label for="adq-company">Company</label>
              <input id="adq-company" name="company" type="text" autocomplete="organization">
            </div>
          </div>
          <div class="field">
            <label for="adq-qty">Quantity</label>
            <input id="adq-qty" name="quantity" type="text" placeholder="e.g. 150 pcs, 1 style, 2 colours">
          </div>
          <div class="field">
            <label for="adq-brief">Brief <span class="req">*</span></label>
            <textarea id="adq-brief" name="brief" rows="4" placeholder="Style (or a reference), size range, fabric/wash direction, target price, delivery window. Two lines is enough."></textarea>
          </div>
          <input type="text" name="_hp" id="adq-hp" autocomplete="off" tabindex="-1" style="position:absolute;left:-9999px" aria-hidden="true">
          <button class="btn" type="submit" id="adq-btn">Send the brief</button>
          <p id="adq-msg" class="note" role="status" hidden></p>
          <p id="adq-done" class="note" hidden><strong>Thank you &mdash; your brief is in.</strong> We reply within one working day (China time, Monday to Saturday).</p>
        </form>
      </div>
    </div></section>
<script>
(function(){
  var f=document.getElementById('adq-form'); if(!f) return;
  var msg=document.getElementById('adq-msg'), done=document.getElementById('adq-done'), btn=document.getElementById('adq-btn');
  function v(id){var e=document.getElementById(id);return e?e.value.trim():'';}
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var name=v('adq-name'), email=v('adq-email'), brief=v('adq-brief');
    function err(t){ msg.textContent=t; msg.hidden=false; }
    if(!name||!email||!brief){ err('Please fill in your name, email and the brief.'); return; }
    if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)){ err('That email address does not look right — please check it.'); return; }
    if(brief.length<6){ err('Please add a short brief (at least 6 characters) — two lines is enough.'); return; }
    var payload={name:name,company:v('adq-company'),email:email,country:'',whatsapp:'',category:'',quantity:v('adq-qty'),brief:brief,_hp:v('adq-hp'),page:location.href};
    msg.textContent='Sending…'; msg.hidden=false; btn.disabled=true; btn.textContent='Sending…';
    fetch('/api/inquiry',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)})
      .then(function(r){ if(!r.ok) throw new Error('HTTP '+r.status); return r.json(); })
      .then(function(j){ if(!j||!j.ok) throw new Error('rejected');
        f.hidden=true; if(done) done.hidden=false;
        if(window.zyEvt) window.zyEvt('quote_submit');
      })
      .catch(function(){
        err('Could not send from here. Email sales2zuoyu@aliyun.com or WhatsApp +86 138 2700 5889 — the brief reaches us either way.');
        btn.disabled=false; btn.textContent='Send the brief';
      });
  });
})();
</script>"""


def page_changes():
    # ---------- home: jeans card split
    rep("index.html", '<p class="spec"><b>From USD 18–26 / pc</b> · MOQ 150</p>',
        '<p class="spec"><b>Women\'s from USD 13.97 · Men\'s USD 18–26</b> / pc · MOQ 150</p>', "home jeans card")

    # ---------- jeans page
    set_meta("jeans/index.html",
             title="Custom Jeans Manufacturer: Women's from USD 13.97 | Zuoyu",
             desc="Custom women's jeans from USD 13.97, men's jeans USD 18–26 FOB Shenzhen. MOQ 150 pcs per style per colour, samples USD 45–100 credited, 10–15 days sampling, 30–35 days bulk.",
             og_title="Custom Jeans Manufacturer: Women's from USD 13.97 | Zuoyu",
             og_desc="Custom women's jeans from USD 13.97 and men's jeans USD 18–26 FOB Shenzhen. MOQ 150 per style per colour, samples USD 45–100 credited.")
    rep("jeans/index.html", "Typical order: 150 pieces per style per colour, from USD 18–26 per piece FOB Shenzhen, with samples in 10–15 days.",
        "Typical order: 150 pieces per style per colour &mdash; women's jeans from USD 13.97 and men's USD 18–26 per piece FOB Shenzhen, with samples in 10–15 days.", "jeans lede")
    rep("jeans/index.html", "<tr><th>Price band</th><td>USD 18–26 per piece, FOB Shenzhen, depending on fabric, wash and trim.</td></tr>",
        "<tr><th>Price band</th><td>Women's jeans from USD 13.97 (13.97–19.12); men's jeans USD 18–26 per piece, FOB Shenzhen, depending on fabric, wash and trim.</td></tr>", "jeans spec price band")
    rep("jeans/index.html", '"lowPrice": "18.00"', '"lowPrice": "13.97"', "jeans schema lowPrice")
    rep("jeans/index.html", "<tr><th>Price</th><td>USD 18-26 per piece FOB Shenzhen · women's listed styles from USD 13.97</td></tr>", "<tr><th>Price</th><td>Women's listed styles from USD 13.97 · men's USD 18-26 per piece FOB Shenzhen</td></tr>", "jeans spec Price row")
    rep("jeans/index.html", '"value": "USD 18–26 per piece"', '"value": "USD 13.97–26 per piece (women\'s from 13.97; men\'s 18–26)"', "jeans schema price range")

    # ---------- small brands
    rep("denim-manufacturer-for-small-brands/index.html",
        "sampled in 7&ndash;10 days for a simple style (15&ndash;20 with a new wash)", "sampled in 7&ndash;10 working days for a simple style (15&ndash;20 with a new wash)", "small-brands lede")
    rep("denim-manufacturer-for-small-brands/index.html",
        "<tr><th>Custom woven labels</th><td>2,000 pieces minimum; USD 50 total per 2,000 pieces</td></tr>",
        "<tr><th>Custom woven labels</th><td>2,000 pieces minimum; USD 50 total per 2,000 pieces</td></tr><tr><th>Hangtags</th><td>2,000 pieces minimum; cost quoted per design (no mould)</td></tr>", "small-brands cost table hangtag row")
    set_meta("denim-manufacturer-for-small-brands/index.html",
             title="Small-Batch Denim Manufacturer: MOQ 150 Pieces | Zuoyu",
             og_title="Small-Batch Denim Manufacturer: MOQ 150 Pieces | Zuoyu")
    # replace form block (style..script)
    sb = rd("denim-manufacturer-for-small-brands/index.html")
    m = re.search(r'<style>\s*\.adq-grid.*?</script>', sb, re.S)
    if m:
        sb = sb[:m.start()] + FORM_NEW + sb[m.end():]
        wr("denim-manufacturer-for-small-brands/index.html", sb)
        LOG.append("ok      small-brands form replaced (first-order heading/bullets)")
    else:
        LOG.append("MISSING small-brands form block")
    # where-next: add low moq + cases link
    rep("denim-manufacturer-for-small-brands/index.html",
        '<li><a href="/private-label/">Private label</a> &mdash; labels, patches, hangtags and packaging</li>',
        '<li><a href="/private-label/">Private label</a> &mdash; labels, patches, hangtags and packaging</li>\n      <li><a href="/low-moq-denim-manufacturer/">Low MOQ denim manufacturing</a> &mdash; the 150-piece minimum, price bands and timeline</li>', "small-brands where-next low moq")

    # ---------- private label: 5-7 wording + where-next low moq
    t = rd("private-label/index.html")
    t = t.replace("Mould or sample takes 5-7 days.", "Trim moulds and trim samples take 5-7 days; garment samples take 7-10 working days for a simple style or 15-20 with a new wash.")
    t = t.replace("Mould or sample takes 5&ndash;7 days.", "Trim moulds and trim samples take 5&ndash;7 days; garment samples take 7&ndash;10 working days for a simple style or 15&ndash;20 with a new wash.")
    t = t.replace("with a <strong>5&ndash;7 day</strong> mould or sample.", "with a <strong>5&ndash;7 day</strong> mould or trim sample (garment samples are 7&ndash;10 or 15&ndash;20 working days).")
    t = t.replace("mould or sample takes 5&ndash;7 days.", "trim mould or trim sample takes 5&ndash;7 days (garment samples are separate: 7&ndash;10 or 15&ndash;20 working days).")
    t = t.replace("<li><strong>Mould or sample 5&ndash;7 days</strong>; moulds are one-off and not credited against bulk</li>", "<li><strong>Trim mould or trim sample 5&ndash;7 days</strong> (garment samples are 7&ndash;10 or 15&ndash;20 working days); moulds are one-off and not credited against bulk</li>")
    t = t.replace(' <li><a href="/denim-manufacturer-for-small-brands/">Small brands and first orders</a> &mdash; the 150-piece route</li>',
                  ' <li><a href="/denim-manufacturer-for-small-brands/">Small brands and first orders</a> &mdash; the 150-piece route</li>\n      <li><a href="/low-moq-denim-manufacturer/">Low MOQ denim manufacturing</a> &mdash; 150 pieces per style, price bands and timeline</li>', 1)
    wr("private-label/index.html", t)
    LOG.append("ok      private-label: 5-7 wording + low-moq link")

    # ---------- FAQ page: 5-7 wording
    t = rd("faq/index.html")
    t = t.replace("Mould or sample takes 5-7 days.", "Trim moulds and trim samples take 5-7 days; garment samples take 7-10 working days for a simple style or 15-20 with a new wash.")
    t = t.replace("Mould or sample takes <strong>5&ndash;7 days</strong>.", "Trim moulds and trim samples take <strong>5&ndash;7 days</strong>; garment samples take <strong>7&ndash;10 working days</strong> for a simple style or <strong>15&ndash;20</strong> with a new wash.")
    wr("faq/index.html", t)
    LOG.append("ok      faq: 5-7 wording")

    # ---------- weight guide: title with number, links
    set_meta("blog/denim-weight-guide/index.html",
             title="How Much Does a Pair of Jeans Weigh? 580–830 g (1.3–1.8 lb)",
             og_title="How Much Does a Pair of Jeans Weigh? 580–830 g (1.3–1.8 lb)")
    rep("blog/denim-weight-guide/index.html",
        '<li><a href="/tools/denim-size-chart/">Denim size chart: EU, US, UK and Japan measurements</a></li></ul>',
        '<li><a href="/tools/denim-size-chart/">Denim size chart: EU, US, UK and Japan measurements</a></li><li><a href="/low-moq-denim-manufacturer/">Low MOQ denim manufacturing</a> &mdash; 150 pieces per style per colour</li><li><a href="/private-label/">Private label: labels, patches and hangtags</a></li><li><a href="/denim-manufacturer-for-small-brands/">Denim manufacturing for small brands and startups</a></li></ul>', "weight guide where-next links")
    rep("blog/denim-weight-guide/index.html",
        "Our <a href=\"/tools/\">packing calculator</a> turns pieces and ounces into cartons and cubic metres.</p>",
        "Our <a href=\"/tools/\">packing calculator</a> turns pieces and ounces into cartons and cubic metres. Planning a first order? See how <a href=\"/low-moq-denim-manufacturer/\">150 pieces per style per colour</a> works, or the <a href=\"/denim-manufacturer-for-small-brands/\">first-order route for small brands</a>.</p>", "weight guide inline links")

    # ---------- size chart: links to commercial pages
    rep("tools/denim-size-chart/index.html",
        '<section class="cta-strip"><div class="wrap">\n    <div><h2>Send us your size chart</h2>',
        '<section><div class="wrap"><p class="note">Need a factory for 150 pieces per style per colour? <a href="/low-moq-denim-manufacturer/">Low MOQ denim manufacturing</a> &middot; <a href="/denim-manufacturer-for-small-brands/">denim manufacturing for small brands and startups</a> &middot; <a href="/private-label/">private label</a>.</p></div></section>\n  <section class="cta-strip"><div class="wrap">\n    <div><h2>Send us your size chart</h2>', "size chart links")

    # ---------- Sedex: title/meta with refs + links
    set_meta("blog/sedex-audited-factory-china-verify/index.html",
             title="China Sedex Audit: Verify ZAA600231250 and ZC5000099737",
             desc="A China Sedex audit is checked in your own account, not on a logo: the ZC5000099737, ZS1000118641 and ZAA600231250 references, the CAPR, and five red flags to test.",
             og_title="China Sedex Audit: Verify ZAA600231250 and ZC5000099737")
    rep("blog/sedex-audited-factory-china-verify/index.html",
        '<li><a href="/contact/">Ask for the SMETA reference</a></li>',
        '<li><a href="/contact/">Ask for the SMETA reference</a></li>\n        <li><a href="/low-moq-denim-manufacturer/">Low MOQ denim manufacturing</a> &mdash; what a first order at 150 pieces costs and how long it takes</li>\n        <li><a href="/denim-manufacturer-for-small-brands/">Denim manufacturing for small brands and startups</a> &mdash; the first-order route</li>', "sedex where-next links")

    # ---------- capabilities / contact titles with numbers
    set_meta("capabilities/index.html",
             title="Denim Factory Capabilities: 4 Lines, 90,000 Pcs/Month | Zuoyu",
             desc="What runs in-house in Dayong: pattern making, 4 sewing lines, own laundry, laser and ozone finishing, AQL inspection. Around 90,000 pieces a month deliverable, wash-dependent.",
             og_title="Denim Factory Capabilities: 4 Lines, 90,000 Pcs/Month | Zuoyu",
             og_desc="Pattern making, 4 sewing lines, own laundry, laser and ozone finishing, AQL inspection. Around 90,000 pieces a month deliverable.")
    set_meta("contact/index.html",
             title="Contact: 1-Working-Day Reply, 2-Day Quote | Zuoyu",
             og_title="Contact: 1-Working-Day Reply, 2-Day Quote | Zuoyu")

    # ---------- MOQ page: low-moq link
    rep("moq-sampling-tooling/index.html",
        'walks through the 150-piece route.</p>',
        'walks through the 150-piece route, and <a href="/low-moq-denim-manufacturer/">low MOQ denim manufacturing</a> collects the minimum, price bands and timeline on one page.</p>', "moq page low-moq link")

    # ---------- low-moq blog: link to landing page
    rep("blog/low-moq-denim-manufacturing-150-pieces/index.html",
        '<li><a href="/denim-manufacturer-for-small-brands/">Denim manufacturing for small brands and startups</a> &mdash; the first-order route</li>',
        '<li><a href="/low-moq-denim-manufacturer/">Low MOQ denim manufacturing</a> &mdash; 150 pieces per style, price bands and timeline</li>\n      <li><a href="/denim-manufacturer-for-small-brands/">Denim manufacturing for small brands and startups</a> &mdash; the first-order route</li>', "low-moq blog link")


LOWMOQ_FAQ = [
    ("Is 150 pieces really the minimum?",
     "Yes. 150 pieces per style per colour is the smallest production order we take. A two-colour style is 150 + 150 = 300 pieces and a three-colour style is 450; the minimum is not shared across colours."),
    ("Can I split 150 pieces across sizes?",
     "Yes. The minimum is per style and per colour, not per size, so the 150 can be split across your size curve (for example 30/40/40/40 across four sizes). Send the size curve with the brief and we grade from the approved sample."),
    ("Do you charge a low-MOQ surcharge?",
     "No separate surcharge line: the price bands apply at 150 pieces. What sits outside the band is itemised: trims have their own minimums (buttons, woven labels and hangtags 2,000 pieces; leather patches 150 per pattern), trim moulds are one-off, and a new wash development or heavy hand work is quoted separately."),
    ("Can I order a sample before committing to 150 pieces?",
     "Yes. A simple style samples in 7-10 working days for USD 45; a new wash takes 15-20 working days for USD 100. The first sample per style is credited against the bulk invoice."),
    ("Can I order fewer than 150 pieces?",
     "For a production run, 150 pieces per style per colour is the floor. Below that we can quote a sample; small trial or top-up quantities are agreed case by case, so ask before you rule us out."),
    ("What about labels, patches and hangtags on a low-MOQ order?",
     "Buttons and woven labels start at 2,000 pieces (woven labels USD 50 total per 2,000); hangtags 2,000 pieces minimum, quoted per design; leather patches 150 pieces per pattern, combinable across colours and styles of the same pattern. Trim moulds are USD 80 for buttons and USD 30 for patches, one-off, and trim mould/sample takes 5-7 days."),
]

PRICE_BANDS = [
    ("Women's jeans", "/jeans/", "from USD 13.97 (13.97&ndash;19.12)"),
    ("Men's jeans", "/jeans/", "USD 18&ndash;26"),
    ("Denim shirts", "/denim-shirts/", "USD 14.80&ndash;18.80"),
    ("Standard denim jackets", "/denim-jackets/", "USD 16.57&ndash;22.70"),
    ("Eyelet lace-up jacket", "/custom-eyelet-denim-jacket/", "USD 17.65&ndash;23.53"),
    ("Dresses &amp; skirts", "/denim-dresses/", "USD 14&ndash;19"),
    ("Shorts", "/custom-denim-shorts/", "USD 12.50&ndash;14.50"),
]


def build_lowmoq():
    home = rd("index.html")
    header = re.search(r'<header class="site-head">.*?</header>', home, re.S).group(0)
    footer_start = home.find("<footer")
    footer = re.search(r'<footer class="site-foot">.*?</footer>', home, re.S).group(0)
    tail = home[footer_start + len(footer):]          # WA, evt.js, consent, nav JS...
    tail = re.sub(r'\\s*</body>\\s*</html>\\s*$', '\\n', tail, flags=re.S)
    ga = re.search(r'<script>\s*\(function\(\)\{\s*window\.dataLayer=.*?</script>\s*', home, re.S)
    ga_script = ga.group(0) if ga else ""
    faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in LOWMOQ_FAQ)
    bands = "".join('<tr><th><a href="%s">%s</a></th><td>%s</td></tr>' % (u, n, b) for n, u, b in PRICE_BANDS)
    graph = [
        {"@type": "Service", "name": "Low MOQ denim manufacturing",
         "serviceType": "Low MOQ denim garment manufacturing (150 pieces per style per colour)",
         "provider": {"@id": "https://zuoyugarment.com/#organization"},
         "areaServed": ["United States", "United Kingdom", "European Union", "Canada", "Australia", "Israel"],
         "url": "https://zuoyugarment.com/low-moq-denim-manufacturer/",
         "description": "Low MOQ denim manufacturing at 150 pieces per style per colour: samples from USD 45, bulk in 30-35 days, FOB Shenzhen."},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://zuoyugarment.com/"},
            {"@type": "ListItem", "position": 2, "name": "Capabilities", "item": "https://zuoyugarment.com/capabilities/"},
            {"@type": "ListItem", "position": 3, "name": "Low MOQ", "item": "https://zuoyugarment.com/low-moq-denim-manufacturer/"}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in LOWMOQ_FAQ]},
    ]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    title = "Low MOQ Denim Manufacturer: 150 Pieces per Style | Zuoyu"
    desc = "Low MOQ denim manufacturing: 150 pieces per style per colour, samples USD 45 (7-10 working days) or USD 100 with a new wash, bulk 30-35 days, FOB Shenzhen."
    page = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Zuoyu Garment">
<meta property="og:title" content="Low MOQ Denim Manufacturer: 150 Pieces per Style">
<meta property="og:description" content="150 pieces per style per colour, samples USD 45 (7-10 working days) or USD 100 with a new wash, bulk 30-35 days, FOB Shenzhen.">
<meta property="og:url" content="https://zuoyugarment.com/low-moq-denim-manufacturer/">
<meta property="og:image" content="https://zuoyugarment.com/assets/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://zuoyugarment.com/low-moq-denim-manufacturer/">
<link rel="stylesheet" href="/assets/style.css?v=5">
%(ga)s<script type="application/ld+json">%(ld)s</script>
</head>
<body>
%(header)s
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/capabilities/">Capabilities</a><span>/</span>Low MOQ</nav></div>
  <div class="page-head"><div class="wrap">
    <span class="kicker">Low MOQ &middot; 150 pieces per style</span>
    <h1>Low MOQ denim manufacturing: 150 pieces per style</h1>
    <p class="lede" style="max-width:70ch">150 pieces per style per colour is our minimum &mdash; two colours is 300, three is 450. Samples from USD 45 (7&ndash;10 working days), bulk in 30&ndash;35 days, FOB Shenzhen.</p>
  </div></div>

  <section><div class="wrap">
    <div class="answer">
      <p><strong>Short answer:</strong> a low MOQ order here is <strong>150 pieces per style per colour</strong>. There is no separate low-MOQ surcharge: the price bands apply at 150 pieces, and what sits outside the band is itemised &mdash; trims have their own minimums (buttons, woven labels and hangtags 2,000 pieces; leather patches 150 per pattern), trim moulds are one-off, and a new wash development or heavy hand work is quoted separately.</p>
    </div>

    <h2>Why the minimum is 150 pieces, not 500</h2>
    <p>Most factories quote 500 or 1,000 pieces per style because a line changeover costs time. We keep four sewing lines in Dayong, Zhongshan, and run 150-piece orders between bigger ones. One style in one colour at 150 pieces is enough to test a fit, a wash and a price point without tying up your cash in stock.</p>
    <p>Each style and colour carries its own 150 pieces. A two-colour style is 150 + 150 = 300 pieces; a three-colour style is 450. Adding a colour later means another 150 pieces in that colour. Around <strong>90,000 pieces a month deliverable</strong> (wash-dependent) means a small trial is a starting point, not a ceiling &mdash; see <a href="/denim-manufacturer-for-small-brands/">the first-order route for small brands</a>.</p>

    <h2>What 150 pieces buys</h2>
    <table class="fact-table">
      <caption>One style, one colour, 150 pieces</caption>
      <tbody>
        <tr><th>Garment</th><td>150 pieces in one style and one colour, from your tech pack, a reference garment or our block</td></tr>
        <tr><th>Sample</th><td><strong>USD 45</strong> simple (7&ndash;10 working days) or <strong>USD 100</strong> with a new wash (15&ndash;20 working days); the first sample per style is credited against the bulk invoice</td></tr>
        <tr><th>Wash</th><td>The standard wash (stone, enzyme, laser whiskers, ozone) is included in the band; a new wash development or heavy hand placement is quoted as its own line</td></tr>
        <tr><th>Trims</th><td>Buttons, woven labels and hangtags from 2,000 pieces; leather patches 150 per pattern, combinable across colours and styles; trim mould/sample 5&ndash;7 days</td></tr>
        <tr><th>Bulk</th><td>30&ndash;35 days after sample approval and the 30%% deposit; 30%% deposit, 70%% against copy of the bill of lading; FOB Shenzhen</td></tr>
      </tbody>
    </table>

    <h2>Price bands at 150 pieces</h2>
    <p>Bands are FOB Shenzhen and include the standard wash. They move with fabric weight, wash steps and trims, and a costed quotation against your tech pack takes 2 working days.</p>
    <table class="fact-table">
      <caption>Price bands by category (FOB Shenzhen, wash included; linked to the category pages)</caption>
      <thead><tr><th>Category</th><th>Band (USD per piece)</th></tr></thead>
      <tbody>
        %(bands)s
      </tbody>
    </table>
    <p class="note">Women's jeans start lowest at USD 13.97; shirts sit at 14.80&ndash;18.80 (lighter cloth, fewer operations); men's jeans start higher than women's because they use heavier denim and more wash steps; the eyelet lace-up jacket sits at the top of the jacket range because of the eyelet, tie and bow work.</p>

    <h2>What a 150-piece order costs &mdash; an example</h2>
    <p>Women's jeans, one style, one colour: 150 &times; USD 13.97&ndash;19.12 = <strong>USD 2,100&ndash;2,900</strong> FOB Shenzhen, wash included. Add the sample (USD 45, credited against bulk), a custom woven label (2,000 pieces, USD 50 total) and a leather patch (150 pieces + USD 30 mould) if you want them. Freight and duty are extra. Illustrative only &mdash; the band and the total follow your fabric, wash and trims.</p>

    <h2>How a 150-piece order runs</h2>
    <ol>
      <li><strong>Brief.</strong> Send a reference garment, tech pack or photographs, the size curve, fabric/wash direction and the launch window.</li>
      <li><strong>Itemised quote.</strong> Within 2 working days: garment, wash, trims and tooling as separate lines, so you can see what each brand asset costs.</li>
      <li><strong>Sample.</strong> 7&ndash;10 working days for a simple style; 15&ndash;20 with a new wash; measurement report and daylight photographs. Order labels and patches at this stage &mdash; branded trims can arrive later than the fabric.</li>
      <li><strong>Bulk.</strong> 30&ndash;35 days after sample approval and the deposit; the approved wash is the sealed standard.</li>
      <li><strong>Packing and ship.</strong> Packing, carton marks and shipping documents, FOB Shenzhen.</li>
    </ol>

    <h2>Where to go next</h2>
    <ul>
      <li><a href="/denim-manufacturer-for-small-brands/">Denim manufacturing for small brands and startups</a> &mdash; the first-order route step by step</li>
      <li><a href="/moq-sampling-tooling/">MOQ, sampling and tooling</a> &mdash; the full trim minimum and mould table</li>
      <li><a href="/private-label/">Private label</a> &mdash; labels, patches, hangtags and packaging</li>
      <li><a href="/jeans/">Jeans manufacturing</a> &mdash; blocks, washes and size ranges</li>
      <li><a href="/blog/low-moq-denim-manufacturing-150-pieces/">Low MOQ denim at 150 pieces</a> &mdash; what is realistic</li>
      <li><a href="/how-to-order/">How to order: step by step</a></li>
    </ul>

    <div class="divider-label">Buyer questions</div>
    <div class="faq">
      %(faq)s
    </div>
    <p class="note" style="margin-top:2rem">Still unanswered? <a href="/contact/">Send the question</a> &mdash; we answer within 1 working day.</p>
  </div></section>

  %(form)s

  <section class="cta-strip"><div class="wrap">
    <div><h2>Start with one style at 150 pieces</h2><p>Send a reference garment or tech pack, the size curve and the launch window. We reply within 1 working day; the costed quotation follows within 2.</p></div>
    <a class="btn btn-ghost" href="/how-to-order/">How ordering works</a>
  </div></section>
</main>
%(footer)s
%(tail)s</body>
</html>
""" % {"title": title, "desc": desc, "ga": ga_script, "ld": ld, "header": header, "footer": footer,
       "tail": tail, "faq": faq_html, "bands": bands, "form": FORM_NEW}
    wr("low-moq-denim-manufacturer/index.html", page)
    LOG.append("ok      wrote /low-moq-denim-manufacturer/ (%d bytes)" % len(page))

    # sitemap
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    url = "https://zuoyugarment.com/low-moq-denim-manufacturer/"
    if url not in sm:
        sm = sm.replace("</urlset>",
                        '  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>' % (url, now))
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    wr("sitemap.xml", sm)
    LOG.append("ok      sitemap: %d urls, lastmod %s" % (sm.count("<loc>"), now))

    # llms
    ll = rd("llms.txt")
    if "/low-moq-denim-manufacturer/" not in ll:
        line = ("- [Low MOQ denim manufacturing](https://zuoyugarment.com/low-moq-denim-manufacturer/): 150 pieces per style per colour; "
                "samples USD 45 (7-10 working days) or USD 100 with a new wash, bulk 30-35 days, price bands and timeline.\n")
        ll = ll.replace("## Ordering", line + "\n## Ordering", 1) if "## Ordering" in ll else ll.rstrip() + "\n\n" + line
        wr("llms.txt", ll)
        LOG.append("ok      llms.txt: low moq entry")


def redirect_stub():
    stub = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>MOQ, sampling and tooling — moved</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://zuoyugarment.com/moq-sampling-tooling/">
<meta http-equiv="refresh" content="0; url=/moq-sampling-tooling/">
</head>
<body>
<p>This page has moved to <a href="/moq-sampling-tooling/">MOQ, sampling and tooling</a>.</p>
</body>
</html>
"""
    wr("blog/moq-sampling-tooling/index.html", stub)
    LOG.append("ok      wrote /blog/moq-sampling-tooling/ redirect stub -> /moq-sampling-tooling/")


def main():
    global_changes()
    page_changes()
    build_lowmoq()
    redirect_stub()
    print("\n".join(LOG))
    print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))

    # ---- verification
    pages = glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
    n_serv = sum(1 for f in pages if 'class="nav-group-link"' in io.open(f, encoding="utf-8", errors="ignore").read())
    n_foot = sum(1 for f in pages if 'href="/low-moq-denim-manufacturer/">Low MOQ</a>' in io.open(f, encoding="utf-8", errors="ignore").read())
    n_css = sum(1 for f in pages if "style.css?v=5" in io.open(f, encoding="utf-8", errors="ignore").read())
    print("pages=%d | nav Services=%d | footer LowMOQ=%d | css v5=%d" % (len(pages), n_serv, n_foot, n_css))
    wg = rd("blog/denim-weight-guide/index.html")
    print("WG title:", re.search(r"<title>(.*?)</title>", wg).group(1))
    print("shirts-lowest left:", any("shirts start lowest" in rd(p) for p in ("index.html", "private-label/index.html")))
    left227 = [os.path.relpath(f, ROOT) for f in pages if re.search(r"22\.7(?!\d)", io.open(f, encoding="utf-8", errors="ignore").read())]
    print("22.7 left:", left227)
    mould = [os.path.relpath(f, ROOT) for f in pages if re.search(r"Mould or sample", io.open(f, encoding="utf-8", errors="ignore").read())]
    print("'Mould or sample' left:", mould)
    lm = rd("low-moq-denim-manufacturer/index.html")
    ok_ld = all(isinstance(json.loads(x), dict) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', lm, re.S))
    print("LowMOQ: h1=%s | tables=%d | faq=%d | form=%s | LD=%s | nav=%s | footer=%s" % (
        re.search(r"<h1>(.*?)</h1>", lm).group(1), lm.count("<table"), lm.count("<details"), 'id="adq-form"' in lm,
        ok_ld, 'class="nav-group-link"' in lm, 'href="/low-moq-denim-manufacturer/">Low MOQ</a>' in lm))
    return 0


if __name__ == "__main__":
    sys.exit(main())
