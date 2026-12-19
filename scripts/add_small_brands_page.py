# -*- coding: utf-8 -*-
"""
New English buyer-intent page: /denim-manufacturer-for-small-brands/
Targets: "small batch denim manufacturer", "denim manufacturer for small brands", "denim manufacturer for startups".
Distinct from /denim-manufacturer-china/ (sourcing from China), /private-label/ (branding/trims) and
/moq-sampling-tooling/ (MOQ mechanics): this page is the first-order path for small brands and startups.

Also: internal links from DMC, private-label, MOQ, first-collection blog, low-MOQ blog; llms.txt; sitemap.
"""
import datetime
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
JEANS = os.path.join(ROOT, "jeans", "index.html")
PL = os.path.join(ROOT, "private-label", "index.html")
DIR = os.path.join(ROOT, "denim-manufacturer-for-small-brands")
URL = "https://zuoyugarment.com/denim-manufacturer-for-small-brands/"
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LLMS = os.path.join(ROOT, "llms.txt")
LOG = []

TITLE = "Small-Batch Denim Manufacturer for Small Brands | Zuoyu"
DESC = ("Small-batch denim manufacturing for small brands and startups: MOQ 150 pieces per style per colour, "
        "samples 7-10 or 15-20 days, bulk 30-35 days, FOB Shenzhen.")
H1 = "Denim manufacturing for small brands and startups"

FAQ = [
    ("Can I order just one style at 150 pieces?",
     "Yes. 150 pieces per style per colour is the smallest order we take, so one style in one colour is a real "
     "first drop. A two-colour style is 150 + 150 = 300 pieces and a three-colour style is 450; the minimum is not "
     "shared across colours."),
    ("How much does a 150-piece first order cost?",
     "At the women's jeans band of USD 13.97-19.12 per piece, 150 pieces is roughly USD 2,100-2,900 FOB Shenzhen, "
     "including the standard wash. Add the sample (USD 45 simple, credited against bulk, or USD 100 with a new wash) "
     "and any custom trims. Men's jeans run USD 18-26, jackets USD 16.57-22.7, shirts USD 14.80-18.80, dresses and "
     "skirts USD 14-19, shorts USD 12.50-14.50. Freight, duty and your own labels are extra. A costed quotation takes "
     "2 working days."),
    ("I don't have a tech pack or a design team. Can you still make it?",
     "Yes. Send a reference garment, photographs or a competitor sample and we will tell you what to decide before "
     "sampling: fit, fabric weight (8-16 oz), wash direction, size range and trims. We develop from your brief or "
     "adapt one of our existing blocks; we do not do trend forecasting or full collection design."),
    ("How long from first email to shipment?",
     "About 7-9 weeks for a first order: 2 working days for a costed quotation, 7-10 working days for a simple sample "
     "or 15-20 with a new wash, then 30-35 days bulk after sample approval and the 30% deposit. Additional sample "
     "rounds add time. Wash approval is normally the step that decides the launch date."),
    ("Can I put two or three styles in one order?",
     "Yes. Each style and colour needs its own 150 pieces, but we can run several styles in the same production "
     "window, which keeps sampling, wash approval and shipping together. One shared wash standard shortens the "
     "critical path. Confirm the production window at quotation."),
    ("What happens on a reorder?",
     "A reorder of the same style and pattern does not pay the button or patch moulds again, and the wash standard is "
     "already sealed. Bulk is 30-35 days after approval and deposit. Reordering a best seller is the cheapest way to "
     "grow a small brand."),
    ("Do you have the certificates big retailers ask for?",
     "We hold a SMETA 4-pillar audit (audit ZAA600231250, site ZS1000118641, company ZC5000099737, SGS-China, "
     "21 September 2026), a US CPSIA General Certificate of Conformity and a RoHS certificate. We do not hold "
     "OEKO-TEX Standard 100, GRS/RCS, amfori BSCI or ISO 9001, and we do not claim them."),
]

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


def main():
    jeans = io.open(JEANS, encoding="utf-8").read()
    pl = io.open(PL, encoding="utf-8").read()
    header = re.search(r'<header class="site-head">.*?</header>', jeans, re.S).group(0)
    footer = re.search(r'<footer class="site-foot">.*?</footer>', jeans, re.S).group(0)
    m = re.search(r'<style>\s*\.adq-grid.*?</script>', pl, re.S)
    if not m:
        print("missing form block in /private-label/")
        return 1
    form_block = m.group(0)

    faq_html = "".join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in FAQ)

    def table(rows, headers, caption):
        head = "".join("<th>%s</th>" % h for h in headers)
        body = "".join("<tr><th>%s</th><td>%s</td></tr>" % r for r in rows)
        return ('<table class="fact-table"><caption>%s</caption><thead><tr>%s</tr></thead>'
                '<tbody>%s</tbody></table>' % (caption, head, body))

    cost_rows = [
        ("Women's jeans, 150 pcs", "USD 13.97&ndash;19.12 per piece &rarr; roughly <strong>USD 2,100&ndash;2,900</strong> FOB Shenzhen, wash included"),
        ("Sample, one style", "USD 45 simple (7&ndash;10 working days) or USD 100 with a new wash (15&ndash;20 working days); the first sample per style is credited against bulk"),
        ("Custom woven labels", "2,000 pieces minimum; USD 50 total per 2,000 pieces"),
        ("Leather patch", "150 pieces per pattern (combinable across colours and styles); mould USD 30 per pattern"),
        ("Custom buttons", "2,000 pieces per pattern; mould USD 80 per pattern"),
        ("Other categories", "Men's jeans USD 18&ndash;26 &middot; jackets 16.57&ndash;22.7 &middot; eyelet jacket 17.65&ndash;23.53 &middot; shirts 14.80&ndash;18.80 &middot; dresses &amp; skirts 14&ndash;19 &middot; shorts 12.50&ndash;14.50"),
    ]
    graph = [
        {"@type": "Service", "name": "Small-batch denim manufacturing for small brands and startups",
         "serviceType": "Small-batch custom denim garment manufacturing",
         "provider": {"@id": "https://zuoyugarment.com/#organization"},
         "areaServed": ["United States", "United Kingdom", "European Union", "Canada", "Australia", "Israel"],
         "url": URL, "description": DESC},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://zuoyugarment.com/"},
            {"@type": "ListItem", "position": 2, "name": "Denim manufacturer China", "item": "https://zuoyugarment.com/denim-manufacturer-china/"},
            {"@type": "ListItem", "position": 3, "name": "For small brands", "item": URL}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))

    page = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="%(url)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Zuoyu Garment">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta name="theme-color" content="#12283f">
<link rel="stylesheet" href="/assets/style.css?v=4">
%(ga)s<script type="application/ld+json">%(ld)s</script>
</head>
<body>
%(header)s
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/denim-manufacturer-china/">Denim manufacturer China</a><span>/</span>For small brands</nav></div>
  <div class="page-head"><div class="wrap">
    <span class="kicker">Small-batch OEM &middot; first orders</span>
    <h1>%(h1)s</h1>
    <p class="lede" style="max-width:70ch">150 pieces per style per colour is the smallest order we take. One style, one colour, one wash is a real first drop &mdash; sampled in 7&ndash;10 days for a simple style (15&ndash;20 with a new wash), bulk in 30&ndash;35 days, FOB Shenzhen.</p>
  </div></div>

  <section><div class="wrap">
    <div class="answer">
      <p><strong>Short answer:</strong> if you run a small brand or a first-time label, start with one style at <strong>150 pieces per colour</strong>. A simple style samples in 7&ndash;10 working days (USD 45, credited against bulk); a new wash takes 15&ndash;20; bulk runs 30&ndash;35 days after approval. You do not need a design team &mdash; a reference garment, a few photographs and a size range are enough to quote.</p>
    </div>

    <h2>Why 150 pieces is a real first order</h2>
    <p>Most factories quote 500 or 1,000 pieces per style because changing over a line costs time. We keep four sewing lines in Dayong, Zhongshan, and we run 150-piece orders between bigger ones. That makes one style in one colour a sensible first drop: enough to sell through a small launch or test a fit and a wash, not so much that your cash is sitting in a stockroom.</p>
    <p>Each style and colour carries its own 150 pieces. A two-colour style is 150 + 150 = 300 pieces; a three-colour style is 450. Adding a colour later means another 150 pieces in that colour &mdash; the minimum is not shared across colours. If you are weighing styles, <a href="/blog/first-denim-collection-capsule/">the six-style capsule guide</a> shows the order we would start with.</p>

    <h3>What a 150-piece first drop costs</h3>
    <p>Illustrative only &mdash; both the band and the total move with fabric weight, wash steps and trims, and a costed quotation takes 2 working days:</p>
    %(cost)s
    <p class="note">Freight, duty, your own hangtags and any local labelling are extra. All garment bands are FOB Shenzhen and include the standard wash (stone, enzyme, laser whiskers, ozone); a new wash development or heavy hand placement is quoted as its own line. <a href="/private-label/">Trims, labels and hangtags</a> are quoted separately.</p>

    <h2>What you need to start (no design team required)</h2>
    <table class="fact-table">
      <caption>The brief we need to quote</caption>
      <tbody>
        <tr><th>One style reference</th><td>A tech pack, a reference garment, or clear photographs of a jean you already own; the closer the reference, the fewer sample rounds.</td></tr>
        <tr><th>Fit and size range</th><td>Our blocks cover women's W24&ndash;W34 and men's W28&ndash;W44 (EU 34&ndash;46); tell us the size range and key measurements, or send your own size chart.</td></tr>
        <tr><th>Fabric and wash direction</th><td>Denim weight 8&ndash;16 oz (12&ndash;14 oz is the classic starting point) and a wash reference: stone, enzyme, laser whiskers or ozone. Wash is included in the band.</td></tr>
        <tr><th>Trims and brand assets</th><td>Optional at quotation: woven label, leather patch, hangtag, custom buttons. You can start with stock trims and add custom labels on the reorder.</td></tr>
        <tr><th>Delivery window and port</th><td>FOB Shenzhen. Tell us the launch date you are working back from; we will say plainly whether it is realistic.</td></tr>
      </tbody>
    </table>

    <h2>A realistic first order, week by week</h2>
    <table class="fact-table">
      <caption>From first email to FOB Shenzhen</caption>
      <thead><tr><th>Step</th><th>What happens</th><th>Time</th></tr></thead>
      <tbody>
        <tr><th>1. Brief and quote</th><td>You send the reference, size range and quantity; we reply within 1 working day and send a costed quotation in 2.</td><td>2 working days</td></tr>
        <tr><th>2. Sample</th><td>One sample per style with a measurement report and daylight photographs. Simple styles 7&ndash;10 working days; a new wash 15&ndash;20.</td><td>1&ndash;3 weeks</td></tr>
        <tr><th>3. Sample approval</th><td>You approve fit and wash; the wash standard is sealed. Extra rounds are charged at the same rate and not credited.</td><td>2&ndash;5 days</td></tr>
        <tr><th>4. Bulk</th><td>Starts after sample approval and the 30%% deposit; 30&ndash;35 days for the run. Payment 30%% deposit, 70%% against copy of the bill of lading.</td><td>30&ndash;35 days</td></tr>
        <tr><th>5. Ship</th><td>Packing, carton marks and shipping documents; FOB Shenzhen.</td><td>&mdash;</td></tr>
      </tbody>
    </table>
    <p class="note">Wash approval is normally the step that decides your launch date, so agree the finish at sampling, not at bulk. Order labels and patches at sampling too &mdash; branded trims can arrive later than the fabric.</p>

    <h2>What you get on the first order</h2>
    <ul>
      <li><strong>Pattern making and grading</strong> for your size range, from your reference or our block.</li>
      <li><strong>One sample per style</strong> with a measurement report and daylight photographs; the first sample per style is credited against bulk.</li>
      <li><strong>A sealed wash standard</strong> so the bulk matches the sample you approved.</li>
      <li><strong>Trims and packaging</strong> &mdash; stock buttons, rivets and labels, or your own woven label, patch and hangtag.</li>
      <li><strong>Audit references</strong> you can check: SMETA 4-pillar ZAA600231250 / ZS1000118641 / ZC5000099737.</li>
    </ul>

    <h2>What we do not do (so you can plan)</h2>
    <ul>
      <li><strong>No orders under 150 pieces per style per colour.</strong> That is the floor, not a negotiation position.</li>
      <li><strong>No GRS, OEKO-TEX, BSCI or ISO 9001 certificates.</strong> We hold SMETA 4-pillar, US CPSIA GCC and RoHS and say exactly that; if your retailer requires GRS recycled content, we are not the right factory yet.</li>
      <li><strong>No trend forecasting or full collection design.</strong> We develop from your brief or adapt our blocks; you bring the fit, the fabric direction and the brand.</li>
      <li><strong>No freight or duty baked into the band.</strong> Prices are FOB Shenzhen; your forwarder or ours quotes the rest.</li>
    </ul>

    <h2>Capacity and where the small orders fit</h2>
    <p>Four sewing lines, 62 staff, 2,300 m&sup2; in Dayong, Zhongshan &mdash; the denim cluster an hour from Shenzhen. Around <strong>90,000 pieces a month deliverable</strong> (wash-dependent), and small runs are scheduled around the larger ones, which is why the floor is 150 pieces rather than 500. <a href="/about/">About the factory</a> and <a href="/capabilities/">capabilities</a> have the detail.</p>

    <h2>Where to go next</h2>
    <ul>
      <li><a href="/jeans/">Jeans manufacturing</a> &mdash; blocks, washes and size ranges</li>
      <li><a href="/moq-sampling-tooling/">MOQ, sampling and tooling</a> &mdash; what 150 buys and what each trim costs</li>
      <li><a href="/private-label/">Private label</a> &mdash; labels, patches, hangtags and packaging</li>
      <li><a href="/how-to-order/">How to order: step by step</a></li>
      <li><a href="/blog/low-moq-denim-manufacturing-150-pieces/">Low MOQ denim at 150 pieces</a> &mdash; what is realistic</li>
    </ul>

    <div class="divider-label">Buyer questions</div>
    <div class="faq">
      %(faq)s
    </div>
    <p class="note" style="margin-top:2rem">Still unanswered? <a href="/contact/">Send the question</a> &mdash; we answer within 1 working day.</p>
  </div></section>

  %(form)s

  <section class="cta-strip"><div class="wrap">
    <div><h2>Start with one style</h2><p>Send a reference garment or tech pack, the size range and the quantity. We reply within 1 working day; the costed quotation follows within 2.</p></div>
    <a class="btn btn-ghost" href="/how-to-order/">How ordering works</a>
  </div></section>
</main>
%(footer)s
%(tail)s</body>
</html>
""" % {"title": TITLE, "desc": DESC, "url": URL, "h1": H1, "ld": ld, "ga": GA_INIT, "header": header,
       "footer": footer, "faq": faq_html, "form": form_block, "tail": TAIL,
       "cost": table(cost_rows, ["Item", "Indicative cost"], "A 150-piece first drop, itemised")}

    os.makedirs(DIR, exist_ok=True)
    io.open(os.path.join(DIR, "index.html"), "w", encoding="utf-8", newline="\n").write(page)
    LOG.append("ok  wrote /denim-manufacturer-for-small-brands/ (%d bytes)" % len(page))

    # ---------------- internal links
    links = [
        ("denim-manufacturer-china/index.html",
         '<li><a href="/jeans/">Jeans manufacturing</a> &mdash; blocks, washes and size ranges</li>',
         '<li><a href="/jeans/">Jeans manufacturing</a> &mdash; blocks, washes and size ranges</li>\n        <li><a href="/denim-manufacturer-for-small-brands/">Small brands and first orders</a> &mdash; how a 150-piece first drop runs</li>'),
        ("private-label/index.html",
         '<li><a href="/how-to-order/">How to order: step by step</a></li>',
         '<li><a href="/how-to-order/">How to order: step by step</a></li>\n      <li><a href="/denim-manufacturer-for-small-brands/">Small brands and first orders</a> &mdash; the 150-piece route</li>'),
        ("blog/first-denim-collection-capsule/index.html",
         '<h2>Where to go next</h2>\n<ul>',
         '<h2>Where to go next</h2>\n<ul>\n      <li><a href="/denim-manufacturer-for-small-brands/">Denim manufacturing for small brands</a> &mdash; the 150-piece first drop, step by step</li>'),
        ("blog/low-moq-denim-manufacturing-150-pieces/index.html",
         '<h2>Where to go next</h2>\n<ul>',
         '<h2>Where to go next</h2>\n<ul>\n      <li><a href="/denim-manufacturer-for-small-brands/">Denim manufacturing for small brands and startups</a> &mdash; the first-order route</li>'),
    ]
    for rel, old, new in links:
        path = os.path.join(ROOT, rel)
        t = io.open(path, encoding="utf-8", errors="ignore").read()
        if old in t and "/denim-manufacturer-for-small-brands/" not in t:
            t = t.replace(old, new, 1)
            io.open(path, "w", encoding="utf-8", newline="\n").write(t)
            LOG.append("ok  link added: %s" % rel)
        else:
            LOG.append("skip link: %s" % rel)

    # MOQ page: sentence appended to the tooling paragraph
    moq_path = os.path.join(ROOT, "moq-sampling-tooling", "index.html")
    t = io.open(moq_path, encoding="utf-8", errors="ignore").read()
    old = "and the button and patch unit costs come in the trims line of the quotation.</p>"
    if old in t and "/denim-manufacturer-for-small-brands/" not in t:
        t = t.replace(old, "and the button and patch unit costs come in the trims line of the quotation. Planning a first order? <a href=\"/denim-manufacturer-for-small-brands/\">Denim manufacturing for small brands and startups</a> walks through the 150-piece route.</p>", 1)
        io.open(moq_path, "w", encoding="utf-8", newline="\n").write(t)
        LOG.append("ok  link added: moq-sampling-tooling")
    else:
        LOG.append("skip link: moq-sampling-tooling")

    # ---------------- llms.txt
    ll = io.open(LLMS, encoding="utf-8").read()
    if "/denim-manufacturer-for-small-brands/" not in ll:
        line = ("- [Small-batch denim manufacturing for small brands and startups](%s): MOQ 150 per style per colour; "
                "first-order route with sample/bulk timing and a 150-piece cost example.\n" % URL)
        ll = ll.replace("## Ordering", line + "\n## Ordering", 1) if "## Ordering" in ll else ll.rstrip() + "\n\n" + line
        io.open(LLMS, "w", encoding="utf-8", newline="\n").write(ll)
        LOG.append("ok  llms.txt: small-brands entry")

    # ---------------- sitemap
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = io.open(SITEMAP, encoding="utf-8").read()
    if URL not in sm:
        sm = sm.replace("</urlset>",
                        '  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>'
                        % (URL, now))
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)
    LOG.append("ok  sitemap: %d urls, lastmod %s" % (sm.count("<loc>"), now))

    print("\n".join(LOG))
    t = io.open(os.path.join(DIR, "index.html"), encoding="utf-8").read()
    import json as _j
    ok_ld = all(isinstance(_j.loads(x), dict) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S))
    print("\nverify: h1=%s | tables=%d | faq=%d | form=%s | LD=%s | menuJS=%s | wa=%s | consent=%s | links=%s" %
          (re.search(r"<h1>(.*?)</h1>", t).group(1), t.count("<table"), t.count("<details"),
           'id="adq-form"' in t, ok_ld, "nav-open" in t, 'class="wa"' in t, "zy-consent" in t,
           all(x in t for x in ('href="/jeans/"', 'href="/private-label/"', 'href="/moq-sampling-tooling/"'))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
