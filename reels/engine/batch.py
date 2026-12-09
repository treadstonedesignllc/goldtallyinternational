#!/usr/bin/env python3
"""Print the scripts due in the next window, for the scheduled render job.
Usage: python3 reels/engine/batch.py [--hours 6] [--all DATE]"""
import argparse, json, datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser()
ap.add_argument("--hours", type=float, default=6.5)
ap.add_argument("--all", default=None, help="every script for this date (YYYY-MM-DD)")
a = ap.parse_args()
now = dt.datetime.now(dt.timezone.utc)
dates = {a.all} if a.all else {now.date().isoformat(), (now + dt.timedelta(hours=a.hours)).date().isoformat()}
out = []
for d in sorted(dates):
    for p in sorted((ROOT / "reels/scripts" / d).glob("*.json")):
        if a.all:
            out.append(p); continue
        try:
            slot = dt.datetime.fromisoformat(json.loads(p.read_text())["slot_utc"].replace("Z", "+00:00"))
        except Exception:
            continue
        if now - dt.timedelta(minutes=10) <= slot < now + dt.timedelta(hours=a.hours):
            out.append(p)
print(" ".join(str(p.relative_to(ROOT)) for p in out))
