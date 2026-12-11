"""Pre-publish checks. Exit code 1 on any failure. Run after build/build.py."""
import re, os, json, glob, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dist", "site"))
fails = []
for f in glob.glob("**/*.html", recursive=True):
    if re.match(r"google[0-9a-f]+\.html$", f): continue
    s = open(f).read()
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
        if re.search(r"\b(delve|game[- ]changer|in today's world|unlock the|navigate the world|buy now)\b", body, re.I): fails.append(f"{f}: banned phrase")
# BAJUS history drift (A24, task from A35): the history must include the rate the vault shows
try:
    _hist = json.load(open("data/bajus-history.json"))["rows"]
    _bd = json.load(open("data/local-rates.json"))["BD"]
    _last = max(_hist, key=lambda r: r["effective"])
    if _last["effective"] < _bd["announced"]:
        fails.append(f"data/bajus-history.json: latest row {_last['effective']} is older than BD announced {_bd['announced']} in local-rates.json")
    elif abs(round(_last["k22"] / 11.664) - _bd["gold"]["22"]) > 1:
        fails.append(f"data/bajus-history.json: last 22K Tk {_last['k22']} per bhori is Tk {round(_last['k22'] / 11.664)} per gram, local-rates.json BD 22K is Tk {_bd['gold']['22']}")
except Exception as e:
    fails.append(f"BAJUS history drift check could not run: {e}")
print("\n".join(fails) if fails else "ALL CHECKS PASS")
sys.exit(1 if fails else 0)
