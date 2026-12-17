# -*- coding: utf-8 -*-
"""
Install GA4 (G-84LSV4ZPY2) with a small consent banner.

Why a consent banner: the site is read by EU buyers, and GA4 sets _ga cookies. The current
privacy policy says the site sets no tracking cookies, so that sentence changes too.
Design:
- gtag is only loaded after the visitor clicks "Allow analytics" (no cookieless pings before consent).
- Existing first-party events in evt.js (quote_start, quote_submit, whatsapp_click, email_click,
  mic_click, alibaba_click) are mirrored to GA4 once it is loaded.
- Choice is stored in localStorage (zy_consent), and can be changed from the privacy page.
"""
import datetime
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
GA_ID = "G-84LSV4ZPY2"
EVT = os.path.join(ROOT, "assets", "evt.js")
PRIVACY = os.path.join(ROOT, "privacy-policy", "index.html")
SITEMAP = os.path.join(ROOT, "sitemap.xml")

HEAD_SNIPPET = """<script>
(function(){
  window.dataLayer=window.dataLayer||[];
  window.gtag=window.gtag||function(){dataLayer.push(arguments);};
  window.zyLoadGA=function(){
    if(window.__zyGA)return; window.__zyGA=1;
    gtag('js', new Date());
    gtag('config', '%(id)s');
    var s=document.createElement('script'); s.async=true;
    s.src='https://www.googletagmanager.com/gtag/js?id=%(id)s';
    document.head.appendChild(s);
  };
  try{ if(localStorage.getItem('zy_consent')==='granted'){ window.zyLoadGA(); } }catch(e){}
})();
</script>
""" % {"id": GA_ID}

BANNER = """<div id="zy-consent" class="zy-consent" style="display:none" role="dialog" aria-label="Cookie choice">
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
</style>
<script>
(function(){
  var box=document.getElementById('zy-consent');
  if(!box)return;
  function choice(){try{return localStorage.getItem('zy_consent');}catch(e){return null;}}
  function show(){box.style.display='flex';}
  function hide(){box.style.display='none';}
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
"""


def patch_html(f):
    t = io.open(f, encoding="utf-8", errors="ignore").read()
    orig = t
    if "googletagmanager.com/gtag/js?id=" + GA_ID not in t:
        if "</head>" in t:
            t = t.replace("</head>", HEAD_SNIPPET + "</head>", 1)
        else:
            t = HEAD_SNIPPET + t
    if 'id="zy-consent"' not in t:
        if "</body>" in t:
            t = t.replace("</body>", BANNER + "</body>", 1)
        else:
            t = t + BANNER
    if t != orig:
        io.open(f, "w", encoding="utf-8", newline="\n").write(t)
        return True
    return False


def patch_evt():
    if not os.path.isfile(EVT):
        print("WARNING: evt.js not found")
        return
    t = io.open(EVT, encoding="utf-8").read()
    if "window.gtag" in t:
        print("evt.js: already mirrors to gtag")
        return
    old = "  function send(name) {\n    if (!name || sent[name]) return;\n    sent[name] = 1;"
    new = ("  function send(name) {\n    if (!name || sent[name]) return;\n    sent[name] = 1;\n"
           "    try { if (window.__zyGA && window.gtag) window.gtag('event', name, {page_path: location.pathname}); } catch (e) {}")
    if old in t:
        t = t.replace(old, new, 1)
        io.open(EVT, "w", encoding="utf-8", newline="\n").write(t)
        print("evt.js: events now mirror to GA4")
    else:
        print("WARNING: evt.js send() not matched")


def patch_privacy():
    if not os.path.isfile(PRIVACY):
        print("WARNING: privacy page not found")
        return
    t = io.open(PRIVACY, encoding="utf-8").read()
    old = ("<li><strong>No advertising cookies.</strong> This site does not set advertising or cross-site "
           "tracking cookies. If site statistics are used, they are configured without cookies and report "
           "aggregate page views only.</li>")
    new = ("<li><strong>Cookies and analytics.</strong> By default this site sets no tracking cookies: visit "
           "counts are first-party, cookie-free and aggregate. If you allow analytics, we load Google Analytics 4 "
           "(measurement ID G-84LSV4ZPY2), which sets a _ga cookie and sends page-view, device, approximate "
           "location and referrer data to Google so we can see which pages help buyers. We do not use it for "
           "advertising, do not build advertising profiles and do not sell the data. If you decline, no "
           "analytics script is loaded. You can change your choice at any time: "
           "<button type=\"button\" onclick=\"window.zyCookieSettings&&window.zyCookieSettings()\" "
           "style=\"font:inherit;text-decoration:underline;background:none;border:0;padding:0;cursor:pointer;color:inherit\">"
           "change cookie settings</button>.</li>")
    if old in t:
        t = t.replace(old, new, 1)
        print("privacy: analytics paragraph replaced")
    elif "G-84LSV4ZPY2" not in t:
        print("WARNING: privacy paragraph not matched")
    t = t.replace("and how to request deletion. No advertising cookies.",
                  "and how to request deletion. Analytics only with your permission.")
    t = t.replace("Last updated: 31 October 2026", "Last updated: 17 December 2026")
    io.open(PRIVACY, "w", encoding="utf-8", newline="\n").write(t)


def main():
    files = glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
    n = 0
    for f in files:
        if patch_html(f):
            n += 1
    print("GA4 snippet + consent banner added to %d of %d html files" % (n, len(files)))
    patch_evt()
    patch_privacy()

    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if os.path.isfile(SITEMAP):
        sm = io.open(SITEMAP, encoding="utf-8").read()
        sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + today + m.group(2), sm)
        io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)
        print("sitemap: %d lastmod entries set to %s" % (k, today))

    # verify
    home = os.path.join(ROOT, "index.html")
    t = io.open(home, encoding="utf-8").read()
    print("\nhome: gtag=%s | GA id=%s | banner=%s | evt mirror=%s" %
          ("googletagmanager.com/gtag/js" in t, GA_ID in t, 'id="zy-consent"' in t,
           "window.gtag" in io.open(EVT, encoding="utf-8").read()))
    about = io.open(os.path.join(ROOT, "about", "index.html"), encoding="utf-8").read()
    priv = io.open(PRIVACY, encoding="utf-8").read()
    print("about: gtag=%s | banner=%s" % ("googletagmanager.com/gtag/js" in about, 'id="zy-consent"' in about))
    print("privacy: GA paragraph=%s | cookie settings button=%s | date=%s" %
          ("G-84LSV4ZPY2" in priv, "change cookie settings" in priv, "17 December 2026" in priv))
    return 0


if __name__ == "__main__":
    sys.exit(main())
