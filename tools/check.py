"""Pre-publish checks. Exit code 1 on any failure. Run after build/build.py."""
import re, os, json, glob, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dist", "site"))
fails = []
for f in glob.glob("**/*.html", recursive=True):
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
print("\n".join(fails) if fails else "ALL CHECKS PASS")
sys.exit(1 if fails else 0)
