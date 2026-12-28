# -*- coding: utf-8 -*-
"""
P12: trilingual cross-links (third-party report, 2026-12-28).
1. ES landing page "Guías y páginas relacionadas": add the French landing page.
2. /private-label/ "Where to go next": add ES + FR landing pages.
3. ES landing page quote-form price bullet: add "denim con ojales USD 17,65–23,53" (table already had it).
4. hreflang cluster completed: ES page also lists fr; FR page also lists es
   (all three now carry en/es/fr + self + x-default; sitemap stays without xhtml:link, hreflang is in <head>).
Sitemap lastmod bumped (URL count unchanged, 50).
"""
import datetime
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
LOG = []
ES = "es/fabricante-de-jeans-marca-privada/index.html"
FR = "fr/fabricant-de-jeans-marque-privee/index.html"
PL = "private-label/index.html"


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label=""):
    t = rd(rel)
    if old not in t:
        LOG.append("MISSING %-44s %s" % (rel, (label or old)[:52]))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok      %-44s %s" % (rel, (label or old)[:50]))
    return 1


def main():
    # ---------- 1. ES related links: add FR page
    rep(ES,
        'moldes</li>\n    </ul>',
        'moldes</li>\n      <li><a href="/fr/fabricant-de-jeans-marque-privee/">Fabricant de jeans en marque privée</a> &mdash; página equivalente en francés</li>\n    </ul>',
        "ES related: add FR page")

    # ---------- 2. EN /private-label/ Where to go next: add ES + FR
    rep(PL,
        'Request a quote</a></li>\n    </ul>',
        'Request a quote</a></li>\n'
        '  <li><a href="/es/fabricante-de-jeans-marca-privada/">Fabricante de jeans de marca privada</a> &mdash; página en español</li>\n'
        '  <li><a href="/fr/fabricant-de-jeans-marque-privee/">Fabricant de jeans en marque privée</a> &mdash; page en français</li>\n    </ul>',
        "EN private-label where-next: add ES + FR")

    # ---------- 3. ES form price bullet: add eyelet
    rep(ES,
        '<li><strong>Precios:</strong> vaqueros de mujer desde USD 13,97 · hombre USD 18–26 · camisas USD 14,80–18,80 · chaquetas USD 16,57–22,70 · shorts USD 12,50–14,50</li>',
        '<li><strong>Precios:</strong> vaqueros de mujer desde USD 13,97 · hombre USD 18–26 · camisas USD 14,80–18,80 · chaquetas USD 16,57–22,70 · denim con ojales USD 17,65–23,53 · shorts USD 12,50–14,50</li>',
        "ES form price: add eyelet")

    # ---------- 4. hreflang cross: ES lists fr; FR lists es
    rep(ES,
        '<link rel="alternate" hreflang="es" href="https://zuoyugarment.com/es/fabricante-de-jeans-marca-privada/">\n<link rel="alternate" hreflang="en"',
        '<link rel="alternate" hreflang="es" href="https://zuoyugarment.com/es/fabricante-de-jeans-marca-privada/">\n'
        '<link rel="alternate" hreflang="fr" href="https://zuoyugarment.com/fr/fabricant-de-jeans-marque-privee/">\n'
        '<link rel="alternate" hreflang="en"',
        "ES hreflang: +fr")
    rep(FR,
        '<link rel="alternate" hreflang="fr" href="https://zuoyugarment.com/fr/fabricant-de-jeans-marque-privee/">\n<link rel="alternate" hreflang="en"',
        '<link rel="alternate" hreflang="fr" href="https://zuoyugarment.com/fr/fabricant-de-jeans-marque-privee/">\n'
        '<link rel="alternate" hreflang="es" href="https://zuoyugarment.com/es/fabricante-de-jeans-marca-privada/">\n'
        '<link rel="alternate" hreflang="en"',
        "FR hreflang: +es")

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
    es, fr, pl = rd(ES), rd(FR), rd(PL)
    print("ES related has FR:", "/fr/fabricant-de-jeans-marque-privee/" in es[es.find("Guías y páginas relacionadas"):es.find("Guías y páginas relacionadas") + 1200])
    print("EN where-next ES/FR:", "/es/fabricante-de-jeans-marca-privada/" in pl[pl.find("Where to go next"):pl.find("Where to go next") + 1200], "/fr/fabricant-de-jeans-marque-privee/" in pl[pl.find("Where to go next"):pl.find("Where to go next") + 1200])
    i = es.find("<strong>Precios:</strong>"); print("ES form price bullet:", re.sub(r"<[^>]+>", "", es[i:i + 260]))
    for name, t in (("ES", es), ("FR", fr), ("EN/private-label", pl)):
        print(name, "hreflang:", re.findall(r'rel="alternate" hreflang="([^"]+)"', t))
    print("sitemap urls:", rd("sitemap.xml").count("<loc>"), "| xhtml:link:", "xhtml:link" in rd("sitemap.xml"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
