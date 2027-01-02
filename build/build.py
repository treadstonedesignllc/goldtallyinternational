"""Gold Tally International static site generator.
python3 build.py            -> ../dist/site     (production, clean URLs for Netlify)
python3 build.py preview    -> ../dist/preview  (relative links ending in index.html, for review)
"""
import json, os, re, shutil, sys, html
import json as _json_rv
from pathlib import Path as _Path_rv
_rv = _Path_rv(__file__).resolve().parent / "data" / "google_verify.json"
ROBOT_VERIFY = ('\n<meta name="google-site-verification" content="%s">' % _json_rv.loads(_rv.read_text())["robot_meta_content"]) if _rv.exists() else ""

from datetime import date

import art, ui, locales

MODE = "preview" if len(sys.argv) > 1 and sys.argv[1] == "preview" else "prod"
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "src")
OUT = os.path.join(ROOT, "..", "dist", "preview" if MODE == "preview" else "site")
from registry import *  # noqa
import registry

# ---------- links ----------
def rel_prefix(path):
    if path.endswith(".html"):
        depth = path.strip("/").count("/")
    else:
        depth = len([p for p in path.strip("/").split("/") if p])
    return "../" * depth


def make_link(cur_path):
    pre = rel_prefix(cur_path)

    def link(target):
        if target.startswith("http") or target.startswith("#") or target.startswith("mailto:"):
            return target
        if MODE == "prod":
            return target
        t = target.lstrip("/")
        hash_ = ""
        if "#" in t:
            t, hash_ = t.split("#", 1); hash_ = "#" + hash_
        if t == "" or t.endswith("/"):
            t += "index.html"
        return pre + t + hash_
    return link


FONTS = "https://fonts.googleapis.com/css2?family=Fraunces:wght@700&family=Inter:wght@400..700&display=swap"
CSS_INLINE = ""
JS_NAME = "gt.js"
VAULT_NAME = "vault.js"
SIGNAL_NAME = "signal.js"


def og_image(path):
    """Per-page social preview from src/static/og/ (made by A14 with tools/og_images.py), else the default image."""
    key = path.strip("/").replace("/", "-") or "home"
    if os.path.exists(os.path.join(SRC, "static", "og", key + ".png")):
        return f"{DOMAIN}/og/{key}.png"
    return f"{DOMAIN}/assets/img/og-default.png"


def head(p, link):
    og = og_image(p["path"])
    url = DOMAIN + p["path"].replace("index.html", "")
    if p["path"] == "/404.html":
        url = DOMAIN + "/404.html"
    title = p["title"] if p["path"] == "/" or len(p["title"]) + len(BRAND) + 3 > 60 else f'{p["title"]} | {BRAND}'
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False, separators=(",", ":"))}</script>' for s in p["schema"])
    # Indexable pages allow large image previews (Google Discover, image-rich results; Bing honours it too).
    robots = '<meta name="robots" content="noindex">' if p["noindex"] else '<meta name="robots" content="max-image-preview:large">'
    thumb = f'<link rel="artifact-thumbnail" href="{link("/assets/img/og-default.png")}">' if MODE == "preview" and p["path"] == "/" else ""
    lang = p.get("lang", "en")
    loc = locales.LOCALES[lang]
    alts = locales.alternates(p["path"])
    hreflang = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}{a}">' for l, a in alts.items())
    if alts:
        hreflang += f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}{alts["en"]}">'
    fonts = FONTS.replace("&display=", f'&family={loc["font"]}&display=') if loc["font"] else FONTS
    html_attrs = f' lang="{lang}"' + (f' dir="rtl"' if loc["dir"] == "rtl" else "") + (f' data-page-lang="{lang}"' if lang != "en" else "")
    return f'''<!DOCTYPE html>
<html{html_attrs} data-mode="{MODE}"{' data-i18n-full' if p["path"] == "/my-gold/" else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="5d_EzUCJcgWZdQmLAqlmr-87qm2j2uDhf4PMc9d_jVo">
<meta name="p:domain_verify" content="5adad07d47122cab1be334a18dd29281"/>{ROBOT_VERIFY}
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(p["desc"])}">
{robots}<link rel="canonical" href="{url}">{hreflang}
<meta property="og:type" content="{p["og_type"]}"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{html.escape(p["title"])}"><meta property="og:description" content="{html.escape(p["desc"])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{html.escape(p["title"])}"><meta property="og:locale" content="{loc["og"]}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og}">
<meta name="theme-color" content="#0F0E0C">
<link rel="icon" href="{link("/favicon.ico")}" sizes="16x16 32x32 48x48 64x64"><link rel="icon" href="{link("/favicon-48.png")}" sizes="48x48" type="image/png"><link rel="icon" href="{link("/favicon-96.png")}" sizes="96x96" type="image/png"><link rel="icon" href="{link("/favicon-192.png")}" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="{link("/apple-touch-icon.png")}"><link rel="manifest" href="{link("/site.webmanifest")}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://xaus.com" crossorigin><link rel="preconnect" href="https://open.er-api.com" crossorigin>
<link rel="preload" as="style" href="{fonts}"><link rel="stylesheet" href="{fonts}" media="print" data-font>
<noscript><link rel="stylesheet" href="{fonts}"></noscript>
<style>{{CSS_INLINE}}</style>
{thumb}{ld}
<script src="{link("/assets/js/config.js")}" defer></script><script src="{link("/assets/js/" + JS_NAME)}" defer></script>
</head>'''


def lang_switch(p, link):
    """Links to the other language versions of this page (A12). Plain links, so crawlers follow them both ways."""
    alts = locales.alternates(p["path"])
    if not alts:
        return ""
    here = p.get("lang", "en")
    items = "".join(f'<a href="{link(a)}" hreflang="{l}" lang="{l}">{locales.LOCALES[l]["name"]}</a>' for l, a in alts.items() if l != here)
    return f'<nav class="lang-sw" aria-label="{locales.t("language", here, "Language")}">{items}</nav>'


def header(p, link):
    cur = lambda k: " aria-current=page" if p["nav"] == k else ""
    lang = p.get("lang", "en")
    L = lambda key, en: locales.t(key, lang, en)  # noqa: E731
    # On a language version, menu links open that language's version of a page where one exists (A12)
    LH = lambda h: link(locales.ALTS.get(h, {}).get(lang, h))  # noqa: E731
    tools_panel = "".join(f'<a class="dd-i" href="{link(h)}"><span class="ic">{art.icon(ic)}</span><span><b>{n}</b><small>{d}</small></span></a>' for h, n, d, ic in TOOLS)
    kar = "".join(f'<a class="chip" href="{link(f"/gold-price/{k}k/")}">{k}K</a>' for k in (24, 22, 21, 18, 14, 10, 9))
    curs = "".join(f'<a class="chip" href="{link(f"/gold-price/{c.lower()}/")}">{c}</a>' for c in ("USD", "GBP", "EUR", "AED", "SAR", "QAR", "KWD", "INR", "PKR", "BDT", "CAD", "AUD"))
    navl = (f'<a class="nav-vault" href="{LH("/my-gold/")}"{cur("vault")}><i></i><span data-i18n="nav_vault">{L("nav_vault", "My Gold")}</span></a>'
            f'<a class="nav-signal" href="{LH("/gold-market-signal/")}"{cur("signal")}><i></i><span data-i18n="nav_signal">{L("nav_signal", "Signal")}</span></a>'
            f'<div class="dd"><a href="{link("/gold-price/")}"{cur("price")} data-i18n="nav_prices">{L("nav_prices", "Live prices")}</a><div class="dd-panel dd-prices">'
            f'<div><div class="dd-h">By karat</div><div class="chipgrid">{kar}</div></div>'
            f'<div><div class="dd-h">By currency</div><div class="chipgrid">{curs}</div></div>'
            f'<a class="dd-all" href="{link("/gold-price/")}">All 36 currencies, with chart</a></div></div>'
            f'<div class="dd"><a href="{link("/tools/")}"{cur("tools")} data-i18n="nav_tools">{L("nav_tools", "Tools")}</a><div class="dd-panel dd-tools">{tools_panel}</div></div>'
            + "".join(f'<a href="{link(h)}"{cur(k)} data-i18n="{ {"guides": "nav_guides", "method": "nav_method", "about": "nav_about"}[k] }">{L("nav_" + k, t)}</a>' for h, t, k in NAV[2:]))
    alts = locales.alternates(p["path"])
    navl += "".join(f'<a class="nav-lang" href="{link(a)}" hreflang="{l}" lang="{l}">{locales.LOCALES[l]["name"]}</a>' for l, a in alts.items() if l != lang)
    return f'''<body>
<a class="skip" href="#main">{L("skip", "Skip to content")}</a>
<header class="hdr"><div class="wrap">
<a class="brand" href="{link(locales.ALTS.get("/", {}).get(lang, "/"))}" aria-label="Gold Tally International home"><picture><source srcset="{link("/assets/img/logo.webp")}" type="image/webp"><img class="logo" src="{link("/assets/img/logo.png")}" width="207" height="44" alt="Gold Tally International" fetchpriority="high"></picture></a>
<nav class="nav" id="site-nav" aria-label="Main">{navl}</nav>
<div class="hdr-tools">{lang_switch(p, link)}<select class="cur-mini" data-cur-select aria-label="Display currency"><option>USD</option></select>
<a class="btn" href="{link("/alerts/")}" data-i18n="nav_alerts">{L("nav_alerts", "Price alerts")}</a>
<button class="nav-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Menu"><span></span></button></div>
</div></header>
<div class="ticker" aria-label="Gold prices by karat"><div class="wrap" data-ticker></div></div>
<main id="main">'''


def crumbs_html(p, link):
    if not p["crumbs"]:
        return ""
    lang = p.get("lang", "en")
    home = locales.ALTS.get("/", {}).get(lang, "/")
    items = [f'<a href="{link(home)}">{locales.t("home", lang, "Home")}</a>'] + [f'<span><a href="{link(h)}">{t}</a></span>' if h else f"<span>{t}</span>" for h, t in p["crumbs"]]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "".join(items) + "</nav>"


def crumbs_ld(p):
    if not p["crumbs"]:
        return None
    lang = p.get("lang", "en")
    items = [{"@type": "ListItem", "position": 1, "name": locales.t("home", lang, "Home"), "item": DOMAIN + locales.ALTS.get("/", {}).get(lang, "/")}]
    for i, (h, t) in enumerate(p["crumbs"]):
        it = {"@type": "ListItem", "position": i + 2, "name": t}
        it["item"] = DOMAIN + (h if h else p["path"])
        items.append(it)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def footer(link, lang="en"):
    col = lambda t, items: f'<div><h2>{t}</h2><ul>' + "".join(f'<li><a href="{link(h)}">{n}</a></li>' for h, n in items) + "</ul></div>"
    tools = [(h, n) for h, n, _, _ in TOOLS]
    prices = [("/gold-price/usd/", "Gold price in USD"), ("/gold-price/gbp/", "Gold price in GBP"), ("/gold-price/eur/", "Gold price in EUR"),
              ("/gold-price/aed/", "Gold rate in Dubai (AED)"), ("/gold-price/sar/", "Gold price in Saudi Arabia"), ("/gold-price/inr/", "Gold rate in India"),
              ("/gold-price/pkr/", "Gold rate in Pakistan"), ("/gold-price/22k/", "22K gold price"), ("/gold-price/18k/", "18K gold price"), ("/gold-price/", "All 36 currencies")]
    co = [("/guides/", "Guides"), ("/gold-market-report/", "Daily market reports"), ("/guides/gold-facts-and-figures/", "Gold facts and figures"), ("/about/", "About Gold Tally International"), ("/methodology/", "Methodology and sources"), ("/editorial-policy/", "Editorial policy"), ("/partners/", "Partner with us"), ("/tools/gold-price-widget/", "Free gold price widget"),
          ("/disclosures/", "Disclosures"), ("/contact/", "Contact"), ("/privacy/", "Privacy"), ("/terms/", "Terms of use")]
    return f'''</main>
<footer class="ftr"><div class="wrap"><div class="ftr-grid">
<div><a class="brand" href="{link("/")}" aria-label="Gold Tally International home"><picture><source srcset="{link("/assets/img/logo.webp")}" type="image/webp"><img class="logo" src="{link("/assets/img/logo.png")}" width="207" height="44" alt="Gold Tally International" loading="lazy" decoding="async"></picture></a>
<p class="mt1" style="max-width:26em">{locales.t("tagline", lang, "Every gold calculation, in one place. Prices with their source and time, formulas on every tool, and no predictions.")}</p>
<p class="small" style="color:#9B9281;max-width:28em">Gold Tally International is owned and operated by <a href="{COMPANY_URL}" rel="noopener">{COMPANY}</a>, Dubai, United Arab Emirates. Information only: not financial, tax or religious advice.</p>
<p class="small" style="color:#9B9281">Follow Gold Tally International: {" · ".join(f'<a href="{u}" rel="me noopener">{n}</a>' for n, u in SOCIAL)}</p></div>
{col("Tools", tools)}{col("Gold prices", prices)}{col("Gold Tally International", co)}
</div>
<p class="small" style="color:#9B9281;margin:28px 0 0">Gold and silver prices: xaus.com. <a href="https://www.exchangerate-api.com" rel="noopener">Rates By Exchange Rate API</a>. Figures are spot-based, before tax and making charges.</p>
<div class="ftr-legal"><span>© <span data-year>{date.today().year}</span> {COMPANY}. All rights reserved.</span><span>{locales.t("legal", lang, "Figures are for information. Confirm prices with your dealer before you buy or sell.")}</span></div>
</div></footer>
<!-- Cloudflare Web Analytics (CEO decision 118: cookie-free visitor counts) --><script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "8a51ccd766554fea946e0f25efb79da5"}}'></script>
</body></html>'''


_PAGE_NODES = ("WebPage", "Article", "NewsArticle", "BlogPosting", "WebApplication", "CollectionPage", "AboutPage", "ContactPage")


def price_webpage_ld(p, body):
    """WebPage node for the English gold and silver price pages (A34, structured data audit 16 Dec 2026).
    These 50+ pages carry most of our impressions but had only FAQPage and BreadcrumbList: no page node, no publisher
    link to /#org and no date, while the Bangla, Arabic, Urdu and Hindi price pages already had a WebPage node.
    dateModified is the exact time of the reference price printed on the page (the "Last reported price" stamp), and
    is added only when that time is visible in the body, so structured and visible dates always agree.
    Local-language price pages (/bn/, /hi/, /ur/, /ar/ gold-price, task 202612280403 from A33) already carry their own
    WebPage node without a date: the same rule adds dateModified to that node (they print the same English stamp)."""
    m = re.match(r"^/(?:([a-z]{2})/)?(gold|silver)-price/(?:[a-z0-9]+/)?$", p["path"])
    if not m or p.get("noindex"):
        return p["schema"]
    ref = registry.REF
    if m.group(2) == "silver":
        import content_silver
        ref = content_silver.SREF
    stamp = ref and ref["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0") in body
    if m.group(1):
        if not stamp:
            return p["schema"]
        iso = ref["updated"].strftime("%Y-%m-%dT%H:%M:%S+00:00")
        return [dict(s, dateModified=iso) if s.get("@type") == "WebPage" and not s.get("dateModified") else s for s in p["schema"]]
    if any(s.get("@type") in _PAGE_NODES for s in p["schema"]):
        return p["schema"]
    node = {"@context": "https://schema.org", "@type": "WebPage", "@id": DOMAIN + p["path"] + "#webpage", "url": DOMAIN + p["path"],
            "name": p["title"], "description": p["desc"], "inLanguage": p.get("lang", "en"),
            "isPartOf": {"@id": SITE_ID}, "publisher": ORG_REF}
    if stamp:
        node["dateModified"] = ref["updated"].strftime("%Y-%m-%dT%H:%M:%S+00:00")
    return [node] + p["schema"]


def render(p):
    link = make_link(p["path"])
    body = p["body"](link) if callable(p["body"]) else p["body"]
    body = body.replace("{VAULT_JS}", link("/assets/js/" + VAULT_NAME)).replace("{SIGNAL_JS}", link("/assets/js/" + SIGNAL_NAME)).replace("{BOARD_ART}", art.board_art()).replace("{THANKS}", "/thank-you/").replace("{CRUMBS}", crumbs_html(p, link))
    body = re.sub(r"\{MORE:([a-z0-9-]+)\}", lambda m: more_links(m.group(1)), body)
    body = re.sub(r"\{KEEP:([a-z0-9-]+)\}", lambda m: keep_reading(m.group(1)), body)
    body = re.sub(r"\{CGUIDES:([A-Z]{3})\}", lambda m: country_guides(m.group(1)), body)
    if MODE == "preview":
        body = body.replace("{CURBASE}", link("/gold-price/").replace("index.html", "")).replace("{CURSUFFIX}", "index.html")
        body = re.sub(r'(href|action)="(/[^"]*)"', lambda m: f'{m.group(1)}="{link(m.group(2))}"', body)
    else:
        body = body.replace("{CURBASE}", "/gold-price/").replace("{CURSUFFIX}", "")
    og = og_image(p["path"])
    if not og.endswith("/og-default.png"):
        p = dict(p, schema=[dict(s, image=og) if s.get("image") == DOMAIN + "/assets/img/og-default.png" else s for s in p["schema"]])
    # Article-type nodes need an image for Google's article features; use the page's preview image when none is set.
    p = dict(p, schema=[dict(s, image=og) if s.get("@type") in ("Article", "NewsArticle", "BlogPosting") and not s.get("image") else s for s in p["schema"]])
    p = dict(p, schema=price_webpage_ld(p, body))
    cl = crumbs_ld(p)
    if cl:
        p = dict(p, schema=p["schema"] + [cl])
    return head(p, link) + header(p, link) + body + footer(link, p.get("lang", "en"))


def more_links(slug):
    from content_guides import more_links as _m
    return _m(slug)


def keep_reading(slug):
    from content_guides import keep_reading as _k
    return _k(slug)


def country_guides(code):
    from content_guides import country_guides as _c
    return _c(code)


def out_path(path):
    if path.endswith(".html"):
        return os.path.join(OUT, path.lstrip("/"))
    return os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT, "index.html")


# ---------- sitemap lastmod ----------
# Pages whose visible figures change every day keep the build date. Every other page without its own
# lastmod keeps the date from the last build until its content changes, so lastmod stays an honest signal.
LIVE_PREFIXES = ("/gold-price/", "/silver-price/", "/gold-market-signal/", "/tools/zakat-on-gold-calculator/")
_LOCAL_PRICE = re.compile(r"^/[a-z]{2}/(?:gold|silver)-price/")
_ASSET_HASH = re.compile(r"\b(gt|vault|signal)\.[0-9a-f]{10}\.js")


def content_key(doc):
    """Hash of what a reader sees as the page's content: title, description and main, without asides and scripts."""
    import hashlib
    title = re.search(r"<title>(.*?)</title>", doc, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', doc)
    main = re.search(r'<main id="main">(.*)</main>', doc, re.S)
    body = main.group(1) if main else doc
    body = re.sub(r"<aside\b.*?</aside>", "", body, flags=re.S)
    body = re.sub(r"<script\b.*?</script>", "", body, flags=re.S)
    body = _ASSET_HASH.sub("", body)
    body = re.sub(r"\s+", " ", body)
    raw = "|".join([title.group(1) if title else "", desc.group(1) if desc else "", body])
    return hashlib.sha1(raw.encode()).hexdigest()


_DAY_NAMES = re.compile(r"\b(?:Mon|Tues?|Wed(?:nes)?|Thu(?:rs)?|Fri|Sat(?:ur)?|Sun)(?:day)?\b|\b(?:January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)\b")
_LOCAL_MONTHS = re.compile("|".join(sorted(registry._DL_MONTHS["bn"] + registry._DL_MONTHS["hi"], key=len, reverse=True)))


def figures_key(doc):
    """Content key of a page without its daily figures: drops the dated price stamp, every number (with its thousands and decimal separators) and the English
    day and month names (the rolling "recent closing prices" table and dated ledes), so it changes only when the
    page's text or sections change (a new country section, a new FAQ). A34 18 Dec: without the day and month names
    every live page counted as changed every day and was sent to IndexNow daily (39 to 45 a deploy)."""
    doc = re.sub(r"data-stamp[^>]*>.*?</div>", "", doc, flags=re.S)
    # The cited source of a daily local rate is a new news article most days: keep the source's name, drop its URL and host.
    doc = re.sub(r'href="https?://[^"]*"', "", doc)
    doc = re.sub(r'<span class="muted">\([a-z0-9.-]+\)</span>', "", doc)
    # A34 1 Jan (area 4): the Bangla and Hindi month names count as figures too (\d already drops Bangla and Devanagari
    # digits). Before, a new BAJUS or IBJA date ("৩০ ডিসেম্বর ২০২৬", "31 दिसंबर 2026") moved the text-change date of
    # every /bn/ and /hi/ guide, so their sitemap lastmod ran ahead of the date the page and its Article schema show.
    doc = _LOCAL_MONTHS.sub("", doc)
    return content_key(_DAY_NAMES.sub("", re.sub(r"\d+(?:[.,\u066b\u066c]\d+)*", "", doc)))


LIVE_CHANGES = "data/indexnow-live.json"


def previous_lastmods():
    """Read lastmod dates and content keys from the committed build before it is replaced.
    Also returns, for live pages, the key without figures and the date their text last changed."""
    mods, keys, live = {}, {}, {}
    if MODE != "prod":
        return mods, keys, live
    import subprocess
    repo = os.path.normpath(os.path.join(ROOT, ".."))

    def committed(fp):
        """The file as committed at HEAD, or None (used when an earlier build stopped half way and left dist/site without a sitemap)."""
        rel = os.path.relpath(fp, repo).replace(os.sep, "/")
        r = subprocess.run(["git", "-C", repo, "show", f"HEAD:{rel}"], capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else None

    sm = os.path.join(OUT, "sitemap.xml")
    from_git = not os.path.exists(sm)
    sm_text = committed(sm) if from_git else open(sm).read()
    for loc, mod in re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", sm_text or ""):
        mods[loc[len(DOMAIN):] if loc.startswith(DOMAIN) else loc] = mod
    for p in PAGES:
        if p["path"] not in mods:
            continue
        fp = out_path(p["path"])
        doc = committed(fp) if from_git or not os.path.exists(fp) else open(fp).read()
        if doc:
            keys[p["path"]] = content_key(doc)
            if p["path"].startswith(LIVE_PREFIXES) or not p.get("lastmod"):
                live[p["path"]] = [figures_key(doc), None]
    lc = os.path.join(OUT, LIVE_CHANGES)
    try:
        dates = json.loads(committed(lc) if from_git or not os.path.exists(lc) else open(lc).read())
    except (TypeError, ValueError):
        dates = {}
    for path, d in dates.items():
        if path in live:
            live[path][1] = d
    # A34 18 Dec: pages tracked here for the first time start from their last lastmod, so the switch sends nothing extra.
    for path, v in live.items():
        if v[1] is None and not path.startswith(LIVE_PREFIXES):
            v[1] = mods.get(path)
    return mods, keys, live


def real_lastmod(path, doc, prev_mod, prev_key):
    if path.startswith(LIVE_PREFIXES):
        return TODAY
    if path in prev_mod and prev_key.get(path) == content_key(doc):
        return prev_mod[path]
    return TODAY


def build():
    import content_home, content_tools, content_prices, content_guides, content_pages, content_vault, content_signal, content_reports, content_data, content_partners, content_local, content_newsletter, content_silver  # noqa: registers pages
    prev_mod, prev_key, prev_live = previous_lastmods()
    live_changed = {}
    ESB = shutil.which("esbuild") or next((p for p in ("/opt/npm-tools/node_modules/esbuild/bin/esbuild", os.path.join(ROOT, "..", "node_modules", ".bin", "esbuild")) if os.path.exists(p)), None)
    if not ESB:  # A05: never build unminified CSS and JS (bc75cb8, 20 Dec)
        sys.exit("ERROR: esbuild not found; dist/site left unchanged. Install it first: npm i -g esbuild@0.28.2")
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(SRC, "static"), OUT)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)
    global CSS_INLINE, JS_NAME
    import subprocess, hashlib
    js = os.path.join(OUT, "assets", "js")
    bundle = "\n".join(open(os.path.join(js, f)).read() for f in ("data.js", "calc.js", "i18n.js", "app.js"))
    mini = subprocess.run([ESB, "--minify", "--target=es2017", "--loader=js"], input=bundle, capture_output=True, text=True, check=True).stdout if ESB else bundle
    JS_NAME = "gt." + hashlib.sha1(mini.encode()).hexdigest()[:10] + ".js"
    open(os.path.join(js, JS_NAME), "w").write(mini)
    for f in ("data.js", "calc.js", "i18n.js", "app.js"):
        os.remove(os.path.join(js, f))
    global VAULT_NAME
    vsrc = open(os.path.join(js, "vault.js")).read()
    vmini = subprocess.run([ESB, "--minify", "--target=es2017", "--loader=js"], input=vsrc, capture_output=True, text=True, check=True).stdout if ESB else vsrc
    VAULT_NAME = "vault." + hashlib.sha1(vmini.encode()).hexdigest()[:10] + ".js"
    open(os.path.join(js, VAULT_NAME), "w").write(vmini)
    os.remove(os.path.join(js, "vault.js"))
    global SIGNAL_NAME
    ssrc = open(os.path.join(js, "signal.js")).read()
    smini = subprocess.run([ESB, "--minify", "--target=es2017", "--loader=js"], input=ssrc, capture_output=True, text=True, check=True).stdout if ESB else ssrc
    SIGNAL_NAME = "signal." + hashlib.sha1(smini.encode()).hexdigest()[:10] + ".js"
    open(os.path.join(js, SIGNAL_NAME), "w").write(smini)
    os.remove(os.path.join(js, "signal.js"))
    cfg = open(os.path.join(js, "config.js")).read()
    css_src = open(os.path.join(OUT, "assets", "css", "site.css")).read()
    CSS_INLINE = subprocess.run([ESB, "--minify", "--loader=css"], input=css_src, capture_output=True, text=True, check=True).stdout.strip() if ESB else css_src
    shutil.rmtree(os.path.join(OUT, "assets", "css"))
    # A23 18 Dec: each page inlines the base CSS plus only its template's rules (build/css_split.py)
    import css_split
    rendered = {p["path"]: render(p).replace("{FONTS}", FONTS) for p in PAGES}
    shared_js = mini + cfg
    splitter = css_split.Splitter(CSS_INLINE, rendered, {VAULT_NAME: (vmini, "vault"), SIGNAL_NAME: (smini, "signal")}, shared_js)
    own_date = {p["path"] for p in PAGES if p.get("lastmod")}
    for p in PAGES:
        fp = out_path(p["path"])
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        html_out = rendered[p["path"]].replace("{CSS_INLINE}", splitter.css_for(p["path"]))
        html_out = re.sub(r"\n\s+", "\n", html_out)
        open(fp, "w").write(html_out)
        if not p.get("lastmod"):
            p["lastmod"] = real_lastmod(p["path"], html_out, prev_mod, prev_key)
        # IndexNow record: the date the text last changed, for live pages and for every page without its own date
        # (tools, hubs, home, local price pages), whose figures can change daily while the text stays the same.
        if (p["path"].startswith(LIVE_PREFIXES) or p["path"] not in own_date) and not p["noindex"] and p["path"] != "/404.html":
            key, when = prev_live.get(p["path"], (None, None))
            live_changed[p["path"]] = when if key == figures_key(html_out) and when else TODAY
            # A34 26 Dec (area 6): tools, home, hubs and policy pages print the day's reference price, so the content key
            # moved their sitemap lastmod almost every build (unit converter 22, 23, 25, 26 Dec) with no text change.
            # Their lastmod is now the date their text last changed, the same date IndexNow uses. Price pages in every
            # language keep the content-key date, because their figures are the content.
            if p["path"] not in own_date and not p["path"].startswith(LIVE_PREFIXES) and not _LOCAL_PRICE.match(p["path"]):
                p["lastmod"] = live_changed[p["path"]]
    # sitemap
    def sm_alts(path):
        return "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{DOMAIN}{a}"/>' for l, a in locales.alternates(path).items()) + (
            f'<xhtml:link rel="alternate" hreflang="x-default" href="{DOMAIN}{locales.alternates(path)["en"]}"/>' if locales.alternates(path) else "")
    urls = "".join(f'<url><loc>{DOMAIN}{p["path"]}</loc><lastmod>{p.get("lastmod") or TODAY}</lastmod><priority>{p["priority"]}</priority>{sm_alts(p["path"])}</url>'
                   for p in PAGES if not p["noindex"] and p["path"] != "/404.html")
    from content_guides import feed_xml
    open(os.path.join(OUT, "guides", "feed.xml"), "w").write(feed_xml())
    import llms
    llms.build(OUT)
    # Live price and Signal pages keep the build date as lastmod (their figures change daily). This file records
    # the date their text last changed (and that of every other page without its own date), so the deploy hook
    # sends them to IndexNow only on real changes, not for new figures alone.
    if MODE == "prod":
        open(os.path.join(OUT, LIVE_CHANGES), "w").write(json.dumps(dict(sorted(live_changed.items())), indent=0) + "\n")
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
    if MODE == "preview":
        for f in ("_headers", "_redirects", "netlify.toml", "robots.txt", "package.json"):
            fp = os.path.join(OUT, f)
            if os.path.exists(fp):
                os.remove(fp)
        shutil.rmtree(os.path.join(OUT, "netlify"), ignore_errors=True)
    print(f"built {len(PAGES)} pages -> {OUT}")


if __name__ == "__main__":
    build()
