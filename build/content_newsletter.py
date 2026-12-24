"""The Weekly Gold Tally (A17): a weekly web edition at /newsletter/<YYYY-MM-DD>/ and an archive hub at /newsletter/.
Each edition is one JSON file in build/newsletter/. The same file makes the email version for the owner:
    python3 build/content_newsletter.py 2026-12-10 > ops/outbox/email/2026-12-10.md
No sign-up form here until the owner chooses an email provider (ops/AGENTS.md, A17)."""
import glob, json, os, re, datetime
from html import escape as e
from registry import page, DOMAIN, BRAND, AUTHOR, ORG_REF

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "The Weekly Gold Tally"
EDITIONS = []
for fp in sorted(glob.glob(os.path.join(HERE, "newsletter", "*.json")), reverse=True):
    EDITIONS.append(json.load(open(fp, encoding="utf-8")))


def long_date(day):
    d = datetime.date.fromisoformat(day)
    return f"{d.day} {d.strftime('%B %Y')}"


DISCLAIMER = ("This newsletter reports what happened and points to our guides and tools. It does not predict prices, "
              "and it does not tell anyone to buy or sell. For personal financial, tax or religious decisions, ask a qualified adviser or scholar.")


def _items(items):
    out = []
    for it in items:
        name = f'<a href="{it["href"]}">{e(it["name"])}</a>' if it.get("href") else f'<b>{e(it["name"])}</b>'
        out.append(f'<li>{name}. {e(it["note"])}</li>')
    return '<ul>' + "".join(out) + '</ul>' if out else ""


def edition(ed, prev_ed, next_ed):
    day = ed["date"]
    path = f"/newsletter/{day}/"
    secs = "".join(f'<h2>{e(s["heading"])}</h2>' + "".join(f"<p>{p}</p>" for p in s.get("paras", [])) + _items(s.get("items", []))
                   for s in ed["sections"])
    src = ""
    if ed.get("sources"):
        src = '<h2 id="sources">Sources</h2><ol class="sources sm">' + "".join(
            f'<li><a href="{e(u)}" rel="noopener nofollow">{e(n)}</a></li>' for n, u in ed["sources"]) + "</ol>"
    nav = ""
    if prev_ed:
        nav += f'<a class="btn btn-line" href="/newsletter/{prev_ed["date"]}/">Previous issue: {long_date(prev_ed["date"])}</a> '
    if next_ed:
        nav += f'<a class="btn btn-line" href="/newsletter/{next_ed["date"]}/">Next issue: {long_date(next_ed["date"])}</a>'
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>{e(ed["title"])}</h1>
<p class="lede">{e(ed["lede"])}</p></div></div></section>
<section class="band"><div class="wrap layout"><article class="prose">
<p class="muted small">Issue {ed["issue"]}, published <time datetime="{day}">{long_date(day)}</time> by the {AUTHOR}. Week covered: {e(ed["week"])}.</p>
{secs}
{src}
<p class="callout">{DISCLAIMER}</p>
<p class="mt2">{nav}<a class="btn btn-line" href="/newsletter/">All issues</a></p>
</article><aside class="aside"><div class="card"><h2>Live tools</h2><ul><li><a href="/gold-price/">Live gold price</a></li><li><a href="/my-gold/">My Gold Vault</a></li><li><a href="/alerts/">Price alerts</a></li><li><a href="/gold-market-signal/">Gold Market Signal</a></li><li><a href="/gold-market-report/">Daily market reports</a></li></ul></div></aside></div></section>'''
    schema = [{"@context": "https://schema.org", "@type": "Article", "headline": ed["title"], "description": ed["desc"],
               "datePublished": day, "dateModified": ed.get("updated", day), "url": DOMAIN + path, "mainEntityOfPage": DOMAIN + path,
               "isPartOf": {"@type": "CreativeWorkSeries", "name": NAME, "url": DOMAIN + "/newsletter/"},
               "author": {"@type": "Organization", "name": AUTHOR, "url": DOMAIN + "/editorial-policy/", "parentOrganization": {"@id": ORG_REF["@id"]}},
               "publisher": ORG_REF, "image": DOMAIN + "/assets/img/og-default.png"}]
    if ed.get("sources"):
        schema[0]["citation"] = [{"@type": "CreativeWork", "name": n, "url": u} for n, u in ed["sources"]]
    page(path, ed["title"], ed["desc"], body, schema=schema,
         crumbs=[("/newsletter/", NAME), (None, long_date(day))], og_type="article", priority="0.6")
    import registry as _r
    _r.PAGES[-1]["lastmod"] = ed.get("updated", day)


for i, ed in enumerate(EDITIONS):
    edition(ed, EDITIONS[i + 1] if i + 1 < len(EDITIONS) else None, EDITIONS[i - 1] if i > 0 else None)

_cap = lambda t: t[:1].upper() + t[1:]
rows = "".join(f'<li><a href="/newsletter/{x["date"]}/"><time datetime="{x["date"]}">{long_date(x["date"])}</time><b>{e(_cap(x["subject"].split(": ", 1)[-1]))}</b>'
               f'<span class="sx-pill sx-neutral">Issue {x["issue"]}</span></a></li>' for x in EDITIONS)
page("/newsletter/", "The Weekly Gold Tally: weekly gold newsletter archive",
     "Every issue of The Weekly Gold Tally: the week's gold market recap with sources, the most useful new guides and tools, with no predictions and no advice.",
     f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>{NAME}</h1><p class="lede">A short weekly round-up from {BRAND}, published here on Thursdays when an issue is ready: what moved gold in the week, with sources, and the new guides and tools worth your time. No predictions and no advice.</p></div></div></section>
<section class="band"><div class="wrap narrow"><ul class="rep-list">{rows}</ul>
<div class="prose mt2"><h2>How to follow it</h2>
<p>Each issue is published on this page first. Email delivery has not started yet, so there is nothing to sign up for. New guides also appear in our <a href="/guides/feed.xml">guides feed</a>, and the <a href="/gold-market-report/">daily market reports</a> cover each trading day.</p>
<p>To follow the price between issues, set a free <a href="/alerts/">price alert</a> and get one email when 24K gold reaches a price per gram you choose, or add the gold you own to <a href="/my-gold/">My Gold Vault</a> to see what it is worth each day. For the events moving gold this week, read the <a href="/gold-market-signal/">Gold Market Signal</a>.</p>
<p class="callout">{DISCLAIMER}</p></div></div></section>''',
     crumbs=[(None, NAME)], priority="0.6")
if EDITIONS:
    import registry as _r
    _r.PAGES[-1]["lastmod"] = EDITIONS[0]["date"]


def email_md(ed):
    """Plain email version for the owner to paste into an email provider. Links are absolute."""
    def md(s):
        s = re.sub(r'<a href="(/[^"]*)">(.*?)</a>', lambda m: f"[{m.group(2)}]({DOMAIN}{m.group(1)})", s)
        return re.sub(r"<[^>]+>", "", s)
    out = [f"# {NAME}: email version, issue {ed['issue']} ({long_date(ed['date'])})", "",
           "Status: draft for the owner. Not sent. Paste into the email provider once one is chosen; the provider must add the sender's postal address and a one-click unsubscribe link to the footer. Links carry no tracking parameters.", "",
           f"**Subject line:** {ed['subject']}", "", f"**Preview text:** {ed['preview']}", "",
           f"**Web edition:** {DOMAIN}/newsletter/{ed['date']}/", "", "---", "", "## Body", "",
           f"**{NAME}**, issue {ed['issue']}, {long_date(ed['date'])}", "", md(ed["lede"]), ""]
    for s in ed["sections"]:
        out += [f"### {s['heading']}", ""]
        out += [md(p) + "\n" for p in s.get("paras", [])]
        for it in s.get("items", []):
            name = f"[{it['name']}]({DOMAIN}{it['href']})" if it.get("href") else f"**{it['name']}**"
            out.append(f"- {name}. {it['note']}")
        out.append("")
    if ed.get("sources"):
        out += ["### Sources", ""] + [f"- [{n}]({u})" for n, u in ed["sources"]] + [""]
    out += ["---", "", f"Read this issue on the web: {DOMAIN}/newsletter/{ed['date']}/", "", DISCLAIMER, "",
            f"{BRAND} is owned and operated by Treadstone Design LLC, Dubai, United Arab Emirates.", ""]
    return "\n".join(out)


if __name__ == "__main__":
    import sys
    day = sys.argv[1]
    print(email_md(next(x for x in EDITIONS if x["date"] == day)), end="")
