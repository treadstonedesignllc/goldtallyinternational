"""Write src/static/data/silver-ref.json from a xaus.com spot response (A29, task 202612111733-A29-silver-price-pages).

Usage: python3 tools/silver_ref.py <response.json>
The response is https://xaus.com/api/v1/spot saved to a file (the FX reference GitHub Action fetches it), the same
source the browser reads for live silver (src/assets/js/data.js: silver_usd_oz, price_as_of or updated_at).
Writes the file only when silver_usd_oz is a plausible USD per troy ounce figure (5 to 500); otherwise exits 1 and
leaves the old file untouched. build/content_silver.py uses the file only while it is under 96 hours old.
"""
import json, os, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "src", "static", "data", "silver-ref.json")


def main(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    try:
        oz = float(d.get("silver_usd_oz") or (d.get("xag") or {}).get("price"))
    except (TypeError, ValueError, AttributeError):
        sys.exit("silver_ref: no silver_usd_oz in the response; file left as it was")
    if not (5 < oz < 500):
        sys.exit(f"silver_ref: implausible silver price {oz}; file left as it was")
    now = datetime.now(timezone.utc)
    upd = now
    for k in ("price_as_of", "updated_at"):
        v = d.get(k)
        if isinstance(v, str) and v:
            try:
                t = datetime.fromisoformat(v.replace("Z", "+00:00"))
                upd = (t if t.tzinfo else t.replace(tzinfo=timezone.utc)).astimezone(timezone.utc)
                break
            except ValueError:
                pass
        elif isinstance(v, (int, float)) and v > 0:
            upd = datetime.fromtimestamp(v / 1000 if v > 1e12 else v, timezone.utc)
            break
    if upd > now:
        upd = now
    out = {"updated": upd.strftime("%Y-%m-%dT%H:%M:%SZ"), "usd_oz": round(oz, 3), "source": "xaus.com",
           "source_url": "https://xaus.com/api/v1/spot", "note": ""}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"silver_ref: {oz} USD/oz at {out['updated']}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
