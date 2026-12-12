"""Schedule each day's Tally reels on YouTube Shorts and Instagram Reels through Postiz.

Runs in GitHub Actions (.github/workflows/post-reels.yml). The Postiz key lives only in the GitHub secret
POSTIZ_API_KEY; agents never see it.

Owner's schedule (12 Dec 2026): one reel every 3 hours, so a day's 7 reels go out over 21 hours:
slot 1 at 21:00 Dhaka on the delivery day, then 00:00, 03:00, 06:00, 09:00, 12:00 and 15:00 the next day.

Source of each reel: the original render (samples-NN.mp4, 1080 x 1920) on the branch render-NN, never the
smaller Drive copy. Caption and hashtags come from reels/scripts/samples/NN.json.
Every reel posted is recorded in ops/data/posted-reels.json, so nothing is ever posted twice.

Usage:
  python3 tools/post_reels.py check                 list the connected channels, post nothing
  python3 tools/post_reels.py schedule [YYYY-MM-DD] schedule that Dhaka day's delivered reels (default: today)
  python3 tools/post_reels.py one NN [minutes]      schedule a single reel NN, N minutes from now (default 10)
"""
import json, os, re, subprocess, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.postiz.com/public/v1"
KEY = os.environ.get("POSTIZ_API_KEY", "").strip()
LEDGER = ROOT / "ops" / "data" / "posted-reels.json"
DHAKA = timezone(timedelta(hours=6))
FIRST_HOUR = 21          # slot 1 goes out at 21:00 Dhaka
GAP_HOURS = 3            # one reel every 3 hours
SITE = "https://www.goldtallyinternational.com"

if not KEY:
    print("POSTIZ_API_KEY is not set; nothing to do."); sys.exit(0)
H = {"Authorization": KEY}


def api(method, path, **kw):
    for attempt in range(3):
        r = requests.request(method, API + path, headers=H, timeout=600, **kw)
        if r.status_code < 500 and r.status_code != 429:
            break
        time.sleep(20 * (attempt + 1))
    if r.status_code >= 300:
        raise SystemExit(f"Postiz {method} {path} failed: {r.status_code} {r.text[:400]}")
    return r.json() if r.text else {}


def channels():
    data = api("GET", "/integrations")
    items = data if isinstance(data, list) else data.get("integrations", data.get("data", []))
    found = {}
    for it in items:
        kind = (it.get("identifier") or it.get("providerIdentifier") or it.get("provider") or "").lower()
        if it.get("disabled"):
            continue
        if kind == "youtube":
            found["youtube"] = it
        elif kind.startswith("instagram"):
            found["instagram"] = it
    return found


def delivered(day):
    """[(slot, NN, title)] delivered on this Dhaka date, from reels/pitches/done.md."""
    out = []
    for line in (ROOT / "reels" / "pitches" / "done.md").read_text().splitlines():
        m = re.search(r"\((\d+)\.json, delivered (\d{4}-\d\d-\d\d) slot (\d)\)", line)
        if m and m.group(2) == day:
            out.append((int(m.group(3)), m.group(1), line.split("(")[0].lstrip("- ").strip()))
    return sorted(out)


def video(nn):
    """Fetch the original render from the branch render-NN."""
    dest = Path(f"/tmp/reel-{nn}.mp4")
    if not dest.exists():
        subprocess.run(["git", "fetch", "-q", "--depth=1", "origin", f"render-{nn}"], cwd=ROOT, check=True)
        blob = subprocess.run(["git", "show", f"FETCH_HEAD:samples-{nn}.mp4"], cwd=ROOT, check=True, capture_output=True).stdout
        dest.write_bytes(blob)
    return dest


def texts(nn):
    s = json.loads((ROOT / "reels" / "scripts" / "samples" / f"{nn}.json").read_text())
    tags = [t if t.startswith("#") else "#" + t for t in s.get("hashtags", [])]
    if "#goldtally" not in tags:
        tags.append("#goldtally")
    cap = s["caption"].strip()
    yt = f"{cap}\n\nLive gold price in your currency: {SITE}\n\n{' '.join(tags)}"
    ig = f"{cap}\n\nLive gold price in your currency: link in bio.\n\n{' '.join(tags)}"
    return s["title"].strip()[:100], yt, ig, [t.lstrip("#") for t in tags]


def schedule(nn, when, ch, ledger):
    title, yt, ig, tags = texts(nn)
    path = video(nn)
    print(f"  uploading {path.name} ({path.stat().st_size // 1024} KB)")
    with open(path, "rb") as f:
        media = api("POST", "/upload", files={"file": (f"tally-{nn}.mp4", f, "video/mp4")})
    m = {"id": media["id"], "path": media["path"]}
    posts = []
    if "youtube" in ch:
        posts.append({"integration": {"id": ch["youtube"]["id"]}, "value": [{"content": yt, "image": [m]}],
                      "settings": {"__type": "youtube", "title": title, "type": "public", "selfDeclaredMadeForKids": "no",
                                   "made_with_ai": False, "tags": [{"value": t, "label": t} for t in tags[:10]]}})
    if "instagram" in ch:
        kind = (ch["instagram"].get("identifier") or ch["instagram"].get("providerIdentifier") or "instagram-standalone").lower()
        posts.append({"integration": {"id": ch["instagram"]["id"]}, "value": [{"content": ig, "image": [m]}],
                      "settings": {"__type": kind, "post_type": "post", "is_trial_reel": False, "collaborators": []}})
    body = {"type": "schedule", "date": when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
            "shortLink": False, "tags": [], "posts": posts}
    res = api("POST", "/posts", json=body)
    ledger[nn] = {"title": title, "scheduled_dhaka": when.astimezone(DHAKA).strftime("%Y-%m-%d %H:%M"),
                  "channels": sorted(ch), "postiz": res}
    LEDGER.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n")
    print(f"  scheduled {nn} '{title}' for {ledger[nn]['scheduled_dhaka']} Dhaka on {', '.join(sorted(ch))}")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "schedule"
    ch = channels()
    print("Connected:", {k: v.get("name") for k, v in ch.items()})
    if mode == "check":
        return
    if not ch:
        raise SystemExit("No YouTube or Instagram channel connected in Postiz.")
    ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {}
    now = datetime.now(DHAKA)
    if mode == "one":
        nn = sys.argv[2]
        mins = int(sys.argv[3]) if len(sys.argv) > 3 else 10
        if nn in ledger:
            print(f"{nn} already scheduled: {ledger[nn]['scheduled_dhaka']}"); return
        schedule(nn, now + timedelta(minutes=mins), ch, ledger); return
    day = sys.argv[2] if len(sys.argv) > 2 else now.strftime("%Y-%m-%d")
    base = datetime.strptime(day, "%Y-%m-%d").replace(hour=FIRST_HOUR, tzinfo=DHAKA)
    reels = delivered(day)
    print(f"{day}: {len(reels)} reels delivered")
    for slot, nn, title in reels:
        if nn in ledger:
            print(f"  {nn} already scheduled for {ledger[nn]['scheduled_dhaka']}"); continue
        when = base + timedelta(hours=GAP_HOURS * (slot - 1))
        if when < now + timedelta(minutes=5):
            when = now + timedelta(minutes=10)   # a late reel still goes out, just a little later
        schedule(nn, when, ch, ledger)


if __name__ == "__main__":
    main()
