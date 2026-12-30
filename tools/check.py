"""Pre-publish checks. Exit code 1 on any failure. Run after build/build.py."""
import re, os, json, glob, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dist", "site"))
fails = []
# Content-Security-Policy guard (A34, area 8, 12 Dec 2026): the live CSP in _headers silently blocks inline scripts,
# inline event handlers and resources from hosts it does not list, so a page that breaks it loses live prices or
# images in production while every local test passes. Reads the policy, never changes it (_headers is owner-only).
_csp = {}
try:
    _m = re.search(r"Content-Security-Policy:\s*(.+)", open("_headers").read())
    for _d in (_m.group(1).split(";") if _m else []):
        _p = _d.split()
        if _p: _csp[_p[0]] = _p[1:]
except OSError: pass
def _csp_ok(directive, url):
    allowed = _csp.get(directive, _csp.get("default-src", ["*"]))
    if url.startswith("data:"): return "data:" in allowed
    host = re.match(r"(?:https?:)?//([^/]+)", url)
    return "*" in allowed or bool(host and any(a.rstrip("/").split("//")[-1] == host.group(1) for a in allowed))
# connect-src guard (A34, area 8, 20 Dec 2026): the live feed hosts in config.js (spot, history, FX) and the vault's
# Supabase host must be in connect-src, or switching a provider kills live prices and sign-in on the live site only.
if _csp:
    for _f in glob.glob("assets/js/*.js"):
        _s = open(_f, encoding="utf-8").read()
        _urls = re.findall(r'"(https://[^"/]+)[^"]*"', _s) if _f.endswith("config.js") else re.findall(r'"(https://[a-z0-9-]+\.supabase\.co)', _s)
        for _u in _urls:
            if not _csp_ok("connect-src", _u): fails.append(f"{_f}: {_u} is not in the live CSP connect-src (_headers, owner); the browser will block this request")
def csp_fails(f, s):
    out = []
    tags = re.sub(r"<script(?![^>]*\ssrc=)[^>]*>.*?</script>|<style.*?</style>", lambda m: m.group(0)[:m.group(0).find(">") + 1], s, flags=re.S)
    for m in re.finditer(r"<script(?![^>]*\ssrc=)([^>]*)>(.*?)</script>", s, re.S):
        if "json" not in m.group(1) and m.group(2).strip() and _csp: out.append(f"{f}: inline <script> is blocked by the live CSP (script-src); move it to a file under /assets/js/")
    if _csp and re.search(r"<[a-zA-Z][^>]*\son[a-z]+\s*=", tags): out.append(f"{f}: inline event handler (onclick, onload ...) is blocked by the live CSP")
    if re.search(r'(?:href|src|action)="javascript:', tags, re.I): out.append(f"{f}: javascript: URL")
    for tag, attr, directive in (("script", "src", "script-src"), ("img", "src", "img-src"), ("source", "srcset", "img-src"), ("img", "srcset", "img-src"), ("iframe", "src", "frame-src"), ("embed", "src", "object-src"), ("object", "data", "object-src"), ("video", "src", "media-src"), ("audio", "src", "media-src")):
        for m in re.finditer(rf'<{tag}\b[^>]*\s{attr}="([^"]+)"', tags):
            for u in [x.strip().split(" ")[0] for x in m.group(1).split(",")]:
                if u.startswith("http://"): out.append(f"{f}: insecure http:// resource {u} (mixed content)")
                elif re.match(r"(https?:)?//|data:", u) and _csp and not _csp_ok(directive, u): out.append(f"{f}: <{tag}> from {u} is blocked by the live CSP ({directive})")
    for m in re.finditer(r'<link\b[^>]*rel="stylesheet"[^>]*href="([^"]+)"', tags):
        u = m.group(1)
        if u.startswith("http://"): out.append(f"{f}: insecure http:// stylesheet {u}")
        elif u.startswith(("https:", "//")) and _csp and not _csp_ok("style-src", u): out.append(f"{f}: stylesheet {u} is blocked by the live CSP (style-src)")
    for m in re.finditer(r'<form\b[^>]*\saction="((?:https?:)?//[^"]+)"', tags):
        if _csp and not _csp_ok("form-action", m.group(1)): out.append(f"{f}: form posts to {m.group(1)}, blocked by the live CSP (form-action)")
    return out
# Structured data guard (A34, area 4, 16 Dec 2026): markup must describe what the reader sees (Google's structured data
# policies). FAQ questions and answers and HowTo steps must be visible on the page; one FAQPage and one BreadcrumbList per
# page; breadcrumb positions 1..n ending at the canonical URL; Article nodes complete, modified on or after published.
import html as _html
def _sd_norm(t):
    t = _html.unescape(re.sub(r"<[^>]+>", " ", t)).lower()
    return re.sub(r"\(\s+", "(", re.sub(r"\s+([.,;:!?)])", r"\1", re.sub(r"\s+", " ", t))).strip()
def sd_fails(f, s):
    out, nodes = [], []
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: d = json.loads(m)
        except Exception: continue
        nodes += d["@graph"] if isinstance(d, dict) and "@graph" in d else (d if isinstance(d, list) else [d])
    if not nodes: return out
    vis = _sd_norm(re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S))
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    types = [n.get("@type") for n in nodes if isinstance(n, dict)]
    for t in ("FAQPage", "BreadcrumbList", "HowTo"):
        if types.count(t) > 1: out.append(f"{f}: {types.count(t)} {t} blocks, keep one")
    for n in nodes:
        t = n.get("@type")
        if t == "FAQPage":
            for q in n.get("mainEntity", []):
                if _sd_norm(q.get("name", "")) not in vis: out.append(f"{f}: FAQ schema question not visible on the page: {q.get('name', '')[:60]!r}")
                elif _sd_norm(q.get("acceptedAnswer", {}).get("text", "")) not in vis: out.append(f"{f}: FAQ schema answer differs from the visible answer: {q.get('name', '')[:60]!r}")
        elif t == "HowTo":
            for st in n.get("step", []):
                if _sd_norm(st.get("text") or st.get("name", ""))[:80] not in vis: out.append(f"{f}: HowTo step not visible on the page: {(st.get('text') or st.get('name', ''))[:60]!r}")
        elif t == "BreadcrumbList":
            items = n.get("itemListElement", [])
            if [i.get("position") for i in items] != list(range(1, len(items) + 1)): out.append(f"{f}: breadcrumb positions are not 1..n")
            last = items[-1].get("item") if items else None
            if canon and last and last != canon.group(1): out.append(f"{f}: last breadcrumb item {last} is not the canonical URL")
            for it in items:  # A34 24 Dec: every crumb must point at a page we serve
                u = it.get("item")
                if isinstance(u, str) and u.startswith("https://www.goldtallyinternational.com/"):
                    up = u.split("://", 1)[1].split("/", 1)[1]
                    if up and not (os.path.isfile(up) or os.path.isfile(os.path.join(up, "index.html"))): out.append(f"{f}: breadcrumb item {u} is not a page")
        elif t in ("Article", "NewsArticle", "BlogPosting"):
            miss = [k for k in ("headline", "image", "datePublished", "dateModified", "author", "publisher") if not n.get(k)]
            if miss: out.append(f"{f}: {t} schema missing {', '.join(miss)}")
            if n.get("datePublished") and n.get("dateModified") and n["dateModified"][:10] < n["datePublished"][:10]: out.append(f"{f}: {t} dateModified is before datePublished")
            if len(n.get("headline", "")) > 110: out.append(f"{f}: {t} headline over 110 characters")
            # A34 24 Dec: the schema image must be a file we serve (a renamed or rejected photo leaves a dead image URL)
            img = n.get("image"); img = img[0] if isinstance(img, list) and img else img
            img = img.get("url") if isinstance(img, dict) else img
            if isinstance(img, str) and img.startswith("https://www.goldtallyinternational.com/"):
                ip = img.split("://", 1)[1].split("/", 1)[1]
                if not os.path.isfile(ip): out.append(f"{f}: {t} schema image {img} is not in dist/site")
    return out
for f in glob.glob("**/*.html", recursive=True):
    if re.match(r"google[0-9a-f]+\.html$", f): continue
    s = open(f).read()
    fails += csp_fails(f, s)
    fails += sd_fails(f, s)
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s):
        try: json.loads(m)
        except Exception as e: fails.append(f"{f}: bad JSON-LD {e}")
    for h in re.findall(r'(?:href|src|action)="(/[^"#?]*)', s):
        if h.startswith("/.netlify"): continue
        p = h.lstrip("/")
        if not (os.path.isfile(p) or os.path.isfile(os.path.join(p, "index.html"))): fails.append(f"{f}: broken link {h}")
    if s.count("<h1") != 1: fails.append(f"{f}: needs exactly one h1")
    if "—" in s or "–" in s: fails.append(f"{f}: contains an em or en dash")
    t = re.search(r"<title>(.*?)</title>", s)
    d = re.search(r'<meta name="description" content="(.*?)"', s)
    if not t or not d: fails.append(f"{f}: missing title or description")
    if re.search(r"lorem|\[insert|TODO|TBD", s, re.I): fails.append(f"{f}: placeholder text")
    _vis = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", s, flags=re.S)
    if re.search(r"\bAI\b|(?i:artificial intelligence)", _vis + (t.group(1) if t else "") + (d.group(1) if d else "")) and not re.search(r"\bAI\b", f): fails.append(f"{f}: mentions AI")
    if d and len(d.group(1)) > 160: fails.append(f"{f}: description over 160 characters")
    # article quality gate (new daily guides)
    if f.startswith("guides/") and f.count("/") == 2:
        art_m = re.search(r'<article class="prose" data-daily>(.*?)</article>', s, re.S)
        if not art_m: continue
        body = art_m.group(1)
        words = len(re.sub(r"<[^>]+>", " ", body).split())
        links = set(re.findall(r'href="(/(?:guides|tools|gold-price|my-gold)/[^"]*)"', body))
        if words < 700: fails.append(f"{f}: article has {words} words, needs 700+")
        if len(links) < 3: fails.append(f"{f}: article needs 3+ internal links, has {len(links)}")
        if len(t.group(1)) > 70: fails.append(f"{f}: title over 70 characters")
        # cited primary sources (A33, E-E-A-T): guides published from 2026-12-10 need guide(sources=[...]) with 2+ linked sources
        pub_m = re.search(r'Published <time datetime="(\d{4}-\d{2}-\d{2})"', s)
        if pub_m and pub_m.group(1) >= "2026-12-10":
            src_m = re.search(r'<h2 id="sources">Sources</h2><ol class="sources[^"]*">(.*?)</ol>', body, re.S)
            n_src = len(set(re.findall(r'href="(https?://[^"]+)"', src_m.group(1)))) if src_m else 0
            if n_src < 2: fails.append(f"{f}: needs guide(sources=[...]) with 2+ linked primary sources, has {n_src}")
        # desc length (A34, task 202612240100): guide() cuts a desc of 160+ to 157 plus "..." in the meta tag, so the
        # 160 check above never fires. The lede carries the full desc: guides published from 24 Dec need 158 or fewer.
        if pub_m and pub_m.group(1) >= "2026-12-24":
            import html as _html
            lede_m = re.search(r'<p class="lede">(.*?)</p>', s, re.S)
            if lede_m:
                lede = re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", "", lede_m.group(1)))).strip()
                if len(lede) > 158: fails.append(f"{f}: guide() desc is {len(lede)} characters, needs 158 or fewer (the meta description would be cut with ...)")
        if re.search(r"\b(delve|game[- ]changer|in today's world|unlock the|navigate the world|buy now)\b", body, re.I): fails.append(f"{f}: banned phrase")
# BAJUS history drift (A24, task from A35): the history must include the rate the vault shows
try:
    _hist = json.load(open("data/bajus-history.json"))["rows"]
    _bd = json.load(open("data/local-rates.json"))["BD"]
    _last = max(_hist, key=lambda r: (r["effective"], r.get("time") or ""))
    if _last["effective"] < _bd["announced"]:
        fails.append(f"data/bajus-history.json: latest row {_last['effective']} is older than BD announced {_bd['announced']} in local-rates.json")
    elif abs(round(_last["k22"] / 11.664) - _bd["gold"]["22"]) > 1:
        fails.append(f"data/bajus-history.json: last 22K Tk {_last['k22']} per bhori is Tk {round(_last['k22'] / 11.664)} per gram, local-rates.json BD 22K is Tk {_bd['gold']['22']}")
except Exception as e:
    fails.append(f"BAJUS history drift check could not run: {e}")
# Reference price must parse (A34, task from A09, 15 Dec 2026): on 14 Dec a brief wording ("fell 1.2% to $3,686.99")
# broke the REF regex and every reference card, nisab table and price stamp would have shown "…". When the brief is
# under REF_MAX_HOURS old, build/registry.py REF and the same pattern in src/assets/js/data.js must both read a price.
try:
    from datetime import datetime as _dt, timezone as _tz
    _root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    sys.path.insert(0, os.path.join(_root, "build"))
    import registry as _reg
    _b = json.load(open(os.path.join(_root, "src", "static", "data", "market-brief.json"), encoding="utf-8"))
    _age = (_dt.now(_tz.utc) - _dt.fromisoformat(_b["updated"].replace("Z", "+00:00"))).total_seconds() / 3600
    if _age < _reg.REF_MAX_HOURS:
        _note = _b.get("price_note") or ""
        if not _reg.REF:
            fails.append(f"market-brief.json is {_age:.0f} h old but build/registry.py REF reads no price from price_note {_note!r}: every reference figure would show '…'. Fix the note (\"Spot gold ... $X an ounce\") or the regex in registry.py and data.js")
        _js = re.search(r"/(\[Ss\]pot gold.*?an ounce)/\.exec", open(os.path.join(_root, "src", "assets", "js", "data.js"), encoding="utf-8").read())
        if not _js: fails.append("src/assets/js/data.js: reference price regex not found (check rule needs updating)")
        elif not re.search(_js.group(1), _note): fails.append(f"src/assets/js/data.js: reference price regex reads no price from price_note {_note!r}")
except Exception as e:
    fails.append(f"Reference price check could not run: {e}")
# Tool defaults in the HTML (A34, area 1, 21 Dec 2026): build/ui.py prints the value calculator and unit converter results
# for the default inputs with registry.PURITY and its own unit table. app.js replaces them with calc.js figures, so both
# must use the same purities and unit weights, or crawlers and visitors without scripts read a different number.
try:
    _calc = open(os.path.join(_root, "src", "assets", "js", "calc.js"), encoding="utf-8").read()
    _jsp = {int(k): float(p) for k, p in re.findall(r"\{\s*k:\s*(\d+),\s*purity:\s*([\d.]+)", _calc)}
    if _jsp != _reg.PURITY: fails.append(f"build/registry.py PURITY {_reg.PURITY} differs from GT.KARATS in calc.js {_jsp}")
    _ui = open(os.path.join(_root, "build", "ui.py"), encoding="utf-8").read()
    for _u, _g in (("tola", "11.6638"), ("vori", "11.664"), ("dwt", "1.55517384"), ("taelhk", "37.429"), ("macehk", "3.7429"), ("tahil", "37.7994"), ("avoz", "28.349523125")):
        if f'"{_u}": {_g}' not in _ui: fails.append(f"build/ui.py convert_tool: unit {_u} is not {_g} g as in calc.js GT.CONST")
    for _p, _o in (("tools/gold-value-calculator/index.html", 'data-o="value">'), ("tools/gold-unit-converter/index.html", 'data-o="u-g">')):
        if _reg.REF and (_o + "…") in open(_p, encoding="utf-8").read(): fails.append(f"{_p}: default result is '…' in the HTML (build/ui.py)")
except Exception as e:
    fails.append(f"Tool default check could not run: {e}")
# Near-duplicate gate for guides (A34, area 2, 22 Dec 2026, task 202612220130 from A31): after Google's December 2026
# core update every cluster fell, and templated sibling pages are what we control. Each daily guide's article body
# (sources list, asides and scripts removed, digits folded so dates and rates do not count as different text) is cut
# into 5-word shingles. Fail when a guide shares 40% or more of its shingles with one sibling (Jaccard) or when 65% or
# more of its shingles appear in other guides; warn from 30% and 55%. Baseline 22 Dec, 124 guides: max Jaccard 0.27
# (Ahmedabad, Pune), max shared share 0.50 (Hyderabad). A page that trips it needs its own local facts, not rewording.
warns = []
try:
    _sh = {}
    for _f in sorted(glob.glob("guides/*/index.html")):
        _m = re.search(r'<article class="prose" data-daily>(.*?)</article>', open(_f, encoding="utf-8").read(), re.S)
        if not _m: continue
        _b = re.sub(r'<h2 id="sources">.*', "", _m.group(1), flags=re.S)
        _b = re.sub(r"<script.*?</script>|<style.*?</style>|<aside.*?</aside>", " ", _b, flags=re.S)
        _w = re.findall(r"\w+", re.sub(r"\d[\d,.]*", "0", re.sub(r"<[^>]+>", " ", _b).lower()))
        if len(_w) > 50: _sh[_f] = {" ".join(_w[i:i + 5]) for i in range(len(_w) - 4)}
    _cnt = {}
    for _v in _sh.values():
        for _x in _v: _cnt[_x] = _cnt.get(_x, 0) + 1
    _keys = sorted(_sh)
    for _i, _a in enumerate(_keys):
        _share = sum(1 for _x in _sh[_a] if _cnt[_x] > 1) / len(_sh[_a])
        if _share >= 0.65: fails.append(f"{_a}: {_share:.0%} of its text also appears in other guides (near-duplicate gate, max 65%): add facts only this page has")
        elif _share >= 0.55: warns.append(f"{_a}: {_share:.0%} of its text also appears in other guides (fails at 65%)")
        for _c in _keys[_i + 1:]:
            _n = len(_sh[_a] & _sh[_c])
            if not _n: continue
            _j = _n / len(_sh[_a] | _sh[_c])
            if _j >= 0.40: fails.append(f"{_a} and {_c}: {_j:.0%} shared text (near-duplicate gate, max 40%): merge them or give each its own local facts")
            elif _j >= 0.30: warns.append(f"{_a} and {_c}: {_j:.0%} shared text (fails at 40%)")
except Exception as e:
    fails.append(f"Near-duplicate gate could not run: {e}")
# (1) Sources list (task from A33; A34 19 Dec warning, failure from 25 Dec after A11 closed 202612181604): every English
# guide /guides/<slug>/ ends with id="sources" (editorial policy). Hubs (/guides/, /guides/topics/...) are exempt, and so is
# the price alert guide, which states only facts about our own service (A09, 23 Dec).
_NO_SOURCES_OK = {"guides/how-to-set-a-gold-price-alert/index.html"}
for f in sorted(glob.glob("guides/*/index.html")):
    if f.startswith("guides/topics/") or f in _NO_SOURCES_OK: continue
    if 'id="sources"' not in open(f).read(): fails.append(f"{f}: no Sources list (guide(..., sources=[...])); every guide lists its sources (editorial policy)")
# Warnings (A34, 19 Dec 2026): listed, never fail the build.
# (2) Guide photo alt text (area 7): tools/pexels_images.py sets alt to the search phrase, which often does not describe the
# photo (a "Gold ring macro" that shows a white metal ring). A14 writes what the photo shows and sets "alt_seen" to its photo_id.
try:
    _imgs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "data", "article_images.json"), encoding="utf-8"))
    for _slug, _i in sorted(_imgs.items()):
        if _i.get("alt_seen") != _i.get("photo_id"): warns.append(f"build/data/article_images.json {_slug}: photo alt {_i.get('alt')!r} is the search phrase; look at the photo, describe it, set alt_seen to its photo_id")
except Exception as e:
    warns.append(f"photo alt check could not run: {e}")
# (3) Phone copies of removed photos (A34, 27 Dec 2026, area 7): when a guide photo is rejected and its file deleted, the
# 800 px copy in src/static/img/guides/800/ stays published at a public URL that no page uses. Delete it with the photo.
for _sm in sorted(glob.glob("img/guides/800/*.webp")):
    if not os.path.exists(_sm.replace("/800/", "/")): warns.append(f"src/static/{_sm}: phone copy of a removed photo (no img/guides/{os.path.basename(_sm)}); git rm it")
if warns: print(f"{len(warns)} WARNINGS (not failures):\n  " + "\n  ".join(warns))
print("\n".join(fails) if fails else "ALL CHECKS PASS")
sys.exit(1 if fails else 0)
