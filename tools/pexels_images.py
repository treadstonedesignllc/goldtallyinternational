"""Fetch one stock photo for every guide that has none, and save it in the site's style.

Runs in GitHub Actions (.github/workflows/article-images.yml). Source: Pexels if the GitHub secret PEXELS_API_KEY
is set, otherwise Pixabay with PIXABAY_API_KEY (12 Dec 2026: Pexels paused new API keys). Agents never see the keys.
Both libraries are free to use; we still credit the photographer and the library under each picture.
Pixabay terms: photos are downloaded to our own server (no hotlinking), which this script does.
Writes src/static/img/guides/<slug>.webp (1200 x 675) and build/data/article_images.json.
"""
import io, json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "build" / "data"
OUT = ROOT / "src" / "static" / "img" / "guides"
OUT.mkdir(parents=True, exist_ok=True)
MAX = int(os.environ.get("MAX_IMAGES", "40"))
KEY = os.environ.get("PEXELS_API_KEY", "").strip()
PXB = os.environ.get("PIXABAY_API_KEY", "").strip()
SOURCE = "Pexels" if KEY else "Pixabay" if PXB else None
if not SOURCE:
    print("No PEXELS_API_KEY or PIXABAY_API_KEY set; nothing to do."); sys.exit(0)

images = json.loads((DATA / "article_images.json").read_text())
queries = json.loads((DATA / "image_queries.json").read_text())
used = {(v.get("source", "Pexels"), v.get("pexels_id") or v.get("photo_id")) for v in images.values()}
# Photos the reviewer rejected (faces, brands, off topic) are never picked again.
REJ = DATA / "image_rejects.json"
used |= {tuple(x) for x in (json.loads(REJ.read_text()) if REJ.exists() else [])}

# Every guide slug and kind, read from the source files.
guides = []
for f in sorted((ROOT / "build").glob("content_guides.py")) + sorted((ROOT / "build" / "articles").glob("*.py")):
    for m in re.finditer(r'guide\(\s*"([^"]+)",\s*"([^"]*)",\s*"[^"]*",\s*"[^"]*",\s*"(\w+)"', f.read_text(), re.S):
        guides.append((m.group(1), m.group(2), m.group(3)))

def get(url):
    h = {"User-Agent": "GoldTallyInternational/1.0"}
    if SOURCE == "Pexels": h["Authorization"] = KEY
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

# Quality filter (CEO, 12 Dec 2026): if the search phrase is about gold, the photo must be tagged gold, and never
# show people, faces, crypto, currencies, animals, food or film props. City photos (no "gold" in the phrase) skip the gold rule.
BAD = {"woman", "women", "girl", "man", "men", "person", "people", "model", "face", "portrait", "beauty", "fashion",
       "bride", "lady", "boy", "child", "makeup", "mannequin", "bitcoin", "crypto", "cryptocurrency", "ethereum",
       "euro", "snake", "animal", "food", "fruit", "lord of the rings", "the one ring", "cartoon", "vulture", "ear",
       "body", "skin", "selfie", "smile", "hair", "hand", "hands", "fingers", "legs", "harry potter", "hogwarts", "tie",
       "shopping cart", "cart", "textile", "fabric", "scarf", "clothes", "clothing", "bag", "handbag",
       # A14 review 6 (13 Dec): brand slogans and logos, cash, souvenirs and film or fantasy props
       "gold is money", "intergold", "degussa", "valcambi", "argor", "heraeus", "pamp", "logo", "brand",
       "cent", "cents", "banknote", "banknotes", "bill", "bills", "dollar", "pound", "pounds", "sterling", "penny",
       "souvenir", "souvenirs", "lamp", "aladdin", "genie", "fantasy", "pirate", "candle", "candles", "dragon", "dates",
       # A14 review 7 (14 Dec): charts that read as forecasts, other currencies, novelty bars, religious symbols, faces on coins
       "chart", "graph", "arrow", "growth", "ruble", "rubles", "russia", "rouble", "new year", "christmas", "happy",
       "cross", "crucifix", "barrel", "indians", "chief", "head",
       # A14 review 8 (15 Dec): crypto coins, cash piles and portrait coins of rulers
       "bitcoins", "btc", "blockchain", "cyber", "cash", "emperor", "empress", "kaiser", "sisi", "tweezers",
       # A14 review 9 (16 Dec): bar counters and drinks, treasure chest props, national bullion coin designs, sycee
       "cup", "shaker", "drink", "drinks", "cocktail", "glass", "bottle", "chest", "philharmonic", "philharmoniker",
       "vienna", "ancient", "chinese", "yuanbao", "sycee", "leather",
       # A14 review 10 (17 Dec): flower still lifes, portrait ducats, chocolate euro coins in a milk can
       "rose", "roses", "petals", "blossoms", "flower", "flowers", "ducat", "ducats", "franz", "joseph", "can", "milk",
       "chocolate", "pot", "leprechaun", "darling",
       # A14 review 11 (18 Dec): chimney sweep good-luck figures, currency coin stacks, dealer-branded bars
       "chimney", "sweep", "luck", "lucky", "clover", "congratulations", "years", "currency", "platinum",
       # A14 review 12 (19 Dec): diamond bangle, pocket watch on a map, Florence shop front, bar stools, start-up safe,
       # piggy bank, Bundesbank and refiner marked bars
       "diamond", "diamonds", "clock", "watch", "pocket", "map", "florence", "shop", "shops", "barstools", "barstool",
       "stools", "interior", "piggy", "pig", "startup", "start up", "begin", "stock exchange", "bundesbank", "deutsche",
       "umicore",
       # A14 review 13 (20 Dec): pearl garland, Chinese souvenir tags, branded card bar, zodiac medal, rings on a bible,
       # Australian circulation coins (A34 task)
       "pearl", "pearls", "deco", "decoration", "garland", "panels", "china", "beijing", "sticker", "zodiac", "gemini",
       "twins", "star sign", "bible", "wed", "australia", "australian",
       # A14 review 14 (21 Dec): engraved love-message bracelet, wedding rings on hallmark and silver guides, winged heart
       # costume pendant, market stall with people, Brazil museum bars with refiner marks, German beer tap
       "love", "wedding", "winged", "ethnic", "museum", "brazil", "germany", "german", "tap", "tape", "celebration",
       # A14 review 15 (22 Dec): glass bead costume bracelet, autumn leaf with a silver ring, key ring, brass pendulum,
       # Swiss Bank Corporation kilo bars, brass eyelets
       "bead", "beads", "beaded", "leaf", "leaves", "ivy", "autumn", "key", "keys", "keychain", "pendulum", "cone",
       "swiss", "eyelet", "eyelets", "grommet", "loosen", "closure",
       # A14 review 16 (23 Dec): crystal costume ring cluster for Jaipur, silver signet ring beside a brass wax seal
       "crystal", "crystals", "rhinestone", "seal", "imprint", "wax", "signet",
       # A14 review 17 (24 Dec): Toronto skyline with the CN Tower picked for "riyadh skyline kingdom centre"
       "toronto", "canada", "ontario",
       # A14 review 18 (25 Dec): Kathmandu street crowd with shop signs
       "crowd", "street", "traffic", "road", "motorcycle", "motorbike", "pedestrian", "pedestrians", "tourists",
       # A14 review 18 (25 Dec): what the first fallback run let through
       "guitar", "bigsby", "cabin", "ghost", "toy", "bear", "teddy", "cutlery", "spoon", "spoons", "fork", "forks", "knife",
       "knives", "notebook", "notebooks", "chime", "chimes", "wind chime", "dance", "dancer", "bali", "balinese", "david",
       "star of david", "jewish", "judaism", "larimar", "roof", "tiles", "yuan", "ingots", "drops", "water drops",
       # A14 review 20 (27 Dec): ship figurehead in Portsmouth, church relic locket, seashell pendants, sink plug chain
       "ship", "boat", "bow", "figurehead", "portsmouth", "relic", "holy", "saint", "church", "religion", "seashell",
       "seashells", "shell", "shells", "beach", "plug", "fontaine", "sink",
       # A14 review 21 (28 Dec): goldfish for "gold coin scale" (fish scales), skull rings, diamond ring in a gilded casket
       "fish", "goldfish", "aquarium", "underwater", "koi", "skull", "skulls", "crossbones", "casket", "carton",
       # A14 review 23 (30 Dec): steel cable bangles, feather dreamcatcher earrings, enamel horse earrings, rupee coins,
       # snowflake obsidian bracelet, wooden bangles
       "stainless", "steel", "feather", "feathers", "dreamcatcher", "horse", "horses", "enamel", "rupee", "rupees",
       "banknote", "obsidian", "snowflake", "wooden", "lacquer",
       # A14 review 24 (31 Dec): 3D "sloth vs vitality" balance render, engraved name bar necklace on a branded card
       "sloth", "vitality", "personalization", "personalized", "engraved name"}
# Photographers whose gold bars all carry one company's logo and slogan.
BAD_USERS = {"global_intergold", "flutie8211",  # flutie8211: Global InterGold branded bar (30 Dec)
             "hamiltonleen", "motionstock",  # motionstock: 3D cash renders with currency signs
             "zlaťáky",  # Czech dealer: bars with refiner logos (Heraeus) next to platinum bars
             "good_ideas"}  # Good_Ideas: 3D word-on-scale concept renders (31 Dec)
# A gold photo must also show a gold object, not just a golden colour.
OBJECTS = {"jewelry", "jewellery", "ring", "rings", "necklace", "bracelet", "bracelets", "coin", "coins", "bar", "bars",
           "bullion", "bangle", "bangles", "chain", "earring", "earrings", "nugget", "ingot", "pendant", "wedding rings",
           "gold bar", "gold coins", "gold ring", "gold jewelry", "jewel", "jewels", "treasure", "goldsmith", "scale"}
# A14 29 Dec: the 29 Dec tally showed these tags on most usable photos of bangles, pendants and bars (fashion 4,635,
# decoration 2,929, celebration 943, interior 791 rejections across 36 phrases), so they no longer block on their own.
# People, faces, hands and models stay blocked by their own words, and every photo is still reviewed by eye.
BAD -= {"fashion", "decoration", "celebration", "interior"}
def ok_photo(text, q):
    tags = {x.strip().lower() for x in re.split(r"[,;]", text) if x.strip()}
    words = set(re.findall(r"[a-z]+", text.lower()))
    qw = set(re.findall(r"[a-z]+", q.lower()))
    # A14 29 Dec: a word the phrase asks for is never a reject ("sterling silver spoons" could never pass), and bars
    # and bullion are often tagged "currency" (still blocked for coins, where it means circulation coins).
    bad = BAD - qw - ({"currency"} if qw & {"bar", "bars", "bullion"} else set())
    if qw & {"spoon", "spoons", "cutlery", "tableware"}:  # silverware guides ask for table silver on purpose
        bad -= {"spoon", "spoons", "cutlery", "fork", "forks", "knife", "knives"}
    if tags & bad or words & bad: return False
    if "gold" not in q.lower():  # city photo: the city named first in the phrase must be in the tags (A14, 24 Dec)
        first = (re.findall(r"[a-z]+", q.lower()) or [""])[0]
        return first in words
    # A14 25 Dec: "gold coin" needs a coin. 28 Dec: "scale" never stands in for the coin or bar (a goldfish passed on its scales)
    want = {x.rstrip("s") for x in re.findall(r"[a-z]+", q.lower()) if x in OBJECTS and x != "scale"}
    have = {x.rstrip("s") for x in words}
    if want and not want & have: return False
    return "gold" in words and bool(tags & OBJECTS or words & OBJECTS)

# A14 25 Dec: Pixabay matches every word of a phrase, so long phrases ("gold bangles closeup") found nothing for 36 guides.
# Try the phrase, then shorter prefixes, then "gold <object>" from the phrase, then plain gold phrases on the same topic.
# Every candidate still passes ok_photo, and A14 reviews each photo after the run.
CACHE = {}
def search(q):
    if q in CACHE: return CACHE[q]
    time.sleep(0.7)  # Pixabay allows 100 requests a minute
    if SOURCE == "Pexels":
        res = json.loads(get("https://api.pexels.com/v1/search?" + urllib.parse.urlencode(
            {"query": q, "per_page": 40, "orientation": "landscape"})))
        cands = [{"id": p["id"], "page": p["url"], "img": p["src"]["large2x"], "alt": p.get("alt") or "", "tags": p.get("alt") or "",
                  "by": p["photographer"], "by_url": p["photographer_url"]} for p in res.get("photos", [])]
    else:
        # A14 28 Dec: 36 guides got "no photo" on 27 Dec because the first 200 hits of common phrases are used up
        # (119 photos in use, 174 rejects). Read up to 3 pages (Pixabay serves at most 500 hits a search).
        hits = []
        for page in (1, 2, 3):
            if page > 1: time.sleep(0.7)
            res = json.loads(get("https://pixabay.com/api/?" + urllib.parse.urlencode(
                {"key": PXB, "q": q, "image_type": "photo", "orientation": "horizontal", "safesearch": "true",
                 "min_width": 1200, "per_page": 200, "page": page})))
            hits += res.get("hits", [])
            if len(hits) >= min(int(res.get("totalHits", 0)), 500) or len(res.get("hits", [])) < 200: break
        cands = [{"id": p["id"], "page": p["pageURL"], "img": p.get("largeImageURL") or p["webformatURL"],
                  "alt": (q[:1].upper() + q[1:]) if q else "", "tags": p.get("tags", ""), "by": p["user"],
                  "by_url": f"https://pixabay.com/users/{p['user']}-{p['user_id']}/"} for p in hits]
    CACHE[q] = cands
    return cands

TOPIC = [("coin", ["gold coins", "gold coin"]), ("sovereign", ["gold coins", "gold coin"]), ("bar", ["gold bars", "gold bar", "gold bullion"]),
         ("bullion", ["gold bullion", "gold bars"]), ("earring", ["gold earrings", "gold earring"]), ("ring", ["gold ring", "gold rings"]), ("bangle", ["gold bangles", "gold bracelet"]),
         ("bracelet", ["gold bracelet", "gold bangles"]), ("necklace", ["gold necklace", "gold pendant"]),
         ("chain", ["gold chain", "gold necklace"])]
def fallbacks(q, kind):
    # A14 review 18 (25 Dec): the first version also fell back to plain "gold jewelry" and to the city word alone, and 16 of
    # 21 photos were off topic (guitar, log cabin, dancer, toy bear, cutlery). Now only shorter phrases that keep "gold" and
    # a gold object (or the city), then the two topic phrases. A guide with no photo is better than a wrong one.
    out = [q]
    w = q.split()
    low = q.lower()
    for n in range(len(w) - 1, 1, -1):
        sub = " ".join(w[:n]).lower()
        if "gold" not in low or ("gold" in sub and set(re.findall(r"[a-z]+", sub)) & OBJECTS):
            out.append(" ".join(w[:n]))
    for key, phrases in TOPIC:
        if key in low: out += phrases; break
    seen = []
    for x in out:
        if x and x not in seen: seen.append(x)
    return seen

done = 0
for slug, title, kind in guides:
    if done >= MAX: break
    if slug in images and (OUT / f"{slug}.webp").exists(): continue
    q0 = queries.get(slug) or queries["_kinds"].get(kind) or queries["_default"]
    im = None
    for attempt in range(4):  # A14 28 Dec: a cut-out or failed download now tries the next candidate
        pick = None; tally = []
        for q in fallbacks(q0, kind):
            try:
                cands = search(q)
            except Exception as e:
                print("search failed", slug, q, e); continue
            fresh = [p for p in cands if (SOURCE, p["id"]) not in used and p["by"].lower() not in BAD_USERS]
            pick = next((p for p in fresh
                         if ok_photo(p["tags"] + ", " + p["page"].rstrip("/").rsplit("/", 1)[-1].replace("-", " "), q)), None)
            hit = {}
            for p in fresh:  # which filter words cost the most candidates (A14 28 Dec: 36 guides found nothing among 500+ unused hits)
                t = p["tags"] + ", " + p["page"].rstrip("/").rsplit("/", 1)[-1].replace("-", " ")
                for w in (set(re.findall(r"[a-z]+", t.lower())) | {x.strip().lower() for x in t.split(",")}) & BAD:
                    hit[w] = hit.get(w, 0) + 1
            top = ",".join(f"{w}:{n}" for w, n in sorted(hit.items(), key=lambda x: -x[1])[:6])
            tally.append(f"{q!r} {len(cands)} hits {len(fresh)} unused [{top}]")
            if pick: break
        if not pick: break
        try:
            raw = get(pick["img"])
            im = Image.open(io.BytesIO(raw))
        except Exception as e:
            used.add((SOURCE, pick["id"])); print("download failed", slug, pick["id"], e); im = None; continue
        if im.mode in ("RGBA", "LA", "P") or "A" in im.getbands():  # cut-out clip art, not a photo
            used.add((SOURCE, pick["id"])); print("skip cut-out", slug, pick["id"]); im = None; continue
        break
    if not pick or im is None:
        print("no photo", slug, q0, "|", "; ".join(tally)); continue
    if q != q0: print("fallback", slug, repr(q0), "->", repr(q))
    im = im.convert("RGB")
    w, h = im.size; tw = 1200; th = 675
    s = max(tw / w, th / h); im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
    w, h = im.size; l = (w - tw) // 2; t = (h - th) // 2
    im = im.crop((l, t, l + tw, t + th))
    for src in (im, im.filter(ImageFilter.GaussianBlur(0.6)), im.filter(ImageFilter.GaussianBlur(1.0))):
        # keep originals under 100 KB (A23 budget); fine textures (embossed metal, glitter) get a light blur first (A14, 26 Dec)
        for qv in (78, 70, 62, 55, 48, 42):
            src.save(OUT / f"{slug}.webp", "WEBP", quality=qv, method=6)
            if (OUT / f"{slug}.webp").stat().st_size <= 100_000: break
        if (OUT / f"{slug}.webp").stat().st_size <= 100_000: break
    alt = pick["alt"].strip() or f"Photo for the guide: {title}"
    images[slug] = {"file": f"/img/guides/{slug}.webp", "alt": alt[:160], "query": q, "source": SOURCE,
                    "photo_id": pick["id"], "source_url": pick["page"], "photographer": pick["by"],
                    "photographer_url": pick["by_url"]}
    used.add((SOURCE, pick["id"])); done += 1
    print("ok", slug, pick["id"])

(DATA / "article_images.json").write_text(json.dumps(images, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
print(f"added {done}, total {len(images)}")
