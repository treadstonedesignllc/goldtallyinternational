"""Guides hub and finished articles."""
from registry import page, DOMAIN, AUTHOR, BRAND, COMPANY, TODAY, ORG_REF, ref_mk
from figs import g, money, melt, TOLA, OZT, SPOT, SILVER
import art
import json as _json, os as _os_img
_IMG_PATH = _os_img.path.join(_os_img.path.dirname(__file__), "data", "article_images.json")
_STATIC = _os_img.path.join(_os_img.path.dirname(__file__), "..", "src", "static")
IMAGES = _json.load(open(_IMG_PATH)) if _os_img.path.exists(_IMG_PATH) else {}

EX = (f'<p class="callout">Worked examples in this guide use an <strong>example</strong> spot price of {money(SPOT)} per troy ounce, '
      f'which is {money(g())} per gram of pure gold. They show the method. For today\'s figures, use the calculator linked in each section.</p>')


def live(cur, label=None):
    """Live 24K and 22K price card for one currency: dated reference figures in the HTML, live figures in the browser."""
    cur = cur.upper()
    return (f'<div class="markets markets-one" data-markets="{cur}" data-base="{{CURBASE}}" data-suffix="{{CURSUFFIX}}"><a class="mk" href="/gold-price/{cur.lower()}/">'
            f'{ref_mk(cur, label or "Live price")}</a></div>')


def featured(city):
    """Labelled sponsored jewellers for a city, from src/static/data/partners.json. Renders nothing when empty."""
    import json as _j, os as _o
    try:
        P = _j.load(open(_o.path.join(_o.path.dirname(__file__), "..", "src", "static", "data", "partners.json"), encoding="utf-8")).get("cities", {})
    except Exception:
        return ""
    rows = P.get(city) or []
    if not rows:
        return ('<p class="sm">Are you a jeweller in this city? <a href="/partners/">Be listed here</a>.</p>')
    from html import escape as _e
    items = "".join(f'<li><b>{_e(x["name"])}</b>{(" · " + _e(x["area"])) if x.get("area") else ""}{(" · " + _e(x["phone"])) if x.get("phone") else ""}'
                    f'{(f' · <a href="{_e(x["url"])}" rel="sponsored noopener" target="_blank">Website</a>') if x.get("url") else ""}</li>' for x in rows)
    return f'<aside class="sponsored"><p class="sp-l">Sponsored</p><h3>Featured jewellers</h3><ul>{items}</ul><p class="sm">Paid listings. We do not check or rate these businesses. <a href="/partners/">List your shop</a>.</p></aside>'



def diagram(name, alt, caption):
    """Original diagram by A14 (tools/diagrams.py): WebP with PNG fallback from /img/diagrams/, real width and height, visible caption."""
    import struct as _st
    from html import escape as _e
    with open(_os_img.path.join(_STATIC, "img", "diagrams", name + ".png"), "rb") as fh:
        w, h = _st.unpack(">II", fh.read(24)[16:24])  # PNG IHDR width and height
    return (f'<figure class="diagram"><picture><source type="image/webp" srcset="/img/diagrams/{name}.webp">'
            f'<img src="/img/diagrams/{name}.png" width="{w}" height="{h}" alt="{_e(alt)}" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:12px"></picture>'
            f'<figcaption class="muted small" style="margin-top:6px">{caption}</figcaption></figure>')

def tbl(head, rows, cap=""):
    h = "".join(f'<th scope="col">{x}</th>' for x in head)
    r = "".join("<tr>" + f'<th scope="row">{row[0]}</th>' + "".join(f"<td>{c}</td>" for c in row[1:]) + "</tr>" for row in rows)
    c = f"<caption class=\"sr\">{cap}</caption>" if cap else ""
    return f'<div class="tbl-wrap"><table class="tbl">{c}<thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'


G = []  # guide metadata for cards
CORRECTIONS = []  # (date, path, title, text) from every guide's corrections box; listed on /corrections/ (A33)


def _human_date(iso):
    from datetime import date as _d
    return _d.fromisoformat(iso).strftime("%-d %B %Y")


def _answer_first(body):
    """Snippets and answer engines quote the first paragraph, so a leading example-price notice (EX) moves
    below the first answer paragraph (the first plain <p> after it and before the first <h2>). This also covers
    bodies that open with a live price card or the city partner prompt before EX. If there is no answer
    paragraph, it stays."""
    i = body.find(EX)
    if i < 0:
        return body
    h2 = body.find("<h2")
    if 0 <= h2 < i:
        return body
    lead, rest = body[:i], body[i + len(EX):]
    import re as _re
    plain_p = r'<p(?=[\s>])(?![^>]*class=)[^>]*>.*?</p>'
    if _re.search(plain_p, lead, _re.S):
        return body  # a text paragraph already comes before EX
    h2 = rest.find("<h2")
    head = rest if h2 < 0 else rest[:h2]
    m = _re.search(plain_p, head, _re.S)
    if not m:
        return body
    return lead + rest[:m.end()] + "\n" + EX + rest[m.end():]


def _img(slug):
    i = IMAGES.get(slug)
    if i and _os_img.path.exists(_os_img.path.join(_STATIC, i["file"].lstrip("/"))):
        return i
    return None


def _image_url(slug):
    i = _img(slug)
    return DOMAIN + i["file"] if i else DOMAIN + "/assets/img/og-default.png"


def _small_src(i):
    """A23 speed: an 800 px copy of a guide photo for phones and desktop columns (the photo shows at most about
    450 CSS px wide). Made once with Pillow into src/static/img/guides/800/ and committed; without Pillow and
    without a committed copy the page keeps the single 1200 px photo. A replaced photo (newer file) is re-made."""
    rel = i["file"].lstrip("/")
    small = _os_img.path.join(_STATIC, _os_img.path.dirname(rel), "800", _os_img.path.basename(rel))
    big = _os_img.path.join(_STATIC, rel)
    if not _os_img.path.exists(small) or _os_img.path.getmtime(big) > _os_img.path.getmtime(small) + 60:
        try:
            from PIL import Image
            _os_img.makedirs(_os_img.path.dirname(small), exist_ok=True)
            with Image.open(big) as im:
                sm = im.convert("RGB").resize((800, 450), Image.LANCZOS)
                # A23: keep phone copies at or under 80 KB so a guide page stays under the 150 KB budget. Noisy
                # photos barely shrink with lower quality, so a light denoise (not visible at 450 CSS px) goes first.
                sm.save(small, "WEBP", quality=72, method=6)
                if _os_img.path.getsize(small) > 80_000:
                    from PIL import ImageFilter
                    sm = sm.filter(ImageFilter.GaussianBlur(0.6))
                    for qv in (72, 64, 56, 48):
                        sm.save(small, "WEBP", quality=qv, method=6)
                        if _os_img.path.getsize(small) <= 80_000:
                            break
        except Exception:
            return None
    return "/" + _os_img.path.dirname(rel) + "/800/" + _os_img.path.basename(rel)


def _hero_art(slug, kind):
    from html import escape as _e
    i = _img(slug)
    if not i:
        return '<div class="art">' + art.art_guide(kind).replace('class=""', 'class="" style="border-radius:16px;background:#0F0E0C"') + '</div>'
    sm = _small_src(i)
    srcset = ('" srcset="' + sm + ' 800w, ' + i["file"] + ' 1200w" sizes="(max-width: 600px) calc(100vw - 32px), 450px') if sm else ''
    return ('<figure class="art guide-photo" style="margin:0"><img src="' + i["file"] + srcset + '" alt="' + _e(i["alt"]) +
            '" width="1200" height="675" fetchpriority="high" decoding="async" style="width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:16px;display:block">'
            '<figcaption class="muted small" style="margin-top:6px">Photo: <a href="' + _e(i["photographer_url"]) + '" rel="noopener nofollow">' + _e(i["photographer"]) +
            '</a> on <a href="' + _e(i.get("source_url") or i.get("pexels_url", "")) + '" rel="noopener nofollow">' + _e(i.get("source", "Pexels")) + '</a></figcaption></figure>')


# Local-language price pages for market guides (A34, area 3, 15 Dec 2026). The Bangla, Urdu and Arabic price pages were
# linked only from their English twin's language switch and each other (/bn/gold-price/bdt/: 209 impressions at 16.9 and
# 3 contextual links; /ur/gold-price/pkr/ and /ar/gold-price/egp/: none). Readers of the matching country guides are the
# people most likely to want them, so those guides show one aside card linking the page in the local language.
LOCAL_PRICE = {
    "bn": ("Bangla", "/bn/gold-price/bdt/", "আজকের Gold এর দাম", "BAJUS rate per vori and gram, in Bangla",
           ["bajus-gold-price-history", "bringing-gold-to-bangladesh", "gold-rate-in-chattogram-today", "gold-rate-in-sylhet-today",
            "how-to-buy-gold-in-bangladesh"]),
    "hi": ("Hindi", "/hi/gold-price/inr/", "भारत में Gold का भाव", "IBJA rate per gram and 10 grams in India, in Hindi",
           ["bringing-gold-to-india-from-abroad", "check-bis-hallmark-huid", "gold-rate-in-ahmedabad-today", "gold-rate-in-bangalore-today", "gold-rate-in-chennai-today", "gold-rate-in-coimbatore-today", "gold-rate-in-delhi-today",
            "gold-rate-in-hyderabad-today", "gold-rate-in-jaipur-today", "gold-rate-in-kolkata-today", "gold-rate-in-lucknow-today", "gold-rate-in-mumbai-today", "gold-rate-in-pune-today", "how-to-buy-gold-in-india",
            "how-to-pay-tax-on-selling-gold-in-india"]),
    "ur": ("Urdu", "/ur/gold-price/pkr/", "پاکستان میں Gold کا ریٹ", "gold rate per tola and gram in Pakistan, in Urdu",
           ["bringing-gold-to-pakistan", "gold-rate-in-faisalabad-today", "gold-rate-in-islamabad-today", "gold-rate-in-karachi-today", "gold-rate-in-lahore-today", "gold-rate-in-peshawar-today", "how-to-buy-gold-in-pakistan",
            "zakat-deduction-from-bank-accounts-in-pakistan"]),
    "ar": ("Arabic", "/ar/gold-price/aed/", "سعر الذهب في دبي", "gold price per gram in the UAE, in Arabic",
           ["dubai-gold-customs-allowance", "gold-rate-in-abu-dhabi-today", "gold-rate-in-sharjah-today", "how-to-buy-gold-in-dubai",
            "is-gold-cheaper-in-dubai"]),
    "ar-eg": ("Arabic", "/ar/gold-price/egp/", "سعر الذهب في مصر", "gold price per gram in Egypt, in Arabic", ["how-to-buy-gold-in-egypt"]),
    "ar-sa": ("Arabic", "/ar/gold-price/sar/", "سعر الذهب في السعودية", "gold price per gram in Saudi Arabia, in Arabic",
              ["gold-rate-in-riyadh-today", "gold-rate-in-jeddah-today", "how-to-buy-gold-in-saudi-arabia", "leaving-saudi-arabia-with-gold"]),
}


def _local_card(slug):
    for key, (lname, href, native, gloss, slugs) in LOCAL_PRICE.items():
        if slug in slugs:
            lang = key.split("-")[0]
            rtl = ' dir="rtl"' if lang in ("ur", "ar") else ""
            return (f'<div class="card"><h2>Also in {lname}</h2><ul><li><a href="{href}" hreflang="{lang}" lang="{lang}"{rtl}>{native}</a>'
                    f'<br><span class="small muted">{gloss}</span></li></ul></div>')
    return ""


def guide(slug, title, seo, desc, kind, minutes, body, faqs=None, tools=None, keyfigs=None, howto=None, date=None, updated=None, cat="article",
          sources=None, corrections=None):
    """sources: [(label, url or None), ...] primary sources, shown as a linked list and as Article citation schema.
    corrections: [(YYYY-MM-DD, what was corrected), ...] shown at the end of the guide (see /editorial-policy/#corrections)."""
    if any(x['slug'] == slug for x in G):
        raise ValueError('duplicate guide slug: ' + slug)
    pub = date or "2026-12-06"  # launch date for guides registered before dated article files
    mod = updated or pub
    G.append(dict(slug=slug, title=title, desc=desc, kind=kind, minutes=minutes, date=pub, seq=len(G), cat=cat, tools=list(tools or [])))
    path = f"/guides/{slug}/"
    faq_html = ""
    schema = [{"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
               "author": {"@type": "Organization", "name": AUTHOR, "url": DOMAIN + "/editorial-policy/", "parentOrganization": {"@id": ORG_REF["@id"]}},
               "publisher": ORG_REF,
               "datePublished": pub, "dateModified": mod, "mainEntityOfPage": DOMAIN + path, "image": _image_url(slug)}]
    from html import escape as _esc
    src_html = ""
    if sources:
        schema[0]["citation"] = [{"@type": "CreativeWork", "name": n, "url": u} for n, u in sources if u]
        src_html = ('<h2 id="sources">Sources</h2><ol class="sources sm">' + "".join(
            (f'<li><a href="{_esc(u)}" rel="noopener">{n}</a></li>' if u else f"<li>{n}</li>") for n, u in sources) + "</ol>")
    cor_html = ""
    if corrections:
        CORRECTIONS.extend((d, path, title, t) for d, t in corrections)
        cor_html = ('<div class="callout" id="corrections"><p><strong>Corrections</strong></p><ul>' + "".join(
            f'<li><time datetime="{d}">{_human_date(d)}</time>: {t}</li>' for d, t in corrections) +
            '</ul><p class="sm">How we handle errors: <a href="/editorial-policy/#corrections">corrections policy</a>.</p></div>')
    dates = f'<span>Published <time datetime="{pub}">{_human_date(pub)}</time></span>'
    if mod != pub:
        dates += f'<span>Updated <time datetime="{mod}">{_human_date(mod)}</time></span>'
    if faqs:
        faq_html = '<h2 id="faq">Common questions</h2><div class="faq">' + "".join(
            f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    if howto:
        schema.append({"@context": "https://schema.org", "@type": "HowTo", "name": title, "description": desc,
                       "step": [{"@type": "HowToStep", "position": i + 1, "name": n, "text": t} for i, (n, t) in enumerate(howto)]})
    body = _answer_first(body)
    if howto:
        # HowTo schema must describe steps the reader can see. If the body does not already show them, list them.
        import re as _re
        from html import unescape as _unesc
        _plain = _re.sub(r"\s+", " ", _unesc(_re.sub(r"<[^>]+>", " ", body)))
        if not all(_re.sub(r"\s+", " ", _unesc(_re.sub(r"<[^>]+>", " ", t)))[:50] in _plain for n, t in howto):
            body += '<h2 id="steps">The steps at a glance</h2><ol class="steps-list">' + "".join(
                f"<li><strong>{n}.</strong> {t}</li>" for n, t in howto) + "</ol>"
    tl = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in (tools or []))
    kf = "".join(f'<div class="lbl">{a}</div><div class="v">{b}</div>' for a, b in (keyfigs or []))
    body_html = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>{title}</h1><p class="lede">{desc}</p>
<div class="byline"><span>By <b>{AUTHOR}</b></span>{dates}<span>Reviewed against our <a href="/methodology/">methodology</a></span><span>{minutes} min read</span></div></div>
{_hero_art(slug, kind)}</div></section>
<section class="band"><div class="wrap layout">{('<div class="keyfig keyfig-top">' + kf + '</div>') if kf else ''}<article class="prose"{" data-daily" if date else ""}>{body}{{KEEP:{slug}}}{faq_html}{src_html}{cor_html}
<p class="muted small mt2">This guide is general information, not financial, tax or religious advice. Read our <a href="/disclosures/">disclosures</a> and <a href="/editorial-policy/">editorial policy</a>.</p></article>
<aside class="aside">{('<div class="keyfig">' + kf + '</div>') if kf else ''}<div class="card tools4g"><h2>Tools for this guide</h2><ul>{tl}</ul></div>
{_local_card(slug)}<div class="card"><h2>More guides</h2><ul>{{MORE:{slug}}}</ul></div></aside></div></section>'''
    page(path, title, desc if len(desc) < 160 else desc[:157] + "...", body_html, schema=schema, crumbs=[("/guides/", "Guides"), (None, seo)],
         nav="guides", og_type="article", priority="0.8")
    import registry as _r
    _r.PAGES[-1]["lastmod"] = mod


# 1 ---------------------------------------------------------------
w14 = [5, 10, 20, 30, 50]
_DWT_G = 1.55517384  # 24 grains x 64.79891 mg (NIST Handbook 44, Appendix C)


def _c14_dated():
    """Dated 14K chain answer (A41, queue row 38) from the reference spot price; plain fallback without it."""
    from registry import REF, ref_karat_g, money_ref
    if not REF:
        return ('For today\'s figure, see the live <a href="/gold-price/14k/">14K gold price</a> per gram, pennyweight and ounce.')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    gk = ref_karat_g(14)
    return (f'<strong>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), 14K gold is worth about '
            f'{money_ref(gk)} per gram and {money_ref(gk * _DWT_G)} per pennyweight in gold content, so a 10 g chain holds about '
            f'{money_ref(gk * 10, "USD", 0)} and a 20 g chain about {money_ref(gk * 20, "USD", 0)}.</strong> Buyers pay a share of that melt value, '
            'not all of it. The live <a href="/gold-price/14k/">14K gold price today</a> shows the current figure in your currency.')


def _c14_price_table():
    """Per gram and chain figures in the three prices people mean by "14K chain price per gram" (A33, 29 Dec, task
    202612291145): gold content at the dated spot price, an example buyer's offer, and an example shop price for a new
    chain (12% making, 5% tax, the same example as the jewellery price calculator). Plain fallback without REF."""
    from registry import REF, ref_karat_g, money_ref
    if not REF:
        return ""
    gk = ref_karat_g(14)
    rows = [[f"{w} g" if w > 1 else "1 g", money_ref(gk * w, "USD", 2 if w == 1 else 0),
             f"{money_ref(gk * w * 0.6, 'USD', 2 if w == 1 else 0)} to {money_ref(gk * w * 0.85, 'USD', 2 if w == 1 else 0)}",
             money_ref(gk * w * 1.12 * 1.05, "USD", 2 if w == 1 else 0)] for w in (1, 10, 20, 30)]
    return ('<h2>Gold value, buyer offer and shop price per gram</h2>'
            '<p><strong>A 14K chain has three different prices per gram: the value of its gold, what a buyer pays you for it, and what a shop '
            'charges for a new one.</strong> The gold value is fixed by the spot price. A buyer pays a share of it. A shop adds a making charge '
            'and tax on top, so a new chain costs more per gram than the gold inside it.</p>'
            + tbl(["Weight", "Gold content at the dated spot price", "Buyer offer at 60% to 85% of melt (example)",
                   "New chain, 12% making and 5% tax (example)"], rows, "14K chain price per gram: gold value, example buyer offer and example shop price")
            + '<p>The 60% to 85% range, the 12% making charge and the 5% tax are examples that show the method, not market rates. '
              'Enter the figures from a real quote in the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> to see a shop bill, '
              'or in the <a href="/tools/gold-value-calculator/">gold value calculator</a> to see what your chain holds.</p>')


def _c14_faq_gram():
    from registry import REF, ref_karat_g, money_ref
    base = "One gram of 14K gold contains 0.585 g of pure gold, so it is worth 58.5% of the price of one gram of pure gold. "
    if not REF:
        return base + "The live 14K gold price page shows the current figure per gram in 36 currencies."
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return base + (f"At the spot price of {when}, that is about {money_ref(ref_karat_g(14))} per gram before any buyer's margin. "
                   "The live 14K gold price page shows the current figure in 36 currencies.")


def _c14_faq_dwt():
    from registry import REF, ref_karat_g, money_ref
    base = ("A pennyweight (dwt) is 1.555 g, the unit many US buyers quote in. Multiply the price of a gram of 14K by 1.555, "
            "or convert your scale reading with a unit converter so every quote is in the same unit. ")
    if not REF:
        return base
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return base + f"At the spot price of {when}, the gold in one pennyweight of 14K is worth about {money_ref(ref_karat_g(14) * _DWT_G)}."


guide("how-much-is-a-14k-gold-chain-worth", "14K Gold Chain Price per Gram: How Much Is It Worth?", "14K chain value",
      "What a 14K gold chain is worth: the price per gram and pennyweight at the dated spot price, melt values for 5 to 50 g, and what buyers really pay.",
      "chain", 7, f'''
<p>{_c14_dated()}</p>
{_c14_price_table()}
<p>A 14K gold chain is worth the value of the pure gold inside it, less what a buyer deducts to refine and resell it. The pure gold part is easy to calculate yourself in under a minute, and knowing it puts you in a far stronger position when you ask for quotes.</p>
{EX}
<h2>The formula</h2>
<p><strong>Melt value = weight in grams × 0.585 × spot price per gram of pure gold.</strong></p>
<p>14K gold is 14 parts gold out of 24. Most 14K jewellery is made to the international <a href="/guides/what-is-585-gold/">585 standard</a>, which means 58.5% pure gold, and that is the figure Gold Tally International uses. The other 41.5% is copper, silver, zinc or nickel, which add strength and colour but carry little value.</p>
<p>Worked example: a 10 gram 14K chain at the example price contains 5.85 g of pure gold. 5.85 × {money(g())} = <strong>{money(melt(10, 14))}</strong>. That is its melt value.</p>
{tbl(["Chain weight", "Pure gold inside", "Melt value (example)"], [[f"{w} g", f"{w*0.585:.3f} g", money(melt(w, 14))] for w in w14], "14K chain melt values")}
<p>Try your own weight in the <a href="/tools/gold-value-calculator/">gold value calculator</a>. It uses the current price and shows the working.</p>
<h2>Step 1: confirm it is 14K</h2>
<p>Look on the clasp, the end rings or a small tag near the clasp. You are looking for <strong>14K</strong>, <strong>14KT</strong>, <strong>14ct</strong> or <strong>585</strong>. A magnifying glass or your phone's camera zoom helps. Marks such as <strong>14K GF</strong>, <strong>14K GP</strong>, <strong>HGE</strong> or <strong>RGP</strong> mean gold filled or gold plated: a layer of gold over base metal, worth very little as scrap. In the US, gold filled needs a gold layer of only 1/20 of the metal's weight. <a href="/guides/14k-gold-stamp-meaning/">What a 14K stamp means</a> explains each of these marks and the lowest gold content US rules allow in a piece stamped 14K, and our guide to <a href="/guides/gold-hallmarks-explained/">gold hallmarks</a> covers every other common mark.</p>
<h2>Step 2: weigh it in grams</h2>
<p>A digital kitchen scale that reads to 0.1 g gets you close. A jewellery scale that reads to 0.01 g is better and costs little. Weigh the chain on its own, without a pendant if the pendant is a different karat or carries stones. If your buyer quotes in pennyweight or troy ounces, convert with the <a href="/tools/gold-unit-converter/">unit converter</a> so you compare like with like, or read 14K per gram and per pennyweight beside the other karats in the <a href="/gold-price/usd/#per-gram">US gold price per gram table</a>.</p>
<h2>Why buyers pay less than melt value</h2>
<p>A buyer has to send your chain to a refiner, wait for settlement and earn a living, so they pay a percentage of melt value. Refiners and dealers who buy in bulk tend to pay a higher share than pawnbrokers, jewellery shops and mail-in services. The percentage varies widely between buyers and over time, which is why the only useful question to ask is: <em>what percentage of melt value do you pay for 14K?</em></p>
<p>Once you know the melt value, every quote becomes easy to judge. If a buyer offers {money(melt(10, 14) * 0.6, dp=0)} for the 10 g chain above, they are paying about 60% of melt. Another buyer offering {money(melt(10, 14) * 0.85, dp=0)} is paying about 85%.</p>
<h2>What lowers the value</h2>
<ul><li><strong>Hollow links.</strong> Hollow rope and box chains look heavy but weigh less. Value follows weight, not size.</li>
<li><strong>Steel springs in clasps.</strong> Spring-ring clasps contain a small steel spring. Serious buyers deduct a fraction of a gram.</li>
<li><strong>Mixed karats.</strong> A 10K clasp on a 14K chain is common in some markets. Buyers may grade the whole piece at the lower karat unless you point it out. Our page on <a href="/guides/10k-gold-worth/">whether 10k gold is worth anything</a> shows how much less gold a 10K part holds.</li>
<li><strong>Solder and repairs.</strong> Low karat solder in old repairs can pull an assay result down slightly.</li></ul>
<h2>What can raise the value</h2>
<p>Some chains are worth more than melt. Pieces from well-known designers, antique chains with collectable work, and chains in excellent condition can sell for more through resale jewellers, consignment or auction. If a piece is signed or unusual, get a resale quote before you accept a scrap price.</p>
<h2>Getting the best price</h2>
<ol class="steps-list"><li>Calculate the melt value at today's price before you leave home.</li>
<li>Ask at least three buyers what percentage of melt they pay for 14K.</li>
<li>Watch your chain being weighed on a scale you can read, in grams.</li>
<li>Get the offer in writing, with weight, karat and price per gram shown.</li></ol>
<p>Our step-by-step guide on <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a> covers each of these in more detail, and <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">how to get the best price selling gold jewellery</a> shows how to compare offers from different kinds of buyer.</p>''',
      faqs=[("How much is 1 gram of 14K gold worth?", _c14_faq_gram()),
            ("How much is 14K gold worth per pennyweight?", _c14_faq_dwt()),
            ("Why does a new 14K chain cost more per gram than its gold value?", "A shop adds a making charge for the work and then tax on the gold value plus the making charge, so the price per gram of a new chain is above the value of its gold. When you sell, a buyer values only the gold, so the making charge and tax are not paid back. The worked example in our jewellery price calculator shows each line of the bill."),
            ("Is a chain stamped 585 the same as 14K?", "Yes. 585 means 585 parts gold per 1,000, or 58.5%. It is the European way of marking 14K gold."),
            ("Will a pawn shop pay the melt value?", "Rarely. A pawn shop or any buyer needs a margin to cover refining and risk, so offers are below melt value. Knowing the melt value lets you see exactly what share you are being offered."),
            ("Does a 14K GF chain have scrap value?", "Very little. GF means gold filled: a thin layer of gold bonded to a base metal core. The gold content is a small fraction of the total weight.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/karat-purity-converter/", "Karat and Purity")],
      keyfigs=[("14K purity", "58.5%"), ("Hallmark", "585"), ("10 g of 14K, example price", money(melt(10, 14)))],
      updated="2026-12-29",
      sources=[("NIST Handbook 44 (2026), Appendix C: General Tables of Units of Measurement (pennyweight = 24 grains, grain = 64.79891 mg)", "https://www.nist.gov/document/2026-nist-handbook-44-appendix-c"),
               ("eCFR: 16 CFR 23.3, misrepresentation as to gold content (gold filled, rolled gold plate, electroplate)", "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-23/section-23.3")])

# 2 ---------------------------------------------------------------
def _k22v24_dated():
    """Dated 22K and 24K price per gram side by side (A41, queue row 61) from the reference spot price and the dated
    exchange-rate snapshot; plain fallback without them. Only currencies with a dated rate are shown."""
    from registry import REF, REF_FX, ref_has, money_ref, ref_karat_g
    if not REF:
        return ('<p>For today\'s figures in your currency, see the live <a href="/gold-price/24k/">24K gold price</a> and '
                '<a href="/gold-price/22k/">22K gold price</a> per gram.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    g24, g22 = ref_karat_g(24), ref_karat_g(22)
    rows = [[c, money_ref(g24, c, 2 if c in ("USD", "GBP", "EUR", "AED", "SAR") else 0), money_ref(g22, c, 2 if c in ("USD", "GBP", "EUR", "AED", "SAR") else 0),
             money_ref(10 * (g24 - g22), c, 0)]
            for c in ("USD", "INR", "PKR", "BDT", "AED", "SAR", "GBP") if ref_has(c)]
    fx = f" and exchange rates of {REF_FX['updated'].strftime('%d %B %Y').lstrip('0')}" if REF_FX and len(rows) > 1 else ""
    return (f'<p>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), the gold in 1 gram of 24K was worth '
            f'{money_ref(g24)} and in 1 gram of 22K {money_ref(g22)}, a gap of {money_ref(g24 - g22)} per gram. Melt values before making charges, '
            'premiums or tax, at that spot price' + fx + ':</p>'
            + tbl(["Currency", "24K per gram", "22K per gram", "Gap on 10 g"], rows, "22K and 24K gold value per gram at the dated spot price")
            + '<p>Live figures: <a href="/gold-price/24k/">24K gold price today</a> and <a href="/gold-price/22k/">22K gold price today</a>.</p>')


def _k22v24_faq_gap():
    from registry import REF, money_ref, ref_karat_g
    base = ("22K holds 8.33% less gold than 24K, so its metal value per gram is about 8.3% lower. Put the other way, a gram of 24K is worth "
            "about 9.1% more than a gram of 22K. Jewellery prices add making charges and tax on top, so shop prices can differ by more or less than this.")
    if not REF:
        return base
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return base + f" At the spot price of {when} the gap was about {money_ref(ref_karat_g(24) - ref_karat_g(22))} per gram."


guide("22k-vs-24k-gold", "22K vs 24K Gold: Difference in Price per Gram and Purity", "22K vs 24K",
      "22K vs 24K gold: 91.67% against 99.9% gold, the value of a gram of each today in 7 currencies, strength, colour, resale, and which suits jewellery or saving.",
      "karat", 6, f'''
<p><strong>24K gold (999) is purer and is the usual form for bars and coins held as savings; 22K gold (916) is 91.67% gold, harder, and the standard for jewellery worn every day.</strong> One gram of 22K is worth 91.67% of a gram of 24K. Choose by use: 24K to hold gold at close to the market price, 22K for bangles, chains and bridal sets that must keep their shape.</p>
{_k22v24_dated()}
{EX}
<p>24K gold is as pure as gold gets in everyday trade. 22K gold is 22 parts gold to 2 parts other metals. That small difference changes how the gold wears, how it looks and what you pay per gram. For every karat from 24K down to 9K side by side, see <a href="/guides/gold-karats-explained/">gold karats explained</a>.</p>
{tbl(["", "24K", "22K"], [["Gold content", "99.5% to 99.99%", "91.6% to 91.67%"], ["Hallmark", "995, 999 or 999.9", "916"], ["Hardness", "Soft, scratches and bends easily", "Harder, holds shape and settings"],
                          ["Colour", "Deep, rich yellow", "Warm yellow, a shade lighter"], ["Typical use", "Bars, coins, some plain jewellery", "Everyday and bridal jewellery in South Asia and the Gulf"],
                          ["Price per gram (example)", money(g(24)), money(g(22))]], "22K and 24K compared")}
<h2>Purity and price</h2>
<p>22K gold contains 91.67% pure gold, so one gram of 22K is worth 91.67% of a gram of 24K. At the example price that is {money(g(22))} against {money(g(24))}, a difference of {money(g(24) - g(22))} per gram. On a 20 gram bangle the metal difference is {money(20 * (g(24) - g(22)))}. Gold Tally International calculates 24K at full purity, because pure gold bars and coins are sold as 999 or finer and priced from the spot price.</p>
<h2>How shops price 22K against 24K</h2>
<p>In theory a gram of 22K costs 91.67% of a gram of 24K. Published rate sets show that this holds in some markets and not in others, so compare on gold content, not on the posted 22K rate alone.</p>
{tbl(["Market and rate", "Date", "24K per gram", "22K per gram", "22K as a share of 24K"], [
    ["India: IBJA benchmark, 999 and 916", "11 December 2026", "₹12,916", "₹11,831", "91.6%"],
    ["Dubai: retail rates reported by Angel One", "15 December 2026", "AED 443.00", "AED 410.00", "92.6%"]],
    "Dated 22K and 24K rates per gram in India and Dubai, before making charges and tax")}
<p>The India Bullion and Jewellers Association (IBJA) rate for 916 gold was exactly 91.6% of its 999 rate, so the Indian benchmark follows the gold content. In Dubai the 22K rate was 92.6% of the 24K rate. At the 24K rate, the gold in a gram of 22K was worth AED 406.08 (443.00 × 22 ÷ 24), so the posted 22K rate was about AED 3.92 a gram above its gold content. The 21K and 18K rates that day sat above their gold content too: AED 393.25 against AED 387.63, and AED 337.00 against AED 332.25. These are dated records, not today's prices; for a current figure see the <a href="/gold-price/aed/">gold price in the UAE</a> and the <a href="/gold-price/inr/">gold price in India</a>. To check any shop's 22K rate, multiply its 24K rate by 0.9167 with the <a href="/tools/karat-purity-converter/">karat and purity converter</a>. The <a href="/guides/916-gold-rate-today/">916 gold rate today</a> page sets the latest Dubai, Saudi and Kerala 22K boards against the world value of the gold. A board can also sit below the gold content: on 22 December 2026 the Joyalukkas board in Riyadh priced 22K at SAR 412 a gram against SAR 451 for 24K, 91.4% rather than 91.67%, which our <a href="/guides/gold-rate-in-riyadh-today/">gold rate in Riyadh</a> page sets beside the spot value.</p>
<h2>Is 24K gold always 999?</h2>
<p>No. "24K" is used for several fineness marks, and the difference is small but real. The London Bullion Market Association (LBMA) sets the minimum fineness of a Good Delivery gold bar, the large bar traded between banks, at 995.0 parts per thousand, with 350 to 430 fine troy ounces of gold in each bar (about 10.9 to 13.4 kg). The Bureau of Indian Standards hallmarks gold under IS 1417:2016 in the grades 9K375, 14K585, 18K750, 20K833, 22K916, 23K958 and 24KS995; 9K was added in July 2025. Retail bars and coins are often stamped 999 or 999.9.</p>
{tbl(["Mark", "Gold per 1,000 parts", "Where you see it"], [
    ["995", "995.0", "LBMA Good Delivery minimum for large bars; the BIS 24KS grade"],
    ["999", "999.0", "Many retail bars and coins; the IBJA 999 rate in India"],
    ["999.9", "999.9", "Many minted bars and bullion coins"],
    ["916", "916.0 (22 ÷ 24 is 916.7)", "22K jewellery: BIS 22K916, UK 916 standard"]],
    "Fineness marks used for 24K and 22K gold")}
<p>A gram stamped 999.9 holds 4.9 milligrams more gold than a gram stamped 995, about 0.5%. When two 24K prices differ, check the fineness before you compare.</p>
<h2>Pure gold in common weights</h2>
<p>The table shows how much pure gold is in common weights at 24K (999) and 22K (916). A tola is 11.6638 g and a vori (bhori) is 11.664 g, so the tola row also serves for 1 vori; see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>.</p>
{tbl(["Weight", "Grams", "Pure gold at 999", "Pure gold at 916", "Difference"], [
    [n, f"{w:,.4f}".rstrip("0").rstrip("."), f"{w * 0.999:,.3f} g", f"{w * 0.916:,.3f} g", f"{w * 0.083:,.3f} g"]
    for n, w in (("1 gram", 1.0), ("10 grams", 10.0), ("1 tola", 11.6638), ("1 troy ounce", 31.1035), ("100 grams", 100.0))],
    "Pure gold in common weights of 24K (999) and 22K (916) gold")}
<h2>Strength and wear</h2>
<p>Pure gold is soft. A 24K ring can pick up scratches and lose its shape with daily wear, and stones are harder to hold securely. The 8.33% of copper, silver or zinc in 22K gold makes it noticeably harder while keeping a deep colour. That is why 22K is the standard for bangles, necklaces and bridal sets across India, Pakistan, Bangladesh and much of the Gulf, while 21K is also widely sold in Saudi Arabia, Egypt and the wider Middle East (see <a href="/guides/21k-gold-explained/">21K gold explained</a>).</p>
<h2>Colour</h2>
<p>24K has the deepest yellow. 22K is close, with a touch more warmth from copper. The difference is easy to see side by side and hard to see on its own. Lower karats such as 18K and 14K look paler, or white or rose when alloyed for that purpose; <a href="/guides/18k-vs-14k-gold/">18K vs 14K gold</a> compares the two.</p>
<h2>Which is better for saving?</h2>
<p>For gold held mainly as savings, 24K bars and coins cost less to buy and sell than jewellery. You pay a small premium over spot instead of the making charges that come with jewellery, and when you sell, buyers price bullion close to spot. Jewellery is valued on its gold content when sold back, and the making charge and tax you paid are not usually recovered. Our <a href="/guides/how-jewellery-prices-are-calculated/">guide to jewellery prices</a> shows how large that difference can be.</p>
<h2>Which is better for jewellery?</h2>
<p>For pieces you plan to wear often, 22K balances colour and durability. For delicate designs or pieces with stones, 18K is stronger again. 24K jewellery suits occasional wear and gifts where purity matters most. Pieces sold as gold plated, gold filled or vermeil contain only a thin layer of gold, so they are not priced by karat at all: see <a href="/guides/gold-plated-vs-gold-filled-vs-vermeil/">gold plated vs gold filled vs vermeil</a>.</p>
<h2>How to check what you are buying</h2>
<p>Look for the hallmark. In India, a hallmark since 1 July 2021 has three marks: the BIS logo, the purity (22K916 for 22K) and a six-digit alphanumeric HUID code unique to the piece. In the Gulf and many other markets you will see 916 or 22K; <a href="/guides/what-is-916-gold/">what is 916 gold</a> explains the mark. Bars and coins are stamped 999 or 999.9 along with the refiner's mark and, on most bars, the weight. See <a href="/guides/gold-hallmarks-explained/">what hallmarks mean</a>.</p>''',
      faqs=[("How much cheaper is 22K gold than 24K?", _k22v24_faq_gap()),
            ("Is 22K gold real gold?", "Yes. 22K gold is 91.67% pure gold, alloyed with small amounts of other metals for strength. It is solid gold, not plated."),
            ("Does 22K or 24K gold sell back better?", "Both are bought back on their pure gold content. 24K bars and coins usually lose less of their purchase price, because jewellery buyers do not refund the making charges and tax paid on 22K jewellery."),
            ("Is 22K or 24K better for investment?", "Gold Tally International does not recommend investments. As a fact, 24K bars and coins carry a small premium over spot while 22K jewellery carries making charges that are not recovered on sale. A licensed adviser can help with a personal decision."),
            ("Is 24K gold 999 or 995?", "Both are sold as 24K. The LBMA Good Delivery minimum for large bars is 995.0, the Bureau of Indian Standards hallmarks 24K as 24KS995, and many retail bars and coins are 999 or 999.9. A gram of 999.9 holds about 0.5% more gold than a gram of 995."),
            ("Why is 22K in Dubai more than 91.67% of the 24K price?", "Dubai retail rates are posted for each karat. On 15 December 2026 the 22K rate was AED 410.00 against AED 443.00 for 24K, 92.6% rather than 91.67%, so the 22K gram cost about AED 3.92 more than its gold content at the 24K rate. In India the IBJA 916 rate is 91.6% of its 999 rate."),
            ("What is 916 gold?", "916 is the hallmark for 22K gold: 916 parts gold per 1,000, or 91.6% to 91.67% depending on the standard used.")],
      tools=[("/tools/karat-purity-converter/", "Karat and Purity"), ("/gold-price/", "Live Gold Price"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[("22K purity", "91.6% to 91.67%"), ("24K purity", "99.5% to 99.99%"), ("22K hallmark", "916")],
      sources=[("MeltValue: Gold rate in Riyadh (as of 22 December 2026, 8 pm Riyadh time; Joyalukkas Saudi Arabia board)", "https://meltvalue.com/sa/gold-rate/riyadh.md"),
               ("UK Hallmarking Act 1973, Schedule 2: standards of fineness (916 for 22 carat, 999 and 990)", "https://www.legislation.gov.uk/ukpga/1973/43/schedules"),
               ("Bureau of Indian Standards: hallmarking FAQ (IS 1417 grades 22K916 and 24K, HUID)", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq"),
               ("LBMA: Good Delivery Rules, technical specifications for gold bars (minimum fineness 995.0)", "https://www.lbma.org.uk/publications/good-delivery-rules/technical-specifications"),
               ("Goodreturns: IBJA rates for 999, 995, 916, 750 and 585 gold (11 December 2026)", "https://www.goodreturns.in/gold/massive-rs-39-800-drop-in-24k-gold-check-todays-gold-rates-at-ibja-joyalukkas-malabar-and-kalyan-1553061.html"),
               ("Angel One: Dubai gold rate, 24K at AED 443.00 a gram (15 December 2026)", "https://www.angelone.in/news/commodities/dubai-gold-rate-today-24-carat-gold-hold-steady-at-aed-443-00-per-gram-on-december-15-2026"),
               ("Business Standard: 9 carat gold gets BIS hallmarking approval (21 July 2025)", "https://www.business-standard.com/india-news/9-carat-gold-gets-bis-hallmarking-approval-affordable-jewellery-125072100728_1.html")],
      updated="2026-12-19",
      corrections=[("2026-12-19", "The list of BIS gold hallmark grades left out 9K375, which BIS added in July 2025. It now names all seven grades.")])

# 3 ---------------------------------------------------------------
def _hallmark_value():
    """Dated value of 1 gram at the common fineness marks (A41, queue row 35), from the reference spot price; plain fallback without it."""
    from registry import ref_has, ref_karat_g, money_ref, REF
    if not ref_has("USD"):
        return ('To turn a mark into money, multiply the weight in grams by the purity and by today\'s price of pure gold per gram: see the live '
                '<a href="/gold-price/18k/">18K</a> and <a href="/gold-price/14k/">14K gold price</a> per gram.')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return (f'At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), 1 gram of 585 gold holds {money_ref(ref_karat_g(14))} of gold, '
            f'750 holds {money_ref(ref_karat_g(18))}, 916 holds {money_ref(ref_karat_g(22))} and 999 holds {money_ref(ref_karat_g(24))}. '
            'These are melt values before any buyer\'s margin; see the live <a href="/gold-price/18k/">18K</a> and <a href="/gold-price/14k/">14K gold price</a> in your currency.')


guide("gold-hallmarks-explained", "Gold Stamp Numbers: What 375, 585, 750, 916 and 999 Mean", "Gold hallmarks",
      "What the number stamped on gold means: 375 is 9K, 585 14K, 750 18K, 916 22K, 999 24K. Chart from 417 to 999.9, plus UK, BIS, US, Gulf and plated marks.",
      "mark", 7, f'''
<p><strong>The number stamped on gold is its purity in parts per 1,000: 375 is 9K, 417 is 10K, 585 is 14K, 750 is 18K, 875 is 21K, 916 is 22K and 999 is 24K.</strong> A karat mark such as 14K or 18ct says the same thing in karats. {_hallmark_value()}</p>
<p>A full hallmark adds marks from an independent assay office or national scheme, which differ by country and are explained below. Marks such as GP, GF or HGE mean the piece is plated or filled, not solid gold.</p>
{tbl(["Mark", "Karat", "Pure gold", "Common in"], [["375", "9K", "37.5%", "United Kingdom, Ireland, Australia"], ["417", "10K", "41.7%", "United States, Canada"],
                                               ["500", "12K", "50%", "Old UK pieces (legal standard 1854 to 1932)"],
                                               ["583", "14K", "58.33%", "Older 14K pieces (the exact value of 14 ÷ 24)"],
                                               ["585", "14K", "58.5%", "Worldwide"], ["625", "15K", "62.5%", "Old UK pieces (legal standard 1854 to 1932)"],
                                               ["666 or 667", "16K", "66.67%", "Rare; not a UK or Indian hallmark standard"],
                                               ["750", "18K", "75%", "Worldwide, fine jewellery"], ["833", "20K", "83.33%", "India (hallmark grade since 1 June 2022)"], ["875", "21K", "87.5%", "Gulf states, Egypt"],
                                               ["916", "22K", "91.6% to 91.67%", "India, Pakistan, Bangladesh, Gulf"], ["958", "23K", "95.83%", "India (hallmark grade since 1 June 2022)"],
                                               ["999", "24K", "99.9%", "Bars, coins, some jewellery"], ["999.9", "24K", "99.99%", "Investment bars and coins"]], "Gold fineness marks")}
<h2>How to work out the number for any karat</h2>
<p>Divide the karat by 24 and multiply by 1,000. 14K is 14 ÷ 24 = 0.5833, so 583; 16K is 16 ÷ 24 = 0.6667, so 666 or 667; 20K is 833 and 23K is 958. The same karat to purity figures are listed on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>
<h2>Why 583 and 585 both mean 14K</h2>
<p>583 is the exact value of 14 ÷ 24, rounded down. 585 is the 14K figure in the UK hallmarking standards and in India's standard IS 1417, and it is rounded up. A fineness mark is a minimum, so a piece stamped 585 holds at least 58.5% gold and is never below 14/24. Both marks describe 14K gold; the difference is 1.7 parts per 1,000, about 0.02 grams on a 10 gram chain. 583 is mostly seen on older pieces. Our guide to <a href="/guides/what-is-585-gold/">585 gold</a> shows where the mark is used and what it is worth per gram.</p>
<h2>What is 625 gold, and what number is on 16K gold?</h2>
<p>625 is 15 carat gold, 62.5% pure. The United Kingdom introduced 15, 12 and 9 carat standards in 1854 and cancelled the 15 and 12 carat standards by an Order in Council in 1932, replacing them with 14 carat, according to the Goldsmiths' Company Assay Office in London. A UK piece hallmarked as 15 or 12 carat gold was therefore made before 1932. 16K works out to 666 or 667 (66.67% gold). It is not one of the UK legal standards (375, 585, 750, 916.6, 990 and 999) or one of India's hallmarking grades, so you will rarely see it; have such a piece tested before you rely on the stamp.</p>
<h2>833 and 958: India's 20K and 23K grades</h2>
<p>India added 20, 23 and 24 carat gold to mandatory hallmarking from 1 June 2022 under the Hallmarking of Gold Jewellery and Gold Artefacts (Amendment) Order, 2022, according to the Ministry of Consumer Affairs. 20K is 83.33% gold (833) and 23K is 95.83% gold (958). These sit alongside the 14K, 18K and 22K grades and the 9K grade added in 2025.</p>
<p>The <a href="/tools/karat-purity-converter/">karat and purity converter</a> turns any of these marks into a value per gram at today's price, and the <a href="/guides/gold-karats-explained/">gold karat chart</a> compares every karat from 24K to 9K. If your piece is stamped 417, see <a href="/guides/10k-gold-worth/">what 10k gold is worth</a>.</p>
<h2>Karat marks</h2>
<p>Alongside or instead of the fineness number you may see a karat mark: 14K, 14KT, 18ct or 22K. "K" and "KT" are common in North America, Asia and the Gulf; "ct" is common in the United Kingdom and Australia. Karat marks alone are applied by the maker. Many countries also have an independent testing system that adds its own marks.</p>
<h2>United Kingdom</h2>
<p>UK hallmarking is among the oldest systems in the world. Under the Hallmarking Act 1973, gold items weighing 1 gram or more must be hallmarked by one of the four assay offices (London, Birmingham, Sheffield and Edinburgh) before they can be described as gold; items under 1 gram are exempt. The approved gold standards are 375, 585, 750, 916.6, 990 and 999. A full UK hallmark has three compulsory parts:</p>
<ul><li><strong>Sponsor's mark</strong>: the initials of the maker or importer, inside a shield.</li>
<li><strong>Fineness mark</strong>: the purity number, such as 375, 585 or 750.</li>
<li><strong>Assay office mark</strong>: a leopard's head for London, an anchor for Birmingham, a rose for Sheffield and a castle for Edinburgh.</li></ul>
<p>A date letter, a traditional fineness symbol and a Convention mark are optional extras. Dealers in the UK must display the official Dealer's Notice that explains these marks.</p>
{diagram("gold-hallmark-parts", "Schematic of a full UK gold hallmark: sponsor's mark ABC in a shield, fineness mark 750, assay office symbol and an optional date letter", "The parts of a full UK gold hallmark: sponsor's mark, fineness mark and assay office mark are compulsory, the date letter is optional. Schematic drawing; the initials and letter are examples.")}
<h2>India</h2>
<p>Hallmarked gold jewellery in India is certified under the Bureau of Indian Standards (BIS) scheme. The mark has three parts: the BIS logo, the purity grade (for example 22K916 or 18K750), and a six-digit alphanumeric HUID code unique to the piece. Since 1 April 2023, hallmarked gold jewellery may only be sold with a HUID, and hallmarking is compulsory in a list of districts that the government extends every few months: 380 districts from 2 March 2026 according to the Ministry of Consumer Affairs, and 392 in the Bureau of Indian Standards' phase-wise list after the order of 3 August 2026. 9K (375) was added to the hallmarking grades in July 2025. You can check a HUID with "Verify HUID" in the official BIS Care app before you buy; our guide on <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark and HUID</a> shows each step.</p>
<p>In Sri Lanka hallmarking is voluntary. The National Gem and Jewellery Authority Act of 1993 lets the authority hallmark locally made jewellery at the maker's request (section 14(1)(k)), and the Hallmarking Convention lists one assay office for the country, the Sri Lankan Assay Office at 260 Lake Drive Mawatha, Colombo 05. Most Colombo jewellery is made to the 22 carat (916) standard; the <a href="/guides/gold-rate-in-colombo-today/">gold rate in Colombo today</a> covers the assay office and the city's Sea Street jewellers.</p>
<h2>United States and Canada</h2>
<p>There is no compulsory independent hallmarking in the United States. Makers stamp a quality mark such as 14K or 585. The Federal Trade Commission's Jewelry Guides (16 CFR 23.3) say gold may only be described as "gold" with a correct karat designation, such as 14 Karat or 14K, and federal law requires a karat mark to be accompanied by the registered trademark of the company responsible for it. Canada has a similar framework under its Precious Metals Marking Act.</p>
<h2>The Gulf and the wider Middle East</h2>
<p>Jewellery in the Gulf is commonly stamped 875 for 21K, 916 for 22K and 750 for 18K, often with the mark of the national testing laboratory or the maker. <a href="/guides/21k-gold-explained/">21K gold explained</a> sets out the 875 standards in Saudi Arabia and the UAE, and <a href="/guides/what-is-916-gold/">what is 916 gold</a> covers the 22K mark. In Kuwait every piece offered for sale must carry the Ministry of Commerce and Industry's purity stamp and unstamped gold is confiscated in inspections (<a href="/guides/how-to-buy-gold-in-kuwait/">how to buy gold in Kuwait</a>); in Oman the law bars shops from selling gold without the Omani stamp or a recognised foreign one (<a href="/guides/how-to-buy-gold-in-oman/">how to buy gold in Oman</a>). In Saudi Arabia, Okaz reported on 19 January 2024 that Ministry of Commerce inspectors made 1,797 inspection rounds of gold markets and outlets in the second quarter of 2023 and recorded 272 violations, among them pieces without the hallmark stamp; our <a href="/guides/gold-rate-in-jeddah-today/">gold rate in Jeddah</a> page sets out the penalties under the Precious Metals and Precious Stones Law. If a seller cannot tell you the purity, or the piece carries no stamp at all, ask for it to be tested before you pay.</p>
<h2>International Convention marks</h2>
<p>Countries that have signed the Hallmarking Convention recognise a Common Control Mark: a pair of scales with the fineness number between them. Items carrying it can be sold in member states without retesting.</p>
<h2>Marks that mean it is not solid gold</h2>
{tbl(["Mark", "Meaning"], [["GP, GEP", "Gold plated or gold electroplated: a very thin layer of gold over base metal"], ["HGE, HGP", "Heavy gold electroplate: a thicker plate, still not solid"],
                          ["GF, 1/20 14K GF", "Gold filled: a gold layer bonded to a base metal core, 1/20 of the weight in the example shown"], ["RGP", "Rolled gold plate: similar to gold filled with a thinner layer"],
                          ["Vermeil", "Gold over sterling silver"], ["925 on a gold-coloured piece", "Sterling silver (92.5% silver), often gold plated: not a gold mark"]], "Non-solid gold marks")}
<h2>A stamp is evidence, not proof</h2>
<p>Stamps can be worn away, and counterfeit stamps exist. Reputable buyers test gold with an electronic tester, acid test or X-ray fluorescence (XRF) analyser. If you are buying a valuable piece without an independent hallmark, ask for a test result or buy from a seller who offers one. Checks you can do yourself are in <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a>.</p>''',
      faqs=[("What number is stamped on real gold?", "There is no single number. Solid gold carries its purity in parts per 1,000, most often 375, 417, 585, 750, 875, 916 or 999, or a karat mark such as 14K or 18ct. A number alone does not prove a piece is real: GP, GF or HGE beside it means plated or filled, 925 means silver, and stamps can be faked, so have a valuable piece tested."),
            ("What does 585 mean on gold?", "585 means 585 parts gold per 1,000, or 58.5% pure gold. It is 14K gold."),
            ("What does 750 mean on gold?", "750 means 750 parts gold per 1,000, or 75% pure gold. It is 18K gold."),
            ("What is the hallmark number for 14 carat gold?", "585, meaning 58.5% gold. Older 14K pieces may be stamped 583, the exact value of 14 divided by 24. Both mean 14K."),
            ("Is 925 stamped jewellery gold?", "No. 925 is the mark for sterling silver, 92.5% silver. A gold-coloured piece stamped 925 is silver with gold plating, valued as silver."),
            ("What does 14K GF mean?", "Gold filled. The item has a layer of 14K gold bonded to a base metal core. It is not solid 14K gold and has little scrap value.")],
      tools=[("/tools/karat-purity-converter/", "Karat and Purity"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("375", "9K, 37.5%"), ("750", "18K, 75%"), ("916", "22K, 91.67%")],
      sources=[("Hallmarking Convention: Sri Lanka country profile (Sri Lankan Assay Office, National Gem and Jewellery Authority)", "https://www.hallmarkingconvention.org/en/country-profile/sri-lanka"),
               ("National Gem and Jewellery Authority Act, 1993 (section 14)", "https://www.srilankalaw.lk/national-gem-and-jewellery-authority-act/"),
               ("Okaz: إنهم يسرقون البريق (19 January 2024; Ministry of Commerce inspections of gold markets, Q2 2023)", "https://www.okaz.com.sa/news/local/2153297"),
               ("British Hallmarking Council: Hallmarking guidance notes, November 2022 (standards, exemption weights, assay offices)", "https://assets.publishing.service.gov.uk/media/63a333b9d3bf7f37654767e0/hallmarking-guidance-notes.pdf"),
               ("The Assay Office London: Dealer's Notice, 2025 (compulsory and optional marks, Common Control Mark)", "https://assayofficelondon.co.uk/media/3205/london-dealers-notice-2025-a4.pdf"),
               ("GOV.UK: Hallmarking, how businesses can comply with the law", "https://www.gov.uk/guidance/hallmarking-how-businesses-can-comply-with-the-law"),
               ("Press Information Bureau, 4 March 2023: six-digit HUID compulsory for sale of hallmarked gold jewellery", "https://pib.gov.in/PressReleasePage.aspx?PRID=1904262"),
               ("Press Information Bureau, 13 March 2026: 7 additional districts in the sixth phase of mandatory hallmarking (380 districts)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2239540&reg=48&lang=2"),
               ("Bureau of Indian Standards: phase-wise coverage of districts under mandatory gold hallmarking (phases to 3 August 2026)", "https://www.bis.gov.in/wp-content/uploads/2026/09/Phase-wise-coverage-of-districts-under-gold-mandatory-hallmarking.pdf"),
               ("Business Standard, 21 July 2025: 9 carat gold gets BIS hallmarking approval", "https://www.business-standard.com/india-news/9-carat-gold-gets-bis-hallmarking-approval-affordable-jewellery-125072100728_1.html"),
               ("eCFR: 16 CFR 23.3, misrepresentation as to gold content", "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-23/section-23.3"),
               ("The Goldsmiths' Company Assay Office: History of Hallmarking (1854 standards, 1932 Order in Council)", "https://www.assayofficelondon.co.uk/about-us/history-of-hallmarking"),
               ("Birmingham Assay Office: 1932, 15 and 12 carat gold discontinued and 14 carat introduced", "https://www.theassayoffice.co.uk/timeline-post/1932/"),
               ("Press Information Bureau, 30 April 2022: second phase of mandatory hallmarking adds 20, 23 and 24 carats from 1 June 2022", "https://pib.gov.in/PressReleasePage.aspx?PRID=1821626"),
               ("Bureau of Indian Standards: IS 1417:2016, gold and gold alloys, fineness and marking", "https://consumerhelpline.gov.in/public/assets/docs/bis/1417.pdf")],
      updated="2026-12-28")

# 4 ---------------------------------------------------------------
def _tola_dated():
    """Dated value of 1 tola, 22K tola and a 10 tola bar (A41, queue row 141, task 202612211735) from the reference spot
    price and the dated exchange-rate snapshot; plain fallback without them. Only currencies with a dated rate are shown."""
    from registry import REF, REF_FX, ref_has, money_ref, ref_karat_g
    if not REF:
        return ('<p>For today\'s price per tola, see the live <a href="/gold-price/pkr/">gold rate in Pakistan</a> (per tola and per 10 grams) '
                'or multiply any price per gram by 11.6638.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    t24, t22 = ref_karat_g(24) * TOLA, ref_karat_g(22) * TOLA
    rows = [[c, money_ref(t24, c, 0), money_ref(t22, c, 0), money_ref(10 * t24, c, 0)]
            for c in ("USD", "PKR", "INR", "NPR", "BDT", "AED") if ref_has(c)]
    fx = f" and exchange rates of {REF_FX['updated'].strftime('%d %B %Y').lstrip('0')}" if REF_FX and len(rows) > 1 else ""
    return (f'<p>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), the gold in 1 tola of 24K was worth '
            f'{money_ref(t24, "USD", 0)} and in 1 tola of 22K {money_ref(t22, "USD", 0)}. These are melt values at that spot price' + fx +
            ', before making charges, premiums or tax. Pakistan and Nepal board rates include local premiums and duties, so they can differ.</p>'
            + tbl(["Currency", "1 tola 24K", "1 tola 22K", "10 tola bar 24K"], rows, "Gold value per tola at the dated spot price"))


def _tola_desc():
    from registry import REF, money_ref, ref_karat_g
    base = "1 tola = 11.6638 grams. Convert tola to grams and back, with masha and ratti, and work out the gold price per tola from the price per gram."
    if not REF:
        return base
    when = REF["updated"].strftime("%d %B").lstrip("0")
    return (f"1 tola = 11.6638 grams. At the {when} spot price, 1 tola of 24K gold was worth {money_ref(ref_karat_g(24) * TOLA, 'USD', 0)}. "
            "Tola to grams tables, 10 tola bar, masha and ratti.")


def _tola_faq():
    from registry import REF, money_ref, ref_karat_g
    base = ("Multiply the price per gram by 11.6638. In Pakistan and Nepal, gold rates are quoted per tola every day; "
            "the gold rate in Pakistan page shows the current rate per tola and per 10 grams.")
    if not REF:
        return base
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    return (f"At the spot price of {when}, the gold in 1 tola of 24K was worth about {money_ref(ref_karat_g(24) * TOLA, 'USD', 0)} and in 1 tola of 22K "
            f"about {money_ref(ref_karat_g(22) * TOLA, 'USD', 0)}, before making charges, premiums or tax. " + base)


tola_rows = [[f"{t} tola", f"{t*TOLA:,.4f} g", money(t * TOLA * g(24)), money(t * TOLA * g(22))] for t in (1, 2, 5, 10, 20, 100)]
gram_rows = [[f"{x:,} g", f"{x/TOLA:.4f} tola"] for x in (1, 5, 8, 10, 50, 100, 1000)]
oz_rows = [[n, f"{gr:,.4f} g", f"{gr/TOLA:,.4f} tola", f"{gr/31.1034768:,.4f} ozt"] for n, gr in
           (("1 tola", TOLA), ("10 tola bar", 10 * TOLA), ("1 troy ounce", 31.1034768), ("100 g bar", 100.0), ("1 kg bar", 1000.0))]
guide("tola-to-grams", "Tola to Grams: 1 Tola = 11.6638 g, Gold Price per Tola", "Tola to grams",
      _tola_desc(),
      "tola", 5, f'''
<p><strong>One tola equals 11.6638 grams.</strong> To convert tola to grams, multiply by 11.6638. To convert grams to tola, divide by 11.6638. A 10 tola bar weighs 116.638 grams.</p>
{_tola_dated()}
<h2>Why a tola is 11.6638 grams</h2>
<p>The tola is defined as 180 grains. The Assam Adoption of Standard Weights Act 1955, for example, sets "the standard tola, being a weight of 180 standard grains" and the seer as 80 tolas, carrying over the British India standard. A grain is exactly 64.79891 milligrams under the international definition published by NIST, so 180 grains is 11.6638038 grams. A troy ounce is 480 grains, so one tola is exactly three eighths of a troy ounce (0.375 ozt).</p>
<h2>Where the tola is used</h2>
<p>The tola remains the everyday unit for gold in Pakistan and Nepal, and it is widely understood in India, Bangladesh (where it is often called a bhori or vori), and among South Asian communities in the Gulf.</p>
<h2>How Pakistan and Nepal quote gold per tola</h2>
<p>Daily gold rates in Pakistan and Nepal are reported per tola, and the trade rounds the tola to 11.664 grams. The table shows two reported rates, with the date of each. They are past market figures that show how the unit is used, not today's prices.</p>
{tbl(["Country", "Reported rate", "Date", "Tola used"], [
    ["Pakistan", "Rs443,762 per tola and Rs380,454 per 10 grams (All-Pakistan Gems and Jewellers Sarafa Association, reported by Business Recorder)", "8 December 2025", "443,762 ÷ 380,454 × 10 = 11.664 g"],
    ["Nepal", "Rs260,900 per tola (reported by The Kathmandu Post)", "18 November 2026", "11.664 g, as the report states"]], "Reported gold rates per tola")}
<p>The Pakistan pair is a useful check: dividing the tola rate by the 10 gram rate gives 1.1664, so the association's tola is 11.664 grams. When you see a rate per tola and want the rate per gram, divide by 11.664 for these markets, or by 11.6638 for the exact figure. The difference is about 2 parts in 100,000: on the Pakistan rate above it is under a rupee per gram, or about Rs6.5 per 10 grams. Live rates are on the <a href="/gold-price/pkr/">gold price in Pakistan</a> and <a href="/gold-price/npr/">gold price in Nepal</a> pages. The rate Nepali shops actually charge per tola is set each trading day by the gold dealers' federation and sits above the world price; the <a href="/guides/gold-rate-in-kathmandu-today/">gold rate in Kathmandu</a> page lists the December 2026 rates for fine and tejabi gold.</p>
{tbl(["Tola", "Grams", "24K value (example)", "22K value (example)"], tola_rows, "Tola to grams")}
{tbl(["Grams", "Tola"], gram_rows, "Grams to tola")}
<p>For any other amount, the <a href="/tools/gold-unit-converter/">unit converter</a> handles tola, grams, troy ounces, pennyweight, kilos and tael in one step. For tael, baht, pawn, mithqal and other local units, see <a href="/guides/gold-weight-units-around-the-world/">gold weight units around the world</a>.</p>
<h2>The ten tola bar</h2>
<p>The ten tola bar, often called a TT bar, weighs 116.638 g and is one of the most traded gold bars in Dubai, India and Pakistan. It is usually 999 or 999.9 fine. Its price is close to ten times the 24K price per tola, plus a small premium for the bar itself.</p>
<h2>Tola, troy ounce and metric bars compared</h2>
<p>Bullion is priced per troy ounce worldwide, so it helps to see the tola next to the ounce and the common metric bar sizes. One troy ounce is 31.1034768 grams (480 grains), and one tola is 180 grains, so a tola is exactly 0.375 troy ounce. The <a href="/guides/troy-ounce-vs-ounce/">troy ounce guide</a> explains why the troy ounce differs from the ordinary ounce.</p>
{tbl(["Item", "Grams", "Tola", "Troy ounces"], oz_rows, "Tola, troy ounce and bar sizes compared")}
<h2>Masha and ratti</h2>
<p>Smaller weights still appear on jewellers' receipts in Pakistan and parts of India. Rate sites for Faisalabad, for example, still quote 24K per tola: PakBiz gave Rs 392,000 a tola on 1 January 2027 at 10:13 am Pakistan time, which is about Rs 33,608 per gram; our <a href="/guides/gold-rate-in-faisalabad-today/">gold rate in Faisalabad</a> page explains which of the city's two rates such a figure is. The smaller units work like this:</p>
<ul><li>1 tola = 12 masha, so 1 masha ≈ 0.972 g</li><li>1 masha = 8 ratti, so 1 ratti ≈ 0.1215 g</li></ul>
<p>To turn a weight in grams into tola, masha and ratti, divide by 11.6638, then turn the remainder into masha and ratti. A 25 gram necklace is 2.1434 tola. The 0.1434 tola left over is 1.72 masha (0.1434 × 12), which is 1 masha and 5.8 ratti (0.72 × 8). A receipt would show it as 2 tola, 1 masha and about 6 ratti.</p>
<h2>Price per tola from price per gram</h2>
<p>Multiply the price per gram by 11.6638. At the example price of {money(g())} per gram of 24K gold, one tola costs {money(g() * TOLA)}. For 22K, multiply by 0.9167 as well: {money(g(22) * TOLA)} per tola. Gold Tally International's <a href="/gold-price/pkr/">Pakistan</a> and <a href="/gold-price/inr/">India</a> price pages show per tola and per 10 gram prices side by side.</p>
<h2>Is 1 tola 10 grams?</h2>
<p>No. One tola is 11.6638 grams, and 10 grams is 0.8574 tola. The confusion comes from India, where retail gold rates are usually quoted per 10 grams, a metric unit that took the tola's place in shops. A rate per tola is therefore about 16.6% higher than a rate per 10 grams for the same gold. When you compare rates from different countries, check which unit each one uses.</p>
<h2>Tola, vori and bhori</h2>
<p>In Bangladesh the same weight is called a vori or bhori. The Bangladesh Jewellers Association (BAJUS) prices gold per vori of 11.664 grams, the tola figure rounded to three decimals. Many zakat bodies and shops round further to 11.66 grams. On one tola the difference between 11.6638 and 11.66 grams is under 4 milligrams, but on a 100 tola holding it adds up to 0.38 grams, so use 11.6638 when the exact figure matters. The <a href="/gold-price/bdt/">gold price in Bangladesh</a> page shows the current BAJUS rate per vori, and <a href="/guides/vori-to-gram/">1 vori gold in gram</a> converts vori, ana and rati to grams.</p>
<h2>The tola in zakat</h2>
<p>Some zakat bodies state the gold nisab as 7.5 tola, which is 87.48 grams; many others use 85 grams. Both come from the classical 20 mithqal, rounded differently. If your jewellery is weighed in tola, multiply by 11.6638 to get grams before you compare it with the nisab. Our guide to <a href="/guides/zakat-on-gold-explained/">zakat on gold</a> explains the nisab, the 2.5% rate and how jewellery is treated, and notes where schools of thought differ.</p>''',
      faqs=[("How many grams is 1 tola of gold?", "One tola is 11.6638 grams. Gold rates in Pakistan, Nepal and Bangladesh round it to 11.664 grams."), ("How much is 1 tola of gold worth?", _tola_faq()),
            ("How many tola is 10 grams?", "10 grams is 0.8574 tola."),
            ("Is 1 tola equal to 10 grams?", "No. One tola is 11.6638 grams. Indian shops quote gold per 10 grams, which is 0.8574 tola, so the two rates are not the same."),
            ("How many tola are in 1 kg of gold?", "One kilogram is 85.7353 tola, and a 10 tola bar weighs 116.638 grams."),
            ("Why is a tola 11.6638 grams?", "A tola is defined as 180 grains, and one grain is exactly 64.79891 milligrams. 180 times 64.79891 mg is 11.6638 grams.")],
      tools=[("/tools/gold-unit-converter/", "Unit Converter"), ("/gold-price/pkr/", "Gold rate in Pakistan"), ("/gold-price/inr/", "Gold rate in India")],
      keyfigs=[("1 tola", "11.6638 g"), ("1 troy ounce", "2.6667 tola"), ("10 tola bar", "116.638 g")],
      sources=[("NIST Handbook 44 (2026), Appendix C: General Tables of Units of Measurement (grain = 64.79891 mg)", "https://www.nist.gov/document/2026-nist-handbook-44-appendix-c"),
               ("India Code: The Assam Adoption of Standard Weights Act, 1955 (standard tola of 180 grains, seer of 80 tolas)", "https://www.indiacode.nic.in/bitstream/123456789/14805/1/mdf_the_assam_adoption_of_standard_weights_act%2c_1955._0.pdf"),
               ("National Zakat Foundation: converting bhoris, tolas and voris into grams", "https://nzf.org.uk/knowledge/how-do-you-convert-your-gold-from-bhoris-tolas-and-voris-into-grams/"),
               ("Business Recorder, 8 December 2025: gold price gains Rs1,600 per tola in Pakistan (APGJSA rates per tola and per 10 grams)", "https://www.brecorder.com/news/40396314/gold-price-gains-rs1600-per-tola-in-pakistan"),
               ("The Kathmandu Post, 19 November 2026: gold price slides by Rs78,400 a tola in 10 months (1 tola = 11.664 g)", "https://kathmandupost.com/money/2026/11/19/gold-cheaper-by-rs78-400-a-tola-in-10-months"),
               ("PakBiz: Gold rate in Faisalabad today (1 January 2027, 10:13 am PKT)", "https://pakbiz.com/gold-rate/faisalabad/")],
      updated="2026-12-21")

# 5 ---------------------------------------------------------------
jw = 20; jr = g(22); jg = jw * jr; jm = jg * 0.12; js = jg + jm; jt = js * 0.05


def _jp_dated(faq=False):
    """Dated 10 g 22K bill from the reference spot price (A41, queue row 48); plain fallback without it."""
    from registry import REF, ref_karat_g, money_ref
    if not REF:
        return ("" if not faq else "Multiply the weight by the shop's rate for the karat, add the making charge, then add tax on the total. "
                "The live 22K gold price page shows today's rate per gram in 36 currencies.")
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    gv = ref_karat_g(22) * 10; mk = gv * 0.12; tx = (gv + mk) * 0.05
    line = (f"At the spot price of {when}, the gold in 10 g of 22K is worth about {money_ref(gv, 'USD', 0)}. With an example 12% making charge "
            f"({money_ref(mk, 'USD', 0)}) and an example 5% tax on the total ({money_ref(tx, 'USD', 0)}), the bill comes to about "
            f"{money_ref(gv + mk + tx, 'USD', 0)}, or {(1.12 * 1.05 - 1) * 100:.1f}% above the gold value.")
    if faq:
        return "Multiply the weight by the shop's rate for the karat, add the making charge, then add tax on the total. " + line
    return f'<p>{line} The live <a href="/gold-price/22k/">22K gold price</a> shows the current rate per gram in your currency.</p>'


guide("how-jewellery-prices-are-calculated", "How Gold Jewellery Price Is Calculated: Formula and Example", "Jewellery prices",
      "How a gold jewellery price is calculated: the formula (weight × rate + making + stones + tax), a dated 10 g 22K bill, tax by country and resale value.",
      "bill", 7, EX + f'''
<p><strong>Gold jewellery price = (net gold weight × the day's rate for the karat) + making charge + stones and other charges + tax.</strong> Only the first part is gold. Making charges, stones and tax are what you pay to own the piece, and a buyer does not pay them back when you sell.</p>
{_jp_dated()}
<h2>1. The gold value</h2>
<p>Shops display a daily rate per gram (or per 10 grams, or per tola) for each karat. Multiply it by the net weight of gold in the piece. If the piece has stones, the gold weight should be the gross weight minus the stone weight, and a good bill shows both. The same sum tells you what a piece you already own contains: see <a href="/guides/how-to-calculate-gold-value-at-home/">how to calculate gold value at home</a>, or the worked example in <a href="/guides/how-much-is-a-14k-gold-chain-worth/">how much a 14K gold chain is worth</a>.</p>
<h2>2. The making charge</h2>
<p>The making charge pays for design, labour and the shop's margin. It comes in three common forms:</p>
<ul><li><strong>Percentage of gold value</strong>, common in India and the Gulf. Machine-made chains sit at the low end; handmade and intricate pieces cost more.</li>
<li><strong>Fixed amount per gram</strong>, common in Dubai and Pakistan, and easy to compare between shops.</li>
<li><strong>A flat price</strong> for the whole piece.</li></ul>
<p>Some shops in India also add <strong>wastage</strong> or <strong>value addition</strong>: a percentage of gold said to be lost in manufacturing. Treat it as part of the making charge and add the two together when comparing shops. Our guide to <a href="/guides/gold-making-charges-explained/">gold making charges</a> shows how to turn each form into one comparable figure. In Saudi Arabia the charge is usually quoted per gram: a House of Saud buying guide (18 April 2026) puts it at typically SAR 5 to 30 a gram and says souq shops will usually negotiate on it, while mall prices are more often fixed. Our <a href="/guides/gold-rate-in-riyadh-today/">gold rate in Riyadh</a> page works through a 15 g 21K bill with 15% VAT on both the gold and the making charge.</p>
<h2>3. Stones and other charges</h2>
<p>Diamonds, gemstones and certification are priced separately. A hallmarking fee may also appear. None of these are gold, and stones in particular are rarely bought back at the price you paid.</p>
<h2>4. Tax</h2>
<p>Tax is charged on the whole price of the piece, so the making charge is taxed too. In India the GST sectoral FAQ says GST is payable at 3% of the total transaction value of jewellery, whether the making charge is shown separately or not. Investment gold is often taxed differently, or not at all.</p>
{tbl(["Country", "Tax on gold jewellery", "Investment gold or other rule", "Official source"], [
    ["India", "3% GST on the total value, making charge included", "When you give your own gold to a registered job worker to make a piece, GST is 5% on the job charges only", "GST sectoral FAQ, Gems and Jewellery, Q7 and Q8"],
    ["United Arab Emirates", "5% VAT", "0% for gold over 99% pure and tradable in global markets", "UAE government portal, VAT by sector"],
    ["Saudi Arabia", "15% VAT", "0% for gold, silver and platinum of at least 99% purity tradable on the international bullion market", "ZATCA guideline for the investment metals sector"],
    ["United Kingdom", "20% VAT (standard rate)", "Exempt for bars and wafers of at least 995 fineness and qualifying coins", "GOV.UK VAT rates; HMRC VAT Notice 701/21"],
    ["United States", "Sales tax set by each state", "Depends on the state", "Your state's revenue department"]], "Tax on gold jewellery and investment gold by country")}
<p>Rates change, so confirm the current rate before a large purchase. Visitors to the UAE can claim most of the VAT back when they leave: see <a href="/guides/how-to-buy-gold-in-dubai/">how to buy gold in Dubai</a>. Our guide to <a href="/guides/gold-making-charges-explained/">gold making charges</a> covers the Indian GST rule in more detail.</p>
<h2>A worked example</h2>
<p>A {jw} g 22K necklace in a shop charging 12% making and 5% VAT, at the example 22K rate of {money(jr)} per gram:</p>
{tbl(["Line", "Working", "Amount"], [["Gold value", f"{jw} g × {money(jr)}", money(jg)], ["Making charge", "12% of gold value", money(jm)], ["Subtotal", "", money(js)],
                                      ["VAT", "5% of subtotal", money(jt)], ["<b>Total</b>", "", f"<b>{money(js + jt)}</b>"]], "Jewellery bill example")}
<p>The effective price is {money((js + jt) / jw)} per gram, {((js + jt) / jg - 1) * 100:.1f}% above the value of the gold. Run your own numbers in the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>.</p>
<h2>What a jewellery bill should show</h2>
<p>A clear bill lets you check every line of the formula. In India the Bureau of Indian Standards says the bill for hallmarked jewellery must give the description of each article, the net weight of precious metal, the purity in carat and fineness, and the hallmarking charges. The hallmark has three marks: the BIS logo, the purity, and a six character alphanumeric HUID. Keep the bill: you need it for any complaint. See <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark and HUID</a>.</p>
<p>Outside India the legal wording differs, but the same lines are worth asking for anywhere:</p>
{tbl(["Bill line", "Why it matters"], [
    ["Net gold weight", "Only this weight is priced at the gold rate and counts when you sell"],
    ["Karat and fineness", "Sets the rate per gram; 22K is 916 fineness, 18K is 750"],
    ["Rate per gram used", "Lets you compare it with the shop's board and the day's published rate"],
    ["Making charge as an amount", "Turns a percentage or per gram charge into one figure you can compare"],
    ["Stones and certificates", "Priced apart from gold and rarely bought back at cost"],
    ["Tax", "Shows the rate applied and that it was charged on the right total"]], "What a gold jewellery bill should show")}
<h2>What you get back when you sell</h2>
<p>When you sell or exchange jewellery, the buyer values the gold content at the current rate, then deducts a percentage. The making charge, wastage and tax are not refunded. Some jewellers offer better terms when you exchange old gold for new pieces from the same shop. Ask for the buyback and exchange policy in writing at the time of purchase. These lost costs are the main reason jewellery returns less than bars or coins of the same gold weight: see <a href="/guides/how-to-buy-gold-jewellery-as-an-investment/">is gold jewellery a good investment</a>.</p>
<h2>How to compare two shops</h2>
<ol class="steps-list"><li>Check that both quote the same karat and that pieces are hallmarked.</li>
<li>Compare the gold rate per gram for that karat.</li><li>Convert both making charges to the same basis: total amount for the piece.</li>
<li>Add stones, wastage and other charges, then tax.</li><li>Compare totals, and the buyback terms.</li></ol>
<p>Planning a set for a marriage? <a href="/guides/how-to-buy-gold-for-a-wedding/">How to buy gold for a wedding</a> prices whole bridal sets by weight and karat.</p>''',
      faqs=[("How do I calculate the price of gold jewellery?", _jp_dated(faq=True)),
            ("What is a normal making charge?", "It depends on the country, the piece and the shop. Plain machine-made chains carry the lowest charges and intricate handmade work the highest. Compare the charge on the same piece across several shops rather than relying on a single typical figure."),
            ("Is tax charged on the making charge?", "In most countries tax applies to the full selling price, which includes the making charge. In India GST is 3% of the total value of the jewellery whether the making charge is shown separately or not. Rules change, so check the bill and the current rate."),
            ("What should a gold jewellery bill show?", "The net gold weight, the karat and fineness, the rate per gram, the making charge, stones and the tax. In India the Bureau of Indian Standards requires the bill for hallmarked jewellery to show each article, its net weight of precious metal, its purity in carat and fineness, and the hallmarking charges."),
            ("Do I get the making charge back when I sell?", "No. Buyers value the gold content only. Making charges and tax are part of what you pay to own the piece.")],
      tools=[("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home"), ("/gold-price/", "Live Gold Price")],
      keyfigs=[("Example bill, 20 g of 22K", money(js + jt)), ("Above gold value by", f"{((js + jt) / jg - 1) * 100:.1f}%")],
      sources=[("House of Saud: Buying Gold in Saudi Arabia: Souqs, Prices and Tips (18 April 2026; making charges)", "https://houseofsaud.com/saudi-gold-shopping/"),
               ("GST Council: GST sectoral FAQ, Gems and Jewellery (Q7, 3% on total value; Q8, 5% on job charges)", "https://gstcouncil.gov.in/sites/default/files/2024-02/sectoral-fq-gems-jewellery.pdf"),
               ("Bureau of Indian Standards: hallmarking FAQ for jewellers (Q19 bill contents; Q32 mandatory marks)", "https://www.bis.gov.in/hallmarking-jewellers/?lang=en"),
               ("UAE government portal: VAT by sector (investment gold, silver and platinum, jewellery)", "https://u.ae/-/media/Information-and-services/Finance-and-Investment/VAt-guidelines/VAT-sectors-En.pdf"),
               ("ZATCA: Guideline for the investment metals sector under VAT provisions (sections 2, 4.1 and 5.2)", "https://zatca.gov.sa/en/HelpCenter/guidelines/Documents/Guideline-For-the-Investment-Metals-Sector-under-VAT-Provisions.pdf"),
               ("GOV.UK: VAT rates (standard rate 20%)", "https://www.gov.uk/vat-rates"),
               ("HMRC: Gold acquisitions, imports, investments and VAT (Notice 701/21), section 2.1", "https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121")],
      updated="2026-12-18")

# 6 ---------------------------------------------------------------
zp = 100 * 0.9167; zv = zp * g(); zn = 85 * g(); zs = 595 * SILVER / OZT


def _zakat_dated():
    """Dated gold nisab in money (A41, queue row 58) from the reference spot price and the dated exchange-rate
    snapshot; plain fallback without them. Only currencies with a dated rate are shown."""
    from registry import REF, REF_FX, ref_has, money_ref
    if not REF:
        return ('<p>In money, the gold nisab is 85 grams times today\'s price of one gram of pure gold. The live '
                '<a href="/gold-price/24k/">24K gold price per gram</a> gives that figure in 36 currencies, and the '
                '<a href="/tools/zakat-on-gold-calculator/">zakat calculator</a> does the sum for you.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    pg = REF["oz"] / 31.1034768
    rows = [[c, money_ref(85 * pg, c, 0), money_ref(87.48 * pg, c, 0), money_ref(100 * 0.9167 * pg * 0.025, c, 0)]
            for c in ("USD", "GBP", "EUR", "INR", "PKR", "BDT", "AED", "SAR", "MYR", "NGN") if ref_has(c)]
    fx = f" and exchange rates of {REF_FX['updated'].strftime('%d %B %Y').lstrip('0')}" if REF_FX and len(rows) > 1 else ""
    return (f'<p><strong>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), the gold nisab of 85 g of pure gold '
            f'is worth about {money_ref(85 * pg, "USD", 0)}, and 87.48 g about {money_ref(87.48 * pg, "USD", 0)}.</strong> These figures move with the price, '
            'so check the live <a href="/gold-price/24k/">24K gold price per gram</a> on your zakat date. Values at that spot price'
            + fx + ':</p>'
            + tbl(["Currency", "Nisab, 85 g", "Nisab, 87.48 g", "2.5% on 100 g of 22K"], rows, "Gold nisab in money at the dated spot price"))


def _zakat_tola():
    """Zakat due on one tola by karat (A03, task 202612231041): from the dated reference spot price when present,
    otherwise from the labelled example price in figs.py."""
    from registry import REF, money_ref
    rows_k = (("24K", 0.999), ("22K", 0.9167), ("21K", 0.875), ("18K", 0.75))
    if REF:
        pg = REF["oz"] / 31.1034768
        when = REF["updated"].strftime("%d %B %Y").lstrip("0")
        intro = (f'<p>At the last reported spot price of {money_ref(REF["oz"], "USD", 0)} an ounce ({when}), one gram of pure gold was worth '
                 f'{money_ref(pg, "USD")}. On that price, 2.5% of one tola comes to:</p>')
        cell = lambda v: money_ref(v, "USD")
        cap = "Zakat on one tola of gold at the dated spot price"
    else:
        pg = g()
        intro = (f'<p>Using an <strong>example</strong> price of {money(pg)} per gram of pure gold, 2.5% of one tola comes to:</p>')
        cell = money
        cap = "Zakat on one tola of gold at an example price"
    rows = [[k, f"{TOLA * f:.3f} g", f"{TOLA * f * 0.025:.4f} g", cell(TOLA * f * pg * 0.025)] for k, f in rows_k]
    return intro + tbl(["Karat", "Pure gold in 1 tola", "Zakat in pure gold", "Zakat in US dollars"], rows, cap)


def _zakat_faq_nisab():
    from registry import REF, money_ref
    base = ("85 grams of pure gold for many zakat bodies, or 87.48 grams (7.5 tola) for others; both come from the classical 20 mithqal. "
            "In money it changes with the gold price, so check it on the day your zakat is due.")
    if not REF:
        return base
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    pg = REF["oz"] / 31.1034768
    return base + f" At the spot price of {when}, 85 g of pure gold was worth about {money_ref(85 * pg, 'USD', 0)}."


guide("zakat-on-gold-explained", "Zakat on Gold: Nisab, the 2.5% Rate and Jewellery Rules", "Zakat on gold",
      "Zakat on gold: the 85 g or 87.48 g nisab and its value today, how much 22K, 21K or 18K reaches it, the 2.5% rate, worn jewellery and a worked example.",
      "zakat", 8, f'''
<p><strong>Zakat on gold is 2.5% of the value of the pure gold you have owned for a full lunar year, if it is at or above the nisab: 85 grams of pure gold (about 7.29 tola) for many zakat bodies, 87.48 grams (7.5 tola) for others.</strong> Work out the pure gold in each piece (weight × karat ÷ 24), add it up, and if the total reaches the nisab your scholar or zakat body uses, pay 2.5% of its value on your zakat date.</p>
{_zakat_dated()}
<p class="callout">Gold Tally International explains the common method of calculating zakat on gold. Scholars differ on some points, especially jewellery worn regularly and which nisab to use. Please confirm the ruling that applies to you with a scholar you trust.</p>
<p>Zakat is an annual obligation on wealth that has stayed at or above a minimum threshold, the <strong>nisab</strong>, for a full lunar year (<strong>hawl</strong>). On gold, the rate is <strong>2.5%</strong>, paid on the full zakatable amount, not only the part above the nisab.</p>
<h2>The nisab</h2>
<ul><li><strong>Gold nisab: 85 grams of pure gold</strong>, based on the classical measure of 20 mithqal.</li>
<li><strong>Silver nisab: 595 grams of pure silver</strong>, based on 200 dirhams. For silver you own, see <a href="/guides/zakat-on-silver/">zakat on silver</a>.</li></ul>
<h2>Is the nisab 85 grams or 87.48 grams?</h2>
<p>Both figures describe the same classical measure of 20 mithqal, and both are widely used. Islamic Relief Worldwide, Islamic Relief Canada and the National Zakat Foundation in the UK convert 20 mithqal as 7.5 tola and use 87.48 grams. The Zakat Foundation of America uses 85 grams, and Islamic Relief Australia uses 85 grams while naming 87.48 grams as another opinion. The gap is 2.48 grams of pure gold, so it only changes the answer for holdings very close to the threshold. If yours is between the two, ask your scholar which figure to follow. The worked example below and the zakat calculator use 85 grams.</p>
<h2>How much gold of each karat reaches the nisab</h2>
<p>Because only pure gold counts, you need more than 85 grams of jewellery to reach the nisab. Divide 85 by the purity of the karat. Most jewellery in South Asia is <a href="/guides/what-is-916-gold/">916 (22K) gold</a>, and in Saudi Arabia and the Gulf often 21K:</p>
{tbl(["Karat", "Pure gold", "Weight that holds 85 g pure", "In tola"], [[k, f"{pct}%", f"{85 / f:.2f} g", f"{85 / f / TOLA:.2f} tola"] for k, pct, f in (("24K", "99.9", 0.999), ("22K", "91.67", 0.9167), ("21K", "87.5", 0.875), ("18K", "75", 0.75))], "Gold nisab by karat")}
<p>In Bangladesh jewellery is weighed in vori (bhori) of 11.664 g, so 85 g of pure gold is {85 / 11.664:.2f} vori, and 22K jewellery reaches it at about {85 / 0.9167 / 11.664:.2f} vori. Our <a href="/guides/vori-to-gram/">vori to gram table</a> converts vori, ana and rati into grams.</p>
<h2>Gold or silver nisab?</h2>
<p>Because silver is far cheaper than gold, the silver nisab is a much lower amount of money. At example prices, the gold nisab is {money(zn)} and the silver nisab is {money(zs)}. Many scholars and zakat organisations advise using the silver nisab when gold is held together with cash and other assets, because it brings more wealth into zakat for the benefit of those who receive it. Others use the gold nisab for gold held on its own. The <a href="/tools/zakat-on-gold-calculator/">zakat calculator</a> lets you choose either.</p>
<h2>Only the pure gold counts</h2>
<p>Gold jewellery is an alloy, so zakat is assessed on its pure gold content: multiply the weight in grams by the karat and divide by 24. 100 g of 22K gold contains 91.67 g of pure gold. 100 g of 18K contains 75 g. 170 g of 21K contains 148.75 g.</p>
<h2>Gold you wear</h2>
<p>This is the main point of difference. The Hanafi school holds that zakat is due on all gold, including jewellery worn regularly. The majority view in the Maliki, Shafi'i and Hanbali schools is that jewellery kept for permissible personal use is exempt, within customary limits. Gold held as savings, investment or for trade is zakatable in all schools. If you are unsure which applies to you, ask your scholar, and enter only the gold that is zakatable for you.</p>
<h2>A worked example</h2>
<p>Using an <strong>example</strong> gold price of {money(g())} per gram of pure gold and the gold nisab:</p>
<ol class="steps-list"><li>Holdings: 100 g of 22K gold, owned for a full lunar year.</li>
<li>Pure gold: 100 × 91.67% = {zp:.2f} g.</li>
<li>Value: {zp:.2f} g × {money(g())} = {money(zv)}.</li>
<li>Nisab: 85 g × {money(g())} = {money(zn)}. The holding is above it.</li>
<li>Zakat: 2.5% × {money(zv)} = <strong>{money(zv * 0.025)}</strong>, or {zp * 0.025:.3f} g of pure gold if given in gold.</li></ol>
<p>The same holding of 50 g of 22K gold (45.84 g pure) would fall below the gold nisab, so no zakat would be due on the gold alone. If you also hold cash, add it and compare the total with the nisab you follow.</p>
<h2>How much zakat is due on one tola of gold?</h2>
<p><strong>Zakat on one tola of gold is 2.5% of the value of the pure gold in it: 11.6638 grams × purity × the price of one gram of pure gold × 2.5%.</strong> For 22K gold that is 11.6638 × 91.67% = {TOLA * 0.9167:.3f} grams of pure gold, and 2.5% of it is {TOLA * 0.9167 * 0.025:.4f} grams of pure gold, or its value in money.</p>
{_zakat_tola()}
<p>This is the share of each tola once zakat is due. It is not a charge on one tola held alone: 1 tola of 24K gold holds about 11.65 grams of pure gold, far below the gold nisab of 85 grams, so a person who owns only that gold and follows the gold nisab owes nothing on it. Add up all your zakatable gold first and compare the total with the nisab you follow; if you also hold cash and use the silver nisab, a smaller total can be zakatable. For the figure in your currency on your zakat date, enter the weight in tola in the <a href="/tools/zakat-on-gold-calculator/">zakat on gold calculator</a>.</p>
<h2>Which price to use</h2>
<p>Use the market value of gold on the day your zakat falls due. Buyers' prices, which sit below melt value, are sometimes used by people who want the value they could actually realise. Both approaches are followed; the spot-based figure is the more common basis and the one Gold Tally International shows.</p>
<h2>Paying in money or in gold</h2>
<p>Zakat on gold may be paid in money at the current value or in gold. Most people pay in money. Recalculate each year, since both your holdings and the price will have changed.</p>
<p>For the method in order, from fixing your zakat date to recording the payment, read <a href="/guides/how-to-pay-zakat-on-gold-step-by-step/">how to pay zakat on gold step by step</a>. For a jeweller's stock held for sale, see <a href="/guides/how-to-pay-zakat-on-gold-business-stock/">zakat on jewellery shop stock</a>.</p>''',
      faqs=[("What is the nisab for gold?", _zakat_faq_nisab()),
            ("Is zakat due on gold jewellery I wear?", "Scholars differ. The Hanafi school says yes; the majority view in the other three Sunni schools is that jewellery for permissible personal use is exempt. Please ask a scholar you trust."),
            ("Should I use the gold or silver nisab?", "Both are followed. Many scholars recommend the silver nisab when gold is combined with cash and other assets. Gold Tally International lets you choose and shows the working for each."),
            ("How much 22K gold before zakat is due?", "92.72 grams of 22K gold holds 85 grams of pure gold, the gold nisab. For 21K it is 97.14 grams and for 18K 113.33 grams."),
            ("How much zakat is due on one tola of gold?", f"2.5% of the pure gold in it, once your total gold reaches the nisab: {TOLA * 0.999 * 0.025:.4f} g of pure gold for 1 tola of 24K, {TOLA * 0.9167 * 0.025:.4f} g for 22K, {TOLA * 0.875 * 0.025:.4f} g for 21K and {TOLA * 0.75 * 0.025:.4f} g for 18K. Multiply that by the price of one gram of pure gold on your zakat date to get the amount in money.")],
      tools=[("/tools/zakat-on-gold-calculator/", "Zakat on Gold calculator"), ("/tools/karat-purity-converter/", "Karat and Purity"), ("/tools/gold-unit-converter/", "Unit Converter")],
      keyfigs=[("Gold nisab", "85 g"), ("Silver nisab", "595 g"), ("Rate", "2.5%")],
      sources=[("Zakat Foundation of America: How do you calculate zakat on gold (85 g gold nisab, 595 g silver nisab, 2.5%, jewellery views)", "https://www.zakat.org/how-do-you-calculate-zakat-on-gold"),
               ("Islam Question and Answer 214221: How to calculate zakah on gold (85 g of 24K, grams × karat ÷ 24)", "https://islamqa.info/en/answers/214221/how-to-calculate-zakah-on-gold"),
               ("National Zakat Foundation: converting bhoris, tolas and voris into grams (87.48 g nisab)", "https://nzf.org.uk/knowledge/how-do-you-convert-your-gold-from-bhoris-tolas-and-voris-into-grams/"),
               ("Islamic Relief Worldwide: Nisab (87.48 g gold, 612.36 g silver)", "https://islamic-relief.org/zakat/nisab/"),
               ("Islamic Relief Canada: Zakat on gold (87.48 g gold nisab, updated October 2026)", "https://www.islamicreliefcanada.org/our-work/zakat/zakat-on-gold"),
               ("Islamic Relief Australia: Nisab (85 g gold, 87.48 g as another opinion)", "https://islamicrelief.org.au/our-work/islamic-giving/nisab/"),
               ("Al Jazeera, 26 February 2026: How higher gold prices are affecting zakat calculations", "https://aljazeera.com/features/2026/2/26/how-higher-gold-prices-are-affecting-zakat-calculations-this-ramadan")],
      corrections=[("2026-12-09", "The page said most zakat organisations use 85 grams. That was not supported: Islamic Relief Worldwide, Islamic Relief Canada and the National Zakat Foundation use 87.48 grams, and the Zakat Foundation of America and Islamic Relief Australia use 85 grams. It now says both figures are widely used and names bodies on each side.")],
      updated="2026-12-27")

# 7 ---------------------------------------------------------------
def _dubai_india():
    """Dated Dubai vs India 22K and 24K comparison from local-rates.json (Dubai Jewellery Group, IBJA) and the
    dated exchange-rate snapshot (A41, 11 Dec, queue row 21). Returns ("", "", None) when an input is missing or stale."""
    import json as _j, os as _o, datetime as _dt
    from registry import REF_FX
    try:
        L = _j.load(open(_o.path.join(_o.path.dirname(__file__), "..", "src", "static", "data", "local-rates.json"), encoding="utf-8"))
        ae, ind = L["AE"], L["IN"]
        da, di = _dt.date.fromisoformat(ae["announced"]), _dt.date.fromisoformat(ind["announced"])
        r = REF_FX["rates"]["INR"] / REF_FX["rates"]["AED"]
        ga, gi = ae["gold"], ind["gold"]
        assert ga["22"] > 0 and gi["22"] > 0 and (_dt.date.today() - min(da, di)).days <= 4
    except Exception:
        return "", "", None
    def _inr(n):
        t = str(int(round(n)))
        h, t3 = t[:-3], t[-3:]
        parts = []
        while len(h) > 2:
            parts.insert(0, h[-2:])
            h = h[:-2]
        return ",".join(([h] if h else []) + parts + [t3])
    dt = lambda d: f"{d.day} {d.strftime('%B %Y')}"
    when = dt(da) if da == di else f"{dt(da)} (Dubai) and {dt(di)} (India)"
    fxw = dt(REF_FX["updated"])
    d22, i22 = ga["22"] * r, gi["22"]
    pct = (1 - d22 / i22) * 100
    tpct = (1 - d22 * 1.05 / (i22 * 1.03)) * 100
    rows = ""
    for k, lab in (("24", "24K (999)"), ("22", "22K (916)")):
        if k in ga and k in gi:
            dk = ga[k] * r
            rows += (f'<tr><th scope="row">{lab}</th><td>AED {ga[k]:,.2f}</td><td>₹{_inr(dk)}</td><td>₹{_inr(gi[k])}</td>'
                     f'<td>{(1 - dk / gi[k]) * 100:.1f}% lower</td></tr>')
    rows += (f'<tr><th scope="row">22K with VAT or GST</th><td>AED {ga["22"] * 1.05:,.2f}</td><td>₹{_inr(d22 * 1.05)}</td><td>₹{_inr(i22 * 1.03)}</td>'
             f'<td>{tpct:.1f}% lower</td></tr>')
    w = 20
    lede = (f'<p><strong>Yes, gold usually costs less per gram in Dubai than in India.</strong> On {when}, the Dubai Jewellery Group\'s 22K rate was AED {ga["22"]:,.2f} per gram, '
            f'about ₹{_inr(d22)} at the exchange rate of {fxw}, against the IBJA 22K (916) rate of ₹{_inr(i22)} in India: {pct:.1f}% lower before tax, '
            f'and about {tpct:.1f}% lower after the UAE\'s 5% VAT and India\'s 3% GST. Making charges, the exchange rate you actually get and Indian customs duty '
            'on anything above your duty free allowance decide whether a particular piece is cheaper, and they can cancel the gap.</p>')
    block = (f'<h2 id="dubai-vs-india-today">Dubai vs India gold rate per gram</h2>'
             f'<p>Published rates for {when}, before making charges. Dubai figures are the Dubai Jewellery Group\'s market opening retail rates '
             f'(<a href="{ae["source_url"]}" rel="noopener" target="_blank">{ae["body"]}</a>); India figures are IBJA rates, which exclude GST '
             f'(<a href="{ind["source_url"]}" rel="noopener" target="_blank">IBJA</a>). Dirhams are converted at {r:,.2f} rupees per dirham '
             f'(<a href="https://www.exchangerate-api.com" rel="noopener" target="_blank">Exchange Rate API</a>, {fxw}); a card or exchange counter will give you less.</p>'
             '<div class="tbl-wrap"><table class="tbl"><caption>Gold rate per gram in Dubai and India on the same day, in rupees</caption><thead><tr>'
             '<th scope="col">Karat</th><th scope="col">Dubai (AED)</th><th scope="col">Dubai in rupees</th><th scope="col">India (IBJA)</th><th scope="col">Dubai vs India</th>'
             f'</tr></thead><tbody>{rows}</tbody></table></div>'
             f'<p>Example: for {w} g of 22K jewellery, the gold with tax comes to about ₹{_inr(w * d22 * 1.05)} in Dubai and ₹{_inr(w * i22 * 1.03)} in India, '
             f'a difference of about ₹{_inr(w * (i22 * 1.03 - d22 * 1.05))} before making charges. A making charge about {(i22 * 1.03 - d22 * 1.05) / (d22 * 1.05) * 100:.0f} percentage points higher in Dubai than at home would cancel it, '
             'so compare the full bill for the same piece. Each day\'s rates are on the <a href="/gold-price/aed/">gold rate in Dubai</a> and '
             '<a href="/gold-price/inr/">gold rate in India</a> pages, and <a href="/guides/gold-making-charges-explained/">gold making charges explained</a> shows how shops quote them.</p>')
    faq = ("How much cheaper is gold in Dubai than in India?",
           f"On {when}, Dubai's 22K rate was about {pct:.1f}% below India's IBJA 22K rate per gram before tax, and about {tpct:.1f}% below after 5% UAE VAT and 3% GST. "
           "Making charges, exchange fees and any Indian customs duty above your allowance come on top, so compare the full bill for the same piece.")
    return lede, block, faq


_DI_LEDE, _DI_BLOCK, _DI_FAQ = _dubai_india()
guide("is-gold-cheaper-in-dubai", "Is Gold Cheaper in Dubai Than India? 22K Rates Compared", "Gold in Dubai",
      "Is gold cheaper in Dubai than India? Same day 22K and 24K rates per gram in rupees, with VAT, GST, making charges and the customs allowance.",
      "dubai", 7, _DI_LEDE + _DI_BLOCK + f'''
<p>Dubai is often cheaper, but not because the gold itself is different. Gold trades at one international price. What differs from country to country is everything added on top: import duty, tax, dealer premiums and making charges. Dubai tends to add less.</p>
<h2>The spot price is the same everywhere</h2>
<p>A gram of pure gold in Dubai and a gram in Mumbai, Karachi or London are worth the same at the international spot price. Converted at the same exchange rate, the spot-based figures match. That is why Gold Tally International's <a href="/tools/dubai-vs-home-gold-price/">Dubai vs Home</a> tool shows spot-based values separately from estimated retail prices: the first part is the same metal at the same price, and the second part is where the real differences live.</p>
<h2>Where the savings come from</h2>
<ul><li><strong>Duty and local premiums.</strong> Some countries add customs duty and other levies on imported gold, which lifts every local price. India is the best-known example. Nepal doubled its duty on gold from 10% to 20% in its May 2026 budget, which is most of the reason the shop rate in Kathmandu sits well above the world price (see the <a href="/guides/gold-rate-in-kathmandu-today/">gold rate in Kathmandu</a>).</li>
<li><strong>Tax.</strong> The UAE charges 5% VAT on jewellery. That is lower than the UK's 20% or Saudi Arabia's 15%, though Qatar next door charges no VAT on gold at all (<a href="/guides/how-to-buy-gold-in-qatar/">how to buy gold in Qatar</a>). Investment gold of 99% purity or higher, in a form traded in global bullion markets, is zero rated in the UAE under Article 36 of the VAT Executive Regulation.</li>
<li><strong>Competition on making charges.</strong> Hundreds of retailers in the Gold Souk and malls compete on making charges, which are often quoted per gram and can be negotiated.</li>
<li><strong>Published daily rates.</strong> Retail rates for 24K, 22K, 21K and 18K, and for 14K since 29 November 2025, are published each day by the Dubai Jewellery Group (often called the Dubai Gold and Jewellery Group), which makes the base gold price easy to check.</li></ul>
<h2>Why the gap with India widened in 2026</h2>
<p>India imports almost all its gold, so its import duty is built into every local price. On 13 May 2026 the government raised the duty on gold from 6% to 15%: 10% basic customs duty plus a 5% Agriculture Infrastructure and Development Cess (AIDC), up from 5% and 1%. Imports also pay 3% IGST on top, which puts the effective import tax at about 18.45%, against about 9.18% before. Gold imported from the UAE under the India and UAE trade agreement's tariff rate quota pays 14% instead of 15%, but that concession applies to traders' bullion imports, not to jewellery you buy in Dubai and carry home.</p>
<p>Analysts quoted by Khaleej Times expected the change to widen the premium between Indian and international gold prices. Since Dubai's published retail rates follow the international price closely, a larger Indian premium means a larger gap per gram between the two. The gap still has to survive making charges, exchange costs and Indian customs before it becomes a real saving.</p>
<h2>Dubai and India costs side by side</h2>
{tbl(["Cost", "Dubai (UAE)", "India"], [["Daily base rate", "Dubai Jewellery Group retail rates, 24K to 14K", "IBJA rates, before GST"], ["Tax on jewellery", "5% VAT", "3% GST on the total value, making charge included"], ["Investment bars and coins, 99%+", "Zero rated VAT", "3% GST"], ["Tax refund for visitors", "VAT less 13% of the VAT and AED 3.60, on purchases from AED 250", "None"], ["Duty free jewellery when you fly home to India", "Not applicable", "40 g for women, 20 g for others, after more than one year abroad"], ["Bars and coins carried to India", "Not applicable", "No free allowance; 10% basic customs duty, plus 5% cess where charged"]], "Taxes and allowances that change the real price of gold bought in Dubai or India")}
<p>The India rows follow the Baggage Rules, 2026 and the GST rules for gold; our guide to <a href="/guides/bringing-gold-to-india-from-abroad/">bringing gold to India from abroad</a> explains who counts as eligible and how the duty is charged. The UAE asks travellers to declare gold and cash worth more than AED 60,000 when they enter or leave, which our <a href="/guides/dubai-gold-customs-allowance/">UAE gold customs guide</a> covers.</p>
<h2>The costs that can cancel the saving</h2>
<ul><li><strong>Customs at home.</strong> Your home country may limit how much jewellery you can bring in duty free, and charge duty above that. Allowances depend on your residency and how long you have been abroad. Check before you travel: our guides cover <a href="/guides/dubai-gold-customs-allowance/">the UAE declaration rule</a> and the allowances for <a href="/guides/bringing-gold-to-india-from-abroad/">India</a>, <a href="/guides/bringing-gold-to-bangladesh/">Bangladesh</a>, <a href="/guides/bringing-gold-to-pakistan/">Pakistan</a>, <a href="/guides/bringing-gold-to-nigeria/">Nigeria</a> and <a href="/guides/bringing-gold-to-kenya/">Kenya</a>.</li>
<li><strong>Exchange and card fees.</strong> A card foreign transaction fee or a poor exchange rate can take 2% to 4% off any saving. Pay in dirhams, not in your home currency, at the terminal.</li>
<li><strong>VAT refunds are partial.</strong> Visitors may reclaim VAT through the UAE tourist refund scheme on purchases of at least AED 250 before VAT, validated within 90 days. The Federal Tax Authority deducts 13% of the VAT plus AED 3.60 per transaction, so on AED 10,000 of jewellery the AED 500 of VAT returns as AED 431.40, about 4.3% of the price. Do not assume the full 5% comes back.</li>
<li><strong>Making charges on intricate work.</strong> Heavy, handmade pieces can carry high making charges anywhere.</li></ul>
<h2>Comparing properly</h2>
<ol class="steps-list"><li>Pick a specific piece: karat and weight.</li>
<li>Get the Dubai making charge from the shop and add VAT.</li>
<li>Get a full quote at home, or use the gold rate, making charge and tax you would pay there.</li>
<li>Convert both totals into the same currency at the rate you will actually get.</li>
<li>Subtract any duty you would owe when you bring the piece home.</li></ol>
<p>The <a href="/tools/dubai-vs-home-gold-price/">Dubai vs Home tool</a> does steps 2 to 4 for twelve countries, with starting tax values you can change.</p>
<h2>Bars and coins</h2>
<p>For 24K bars and coins, Dubai's advantage is usually smaller and comes down to the premium over spot and any duty at home. Buy from established dealers, keep the invoice, and check the refiner's mark and serial number on bars.</p>''',
      faqs=([_DI_FAQ] if _DI_FAQ else []) + [("Is Dubai gold real?", "Gold sold by established retailers in Dubai is tested and stamped with its purity. Buy from recognised shops, ask for an itemised invoice and check the hallmark."),
            ("Is there VAT on gold in Dubai?", "5% VAT applies to gold jewellery in the UAE. Investment gold of 99% purity or more, in a form tradeable in global bullion markets such as bars and bullion coins, is zero rated under Article 36 of the VAT Executive Regulation. Jewellery does not qualify. Visitors may reclaim most of the VAT on purchases of at least AED 250 before VAT through the tourist refund scheme, after a deduction of 13% of the VAT plus AED 3.60 per transaction."),
            ("How much gold can I take home from Dubai?", "That depends on your home country's customs rules, not the UAE's. For India, the Baggage Rules, 2026 allow 40 g of jewellery duty free for women and 20 g for others after more than one year abroad; bars and coins have no free allowance. Check your own customs authority before you buy."),
            ("Why did gold in India get more expensive than in Dubai in 2026?", "On 13 May 2026 India raised its import duty on gold from 6% to 15% (10% basic customs duty and 5% AIDC). With 3% IGST the effective import tax is about 18.45%, against about 9.18% before. Dubai's rates follow the international price, so the per gram gap between the two cities widened.")],
      tools=[("/tools/dubai-vs-home-gold-price/", "Dubai vs Home"), ("/gold-price/aed/", "Gold rate in Dubai"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator")],
      keyfigs=[("UAE VAT on jewellery", "5%"), ("Investment gold, 99%+", "Zero rated"), ("India import duty on gold", "15% from 13 May 2026")],
      updated="2026-12-25",
      sources=[("Federal Tax Authority: VAT refund for tourists", "https://tax.gov.ae/en/services/tourist.vat.refunds.aspx"),
               ("Ministry of Finance: Cabinet Decision No. 52 of 2017 on the Executive Regulation of the VAT Decree-Law, with amendments (Article 36)", "https://mof.gov.ae/wp-content/uploads/2026/10/Cabinet-Decision-No.-52-of-2017-of-the-Executive-Regulation-of-Federal-Decree-Law-No-8-of-2017-and-its-amendments_En.pdf"),
               ("Khaleej Times: 14K gold price revealed for first time in Dubai, Dubai Jewellery Group rates (29 November 2025)", "https://www.khaleejtimes.com/uae-14k-gold-price-revealed-for-first-time-in-dubai"),
               ("Khaleej Times: India hikes gold import duty to 15% (13 May 2026)", "https://www.khaleejtimes.com/business/markets/indian-gold-silver-futures-jump-import-tariffs-raised"),
               ("Angel One: New import duties could drive demand for Dubai gold, says GTRI (18.45% effective duty, 14% CEPA quota rate)", "https://www.angelone.in/news/economy/new-import-duties-could-drive-demand-for-dubai-gold-says-gtri"),
               ("GST Council: Sectoral FAQ on gems and jewellery (3% GST on the total transaction value)", "https://gstcouncil.gov.in/sites/default/files/2024-02/sectoral-fq-gems-jewellery.pdf"),
               ("Union Budget 2026: Baggage Rules, 2026, Notification No. 14/2026-Customs (N.T.)", "https://www.indiabudget.gov.in/doc/cen/cus1426.pdf")])

# 8 ---------------------------------------------------------------
sell_steps = [
    ("Sort your gold by karat", "Group pieces by their stamp: 9K, 10K, 14K, 18K, 22K and so on, or the purity number (375, 417, 585, 750, 916). Keep unmarked items aside to be tested, and set aside anything marked as plated or filled. Buyers price each karat separately."),
    ("Weigh each group in grams", "Use a scale that reads to at least 0.1 g. Remove stones, pearls and non-gold parts where you can, or note them separately."),
    ("Calculate the melt value", "Multiply the weight in grams by the karat divided by 24, then by today's price of pure gold per gram, or use the gold value calculator. This is the value of the metal alone, and the figure every offer is measured against."),
    ("Set aside pieces worth more than melt", "Designer, antique, signed or gemstone pieces, and rare or proof coins, may sell for more through a resale jeweller, coin dealer, consignment or auction. Get a resale quote before you sell them as scrap."),
    ("Get at least three quotes", "Ask each buyer for a price per gram for each karat and about any fees. Divide each offer by your melt value to turn it into a percentage, so different buyers can be compared fairly."),
    ("Watch the weighing and testing", "Make sure your gold is weighed in grams on a scale you can see, and tested in front of you."),
    ("Get the offer in writing", "A proper receipt shows weight, karat, price per gram, fees and the total. Keep it with any original purchase bills, along with your ID details if the buyer records them."),
    ("Be careful with mail-in buyers", "Use insured, tracked shipping, photograph and weigh everything first, and choose a buyer who will return your gold free if you decline the offer.")]
_sm = melt(30, 18)
_so = [("Buyer A", 0.70), ("Buyer B", 0.82), ("Buyer C", 0.90)]
guide("how-to-sell-gold-safely", "How to sell gold safely and get a fair price", "Selling gold",
      "How to sell gold jewellery, coins or bars: work out the melt value, compare buyers as a percentage of it, spot plated items and avoid the common traps.",
      "sell", 9, EX + '<p><strong>To sell gold safely, sort it by karat, weigh each group in grams, work out its melt value at today\'s price and compare at least three quotes as a percentage of that value.</strong> Have it weighed and tested in front of you, and take a written receipt that shows weight, karat, price per gram and any fees. Buyers pay less than the full gold value to cover refining and their margin, so the buyer that pays the highest share of melt value in writing is the one paying the most.</p>' + f'''
<h2>What are you selling?</h2>
<p>What a buyer pays for depends on the item. Jewellery is priced on its gold content, bullion coins and bars on the gold price plus how easy they are to resell, and rare pieces on what collectors will pay. Start with the row that matches yours:</p>
{tbl(["Item", "What the offer is based on", "Who usually buys it", "Read next"], [
    ["Gold jewellery, plain or broken", "Gold content by karat; making charges and tax are not paid back", "Jewellers, gold buyers, pawnbrokers, refiners", '<a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">Best place to sell gold jewellery</a>; <a href="/guides/scrap-gold-explained/">scrap gold explained</a>'],
    ["Designer, antique or gem set jewellery", "Resale value of the piece, which can be above melt value", "Resale jewellers, auction houses, consignment", '<a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">Best place to sell gold jewellery</a>'],
    ["Bullion coins", "Gold price, minus the dealer's spread", "Bullion dealers, some mints, coin dealers", '<a href="/guides/how-to-sell-gold-coins/">How to sell gold coins</a>'],
    ["Gold bars", "Gold price, minus the spread; refiner, packaging and certificate matter", "Bullion dealers, refiners, some mints", '<a href="/guides/how-to-sell-gold-bars/">How to sell a gold bar</a>'],
    ["Inherited gold", "Each piece on its own basis, as above", "Any of the above, after valuation", '<a href="/guides/how-to-value-inherited-gold/">How to value inherited gold</a>'],
    ["Plated or gold filled items", "Only the thin gold layer, if anything", "Ask a gold buyer or refiner first", '<a href="/guides/gold-plated-vs-gold-filled-vs-vermeil/">Gold plated vs gold filled</a>']], "What a gold buyer pays for, by item")}''' + "".join(
          f"<h2>{i + 1}. {n}</h2><p>{t}</p>" for i, (n, t) in enumerate(sell_steps[:3])) + f'''
<p><strong>Melt value = weight in grams × (karat ÷ 24) × price of pure gold per gram.</strong> For example, 30 g of 18K gold contains 22.5 g of pure gold. At the example price, its melt value is {money(_sm)}. Every offer can now be read as a share of that number.</p>''' + "".join(
          f"<h2>{i + 4}. {n}</h2><p>{t}</p>" for i, (n, t) in enumerate(sell_steps[3:])) + f'''
<h2>How much will a buyer pay for my gold?</h2>
<p>No buyer pays the full melt value, because the gold has to be tested, refined and sold on, and the buyer keeps a margin. The US Commodity Futures Trading Commission puts it plainly: a dealer "will always sell metal above the spot price and buy it back below the spot price". How far below depends on the buyer and the item. As one published reference point, the Royal Mint in the UK says it buys back gold bullion coins and bars at 96% of the live gold price, based on the LBMA AM or PM price, and gold stored in its vault at 98% of its current gold bid price. Its buy-back terms add that posted metal is assayed first and then priced on the LBMA AM or PM price of the next working day, so the final figure can differ from a quote taken on the day you post it, and a posted sale cannot be cancelled. Plain jewellery usually needs refining, so offers for it are compared in the same way but start from its gold content only.</p>
<p><strong>Offer as a percentage of melt = offer ÷ melt value × 100.</strong> Three example offers for the same 30 g of 18K gold:</p>
{tbl(["Buyer", "Example offer", "Share of melt value", "Gap to melt value"], [[b, money(_sm * p), f"{p * 100:.0f}%", money(_sm * (1 - p))] for b, p in _so], "Comparing three example offers for 30 g of 18K gold")}
<p>The offers and percentages are examples to show the method, not typical market rates. Ask every buyer the same question, "what do you pay per gram for 18K, after all fees?", and the comparison takes one line.</p>
<h2>Is it real gold, plated or gold filled?</h2>
<p>A karat stamp on its own does not prove a piece is solid gold. Under the US Federal Trade Commission's jewelry guides (16 CFR 23.3):</p>
<ul><li><strong>Gold filled</strong> means a layer of gold alloy of at least 10K, bonded to a base metal, that makes up at least 1/20 of the weight of the metal in the item. A 20 g bracelet marked "1/20 12K Gold Filled" holds about 1 g of 12K gold, or 0.5 g of pure gold.</li>
<li><strong>Rolled gold plate</strong> (R.G.P.) uses the same bonding with a layer of at least 1/40 of the weight, so a mark such as "1/40 12K R.G.P." means plated, not 12K solid.</li>
<li><strong>Gold electroplate</strong> (G.E.P.) needs a layer equal to only 0.175 microns of fine gold, and "heavy gold electroplate" 2.5 microns.</li></ul>
<p>Items with these marks hold very little gold, so their value is a small fraction of a solid piece of the same weight. If a piece has no mark, or you are not sure, see <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a> before you ask for quotes, and expect the buyer to test it.</p>
<h2>Traps to watch for</h2>
<ul><li><strong>Pennyweight pricing.</strong> A price "per pennyweight" sounds higher than a price per gram because one pennyweight is 1.555 g. Convert every quote to grams with the <a href="/tools/gold-unit-converter/">unit converter</a>.</li>
<li><strong>Weighing everything together.</strong> Mixing 18K and 9K lets a buyer price the lot at 9K. Keep karats apart.</li>
<li><strong>Pressure to decide now.</strong> A fair buyer will give you a written quote to think about.</li>
<li><strong>Temporary "we buy gold" events.</strong> Pop-up buyers in hotels and shopping centres may be legitimate, but you have little recourse if something goes wrong. Prefer established businesses with a fixed address and reviews you can check.</li>
<li><strong>Unclear fees.</strong> Ask about testing, assay, shipping and payment fees before you agree.</li></ul>
<h2>Do I need ID or the original receipt to sell gold?</h2>
<p>Expect to show identification. Many countries require gold buyers and dealers in precious metals to check identity under anti money laundering or second-hand dealer rules, especially for large or cash sales, and this protects you too. The original bill is not needed to work out melt value, but it helps: it records the karat and weight you were sold and what you paid, which matters for tax. Some buyers and exchange schemes ask for it, so ask before you go.</p>
<h2>Personal safety</h2>
<p>Carry gold discreetly, sell in business hours at the buyer's premises, and avoid showing valuables in public. Bank transfer leaves a clear record of the sale.</p>
<h2>Do I pay tax when I sell gold?</h2>
<p>In some countries a profit on gold is taxable, especially on bullion and coins, and the rules differ for jewellery. Keep your purchase bill and the sale receipt, because together they set the gain or loss. For the rules, rates and records in three large markets, read <a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">tax on selling gold in India</a>, <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-us/">tax on selling gold in the US</a> and <a href="/guides/how-to-pay-tax-on-selling-gold-in-the-uk/">capital gains tax on gold in the UK</a>. Elsewhere, check with your tax authority or a tax adviser.</p>
<p>To work out melt value yourself, see <a href="/guides/how-to-calculate-gold-value-at-home/">how to calculate gold value at home</a>, and for how dealers set their buy and sell prices, see <a href="/guides/gold-premium-over-spot/">gold premium over spot</a>.</p>''',
      faqs=[("Where can I sell gold for the best price?", "Buyers who refine in bulk, such as bullion dealers and refiners, often pay a higher share of melt value than jewellery shops or pawnbrokers, but offers vary. Compare at least three written quotes as a percentage of melt value."),
            ("What percentage of the gold price do gold buyers pay?", "There is no single figure. Dealers buy below the gold price to cover refining and margin. As one published example, the Royal Mint buys back gold bullion coins and bars at 96% of the live gold price. Offers for jewellery are compared on its gold content only."),
            ("Should I sell gold by weight or by item?", "Scrap gold is always sold by weight and karat. Designer or antique pieces may be worth more as items, so get a resale quote before selling them as scrap."),
            ("Is gold filled or gold plated jewellery worth selling?", "Usually for very little. In the US, gold filled items need a gold layer of only 1/20 of the metal's weight, and electroplate as little as 0.175 microns of fine gold, so most of the weight is base metal."),
            ("Do I need a receipt to sell gold?", "Usually not to get a price, because buyers test and weigh the gold themselves. The original bill still helps: it shows the karat and weight you bought and your cost for tax, and some exchange schemes ask for it."),
            ("Is it safe to sell gold by mail?", "It can be, with an established buyer that offers insured shipping, a clear written offer and free return if you decline. Photograph and weigh everything before you send it.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/karat-purity-converter/", "Karat and Purity")],
      keyfigs=[("1 pennyweight", "1.555 g"), ("30 g of 18K, example", money(_sm)), ("Gold filled layer, US minimum", "1/20 by weight")],
      howto=sell_steps,
      sources=[("US Commodity Futures Trading Commission: 10 things to ask before buying physical gold, silver or other metals (dealer spread, buy-back price)", "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/Metals10Things.html"),
               ("The Royal Mint: How to sell your gold (buyback at 96% of the live gold price, updated November 2023)", "https://www.royalmint.com/invest/sell-your-precious-metals/how-to-sell-your-gold/"),
               ("The Royal Mint: Buy back of bullion terms (96% of the gold content value, priced on the LBMA AM or PM price after assay)", "https://www.royalmint.com/terms/buy-back-of-bullion/"),
               ("US Code of Federal Regulations: 16 CFR 23.3, misrepresentation as to gold content (gold filled, rolled gold plate, electroplate)", "https://www.law.cornell.edu/cfr/text/16/23.3")],
      updated="2026-12-30")


# 9 ---------------------------------------------------------------
def _spot_dated(kind="p"):
    """Dated spot price per ounce and per gram, in USD, AUD and GBP, at the reference price (A41, queue row 88).
    Empty paragraph (or a plain answer for the FAQ) without a reference price."""
    from registry import REF, ref_has, money_ref, OZT_G
    if kind == "faq":
        base = ("Spot is quoted in US dollars per troy ounce. In any other currency it is the dollar price times the exchange rate, "
                "so the local spot price moves with the currency as well as with gold. The LBMA also publishes its benchmark in "
                "currencies including AUD, GBP, EUR, INR and JPY.")
        if not REF or not ref_has("AUD"):
            return base
        when = REF["updated"].strftime("%d %B %Y").lstrip("0")
        return base + f" On {when} a spot price of {money_ref(REF['oz'], 'USD')} was about {money_ref(REF['oz'], 'AUD', 0)} an ounce."
    if not REF:
        return ""
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    loc = []
    if ref_has("AUD"):
        loc.append(f'{money_ref(REF["oz"], "AUD", 0)} (<a href="/gold-price/aud/">gold price in Australian dollars</a>)')
    if ref_has("GBP"):
        loc.append(f'{money_ref(REF["oz"], "GBP", 0)} (<a href="/gold-price/gbp/">gold price in pounds</a>)')
    tail = (" In other currencies that ounce was about " + " and ".join(loc) + ".") if loc else ""
    return (f'<p>The last reported spot price was {money_ref(REF["oz"], "USD")} an ounce on {when}, which is '
            f'{money_ref(REF["oz"] / OZT_G, "USD")} for one gram of pure gold.{tail} Spot moves through the day: the '
            '<a href="/gold-price/usd/">gold price in US dollars</a> page shows the live figure.</p>')


guide("gold-spot-price-explained", "Gold Spot Price Explained: How It Is Set and When It Moves", "Spot price explained",
      "What the gold spot price is: the wholesale price of pure gold per troy ounce in US dollars, who sets it, when it changes and how to convert it to grams.",
      "karat", 7, EX + f'''
<p><strong>The spot price of gold is the price of pure gold traded for immediate delivery in the wholesale market, quoted in US dollars per troy ounce (31.1035 g).</strong> It changes continuously while the main markets are open, set by trading between banks, refiners and dealers in London and by gold futures in New York and Shanghai. Shops, mints and buyers price bars, coins and jewellery as spot plus or minus their own margin, so spot is the reference, not the price a person pays.</p>
{_spot_dated()}
{tbl(["Price", "What it is", "How often it changes", "Who sets it"], [["Spot price", "Wholesale price of pure gold for delivery now", "Continuously while markets are open", "Trading in London, New York and Shanghai"], ["LBMA Gold Price", "Benchmark set by an electronic auction", "Twice a day, 10:30 and 15:00 UK time", "ICE Benchmark Administration"], ["Futures price (COMEX GC)", "Price of 100 oz for delivery in a future month", "Continuously, Sunday evening to Friday afternoon (Chicago time)", "CME Group exchange"], ["Retail price", "What a shop or dealer charges you", "Set by each seller", "Spot plus premium, making charges and tax"]], "Spot price, LBMA Gold Price, futures and retail price compared")}
<h2>How is the spot price of gold determined?</h2>
<p>No single body sets spot. It comes from three kinds of trading that stay close to each other:</p>
<ul><li><strong>The London over the counter market.</strong> Most physical gold trades directly between banks and dealers in London. The Perth Mint notes that these quotes are indications, and dealers read them from Reuters or Bloomberg screens or from the LBMA benchmark.</li>
<li><strong>Futures exchanges.</strong> <a href="/guides/how-to-understand-gold-futures/">Gold futures</a> trade on COMEX in New York and the Shanghai Futures Exchange. According to the Perth Mint, the price of the nearest futures contract is often quoted as the spot price, and arbitrage keeps futures and London prices in line.</li>
<li><strong>Regional physical markets.</strong> The Shanghai Gold Exchange, Dubai and Mumbai have their own markets, where local premiums or discounts to spot reflect demand and duties.</li></ul>
<p>The Royal Canadian Mint describes spot as a price that "continually changes according to market dynamics based on what buyers and sellers are doing", driven mostly by institutional and large investors.</p>
<h2>Is the spot price the same as the LBMA Gold Price?</h2>
<p>No. The LBMA Gold Price is a benchmark set twice a day, at 10:30 and 15:00 UK time, in US dollars per troy ounce, through an electronic auction run by ICE Benchmark Administration (IBA). It replaced the London Gold Fix on 20 March 2015. The LBMA also publishes the benchmark in other currencies, including GBP, EUR, INR, JPY, CNY, SGD, CHF, AUD, CAD and ZAR. Contracts often refer to it because it is one fixed figure for the day; spot is the moving price between and after the auctions. For the US dollar price per ounce and how spot compares with futures, see our <a href="/gold-price/usd/">gold price per ounce today</a> page.</p>
<h2>When does the gold spot price change?</h2>
<p>Spot moves almost around the clock on weekdays, as trading passes from Asia to London to New York. The main COMEX gold contract (GC, 100 troy ounces) trades on CME Globex from Sunday 5:00 p.m. to Friday 4:00 p.m. Chicago time, with a one hour break each day. Since 24 July 2026, CME's smaller 1-Ounce Gold futures contract trades 24 hours a day, seven days a week, apart from short maintenance windows, so some screens can show a gold price moving at the weekend while the main 100 oz contract is closed.</p>
<h2>Bid, ask and spot</h2>
<p>Dealers quote two prices: a <strong>bid</strong> at which they buy and an <strong>ask</strong> at which they sell. The spot price usually shown is the middle of the two. The gap is small in wholesale markets and wider in shops. Our guide to the <a href="/guides/gold-premium-over-spot/">premium over spot</a> shows how to work out what the gap costs you on a bar or coin.</p>
<h2>How to convert the spot price to a price per gram</h2>
<p><strong>Price per gram = spot per troy ounce × exchange rate ÷ 31.1034768.</strong> For a karat, multiply again by its purity (22K is 91.67%, 18K is 75%).</p>
{tbl(["Weight", "24K (pure)", "22K", "21K", "18K"], [["1 gram", money(g()), money(g(22)), money(g(21)), money(g(18))], ["10 grams", money(10 * g()), money(10 * g(22)), money(10 * g(21)), money(10 * g(18))], ["1 tola (11.6638 g)", money(TOLA * g()), money(TOLA * g(22)), money(TOLA * g(21)), money(TOLA * g(18))], ["1 troy ounce", money(SPOT), money(OZT * g(22)), money(OZT * g(21)), money(OZT * g(18))], ["1 kilogram", money(1000 * g(), dp=0), money(1000 * g(22), dp=0), money(1000 * g(21), dp=0), money(1000 * g(18), dp=0)]], "Gold value at the example spot price, by weight and karat")}
<p>The table uses the example spot price of {money(SPOT)} per troy ounce, not a live price. The <a href="/gold-price/">live price board</a> does the same sum for 36 currencies, and the <a href="/tools/gold-unit-converter/">unit converter</a> handles any weight. The exact units and purities are on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page.</p>
<h2>Why do gold spot prices differ between websites?</h2>
<p>Two sites can show different spot prices at the same moment for plain reasons: one may quote a futures contract and another the London market, one may show the bid and another the middle price, and each updates on its own schedule. The gaps are usually small. When you compare a dealer's quote, use the spot price that dealer names, at the time of the quote.</p>
<h2>Why you never pay exactly spot</h2>
<p>Bars and coins cost spot plus a premium for manufacturing, distribution and the dealer's margin. The Perth Mint notes that dealers add a margin to cover price moves, the time needed to gather wholesale sized lots, brokerage and settlement costs. Jewellery adds <a href="/guides/gold-making-charges-explained/">making charges</a> and usually tax. When you sell, buyers pay below spot to cover refining and their margin.</p>
<h2>What moves the spot price</h2>
<p>Interest rates, the US dollar, central bank buying, investment demand and world events all affect the price. Gold Tally International reports the price and its source; we do not forecast it. Our guide to <a href="/guides/what-moves-the-gold-price/">what affects the price of gold</a> explains each driver with past examples, and <a href="/guides/gold-price-history-explained/">gold price history</a> lists the key prices since 1971 with their sources.</p>
<p>To follow spot, the LBMA benchmark and local rates day to day, read <a href="/guides/how-to-track-the-gold-price/">how to track the gold price</a>, or <a href="/guides/how-to-set-a-gold-price-alert/">set a gold price alert</a> to be emailed at a target.</p>''',
      faqs=[("Is the spot price the price I pay?", "No. Spot is the wholesale price for pure gold. Retail buyers pay a premium, and sellers receive a little less than spot."),
            ("Is the gold spot price for 24K gold?", "Yes. Spot is quoted for pure gold. For 22K, 21K or 18K, multiply the price per gram by the purity: 91.67%, 87.5% or 75%."),
            ("Why is the spot price quoted per troy ounce?", "The troy ounce of 31.1035 g is the traditional unit for precious metals and is used by every major market, including the LBMA and COMEX."),
            ("What is the difference between the spot price and the LBMA Gold Price?", "Spot moves continuously. The LBMA Gold Price is a benchmark set by auction twice a day, at 10:30 and 15:00 UK time, run by ICE Benchmark Administration."),
            ("Is the gold spot price the same in every country?", _spot_dated("faq")),
            ("Does the gold price change at the weekend?", "The main COMEX contract (GC) does not trade from Friday 4:00 p.m. to Sunday 5:00 p.m. Chicago time. CME's 1-Ounce Gold futures have traded seven days a week since July 2026, so some screens show weekend moves."),
            ("When does the gold price change?", "Almost continuously on weekdays, from Sunday evening in Chicago (Monday morning in Asia) to Friday afternoon in New York.")],
      tools=[("/gold-price/", "Live Gold Price"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/karat-purity-converter/", "Karat and Purity")],
      keyfigs=[("1 troy ounce", "31.1035 g"), ("LBMA auctions", "10:30 and 15:00 UK"), ("Example spot", money(SPOT))],
      updated="2026-12-14",
      sources=[("LBMA: LBMA Gold Price", "https://www.lbma.org.uk/prices-and-data/lbma-gold-price/lbma-gold-price"),
               ("CME Group: Gold futures and options fact card", "https://www.cmegroup.com/content/dam/cmegroup/market-regulation/files/gold-futures-and-options-fact-card.pdf"),
               ("CME Group: SER 9766, 1-Ounce Gold futures 24/7 trading hours (17 June 2026)", "https://www.cmegroup.com/content/dam/cmegroup/notices/ser/2026/06/ser-9766.pdf"),
               ("The Perth Mint: How are spot prices determined?", "https://www.perthmint.com/news/investor/investor-knowledge/how-are-spot-prices-determined/"),
               ("Royal Canadian Mint: How is the price of gold determined?", "https://www.mint.ca/en/lets-talk-bullion/price-discovery")])

# 10 --------------------------------------------------------------
def _troy_block():
    """Live 24K to 18K table per gram, per troy ounce and per ordinary ounce in USD (server-rendered from the dated reference)."""
    from registry import ref_has, ref_karat_g, money_ref
    pre = ref_has("USD")
    rows = "".join(f'<tr><th scope="row">{k}K <small>{m}</small></th>' + "".join(f'<td>{money_ref(ref_karat_g(k) * w) if pre else "…"}</td>' for w in (1, 31.1034768, 28.349523125)) + "</tr>"
                   for k, m in [(24, "999"), (22, "916"), (21, "875"), (18, "750")])
    return ('<h2>Gold price per troy ounce today, and per ordinary ounce</h2>'
            '<p>Spot gold is quoted in US dollars per troy ounce. The table converts today\'s price for each karat to one gram, one troy ounce and one ordinary ounce, so you can see the 9.7% gap in money. These are melt values of the gold content, before any dealer or jeweller margin.</p>'
            '<div class="tbl-wrap"><table class="tbl"><caption>Gold price per gram, per troy ounce and per avoirdupois ounce in US dollars (spot-based)</caption><thead><tr><th scope="col">Karat</th><th scope="col">Per gram</th><th scope="col">Per troy ounce (31.1035 g)</th><th scope="col">Per ounce (28.3495 g)</th></tr></thead>'
            f'<tbody data-unit-table="USD" data-unit-g="31.1034768" data-unit-g2="28.349523125">{rows}</tbody></table></div>'
            '<p>For the same figures in your own currency, see the <a href="/gold-price/">live gold price</a> page. How the per ounce figure is set each day is explained in <a href="/guides/gold-spot-price-explained/">the gold spot price explained</a>.</p>')


guide("troy-ounce-vs-ounce", "Troy Ounce vs Ounce: How Many Grams in a Troy Ounce?", "Troy ounce vs ounce",
      "Troy ounce vs ounce: a troy ounce is 31.1035 g, an ordinary ounce 28.35 g, so troy is 9.7% heavier. Conversion table and gold price per troy ounce today.",
      "tola", 6, f'''
<p><strong>One troy ounce is exactly 31.1034768 grams (480 grains). One ordinary, or avoirdupois, ounce is 28.349523125 grams (437.5 grains). The troy ounce is about 9.7% heavier.</strong> Gold, silver, platinum and palladium are priced and weighed in troy ounces; food, post and everyday goods use the avoirdupois ounce.</p>
{tbl(["", "Troy ounce (oz t)", "Avoirdupois ounce (oz)"], [["Grams", "31.1034768", "28.349523125"], ["Grains", "480", "437.5"], ["Pennyweights", "20", "18.23"], ["Ounces in a pound", "12 (troy pound, 373.24 g)", "16 (pound, 453.59 g)"], ["Used for", "Gold, silver, platinum, palladium", "Food, post, everyday goods"]], "Troy ounce and avoirdupois ounce compared")}
<h2>How many grams are in a troy ounce?</h2>
<p>A troy ounce is 31.1034768 grams exactly. NIST Handbook 44 defines it as 480 grains, and the grain as 64.79891 milligrams; 480 × 64.79891 mg gives 31.1034768 g. Most price pages round it to 31.1035 g or 31.10 g. The London Bullion Market Association (LBMA) gives the same exact figure. All our tools and price pages use 31.1034768 g (see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>).</p>
<h2>Is a troy ounce the same as an ounce?</h2>
<p>No. When a bullion coin, bar or gold price says "oz", it means the troy ounce. When a kitchen scale, recipe or parcel label says "oz", it means the avoirdupois ounce. One troy ounce equals 1.0971 avoirdupois ounces, and one avoirdupois ounce equals 0.9115 troy ounces.</p>
<h2>Why it matters when you weigh or sell gold</h2>
<p>A kitchen or postal scale set to ounces measures avoirdupois ounces. If a chain reads 1.00 oz on that scale, it weighs 28.35 g, which is 0.9115 troy ounces. Multiply 1.00 by the price per troy ounce and you overstate its gold by 9.7%.</p>
<p>Worked example at the example spot price of {money(SPOT)} per troy ounce (an example figure, not a live price): a 24K piece weighing 1.00 avoirdupois ounce holds 0.9115 oz t of gold, worth {money(SPOT * 0.9114583)}, not {money(SPOT)}. For a karat piece, multiply again by its purity: 22K is 91.67% gold, so the same weight in 22K holds gold worth {money(SPOT * 0.9114583 * 22 / 24)}. The safest habit is to weigh in grams, then convert. The <a href="/tools/gold-value-calculator/">gold value calculator</a> does the purity step for you.</p>
{_troy_block()}
<h2>Troy ounces to grams and kilograms</h2>
{tbl(["Troy ounces", "Grams", "Tola"], [["0.1 oz t", "3.110", "0.267"], ["0.25 oz t", "7.776", "0.667"], ["0.5 oz t", "15.552", "1.333"], ["1 oz t", "31.103", "2.667"], ["10 oz t", "311.035", "26.667"], ["32.1507 oz t", "1,000 (1 kg)", "85.735"], ["100 oz t", "3,110.348", "266.667"]], "Troy ounces to grams and tola")}
<p>One gram is 0.0321507 troy ounces, so 10 g is 0.3215 oz t and 100 g is 3.2151 oz t. One kilogram is 32.1507 troy ounces. Convert any amount in the <a href="/tools/gold-unit-converter/">gold unit converter</a>. For tola, tael, baht and other local weights, see <a href="/guides/gold-weight-units-around-the-world/">gold weight units around the world</a>.</p>
<h2>Why is gold measured in troy ounces?</h2>
<p>Habit and law kept the troy system for precious metals while everyday trade moved to avoirdupois weights. According to the LBMA, the troy ounce, grain and pennyweight have been used to weigh precious metals in England since the 12th century or earlier, and the name is usually traced to the weights used at the medieval fair of Troyes in France, though the origin is not certain. In 1527 the English standard for coinage moved to the troy pound of 12 troy ounces. London bullion trading kept the unit, and world gold and silver prices are still quoted in US dollars per troy ounce.</p>
<h2>Is a troy pound heavier than a pound?</h2>
<p>No, the troy pound is lighter, even though the troy ounce is heavier. A troy pound has 12 troy ounces (373.24 g, 5,760 grains); an avoirdupois pound has 16 ordinary ounces (453.59 g, 7,000 grains). Gold is not traded in troy pounds today, but the difference often appears as a quiz question.</p>
<h2>Pennyweight: the troy unit some buyers use</h2>
<p>A pennyweight (dwt) is 24 grains, or 1.55517384 g, and 20 pennyweights make a troy ounce. Some jewellers and scrap buyers, mainly in the US, quote per pennyweight. To compare a price per pennyweight with a price per gram, divide it by 1.5552.</p>
<h2>Why a 1 oz gold coin weighs more than 31.10 g</h2>
<p>The "1 oz" on a bullion coin is its fine gold content, not what it weighs on a scale. Many coins are 22 karat, so they carry copper or silver as well as one full troy ounce of gold, and the alloy adds weight. Others are 24 karat and weigh almost exactly one troy ounce.</p>
{tbl(["Coin (1 oz size)", "Weight on a scale", "Purity", "Fine gold"], [["American Eagle gold", "33.931 g (1.0909 oz t)", "22K: 91.67% gold, 3% silver, rest copper", "1 oz t"], ["South African Krugerrand", "33.930 g", "22 carat, .9167 fine", "1 oz t (33.930 × 0.9167 = 31.10 g)"], ["Canadian Gold Maple Leaf", "31.11 g", "99.99% gold", "1 oz t"]], "Weight and gold content of three 1 oz gold coins")}
<p>So a Krugerrand that reads 33.93 g on your scale is not overweight, and one that reads 31.10 g is not a genuine 22 carat coin. Our guide on <a href="/guides/how-to-buy-krugerrands/">how to buy Krugerrands</a> gives the weight and gold content of every size, from 1/50 oz to 1 oz. When you sell, a fair offer is based on the fine gold, one troy ounce, and not on the gross weight. The <a href="/guides/how-to-tell-if-gold-is-real/">guide to telling if gold is real</a> covers weight and size checks for coins.</p>
<h2>Bullion bars in troy ounces</h2>
<p>The wholesale market weighs bars in troy ounces too. A London Good Delivery gold bar, the standard bar held in London vaults, must contain between 350 and 430 fine troy ounces of gold (about 10.9 kg to 13.4 kg) at a fineness of at least 995.0 parts per thousand. Under the LBMA rules its gross weight is recorded in troy ounces, in multiples of 0.025, rounded down. Retail bars are often sold by metric weight instead: a 1 kg bar weighs 32.1507 troy ounces and a 100 g bar 3.2151 oz t. See <a href="/guides/how-to-buy-1-kg-gold-bar/">how to buy a 1 kg gold bar</a> for that size.</p>
<h2>Converting a price per troy ounce</h2>
<p>Because world prices are quoted per troy ounce, you often need the same price in another unit. Divide or multiply by these fixed factors:</p>
{tbl(["To get the price per", "Do this to the price per troy ounce"], [["Gram", "Divide by 31.1035"], ["10 grams", "Divide by 3.11035"], ["Tola (11.6638 g)", "Divide by 2.6667"], ["Kilogram", "Multiply by 32.1507"], ["Ordinary (avoirdupois) ounce", "Multiply by 0.9115"], ["Pennyweight", "Divide by 20"]], "Converting a gold price per troy ounce to other units")}
<p>Example at the example price of {money(SPOT)} per troy ounce (not a live price): one gram of pure gold is {money(SPOT / 31.1034768)}, and one kilogram is {money(SPOT * 32.1507466)}. These are spot values for 24K gold; for a lower karat, multiply by its purity, such as 0.75 for 18K. The <a href="/guides/tola-to-grams/">tola to grams guide</a> works through the same steps for South Asian prices.</p>''',
      faqs=[("How many grams in a troy ounce of gold?", "31.1034768 grams exactly, usually rounded to 31.1035 g or 31.10 g. A troy ounce is about 9.7% heavier than an ordinary ounce of 28.3495 g."),
            ("Does \"oz\" on a gold coin mean troy ounce?", "Yes. Weights on bullion coins and bars, and gold prices per ounce, use the troy ounce even when they write only \"oz\". On a coin it means the fine gold content: a 22 carat 1 oz Krugerrand weighs 33.93 g on a scale and holds one troy ounce of gold."),
            ("How many troy ounces in a kilo?", "32.1507 troy ounces in one kilogram."),
            ("Is the gold price per ounce for a troy ounce?", "Yes. Spot gold prices per ounce, such as the LBMA Gold Price, are per troy ounce of pure gold. To get the price per ordinary ounce, multiply by 0.9115; to get the price per gram, divide by 31.1035."),
            ("Can I weigh gold on a kitchen scale?", "You can, if it shows grams and is accurate to at least 0.1 g. Do not use its ounce setting: it shows avoirdupois ounces, which are 9.7% lighter than troy ounces.")],
      tools=[("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/", "Live Gold Price")],
      keyfigs=[("1 troy ounce", "31.1035 g"), ("1 ounce", "28.3495 g"), ("1 kilo", "32.1507 oz t")],
      sources=[("NIST Handbook 44 (2026), Appendix C: General Tables of Units of Measurement (troy and avoirdupois tables, grain = 64.79891 mg)", "https://www.nist.gov/document/2026-nist-handbook-44-appendix-c"),
               ("LBMA: The Troy Ounce (origin, 1527 troy pound standard, 1 troy ounce = 31.1034768 g)", "https://www.lbma.org.uk/wonders-of-gold/items/the-troy-ounce"),
               ("The Perth Mint: Troy ounce vs ounce, what's the difference?", "https://www.perthmint.com/news/investor/investor-knowledge/troy-ounce-vs-ounce-whats-the-difference/"),
               ("United States Mint: American Eagle Gold Proof Coin specifications (1 oz: 1.0909 oz t, 33.931 g, 91.67% gold)", "https://www.usmint.gov/learn/coins-and-medals/collectible-coins/american-eagle/gold-proof"),
               ("The Royal Mint: South African 2017 Gold Krugerrand One Ounce (33.930 g, .9167 fine)", "https://www.royalmint.com/collect/archive/south-african-2017-gold-krugerrand-one-ounce-gold-coin"),
               ("Royal Canadian Mint: 2025 Gold Maple Leaf 1 oz, 99.99% pure (31.11 g)", "https://www.mint.ca/en/shop/coins/2025/2025-gml-1-oz-9999-pure-gold-coin-bullion"),
               ("LBMA Good Delivery Rules: technical specifications for gold bars (350 to 430 fine troy ounces, 995.0 minimum)", "https://www.lbma.org.uk/publications/good-delivery-rules/technical-specifications")],
      updated="2026-12-25")

# 11 --------------------------------------------------------------
_w18 = [2, 5, 10, 20]
guide("18k-vs-14k-gold", "18K vs 14K gold: price, durability and colour", "18K vs 14K",
      "18K gold has more gold and a richer colour; 14K is harder and cheaper. A clear comparison for rings, chains and everyday jewellery.",
      "karat", 7, EX + f'''
<p><strong>18K gold is 75% pure gold (hallmark 750) and 14K is 58.5% (hallmark 585), so 18K holds about 28% more gold per gram, has a richer yellow colour and costs more.</strong> 14K has more alloy, which makes it harder and more resistant to scratches and bending. When sold for scrap, each is valued by its gold content.</p>
{tbl(["", "18K", "14K"], [["Gold content", "75%", "58.5%"], ["Fineness mark", "750", "585"], ["Other marks", "18K, 18ct, 18KT", "14K, 14ct, 14KT"], ["Alloy metals", "25%", "41.5%"], ["Price per gram (example)", money(g(18)), money(g(14))], ["Scratch and dent resistance", "Good", "Better"], ["Colour of yellow gold", "Deeper, warmer yellow", "Paler yellow"]], "18K and 14K compared")}
<h2>What do 18K and 14K mean?</h2>
<p>A karat is one 24th part. 18K gold is 18 parts gold in 24, which is 75%. 14K gold is 14 parts in 24, which is 58.33%, but the hallmark standard used in practice is 585 parts per thousand, or 58.5% (see <a href="/guides/what-is-585-gold/">what 585 gold means</a>). The rest of the alloy is usually silver, copper, zinc, and in some white golds nickel or palladium. The mix of these metals sets the colour and hardness. Our <a href="/guides/gold-karats-explained/">gold karats guide</a> covers every karat from 9K to 24K, and the <a href="/guides/gold-facts-and-figures/">gold facts and figures page</a> lists the standard purities.</p>
<p>In the United Kingdom, 750 and 585 are two of the six legal fineness standards for gold, alongside 375, 916.6, 990 and 999, according to the UK government's hallmarking guidance notes. A fineness mark means the metal is not less than the stated standard. Gold items weighing 1 gram or more that are sold in the UK as gold must carry a full hallmark from an assay office; items under 1 gram are exempt. See <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a> for how marks differ between countries.</p>
<p>In the United States, the Federal Trade Commission's Guides for the Jewelry, Precious Metals, and Pewter Industries (16 CFR Part 23) say the word "gold" on an alloy should be preceded by a correct karat designation, such as "14 Karat Gold" or "18 Kt. Gold". The guides apply the tolerances set by the National Gold and Silver Stamping Act; our guide to <a href="/guides/14k-gold-stamp-meaning/">what a 14K stamp means</a> works out the lowest gold content those tolerances allow in a piece marked 14K.</p>
<h2>How 18K and 14K are marked in the UK, India and the US</h2>
<p>The two karats carry the same numbers in most countries, but the rules behind the marks differ. In India, the Bureau of Indian Standards standard IS 1417:2016 lists 18 carat as fineness 750 and 14 carat as 585 for jewellery and artefacts, alongside 22 carat (916), and allows no negative tolerance on gold content. A BIS hallmark on jewellery carries the BIS mark, the purity in carat and fineness, the assay centre's mark and the jeweller's mark: see <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark</a>.</p>
{tbl(["Country", "18K mark", "14K mark", "Who checks the mark", "Shortfall allowed"],
     [["United Kingdom", "750", "585", "An independent assay office, for gold items of 1 gram or more", "None: not less than the standard"],
      ["India", "18 carat, 750", "14 carat, 585", "A BIS recognised assaying and hallmarking centre", "None"],
      ["United States", "18K, 18 Kt.", "14K, 14 Kt.", "The maker or seller, under the FTC guides", "Small tolerances under the National Gold and Silver Stamping Act"]],
     "How 18K and 14K are marked in three markets")}
<p>Because UK and Indian hallmarks allow no shortfall, a piece hallmarked 585 in either country holds at least 58.5% gold, and one hallmarked 750 at least 75%.</p>
<h2>How much more gold is in 18K?</h2>
<p>18K contains 750 parts of gold per thousand and 14K contains 585. Dividing one by the other gives 1.282, so 18K holds 28.2% more gold than 14K of the same weight. This is the main reason 18K costs more. The table shows the pure gold in pieces of common weights and their metal value at the example price.</p>
{tbl(["Item weight", "Pure gold in 18K", "Pure gold in 14K", "18K metal value (example)", "14K metal value (example)"],
     [[f"{w} g", f"{w * 0.75:.2f} g", f"{w * 0.585:.2f} g", money(melt(w, 18)), money(melt(w, 14))] for w in _w18], "Gold content and metal value by weight")}
<p>The metal value is only part of a shop price. Making charges, design, brand, stones and the seller's margin are added on top, so the gap between an 18K and a 14K ring in a shop can be larger or smaller than the gap in gold. <a href="/guides/how-jewellery-prices-are-calculated/">How jewellery prices are calculated</a> breaks down each part, and the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> lets you add a making charge to the gold value.</p>
<h2>Which is more durable?</h2>
<p>Pure gold is soft. Adding harder metals such as copper makes the alloy stronger, so 14K, with 41.5% alloy, is generally harder and more resistant to scratches and dents than 18K, with 25% alloy. Exact hardness depends on the alloy recipe and how the metal was worked, so two 18K pieces from different makers can differ. For rings, bracelets and chains worn every day, many buyers choose 14K for this reason. 18K is still strong enough for fine jewellery, including rings and settings, if it is made with an adequate thickness.</p>
<h2>Does 18K weigh more than 14K?</h2>
<p>Yes, for the same size. Gold is dense: the LBMA gives pure gold a density of 19.32 g per cubic centimetre at room temperature, and an 18K alloy with equal parts silver and copper about 15.4. 14K has more of the lighter metals, so a 14K ring of the same dimensions weighs less than an 18K one. The exact figure depends on the alloy.</p>
<h2>Colour: yellow, white and rose</h2>
<p>With more gold, 18K yellow gold is a deeper, warmer yellow. 14K yellow is paler. In rose gold, the pink comes from copper, so the share of copper changes the shade. White gold in both karats is usually plated with rhodium, so 18K and 14K white gold look much alike when new. As the plating wears, the colour of the alloy underneath shows. <a href="/guides/white-gold-vs-yellow-gold/">White gold vs yellow gold</a> explains the alloys and replating.</p>
<h2>Skin sensitivity and nickel</h2>
<p>Gold itself rarely causes skin reactions. Nickel, used in some white gold alloys, is a common cause of contact allergy. In the European Union, REACH Annex XVII entry 27 limits nickel release from items in prolonged contact with the skin, such as rings, necklaces and earrings, to 0.5 micrograms per square centimetre per week, and from piercing posts to 0.2. Rules outside the EU differ. If you react to nickel, ask the seller whether the alloy is nickel free, whatever the karat.</p>
<h2>Which keeps its value better?</h2>
<p>Both are valued by gold content when sold as scrap. A buyer weighs the piece, applies the purity, and pays a share of the metal value. 18K has more gold per gram, so the same weight returns more money. Design value, brand and stones are rarely paid for by scrap buyers. Our guide to <a href="/guides/how-to-sell-gold-safely/">selling gold safely</a> explains how buyers calculate their offers, and <a href="/guides/how-much-is-a-14k-gold-chain-worth/">how much is a 14K gold chain worth</a> works through 14K values in detail.</p>
<h2>How to choose</h2>
<ul><li><strong>Wear:</strong> for pieces that take knocks every day, 14K resists scratches better.</li>
<li><strong>Colour:</strong> for a deep yellow, 18K is closer to traditional high karat gold.</li>
<li><strong>Budget:</strong> 14K uses less gold per gram, so it usually costs less.</li>
<li><strong>Local custom:</strong> some markets favour higher karats such as 21K and 22K. See <a href="/guides/22k-vs-24k-gold/">22K vs 24K gold</a>.</li></ul>
<p>Check today's prices on the <a href="/gold-price/18k/">18K gold price</a> and <a href="/gold-price/14k/">14K gold price</a> pages before you compare offers.</p>''',
      faqs=[("Is 18K or 14K better for an engagement ring?", "Both are used. 14K is harder and costs less; 18K has more gold and a deeper colour. Choose by how you wear it, your budget and the colour you prefer."),
            ("How much more gold is in 18K than 14K?", "18K is 75% gold and 14K is 58.5%, so 18K contains about 28% more gold for the same weight."),
            ("Which holds value better, 18K or 14K?", "Each holds value in proportion to its gold content. When sold as scrap, 18K returns more per gram because it contains more gold."),
            ("Is 14K gold real gold?", "Yes. 14K is a gold alloy that is 58.5% pure gold throughout, marked 585 or 14K. It is not plated."),
            ("Does 14K gold tarnish?", "14K does not rust, but the copper and silver in the alloy can dull slightly over time. Regular cleaning restores the shine. See our guide to cleaning gold jewellery.")],
      tools=[("/tools/karat-purity-converter/", "Karat and Purity"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/gold-price/18k/", "18K gold price"), ("/gold-price/14k/", "14K gold price")],
      keyfigs=[("18K", "75% gold"), ("14K", "58.5% gold"), ("18K vs 14K", "28% more gold")],
      sources=[("UK Government: Hallmarking guidance notes (November 2022), legal fineness standards and weight thresholds", "https://assets.publishing.service.gov.uk/media/63a333b9d3bf7f37654767e0/hallmarking-guidance-notes.pdf"),
               ("eCFR: 16 CFR Part 23, Guides for the Jewelry, Precious Metals, and Pewter Industries", "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-23"),
               ("LBMA: Density of gold", "https://www.lbma.org.uk/wonders-of-gold/items/density-of-gold"),
               ("ECHA: Nickel restriction, REACH Annex XVII entry 27, items in prolonged contact with the skin", "https://echa.europa.eu/documents/10162/13641/nickel_restriction_prolonged_contact_skin_en.pdf/b6f35357-da40-4a04-8085-fe42f6f543ab"),
               ("Bureau of Indian Standards: IS 1417:2016, Gold and gold alloys, jewellery and artefacts, fineness and marking", "https://consumerhelpline.gov.in/public/assets/docs/bis/1417.pdf")],
      updated="2027-01-01")

# 12 --------------------------------------------------------------
guide("how-to-tell-if-gold-is-real", "How to Tell if Gold Is Real: 5 Home Checks and Pro Tests", "Is my gold real?",
      "How to tell if gold is real: check the hallmark, plating marks, wear, a magnet and density at home, what each proves, and when to get an XRF or fire assay.",
      "mark", 8, f'''
<p><strong>No home test proves that gold is genuine. A hallmark, a magnet and a careful density check can raise doubts or reassure you, but only a professional test, such as XRF analysis or fire assay, settles the question.</strong> At home, check five things in this order: the hallmark, plating marks such as GP or GF, wear at the edges, a magnet and the density. Stop if one gives a clear warning and have the piece tested.</p>
{tbl(["Test", "What it can show", "Damage", "Reliability"],
     [["Hallmark and stamps", "Claimed purity, maker, plating marks", "None", "Good evidence, but marks can be faked"],
      ["Visual wear check", "Base metal showing through plating", "None", "Useful warning sign only"],
      ["Magnet", "Presence of magnetic base metal", "None", "Rules items out, never proves gold"],
      ["Density (water displacement)", "Whether weight fits the volume", "None", "Good for solid items without stones"],
      ["Electronic tester", "Approximate karat from conductivity", "None", "Moderate, depends on the device"],
      ["Acid test", "Approximate karat", "Scratch on the item", "Moderate, tests the surface"],
      ["XRF analyser", "Composition of the metal", "None", "High for solid metal"],
      ["Fire assay", "Exact gold content", "Removes a sample", "Reference method"]], "Gold tests compared")}
<h2>1. Look for a hallmark</h2>
<p>Find a fineness number such as 375, 585, 750, 916 or 999, or a karat mark such as 14K or 18ct. Our <a href="/guides/gold-karats-explained/">gold karat chart</a> shows which number matches which karat. In the United Kingdom, a full hallmark has three compulsory marks: the sponsor's or maker's mark, the fineness mark and the assay office mark, according to the UK government's hallmarking summary. A date letter is optional. Gold items under 1 gram do not have to be hallmarked there. Our <a href="/guides/gold-hallmarks-explained/">hallmark guide</a> explains each mark. In India, a BIS hallmark has three parts: the BIS logo, the purity grade such as 22K916, and a six character HUID that you can look up in the BIS CARE app: see <a href="/guides/check-bis-hallmark-huid/">how to check a BIS hallmark and HUID</a>. A genuine mark is good evidence, but marks can be faked, so treat a mark as a claim to check. Where there is no national hallmarking office to check the stamp, as in Nigeria, where we could find none, the stamp is only the maker's claim: Lagos market traders told Nairametrics in October 2025 that they look for a stamp such as 22K or 18K on the hook or clasp, and a Lagos jewellery designer warned that even such stamps can be faked (News Central TV, 27 March 2025). Our <a href="/guides/gold-rate-in-lagos-today/">gold rate in Lagos</a> page sets out how buyers in the city's markets check gold.</p>
<h2>2. Read plating marks</h2>
<p>Some marks say the piece is not solid gold. In the United States, the Federal Trade Commission's jewelry guides set the minimums behind these terms.</p>
{tbl(["Mark", "Meaning", "US minimum (FTC, 16 CFR Part 23)"],
     [["GF, Gold Filled", "Gold alloy bonded to a base metal", "Gold layer at least 1/20 of the total metal weight, at least 10K"],
      ["RGP, Rolled Gold Plate", "Thinner bonded layer", "At least 1/40 of the total metal weight, at least 10K"],
      ["GP, GEP, Gold Electroplate", "Thin electroplated layer", "At least 0.175 microns of fine gold equivalent, at least 10K"],
      ["HGE, Heavy Gold Electroplate", "Thicker electroplated layer", "At least 2.5 microns, at least 10K"],
      ["Vermeil", "Gold over sterling silver", "At least 2.5 microns, at least 10K, over sterling silver"]], "Plating marks")}
<p>These items contain little gold. <a href="/guides/gold-plated-vs-gold-filled-vs-vermeil/">Gold plated vs gold filled vs vermeil</a> explains what each is worth.</p>
<h2>3. Check for wear</h2>
<p>Look closely at edges, clasps and the inside of rings with a magnifier. A different colour metal showing through suggests plating. Solid gold stays the same colour all the way through, however worn.</p>
<h2>4. The magnet check</h2>
<p>Gold is not magnetic. If a strong magnet pulls the piece, it contains a magnetic base metal such as iron or nickel. If it does not, the piece may still not be gold, since copper, brass, lead and tungsten are not attracted either. Clasps often contain a steel spring, so test the main body. Our guide <a href="/guides/magnet-test-for-gold/">does gold stick to a magnet</a> explains what the test can and cannot show.</p>
<h2>5. Check the density</h2>
<p>Gold is very dense. The Royal Society of Chemistry gives pure gold a density of 19.3 g per cubic centimetre, and the LBMA notes that the way density changes with alloy composition is what lets the Archimedes principle detect fake or under-standard gold. The LBMA gives about 15.4 for one common 18K alloy and around 11 for 9K gold sold in the UK.</p>
<p>To measure it, weigh the item dry on a scale that reads to 0.01 g. Then hang it on a thin thread in a glass of water standing on the scale, without touching the sides or bottom, and note how much the reading rises. That rise in grams equals the volume in cubic centimetres. Divide the dry weight by the volume.</p>
{tbl(["Material", "Density (g/cm³)", "Volume of a 10 g piece", "Water reading rise"],
     [["Pure gold", "19.3", "0.52 cm³", "0.52 g"], ["18K (silver and copper alloy)", "about 15.4", "0.65 cm³", "0.65 g"], ["9K (UK)", "about 11", "0.91 cm³", "0.91 g"]], "Density check for a 10 g item")}
<p>The differences are small, so the test needs a precise scale and works best on solid items of 10 g or more. Stones, hollow parts and solder make the result unreliable. A density far below the claimed karat is a reason to have the piece tested. A matching density does not rule out a fake with a dense metal core, such as tungsten, which is why large bars are tested professionally.</p>
<h2>Tests to leave to professionals</h2>
<ul><li><strong>Acid testing</strong> uses corrosive acids on a scratch from the piece. It tests the surface, so thick plating can mislead it.</li>
<li><strong>Electronic testers</strong> measure conductivity and are quick and non-destructive, but results vary between devices.</li>
<li><strong>XRF analysers</strong> fire X-rays at the item and read the X-rays given back, which are characteristic of each element. The Sheffield Assay Office describes XRF as non-destructive and able to analyse a spot as small as 0.3 mm.</li>
<li><strong>Fire assay</strong> melts a small sample to measure the gold exactly. The Sheffield Assay Office lists it among the reference methods for testing jewellery.</li></ul>
<p>Many jewellers and gold buyers will test an item for free or a small fee. Ask for the result in writing before you buy or <a href="/guides/how-to-sell-gold-safely/">sell</a>, and use the <a href="/tools/gold-value-calculator/">gold value calculator</a> to turn the confirmed karat and weight into a metal value. Compare it with today's <a href="/gold-price/">live gold price</a>.</p>
<h2>Bars and coins</h2>
<p>Investment bars come with their own checks: the refiner's mark, a serial number and, for small bars, a sealed assay card. <a href="/guides/how-to-read-a-gold-assay-card/">How to read a gold assay card</a> explains what the card should show, <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a> covers the signs of a counterfeit, and <a href="/guides/how-to-spot-fake-gold-coins/">how to spot fake gold coins</a> lists the weights and sizes to check.</p>
<p>Fake gold is often sold through scams. <a href="/guides/how-to-avoid-gold-scams/">Gold scams: warning signs and how to avoid them</a> lists the common schemes and where to report them.</p>''',
      faqs=[("Does real gold stick to a magnet?", "No. If a piece is attracted to a magnet, it is not solid gold, though a piece that does not react is not proven gold either."),
            ("What is the most reliable gold test?", "Fire assay measures gold content exactly but removes a small sample. XRF analysis is non-destructive and is used by assay offices, refiners and many buyers."),
            ("Can I test gold at home?", "You can check hallmarks, plating marks, wear, magnetism and density at home. These checks can raise doubts but cannot prove a piece is genuine."),
            ("How do I check the hallmark on gold?", "Look with a magnifier for a fineness number such as 585, 750 or 916, or a karat mark such as 18K. A UK hallmark adds a sponsor's mark and an assay office mark; an Indian BIS hallmark shows the BIS logo, a grade such as 22K916 and a six character HUID you can verify in the BIS CARE app."),
            ("Does a hallmark prove gold is real?", "A hallmark from a recognised assay office is strong evidence, but marks can be faked. If the price or seller seems wrong, have the piece tested."),
            ("What does GF or GP on gold mean?", "GF means gold filled and GP means gold plated. Both are base metal with a gold layer, so the item is not solid gold.")],
      tools=[("/tools/karat-purity-converter/", "Karat and Purity"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/", "Live Gold Price")],
      keyfigs=[("Density of pure gold", "19.3 g/cm³"), ("18K alloy density", "about 15.4 g/cm³")],
      sources=[("Royal Society of Chemistry: Periodic table, gold (density 19.3 g/cm³)", "https://periodic-table.rsc.org/element/79/gold"),
               ("LBMA: Density of gold", "https://www.lbma.org.uk/wonders-of-gold/items/density-of-gold"),
               ("Sheffield Assay Office: Explaining XRF and how it has revolutionised precious metal analysis", "https://assayoffice.co.uk/news/explaining-xrf-and-how-it-has-revolutionised-precious-metal-analysis"),
               ("Sheffield Assay Office: Jewellery testing", "https://www.assayoffice.co.uk/analytical-services/jewellery-testing"),
               ("Legal Information Institute: 16 CFR 23.3, misrepresentation as to gold content", "https://www.law.cornell.edu/cfr/text/16/23.3"),
               ("Legal Information Institute: 16 CFR 23.4, misuse of the word vermeil", "https://www.law.cornell.edu/cfr/text/16/23.4"),
               ("UK Government: Hallmarking is the law, guidance summary", "https://www.gov.uk/government/publications/hallmarking-guidance-notes/hallmarking-is-the-law-guidance-summary"),
               ("Bureau of Indian Standards: hallmarking FAQ (IS 1417 grades such as 22K916, HUID)", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq"),
               ("Press Information Bureau, 4 March 2023: six-digit HUID compulsory for sale of hallmarked gold jewellery (Verify HUID)", "https://pib.gov.in/PressReleasePage.aspx?PRID=1904262"),
               ("Nairametrics: Where to buy gold in Lagos, 5 markets every buyer should know (25 October 2025)", "https://nairametrics.com/2025/10/25/where-to-buy-gold-in-lagos-5-markets-every-buyer-should-know/2/"),
               ("News Central TV: Beware of fake gold, Uzoamaka Ezeugwa (27 March 2025)", "https://newscentraltv.com/beware-of-fake-gold-uzoamaka-ezeugwa-shares-tips-on-investing-wisely-in-jewellery/")],
      updated="2026-12-13")

# 13 --------------------------------------------------------------
guide("gold-plated-vs-gold-filled-vs-vermeil", "Gold plated vs gold filled vs vermeil", "Plated, filled, vermeil",
      "What gold plated, gold filled and vermeil jewellery contain, how long each lasts, and what each is worth when sold.",
      "bill", 7, f'''
<p><strong>Gold plated jewellery has a thin film of gold over base metal, gold filled has a bonded layer of gold alloy that makes up at least 1/20 of the metal's weight, and vermeil is sterling silver plated with gold.</strong> Only solid gold is gold all the way through, so plated, filled and vermeil pieces are worth far less when sold: the table compares all five types.</p>
{tbl(["Type", "What it is", "Marks", "Scrap value"], [["Solid gold", "Gold alloy all the way through", "9K to 24K, 375 to 999", "Full gold content"], ["Gold filled", "A thick gold layer bonded to a base metal core, at least 1/20 of the weight", "GF, 1/20 14K GF", "Small"], ["Rolled gold plate", "The same bonded layer, at least 1/40 of the weight", "RGP, 1/40 12K R.G.P.", "Small"], ["Vermeil", "Gold plating over sterling silver", "925 with vermeil", "Mostly the silver"], ["Gold plated", "A very thin gold layer over base metal", "GP, GEP, HGE", "Negligible"]], "Gold jewellery types")}
<h2>What does GP mean on jewellery?</h2>
<p>GP stands for gold plated: a thin layer of gold over another metal, usually brass, copper or steel. A piece stamped 14K GP or 18K GP is not 14K or 18K gold; the karat describes only the plating. The same is true of GEP, HGE, RGP and GF, and a stamp such as "1/20 12K GF" means that 1/20 of the metal's weight is 12K gold alloy and the rest is base metal. The table lists each mark, the minimum gold layer the US Federal Trade Commission's jewelry guides set for it where one exists, and what a scrap buyer pays for.</p>
{tbl(["Mark", "What it means", "Gold layer (US FTC minimum)", "Scrap value"],
     [["GP, 14K GP, 18K GP", "Gold plated: a thin gold layer over base metal", "At least 10K gold; if electroplated, equal to at least 0.175 microns of fine gold; if bonded mechanically, at least 1/40 of the weight of the metal", "Negligible"],
      ["GEP, G.E.P.", "Gold electroplate: gold deposited by electric current", "At least 10K gold, equal to at least 0.175 microns of fine gold", "Negligible"],
      ["HGE, H.G.E.", "Heavy gold electroplate: a thicker electroplated layer", "At least 10K gold, equal to at least 2.5 microns of fine gold", "Negligible"],
      ["RGP, 1/40 12K R.G.P.", "Rolled gold plate: a gold alloy sheet bonded to base metal", "At least 10K, at least 1/40 of the weight of the metal", "Small"],
      ["GF, 1/20 14K GF, 1/20 12K GF", "Gold filled: a thicker bonded gold alloy layer", "At least 10K, at least 1/20 of the weight of the metal", "Small, from the gold layer only"],
      ["Vermeil, 925 with vermeil", "Gold plating over sterling silver", "At least 10K gold, equal to at least 2.5 microns of fine gold, over sterling silver (925)", "Mostly the silver"]], "Plated and filled gold marks and what they mean")}
<p>Worked example: a 10 g bracelet stamped 1/20 14K GF contains at least 0.5 g of 14K gold alloy, which holds about 0.29 g of pure gold. At an example spot price of {money(SPOT)} per ounce, that gold is worth about {money(melt(0.5, 14))} before a refiner's charges, against {money(melt(10, 14))} for a solid 14K bracelet of the same weight. This is why a buyer who tests the piece pays little for it. These marks are US terms; other countries set their own rules. To check whether an unmarked piece is solid, see <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real</a>.</p>
<h2>Gold plated</h2>
<p>Plating deposits a very thin film of gold, often measured in microns, over brass, copper or steel. In the United States, the FTC's jewelry guides allow "gold plated" and "gold electroplate" on an electroplated item only when the layer is at least 10K gold equal to 0.175 microns of fine gold, and "heavy gold electroplate" for 2.5 microns. It looks like gold when new and wears through with use. Once it wears through, copper or brass underneath can react with sweat and leave a green mark on the skin: see <a href="/guides/why-does-gold-turn-skin-green/">why gold turns your skin green</a>. It has almost no gold value.</p>
<h2>Gold filled</h2>
<p>Gold filled jewellery has a much thicker layer of gold alloy bonded to its core. In the United States, the FTC's jewelry guides allow "gold filled" only when the layer is at least 10K and makes up at least 1/20 of the weight of the metal in the item. Rolled gold plate is made the same way with a thinner layer, at least 1/40 of the weight, so "R.G.P." marks a plated item, not solid gold. It can last many years, but scrap buyers pay little because most of the weight is base metal.</p>
<h2>Vermeil</h2>
<p>Vermeil is sterling silver coated in gold. In the United States, the FTC's jewelry guides allow the word "vermeil" only for sterling silver plated with gold of at least 10K, equal to at least 2.5 microns of fine gold. It is a good middle ground for appearance and price. Its resale value comes mainly from the silver: <a href="/guides/sterling-silver-value/">what sterling silver is worth</a> shows the value of 925 silver per gram, 92.5% of its weight times the silver price.</p>
<h2>UK rules: gold plated silver and bonded gold</h2>
<p>The United Kingdom controls these words more tightly than the US. Guidance from the British Hallmarking Council, first approved in April 2013 and last amended in 2023, says gold plated silver is hallmarked as silver, not as gold. When a seller uses the word "gold" or a gold fineness on such a piece, the item must also be described as silver, and "gold" must be followed directly by "plated", as in "18ct gold plated silver ring". The word vermeil may be added, but only together with "gold plated" and "silver"; the guidance gives "22ct gold vermeil ring" as a misleading description. "Silver gilt" is allowed when no gold fineness is stated.</p>
<p>The same guidance sets the gold layer on plated silver at a fineness of at least 375 (9 carat) and says it should not exceed 2 microns. In the US, vermeil needs at least 2.5 microns of fine gold, so the two thickness figures do not overlap. Check which country's rule a seller is following when a listing says vermeil.</p>
<p>For bonded gold, the UK term that covers gold filled and rolled gold, a 2012 British Hallmarking Council statement bans standalone fineness marks such as 9k, 14k or 18k. A fineness may appear only next to the words "bonded gold", "rolled gold" or "gold plated", as in "925 &amp; 18ct bonded gold". Bonded gold on a base metal core cannot be hallmarked, and the bonded layer must be at least 375 and match a recognised UK standard, so a layer of about 10K can be described only as 9 carat.</p>
{tbl(["Rule", "United States (FTC jewelry guides)", "United Kingdom (British Hallmarking Council guidance)"],
     [["Vermeil", "Sterling silver plated with gold of at least 10K, at least 2.5 microns of fine gold", "Allowed only with the words gold plated and silver; layer at least 375 (9ct), not over 2 microns"],
      ["Gold filled or bonded gold", "Layer at least 10K and at least 1/20 of the metal's weight", "Called bonded or rolled gold; layer at least 375 (9ct)"],
      ["Karat or fineness mark", "Shown with the plating term, as in 14K R.G.P. or 12K G.E.P.", "No standalone gold fineness marks; fineness only next to bonded gold, rolled gold or gold plated"],
      ["Hallmark", "Not covered by these guides", "Plated silver is hallmarked as silver; a base metal core cannot be hallmarked"]],
     "Plated gold rules in the US and the UK")}
<p>Other countries set their own rules. For how solid gold is marked around the world, see <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a>.</p>
<h2>How long does each last?</h2>
<p>No US or UK rule sets a lifespan in years. The FTC guides allow plating terms only where the layer gives "reasonable durability", and its consumer advice warns that gold plating can wear away with use. What decides how long a piece looks like gold is the thickness of the layer and how much it rubs. A gold filled layer is set as a share of weight, at least 1/20 of the metal, while electroplate is set in microns, from 0.175 for gold electroplate to 2.5 for heavy gold electroplate. Rings and bracelets rub against skin and surfaces more than earrings and pendants, so they wear through first. <a href="/guides/how-to-clean-gold-jewellery/">How to clean gold jewellery</a> covers gentle methods that do not rub the surface away.</p>
<h2>What are they worth when sold?</h2>
<p>A buyer who tests a piece pays for the metal it really contains. Plated items hold so little gold that buyers pay little or nothing for it. Gold filled holds a small amount, as the worked example above shows. Vermeil is valued mainly as silver: a 10 g vermeil piece in 925 silver contains 9.25 g of pure silver, worth about {money(9.25 * SILVER / OZT)} at an example silver price of {money(SILVER)} per troy ounce, before the buyer's margin. A solid 14K piece of the same weight would hold {money(melt(10, 14))} of gold at the example gold price. Check today's figures on the <a href="/gold-price/14k/">14K gold price</a> and <a href="/silver-price/usd/">silver price</a> pages, and see <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a> for how buyers make their offers.</p>
<h2>Which to choose</h2>
<p>Only solid gold keeps its full metal value. Plated, gold filled and vermeil pieces cost less to buy and are worth little as metal, and gold filled and vermeil usually wear better than thin plating. Compare by the layer, the base metal and the marks, not by the colour.</p>''',
      faqs=[("What does GP mean on gold jewellery?", "GP means gold plated: a thin layer of gold over base metal. A 14K GP or 18K GP stamp describes the plating only, so the piece is not solid gold and has almost no scrap value."),
            ("Is gold filled worth anything?", "A little. The gold layer is at least 1/20 of the weight, so the gold content is small compared with solid gold."),
            ("Does vermeil tarnish?", "The gold layer can wear over time, exposing the silver beneath, which can tarnish."),
            ("Is vermeil real gold?", "Vermeil has a real gold layer, but the piece is sterling silver underneath. In the US the layer must be at least 10K and 2.5 microns of fine gold. Its value when sold comes mainly from the silver."),
            ("Can gold plated jewellery be hallmarked in the UK?", "Gold plated silver is hallmarked as silver, not gold. Plated or bonded gold on a base metal core cannot be hallmarked, and standalone gold marks such as 14k are not allowed on it.")],
      tools=[("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/karat-purity-converter/", "Karat and Purity")],
      keyfigs=[("Gold filled minimum", "1/20 by weight")],
      sources=[("US Code of Federal Regulations: 16 CFR 23.3, misrepresentation as to gold content (gold filled, rolled gold plate, electroplate)", "https://www.law.cornell.edu/cfr/text/16/23.3"),
               ("US Code of Federal Regulations: 16 CFR 23.4, misuse of the word vermeil (sterling silver, at least 10K, 2.5 microns)", "https://www.law.cornell.edu/cfr/text/16/23.4"),
               ("US Federal Trade Commission: Buying platinum, gold and silver jewelry (karat marks, gold plating wears away)", "https://consumer.ftc.gov/articles/buying-platinum-gold-and-silver-jewelry"),
               ("UK Government and British Hallmarking Council: Permitted descriptions for gold plated silver articles in the UK (updated 18 December 2023)", "https://www.gov.uk/government/publications/gold-plated-silver-articles-guidance-on-description/permitted-descriptions-for-gold-plated-silver-articles-in-the-uk"),
               ("UK Government: Ban on standalone gold marks on bonded gold (British Hallmarking Council, 10 April 2012)", "https://www.gov.uk/government/news/ban-on-standalone-gold-marks-on-bonded-gold")],
      corrections=[("2026-12-12", "The marks table gave no FTC minimum for GP or vermeil. Under 16 CFR 23.3, gold plated needs at least 10K gold and 0.175 microns of fine gold if electroplated, or 1/40 of the weight if bonded mechanically; under 16 CFR 23.4, vermeil needs at least 10K gold and 2.5 microns over sterling silver. Both rows and the text now state them."), ("2026-12-10", "The table listed RGP (rolled gold plate) as a thin electroplated layer. Under 16 CFR 23.3 rolled gold plate is a bonded layer of at least 1/40 of the weight; it now has its own row, and the FTC minimums for gold filled and electroplate are stated in the text.")],
      updated="2027-01-01")


# ---------- one file per article in build/articles/ (newest last) ----------
import os as _os
_AD = _os.path.join(_os.path.dirname(__file__), "articles")
for _f in sorted(_os.listdir(_AD)) if _os.path.isdir(_AD) else []:
    if _f.endswith(".py") and not _f.startswith("_"):
        exec(compile(open(_os.path.join(_AD, _f), encoding="utf-8").read(), _f, "exec"), globals())

# ---------- topic clusters (owned by A31, see ops/data/seo-roadmap.md) ----------
# Each guide is placed in one cluster by its slug. The pillar is the page that covers the whole topic;
# every other guide in the cluster links up to it and to its siblings, and the hub lists clusters in this order.
# The first pillar candidate that exists is used, so a planned pillar takes over as soon as it is published.
import re as _re_t
TOPICS = [
    ("zakat", "Zakat and Islamic rules on gold", "Nisab, the 2.5% rate and worked examples, with the points where schools differ.",
     ["zakat-on-gold-explained"], r"zakat|nisab|islamic|halal|riba"),
    ("market", "How the gold price works", "Spot price, benchmarks, interest rates and the events that move the market.",
     ["what-moves-the-gold-price", "gold-spot-price-explained"], r"spot-price|lbma|fed|interest|inflation|central-bank|history|gold-price-20[0-9]{2}|price-by-year|moves|drivers|differ-by-country|track|alert|price-chart|reserve-bank"),
    ("prices", "Gold prices by country and city", "How gold is priced where you live, with local units, taxes and the bodies that publish rates.",
     ["/gold-price/"], r"gold-rate-in|gold-price-in|price-explained|priced-in|cheaper-in"),
    ("travel", "Travelling with gold", "Customs allowances, declaring gold at the airport, tourist VAT refunds and moving abroad with gold.",
     ["how-to-declare-gold-at-customs", "dubai-gold-customs-allowance"], r"customs|declare|declaring|travel|travelling|allowance|bringing|leaving|carry|carrying|flights?|airport|vat-refund|relocating"),
    ("testing", "Hallmarks, testing and fakes", "How to read hallmarks and assay cards, test purity and avoid fake gold and scams.",
     ["how-to-tell-if-gold-is-real", "gold-hallmarks-explained"], r"hallmarks?|huid|real|fake|assay|tests?|xrf|magnet|marks|stamp|scams|purity"),
    ("selling", "Selling, exchanging and gold loans", "What buyers deduct, how to compare offers and how exchange and gold loans work.",
     ["how-to-sell-gold-safely"], r"sell|selling|buyback|exchange|scrap|dental|pawning|loan|irs"),
    ("storing", "Storing, insuring and inheriting gold", "Safes, vaults and bank lockers, insurance, cleaning and care, records and dividing family gold.",
     ["how-to-store-gold-safely"], r"store|storage|keep|insure|inherit|inherited|divide|records|locker|clean|ship|relocating"),
    ("investing", "Investing in gold", "Bars, coins, ETFs and savings plans compared on cost, regulation and risk.",
     ["how-to-invest-in-gold"], r"invest|etfs?|savings|diversify|digital|silver-vs|allocated|unallocated|pension|ira|futures|mining|stocks|bonds?"),
    ("jewellery", "Jewellery prices and value", "Making charges, the full jewellery bill and what a chain, ring or bangle is worth.",
     ["how-jewellery-prices-are-calculated"], r"jewell?ery|making|chain|ring|bangle|necklace|wedding|bridal|clean|value|bill|skin"),
    ("karats", "Karats and purity", "What 24K, 22K, 21K, 18K, 14K and 9K mean, hallmark numbers and plated gold.",
     ["gold-karats-explained", "22k-vs-24k-gold"], r"[0-9]+k|916|999|750|585|375|karats?|carat|white-gold|rose-gold|plated|filled|vermeil|chuk|traditional"),
    ("units", "Gold units and weights", "Tola, vori, troy ounce, tael, baht, mithqal and grams, with exact conversions.",
     ["gold-weight-units-around-the-world", "tola-to-grams"], r"tola|vori|bhori|ounce|grams?|mithqal|masha|ratti|pennyweight|baht|tael|sovereign|pawn|units|facts|weighing"),
    ("buying", "Buying gold", "Where and how to buy bars, coins and jewellery, premiums, invoices, customs and VAT.",
     ["how-to-buy-physical-gold"], r"buy|buying|premium|bars?|coins?|mint|vat|gift|gold-pound"),
]
_OTHER = ("other", "More gold guides", "Other guides from our editorial team.", [], r"$^")


# Checked before TOPICS order: national rate bodies (BAJUS) are local price pages even when the
# slug also names a market word such as "history" (A31, 2026-12-09).
_FIRST = [(r"bajus|fenegosida|ibja", "prices"),
          # Silver melt value is a seller's question, not gold jewellery pricing; keeps the jewellery
          # hub on gold jewellery until it has 8 gold guides (A31, 2026-12-28, task 202612272200).
          (r"sterling", "selling")]


def topic_of(slug):
    for rx, key in _FIRST:
        if _re_t.search(r"(?:^|-)(?:" + rx + r")(?:-|$)", slug):
            return next(t for t in TOPICS if t[0] == key)
    for t in TOPICS:
        if _re_t.search(r"(?:^|-)(?:" + t[4] + r")(?:-|$)", slug):
            return t
    return _OTHER


def pillar_of(t):
    """Path and title of the pillar page for a topic, or None if no candidate exists yet."""
    for c in t[3]:
        if c.startswith("/"):
            return c, "Live gold price today in 36 currencies"
        x = next((g for g in G if g["slug"] == c), None)
        if x:
            return f"/guides/{c}/", x["title"]
    return None


# ---------- hub ----------
def card(gd, light=False):
    return (f'<a class="gcard" href="/guides/{gd["slug"]}/"><div class="gart">{art.art_guide(gd["kind"])}</div>'
            f'<div class="gt"><span class="meta">{gd["minutes"]} min read</span><h3>{gd["title"]}</h3><p>{gd["desc"]}</p></div></a>')


def cards(items):
    return '<div class="ggrid">' + "".join(card(x) for x in items) + "</div>"


def newest(n=None):
    out = sorted(G, key=lambda x: (x["date"], x["seq"]), reverse=True)
    return out[:n] if n else out


_ALL = newest()
_AZ = sorted(G, key=lambda x: x["title"].lower())


# ---------- cluster hubs (A31, 2026-12-09; design in ops/data/seo-roadmap.md) ----------
# A cluster gets its own hub page at /guides/topics/<slug>/ once it has HUB_MIN guides, so no thin hubs are
# published. /guides/ then shows at most HUB_CAP guides per cluster and links to the hub for the rest, which keeps
# /guides/ under about 300 links at any size, every guide within 3 clicks of the homepage, and gives every guide a
# breadcrumb Home > Guides > <cluster> > <guide>. Hub titles are "guides" collection titles, so they never compete
# with the pillar, which stays the page that answers the topic.
# A31 2027-01-01 (task 202612310523): the topic lists keep the OLDEST HUB_CAP guides of a cluster, not the newest.
# The newest guides already get /guides/ links from the "How-to guides" and "Latest articles" card rows, and newest
# first rotated proven pages off /guides/ at every publish (buying: 16 dropped, 7 clicks, 1,643 impressions in 28 days).
HUB_MIN = 8
HUB_CAP = 24
HUBS = {
    "zakat": ("zakat-and-islamic-rules", "Zakat and Islamic rules", "Zakat and Islamic rules on gold: all guides",
              "Every guide on zakat on gold and Islamic rules on gold: nisab, the 2.5% rate, worked examples and the points where the schools of thought differ."),
    "market": ("how-the-gold-price-works", "How the gold price works", "How the gold price works: all guides",
               "Every guide on how the gold price is set: spot price, LBMA and COMEX benchmarks, interest rates, the dollar and the events that move gold."),
    "prices": ("gold-prices-by-country", "Gold prices by country", "Gold rate guides by country and city",
               "Local gold rate guides for cities and countries: who sets the rate, local units such as tola and vori, taxes, markets by name and dated rate records."),
    "travel": ("travelling-with-gold", "Travelling with gold", "Travelling with gold: all guides",
               "Every guide on travelling with gold: customs allowances by country, declaring gold at the airport, tourist VAT refunds and moving abroad with your gold."),
    "testing": ("hallmarks-and-testing", "Hallmarks and testing", "Hallmarks, gold testing and fakes: all guides",
                "Every guide on hallmarks and testing gold: reading stamps and assay cards, home and shop tests, XRF, plated marks and common gold scams."),
    "selling": ("selling-gold", "Selling gold", "Selling gold, exchange and gold loans: all guides",
                "Every guide on selling gold: what buyers deduct, how to compare offers, scrap and dental gold, exchanging jewellery and how gold loans work."),
    "storing": ("storing-and-inheriting-gold", "Storing and inheriting gold", "Storing, insuring and inheriting gold: all guides",
                "Every guide on keeping gold safe: home safes, vaults and bank lockers, insurance, records, cleaning coins and dividing inherited family gold."),
    "investing": ("investing-in-gold", "Investing in gold", "Investing in gold: all guides",
                  "Every guide on investing in gold: bars, coins, ETFs, savings plans and digital gold compared on cost, regulation and risk, without recommendations."),
    "jewellery": ("jewellery-prices", "Jewellery prices", "Gold jewellery prices and value: all guides",
                  "Every guide on gold jewellery prices: making charges, the full bill, wedding gold and what a chain, ring or bangle is worth at today's price."),
    "karats": ("karats-and-purity", "Karats and purity", "Gold karats and purity: all guides",
               "Every guide on gold karats and purity: what 24K, 22K, 21K, 18K, 14K and 9K mean, hallmark numbers such as 916 and 750, and plated gold."),
    "units": ("gold-units-and-weights", "Gold units and weights", "Gold units and weights: all guides",
              "Every guide on gold weights: tola, vori, troy ounce, tael, baht, mithqal and grams, with exact conversions and how each unit is used."),
    "buying": ("buying-gold", "Buying gold", "Buying gold guides: bars, coins and by country",
               "Every guide on buying gold: bars and coins, premiums over spot, buying online safely, and how to buy gold country by country, with local rules and taxes."),
}


# A33 2026-12-31: a short orientation block for a query that lands on a hub but is answered in guides of other clusters.
# Navigation only: one definition the linked guides already source, then links. The pillar stays the owner of the topic.
HUB_NOTES = {
    "investing": ("Gold investment accounts",
                  "A gold investment account is a balance of gold recorded in grams or troy ounces, bought and sold at the provider's own prices "
                  "without collecting metal. Banks, dealers and vault operators offer them on different terms: some balances are backed by "
                  "allocated bars in your name, some are only a claim on the provider, and some pay out only in cash.",
                  [("/guides/how-to-buy-gold-from-a-bank/", "Bank gold accounts in Singapore, Malaysia, the UAE, Turkey and Hong Kong: minimums, fees, buy back and deposit insurance"),
                   ("/guides/how-to-store-gold-safely/", "Allocated, segregated and unallocated vault holdings compared"),
                   ("/guides/how-to-hold-gold-in-an-ira/", "Gold in a US individual retirement account (IRA)"),
                   ("/guides/how-to-start-a-gold-savings-plan/", "Buying gold in small amounts every month")]),
}


# A33 2027-01-01 (task 202612311731, merged with A19 202612310355): answer-first intro for a hub that ranks for the topic's head query.
# Two sentences, the descriptive pillar link replaces the "Start here" callout on that hub only. Facts are those the pillar already sources.
HUB_INTROS = {
    "investing": ("Gold investment means owning gold, or a product whose value follows the gold price, as part of your savings or portfolio. "
                  "You can invest in gold through six main routes, physical bars and coins, vaulted gold, ETFs, mutual funds, mining shares and futures, "
                  'and our guide <a href="/guides/how-to-invest-in-gold/">how to invest in gold: the six ways compared on cost, regulation and risk</a> '
                  "explains each one; the guides below go deeper on one part each."),
    # A25 2027-01-02 (task 202701020535, D132): chatgpt.com sends visitors to this hub (2 of 9 visits, cf 26 Dec to 2 Jan).
    # Facts are those the two testing pillars already source (British Hallmarking Council guidance notes, Nov 2022).
    "testing": ("To check gold, start with the hallmark: the number is the purity in parts per 1,000, so 585 is 14K, 750 is 18K and 916 is 22K. "
                'In the United Kingdom, according to the <a href="https://assets.publishing.service.gov.uk/media/63a333b9d3bf7f37654767e0/hallmarking-guidance-notes.pdf" rel="noopener" target="_blank">British Hallmarking Council</a>, '
                "gold items of 1 gram or more must be hallmarked by one of the four assay offices before they can be described as gold. "
                'No home test proves that gold is genuine, and our guide <a href="/guides/how-to-tell-if-gold-is-real/">how to tell if gold is real: five home checks and when to get an XRF or fire assay</a> '
                "sets them out in order; the guides below go deeper on one part each."),
}


def _hub_note(key):
    if key not in HUB_NOTES:
        return ""
    h, p, links = HUB_NOTES[key]
    lis = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in links)
    return f'<div class="sec-head mt2"><div><h2>{h}</h2></div></div><p>{p}</p><ul>{lis}</ul>'


def _cluster_items(key):
    return [x for x in _AZ if topic_of(x["slug"])[0] == key]


def hub_of(key):
    """(path, short name) of the cluster hub, or None while the cluster has fewer than HUB_MIN guides."""
    if key not in HUBS or len(_cluster_items(key)) < HUB_MIN:
        return None
    return f"/guides/topics/{HUBS[key][0]}/", HUBS[key][1]


def _topic_jump():
    # A22 2026-12-20: topic shortcuts in the /guides/ hero, so a phone reader reaches a topic without scrolling past 24 cards.
    keys = [t for t in TOPICS if _cluster_items(t[0]) or pillar_of(t)]
    chips = "".join(f'<a class="chip" href="#topic-{t[0]}">{t[1]}</a>' for t in keys)
    return f'<nav class="topic-jump" aria-label="Guide topics"><p class="small"><strong>Jump to a topic:</strong></p><div class="chipgrid">{chips}</div></nav>'


def _topic_sections():
    out = []
    for t in TOPICS + [_OTHER]:
        items = _cluster_items(t[0])
        pl = pillar_of(t)
        if not items and not pl:
            continue
        hub = hub_of(t[0])
        rest = [x for x in items if not pl or pl[0] != f'/guides/{x["slug"]}/']
        shown = rest
        if hub and len(rest) > HUB_CAP:
            keep = set(x["slug"] for x in sorted(rest, key=lambda x: (x["date"], x["seq"]))[:HUB_CAP])
            shown = [x for x in rest if x["slug"] in keep]
        lis = []
        if pl:
            lis.append(f'<li><a href="{pl[0]}"><b>Start here: {pl[1]}</b></a></li>')
        lis += [f'<li><a href="/guides/{x["slug"]}/">{x["title"]}</a></li>' for x in shown]
        more = f'<p class="small"><a href="{hub[0]}">All {len(items)} guides on {t[1][0].lower() + t[1][1:]}</a></p>' if hub else ""
        head = f'<a href="{hub[0]}">{t[1]}</a>' if hub else t[1]
        out.append(f'<h3 id="topic-{t[0]}" class="mt2">{head}</h3><p class="muted small">{t[2]}</p><ul class="az">{"".join(lis)}</ul>{more}')
    return "".join(out)
page("/guides/", "Gold guides: prices, karats, zakat and selling", "Clear, sourced guides on gold prices, karats, hallmarks, tola and vori, jewellery pricing, zakat, buying and selling gold in every country.",
     f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Gold guides</h1><p class="lede">Plain explanations with the working shown. Each guide links to the calculator that does the maths for you with today's price. New guides are added every day.</p>{_topic_jump()}</div>
<div class="art">{art.art_karat()}</div></div></section>
<section class="band band-ink"><div class="wrap"><div class="sec-head"><div><h2>How-to guides</h2><p>Step by step: investing in gold, buying bars and coins, storing and selling.</p></div></div>{cards([x for x in _ALL if x["cat"] == "howto"][:12])}</div></section>
<section class="band"><div class="wrap"><div class="sec-head"><div><h2>Latest articles</h2><p>Prices, karats, hallmarks and local markets explained.</p></div><a class="btn" href="/guides/feed.xml">RSS feed</a></div>{cards([x for x in _ALL if x["cat"] != "howto"][:12])}</div></section>
<section class="band band-cream2"><div class="wrap"><div class="sec-head"><div><h2>All {len(G)} guides by topic</h2><p>Each topic starts with the guide that covers it in full.</p></div></div>
{_topic_sections()}</div></section>''',
     schema=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Gold Tally International guides", "url": DOMAIN + "/guides/",
              "hasPart": [{"@type": "Article", "headline": x["title"], "url": f'{DOMAIN}/guides/{x["slug"]}/'} for x in _ALL[:100]]}],
     crumbs=[(None, "Guides")], nav="guides", priority="0.8")



# A22 2027-01-02: topic hubs had no link to My Gold Vault or price alerts in the body (header only), although
# chatgpt.com sends visitors straight to them (hallmarks-and-testing hub, 2 of 9 chatgpt.com visits, cf 26 Dec to 2 Jan).
# After the guide lists, so the guides stay first. An <aside>: the sitemap content key ignores it, no lastmod moves.
HUB_NEXT = ('<aside class="prose mt2" aria-label="What next"><div class="callout whatnext"><p><strong>Keep track of your own gold</strong></p><ul>'
            '<li><a href="/my-gold/">My Gold Vault</a>: add the gold you own once, by weight and karat, and see what it is worth at each day\'s price.</li>'
            '<li><a href="/alerts/">Price alerts</a>: one free email when 24K gold reaches a price per gram you choose.</li>'
            '</ul></div></aside>')


def _hub_pages():
    import registry as _r
    by_path = {}
    for t in TOPICS:
        hub = hub_of(t[0])
        if not hub:
            continue
        slug, short, title, desc = HUBS[t[0]]
        items = _cluster_items(t[0])
        pl = pillar_of(t)
        rest = sorted((x for x in items if not pl or pl[0] != f'/guides/{x["slug"]}/'), key=lambda x: (x["date"], x["seq"]), reverse=True)
        # "in-<place>" marks a local guide; "in-instalments" and "in-an-ira" are not places (A31, 2026-12-10).
        local = [x for x in rest if _re_t.search(r"(?:^|-)in-(?!instalments|an?-)", x["slug"])]
        general = [x for x in rest if x not in local]
        start = ""
        if t[0] in HUB_INTROS:
            start = f'<p class="hub-intro">{HUB_INTROS[t[0]]}</p>'
        elif pl:
            start = (f'<div class="callout"><p><strong>Start here:</strong> <a href="{pl[0]}">{pl[1]}</a>. '
                     f'It covers {t[1][0].lower() + t[1][1:]} from start to finish; the guides below go deeper on one part each.</p></div>')
        secs = ""
        if general:
            secs += f'<div class="sec-head"><div><h2>{"Guides by subject" if local else "All guides"}</h2></div></div>{cards(general)}'
        if local:
            secs += f'<div class="sec-head mt2"><div><h2>By country and city</h2><p>Local rules, units, taxes and the bodies that publish rates.</p></div></div>{cards(local)}'
        others = "".join(f'<a class="chip" href="{(hub_of(o[0]) or ("/guides/#topic-" + o[0], ""))[0]}">{o[1]}</a>'
                         for o in TOPICS if o[0] != t[0] and (_cluster_items(o[0]) or pillar_of(o)))
        body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>{title}</h1><p class="lede">{desc}</p>
<p class="muted small">{len(items)} guides, newest first, each with a calculator that does the maths at today's price.</p></div>
<div class="art">{art.art_karat()}</div></div></section>
<section class="band"><div class="wrap">{start}{secs}{_hub_note(t[0])}{HUB_NEXT}</div></section>
<section class="band band-cream2"><div class="wrap"><div class="sec-head"><div><h2>Other topics</h2></div></div><div class="chipgrid">{others}</div></div></section>'''
        page(hub[0], title, desc, body,
             schema=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": DOMAIN + hub[0], "description": desc,
                      "hasPart": [{"@type": "Article", "headline": x["title"], "url": f'{DOMAIN}/guides/{x["slug"]}/'} for x in rest]}],
             crumbs=[("/guides/", "Guides"), (None, short)], nav="guides", priority="0.7")
        for x in items:
            by_path[f'/guides/{x["slug"]}/'] = hub
    # Guides in a cluster with a hub get the breadcrumb Home > Guides > <cluster> > <guide>.
    for pg in _r.PAGES:
        hub = by_path.get(pg["path"])
        if hub and pg["crumbs"] and len(pg["crumbs"]) == 2 and pg["crumbs"][0][0] == "/guides/":
            pg["crumbs"] = [pg["crumbs"][0], hub, pg["crumbs"][1]]


_hub_pages()

_STOP = set("a an and the of to in for is are how what why gold vs or on per with your my do does can i it its by at".split())


def _words(x):
    import re as _re
    return set(w for w in _re.findall(r"[a-z0-9]+", (x["slug"] + " " + x["title"]).lower()) if w not in _STOP)


def more_links(slug):
    me = next((x for x in G if x["slug"] == slug), None)
    if not me:
        return ""
    t = topic_of(slug)
    pl = pillar_of(t)
    out = []
    if pl and pl[0] != f"/guides/{slug}/":
        out.append(f'<li><a href="{pl[0]}"><b>{pl[1]}</b></a></li>')
    for x in _related(slug)[:6 - len(out)]:
        out.append(f'<li><a href="/guides/{x["slug"]}/">{x["title"]}</a></li>')
    return "".join(out)


def _related(slug):
    """Other guides, same topic cluster first, then by shared words, excluding the cluster pillar."""
    me = next((x for x in G if x["slug"] == slug), None)
    mw = _words(me)
    t = topic_of(slug)[0]
    pl = pillar_of(topic_of(slug))
    return sorted((x for x in G if x["slug"] != slug and (not pl or pl[0] != f'/guides/{x["slug"]}/')),
                  key=lambda x: (topic_of(x["slug"])[0] != t, -len(mw & _words(x)), x["seq"]))


def _rfc(d):
    import datetime as _d, email.utils as _u
    return _u.format_datetime(_d.datetime.fromisoformat(d + "T06:00:00+00:00"))


def keep_reading(slug):
    me = next((x for x in G if x["slug"] == slug), None)
    if not me:
        return ""
    t = topic_of(slug)
    pl = pillar_of(t)
    lis = ""
    if pl and pl[0] not in (f"/guides/{slug}/", "/gold-price/"):
        lis += f'<li>The full guide to {t[1][0].lower() + t[1][1:]}: <a href="{pl[0]}">{pl[1]}</a></li>'
    lis += "".join(f'<li><a href="/guides/{x["slug"]}/">{x["title"]}</a></li>' for x in _related(slug)[:3])
    return f'<h2>Keep reading</h2><ul>{lis}<li><a href="/gold-price/">Live gold price today in 36 currencies</a></li></ul>' + what_next(me.get("tools"))


def what_next(tools):
    # A22, 15 Dec: the guide's own tools lead the block, because under 980 px the sidebar card that lists them
    # sits after the FAQs and sources. Tools already named below (vault, alerts, Signal) are not repeated.
    own = [(h, n) for h, n in (tools or []) if h not in ("/my-gold/", "/alerts/", "/gold-market-signal/")]
    if not own:
        return WHAT_NEXT
    li = '<li class="wn-own">For this guide: ' + ", ".join(f'<a href="{h}">{n}</a>' for h, n in own) + '.</li>'
    return WHAT_NEXT.replace('</strong></p><ul>', '</strong></p><ul>' + li, 1)


# "What next" block for guide readers (A22): points to the tools people come back to. It is an <aside>, so the
# sitemap content key ignores it and adding or editing it does not change any guide's lastmod.
WHAT_NEXT = ('<aside class="callout whatnext" aria-label="What next"><p><strong>What next</strong></p><ul>'
             '<li><a href="/my-gold/">My Gold Vault</a>: add the gold you own once and see what each piece is worth at today\'s price whenever you come back.</li>'
             '<li><a href="/alerts/">Price alerts</a>: one free email when 24K gold reaches a price per gram you choose.</li>'
             '<li><a href="/gold-market-signal/">Gold Market Signal</a>: what is moving the gold market, with a sourced brief updated four times a day.</li>'
             '</ul></aside>')


def feed_xml():
    from html import escape as _e
    items = "".join(f"<item><title>{_e(x['title'])}</title><link>{DOMAIN}/guides/{x['slug']}/</link><guid>{DOMAIN}/guides/{x['slug']}/</guid>"
                    f"<pubDate>{_rfc(x['date'])}</pubDate><description>{_e(x['desc'])}</description></item>" for x in _ALL[:50])
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{BRAND} guides</title><link>{DOMAIN}/guides/</link>'
            f'<description>New gold guides from {BRAND}</description>{items}</channel></rss>\n')


# Country cluster: the currency price page is the pillar for "gold price in <country>" and links down to every
# guide written for that country (city pages are listed separately by content_prices.city_block).
_COUNTRY_TOKENS = {
    "USD": ["usa", "us", "united-states", "american"], "GBP": ["uk", "britain", "british"], "EUR": ["germany", "europe", "eu", "euro"],
    "AED": ["dubai", "uae", "abu-dhabi", "sharjah"], "SAR": ["saudi", "saudi-arabia", "riyadh", "jeddah"], "INR": ["india", "indian", "bis", "huid"],
    "BDT": ["bangladesh", "bajus", "vori", "bhori"], "PKR": ["pakistan"], "TRY": ["turkey"], "EGP": ["egypt", "egyptian"],
    "MYR": ["malaysia"], "SGD": ["singapore"], "NGN": ["nigeria"], "CAD": ["canada"], "AUD": ["australia"],
}


# Guides kept off a frozen pillar page until its freeze ends (board freezes): slug -> first build date with the chip.
_CLUSTER_HOLD = {"zakat-deduction-from-bank-accounts-in-pakistan": "2026-12-26"}  # /gold-price/pkr/ frozen to 25 Dec (A03, 20 Dec)


def country_guides(code):
    from registry import CURRENCIES
    country = next((c for k, _, c in CURRENCIES if k == code), "")
    toks = set(_COUNTRY_TOKENS.get(code, [])) | {_re_t.sub(r"[^a-z]+", "-", country.lower()).strip("-")}
    toks.discard("")
    rx = _re_t.compile(r"(?:^|-)(?:" + "|".join(_re_t.escape(t) for t in sorted(toks)) + r")(?:-|$)")
    import datetime as _dt
    _today = _dt.datetime.utcnow().strftime("%Y-%m-%d")
    items = [x for x in _AZ if rx.search(x["slug"]) and not _re_t.match(r"gold-(?:rate|price)-in-", x["slug"])
             and _today >= _CLUSTER_HOLD.get(x["slug"], "")]
    if not items:
        return ""
    chips = "".join(f'<a class="chip" href="/guides/{x["slug"]}/">{x["title"]}</a>' for x in items)
    return (f'<div class="sec-head"><div><h2>Guides for {country}</h2><p>Guides written for readers in {country}, with local rules and sources.</p></div></div>'
            f'<div class="chipgrid">{chips}</div><div class="mt2"></div>')
