# -*- coding: utf-8 -*-
"""
P9: lead-time units decision (2026-12-24).

Decision: bulk production 30-35 is CALENDAR days (natural days); sampling 7-10 / 15-20 and trim
moulds 5-7 are WORKING days.
- MOQ page was the only page saying "30-35 working days" -> fixed.
- Every "30-35 days" / "35-45 days" bulk mention now says "calendar days" explicitly.
- MOQ page note + FAQ bulk answer state the unit convention.
- low-moq lowest-band sentence: women's jeans 13.97-19.12 (upper bound added).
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


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label=""):
    t = rd(rel)
    if old not in t:
        LOG.append("MISSING %-40s %s" % (rel, (label or old)[:56]))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok      %-40s %s" % (rel, (label or old)[:50]))
    return 1


def main():
    # ---------- 1. MOQ page: working -> calendar; keep the rest for the global pass
    rep("moq-sampling-tooling/index.html",
        "<tr><th>Bulk production</th><td>30-35 working days after approval and deposit</td></tr>",
        "<tr><th>Bulk production</th><td>30&ndash;35 calendar days after approval and deposit</td></tr>",
        "MOQ bulk: working -> calendar days")

    # ---------- 2. global: make every bulk lead time say "calendar days"
    n_bulk = n_hw = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        o = t
        t2, k = re.subn(r"30(&ndash;|–|-)35 days", lambda m: "30" + m.group(1) + "35 calendar days", t)
        n_bulk += k
        t = t2
        t2, k = re.subn(r"35(&ndash;|–|-)45 days", lambda m: "35" + m.group(1) + "45 calendar days", t)
        n_hw += k
        t = t2
        if t != o:
            io.open(f, "w", encoding="utf-8", newline="\n").write(t)
    LOG.append("ok      global: '30-35 calendar days' x%d, '35-45 calendar days' x%d" % (n_bulk, n_hw))

    # ---------- 3. MOQ page unit note + FAQ unit convention
    rep("moq-sampling-tooling/index.html",
        "</table>\n  </div></section>\n\n  <section><div class=\"wrap\">\n    <h2>Questions b",
        "</table>\n    <p class=\"note\" style=\"margin-top:.9rem\">Lead-time units: sampling (7&ndash;10 / 15&ndash;20 working days) and trim moulds/samples (5&ndash;7 working days) are quoted in working days; bulk production (30&ndash;35 days) is quoted in calendar days.</p>\n  </div></section>\n\n  <section><div class=\"wrap\">\n    <h2>Questions b",
        "MOQ unit note")
    t = rd("faq/index.html")
    old_s = "30–35 calendar days after sample approval and deposit. Weekly photo updates are sent at cutting, sewing and wash stages."
    new_s = "30–35 calendar days after sample approval and deposit (bulk is quoted in calendar days; sampling is quoted in working days). Weekly photo updates are sent at cutting, sewing and wash stages."
    n = t.count(old_s)
    if n:
        t = t.replace(old_s, new_s)
        wr("faq/index.html", t)
    LOG.append("ok      faq: bulk unit convention x%d" % n)

    # ---------- 4. low-moq lowest sentence: women's jeans upper bound
    rep("low-moq-denim-manufacturer/index.html",
        "then women's jeans at USD 13.97; shirts sit at 14.80&ndash;18.80",
        "then women's jeans at USD 13.97&ndash;19.12; shirts sit at 14.80&ndash;18.80",
        "low-moq lowest: women's upper bound")

    # ---------- sitemap timestamp
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    wr("sitemap.xml", sm)
    LOG.append("ok      sitemap lastmod -> %s (%d)" % (now, k))

    print("\n".join(LOG))
    print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))

    # ---------- verify
    pages = glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
    allt = {os.path.relpath(f, ROOT).replace("\\", "/"): io.open(f, encoding="utf-8", errors="ignore").read() for f in pages}
    bad_w = [p for p, t in allt.items() if re.search(r"30(&ndash;|–|-)35 working days", t)]
    bad_n = []
    for p, t in allt.items():
        for m in re.finditer(r"30(&ndash;|–|-)35 days", t):
            bad_n.append((p, t[max(0, m.start() - 30):m.start() + 40].replace("\n", " ")))
    print("30-35 working days left:", bad_w if bad_w else "none")
    print("30-35 without 'calendar' left:", bad_n if bad_n else "none")
    cal = sum(len(re.findall(r"30(&ndash;|–|-)35 calendar days", t)) for t in allt.values())
    print("30-35 calendar days occurrences:", cal)
    print("MOQ bulk row:", "30&ndash;35 calendar days after approval and deposit" in allt["moq-sampling-tooling/index.html"])
    print("MOQ unit note:", "quoted in calendar days" in allt["moq-sampling-tooling/index.html"])
    print("FAQ unit note x:", allt["faq/index.html"].count("bulk is quoted in calendar days"))
    print("low-moq lowest:", "then women's jeans at USD 13.97&ndash;19.12;" in allt["low-moq-denim-manufacturer/index.html"])
    for p in ("index.html", "denim-manufacturer-for-small-brands/index.html", "low-moq-denim-manufacturer/index.html", "private-label/index.html", "how-to-order/index.html"):
        ms = re.findall(r"[^.]{0,50}30(&ndash;|–|-)35 calendar days[^.]{0,40}", allt[p])[:2]
        print("  ", p, "::", [re.sub(r"\s+", " ", m)[:100] for m in ms])
    return 0


if __name__ == "__main__":
    sys.exit(main())
