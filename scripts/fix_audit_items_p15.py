# -*- coding: utf-8 -*-
"""
P15: close the third-party audit items 1-6 (2026-12-29).

1. Home: long-skirt card -> USD 14-19 (was 13.97-19.12); add a note next to the
   style cards explaining why the eyelet jacket (17.65-23.53) sits above the
   standard jacket band (16.57-22.70), and fix the same wording in the price
   logic paragraph. Also fix /custom-long-denim-skirt/ meta/og/JSON-LD/offer/row.
2. /moq-sampling-tooling/: H2 + FAQ (schema + visible) no longer say "USD 100"
   as the single sample fee; remove the stale "Most pages ... quote USD 100" line;
   add working days to bare 15-20.
3. /blog/denim-weight-guide/: 10 oz is no longer called shirting; FAQ says 4-8 oz
   is shirting; remove the unverified "roughly 100 g per wash step" claim.
4. All category/custom price tables: state "standard wash included" in the price
   row itself (not only the footer).
5. All "15-20" bare numbers get units (small-brands, low-moq steps/forms; also
   private-label, FAQ, moq page, ES and FR forms).
6. Form summaries on small-brands + low-moq: add eyelet jackets and shorts; split
   trim minimums from mould costs / mould lead time on small-brands, low-moq,
   private-label, ES and FR forms.

Sitemap: 50 URLs unchanged; lastmod bumped only on the changed pages (21).
No SMETA number is changed: the current site uses ZAA600231250 only.
"""
import datetime
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
LOG = []
CHANGED = set()

HOME = "index.html"
LONG = "custom-long-denim-skirt/index.html"
MOQ = "moq-sampling-tooling/index.html"
WEIGHT = "blog/denim-weight-guide/index.html"
SB = "denim-manufacturer-for-small-brands/index.html"
LM = "low-moq-denim-manufacturer/index.html"
PL = "private-label/index.html"
FAQ = "faq/index.html"
ES = "es/fabricante-de-jeans-marca-privada/index.html"
FR = "fr/fabricant-de-jeans-marque-privee/index.html"


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def url_for(rel):
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[:-len("index.html")]
    return None


def rep(rel, old, new, label="", expect=1):
    t = rd(rel)
    n = t.count(old)
    if n != expect:
        LOG.append("MISSING(%d!=%d) %-38s %s" % (n, expect, rel, (label or old)[:44]))
        return 0
    wr(rel, t.replace(old, new))
    u = url_for(rel)
    if u:
        CHANGED.add(u)
    LOG.append("ok         %-40s %s" % (rel, (label or old)[:46]))
    return 1


def main():
    # =====================================================================
    # 1. Home cards + long-skirt page
    # =====================================================================
    rep(HOME,
        '          <p class="spec">Front slit · dark and black washes</p>\n'
        '          <p class="spec"><b>From USD 13.97–19.12 / pc</b> · MOQ 150</p>',
        '          <p class="spec">Front slit · dark and black washes</p>\n'
        '          <p class="spec"><b>From USD 14–19 / pc</b> · MOQ 150</p>',
        "home: long skirt card 14-19")
    rep(HOME,
        "and the eyelet lace-up jacket sits at the top of the jacket range because of the eyelet, tie and bow work.",
        "and the eyelet lace-up jacket sits above the standard jacket band (USD 17.65–23.53 vs USD 16.57–22.70) because of the eyelet, tie and bow work.",
        "home: eyelet pricing wording")
    rep(HOME,
        '      <p class="note" style="margin-top:1.5rem">Looking for something not listed? <a href="/contact/">Send a reference</a> — custom blocks are the normal case, not the exception.</p>\n'
        '    </div>\n'
        '  </section>',
        '      <p class="note" style="margin-top:1.5rem">Looking for something not listed? <a href="/contact/">Send a reference</a> — custom blocks are the normal case, not the exception.</p>\n'
        '      <p class="note" style="margin-top:.6rem">Two cards need a word of explanation next to the category bands: the eyelet lace-up jacket (USD 17.65–23.53) is above the standard jacket band (USD 16.57–22.70) because the eyelets, ties and bows are hand work; the long skirt sits in the skirt band (USD 14–19).</p>\n'
        '    </div>\n'
        '  </section>',
        "home: note beside style cards")

    rep(LONG,
        '<tr><th>Price band</th><td>USD 13.97-19.12 per piece, FOB Shenzhen, for long skirt constructions.</td></tr>',
        '<tr><th>Price band</th><td>USD 14-19 per piece, FOB Shenzhen, standard wash included, for long skirt constructions.</td></tr>',
        "long skirt: price row")
    rep(LONG, "13.97-19.12", "14-19", "long skirt: meta/og/schema description", expect=3)
    rep(LONG, '"lowPrice": "13.97"', '"lowPrice": "14"', "long skirt: lowPrice")
    rep(LONG, '"highPrice": "19.12"', '"highPrice": "19"', "long skirt: highPrice")

    # =====================================================================
    # 4. price rows: standard wash included (17 rows incl. long skirt already done)
    # =====================================================================
    price_rows = [
        ("jeans/index.html",
         "<tr><th>Price</th><td>Women's listed styles from USD 13.97 · men's USD 18-26 per piece FOB Shenzhen</td></tr>",
         "<tr><th>Price</th><td>Women's listed styles from USD 13.97 · men's USD 18-26 per piece FOB Shenzhen, standard wash included</td></tr>"),
        ("jeans/index.html",
         "<tr><th>Price band</th><td>Women's jeans from USD 13.97 (13.97–19.12); men's jeans USD 18–26 per piece, FOB Shenzhen, depending on fabric, wash and trim.</td></tr>",
         "<tr><th>Price band</th><td>Women's jeans from USD 13.97 (13.97–19.12); men's jeans USD 18–26 per piece, FOB Shenzhen, standard wash included, depending on fabric, wash and trim.</td></tr>"),
        ("denim-jackets/index.html",
         "<tr><th>Price</th><td>USD 16.57-22.70 per piece FOB Shenzhen</td></tr>",
         "<tr><th>Price</th><td>USD 16.57-22.70 per piece FOB Shenzhen, standard wash included</td></tr>"),
        ("denim-jackets/index.html",
         "<tr><th>Price band</th><td>USD 16.57–22.70 per piece FOB Shenzhen, depending on fabric weight, lining and wash.</td></tr>",
         "<tr><th>Price band</th><td>USD 16.57–22.70 per piece FOB Shenzhen, standard wash included, depending on fabric weight, lining and wash.</td></tr>"),
        ("denim-shirts/index.html",
         "<tr><th>Price</th><td>USD 14.80-18.80 per piece FOB Shenzhen</td></tr>",
         "<tr><th>Price</th><td>USD 14.80-18.80 per piece FOB Shenzhen, standard wash included</td></tr>"),
        ("denim-shirts/index.html",
         "<tr><th>Price band</th><td>USD 14.80–18.80 per piece FOB Shenzhen, depending on fabric weight, wash and trims.</td></tr>",
         "<tr><th>Price band</th><td>USD 14.80–18.80 per piece FOB Shenzhen, standard wash included, depending on fabric weight, wash and trims.</td></tr>"),
        ("denim-dresses/index.html",
         "<tr><th>Price</th><td>USD 14-19 per piece FOB Shenzhen</td></tr>",
         "<tr><th>Price</th><td>USD 14-19 per piece FOB Shenzhen, standard wash included</td></tr>"),
        ("denim-dresses/index.html",
         "<tr><th>Price band</th><td>USD 14–19 per piece, FOB Shenzhen.</td></tr>",
         "<tr><th>Price band</th><td>USD 14–19 per piece, FOB Shenzhen, standard wash included.</td></tr>"),
        ("denim-jackets-and-skirts/index.html",
         "<tr><th>Price band</th><td>Jackets from USD 16.57–22.70; skirts from USD 14–19. FOB Shenzhen.</td></tr>",
         "<tr><th>Price band</th><td>Jackets from USD 16.57–22.70; skirts from USD 14–19. FOB Shenzhen, standard wash included.</td></tr>"),
        ("custom-wide-leg-jeans/index.html",
         "<tr><th>Price band</th><td>USD 13.97-19.12 per piece, FOB Shenzhen, for the listed women's wide-leg styles.</td></tr>",
         "<tr><th>Price band</th><td>USD 13.97-19.12 per piece, FOB Shenzhen, standard wash included, for the listed women's wide-leg styles.</td></tr>"),
        ("custom-straight-leg-jeans/index.html",
         "<tr><th>Price band</th><td>USD 13.97-19.12 per piece, FOB Shenzhen, for the listed straight-leg styles.</td></tr>",
         "<tr><th>Price band</th><td>USD 13.97-19.12 per piece, FOB Shenzhen, standard wash included, for the listed straight-leg styles.</td></tr>"),
        ("custom-cargo-jeans/index.html",
         "<tr><th>Price band</th><td>USD 13.97-19.12 per piece, FOB Shenzhen, for the listed women's cargo styles.</td></tr>",
         "<tr><th>Price band</th><td>USD 13.97-19.12 per piece, FOB Shenzhen, standard wash included, for the listed women's cargo styles.</td></tr>"),
        ("custom-denim-shorts/index.html",
         "<tr><th>Price band</th><td>USD 12.50-14.50 per piece, FOB Shenzhen, for the listed women's shorts. The lowest band in our range.</td></tr>",
         "<tr><th>Price band</th><td>USD 12.50-14.50 per piece, FOB Shenzhen, standard wash included, for the listed women's shorts. The lowest band in our range.</td></tr>"),
        ("custom-eyelet-denim-jacket/index.html",
         "<tr><th>Price band</th><td>USD 17.65-23.53 per piece, FOB Shenzhen, for jacket constructions at this level of hand work.</td></tr>",
         "<tr><th>Price band</th><td>USD 17.65-23.53 per piece, FOB Shenzhen, standard wash included, for jacket constructions at this level of hand work.</td></tr>"),
        ("blog/custom-denim-jacket-moq/index.html",
         "<tr><th>Price band</th><td>From USD 16.57 to 22.70 per piece, FOB Shenzhen, depending on fabric weight, wash and trims</td></tr>",
         "<tr><th>Price band</th><td>From USD 16.57 to 22.70 per piece, FOB Shenzhen, standard wash included, depending on fabric weight, wash and trims</td></tr>"),
    ]
    for rel, old, new in price_rows:
        rep(rel, old, new, "price row: standard wash")

    # =====================================================================
    # 2. moq-sampling-tooling
    # =====================================================================
    rep(MOQ, "<h2>Sampling: what USD 100 per style buys</h2>",
        "<h2>Sampling: what USD 45 or USD 100 per style buys</h2>", "moq: H2 sample fees")
    rep(MOQ, "What does the USD 100 sample fee include?", "What do the USD 45 and USD 100 sample fees include?",
        "moq: FAQ question", expect=2)
    rep(MOQ, "There are two sample fees now: ", "There are two sample fees: ",
        "moq: FAQ answer wording", expect=2)
    rep(MOQ,
        'Most pages on this site quote "10-15 days" and "USD 100" for sampling, which is the blended, worst-case figure.',
        'Many pages quote "10-15 days" as a blended planning range for sampling.',
        "moq: stale page-comparison sentence")
    rep(MOQ, "styles with new wash development <strong>15-20</strong>.",
        "styles with new wash development <strong>15-20 working days</strong>.", "moq: short answer units")
    rep(MOQ, "<td>7-10 working days simple styles; 15-20 with new wash development</td>",
        "<td>7-10 working days simple styles; 15-20 working days with new wash development</td>", "moq: table units")

    # =====================================================================
    # 3. weight guide
    # =====================================================================
    rep(WEIGHT, "Ten ounces per square yard is a mid-weight shirting or a light jean;",
        "Ten ounces per square yard is a light jean weight or a heavy shirt-jacket;", "weight: 10 oz no longer shirting")
    rep(WEIGHT,
        "These are finished garment weights after wash, taken from the two tables above, and they move by roughly 100 g per wash step because the garment loses length and weight in the laundry.",
        "These are finished garment weights after wash, taken from the two tables above; they move with the fabric, the wash recipe and how much length the laundry takes up.",
        "weight: remove unverified 100 g claim")
    rep(WEIGHT, "9-11 oz is comfort-stretch or shirting denim.",
        "9-11 oz is comfort-stretch or lightweight denim; 4-8 oz is shirting denim.",
        "weight: FAQ weight bands", expect=2)

    # =====================================================================
    # 5 + 6. small-brands & low-moq: units, bands, trims split
    # =====================================================================
    for rel in (SB, LM):
        rep(rel, "(15&ndash;20); the first sample per style is credited against bulk",
            "(15&ndash;20 working days); the first sample per style is credited against bulk",
            "form sample units")
        rep(rel,
            '            <li><strong>Bands:</strong> women\'s jeans from USD 13.97 &middot; men\'s USD 18&ndash;26 &middot; shirts 14.80&ndash;18.80 &middot; jackets 16.57&ndash;22.70 &middot; dresses &amp; skirts 14&ndash;19</li>\n'
            '            <li><strong>Trims:</strong> buttons, woven labels and hangtags from 2,000 pcs; leather patches 150 per pattern, combinable across colours and styles; trim mould/sample 5&ndash;7 working days</li>',
            '            <li><strong>Bands:</strong> women\'s jeans from USD 13.97 &middot; men\'s USD 18&ndash;26 &middot; shirts 14.80&ndash;18.80 &middot; jackets 16.57&ndash;22.70 &middot; eyelet jackets 17.65&ndash;23.53 &middot; dresses &amp; skirts 14&ndash;19 &middot; shorts 12.50&ndash;14.50</li>\n'
            '            <li><strong>Trims:</strong> buttons, woven labels and hangtags from 2,000 pcs; leather patches 150 per pattern, combinable across colours and styles</li>\n'
            '            <li><strong>Trim moulds and trim samples:</strong> 5&ndash;7 working days; button mould USD 80 per pattern and leather-patch mould USD 30 per pattern, one-off and not credited against bulk</li>',
            "form summary: bands + split trims")

    rep(SB, "(15&ndash;20 with a new wash)", "(15&ndash;20 working days with a new wash)", "hero: sample units")
    rep(SB, "a new wash takes 15&ndash;20;", "a new wash takes 15&ndash;20 working days;", "short answer: sample units")
    rep(SB, "a new wash 15&ndash;20.</td>", "a new wash 15&ndash;20 working days.</td>", "steps table: sample units")
    rep(LM, "15&ndash;20 with a new wash; measurement report", "15&ndash;20 working days with a new wash; measurement report",
        "process step: sample units")

    # =====================================================================
    # private-label: units + trims split
    # =====================================================================
    rep(PL, "or 15-20 with a new wash.", "or 15-20 working days with a new wash.", "private-label: FAQ schema/body units", expect=2)
    rep(PL, "or 15&ndash;20 with a new wash. Stock buttons", "or 15&ndash;20 working days with a new wash. Stock buttons",
        "private-label: visible FAQ units")
    rep(PL,
        '            <li><strong>Buttons 2,000/pattern</strong> &middot; mould USD 80/pattern</li>\n'
        '            <li><strong>Woven labels 2,000</strong> &middot; USD 50 total per 2,000</li>\n'
        '            <li><strong>Hangtags 2,000</strong> &middot; quoted per design</li>\n'
        '            <li><strong>Leather patches 150/pattern</strong> &middot; mould USD 30/pattern, combinable across colours and styles</li>\n'
        '            <li><strong>Trim mould or trim sample 5&ndash;7 working days</strong> (garment samples are 7&ndash;10 or 15&ndash;20 working days); moulds are one-off and not credited against bulk</li>',
        '            <li><strong>Trims:</strong> buttons, woven labels and hangtags from 2,000 pcs (woven labels USD 50 total per 2,000; hangtags quoted per design); leather patches 150 per pattern, combinable across colours and styles</li>\n'
        '            <li><strong>Trim moulds:</strong> button mould USD 80 per pattern; leather-patch mould USD 30 per pattern; one-off and not credited against bulk</li>\n'
        '            <li><strong>Trim mould or trim sample:</strong> 5&ndash;7 working days (garment samples 7&ndash;10 or 15&ndash;20 working days)</li>',
        "private-label form summary: split trims/moulds")

    # =====================================================================
    # FAQ page units
    # =====================================================================
    rep(FAQ, "or 15-20 with a new wash.", "or 15-20 working days with a new wash.", "faq: body units")
    rep(FAQ, "or <strong>15&ndash;20</strong> with a new wash.", "or <strong>15&ndash;20 working days</strong> with a new wash.",
        "faq: visible units")

    # =====================================================================
    # ES / FR: units + trims split
    # =====================================================================
    rep(ES, "(15–20 con lavado nuevo)", "(15–20 días laborables con lavado nuevo)", "ES: schema/FAQ units", expect=2)
    rep(ES, "7–10 días laborables sencillo; 15–20 con lavado nuevo", "7–10 días laborables sencillo; 15–20 días laborables con lavado nuevo",
        "ES: table units")
    rep(ES, "con lavado nuevo (15–20);", "con lavado nuevo (15–20 días laborables);", "ES: form units")
    rep(ES,
        "<li><strong>Fornituras:</strong> botones, etiquetas tejidas y hangtags desde 2.000 uds; parches de cuero 150 por diseño, combinables entre colores y modelos; moldes 5–7 días laborables</li>",
        "<li><strong>Fornituras:</strong> botones, etiquetas tejidas y hangtags desde 2.000 uds; parches de cuero 150 por diseño, combinables entre colores y modelos</li>\n"
        "            <li><strong>Moldes y muestras de fornituras:</strong> 5–7 días laborables; molde de botón USD 80 por patrón y molde de parche USD 30 por patrón, de pago único y no descontables</li>",
        "ES form summary: split trims/moulds")

    rep(FR, "(15–20 avec nouveau délavage)", "(15–20 jours ouvrés avec nouveau délavage)", "FR: schema/FAQ units", expect=2)
    rep(FR, "7–10 jours ouvrés simple ; 15–20 avec nouveau délavage", "7–10 jours ouvrés simple ; 15–20 jours ouvrés avec nouveau délavage",
        "FR: table units")
    rep(FR, "avec nouveau délavage (15–20) ;", "avec nouveau délavage (15–20 jours ouvrés) ;", "FR: form units")
    rep(FR,
        "<li><strong>Fournitures :</strong> boutons, étiquettes tissées et hangtags dès 2 000 pièces ; patchs cuir 150 par design, combinables entre coloris et modèles ; moules 5–7 jours ouvrés</li>",
        "<li><strong>Fournitures :</strong> boutons, étiquettes tissées et hangtags dès 2 000 pièces ; patchs cuir 150 par design, combinables entre coloris et modèles</li>\n"
        "            <li><strong>Moules et échantillons de fournitures :</strong> 5–7 jours ouvrés ; moule de bouton USD 80 par motif et moule de patch cuir USD 30 par motif, à payer une fois et non déductibles</li>",
        "FR form summary: split trims/moulds")

    # =====================================================================
    # sitemap: bump lastmod only for changed URLs
    # =====================================================================
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    bumped = 0
    for u in sorted(CHANGED):
        pat = re.compile(r"(<loc>https://zuoyugarment\.com" + re.escape(u) + r"</loc>\s*<lastmod>)[^<]*(</lastmod>)")
        sm, k = pat.subn(lambda m: m.group(1) + now + m.group(2), sm)
        if k != 1:
            LOG.append("MISSING sitemap lastmod %s (%d)" % (u, k))
        bumped += k
    wr("sitemap.xml", sm)
    LOG.append("ok         sitemap: %d urls, lastmod bumped on %d (%d entries)" % (sm.count("<loc>"), len(CHANGED), bumped))

    print("\n".join(LOG))
    print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))
    print("changed pages:", len(CHANGED))

    # =====================================================================
    # checks
    # =====================================================================
    print("\n-- checks --")
    home = rd(HOME)
    print("home long-skirt 14-19 card:", '<b>From USD 14–19 / pc</b> · MOQ 150</p>' in home,
          "| old long-skirt card gone:", "Front slit · dark and black washes</p>\n          <p class=\"spec\"><b>From USD 13.97–19.12" not in home)
    print("home style note:", "Two cards need a word of explanation next to the category bands" in home,
          "| eyelet wording:", "sits above the standard jacket band" in home)
    long = rd(LONG)
    print("long-skirt page: 13.97 left:", long.count("13.97"), "| 19.12 left:", long.count("19.12"),
          "| lowPrice 14:", '"lowPrice": "14"' in long, "| highPrice 19:", '"highPrice": "19"' in long,
          "| row wash:", "USD 14-19 per piece, FOB Shenzhen, standard wash included" in long)

    # any price row still without standard wash?
    missing_rows = []
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != ".git"]
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            t = io.open(p, encoding="utf-8", errors="ignore").read()
            for m in re.finditer(r"<tr[^>]*>.*?</tr>", t, re.S):
                s = m.group(0)
                if ("FOB Shenzhen" in s) and ("Price" in s) and ("standard wash included" not in s):
                    missing_rows.append(os.path.relpath(p, ROOT) + " :: " + re.sub(r"<[^>]+>", " ", s)[:110])
    print("price rows still missing 'standard wash included':", len(missing_rows))
    for x in missing_rows[:10]:
        print("   ", x)

    moq = rd(MOQ)
    print("moq: new H2:", "Sampling: what USD 45 or USD 100 per style buys" in moq,
          "| old FAQ q:", "What does the USD 100 sample fee include?" in moq,
          "| old 'now':", "There are two sample fees now" in moq,
          "| old comparison:", "Most pages on this site quote" in moq)
    w = rd(WEIGHT)
    print("weight: old shirting:", "mid-weight shirting or a light jean" in w,
          "| old 100g:", "roughly 100 g per wash step" in w,
          "| old FAQ band:", "9-11 oz is comfort-stretch or shirting denim" in w,
          "| new FAQ band count:", w.count("9-11 oz is comfort-stretch or lightweight denim; 4-8 oz is shirting denim."))
    for rel in (SB, LM):
        t = rd(rel)
        print("%s: eyelet band=%s shorts band=%s trims split=%s" % (
            rel, "eyelet jackets 17.65&ndash;23.53" in t, "shorts 12.50&ndash;14.50" in t,
            "Trim moulds and trim samples:</strong> 5&ndash;7 working days" in t))
    pl = rd(PL)
    print("private-label form split:", "Trim moulds:</strong> button mould USD 80" in pl)
    print("ES form split:", "Moldes y muestras de fornituras:" in rd(ES))
    print("FR form split:", "Moules et échantillons de fournitures :" in rd(FR))

    # bare 15-20 scan (same rule as audit)
    bare = []
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != ".git"]
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            t = io.open(p, encoding="utf-8", errors="ignore").read()
            for m in re.finditer(r"(?<![\d])15(?:&ndash;|–|-)20", t):
                after = t[m.end():m.end() + 45]
                if not re.search(r"working|days|días|dias|jours|calend|week|semanas|semaines", after, re.I):
                    bare.append((os.path.relpath(p, ROOT), t[max(0, m.start() - 50):m.end() + 30].replace("\n", " ")))
    print("bare 15-20 left:", len(bare))
    for x in bare[:8]:
        print("   ", x)

    print("SMETA: ZAA411002088 in repo text files:", sum(
        io.open(os.path.join(r, f), encoding="utf-8", errors="ignore").read().count("ZAA411002088")
        for r, d, fs in os.walk(ROOT) if ".git" not in r for f in fs if f.endswith((".html", ".txt", ".xml"))),
        "| ZAA600231250 in changed pages:", sum(rd(x).count("ZAA600231250") for x in (HOME, LONG, MOQ, WEIGHT, SB, LM, PL, FAQ, ES, FR)))
    sm = rd("sitemap.xml")
    lms = re.findall(r"<lastmod>([^<]+)</lastmod>", sm)
    print("sitemap urls:", sm.count("<loc>"), "| new lastmod entries:", lms.count(now), "| distinct lastmods:", len(set(lms)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
