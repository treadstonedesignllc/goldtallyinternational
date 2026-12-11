"""Fetch one Pexels photo for every guide that has none, and save it in the site's style.

Runs in GitHub Actions (.github/workflows/article-images.yml). The Pexels key lives only in the GitHub secret
PEXELS_API_KEY; agents never see it. Pexels photos are free to use; we still credit the photographer under each picture.
Writes src/static/img/guides/<slug>.webp (1200 x 675) and build/data/article_images.json.
"""
import io, json, os, re, sys, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "build" / "data"
OUT = ROOT / "src" / "static" / "img" / "guides"
OUT.mkdir(parents=True, exist_ok=True)
MAX = int(os.environ.get("MAX_IMAGES", "40"))
KEY = os.environ.get("PEXELS_API_KEY", "").strip()
if not KEY:
    print("PEXELS_API_KEY is not set; nothing to do."); sys.exit(0)

images = json.loads((DATA / "article_images.json").read_text())
queries = json.loads((DATA / "image_queries.json").read_text())
used = {v.get("pexels_id") for v in images.values()}

# Every guide slug and kind, read from the source files.
guides = []
for f in sorted((ROOT / "build").glob("content_guides.py")) + sorted((ROOT / "build" / "articles").glob("*.py")):
    for m in re.finditer(r'guide\(\s*"([^"]+)",\s*"([^"]*)",\s*"[^"]*",\s*"[^"]*",\s*"(\w+)"', f.read_text(), re.S):
        guides.append((m.group(1), m.group(2), m.group(3)))

def get(url):
    req = urllib.request.Request(url, headers={"Authorization": KEY, "User-Agent": "GoldTallyInternational/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

done = 0
for slug, title, kind in guides:
    if done >= MAX: break
    if slug in images and (OUT / f"{slug}.webp").exists(): continue
    q = queries.get(slug) or queries["_kinds"].get(kind) or queries["_default"]
    try:
        res = json.loads(get("https://api.pexels.com/v1/search?" + urllib.parse.urlencode(
            {"query": q, "per_page": 40, "orientation": "landscape"})))
    except Exception as e:
        print("search failed", slug, e); continue
    pick = next((p for p in res.get("photos", []) if p["id"] not in used), None)
    if not pick:
        print("no photo", slug, q); continue
    try:
        raw = get(pick["src"]["large2x"])
    except Exception as e:
        print("download failed", slug, e); continue
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    w, h = im.size; tw = 1200; th = 675
    s = max(tw / w, th / h); im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
    w, h = im.size; l = (w - tw) // 2; t = (h - th) // 2
    im.crop((l, t, l + tw, t + th)).save(OUT / f"{slug}.webp", "WEBP", quality=78, method=6)
    alt = (pick.get("alt") or "").strip() or f"Photo for the guide: {title}"
    images[slug] = {"file": f"/img/guides/{slug}.webp", "alt": alt[:160], "query": q, "pexels_id": pick["id"],
                    "pexels_url": pick["url"], "photographer": pick["photographer"], "photographer_url": pick["photographer_url"]}
    used.add(pick["id"]); done += 1
    print("ok", slug, pick["id"])

(DATA / "article_images.json").write_text(json.dumps(images, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
print(f"added {done}, total {len(images)}")
