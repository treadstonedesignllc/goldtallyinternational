"""Make the robot account gsc-reader a verified owner of the site in Search Console (CEO, 13 Dec 2026).

Search Console's "Add user" screen refuses service accounts ("email not found"). Workaround: the robot verifies the
site itself through Google's Site Verification API. A verified owner of https://www.goldtallyinternational.com/
automatically gets Search Console access, so tools/gsc_pull.py can then read the data.

Runs in GitHub Actions (.github/workflows/gsc-verify.yml), signed in keylessly as gsc-reader.
  python3 tools/gsc_verify.py token    ask Google for this robot's verification meta tag; save it to build/data/google_verify.json
  python3 tools/gsc_verify.py verify   after the tag is live on the site, verify and become an owner
  python3 tools/gsc_verify.py add      add the property to the robot's own Search Console list
"""
import json, re, sys
from pathlib import Path
import google.auth, google.auth.transport.requests, requests

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.goldtallyinternational.com/"
OUT = ROOT / "build" / "data" / "google_verify.json"
API = "https://www.googleapis.com/siteVerification/v1"

creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/siteverification", "https://www.googleapis.com/auth/webmasters"])
creds.refresh(google.auth.transport.requests.Request())
H = {"Authorization": f"Bearer {creds.token}", "Content-Type": "application/json"}
site = {"type": "SITE", "identifier": SITE}

mode = sys.argv[1] if len(sys.argv) > 1 else "token"
if mode == "token":
    r = requests.post(f"{API}/token", headers=H, json={"site": site, "verificationMethod": "META"}, timeout=60)
    print(r.status_code, r.text[:300])
    r.raise_for_status()
    tag = r.json()["token"]
    content = re.search(r'content="([^"]+)"', tag).group(1)
    OUT.write_text(json.dumps({"robot_meta_content": content}, indent=1) + "\n")
    print("saved", OUT)
elif mode == "add":
    # A verified owner must also add the property to its own Search Console list before it can query it.
    from urllib.parse import quote
    r = requests.put("https://www.googleapis.com/webmasters/v3/sites/" + quote(SITE, safe=""), headers=H, timeout=60)
    print("add", r.status_code, r.text[:300])
    r2 = requests.get("https://www.googleapis.com/webmasters/v3/sites", headers=H, timeout=60)
    print("sites", r2.status_code, r2.text[:500])
else:
    r = requests.post(f"{API}/webResource", params={"verificationMethod": "META"}, headers=H, json={"site": site}, timeout=60)
    print(r.status_code, r.text[:500])
    r.raise_for_status()
    print("VERIFIED: gsc-reader is now an owner of", SITE)
