#!/usr/bin/env python3
"""Technical SEO crawl of dist/site (A24).

Checks: broken internal links and fragments, redirect hops (missing trailing slash,
_redirects sources linked internally), canonicals, robots meta, sitemap coverage and
lastmod format, hreflang reciprocity, JSON-LD parse errors, FAQPage questions that are
not visible on the page, BreadcrumbList item URLs, HowTo steps, duplicate titles and
descriptions. Prints a summary and every problem. Exit code 1 if problems were found.

Usage: python3 tools/seo_crawl.py [dist/site]
"""
import json, os, re, sys, html
from html.parser import HTMLParser
from urllib.parse import urlparse, urldefrag, unquote
import xml.etree.ElementTree as ET

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "dist", "site")
ROOT = os.path.abspath(ROOT)
HOST = "www.goldtallyinternational.com"
BASE = "https://" + HOST
# Fragments read by page scripts rather than element ids.
JS_FRAGMENTS = {("/my-gold/", "example")}
# Search engine verification files: not pages.
SKIP = {"/google5c01ec7e3ddaeec2.html"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.ld, self.meta, self.alts = [], set(), [], {}, []
        self.canonical, self.title, self.hreflang = None, "", []
        self.lang = None
        self._in_ld = self._in_title = False
        self._skip = 0
        self._buf = []
        self.text = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        if tag in ("a", "link") and a.get("href"):
            rel = (a.get("rel") or "").lower()
            if tag == "link" and rel == "canonical":
                self.canonical = a["href"]
            elif tag == "link" and rel == "alternate" and a.get("hreflang"):
                self.hreflang.append((a["hreflang"], a["href"]))
            elif tag == "a":
                self.links.append(a["href"])
        if tag in ("img", "script", "source") and a.get("src"):
            self.links.append(a["src"])
        if tag == "meta" and a.get("name"):
            self.meta[a["name"].lower()] = a.get("content", "")
        if tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld, self._buf = True, []
        elif tag in ("script", "style", "template"):
            self._skip += 1
        if tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "script" and self._in_ld:
            self._in_ld = False
            self.ld.append("".join(self._buf))
        elif tag in ("script", "style", "template") and self._skip:
            self._skip -= 1
        if tag == "title":
            self._in_title = False

    def handle_data(self, d):
        if self._in_ld:
            self._buf.append(d)
        elif self._in_title:
            self.title += d
        elif not self._skip:
            self.text.append(d)


def norm(s):
    return re.sub(r"\s+", " ", html.unescape(s or "")).strip().lower()


def url_for(path):
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def resolve(target):
    """Return the file path a site path maps to, or None."""
    p = unquote(target)
    f = os.path.join(ROOT, p.lstrip("/"))
    if p.endswith("/"):
        f = os.path.join(f, "index.html")
    return f if os.path.isfile(f) else None


def walk_ld(node, out):
    if isinstance(node, dict):
        t = node.get("@type")
        types = t if isinstance(t, list) else [t]
        for ty in types:
            if ty:
                out.setdefault(ty, []).append(node)
        for v in node.values():
            walk_ld(v, out)
    elif isinstance(node, list):
        for v in node:
            walk_ld(v, out)


def main():
    problems = []
    pages = {}
    for d, _, files in os.walk(ROOT):
        if "/netlify" in d.replace(ROOT, ""):
            continue
        for fn in files:
            if fn.endswith(".html"):
                fp = os.path.join(d, fn)
                p = Page()
                with open(fp, encoding="utf-8") as fh:
                    p.feed(fh.read())
                if url_for(fp) not in SKIP:
                    pages[url_for(fp)] = p

    redirect_sources = set()
    rp = os.path.join(ROOT, "_redirects")
    if os.path.exists(rp):
        for line in open(rp, encoding="utf-8"):
            parts = line.split()
            if parts and not line.startswith("#"):
                redirect_sources.add(parts[0])

    # sitemap
    sm = {}
    tree = ET.parse(os.path.join(ROOT, "sitemap.xml"))
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    sm_alt = {}
    for u in tree.getroot().findall("s:url", ns):
        loc = u.find("s:loc", ns).text.strip()
        sm_alt[loc] = sorted((x.get("hreflang"), x.get("href")) for x in u.findall("x:link", ns))
        lm = u.find("s:lastmod", ns)
        lm = lm.text.strip() if lm is not None else None
        if loc in sm:
            problems.append(f"sitemap duplicate: {loc}")
        sm[loc] = lm
        if lm and not re.fullmatch(r"\d{4}-\d{2}-\d{2}(T[\d:]+(Z|[+-]\d{2}:\d{2}))?", lm):
            problems.append(f"sitemap bad lastmod {lm}: {loc}")
        path = urlparse(loc).path
        if not loc.startswith(BASE + "/"):
            problems.append(f"sitemap non-canonical host: {loc}")
        if path not in pages:
            problems.append(f"sitemap URL has no page: {loc}")
        else:
            pg = pages[path]
            if "noindex" in pg.meta.get("robots", ""):
                problems.append(f"sitemap URL is noindex: {loc}")
            if pg.canonical and pg.canonical != loc:
                problems.append(f"sitemap URL canonical differs: {loc} -> {pg.canonical}")

    inbound = {u: 0 for u in pages}
    titles, descs = {}, {}
    counts = {"pages": len(pages), "links": 0, "ld_blocks": 0, "faq_q": 0, "breadcrumb": 0, "howto": 0}
    types_seen = {}
    for u, pg in sorted(pages.items()):
        noindex = "noindex" in pg.meta.get("robots", "")
        if u.endswith("404.html") or u.startswith("/widget/") and u.endswith(".html"):
            noindex = True
        visible = norm(" ".join(pg.text))
        # canonical
        if not noindex:
            if not pg.canonical:
                problems.append(f"no canonical: {u}")
            elif pg.canonical != BASE + u:
                problems.append(f"canonical not self: {u} -> {pg.canonical}")
            if BASE + u not in sm and u != "/404.html":
                problems.append(f"indexable page missing from sitemap: {u}")
            t = norm(pg.title)
            titles.setdefault(t, []).append(u)
            dsc = norm(pg.meta.get("description", ""))
            if not dsc:
                problems.append(f"no meta description: {u}")
            else:
                descs.setdefault(dsc, []).append(u)
        # links
        for href in pg.links:
            if href.startswith(("mailto:", "tel:", "javascript:", "data:")):
                continue
            pr = urlparse(href)
            if pr.scheme in ("http", "https") and pr.netloc not in (HOST, "goldtallyinternational.com"):
                continue
            if pr.netloc == "goldtallyinternational.com":
                problems.append(f"link to non-www host on {u}: {href}")
            path, frag = urldefrag(href)
            path = urlparse(path).path if path else u
            if not path.startswith("/"):
                path = os.path.normpath(os.path.join(os.path.dirname(u if u.endswith("/") else u), path)).replace(os.sep, "/")
                if href.split("#")[0].endswith("/"):
                    path += "/"
            counts["links"] += 1
            if path in redirect_sources:
                problems.append(f"internal link to redirect on {u}: {href}")
                continue
            f = resolve(path)
            if not f:
                if not path.endswith("/") and resolve(path + "/"):
                    problems.append(f"link missing trailing slash (redirect hop) on {u}: {href}")
                else:
                    problems.append(f"broken link on {u}: {href}")
                continue
            tgt = url_for(f)
            if tgt in inbound and tgt != u:
                inbound[tgt] += 1
            if frag and f.endswith(".html") and tgt in pages and frag not in pages[tgt].ids and (tgt, frag) not in JS_FRAGMENTS:
                problems.append(f"broken fragment on {u}: {href}")
        # hreflang: self-reference, x-default, html lang, sitemap agreement
        if pg.hreflang:
            langs = [l for l, _ in pg.hreflang]
            if len(langs) != len(set(langs)):
                problems.append(f"hreflang duplicate language on {u}")
            if "x-default" not in langs:
                problems.append(f"hreflang without x-default on {u}")
            self_l = [l for l, h in pg.hreflang if urlparse(h).path == u and l != "x-default"]
            if not self_l:
                problems.append(f"hreflang without self-reference on {u}")
            elif pg.lang and pg.lang.split("-")[0].lower() != self_l[0].split("-")[0].lower():
                problems.append(f"html lang {pg.lang} differs from own hreflang {self_l[0]} on {u}")
            for l, h in pg.hreflang:
                if not h.startswith(BASE + "/"):
                    problems.append(f"hreflang not absolute canonical URL on {u}: {h}")
            if BASE + u in sm_alt and sm_alt[BASE + u] != sorted(pg.hreflang):
                problems.append(f"sitemap xhtml:link differs from page hreflang: {u}")
        elif sm_alt.get(BASE + u):
            problems.append(f"sitemap has xhtml:link but page has no hreflang: {u}")
        for lang, href in pg.hreflang:
            tp = urlparse(href).path
            if tp not in pages:
                problems.append(f"hreflang target missing on {u}: {lang} {href}")
            elif not any(urlparse(h).path == u for _, h in pages[tp].hreflang):
                problems.append(f"hreflang not reciprocal: {u} -> {href}")
        # structured data
        for raw in pg.ld:
            counts["ld_blocks"] += 1
            try:
                data = json.loads(raw)
            except Exception as e:
                problems.append(f"JSON-LD parse error on {u}: {e}")
                continue
            found = {}
            walk_ld(data, found)
            for ty in found:
                types_seen[ty] = types_seen.get(ty, 0) + 1
            for faq in found.get("FAQPage", []):
                for q in faq.get("mainEntity", []):
                    counts["faq_q"] += 1
                    qn = norm(q.get("name"))
                    if qn and qn not in visible:
                        problems.append(f"FAQ question not visible on {u}: {q.get('name')}")
                    ans = q.get("acceptedAnswer", {}).get("text", "")
                    an = norm(re.sub(r"<[^>]+>", " ", ans))[:60]
                    if an and an not in visible:
                        problems.append(f"FAQ answer not visible on {u}: {an[:50]}")
            for bc in found.get("BreadcrumbList", []):
                counts["breadcrumb"] += 1
                items = bc.get("itemListElement", [])
                for i, it in enumerate(items):
                    if it.get("position") != i + 1:
                        problems.append(f"breadcrumb position wrong on {u}")
                    item = it.get("item")
                    iu = item.get("@id") if isinstance(item, dict) else item
                    if iu is None and i < len(items) - 1:
                        problems.append(f"breadcrumb item without URL on {u}")
                    if iu and urlparse(iu).path not in pages:
                        problems.append(f"breadcrumb URL missing on {u}: {iu}")
            for ht in found.get("HowTo", []):
                counts["howto"] += 1
                for st in ht.get("step", []):
                    sn = norm(st.get("name") or st.get("text"))[:50]
                    if sn and sn not in visible:
                        problems.append(f"HowTo step not visible on {u}: {sn}")
            top = data if isinstance(data, list) else [data]
            for art in [n for n in top if isinstance(n, dict) and n.get("@type") in ("Article", "NewsArticle")]:
                for k in ("headline", "datePublished"):
                    if not art.get(k):
                        problems.append(f"Article missing {k} on {u}")
                if len(art.get("headline", "")) > 110:
                    problems.append(f"Article headline over 110 chars on {u}")

    # price figures without JavaScript (A34 request): USD board must carry a "$" figure
    usd = os.path.join(ROOT, "gold-price", "usd", "index.html")
    if os.path.exists(usd):
        h = open(usd, encoding="utf-8").read()
        if not re.search(r'data-o="g">\$[0-9][0-9,]*\.?[0-9]*<', h):
            problems.append("no-JS price: /gold-price/usd/ board has no $ figure (shows placeholder)")
    else:
        problems.append("missing page: /gold-price/usd/")

    for t, us in titles.items():
        if len(us) > 1:
            problems.append(f"duplicate title ({len(us)}): {', '.join(us[:4])}")
    for t, us in descs.items():
        if len(us) > 1:
            problems.append(f"duplicate description ({len(us)}): {', '.join(us[:4])}")
    orphans = [u for u, n in inbound.items() if n == 0 and BASE + u in sm and u != "/"]
    for u in orphans:
        problems.append(f"orphan (no internal links in): {u}")

    print(f"pages {counts['pages']}, sitemap URLs {len(sm)}, internal links checked {counts['links']}, "
          f"JSON-LD blocks {counts['ld_blocks']}, FAQ questions {counts['faq_q']}, breadcrumbs {counts['breadcrumb']}, HowTo {counts['howto']}")
    print("schema types: " + ", ".join(f"{k} {v}" for k, v in sorted(types_seen.items())))
    print(f"problems: {len(problems)}")
    for p in problems:
        print(" - " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
