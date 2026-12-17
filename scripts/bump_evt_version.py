# -*- coding: utf-8 -*-
"""
Cache-bust evt.js.

/assets/evt.js is served with `Cache-Control: public, max-age=31536000, immutable`.
After the GA4 patch the file on the server changed, but any browser that had loaded it before
keeps the old copy (no GA4 mirror) for a year. The HTML itself is revalidated on every visit, so
changing the reference to ?v=2 makes every browser fetch the new file at once.
"""
import datetime
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
SITEMAP = os.path.join(ROOT, "sitemap.xml")
OLD = "/assets/evt.js"
NEW = "/assets/evt.js?v=2"

changed = 0
files = 0
for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    t = io.open(f, encoding="utf-8", errors="ignore").read()
    files += 1
    if OLD in t and NEW not in t:
        t = t.replace(OLD + '"', NEW + '"').replace(OLD + "'", NEW + "'")
        # catch any remaining plain occurrence not already versioned
        t = re.sub(r"/assets/evt\.js(?!\?v=)", NEW, t)
        io.open(f, "w", encoding="utf-8", newline="\n").write(t)
        changed += 1
print("evt.js cache-busted in %d of %d html files" % (changed, files))

today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
if os.path.isfile(SITEMAP):
    sm = io.open(SITEMAP, encoding="utf-8").read()
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + today + m.group(2), sm)
    io.open(SITEMAP, "w", encoding="utf-8", newline="\n").write(sm)
    print("sitemap lastmod entries set to %s: %d" % (today, k))

# verify
home = io.open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
contact = io.open(os.path.join(ROOT, "contact", "index.html"), encoding="utf-8").read()
print("\nhome: v2 ref=%s | old ref left=%s" % ("/assets/evt.js?v=2" in home,
                                              bool(re.search(r"/assets/evt\.js(?!\?v=)", home))))
print("contact: v2 ref=%s | old ref left=%s" % ("/assets/evt.js?v=2" in contact,
                                                bool(re.search(r"/assets/evt\.js(?!\?v=)", contact))))
