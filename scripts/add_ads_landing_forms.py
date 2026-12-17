# -*- coding: utf-8 -*-
"""
Add an on-page quote form to the two commercial landing pages:
/denim-manufacturer-china/  and  /jeans/

Why: ad clicks should not have to navigate again to find a form. The form posts to the same
/api/inquiry endpoint as /contact/ and fires quote_submit, so GA4 / Google Ads count it as the
conversion. Also points the existing CTA buttons at the on-page form.
"""
import datetime
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
DM = os.path.join(ROOT, "denim-manufacturer-china", "index.html")
JEANS = os.path.join(ROOT, "jeans", "index.html")
SITEMAP = os.path.join(ROOT, "sitemap.xml")

BLOCK = """<style>
.adq-grid{display:grid;grid-template-columns:1fr 1.15fr;gap:2rem;align-items:start}
@media(max-width:820px){.adq-grid{grid-template-columns:1fr}}
.adq-list{margin:.4rem 0 0;padding-left:1.1rem}
.adq-list li{margin:.35rem 0}
</style>
<section id="quote"><div class="wrap">
      <div class="section-head">
        <span class="kicker">Quote</span>
        <h2>Get a written quote in one working day</h2>
        <p>Send the style, quantity and wash. We answer with fabric and consumption, wash cost, trims and FOB shown as separate lines.</p>
      </div>
      <div class="adq-grid">
        <div>
          <ul class="adq-list">
            <li><strong>MOQ 150 pieces</strong> per style per colour</li>
            <li><strong>Sampling 7-10 days</strong> simple style, <strong>15-20 days</strong> with a new wash; USD 45-100 per style, credited against the bulk invoice</li>
            <li><strong>Bulk 30-35 days</strong> after approval and deposit, FOB Shenzhen</li>
            <li><strong>In-house laundry</strong>: stone, enzyme, laser whiskers, ozone</li>
            <li><strong>SMETA 4-pillar</strong> audit: ZAA600231250 / site ZS1000118641 / company ZC5000099737</li>
          </ul>
          <p class="note">Prefer email? Write to <a href="mailto:sales2zuoyu@aliyun.com">sales2zuoyu@aliyun.com</a> or WhatsApp <a href="https://wa.me/8613827005889">+86 138 2700 5889</a>.</p>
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
            <textarea id="adq-brief" name="brief" rows="4" placeholder="Style or reference, denim weight, wash, size range, delivery window. Two lines is enough."></textarea>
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


def insert_before(html, anchor, block):
    idx = html.find(anchor)
    if idx < 0:
        return html, False
    return html[:idx] + block + html[idx:], True


def main():
    for p in (DM, JEANS):
        if not os.path.isfile(p):
            print("missing:", p)
            return 1

    dm = io.open(DM, encoding="utf-8").read()
    if 'id="adq-form"' not in dm:
        anchor = "<h2>Where to go next</h2>"
        idx = dm.find(anchor)
        sec = dm.rfind("<section>", 0, idx) if idx > 0 else -1
        if sec < 0:
            print("WARNING: denim-manufacturer-china anchor not found")
        else:
            dm = dm[:sec] + BLOCK + "\n  " + dm[sec:]
            print("denim-manufacturer-china: form section added")
    else:
        print("denim-manufacturer-china: form already present")
    # point the "Request a quote" link at the on-page form
    dm = dm.replace('<li><a href="/contact/">Request a quote</a></li>',
                    '<li><a href="#quote">Request a quote</a> &mdash; form on this page</li>')
    io.open(DM, "w", encoding="utf-8", newline="\n").write(dm)
    print("denim-manufacturer-china bytes:", len(dm))

    jeans = io.open(JEANS, encoding="utf-8").read()
    if 'id="adq-form"' not in jeans:
        idx = jeans.find('<section class="cta-strip">')
        if idx < 0:
            print("WARNING: jeans anchor not found")
        else:
            jeans = jeans[:idx] + BLOCK + "\n  " + jeans[idx:]
            print("jeans: form section added")
    else:
        print("jeans: form already present")
    jeans = jeans.replace('<a class="btn btn-ghost" href="/contact/">Start a brief</a>',
                          '<a class="btn btn-ghost" href="#quote">Start a brief</a>')
    io.open(JEANS, "w", encoding="utf-8", newline="\n").write(jeans)
    print("jeans bytes:", len(jeans))

    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if os.path.isfile(SITEMAP):
        sm = io.open(SITEMAP, encoding="utf-8").read()
        for rel in ("/denim-manufacturer-china/", "/jeans/"):
            pat = r'(<loc>https://zuoyugarment\.com%s</loc>\s*<lastmod>)([^<]*)(</lastmod>)' % re.escape(rel)
            sm, n = re.subn(pat, lambda m: m.group(1) + today + m.group(3), sm, count=1)
            if n:
                print("sitemap lastmod bumped:", rel)
        io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)

    # verify
    for f, label in ((DM, "denim-manufacturer-china"), (JEANS, "jeans")):
        t = io.open(f, encoding="utf-8").read()
        print("%s: form=%s | quote_submit=%s | cta->#quote=%s | secure regex=%s" %
              (label, 'id="adq-form"' in t, "quote_submit" in t, 'href="#quote"' in t,
               "test(email)" in t or "email address does not look right" in t))
    return 0


if __name__ == "__main__":
    sys.exit(main())
