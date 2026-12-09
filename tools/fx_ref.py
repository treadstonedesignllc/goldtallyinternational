"""Write src/static/data/fx-ref.json from an ExchangeRate-API response (A23, task 202612091552).

Usage: python3 tools/fx_ref.py <response.json>
The response is https://open.er-api.com/v6/latest/USD saved to a file (the GitHub Action fetches it).
Writes the file only when result is "success" and every currency in build/registry.py CURRENCIES has a
positive rate; otherwise exits 1 and leaves the old file untouched. build/registry.py uses the file only
while it is under 72 hours old and prints the "Rates By Exchange Rate API" credit.
"""
import json, os, sys
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "build"))
from registry import CURRENCIES  # noqa: E402

OUT = os.path.join(HERE, "..", "src", "static", "data", "fx-ref.json")
SOURCE_URL = "https://open.er-api.com/v6/latest/USD"


def main(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    if d.get("result") != "success" or d.get("base_code") != "USD":
        sys.exit(f"fx_ref: not a USD success response (result={d.get('result')!r}); file left as it was")
    if "time_last_update_utc" in d:
        upd = parsedate_to_datetime(d["time_last_update_utc"]).astimezone(timezone.utc)
    else:
        upd = datetime.fromtimestamp(int(d["time_last_update_unix"]), timezone.utc)
    src = d.get("rates") or {}
    rates, missing = {}, []
    for code, _name, _country in CURRENCIES:
        v = src.get(code)
        if isinstance(v, (int, float)) and v > 0:
            rates[code] = v
        else:
            missing.append(code)
    if missing:
        sys.exit(f"fx_ref: missing rates for {', '.join(missing)}; file left as it was")
    out = {"updated": upd.strftime("%Y-%m-%dT%H:%M:%SZ"), "source": "ExchangeRate-API",
           "source_url": SOURCE_URL, "rates": rates}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"fx_ref: wrote {len(rates)} rates, updated {out['updated']}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
