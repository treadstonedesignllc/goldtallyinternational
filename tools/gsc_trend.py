#!/usr/bin/env python3
"""Fresh impressions per page and per query from the daily Search Console snapshots (A32, 25 Dec 2026).

Every file in ops/data/gsc/daily/ holds 28-day totals. Until the window starts dropping launch days (about 3 Jan 2027),
the gain between two snapshots is the impressions earned in between. A page or query whose 28-day count did not grow
over the last 7 snapshots earned no impressions that week, however good its 28-day average looks: do not rewrite a page
for it. Read-only; writes nothing.

Usage:
  python3 tools/gsc_trend.py                 # pages with 50+ impressions, sorted by 7-day gain
  python3 tools/gsc_trend.py --days 3        # gain over the last 3 snapshots
  python3 tools/gsc_trend.py --page /gold-price/pkr/   # that page's queries, with their gain
"""
import argparse
import glob
import json
import os
import signal

signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet exit when piped to head
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.goldtallyinternational.com"


def load(days):
    files = sorted(glob.glob(os.path.join(ROOT, "ops/data/gsc/daily/*.json")))
    if len(files) < 2:
        raise SystemExit("need at least two daily snapshots")
    days = min(days, len(files) - 1)
    return [(os.path.basename(f)[:-5], json.load(open(f))) for f in (files[-1 - days], files[-1])]


def pages(d):
    return {p["page"].replace(BASE, ""): p for p in d.get("top_pages_28d", [])}


def queries(d, page):
    rows = list(d.get("shared_queries_28d", []))
    for v in d.get("page_top_queries_28d", {}).values():
        rows += v
    out = {}
    for r in rows:
        if r["page"].replace(BASE, "") == page:
            out[r["query"]] = r
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--page")
    ap.add_argument("--min", type=int, default=50)
    a = ap.parse_args()
    (d0, old), (d1, new) = load(a.days)
    print(f"28-day totals {d0} -> {d1}; gain = impressions earned between the two snapshots")
    if a.page:
        q0, q1 = queries(old, a.page), queries(new, a.page)
        p0, p1 = pages(old).get(a.page), pages(new).get(a.page)
        if p1:
            print(f"page {a.page}: {p0['impressions'] if p0 else 0} -> {p1['impressions']} (gain {p1['impressions'] - (p0['impressions'] if p0 else 0)}), position {p1['position']}, clicks {p1['clicks']}")
        rows = sorted(q1.values(), key=lambda r: -r["impressions"])
        for r in rows:
            g = r["impressions"] - (q0[r["query"]]["impressions"] if r["query"] in q0 else 0)
            flag = "  no new impressions" if g == 0 else ""
            print(f"  {r['impressions']:>6} at {r['position']:>5}  gain {g:>5}  {r['query']}{flag}")
        return
    p0, p1 = pages(old), pages(new)
    rows = []
    for u, r in p1.items():
        if r["impressions"] < a.min:
            continue
        g = r["impressions"] - (p0[u]["impressions"] if u in p0 else 0)
        rows.append((g, r["impressions"], r["position"], r["clicks"], u))
    rows.sort(key=lambda x: (x[0], -x[1]))
    print(f"{'gain':>6} {'28d':>6} {'pos':>6} {'clk':>4}  page")
    for g, i, pos, c, u in rows:
        print(f"{g:>6} {i:>6} {pos:>6} {c:>4}  {u}{'  no new impressions' if g == 0 else ''}")


if __name__ == "__main__":
    main()
