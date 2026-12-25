# -*- coding: utf-8 -*-
"""
P10b: three tails from the Spanish landing page review (2026-12-25):
1. Entry points for the new ES page: footer language line gets "Español — marca privada";
   the nav language switch ES goes to /es/fabricante-de-jeans-marca-privada/ (title "Página en español").
2. ES landing price table: add "Denim con ojales — USD 17,65–23,53" row (+ FAQ answer, visible & schema).
3. ES weight guide: the "tabla de tallas" link in the body now goes to the Spanish size guide
   /es/tabla-de-tallas-vaquero/ (was the English /tools/denim-size-chart/).
Sitemap lastmod bumped.
"""
import datetime
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
LOG = []
NEW = "/es/fabricante-de-jeans-marca-privada/"


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label=""):
    t = rd(rel)
    if old not in t:
        LOG.append("MISSING %-46s %s" % (rel, (label or old)[:52]))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok      %-46s %s" % (rel, (label or old)[:48]))
    return 1


def main():
    # ---------- 1a + 1b: footer language link + nav ES switch on all pages
    OLD_FOOT = '<a href="/es/tabla-de-tallas-vaquero/">Espa&ntilde;ol &mdash; tabla de tallas</a> &middot; <a href="/fr/combien-pese-un-jean/">'
    NEW_FOOT = ('<a href="/es/tabla-de-tallas-vaquero/">Espa&ntilde;ol &mdash; tabla de tallas</a> &middot; '
                '<a href="/es/fabricante-de-jeans-marca-privada/">Espa&ntilde;ol &mdash; marca privada</a> &middot; '
                '<a href="/fr/combien-pese-un-jean/">')
    OLD_ES = '<a href="/es/cuanto-pesa-un-pantalon-vaquero/" hreflang="es" lang="es" title="Guía en español">ES</a>'
    NEW_ES = '<a href="/es/fabricante-de-jeans-marca-privada/" hreflang="es" lang="es" title="Página en español">ES</a>'
    n_foot = n_es = n_pages = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        o = t
        if OLD_FOOT in t:
            t = t.replace(OLD_FOOT, NEW_FOOT)
            n_foot += 1
        if OLD_ES in t:
            t = t.replace(OLD_ES, NEW_ES)
            n_es += 1
        if t != o:
            io.open(f, "w", encoding="utf-8", newline="\n").write(t)
            n_pages += 1
    LOG.append("ok      footer 'Español — marca privada' on %d pages | nav ES -> new page on %d pages (%d pages changed)" % (n_foot, n_es, n_pages))

    # ---------- 2: eyelet row + FAQ answer (visible + schema)
    p = "es/fabricante-de-jeans-marca-privada/index.html"
    rep(p, '<tr><th>Chaquetas vaqueras</th><td>USD 16,57–22,70 por pieza</td></tr>\n        <tr><th>Camisas vaqueras</th>',
        '<tr><th>Chaquetas vaqueras</th><td>USD 16,57–22,70 por pieza</td></tr>\n        <tr><th>Denim con ojales</th><td>USD 17,65–23,53 por pieza</td></tr>\n        <tr><th>Camisas vaqueras</th>',
        "ES price table: eyelet row")
    rep(p, 'Hombre USD 18–26, chaquetas USD 16,57–22,70, camisas USD 14,80–18,80, vestidos y faldas USD 14–19, shorts USD 12,50–14,50.',
        'Hombre USD 18–26, chaquetas USD 16,57–22,70, denim con ojales USD 17,65–23,53, camisas USD 14,80–18,80, vestidos y faldas USD 14–19, shorts USD 12,50–14,50.',
        "ES FAQ price list: eyelet (visible + schema)")

    # ---------- 3: ES weight guide size-chart link -> Spanish size guide
    w = "es/cuanto-pesa-un-pantalon-vaquero/index.html"
    rep(w, 'Para las medidas por talla, consulta la <a href="/tools/denim-size-chart/">tabla de tallas</a>',
        'Para las medidas por talla, consulta la <a href="/es/tabla-de-tallas-vaquero/">tabla de tallas</a>',
        "ES weight: tabla de tallas -> ES size guide")

    # ---------- sitemap lastmod
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    wr("sitemap.xml", sm)
    LOG.append("ok      sitemap: %d urls, lastmod %s (%d)" % (sm.count("<loc>"), now, k))

    print("\n".join(LOG))
    print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))

    # ---------- verify
    print("\n-- checks --")
    pages = glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
    allt = {os.path.relpath(f, ROOT).replace("\\", "/"): io.open(f, encoding="utf-8", errors="ignore").read() for f in pages}
    print("pages:", len(allt))
    print("footer link pages:", sum(1 for t in allt.values() if 'href="/es/fabricante-de-jeans-marca-privada/">Espa&ntilde;ol &mdash; marca privada</a>' in t))
    print("nav ES -> new page pages:", sum(1 for t in allt.values() if 'href="/es/fabricante-de-jeans-marca-privada/" hreflang="es" lang="es" title="Página en español">ES</a>' in t))
    print("old nav ES anchor left:", sum(1 for t in allt.values() if OLD_ES in t))
    print("old footer pattern left:", sum(1 for t in allt.values() if OLD_FOOT in t))
    n = allt["es/fabricante-de-jeans-marca-privada/index.html"]
    print("ES page eyelet row:", "<th>Denim con ojales</th><td>USD 17,65–23,53 por pieza</td>" in n,
          "| FAQ eyelet (visible+schema):", n.count("denim con ojales USD 17,65–23,53"))
    w = allt["es/cuanto-pesa-un-pantalon-vaquero/index.html"]
    print("ES weight size link -> ES:", 'href="/es/tabla-de-tallas-vaquero/">tabla de tallas</a>' in w,
          "| old tools link left:", 'href="/tools/denim-size-chart/">tabla de tallas</a>' in w)
    print("home footer/menu -> new:", ('href="/es/fabricante-de-jeans-marca-privada/">Espa&ntilde;ol &mdash; marca privada</a>' in allt["index.html"], 'href="/es/fabricante-de-jeans-marca-privada/" hreflang="es"' in allt["index.html"]))
    print("sitemap urls:", allt.get("sitemap.xml", rd("sitemap.xml")).count("<loc>") if "sitemap.xml" in allt else rd("sitemap.xml").count("<loc>"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
