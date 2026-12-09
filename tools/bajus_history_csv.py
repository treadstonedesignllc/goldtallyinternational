"""Writes src/static/data/bajus-history.csv from bajus-history.json (A27). Run after adding a row to the JSON."""
import csv, json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "static", "data")
j = json.load(open(os.path.join(D, "bajus-history.json"), encoding="utf-8"))
with open(os.path.join(D, "bajus-history.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["effective_date", "effective_time", "k22_bdt_per_bhori", "k21_bdt_per_bhori", "k18_bdt_per_bhori", "traditional_bdt_per_bhori", "source_publisher", "source_url", "note"])
    for r in j["rows"]:
        s = r["sources"][0]
        w.writerow([r["effective"], r.get("time") or "", r["k22"], r["k21"], r["k18"], r.get("trad") or "", s["publisher"], s["url"], r.get("note") or ""])
print("rows:", len(j["rows"]))
