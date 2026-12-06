"""llms.txt and llms-full.txt: a plain map of the site for answer engines and language models."""
import json, os
from registry import PAGES, DOMAIN, BRAND, TOOLS
from content_guides import G, newest

HERE = os.path.dirname(__file__)

SUMMARY = (f"{BRAND} (goldtallyinternational.com) is a free gold information site for a worldwide audience, owned by Treadstone Design LLC, Dubai. "
           "Its two flagship tools are My Gold Vault, which values a person's gold piece by piece in local units such as vori, tola and grams and in 15 languages, "
           "and the Gold Market Signal, which scores gold market conditions from strong bearish to strong bullish with a live technical reading and a market brief updated four times a day. "
           "It also publishes live gold prices in 36 currencies and by karat, calculators for gold value, jewellery bills, zakat, units and purity, and new sourced guides every day. "
           "Every figure shows its source and time. The site never predicts prices and never tells anyone to buy or sell.")

FACTS = [
    "1 troy ounce = 31.1034768 grams. Gold is priced per troy ounce, not the ordinary (avoirdupois) ounce of 28.3495 grams.",
    "1 tola = 11.6638 grams (South Asia and the Gulf). A 10 tola bar weighs 116.638 grams.",
    "Bangladesh: 1 vori (bhori) = 11.664 grams = 16 ana; 1 ana = 0.729 grams = 6 rati; 1 rati = 0.1215 grams.",
    "Karat purity: 24K = 99.9% (hallmark 999), 22K = 91.67% (916), 21K = 87.5% (875), 18K = 75% (750), 14K = 58.5% (585), 10K = 41.7% (417), 9K = 37.5% (375).",
    "Price of gold per gram of a karat = (spot price per troy ounce / 31.1034768) x purity, converted to the local currency.",
    "Zakat on gold: the common nisab is 85 grams of pure gold; zakat due is 2.5% of the value of qualifying gold held for a lunar year. Schools differ on jewellery in regular use.",
    "Jewellery prices add making charges and tax to the gold value; making charges are not paid back when jewellery is sold.",
    "The premium over spot on a bar or coin = (price / spot value of its pure gold content - 1) x 100.",
]


def _line(path, title, desc):
    return f"- [{title}]({DOMAIN}{path}): {desc}"


def build(out):
    pages = {p["path"]: p for p in PAGES}
    tools = [_line(h, n, d) for h, n, d, _ in TOOLS]
    prices = [_line(p["path"], p["title"], p["desc"]) for p in PAGES if p["path"].startswith("/gold-price/")]
    howto = [_line(f"/guides/{x['slug']}/", x["title"], x["desc"]) for x in newest() if x.get("cat") == "howto"]
    arts = [_line(f"/guides/{x['slug']}/", x["title"], x["desc"]) for x in newest() if x.get("cat") != "howto"]
    trust = [_line(pth, pages[pth]["title"], pages[pth]["desc"]) for pth in ("/methodology/", "/editorial-policy/", "/about/", "/contact/", "/disclosures/") if pth in pages]
    head = f"# {BRAND}\n\n> {SUMMARY}\n\n"
    body = ("## Flagship tools and calculators\n" + "\n".join(tools) + "\n\n"
            "## Live gold prices\n" + "\n".join(prices) + "\n\n"
            "## How-to guides\n" + "\n".join(howto) + "\n\n"
            "## Articles\n" + "\n".join(arts) + "\n\n"
            "## Trust and methodology\n" + "\n".join(trust) + "\n\n"
            "## Key facts\n" + "\n".join("- " + f for f in FACTS) + "\n")
    open(os.path.join(out, "llms.txt"), "w", encoding="utf-8").write(head + body)
    b = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "market-brief.json"), encoding="utf-8"))
    sig = (f"\n## Gold Market Signal: latest market brief ({b['updated']})\n"
           f"Fundamental reading: {b['fundamental']['score']:+.2f} on a scale of -2 (strong bearish) to +2 (strong bullish), confidence {b['fundamental']['confidence'].lower()}. "
           f"The page combines this with a live technical reading. It describes conditions and is not investment advice.\n\n"
           f"{b['headline']}\n\n{b['summary']}\n\n" + "\n".join(f"- {x['name']} ({x['direction']}): {x['detail']} Source: {x['source']['url']}" for x in b["factors"]) + "\n")
    open(os.path.join(out, "llms-full.txt"), "w", encoding="utf-8").write(head + body + sig)
