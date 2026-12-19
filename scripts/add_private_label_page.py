# -*- coding: utf-8 -*-
"""
Create the /private-label/ service page (the third-party page never arrived and /private-label/ was a 404).

Content uses only confirmed facts:
- private label scope: woven main label, care/content label, size label, leather/Jacron patch, hangtag, polybag, carton marks
- trim minimums: buttons 2,000/pattern (mould USD 80), woven labels 2,000 (USD 50 total/2,000),
  hangtags 2,000 (quoted per design), leather patches 150/pattern combinable across colours and styles of the same
  pattern (mould USD 30); mould/sample 5-7 days; moulds one-off, not credited, not repeated on reorder
- garment terms unchanged: MOQ 150/style/colour; sample USD 45/100 credited; 7-10 / 15-20 days; bulk 30-35; FOB Shenzhen
Also: footer link, blog link, llms.txt, sitemap.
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
JEANS = os.path.join(ROOT, "jeans", "index.html")
PL_DIR = os.path.join(ROOT, "private-label")
PL_URL = "https://zuoyugarment.com/private-label/"
SITEMAP = os.path.join(ROOT, "sitemap.xml")
LLMS = os.path.join(ROOT, "llms.txt")
BLOG = os.path.join(ROOT, "blog", "private-label-oem-odm", "index.html")
LOG = []

TITLE = "Private Label Denim Manufacturer: MOQ 150 | Zuoyu Garment"
DESC = ("Private label denim from 150 pieces per style per colour: woven labels, care labels, hangtags, patches, "
        "polybags and carton marks. Trim minimums and mould costs listed.")
H1 = "Private label denim manufacturing"

FAQ = [
    ("Does private label change the MOQ?",
     "No. The garment minimum stays 150 pieces per style per colour. Trims have their own minimums: buttons, woven "
     "labels and hangtags 2,000 pieces; leather patches 150 pieces per pattern, and that 150 can be combined across "
     "colours and styles that share the same pattern."),
    ("What are the trim minimums and mould costs?",
     "Buttons: 2,000 pieces per pattern, mould USD 80 per pattern. Woven labels: 2,000 pieces, USD 50 total per 2,000 "
     "pieces. Hangtags: 2,000 pieces minimum, cost quoted per design. Leather patches (real leather or Jacron): 150 "
     "pieces per pattern, mould USD 30 per pattern. Button and patch moulds are one-off: not credited against the "
     "bulk invoice, and a reorder of the same pattern does not pay them again. Mould or sample takes 5-7 days."),
    ("Can leather patches be combined across colours and styles?",
     "Yes, when they share the same pattern. The 150-piece minimum is counted per pattern, not per colour or per "
     "style, so a two-colour order and a second style using the same patch pattern can share the same 150."),
    ("What do you need to make my labels?",
     "The artwork (AI, PDF or a clear photo of a reference label), the label size, the material and the placement on "
     "the garment, plus the quantity. For care labels, send the fibre composition and care text you want printed."),
    ("Can I use stock labels and only customise the main label?",
     "Yes. Stock buttons, rivets and labels carry no tooling and are quoted inside the unit price. Customise only the "
     "trims you want to own: a custom woven main label is 2,000 pieces minimum at USD 50 total per 2,000."),
    ("Do you write the care label content?",
     "You specify the fibre composition and care text; we print it and flag anything that looks inconsistent with the "
     "fabric you ordered. In the EU, fibre composition labelling is mandatory under Regulation 1007/2011, and the "
     "care instructions must match how the garment should be treated. We do not provide legal advice on your label."),
]

TRIMS = [
    ("Custom buttons", "2,000 pieces per pattern", "Mould <strong>USD 80</strong> per pattern"),
    ("Custom woven labels", "2,000 pieces", "<strong>USD 50 total</strong> per 2,000 pieces"),
    ("Custom hangtags", "2,000 pieces minimum", "Cost quoted per design; no mould"),
    ("Custom leather patches (real leather or Jacron)",
     "150 pieces per pattern, combinable across colours and styles of the same pattern",
     "Mould <strong>USD 30</strong> per pattern"),
    ("Stock buttons, rivets and labels", "No minimum beyond the garment", "No tooling; quoted inside the unit price"),
]

FORM = """<style>
.adq-grid{display:grid;grid-template-columns:1fr 1.15fr;gap:2rem;align-items:start}
@media(max-width:820px){.adq-grid{grid-template-columns:1fr}}
.adq-list{margin:.4rem 0 0;padding-left:1.1rem}
.adq-list li{margin:.35rem 0}
</style>
<section id="quote"><div class="wrap">
      <div class="section-head">
        <span class="kicker">Quote</span>
        <h2>Send your label artwork and a brief</h2>
        <p>Tell us the styles, the quantity and which trims you want to own. We reply within one working day; a costed quotation follows within two working days with trim lines shown separately.</p>
      </div>
      <div class="adq-grid">
        <div>
          <ul class="adq-list">
            <li><strong>Garment MOQ 150 pieces</strong> per style per colour</li>
            <li><strong>Buttons 2,000/pattern</strong> &middot; mould USD 80/pattern</li>
            <li><strong>Woven labels 2,000</strong> &middot; USD 50 total per 2,000</li>
            <li><strong>Hangtags 2,000</strong> &middot; quoted per design</li>
            <li><strong>Leather patches 150/pattern</strong> &middot; mould USD 30/pattern, combinable across colours and styles</li>
            <li><strong>Mould or sample 5&ndash;7 days</strong>; moulds are one-off and not credited against bulk</li>
          </ul>
          <p class="note">Prefer email? Write to <a href="mailto:sales2zuoyu@aliyun.com">sales2zuoyu@aliyun.com</a> or WhatsApp <a href="https://wa.me/8613827005889">+86 138 2700 5889</a>. Artwork (AI, PDF or photos) and tech packs can be sent to the same address after you submit.</p>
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
            <input id="adq-qty" name="quantity" type="text" placeholder="e.g. 300 pcs, 2 styles">
          </div>
          <div class="field">
            <label for="adq-brief">Brief <span class="req">*</span></label>
            <textarea id="adq-brief" name="brief" rows="4" placeholder="Styles, labels/patches/hangtags you need, quantities, delivery window. Two lines is enough."></textarea>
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
</script>
"""


def table(rows, headers, caption):
    head = "".join("<th>%s</th>" % h for h in headers)
    body = "".join("<tr><th>%s</th><td>%s</td><td>%s</td></tr>" % r for r in rows)
    return ('<div class="table-scroll" style="overflow-x:auto"><table class="fact-table"><caption>%s</caption>'
            '<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (caption, head, body))


def main():
    if not os.path.isfile(JEANS):
        print("missing jeans page")
        return 1
    jeans = io.open(JEANS, encoding="utf-8").read()
    header = re.search(r'<header class="site-head">.*?</header>', jeans, re.S).group(0)
    footer = re.search(r'<footer class="site-foot">.*?</footer>', jeans, re.S).group(0)

    faq_html = "".join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in FAQ)
    graph = [
        {"@type": "Service", "name": "Private label denim manufacturing",
         "serviceType": "Private label denim garment manufacturing",
         "provider": {"@id": "https://zuoyugarment.com/#organization"},
         "areaServed": ["European Union", "United States", "Canada", "Australia"],
         "url": PL_URL, "description": DESC},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://zuoyugarment.com/"},
            {"@type": "ListItem", "position": 2, "name": "Capabilities", "item": "https://zuoyugarment.com/capabilities/"},
            {"@type": "ListItem", "position": 3, "name": "Private label", "item": PL_URL}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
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
<link rel="stylesheet" href="/assets/style.css?v=3">
<script type="application/ld+json">%(ld)s</script>
</head>
<body>
%(header)s
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/capabilities/">Capabilities</a><span>/</span>Private label</nav></div>
  <div class="page-head"><div class="wrap">
    <span class="kicker">Private label &middot; brand assets</span>
    <h1>%(h1)s</h1>
    <p class="lede" style="max-width:70ch">Your name on a garment we make: woven labels, care labels, hangtags, leather patches, polybags and carton marks &mdash; from 150 pieces per style per colour. Private label does not change the garment minimum; trims have their own.</p>
  </div></div>

  <section><div class="wrap">
    <div class="answer">
      <p><strong>Short answer:</strong> private label at Zuoyu means your branding on a denim garment we manufacture. The garment minimum stays <strong>150 pieces per style per colour</strong>. Trims carry separate minimums: buttons, woven labels and hangtags <strong>2,000 pieces</strong>; leather patches <strong>150 pieces per pattern</strong>, combinable across colours and styles of the same pattern. Moulds are one-off, <strong>USD 80</strong> for buttons and <strong>USD 30</strong> for patches, with a <strong>5&ndash;7 day</strong> mould or sample.</p>
    </div>

    <h2>What private label includes</h2>
    <p>Private label is the branding layer on top of OEM or ODM production. In practice it covers:</p>
    <table class="fact-table">
      <caption>Brand assets we can supply with the garment</caption>
      <tbody>
        <tr><th>Woven main label</th><td>Sewn into the waistband or neck; your logo and size, 2,000-piece minimum for a custom label.</td></tr>
        <tr><th>Care and content label</th><td>Fibre composition and care text printed or woven to the content you specify; needed for EU and US retail.</td></tr>
        <tr><th>Size label</th><td>Your size system (EU, US, UK, JP) on the label or the care label.</td></tr>
        <tr><th>Leather or Jacron patch</th><td>Shape and emboss to your artwork, 150-piece minimum per pattern, mould USD 30.</td></tr>
        <tr><th>Hangtag</th><td>Card, string and print to your design, 2,000-piece minimum, quoted per design.</td></tr>
        <tr><th>Polybag and carton mark</th><td>Polybag, size sticker and shipping marks on the carton for your warehouse or 3PL.</td></tr>
        <tr><th>Optional trim customisation</th><td>Custom buttons (2,000/pattern, mould USD 80), rivets, embroidery or print &mdash; quoted as trim lines.</td></tr>
      </tbody>
    </table>

    <h2 id="trims">Trims: minimums and mould costs</h2>
    <p>These are trim minimums, separate from the garment minimum. Because buttons, woven labels and hangtags start at 2,000 pieces, a first order will leave you with trim stock to carry over to the next style. Leather patches start at 150 pieces per pattern, which matches the garment run.</p>
    %(trims)s
    <p class="note">Moulds are one-off: not credited against the bulk invoice, and a reorder of the same pattern does not pay them again. Mould or sample takes 5&ndash;7 days. Stock buttons, rivets and labels carry no tooling and sit inside the unit price. Order labels at sampling, not at bulk &mdash; branded labels can arrive later than the fabric.</p>

    <h2>What private label does not change</h2>
    <table class="fact-table">
      <caption>Garment terms, unchanged by branding</caption>
      <tbody>
        <tr><th>Minimum order</th><td>150 pieces per style per colour; a two-colour style is 150 + 150 = 300 pieces.</td></tr>
        <tr><th>Sampling</th><td>USD 45 simple (7&ndash;10 working days) or USD 100 with a new wash (15&ndash;20 working days), credited against the bulk invoice.</td></tr>
        <tr><th>Bulk</th><td>30&ndash;35 days after sample approval and deposit.</td></tr>
        <tr><th>Terms</th><td>FOB Shenzhen, 30%% deposit, 70%% against copy of the bill of lading. Price bands include the wash.</td></tr>
        <tr><th>Audit</th><td>SMETA 4-pillar audit: ZAA600231250 / site ZS1000118641 / company ZC5000099737.</td></tr>
      </tbody>
    </table>

    <h2>How a private label order runs</h2>
    <ol>
      <li><strong>Brief and artwork.</strong> Send the tech pack (or a reference garment) and your label, patch and hangtag artwork &mdash; AI, PDF or a clear photo.</li>
      <li><strong>Itemised quotation.</strong> Within 2 working days you get garment, wash, trims and tooling as separate lines, so you can see what each brand asset costs.</li>
      <li><strong>Trims confirmed.</strong> We confirm label size, material and placement; mould or sample takes 5&ndash;7 days. Order at this stage, not at bulk.</li>
      <li><strong>Sample and wash approval.</strong> One sample per style with a measurement report and daylight photographs; the approved wash is sealed.</li>
      <li><strong>Bulk and packing.</strong> 30&ndash;35 days after approval and deposit, then packing and carton marks to your list, FOB Shenzhen.</li>
    </ol>

    <h2>Labelling rules worth knowing</h2>
    <p>In the EU, fibre composition labelling is mandatory under Regulation 1007/2011, and care instructions must match how the garment should be treated. In the US, textile fibre content and care labelling follow the FTC rules, and children's products fall under CPSIA &mdash; we hold a US CPSIA General Certificate of Conformity (BYT26080342). You specify the composition and care text; we print it and flag anything that looks inconsistent with the fabric you ordered. We do not provide legal advice on your label.</p>
    <p>For the compliance file end to end, see the <a href="/blog/denim-orders-european-buyer-checklist/">EU order checklist</a>. For the difference between private label, OEM and ODM, see <a href="/blog/private-label-oem-odm/">Private label vs OEM vs ODM</a>.</p>

    <div class="divider-label">Buyer questions</div>
    <div class="faq">
      %(faq)s
    </div>
    <p class="note" style="margin-top:2rem">Still unanswered? <a href="/contact/">Send the question</a> &mdash; we answer within 1 working day.</p>

    <h2>Where to go next</h2>
    <ul>
      <li><a href="/how-to-order/">How to order: step by step</a></li>
      <li><a href="/moq-sampling-tooling/#tooling">MOQ, sampling and tooling</a> &mdash; the full tooling table</li>
      <li><a href="/factory-certifications/">Factory and certifications</a> &mdash; what we hold, and what we do not</li>
      <li><a href="/contact/">Request a quote</a></li>
    </ul>
  </div></section>

  %(form)s

  <section class="cta-strip"><div class="wrap">
    <div><h2>Send your artwork with the tech pack</h2><p>Label, patch and hangtag artwork can go by email or WhatsApp; we will tell you what is possible and what each trim costs.</p></div>
    <a class="btn btn-ghost" href="/contact/">Start a brief</a>
  </div></section>
</main>
%(footer)s
</body>
</html>
""" % {"title": TITLE, "desc": DESC, "url": PL_URL, "h1": H1, "ld": ld, "header": header,
       "footer": footer, "faq": faq_html, "form": FORM,
       "trims": table(TRIMS, ["Trim", "Minimum", "Cost"], "Custom trims: minimums and one-off costs")}

    os.makedirs(PL_DIR, exist_ok=True)
    io.open(os.path.join(PL_DIR, "index.html"), "w", encoding="utf-8", newline="\n").write(page)
    LOG.append("ok  wrote /private-label/ (%d bytes)" % len(page))

    # ---------------- footer link on every page
    n_f = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        old = '<li><a href="/how-to-order/">How to order</a></li>'
        new = '<li><a href="/how-to-order/">How to order</a></li>\n      <li><a href="/private-label/">Private label</a></li>'
        if old in t and 'href="/private-label/">Private label</a>' not in t:
            t = t.replace(old, new, 1)
            io.open(f, "w", encoding="utf-8", newline="\n").write(t)
            n_f += 1
    LOG.append("ok  footer Private label link added on %d pages" % n_f)

    # ---------------- blog where-next link
    t = io.open(BLOG, encoding="utf-8").read()
    old = '<li><a href="/how-to-order/">How to order: step by step</a></li>'
    if old in t and "Private label service page" not in t:
        t = t.replace(old, old + '\n        <li><a href="/private-label/">Private label service page &mdash; trim minimums and mould costs</a></li>', 1)
        io.open(BLOG, "w", encoding="utf-8", newline="\n").write(t)
        LOG.append("ok  blog: link to /private-label/ added")
    else:
        LOG.append("skip blog link (present or anchor missing)")

    # ---------------- llms.txt
    ll = io.open(LLMS, encoding="utf-8").read()
    if "/private-label/" not in ll:
        line = ("- [Private label denim manufacturing](%s): woven labels, care labels, hangtags and leather patches; "
                "trim minimums (buttons/labels/hangtags 2,000 pcs, leather patches 150 per pattern), moulds USD 80 / USD 30, 5-7 days.\n"
                % PL_URL)
        if "## Ordering" in ll:
            ll = ll.replace("## Ordering", line + "\n## Ordering", 1)
        else:
            ll = ll.rstrip() + "\n\n" + line
        io.open(LLMS, "w", encoding="utf-8", newline="\n").write(ll)
        LOG.append("ok  llms.txt: private label entry")

    # ---------------- CSS: keep header on one row at 701-1440 (nav + ES/FR/NL + CTA)
    css_path = os.path.join(ROOT, "assets", "style.css")
    css = io.open(css_path, encoding="utf-8").read()
    if "header single row 701-1440" not in css:
        css = css.rstrip() + """
/* header single row 701-1440 */
@media (min-width:701px) and (max-width:1440px){
  .site-head .wrap{gap:1.4rem}
  .nav{gap:1rem;font-size:.83rem}
  .nav a{padding:.3rem 0}
  .lang-switch{margin-left:.55rem;padding-left:.55rem;gap:.38rem;font-size:.7rem}
  .head-cta{padding:.72rem 1rem;font-size:.7rem;letter-spacing:.09em}
}
@media (min-width:701px) and (max-width:1100px){
  .nav{gap:.6rem;font-size:.76rem}
  .lang-switch{margin-left:.35rem;padding-left:.35rem;gap:.28rem;font-size:.64rem}
  .head-cta{padding:.55rem .7rem;font-size:.64rem}
}
"""
        io.open(css_path, "w", encoding="utf-8", newline="\n").write(css)
        LOG.append("ok  style.css: header single row 701-1440")

    # ---------------- sitemap
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = io.open(SITEMAP, encoding="utf-8").read()
    if PL_URL not in sm:
        sm = sm.replace("</urlset>",
                        '  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>'
                        % (PL_URL, now))
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)
    LOG.append("ok  sitemap: %d urls, lastmod %s" % (sm.count("<loc>"), now))

    print("\n".join(LOG))
    # verify
    t = io.open(os.path.join(PL_DIR, "index.html"), encoding="utf-8").read()
    print("\nverify: h1=%s | tables=%d | faq=%d | form=%s | JSON-LD valid=%s" %
          (re.search(r"<h1>(.*?)</h1>", t).group(1), t.count("<table"), t.count("<details"),
           'id="adq-form"' in t, all(isinstance(json.loads(x), dict)
                                     for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
