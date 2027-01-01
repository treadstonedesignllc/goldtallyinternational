"""Page registry and shared constants."""
from datetime import date
import art

DOMAIN = "https://www.goldtallyinternational.com"
TODAY = date.today().isoformat()
BRAND = "Gold Tally International"
COMPANY = "Treadstone Design LLC"
COMPANY_URL = "https://treadstonedesignfz-llc.com"
EMAIL = "hello@goldtallyinternational.com"
AUTHOR = "Gold Tally International Editorial Team"

# Brand entity (A35). One @id for the organisation on every page, so search engines and answer engines
# join every page to one entity. Always the full name: "Gold Tally" alone collides with an unrelated
# gold-backed money app (Tally / TallyMoney) in search results.
ORG_ID = DOMAIN + "/#org"
SITE_ID = DOMAIN + "/#website"
LOGO = DOMAIN + "/assets/img/logo-512.png"
ORG_DESC = ("Free gold tools and guides: My Gold Vault values your gold piece by piece in local units and 15 languages, "
            "the Gold Market Signal reads market conditions four times a day, plus live gold prices in 36 currencies.")
# Official profiles only, added once the owner has created them (LinkedIn, Crunchbase, Wikidata, social accounts).
# Drafts for the owner are in ops/outbox/listings/. Never list a profile the company does not control.
# A35 13 Dec 2026: the three channels the company runs (CEO_LOG decisions 36 and 37; Postiz channels in ops/data/social/latest.json).
SAME_AS = ["https://www.instagram.com/goldtallyinternational/",
           "https://www.youtube.com/@goldtallyinternational",
           "https://www.pinterest.com/goldtallyinternational/",
           "https://www.tiktok.com/@goldtallyinternational",
           "https://www.crunchbase.com/organization/gold-tally-international"]
SOCIAL = [("Instagram", SAME_AS[0]), ("YouTube", SAME_AS[1]), ("TikTok", SAME_AS[3]), ("Pinterest", SAME_AS[2])]
ORG_REF = {"@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": DOMAIN + "/",
           "logo": {"@type": "ImageObject", "url": LOGO}}


def org_node():
    """Full Organization node, for the home and About pages."""
    n = {"@context": "https://schema.org", "@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": DOMAIN + "/",
         "logo": {"@type": "ImageObject", "url": LOGO, "width": 512, "height": 512}, "description": ORG_DESC,
         "email": EMAIL, "foundingDate": "2026-12-06",
         "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": EMAIL, "url": DOMAIN + "/contact/"},
         "address": {"@type": "PostalAddress", "addressLocality": "Dubai", "addressCountry": "AE"},
         "knowsAbout": ["Gold price", "Gold karat and purity", "Tola", "Vori", "Gold jewellery pricing", "Zakat on gold", "Gold market analysis", "Gold bullion"],
         "parentOrganization": {"@type": "Organization", "name": COMPANY, "url": COMPANY_URL}}
    if SAME_AS:
        n["sameAs"] = SAME_AS
    return n

PAGES = []  # filled by content modules


# CEO decision 115 (31 Dec 2026, owner: "do everything"): template price pages for markets where we have no clicks, no local
# angle and positions past 40 are kept for visitors but taken out of Google's index, so the site is judged on its useful
# pages. Core markets (South Asia, Gulf, Southeast Asia, Africa, the karat pages) stay indexed. Review 31 Jan.
NOINDEX_WEAK = {
    # Tier 1 gold pages (GBP, EUR, CAD, NZD) restored to the index the same day by CEO decision 117 (owner: target tier 1).
    "/gold-price/zar/", "/gold-price/sek/", "/gold-price/dkk/", "/gold-price/chf/", "/gold-price/cny/",
    "/silver-price/usd/", "/silver-price/gbp/", "/silver-price/aed/", "/silver-price/inr/",
    "/silver-price/pkr/", "/silver-price/sgd/", "/silver-price/eur/",
}


# Visible dateline for Bangla and Hindi guides (A34, structured data audit, 1 Jan 2027). Their Article schema
# carries datePublished and dateModified, but the page showed neither date, while every English guide has a
# "Published ... Updated ..." byline. Google reads the visible date alongside the schema date, so the two should
# agree. Inserted after the hero lede, from the same schema dates; pages that already have a byline are left alone.
_DL_MONTHS = {
    "bn": ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"],
    "hi": ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"],
}
_DL_WORDS = {"bn": ("প্রকাশ", "হালনাগাদ"), "hi": ("प्रकाशित", "अपडेट")}


def _local_dateline(body, schema, lang):
    import re
    if lang not in _DL_WORDS or 'class="byline"' in body:
        return body
    art_ld = next((s for s in (schema or []) if isinstance(s, dict) and s.get("@type") in ("Article", "NewsArticle")
                   and s.get("datePublished")), None)
    m = re.search(r'<p class="lede">.*?</p>', body, re.S)
    if not art_ld or not m:
        return body

    def human(iso):
        d = date.fromisoformat(iso[:10])
        s = f"{d.day} {_DL_MONTHS[lang][d.month - 1]} {d.year}"
        if lang == "bn":
            from locales import bn_digits
            s = f"{bn_digits(d.day)} {_DL_MONTHS[lang][d.month - 1]} {bn_digits(d.year)}"
        return f'<time datetime="{iso[:10]}">{s}</time>'
    pub, mod = art_ld["datePublished"], art_ld.get("dateModified") or art_ld["datePublished"]
    w_pub, w_mod = _DL_WORDS[lang]
    line = f'<div class="byline"><span><b>Gold Tally International</b></span><span>{w_pub} {human(pub)}</span>'
    if mod[:10] != pub[:10]:
        line += f'<span>{w_mod} {human(mod)}</span>'
    line += '</div>'
    return body[:m.end()] + "\n" + line + body[m.end():]


def page(path, title, desc, body, schema=None, crumbs=None, nav=None, og_type="website", noindex=False, priority="0.7", lang="en", alt_of=None):
    """lang and alt_of (A12): a language version of the English page at alt_of. See build/locales.py."""
    body = _local_dateline(body, schema, lang)
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, schema=schema or [], crumbs=crumbs, nav=nav,
                      og_type=og_type, noindex=noindex or path in NOINDEX_WEAK, priority=priority, lang=lang))
    if alt_of:
        import locales
        locales.register(alt_of, lang, path)



NAV = [("/gold-price/", "Live prices", "price"), ("/tools/", "Tools", "tools"), ("/guides/", "Guides", "guides"),
       ("/methodology/", "Methodology", "method"), ("/about/", "About", "about")]

TOOLS = [
    ("/my-gold/", "My Gold Vault", "Add your gold in vori, tola or grams and see every piece and your total valued live.", "save"),
    ("/gold-market-signal/", "Gold Market Signal", "Live reading of trend, rates, central banks and news, scored bearish to bullish.", "price"),
    ("/gold-price/", "Live Gold Price", "Spot per ounce, gram, kilo and tola in 36 currencies, by karat, with history.", "price"),
    ("/tools/gold-value-calculator/", "Gold Value Calculator", "Karat and weight in, melt value out, plus what buyers usually pay.", "value"),
    ("/tools/scrap-gold-calculator/", "Scrap Gold Calculator", "A mixed lot of 9K to 22K in dwt, grams or ounces, valued in USD, GBP, CAD and AUD.", "value"),
    ("/tools/gold-coin-melt-value/", "Gold Coin Melt Value", "The gold in an Eagle, Buffalo, Maple Leaf, Britannia, Sovereign, Krugerrand or Kangaroo, valued live.", "value"),
    ("/tools/gold-unit-converter/", "Unit Converter", "Grams, troy ounces, tola, pennyweight, kilos and tael.", "convert"),
    ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator", "Gold value, making charge and tax: the real bill.", "jewel"),
    ("/tools/zakat-on-gold-calculator/", "Zakat Calculator", "Gold or silver nisab, 2.5% due, every step of the working shown.", "zakat"),
    ("/tools/karat-purity-converter/", "Karat and Purity", "Karat to percentage to hallmark to value, in both directions.", "karat"),
    ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home", "Dubai against your country, spot figures kept apart from retail.", "compare"),
    ("/tools/gold-price-on-a-date/", "Gold Price on a Date", "The daily closing price on any past day, per gram, ounce and tola, by karat.", "date"),
    ("/tools/gold-savings-planner/", "Gold Savings Planner", "The monthly saving to own a set amount of gold by a date.", "save"),
    ("/tools/gold-price-widget/", "Free Gold Price Widget", "Live gold prices by karat for your own website, in any currency and unit.", "price"),
]


def tool_grid(link, exclude=None):
    cards = []
    for href, name, desc, ic in TOOLS:
        if href == exclude:
            continue
        cards.append(f'<a class="tcard" href="{link(href)}"><span class="ic">{art.icon(ic)}</span><h3>{name}</h3><p>{desc}</p><span class="go arrow">Open tool </span></a>')
    return '<div class="tgrid">' + "".join(cards) + "</div>"




CURRENCIES = [('USD', 'US dollar', 'United States'), ('EUR', 'Euro', 'Eurozone'), ('GBP', 'British pound', 'United Kingdom'), ('AED', 'UAE dirham', 'United Arab Emirates'), ('SAR', 'Saudi riyal', 'Saudi Arabia'), ('QAR', 'Qatari riyal', 'Qatar'), ('KWD', 'Kuwaiti dinar', 'Kuwait'), ('BHD', 'Bahraini dinar', 'Bahrain'), ('OMR', 'Omani rial', 'Oman'), ('INR', 'Indian rupee', 'India'), ('PKR', 'Pakistani rupee', 'Pakistan'), ('BDT', 'Bangladeshi taka', 'Bangladesh'), ('LKR', 'Sri Lankan rupee', 'Sri Lanka'), ('NPR', 'Nepalese rupee', 'Nepal'), ('CAD', 'Canadian dollar', 'Canada'), ('AUD', 'Australian dollar', 'Australia'), ('NZD', 'New Zealand dollar', 'New Zealand'), ('SGD', 'Singapore dollar', 'Singapore'), ('MYR', 'Malaysian ringgit', 'Malaysia'), ('HKD', 'Hong Kong dollar', 'Hong Kong'), ('CNY', 'Chinese yuan', 'China'), ('JPY', 'Japanese yen', 'Japan'), ('CHF', 'Swiss franc', 'Switzerland'), ('ZAR', 'South African rand', 'South Africa'), ('TRY', 'Turkish lira', 'Türkiye'), ('EGP', 'Egyptian pound', 'Egypt'), ('NGN', 'Nigerian naira', 'Nigeria'), ('KES', 'Kenyan shilling', 'Kenya'), ('PHP', 'Philippine peso', 'Philippines'), ('IDR', 'Indonesian rupiah', 'Indonesia'), ('THB', 'Thai baht', 'Thailand'), ('SEK', 'Swedish krona', 'Sweden'), ('NOK', 'Norwegian krone', 'Norway'), ('DKK', 'Danish krone', 'Denmark'), ('MXN', 'Mexican peso', 'Mexico'), ('BRL', 'Brazilian real', 'Brazil')]


# Reference price for HTML without JavaScript (A34, rendering audit). Crawlers that do not run scripts
# (Bing often, answer engines almost always) saw only "…" on every price page. The latest sourced spot
# price from the Gold Market Signal brief is written into the HTML with its own dated sentence; the
# live feed replaces it as soon as scripts run. No exchange rates exist at build time, so only US
# dollar figures are prefilled; nothing is converted with example rates. Omitted if the brief is
# older than REF_MAX_HOURS or its price_note has no "$X an ounce" figure.
REF_MAX_HOURS = 72
OZT_G, TOLA_G = 31.1034768, 11.6638
PURITY = {24: 1.0, 22: 0.9167, 21: 0.875, 18: 0.75, 14: 0.585, 10: 0.417, 9: 0.375}  # same as src/assets/js/calc.js


def _ref_price():
    import json, os, re
    from datetime import datetime, timezone
    try:
        with open(os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "market-brief.json"), encoding="utf-8") as f:
            b = json.load(f)
        note = (b.get("price_note") or "").strip()
        # [^$] not [^$.] (A29, 14 Dec): "Spot gold fell 1.2% to $3,686.99 an ounce" has a dot before the $, and the old
        # pattern dropped the reference price on every page for that brief.
        m = re.search(r"[Ss]pot gold\b[^$]{0,40}\$([0-9][0-9,]*(?:\.[0-9]+)?) an ounce", note)
        upd = datetime.fromisoformat(b["updated"].replace("Z", "+00:00"))
        age = (datetime.now(timezone.utc) - upd).total_seconds() / 3600
        oz = float(m.group(1).replace(",", "")) if m else 0
        if not (500 < oz < 50000) or age > REF_MAX_HOURS:
            return None
        return {"oz": oz, "note": note, "updated": upd}
    except Exception:
        return None


REF = _ref_price()


def _ref_fx():
    """Optional dated exchange-rate snapshot, src/static/data/fx-ref.json:
    {"updated": "<ISO UTC>", "source": "ExchangeRate-API", "source_url": "https://open.er-api.com/v6/latest/USD",
     "rates": {"EUR": 0.86, ...}} (units of currency per 1 US dollar). Used only if under REF_MAX_HOURS old."""
    import json, os
    from datetime import datetime, timezone
    try:
        with open(os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "fx-ref.json"), encoding="utf-8") as f:
            d = json.load(f)
        upd = datetime.fromisoformat(d["updated"].replace("Z", "+00:00"))
        if (datetime.now(timezone.utc) - upd).total_seconds() / 3600 > REF_MAX_HOURS:
            return None
        rates = {k: float(v) for k, v in d["rates"].items() if float(v) > 0}
        rates["USD"] = 1.0
        return {"rates": rates, "updated": upd}
    except Exception:
        return None


REF_FX = _ref_fx() if REF else None


def _closes():
    """Optional recent daily closes, src/static/data/gold-closes.json (tools/gold_closes.py, A29):
    {"updated": "<ISO UTC>", "source": "xaus.com", "points": [{"d": "YYYY-MM-DD", "c": <USD per oz>}, ...]}.
    Used only if under REF_MAX_HOURS old and holding at least 12 closes; otherwise None (the table then fills in the browser)."""
    import json, os
    from datetime import datetime, timezone
    try:
        with open(os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "gold-closes.json"), encoding="utf-8") as f:
            d = json.load(f)
        upd = datetime.fromisoformat(d["updated"].replace("Z", "+00:00"))
        if (datetime.now(timezone.utc) - upd).total_seconds() / 3600 > REF_MAX_HOURS:
            return None
        pts = [(datetime.strptime(p["d"], "%Y-%m-%d"), float(p["c"])) for p in d["points"] if float(p["c"]) > 0]
        return {"points": pts, "updated": upd, "history_from": str(d.get("history_from") or "")} if len(pts) >= 12 else None
    except Exception:
        return None


CLOSES = _closes()


def ref_has(cur):
    return bool(REF) and (cur in (None, "USD") or bool(REF_FX and cur in REF_FX["rates"]))


def money_ref(v, cur="USD", dp=2):
    """Reference figure in a currency, as plain text with the ISO code (the live script uses symbols)."""
    v = v * (REF_FX["rates"][cur] if cur not in (None, "USD") else 1)
    return f"${v:,.{dp}f}" if cur in (None, "USD") else f"{cur} {v:,.{dp}f}"


def usd(v, dp=2):
    return f"${v:,.{dp}f}"


def ref_karat_g(k):
    return REF["oz"] / OZT_G * PURITY[k]


# Stamp words on the local-language boards (A29, 27 Dec, task 202612231000; wording by A12, 20261224T0734).
STAMP_I18N = {
    "bn": ("সর্বশেষ জানানো দাম", "লাইভ দাম আপনার ব্রাউজারে লোড হয়।"),
    "hi": ("अंतिम दर्ज भाव", "लाइव भाव आपके ब्राउज़र में लोड होते हैं।"),
    "ur": ("آخری رپورٹ شدہ قیمت", "تازہ قیمتیں آپ کے براؤزر میں لوڈ ہوتی ہیں۔"),
    "ar": ("آخر سعر مُعلن", "تُحمَّل الأسعار المباشرة في متصفحك."),
}


def ref_stamp(dark=False, note=True, lang="en"):
    """Server-rendered stamp: the dated, sourced reference price. app.js replaces it with the live stamp.
    note=False (A23, 12 Dec): leaves out the brief's price_note sentence where the figure already shows above the
    stamp (home price strip). The note runs to 3 or 4 lines on phones and the shorter live stamp replaced it,
    so the karat table jumped up (CLS 0.13 on the home page). Source, date and rates credit stay."""
    if not REF:
        return '<span class="badge badge-sample">Loading prices</span>'
    when = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    badge, live = STAMP_I18N.get(lang, ("Last reported price", "Live prices load in your browser."))
    if lang in STAMP_I18N:
        note = False  # the brief's note is an English sentence; the local board shows the figures above the stamp
    loc = lang in STAMP_I18N
    return (f'<span class="badge badge-sample">{badge}</span><span>' + (html_escape(REF["note"]) + ' ' if note else '') +
            ('<bdi>' if loc else '') + f'Source: <a href="/gold-market-signal/">Gold Market Signal brief</a>, {when}.' +
            (f' Currency rates: <a href="https://www.exchangerate-api.com" rel="noopener">Rates By Exchange Rate API</a>, {REF_FX["updated"].strftime("%d %b %Y").lstrip("0")}.' if REF_FX else "") +
            ('</bdi>' if loc else '') + f' {live}</span>')


def ref_mk(cur, label, k2=22):
    """Inner HTML of one market card (.mk) from the reference price (A34, 13 Dec, rendering audit).
    Without it the cards held "…" in the HTML, so crawlers that do not run scripts (Bing often, answer engines
    almost always) read "AED … 24K per gram" on the home page and 30 guides. The label carries the date of the
    reference price; app.js replaces the whole card with live figures and the country name (same height)."""
    if ref_has(cur):
        day = REF["updated"].strftime("%d %b").lstrip("0")
        return (f'<span class="mk-h"><b>{cur}</b><small>{label} · {day}</small></span><span class="mk-v">{money_ref(ref_karat_g(24), cur)}'
                f'<small>24K per gram</small></span><span class="mk-s">{k2}K {money_ref(ref_karat_g(k2), cur)}</span>')
    return f'<span class="mk-h"><b>{cur}</b><small>{label}</small></span><span class="mk-v">…<small>24K per gram</small></span><span class="mk-s">{k2}K …</span>'


def html_escape(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def placeholder_rows(cols, link_base=None, usd_cells=None, by_country=False):
    """Table rows with names and empty number cells, so the layout does not move when prices arrive.
    usd_cells: optional list of figures for the USD row, from the reference price.
    by_country: link text is the country, with the currency name after it (the /gold-price/ hub table,
    where readers look for their country and the link names the country page it opens; A31, 12 Dec)."""
    out = []
    for code, name, country in CURRENCIES:
        if by_country and link_base:
            nm = f'<a href="{link_base}{code.lower()}/">{country}</a> <small>{name}</small>'
        else:
            nm = f'<a href="{link_base}{code.lower()}/">{name}</a>' if link_base else name
        if callable(usd_cells) and ref_has(code):
            cells = "".join(f"<td>{c}</td>" for c in usd_cells(code))
        elif usd_cells and not callable(usd_cells) and code == "USD":
            cells = "".join(f"<td>{c}</td>" for c in usd_cells)
        else:
            cells = "<td>…</td>" * cols
        out.append(f"<tr><th scope=row><b>{code}</b> {nm}</th>" + cells + "</tr>")
    return "".join(out)
