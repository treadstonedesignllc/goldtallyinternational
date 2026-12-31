#!/usr/bin/env python3
"""Position of fresh impressions, with and without /gold-price/brl/ (A31, 31 Dec 2026).

The daily average position in Search Console moves with the mix of pages: /gold-price/brl/ sits at about 7 with
Brazil desktop impressions that rise and fall in the thousands, so a smaller BRL day makes the whole site look worse.
This reads two consecutive daily snapshots in ops/data/gsc/daily/ (28-day totals per page), takes the impressions
each page gained in between and the position those new impressions came at, and prints the totals for every page
except BRL, and for BRL alone. Approximate: 28-day positions are averages, and once the window drops launch days
(from about 3 Jan 2027) the gain is net of the dropped day. Read-only; writes nothing.

Usage:
  python3 tools/gsc_fresh.py            # one row per snapshot, plus the last two 7-snapshot weeks
"""
import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCLUDE = ("/gold-price/brl/",)


def pages(path):
    with open(path) as fh:
        return {p["page"]: p for p in json.load(fh).get("top_pages_28d", [])}


def fresh(older, newer):
    a, b = pages(older), pages(newer)
    out = {"site": [0, 0.0], "brl": [0, 0.0]}
    for url, p in b.items():
        o = a.get(url, {"impressions": 0, "position": 0})
        gain = p["impressions"] - o["impressions"]
        if gain <= 0:
            continue
        weight = p["impressions"] * p["position"] - o["impressions"] * o["position"]
        key = "brl" if url.endswith(EXCLUDE) else "site"
        out[key][0] += gain
        out[key][1] += weight
    return {k: (v[0], round(v[1] / v[0], 1) if v[0] else None) for k, v in out.items()}


def main():
    files = sorted(glob.glob(os.path.join(ROOT, "ops/data/gsc/daily/*.json")))
    if len(files) < 2:
        raise SystemExit("need at least two daily snapshots")
    print("snapshot     ex-BRL new imp  at pos   BRL new imp  at pos")
    for i in range(1, len(files)):
        r = fresh(files[i - 1], files[i])
        print(f"{os.path.basename(files[i])[:10]}   {r['site'][0]:>12}  {r['site'][1]!s:>6}   {r['brl'][0]:>11}  {r['brl'][1]!s:>6}")
    if len(files) >= 15:
        for label, a, b in (("previous 7", files[-15], files[-8]), ("last 7", files[-8], files[-1])):
            r = fresh(a, b)
            print(f"{label:<12} ex-BRL {r['site'][0]} at {r['site'][1]}; BRL {r['brl'][0]} at {r['brl'][1]}")


if __name__ == "__main__":
    main()
