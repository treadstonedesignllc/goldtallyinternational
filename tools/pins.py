"""Pinterest growth engine for Gold Tally International (CEO, 12 Dec 2026).

Every page worth a visit (guides, price pages, tools) becomes tall 1000 x 1500 pins that link back to the page.
Each page has three designs, so the account keeps posting fresh pins for weeks without repeating an image.
Runs in GitHub Actions (.github/workflows/pins.yml) with the secret POSTIZ_API_KEY; agents never see it.

Usage:
  python3 tools/pins.py preview N              render N sample pins to /tmp/pins (no posting)
  python3 tools/pins.py schedule [COUNT]       schedule COUNT fresh pins for the next day (default 10)

Needs build/data/pinterest_boards.json: {"board key": "Pinterest board id", ...} (filled by the CEO once boards exist).
Ledger: ops/data/pinned.json (url|design -> when), so no pin is ever posted twice.
"""
import json, os, random, re, sys, time, html
from datetime import datetime, timedelta, timezone
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.goldtallyinternational.com"
DIST = ROOT / "dist" / "site"
STATIC = ROOT / "src" / "static"
FONTS = ROOT / "tools" / "fonts"
LEDGER = ROOT / "ops" / "data" / "pinned.json"
BOARDS = ROOT / "build" / "data" / "pinterest_boards.json"
DHAKA = timezone(timedelta(hours=6))
W, H = 1000, 1500
NAVY, NAVY2, GOLD, GOLD2, CREAM = (14, 26, 52), (8, 15, 33), (232, 186, 74), (255, 226, 150), (247, 242, 230)
# Pin times in Dhaka: spread so pins reach Asia, the Gulf, Europe and the Americas.
MIN_GAP_DAYS = 14   # days before the same page may be pinned again, in a new design
TIMES = ["07:30", "09:30", "11:30", "13:30", "15:30", "17:30", "19:30", "21:30", "23:30", "01:30"]


def F(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


# ---------- catalogue of pages ----------
def meta(path):
    t = path.read_text(errors="ignore")
    g = lambda p: (m.group(1) if (m := re.search(p, t, re.S)) else "")
    h1 = re.sub(r"<[^>]+>", "", g(r"<h1[^>]*>(.*?)</h1>")).strip()
    return {"title": html.unescape(h1 or g(r"<title>(.*?)</title>")),
            "desc": html.unescape(g(r'<meta name="description" content="(.*?)"'))}


def board_for(url, title):
    u, t = url.lower(), title.lower()
    if "/gold-price/" in u or "/guides/gold-rate-in-" in u:   # city rate guides are price pins (A42, 12 Dec)
        return "gold-price-today"
    if "/tools/" in u:
        return "gold-calculators"
    if "zakat" in u:
        return "zakat-on-gold"
    if any(k in u for k in ("sell", "scrap", "inherited", "value")):
        return "selling-gold"
    # Bars, coins and owning physical bullion get their own board (CEO decision 45, mapped by A42 13 Dec).
    if any(k in u for k in ("gold-bar", "gold-coin", "coins-and-bars", "physical-gold", "store-gold", "insure-gold", "silver-vs-gold", "bullion", "krugerrand")):
        return "gold-coins-and-bars"
    if any(k in u for k in ("karat", "916", "hallmark", "real", "fake", "plated", "white-gold", "18k", "14k", "10k", "21k", "22k", "jewellery", "chain", "magnet", "assay", "clean", "skin")):   # "skin": skin-green guide (A42, 16 Dec)
        return "gold-jewellery-guide"
    if any(k in u for k in ("invest", "etf", "ira", "bond", "savings", "diversify", "inflation", "spot", "premium", "moves", "track", "alert", "fed")):
        return "gold-basics"
    if any(k in u for k in ("facts", "history", "units", "tola", "troy", "ounce", "reserve-bank")):   # central bank stories (A42, 16 Dec)
        return "gold-facts"
    return "gold-buying-guide"


def catalogue():
    imgs = json.loads((ROOT / "build" / "data" / "article_images.json").read_text())
    pages = []
    for slug, im in imgs.items():
        f = DIST / "guides" / slug / "index.html"
        if f.exists() and (STATIC / im["file"].lstrip("/")).exists():
            m = meta(f)
            pages.append({"url": f"{SITE}/guides/{slug}/", "kind": "guide", "photo": str(STATIC / im["file"].lstrip("/")), **m})
    pool = [p["photo"] for p in pages]
    # Price and tool pins borrow a photo: use only bullion, bar and coin photos so the image matches the page (A42, 12 Dec).
    gold = [p["photo"] for p in pages if any(k in p["url"] for k in ("bar", "coin", "bullion", "price", "ounce", "gram", "kilo", "sovereign", "krugerrand")) and "bond" not in p["url"]]   # bond photo shows a "STARTUP" sign (A42, 18 Dec)
    pool = gold if len(gold) >= 8 else pool
    for d in sorted((DIST / "gold-price").glob("*/index.html")) + sorted((DIST / "tools").glob("*/index.html")):
        rel = d.parent.relative_to(DIST).as_posix()
        if rel.endswith("widget"):
            continue
        m = meta(d)
        if m["title"]:
            rnd = random.Random(rel)
            pages.append({"url": f"{SITE}/{rel}/", "kind": "tool" if rel.startswith("tools") else "price",
                          "photo": rnd.choice(pool) if pool else None, **m})
    for p in pages:
        p["board"] = board_for(p["url"], p["title"])
    return pages


# ---------- designs ----------
def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_title(draw, text, width, max_lines, start=96, low=54, font="InterDisplay-ExtraBold.otf"):
    s = start
    while s >= low:
        f = F(font, s); lines = wrap(draw, text, f, width)
        if len(lines) <= max_lines:
            return f, lines
        s -= 4
    f = F(font, low); return f, wrap(draw, text, f, width)[:max_lines]


def cover(path, w, h):
    im = Image.open(path).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


def gradient(w, h, top, bottom):
    g = Image.new("RGB", (w, h)); d = ImageDraw.Draw(g)
    for y in range(h):
        k = y / max(1, h - 1); d.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bottom)))
    return g


def brand(d, y, dark=True):
    logo = Image.open(STATIC / "icon-192.png").convert("RGBA").resize((64, 64))
    return logo


def footer(img, y):
    d = ImageDraw.Draw(img)
    logo = Image.open(STATIC / "icon-192.png").convert("RGBA").resize((60, 60))
    img.paste(logo, (64, y), logo)
    d.text((140, y + 6), "GOLD TALLY INTERNATIONAL", font=F("Inter-Bold.otf", 26), fill=GOLD2)
    d.text((140, y + 36), "goldtallyinternational.com", font=F("Inter-Medium.otf", 22), fill=(200, 206, 222))


def label(page):
    return {"guide": "FREE GUIDE", "price": "LIVE PRICE", "tool": "FREE CALCULATOR"}[page["kind"]]


def subtitle(page):
    """A short line from the description that does not repeat the title; whole words, no cut-off clause."""
    desc = page["desc"].strip()
    t = page["title"].lower().split(":")[0]
    if desc.lower().startswith(t[:25]):
        desc = desc.split(":", 1)[1].strip() if ":" in desc[:len(t) + 5] else ""
    desc = desc.split(". ")[0].rstrip(".")
    if len(desc) > 110:
        cut = desc[:110].rsplit(",", 1)[0] if "," in desc[:110] else desc[:110].rsplit(" ", 1)[0]
        desc = cut
    return (desc[:1].upper() + desc[1:] + ".") if len(desc) > 25 else ""


def design_a(page):
    """Photo on top, navy panel with gold title below."""
    img = Image.new("RGB", (W, H), NAVY)
    if page["photo"]:
        img.paste(cover(page["photo"], W, 760), (0, 0))
    panel = gradient(W, H - 720, NAVY, NAVY2); img.paste(panel, (0, 720))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([64, 680, 64 + 26 + d.textlength(label(page), font=F("Inter-Bold.otf", 26)) + 26, 740], radius=30, fill=GOLD)
    d.text((90, 690), label(page), font=F("Inter-Bold.otf", 26), fill=NAVY)
    f, lines = fit_title(d, pin_title(page), W - 128, 4)
    y = 790
    for ln in lines:
        d.text((64, y), ln, font=f, fill=GOLD2); y += int(f.size * 1.12)
    sub = subtitle(page)
    if sub:
        for ln in wrap(d, sub, F("Inter-Medium.otf", 32), W - 128)[:3]:
            y += 6; d.text((64, y + 14), ln, font=F("Inter-Medium.otf", 32), fill=(214, 220, 234)); y += 42
    footer(img, H - 120)
    return img


def design_b(page):
    """Full photo with a dark fade and a big centred title."""
    img = cover(page["photo"], W, H) if page["photo"] else gradient(W, H, NAVY, NAVY2)
    shade = Image.new("L", (W, H)); sd = ImageDraw.Draw(shade)
    for y in range(H):
        sd.line([(0, y), (W, y)], fill=int(70 + 160 * (y / H) ** 1.2))
    img = Image.composite(Image.new("RGB", (W, H), NAVY2), img, shade)
    d = ImageDraw.Draw(img)
    f, lines = fit_title(d, pin_title(page), W - 140, 5, start=100)
    lh = int(f.size * 1.12); y = H - 330 - lh * len(lines)
    d.text((70, y - 70), label(page), font=F("Inter-Bold.otf", 30), fill=GOLD)
    for ln in lines:
        d.text((70, y), ln, font=f, fill=CREAM); y += lh
    d.rounded_rectangle([70, y + 30, 70 + 380, y + 100], radius=35, fill=GOLD)
    d.text((100, y + 47), "Read the guide  →" if page["kind"] == "guide" else "Open it free  →", font=F("Inter-Bold.otf", 30), fill=NAVY)
    footer(img, H - 120)
    return img


def design_c(page):
    """Bold text pin on deep navy with gold frame and a photo inset."""
    img = gradient(W, H, (18, 32, 64), NAVY2); d = ImageDraw.Draw(img)
    d.rectangle([28, 28, W - 28, H - 28], outline=GOLD, width=4)
    d.text((70, 90), label(page), font=F("Inter-Bold.otf", 30), fill=GOLD)
    f, lines = fit_title(d, pin_title(page), W - 140, 5, start=104)
    y = 150
    for ln in lines:
        d.text((70, y), ln, font=f, fill=CREAM); y += int(f.size * 1.12)
    if page["photo"]:
        top = y + 50; ph_h = (H - 190) - top
        ph = cover(page["photo"], W - 140, ph_h)
        m = Image.new("L", ph.size); ImageDraw.Draw(m).rounded_rectangle([0, 0, ph.width - 1, ph.height - 1], radius=28, fill=255)
        img.paste(ph, (70, top), m)
    footer(img, H - 130)
    return img


DESIGNS = {"a": design_a, "b": design_b, "c": design_c}


# Pinterest is a search engine: the pin title and the first words of the description should be the words people type.
# Price pages named after a currency code are renamed with the country and currency (A42, 12 Dec 2026).
CODE_TITLES = {
    "Gold price today in GBP": "Gold price today in the UK: per gram and ounce in pounds",
    "Gold price today in EUR": "Gold price today in euros: per gram and ounce",
    "Gold price today in NZD": "Gold price today in New Zealand: per gram in NZ dollars",
    # Titles that name the page, not what people search for (A42, 14 Dec 2026); each claim is in the page's own description.
    "Gold Facts and Figures: Units, Karats, Density, Formulas": "Gold facts: troy ounce and tola in grams, karats, density, melting point",
    "Dubai vs home gold price": "Dubai gold price vs India, Pakistan, UK and US in your currency",
    # Jewellery questions people search (A42, 15 Dec 2026): the white gold reel was our best Instagram reel; each claim is in the page's own description.
    "White Gold vs Yellow Gold: Which Is Worth More?": "White gold vs yellow gold: which is worth more, rhodium plating and care",
    "Gold plated vs gold filled vs vermeil": "Gold plated vs gold filled vs vermeil: how long each lasts and what it is worth",
}
BOARD_LINES = {
    "gold-price-today": "Live gold price per gram, tola and ounce in your own currency, updated through the day.",
    "gold-buying-guide": "Gold buying guide: what to check, what it costs and what to ask, for readers in every country.",
    "gold-coins-and-bars": "Gold coins and bars: how to buy, check, store and insure physical gold.",
    "gold-jewellery-guide": "Gold jewellery guide: karats, hallmarks and how to tell real gold.",
    "selling-gold": "Selling gold: how buyers work out what your gold is worth.",
    "zakat-on-gold": "Zakat on gold explained: nisab, the 2.5% and how to work it out.",
    "gold-basics": "Gold basics: how the gold market works, explained simply.",
    "gold-facts": "Gold facts and figures: units, purity and history, with sources.",
    "gold-calculators": "Free online gold calculator, no sign-up.",
}


def pin_title(page):
    t = page["title"].strip()
    if t in CODE_TITLES:
        return CODE_TITLES[t]
    # "Gold price in Sweden today" says less than the page holds; add the karats the description confirms.
    if page["kind"] == "price" and len(t) < 34 and "24K, 22K and 18K gold price per gram" in page["desc"]:
        return t + ": 24K, 22K and 18K per gram"
    return t[:100]


def pin_text(page):
    title = pin_title(page)[:100]
    desc = page["desc"].strip()
    extra = BOARD_LINES.get(page["board"], "")   # "Free, clear and sourced." dropped (A42, 17 Dec): same words on every guide pin, no search value
    return title, f"{desc} {extra}".strip()[:490]


# ---------- schedule ----------
def schedule(count):
    import requests
    key = os.environ.get("POSTIZ_API_KEY", "").strip()
    if not key:
        print("POSTIZ_API_KEY is not set; nothing to do."); return
    boards = json.loads(BOARDS.read_text()) if BOARDS.exists() else {}
    if not boards:
        print("No Pinterest boards recorded yet; nothing to do."); return
    api = "https://api.postiz.com/public/v1"; h = {"Authorization": key}
    items = requests.get(api + "/integrations", headers=h, timeout=60).json()
    pin = next((i for i in items if (i.get("identifier") or i.get("providerIdentifier") or "").lower() == "pinterest" and not i.get("disabled")), None)
    if not pin:
        print("Pinterest is not connected in Postiz; nothing to do."); return
    ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {}
    pages = catalogue()
    # Never-pinned pages first, then the design used least; guides and price pages before tools.
    # No page is pinned again within MIN_GAP_DAYS of its last pin (A42, 17 Dec 2026): small boards (zakat 4 pages,
    # facts 6, calculators 8) were repinning the same link every few days, a repetitive-link pattern Pinterest treats as spam.
    # A board with nothing due is skipped and its slot goes to the next board.
    day = datetime.now(DHAKA).date() + timedelta(days=1)
    last_pin = {}
    for key_, v in ledger.items():
        u = key_.split("|")[0]
        try:
            d_ = datetime.strptime(v.get("when_dhaka", "")[:10], "%Y-%m-%d").date()
        except ValueError:
            continue
        last_pin[u] = max(last_pin.get(u, d_), d_)
    demand = {}
    try:   # Search Console impressions per page, last 28 days
        for r in json.loads((ROOT / "ops" / "data" / "gsc" / "latest.json").read_text()).get("top_pages_28d", []):
            demand[r["page"].split("?")[0]] = r.get("impressions", 0)
    except (OSError, ValueError):
        pass
    cands = []
    for p in pages:
        if p["board"] not in boards:
            continue
        if p["url"] in last_pin and (day - last_pin[p["url"]]).days < MIN_GAP_DAYS:
            continue
        for k in DESIGNS:
            key_ = f"{p['url']}|{k}"
            if key_ in ledger:
                continue
            used = sum(1 for x in ledger if x.startswith(p["url"] + "|"))
            # Inside a board, pages Google already shows most go first (A42, 18 Dec 2026, E16): their words are proven searches.
            cands.append((used, -demand.get(p["url"], 0), {"price": 0, "guide": 1, "tool": 2}[p["kind"]], random.random(), key_, k, p))
    cands.sort(key=lambda c: c[:4])
    cands = [(c[0], c[2], c[3], c[4], c[5], c[6]) for c in cands]
    # Rotate through the boards so every day mixes prices, guides, jewellery, selling, zakat, basics, facts and tools.
    # Evergreen how-to boards lead (A42, 12 Dec): with 10 pins a day they get the two extra slots, since how-to pins keep earning clicks for months.
    by_board = {}
    for c in cands:
        by_board.setdefault(c[5]["board"], []).append(c)
    order = sorted(by_board, key=lambda b: ["gold-buying-guide", "gold-coins-and-bars", "gold-jewellery-guide", "gold-price-today", "selling-gold",
                                            "gold-calculators", "gold-basics", "zakat-on-gold", "gold-facts"].index(b) if b in boards else 99)
    # At 5 pins a day (CEO decision 70) the fixed order gave the same 5 boards every day and calculators, basics, zakat and
    # facts none. Start the rotation where yesterday's stopped, so every board gets pins every two days (A42, 18 Dec 2026, E16).
    if order:
        off = (day.toordinal() * count) % len(order)
        order = order[off:] + order[:off]
    picked, seen = [], set()
    while len(picked) < count and any(by_board.values()):
        for b in order:
            while by_board[b] and by_board[b][0][5]["url"] in seen:
                by_board[b].pop(0)
            if by_board[b] and len(picked) < count:
                c = by_board[b].pop(0); picked.append(c); seen.add(c[5]["url"])
    out = Path("/tmp/pins"); out.mkdir(exist_ok=True)
    for i, (_, _, _, key_, k, p) in enumerate(picked):
        if os.environ.get("PIN_START") == "now":   # first launch: start in 15 minutes, one pin an hour
            when = datetime.now(DHAKA).replace(second=0, microsecond=0) + timedelta(minutes=15 + 60 * i)
        else:
            # Spread the day's pins over the whole day (5 a day: 07:30, 11:30, 15:30, 19:30, 23:30 Dhaka) so they reach Asian,
            # European and American evenings, not only 07:30 to 15:30 Dhaka (A42, 18 Dec 2026, E16).
            slot = (i * len(TIMES)) // count if count <= len(TIMES) else i
            hh, mm = map(int, TIMES[slot % len(TIMES)].split(":"))
            when = datetime(day.year, day.month, day.day, hh, mm, tzinfo=DHAKA) + (timedelta(days=1) if hh < 6 else timedelta())
        f = out / f"pin-{i}.jpg"; DESIGNS[k](p).save(f, quality=90)
        with open(f, "rb") as fh:
            media = requests.post(api + "/upload", headers=h, files={"file": (f.name, fh, "image/jpeg")}, timeout=300).json()
        title, desc = pin_text(p)
        # Campaign = board and content = design, so visits can be compared per board and per design (A42, 13 Dec).
        link = p["url"] + f"?utm_source=pinterest&utm_medium=social&utm_campaign=pins-{p['board']}&utm_content=design-{k}"
        body = {"type": "schedule", "date": when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
                "shortLink": False, "tags": [],
                "posts": [{"integration": {"id": pin["id"]}, "value": [{"content": desc, "image": [{"id": media["id"], "path": media["path"]}]}],
                           "settings": {"__type": "pinterest", "board": boards[p["board"]], "title": title, "link": link, "dominant_color": "#0E1A34"}}]}
        r = requests.post(api + "/posts", headers=h, json=body, timeout=120)
        if r.status_code >= 300:
            print("failed", p["url"], r.status_code, r.text[:300]); continue
        ledger[key_] = {"when_dhaka": when.strftime("%Y-%m-%d %H:%M"), "board": p["board"], "title": title}
        try:   # Postiz post id, so tools/social_stats.py can read impressions, saves and outbound clicks per pin (A42, 19 Dec)
            ledger[key_]["postiz"] = r.json()
        except ValueError:
            pass
        LEDGER.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n")
        print("pinned", when.strftime("%m-%d %H:%M"), p["board"], k, title)
        time.sleep(2)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode == "preview":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
        pages = catalogue(); print(len(pages), "pages;", {b: sum(1 for p in pages if p["board"] == b) for b in sorted({p["board"] for p in pages})})
        out = Path("/tmp/pins"); out.mkdir(exist_ok=True)
        rnd = random.Random(3); pick = rnd.sample(pages, n)
        for i, p in enumerate(pick):
            k = "abc"[i % 3]; DESIGNS[k](p).save(out / f"prev-{i}-{k}.jpg", quality=90); print(k, p["kind"], p["title"])
    else:
        schedule(int(sys.argv[2]) if len(sys.argv) > 2 else 10)
