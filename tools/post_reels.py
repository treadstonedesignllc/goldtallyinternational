"""Schedule each day's Tally reels on YouTube Shorts, Instagram Reels and Pinterest (video pins) through Postiz.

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
  python3 tools/post_reels.py catchup               add Pinterest to reels already scheduled but not yet posted
"""
import json, os, re, subprocess, sys, time, urllib.parse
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
        elif kind == "pinterest":
            found["pinterest"] = it
        elif kind.startswith("tiktok"):
            found["tiktok"] = it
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
    ytlink = (s.get("link") or SITE).replace("utm_source=instagram", "utm_source=youtube")
    yt = f"{cap}\n\nMore on this story and today's gold price: {ytlink}\n\n{' '.join(tags)}"
    ig = f"{cap}\n\nLive gold price in your currency: link in bio.\n\n{' '.join(tags)}"
    link = s.get("link") or SITE
    link = link.replace("utm_source=instagram", "utm_source=pinterest") if "utm_source=" in link else link + ("&" if "?" in link else "?") + "utm_source=pinterest&utm_medium=social&utm_campaign=tally-reels"
    pin = f"{cap} {' '.join(tags)}"[:490]
    tt = f"{cap}\n\nLive gold price in your currency: link in bio.\n\n{' '.join(tags)}"[:2200]
    return s["title"].strip()[:100], yt, ig, [t.lstrip("#") for t in tags], pin, link, tt


def cover(nn, path):
    """Pinterest video pins need a cover image: a frame from the reel's hook (second 2.5)."""
    out = Path(f"/tmp/cover-{nn}.jpg")
    if not out.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.5", "-i", str(path), "-frames:v", "1", "-q:v", "2", str(out)], check=True)
    with open(out, "rb") as f:
        c = api("POST", "/upload", files={"file": (out.name, f, "image/jpeg")})
    return {"id": c["id"], "path": c["path"]}


def pin_post(ch, m, title, pin, link, cov):
    boards = json.loads((ROOT / "build" / "data" / "pinterest_boards.json").read_text())
    return {"integration": {"id": ch["pinterest"]["id"]}, "value": [{"content": pin, "image": [m, cov]}],
            "settings": {"__type": "pinterest", "board": boards["tally-reels"], "title": title, "link": link, "dominant_color": "#0E1A34"}}


def tiktok_post(ch, m, title, tt):
    # TikTok via Postiz: public direct post, comments, duets and stitches on, not branded content.
    return {"integration": {"id": ch["tiktok"]["id"]}, "value": [{"content": tt, "image": [m]}],
            "settings": {"__type": "tiktok", "title": title[:90], "privacy_level": "PUBLIC_TO_EVERYONE",
                         "duet": True, "stitch": True, "comment": True, "autoAddMusic": "no",
                         "brand_content_toggle": False, "brand_organic_toggle": False,
                         "video_made_with_ai": False, "content_posting_method": "DIRECT_POST"}}


# Owner-approved test (CEO decision 64, 17 Dec): Instagram gets only slots 4, 6 and 7 (practical, two-part story part 1 and part 2)
# from 17 to 21 Dec; YouTube, TikTok and Pinterest keep all 7. After IG_TEST_END every slot goes to Instagram again.
# CEO decision 77 (21 Dec): kept to 4 Jan. Instagram views per test reel median 140 (reels 63 to 78) vs 7 for reels 40 to 53 (all 7 slots, 15 and 16 Dec).
IG_SLOTS = {4, 6, 7, 8, 9}
IG_TEST_END = "2027-01-04"


# CEO decision 72 (19 Dec): a reel whose link is the facts page or the home page gets no Pinterest pin
# (repeated pins to one URL look like spam); reels that link their own page keep their video pin.
WEAK_PIN_PATHS = {"", "/", "/guides/gold-facts-and-figures/"}


def weak_pin_link(nn):
    link = json.loads((ROOT / "reels" / "scripts" / "samples" / f"{nn}.json").read_text()).get("link") or SITE
    path = urllib.parse.urlsplit(link).path
    return path in WEAK_PIN_PATHS or path.rstrip("/") + "/" in WEAK_PIN_PATHS


# CEO decision 79 (21 Dec): TikTok shows 0 views on 35 public videos, so until it shows views
# only slots 4 (practical) and 8 (viral) go to TikTok; posting 8 a day into silence looks automated.
# CEO decision 104 (28 Dec): still 0 views on every video after 7 more days, so TikTok is paused
# for every slot until the owner checks the account and its video privacy in the TikTok app.
TT_SLOTS = set()


def schedule(nn, when, ch, ledger, only=None, slot=None):
    if slot is not None and slot not in TT_SLOTS and "tiktok" in ch:
        ch = {k: v for k, v in ch.items() if k != "tiktok"}
        print(f"  slot {slot}: TikTok skipped (decision 79)")
    if "pinterest" in ch and weak_pin_link(nn):
        if only == "pinterest":
            print(f"  {nn}: no Pinterest pin, link is the facts or home page (decision 72)"); return
        ch = {k: v for k, v in ch.items() if k != "pinterest"}
        print(f"  {nn}: Pinterest skipped, link is the facts or home page (decision 72)")
    if slot is not None and slot not in IG_SLOTS and when.strftime("%Y-%m-%d") <= IG_TEST_END and "instagram" in ch:
        ch = {k: v for k, v in ch.items() if k != "instagram"}
        print(f"  slot {slot}: Instagram skipped (posting-volume test to {IG_TEST_END})")
    title, yt, ig, tags, pin, link, tt = texts(nn)
    path = video(nn)
    print(f"  uploading {path.name} ({path.stat().st_size // 1024} KB)")
    with open(path, "rb") as f:
        media = api("POST", "/upload", files={"file": (f"tally-{nn}.mp4", f, "video/mp4")})
    m = {"id": media["id"], "path": media["path"]}
    posts = []
    if only:   # add one platform to a reel already scheduled on the others
        posts.append(pin_post(ch, m, title, pin, link, cover(nn, path)) if only == "pinterest" else tiktok_post(ch, m, title, tt))
        body = {"type": "schedule", "date": when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                "shortLink": False, "tags": [], "posts": posts}
        res = api("POST", "/posts", json=body)
        ledger[nn]["channels"] = sorted(set(ledger[nn]["channels"]) | {only})
        ledger[nn]["postiz_" + only] = res
        LEDGER.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n")
        print(f"  added {only} for {nn} '{title}' at {ledger[nn]['scheduled_dhaka']} Dhaka"); return
    if "pinterest" in ch:
        posts.append(pin_post(ch, m, title, pin, link, cover(nn, path)))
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
                  "channels": sorted(c for c in ch if c != "tiktok"), "postiz": res}
    LEDGER.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n")
    if "tiktok" in ch:   # separate request: a TikTok problem must never block the other platforms
        try:
            tb = {"type": "schedule", "date": body["date"], "shortLink": False, "tags": [], "posts": [tiktok_post(ch, m, title, tt)]}
            ledger[nn]["postiz_tiktok"] = api("POST", "/posts", json=tb)
            ledger[nn]["channels"] = sorted(set(ledger[nn]["channels"]) | {"tiktok"})
            LEDGER.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n")
        except (Exception, SystemExit) as e:
            print(f"  TikTok not scheduled for {nn}: {e}")
    print(f"  scheduled {nn} '{title}' for {ledger[nn]['scheduled_dhaka']} Dhaka on {', '.join(sorted(ch))}")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "schedule"
    ch = channels()
    print("Connected:", {k: (v.get("name"), v.get("identifier") or v.get("providerIdentifier"), v.get("id")) for k, v in ch.items()})
    if mode == "check":
        return
    if not ch:
        raise SystemExit("No YouTube or Instagram channel connected in Postiz.")
    ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {}
    now = datetime.now(DHAKA)
    if mode == "catchup":   # add Pinterest or TikTok to reels already scheduled on the others but not yet posted
        for nn, row in list(ledger.items()):
            when = datetime.strptime(row["scheduled_dhaka"], "%Y-%m-%d %H:%M").replace(tzinfo=DHAKA)
            for plat in ("pinterest", "tiktok"):
                if plat in ch and plat not in ledger[nn]["channels"] and when > now + timedelta(minutes=5):
                    schedule(nn, when, ch, ledger, only=plat)
        return
    if mode == "only":   # only PLATFORM NN [MIN]: post an existing reel to one platform
        plat, nn = sys.argv[2].split()[:2] if len(sys.argv) == 3 else sys.argv[2:4]
        rest = (sys.argv[2].split()[2:] if len(sys.argv) == 3 else sys.argv[4:])
        mins = int(rest[0]) if rest else 10
        ledger.setdefault(nn, {"title": texts(nn)[0], "scheduled_dhaka": (now + timedelta(minutes=mins)).strftime("%Y-%m-%d %H:%M"), "channels": []})
        schedule(nn, now + timedelta(minutes=mins), ch, ledger, only=plat); return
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
        if slot == 8:   # Viral Lab reel (CEO decision 71): 19:30 Dhaka on its delivery day, all platforms
            when = base.replace(hour=19, minute=30)
        if slot == 9:   # Story Studio reel (CEO decision 82): 22:30 Dhaka on its delivery day, all platforms
            when = base.replace(hour=22, minute=30)
        if when < now + timedelta(minutes=5):
            when = now + timedelta(minutes=10)   # a late reel still goes out, just a little later
        schedule(nn, when, ch, ledger, slot=slot)


if __name__ == "__main__":
    main()
