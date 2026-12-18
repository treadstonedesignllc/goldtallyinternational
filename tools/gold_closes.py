"""Write src/static/data/gold-closes.json from a xaus.com history response (A29, task 202612091039).

Usage: python3 tools/gold_closes.py <response.json>
The response is https://xaus.com/api/v1/history saved to a file (the FX reference GitHub Action fetches it).
It is the same series the price history chart reads in the browser: {"points": [{"d": "YYYY-MM-DD", "c": <USD per troy oz>}, ...]}.
Keeps the last 45 daily closes before today (UTC) and, as history_from, the first close in the response, so price pages can print a recent days table in the HTML.
Writes the file only when at least 12 valid closes exist and the newest is under 7 days old; otherwise exits 1
and leaves the old file untouched. build/registry.py uses the file only while it is under 72 hours old.
"""
import json, os, re, sys
from datetime import date, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "src", "static", "data", "gold-closes.json")
SOURCE_URL = "https://xaus.com/api/v1/history"
KEEP = 45


def main(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    now = datetime.now(timezone.utc)
    today = now.date().isoformat()
    pts = {}
    for p in (d.get("points") or []) if isinstance(d, dict) else []:
        if not isinstance(p, dict):
            continue
        day, c = str(p.get("d", ""))[:10], p.get("c")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day) or day >= today:
            continue  # today's figure is not a close yet
        try:
            c = float(c)
        except (TypeError, ValueError):
            continue
        if 500 < c < 50000:
            pts[day] = round(c, 2)
    first = min(pts) if pts else ""  # the first close the feed returns, for the date tool's range (A29, task 202612170055)
    days = sorted(pts)[-KEEP:]
    if len(days) < 12:
        sys.exit(f"gold_closes: only {len(days)} valid closes; file left as it was")
    if date.fromisoformat(days[-1]) < now.date() - timedelta(days=7):
        sys.exit(f"gold_closes: newest close {days[-1]} is over 7 days old; file left as it was")
    out = {"updated": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "source": "xaus.com", "source_url": SOURCE_URL,
           "unit": "USD per troy ounce, daily close", "history_from": first, "points": [{"d": k, "c": pts[k]} for k in days]}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"gold_closes: wrote {len(days)} closes, {days[0]} to {days[-1]}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
