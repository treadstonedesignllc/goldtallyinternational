"""Language versions of key pages (A12, Localisation Specialist). Framework: build/locales.py.

Bangla (bn) first: /bn/ and /bn/gold-price/bdt/. Owner's rule: "Gold" stays in English in every language.
Shop figures come from src/static/data/local-rates.json (BAJUS, kept by A04); facts match the English
pages they mirror (/gold-price/bdt/), which carry the same sources.
"""
import json, os, datetime
from registry import page, DOMAIN, BRAND, ORG_REF, REF, ref_stamp, ref_karat_g, ref_has, money_ref, OZT_G, TOLA_G
from locales import bn_num, bn_digits
import ui

HERE = os.path.dirname(__file__)
VORI = 11.664
BN_MONTHS = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"]
GRADES_BN = [("22", "২২ ক্যারেট"), ("21", "২১ ক্যারেট"), ("18", "১৮ ক্যারেট"), ("trad", "সনাতন পদ্ধতি")]


def bn_date(d):
    return f"{bn_digits(d.day)} {BN_MONTHS[d.month - 1]} {bn_digits(d.year)}"


def _bajus():
    try:
        bd = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "local-rates.json"), encoding="utf-8"))["BD"]
        return bd, datetime.date.fromisoformat(bd["announced"])
    except Exception:
        return None, None


BD, BD_DATE = _bajus()


def faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"


def faq_ld(faqs, lang):
    return {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def board_bn(fixed="BDT"):
    """The live price board (same data hooks as ui.board) with Bangla labels."""
    pre = ref_has(fixed)
    m = lambda v, dp=2: money_ref(v, fixed, dp)  # noqa: E731

    def cells(k):
        if not pre:
            return "<td>…</td>" * 5
        g = ref_karat_g(k)
        return "".join(f"<td>{x}</td>" for x in (m(g), m(g * 10), m(g * TOLA_G), m(g * OZT_G), m(g * 1000, 0)))
    rows = "".join(f"<tr><th scope=row>{k}K <small>{mk}</small></th>" + cells(k) + "</tr>" for k, mk in ui.KARATS)
    oz = g = tola = kg = "…"
    if pre:
        o = REF["oz"]
        oz, g, tola, kg = m(o), m(o / OZT_G), m(o / OZT_G * TOLA_G), m(o / OZT_G * 1000, 0)
    return f'''<section class="board" data-board="full" data-fixed-cur="{fixed}" aria-label="Gold এর লাইভ দাম">
<div class="board-art">{{BOARD_ART}}</div>
<div class="board-top"><div class="board-lbl">বিশ্ববাজারে Gold এর দাম, প্রতি ট্রয় আউন্স (<span data-o="curname">Bangladeshi taka</span>)</div>
<div class="board-oz" data-o="oz">{oz}</div><div data-o="change"></div></div>
<div class="board-units"><div><span>প্রতি গ্রাম</span><b data-o="g">{g}</b></div><div><span>প্রতি তোলা</span><b data-o="tola">{tola}</b></div><div><span>প্রতি কেজি</span><b data-o="kg">{kg}</b></div></div>
<div class="tbl-scroll" style="overflow-x:auto"><table><caption class="sr">ক্যারেট অনুযায়ী Gold এর দাম</caption><thead><tr><th scope=col>ক্যারেট</th><th scope=col>প্রতি গ্রাম</th><th scope=col>প্রতি ১০ গ্রাম</th><th scope=col>প্রতি তোলা</th><th scope=col>প্রতি ট্রয় আউন্স</th><th scope=col>প্রতি কেজি</th></tr></thead><tbody data-o="rows">{rows}</tbody></table></div>
<div class="board-foot dark"><div class="stamp" data-stamp>{ref_stamp(lang="bn")}</div></div>
</section>'''


def chart_bn(fixed="BDT"):
    return f'''<div class="card chart-card">
<div class="chart-bar"><div><h3>দামের ইতিহাস</h3><p class="muted small mb0"><span data-o="rangechg"></span>. <span data-o="chartnote"></span></p></div>
<div style="display:flex;gap:8px;flex-wrap:wrap"><div class="pills" role="group" aria-label="সময়কাল"><button type="button" data-range="30" aria-pressed="false">১ মাস</button><button type="button" data-range="90" aria-pressed="true">৩ মাস</button><button type="button" data-range="182" aria-pressed="false">৬ মাস</button><button type="button" data-range="365" aria-pressed="false">১ বছর</button><button type="button" data-range="1826" aria-pressed="false">৫ বছর</button></div>
<div class="pills" role="group" aria-label="একক"><button type="button" data-unit="oz" aria-pressed="true">oz</button><button type="button" data-unit="g" aria-pressed="false">g</button></div></div></div>
<div class="fig" data-chart data-fixed-cur="{fixed}"><svg role="img" aria-label="Gold এর দামের ইতিহাসের চার্ট"></svg><div class="chart-tip" hidden></div></div>
</div>'''


def bajus_table():
    if not BD:
        return ""
    when = bn_date(BD_DATE)
    rows = "".join(f'<tr><th scope="row">{lab}</th><td>{bn_num(BD["gold"][k] * VORI)} টাকা</td><td>{bn_num(BD["gold"][k])} টাকা</td></tr>'
                   for k, lab in GRADES_BN if k in BD.get("gold", {}))
    return f'''<div class="tbl-wrap"><table class="tbl"><caption>BAJUS ঘোষিত Gold এর দাম, কার্যকর {when} থেকে</caption><thead><tr><th scope="col">ধরন</th><th scope="col">প্রতি ভরি</th><th scope="col">প্রতি গ্রাম</th></tr></thead><tbody>{rows}</tbody></table></div>'''


def _bajus_prev():
    """(previous 22K per bhori, current 22K per bhori, report label, report url) from bajus-history.json, when its last row is the rate in force."""
    try:
        rows = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))["rows"]
        r, q = rows[-1], rows[-2]
        if r["effective"] != BD["announced"]:
            return None
        s = r["sources"][0]
        return q["k22"], r["k22"], s["publisher"], s["url"]
    except Exception:
        return None


WEIGHTS_BN = [(0.1215, "১ রতি"), (0.729, "১ আনা"), (1.458, "২ আনা"), (2.916, "৪ আনা"), (5.832, "আধা ভরি (৮ আনা)"),
              (8.748, "১২ আনা"), (11.664, "১ ভরি"), (23.328, "২ ভরি"), (58.32, "৫ ভরি"), (116.64, "১০ ভরি")]


def weight_table():
    """22K and 21K Gold value for common Bangladeshi weights at the BAJUS rate in force (A12, 16 Dec)."""
    if not BD:
        return ""
    g = BD["gold"]
    dec = lambda w: bn_digits(f"{w:g}")  # noqa: E731
    rows = "".join(f'<tr><th scope="row">{lab}</th><td>{dec(w)}</td><td>{bn_num(w * g["22"])} টাকা</td><td>{bn_num(w * g["21"])} টাকা</td></tr>' for w, lab in WEIGHTS_BN)
    return f'''<div class="tbl-wrap"><table class="tbl"><caption>ওজন অনুযায়ী Gold এর দাম, কার্যকর {bn_date(BD_DATE)} থেকে BAJUS রেটে, ভ্যাটসহ, মজুরি ছাড়া</caption><thead><tr><th scope="col">ওজন</th><th scope="col">গ্রাম</th><th scope="col">২২ ক্যারেট</th><th scope="col">২১ ক্যারেট</th></tr></thead><tbody>{rows}</tbody></table></div>'''


SRC_BAJUS = ("বাংলাদেশ জুয়েলার্স সমিতি (BAJUS): Gold এর দাম", "https://www.bajus.org/gold-price")
SRC_BB = ("বণিক বার্তা: BAJUS এর দাম পরিবর্তনের খবর", "https://en.bonikbarta.com/business/Yuq9q56YITtzECF9")
# Buy-back deductions (A12, 18 Dec 2026). All three opened 18 Dec via search then fetch: Dhaka Tribune 2 Dec 2026
# (9% exchange, 15% buy back, on the set price excluding making charge and stones); TBS 14 May 2024 (10% and 15%,
# previously 9% and 13%); Financial Express 21 Jul 2023 (2023 guidelines: receipt with seller's NID, original owner only).
SRC_DT_DED = ("ঢাকা ট্রিবিউন: Gold prices fall again, ২ ডিসেম্বর ২০২৬ (বদলে ৯%, বিক্রিতে ১৫% কর্তন)", "https://www.dhakatribune.com/business/426349/gold-prices-fall-again")
SRC_TBS_DED = ("দ্য বিজনেস স্ট্যান্ডার্ড: Bajus cuts exchange, purchase rates of gold jewellery, ১৪ মে ২০২৪", "https://www.tbsnews.net/economy/bajus-cuts-exchange-purchase-rates-gold-jewellery-851191")
SRC_FE_GUIDE = ("দ্য ফিন্যান্সিয়াল এক্সপ্রেস: BAJUS rolls out new jewellery guidelines, ২১ জুলাই ২০২৩", "https://thefinancialexpress.com.bd/trade/bajus-rolls-out-new-jewellery-guidelines")


def sources_html(items):
    lis = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{lab}</a></li>' for lab, u in items)
    return f'<h2 id="sources">তথ্যসূত্র</h2><ol class="sources">{lis}</ol>'


def _vori_rates():
    """Per vori figures for 22K, 21K, 18K: the announced figures from bajus-history.json when its last row is the rate in force, else per gram x 11.664."""
    g = BD["gold"]
    v = {k: round(g[k] * VORI) for k in ("22", "21", "18") if k in g}
    try:
        r = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))["rows"][-1]
        if r["effective"] == BD["announced"]:
            v = {"22": r["k22"], "21": r["k21"], "18": r["k18"]}
    except Exception:
        pass
    return v


def _bdt_desc():
    """Dated BAJUS 22 carat rate per vori first in the snippet, rebuilt at every build from local-rates.json (A12, 19 Dec, task 202612182335).
    Bangla wording, with 22K per gram, so it differs from A41's English /gold-price/bdt/ description."""
    v = _vori_rates()
    if not {"22", "21", "18"} <= set(v):
        return "BAJUS ঘোষিত ২২, ২১, ১৮ ক্যারেট ও সনাতন Gold এর দাম প্রতি ভরি ও গ্রামে, ভ্যাট ও মজুরির হিসাব, আর টাকায় বিশ্ববাজারের লাইভ দাম।"
    d = f"{bn_digits(BD_DATE.day)} {BN_MONTHS[BD_DATE.month - 1]}"
    return (f"আজকের Gold এর দাম: ২২ ক্যারেট প্রতি ভরি {bn_num(v['22'])} টাকা, গ্রাম {bn_num(BD['gold']['22'])} টাকা (BAJUS, {d} থেকে, ভ্যাটসহ)। "
            f"ভরি ২১ ক্যারেট {bn_num(v['21'])}, ১৮ ক্যারেট {bn_num(v['18'])} টাকা।")


# ---------------------------------------------------------------- /bn/gold-price/bdt/
def bdt_page():
    if not BD:
        return
    when = bn_date(BD_DATE)
    g22, g21 = BD["gold"]["22"], BD["gold"]["21"]
    half = g22 * VORI / 2
    mk = half * 0.06
    ana_ring = 2 * 0.729 * g21
    ded = BD.get("deductions") or {}
    ex_pct, cash_pct = ded.get("exchange_pct", 9), ded.get("cash_pct", 15)
    vori22 = g22 * VORI
    ex_val, cash_val = vori22 * (100 - ex_pct) / 100, vori22 * (100 - cash_pct) / 100
    pv = _bajus_prev()
    prev_html = ""
    if pv:
        a, b, pub, url = pv
        diff = b - a
        word = "বেড়েছে" if diff > 0 else "কমেছে"
        prev_html = (f'<p>আগের রেটের তুলনায় ২২ ক্যারেটের দাম প্রতি ভরিতে {bn_num(abs(diff))} টাকা {word}: {bn_num(a)} টাকা থেকে {bn_num(b)} টাকা '
                     f'(<a href="{url}" rel="noopener" target="_blank">{pub}</a>)। আগের সব পরিবর্তন তারিখসহ পাবেন '
                     f'<a href="/bn/guides/bajus-gold-price-history/">BAJUS এর Gold এর দামের ইতিহাস</a> পাতায়।</p>') if diff else ""
    faqs = [
        ("আজ বাংলাদেশে ২২ ক্যারেট Gold এর দাম কত?",
         f"আমাদের কাছে থাকা সর্বশেষ BAJUS রেট অনুযায়ী, {when} থেকে ২২ ক্যারেট Gold এর দাম প্রতি গ্রাম {bn_num(g22)} টাকা, অর্থাৎ প্রতি ভরি প্রায় {bn_num(g22 * VORI)} টাকা, ভ্যাটসহ। BAJUS যেকোনো দিন নতুন দাম ঘোষণা করতে পারে, তাই কেনার আগে bajus.org দেখে নিন।"),
        ("১ আনা Gold এর দাম কত?",
         f"১ আনা মানে ০.৭২৯ গ্রাম। {when} থেকে কার্যকর BAJUS রেটে ১ আনা ২২ ক্যারেট Gold এর দাম {bn_num(0.729 * g22)} টাকা আর ২১ ক্যারেটের {bn_num(0.729 * g21)} টাকা, ভ্যাটসহ, মজুরি ছাড়া। অন্য ওজনের দাম এই পাতার ওজনের টেবিলে আছে।"),
        ("এক ভরিতে কত গ্রাম?",
         "এক ভরি (ভরিকে অনেকে ভোরিও বলেন) ১১.৬৬৪ গ্রাম। এক ভরি ১৬ আনা, এক আনা ৬ রতি। তাই এক আনা ০.৭২৯ গ্রাম আর এক রতি ০.১২১৫ গ্রাম।"),
        ("ঢাকা আর চট্টগ্রামে কি Gold এর দাম আলাদা?",
         "না। BAJUS এর রেট সারা দেশে একই। দোকানভেদে পার্থক্য হয় মজুরিতে, আর পুরোনো Gold কিনে নেওয়ার সময় দোকান কত কেটে রাখে তাতে।"),
        ("পুরোনো Gold বিক্রি করলে দোকান কত টাকা কেটে রাখে?",
         f"ঢাকা ট্রিবিউনে ২ ডিসেম্বর ২০২৬ প্রকাশিত BAJUS এর ঘোষণা অনুযায়ী, পুরোনো গহনা বদল করে নতুন নিলে নির্ধারিত দাম থেকে {bn_num(ex_pct)}% আর দোকানে বিক্রি করলে {bn_num(cash_pct)}% কাটা হয়। মজুরি আর পাথরের দাম ফেরত ধরা হয় না। যেমন ১ ভরি ২২ ক্যারেটে বদলে প্রায় {bn_num(ex_val)} টাকা আর বিক্রিতে প্রায় {bn_num(cash_val)} টাকা ({when} এর রেটে)। দোকানে লিখিতভাবে হিসাব চেয়ে নিন।"),
        ("BAJUS এর দামে কি ভ্যাট ধরা থাকে?",
         "হ্যাঁ। ১৮ জুন ২০২৬ থেকে BAJUS ভ্যাটসহ দাম ঘোষণা করে। Gold এর ওপর ভ্যাট এখন প্রতি ভরিতে নির্দিষ্ট ২,৫০০ টাকা, শতাংশ হিসাবে নয়। মজুরি আলাদা দিতে হয়।"),
        ("লাইভ বোর্ডের দাম BAJUS এর দামের সাথে মেলে না কেন?",
         "লাইভ বোর্ড বিশ্ববাজারের দামকে টাকায় রূপান্তর করে দেখায়। এতে ভ্যাট, দেশের বাজারে তেজাবি Gold এর বাড়তি দাম বা ব্যবসায়ীর লাভ ধরা নেই। দোকানের দামের জন্য BAJUS রেট দেখুন, বিশ্ববাজারের ওঠানামা বুঝতে বোর্ড দেখুন।"),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>বাংলাদেশে আজকের Gold এর দাম</h1>
<p class="lede">বাংলাদেশ জুয়েলার্স সমিতি (বাজুস, BAJUS) ঘোষিত ২২, ২১, ১৮ ক্যারেট ও সনাতন পদ্ধতির Gold এর দাম, প্রতি ভরি ও প্রতি গ্রামে। সাথে টাকায় বিশ্ববাজারের লাইভ দাম, ভ্যাট আর মজুরির হিসাব।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>BAJUS ঘোষিত দাম: প্রতি ভরি ও প্রতি গ্রাম</h2>
<p>নিচের দাম {when} থেকে কার্যকর, ভ্যাটসহ, মজুরি ছাড়া। প্রতি ভরির দাম হলো প্রতি গ্রামের দাম গুণ ১১.৬৬৪। উৎস: <a href="{BD.get("source_url", SRC_BAJUS[1])}" rel="noopener" target="_blank">বাংলাদেশ জুয়েলার্স সমিতি (BAJUS)</a>।</p>
{bajus_table()}
<p>এটি একটি তারিখসহ রেকর্ড, লাইভ দাম নয়। {when} এর পর BAJUS নতুন দাম ঘোষণা করে থাকতে পারে।</p>{prev_html}
</div><div class="prose">
<h2>ভরি, আনা, রতি: গ্রামে কত</h2>
<div class="tbl-wrap"><table class="tbl"><caption>বাংলাদেশে Gold মাপার একক</caption><thead><tr><th scope="col">একক</th><th scope="col">গ্রামে</th><th scope="col">হিসাব</th></tr></thead><tbody>
<tr><th scope="row">১ ভরি</th><td>১১.৬৬৪ গ্রাম</td><td>১৬ আনা</td></tr>
<tr><th scope="row">১ আনা</th><td>০.৭২৯ গ্রাম</td><td>৬ রতি</td></tr>
<tr><th scope="row">১ রতি</th><td>০.১২১৫ গ্রাম</td><td>ভরির ৯৬ ভাগের ১ ভাগ</td></tr>
<tr><th scope="row">১ তোলা</th><td>১১.৬৬৩৮ গ্রাম</td><td>ভরির প্রায় সমান</td></tr>
</tbody></table></div>
<p>প্রতি ভরির দাম থেকে প্রতি গ্রামের দাম পেতে ১১.৬৬৪ দিয়ে ভাগ করুন। প্রতি গ্রাম থেকে প্রতি ভরি পেতে ১১.৬৬৪ দিয়ে গুণ করুন। গ্রাম থেকে ভরি, আনা, রতির পুরো টেবিল আর উদাহরণ পাবেন <a href="/bn/guides/vori-to-gram/">১ ভরি Gold কত গ্রাম</a> পাতায়।</p>
</div></div></section>
<section class="band"><div class="wrap prose">
<h2 id="weights">১ আনা, আধা ভরি, ১ ভরি: ওজন অনুযায়ী Gold এর দাম</h2>
<p>নিচের টেবিলে রতি, আনা আর ভরির হিসাবে ২২ ও ২১ ক্যারেট Gold এর দাম দেওয়া হলো। প্রতিটি সংখ্যা BAJUS এর প্রতি গ্রামের রেট গুণ গ্রামে ওজন, তাই এতে ভ্যাট ধরা আছে কিন্তু মজুরি নেই। দোকানের বিলে মজুরি এর ওপর যোগ হবে।</p>
{weight_table()}
<p>যেমন, ১ ভরি ২২ ক্যারেট Gold এর দাম {bn_num(g22 * VORI)} টাকা, আর ৪ আনার একটি ২১ ক্যারেট আংটির Gold এর দাম {bn_num(2.916 * g21)} টাকা। অন্য ওজন বা ১৮ ক্যারেটের হিসাবের জন্য <a href="/bn/my-gold/">আমার Gold ভল্টে</a> গহনাটি যোগ করুন।</p>
</div></section>
<section class="band band-cream2"><div class="wrap" style="display:grid;gap:20px">
<div class="sec-head"><div><h2>টাকায় বিশ্ববাজারের লাইভ দাম</h2><p>আন্তর্জাতিক স্পট দাম টাকায় রূপান্তর করা, ভ্যাট ও মজুরির আগে। এটি দোকানের দাম নয়।</p></div></div>
{board_bn()}{chart_bn()}</div></section>
<section class="band"><div class="wrap two"><div class="prose">
<h2>BAJUS কীভাবে দাম ঠিক করে</h2>
<p>বাংলাদেশে দোকানে Gold এর দাম ঠিক করে বাংলাদেশ জুয়েলার্স সমিতি (BAJUS)। সারা দেশে একটাই রেট চলে, তাই ঢাকা, চট্টগ্রাম বা অন্য যেকোনো শহরের দোকান প্রতিটি ধরনের জন্য একই দাম থেকে হিসাব শুরু করে। BAJUS চার ধরনের Gold এর দাম প্রতি ভরিতে ঘোষণা করে: ২২ ক্যারেট, ২১ ক্যারেট, ১৮ ক্যারেট আর সনাতন পদ্ধতি।</p>
<p>দেশের বাজারে খাঁটি Gold, যাকে ব্যবসায়ীরা তেজাবি Gold বলেন, তার দাম আর বিশ্ববাজার দেখে BAJUS রেট পর্যালোচনা করে। এক সপ্তাহে একাধিকবারও দাম বদলাতে পারে। নতুন দাম সাধারণত ঘোষণার দিন সকাল ১০টা থেকে কার্যকর হয়, আর <a href="{SRC_BB[1]}" rel="noopener" target="_blank">বণিক বার্তার</a> মতো জাতীয় পত্রিকা প্রতিটি পরিবর্তনের খবর দেয়। সরকারি তালিকা পাবেন <a href="{SRC_BAJUS[1]}" rel="noopener" target="_blank">BAJUS এর ওয়েবসাইটে</a>।</p>
<h2>ভ্যাট আর মজুরি</h2>
<p>১৮ জুন ২০২৬ থেকে BAJUS ভ্যাটসহ Gold এর দাম ঘোষণা করছে। Gold এর ওপর ভ্যাট এখন শতাংশ হিসাবে নয়, প্রতি ভরিতে নির্দিষ্ট ২,৫০০ টাকা, আর জুয়েলাররা Gold এর ওপর আলাদা করে ভ্যাট যোগ করতে পারেন না। মজুরি এর ওপরে যোগ হয় এবং নকশাভেদে আলাদা। বাজেটে ভ্যাটের নিয়ম বদলাতে পারে, তাই জাতীয় রাজস্ব বোর্ডের (NBR) কাছ থেকে বর্তমান নিয়ম নিশ্চিত হয়ে নিন। বিদেশ থেকে কেনা গহনা বা বার দেশে আনলে BAJUS এর দাম নয়, ব্যাগেজ রুলসের শুল্কমুক্ত সীমা আর শুল্ক প্রযোজ্য: দেখুন <a href="/bn/guides/bringing-gold-to-bangladesh/">বিদেশ থেকে কত Gold আনা যায়</a>।</p>
<h2>উদাহরণ: আধা ভরির ২২ ক্যারেট আংটি</h2>
<p>আধা ভরি (৮ আনা) মানে ৫.৮৩২ গ্রাম। ২২ ক্যারেটের রেট প্রতি গ্রাম {bn_num(g22)} টাকা ধরলে Gold এর দাম ৫.৮৩২ × {bn_num(g22)} = {bn_num(half)} টাকা, ভ্যাটসহ। উদাহরণ হিসেবে ৬% মজুরি ধরলে তা {bn_num(mk)} টাকা, মোট বিল {bn_num(half + mk)} টাকা। মজুরি দোকান আর নকশাভেদে আলাদা, তাই দোকানে মজুরি টাকার অঙ্কে জেনে নিন।</p>
<p>আরেকটি উদাহরণ: ২ আনা (১.৪৫৮ গ্রাম) ওজনের ২১ ক্যারেটের নাকফুল বা আংটিতে, প্রতি গ্রাম {bn_num(g21)} টাকা ধরে, Gold এর দাম {bn_num(ana_ring)} টাকা, মজুরি আলাদা।</p>
<div class="callout"><p class="mb0"><b>উদাহরণের দাম:</b> এই হিসাবগুলো {when} থেকে কার্যকর BAJUS রেট দিয়ে করা, শুধু বোঝানোর জন্য। আজকের দামে হিসাব করতে <a href="/tools/jewellery-price-calculator/">গহনার দাম ক্যালকুলেটর</a> (ইংরেজিতে) ব্যবহার করুন।</p></div>
<h2 id="sell-old-gold">পুরোনো Gold বিক্রি বা বদল করলে কত কাটে</h2>
<p>দোকান আপনার পুরোনো গহনা কেনে BAJUS এর নির্ধারিত দাম থেকে একটি অংশ কেটে রেখে। <a href="{SRC_DT_DED[1]}" rel="noopener" target="_blank">ঢাকা ট্রিবিউনে ২ ডিসেম্বর ২০২৬</a> প্রকাশিত BAJUS এর ঘোষণা অনুযায়ী, পুরোনো গহনা বদল করে নতুন গহনা নিলে নির্ধারিত দাম থেকে {bn_num(ex_pct)}% কাটা হয়, আর দোকানে নগদে বিক্রি করলে কাটা হয় {bn_num(cash_pct)}%। মজুরি আর পাথরের দাম এই হিসাবে ধরা হয় না, অর্থাৎ কেনার সময় দেওয়া মজুরি ফেরত পাবেন না।</p>
<div class="tbl-wrap"><table class="tbl"><caption>১ ভরি ২২ ক্যারেট পুরোনো গহনা, {when} থেকে কার্যকর রেটে (উদাহরণ)</caption><thead><tr><th scope="col">কীভাবে দিচ্ছেন</th><th scope="col">কর্তন</th><th scope="col">আনুমানিক মূল্য</th></tr></thead><tbody>
<tr><th scope="row">BAJUS এর দাম</th><td>নেই</td><td>{bn_num(vori22)} টাকা</td></tr>
<tr><th scope="row">নতুন গহনার সাথে বদল</th><td>{bn_num(ex_pct)}%</td><td>{bn_num(ex_val)} টাকা</td></tr>
<tr><th scope="row">দোকানে নগদ বিক্রি</th><td>{bn_num(cash_pct)}%</td><td>{bn_num(cash_val)} টাকা</td></tr>
</tbody></table></div>
<p>এই হার আগেও বদলেছে। <a href="{SRC_TBS_DED[1]}" rel="noopener" target="_blank">দ্য বিজনেস স্ট্যান্ডার্ড</a> ১৪ মে ২০২৪ জানিয়েছিল বদলে ১০% আর বিক্রিতে ১৫%, তার আগে ছিল ৯% ও ১৩%। তাই দোকানে আজকের হার জেনে নিন এবং হিসাবটি লিখিত চান। BAJUS এর ২০২৩ সালের নির্দেশিকা অনুযায়ী, পুরোনো গহনা কেনার সময় দোকান বিক্রেতার নাম, ঠিকানা, মোবাইল নম্বর ও জাতীয় পরিচয়পত্রের তথ্যসহ রসিদ দেবে, আর আসল মালিক ছাড়া অন্য কারো কাছ থেকে পুরোনো গহনা কেনা নিষেধ (<a href="{SRC_FE_GUIDE[1]}" rel="noopener" target="_blank">দ্য ফিন্যান্সিয়াল এক্সপ্রেস</a>)। তাই জাতীয় পরিচয়পত্র আর কেনার রসিদ সাথে নিন। আপনার সব গহনার বদল ও বিক্রির মূল্য একসাথে দেখতে <a href="/bn/my-gold/">আমার Gold ভল্ট</a> ব্যবহার করুন।</p>
</div><div><h2 style="margin-bottom:12px">সাধারণ প্রশ্ন</h2>{faq_html(faqs)}</div></div></section>
<section class="band band-cream2"><div class="wrap prose">
<h2>আরও পড়ুন</h2>
<ul>
<li><a href="/bn/my-gold/">আমার Gold ভল্ট</a>: ভরি, আনা, রতিতে প্রতিটি গহনা যোগ করুন, BAJUS রেটে মোট মূল্য দেখুন। বাংলায় ব্যবহার করা যায়।</li>
<li><a href="/gold-price/bdt/">Gold price in Bangladesh</a>: এই পাতার ইংরেজি সংস্করণ।</li>
<li><a href="/gold-price/bdt/#dhaka">Gold rate in Dhaka</a> ও <a href="/guides/gold-rate-in-chattogram-today/">Gold rate in Chattogram</a>: শহরের বাজার ও দোকানের তথ্য (ইংরেজিতে)।</li>
<li><a href="/bn/guides/how-to-buy-gold-in-bangladesh/">বাংলাদেশে Gold কেনার নিয়ম</a>: ভ্যাট, মজুরি, রসিদ আর বিক্রিতে কত কাটে। বাংলায়।</li>
<li><a href="/bn/guides/zakat-on-gold-explained/">Gold এর যাকাত</a>: সাড়ে সাত ভরি নিসাব, ক্যারেট অনুযায়ী হিসাব ও উদাহরণ। বাংলায়।</li>
<li><a href="/bn/guides/bringing-gold-to-bangladesh/">বিদেশ থেকে কত Gold আনা যায়</a>: ১০০ গ্রাম গহনা শুল্কমুক্ত, ১১৭ গ্রাম বারে ভরিপ্রতি ৫,০০০ টাকা শুল্ক। বাংলায়।</li>
<li><a href="/tools/zakat-on-gold-calculator/">যাকাত ক্যালকুলেটর</a>: Gold এর যাকাত হিসাব (ইংরেজিতে)।</li>
</ul>
{sources_html([SRC_BAJUS, SRC_BB, SRC_DT_DED, SRC_TBS_DED, SRC_FE_GUIDE])}
<p class="small muted">Gold Tally International কখনো দামের পূর্বাভাস দেয় না এবং কাউকে কিনতে বা বেচতে বলে না। এখানকার সংখ্যা শুধু তথ্যের জন্য।</p>
</div></section>'''
    title = "বাংলাদেশে আজকের Gold এর দাম: ২২ ক্যারেট প্রতি ভরি ও গ্রাম"
    desc = _bdt_desc()
    web = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": DOMAIN + "/bn/gold-price/bdt/", "inLanguage": "bn",
           "description": desc, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/bn/gold-price/bdt/", title, desc, body, schema=[web, faq_ld(faqs, "bn")],
         crumbs=[(None, "আজকের Gold এর দাম")], nav="price", priority="0.9", lang="bn", alt_of="/gold-price/bdt/")


# ---------------------------------------------------------------- /bn/
def home_page():
    g22 = BD["gold"]["22"] if BD else None
    when = bn_date(BD_DATE) if BD else ""
    snap = (f'<p class="lede">BAJUS এর সর্বশেষ রেট ({when} থেকে): ২২ ক্যারেট প্রতি ভরি {bn_num(g22 * VORI)} টাকা, প্রতি গ্রাম {bn_num(g22)} টাকা, ভ্যাটসহ।</p>' if g22 else "")
    tools = [
        ("/bn/gold-price/bdt/", "আজকের Gold এর দাম", "BAJUS রেট প্রতি ভরি ও গ্রামে, সাথে টাকায় বিশ্ববাজারের লাইভ দাম। বাংলায়।"),
        ("/bn/my-gold/", "আমার Gold ভল্ট", "প্রতিটি গহনা ভরি, আনা বা গ্রামে যোগ করুন, আজকের দামে মোট মূল্য দেখুন। বাংলায় ব্যবহার করা যায়।"),
        ("/gold-market-signal/", "Gold Market Signal", "দিনে চারবার Gold বাজারের অবস্থা: সুদের হার, ডলার, কেন্দ্রীয় ব্যাংক ও খবর। ইংরেজিতে।"),
        ("/tools/jewellery-price-calculator/", "গহনার দাম ক্যালকুলেটর", "Gold এর দাম, মজুরি আর ভ্যাট মিলিয়ে আসল বিল। ইংরেজিতে।"),
        ("/bn/guides/zakat-on-gold-explained/", "Gold এর যাকাত", "কত ভরি Gold থাকলে যাকাত, ২২ ও ২১ ক্যারেটে নিসাব, আর BAJUS রেটে উদাহরণ। বাংলায়।"),
        ("/tools/zakat-on-gold-calculator/", "যাকাত ক্যালকুলেটর", "Gold বা রুপার নিসাব ধরে ২.৫% যাকাত, প্রতিটি ধাপ দেখানো। ইংরেজিতে।"),
        ("/bn/guides/bringing-gold-to-bangladesh/", "বিদেশ থেকে Gold আনা", "বছরে একবার ১০০ গ্রাম গহনা শুল্কমুক্ত আর ১১৭ গ্রামের বার, শুল্ক ও ঘোষণার নিয়ম। বাংলায়।"),
        ("/bn/guides/how-to-buy-gold-in-bangladesh/", "Gold কেনার নিয়ম", "BAJUS রেট, দামের ভেতরে ভ্যাট, মজুরি, রসিদ আর বিক্রিতে কত কাটে। বাংলায়।"),
        ("/bn/guides/bajus-gold-price-history/", "BAJUS দামের ইতিহাস", "জুন ২০২৬ থেকে BAJUS এর প্রতিটি দাম পরিবর্তন, তারিখ ও খবরের উৎসসহ। বাংলায়।"),
        ("/bn/guides/vori-to-gram/", "ভরি থেকে গ্রাম", "১ ভরি = ১১.৬৬৪ গ্রাম = ১৬ আনা। গ্রাম থেকে ভরি, আনা, রতির টেবিল আর খাঁটি Gold এর হিসাব। বাংলায়।"),
        ("/bn/guides/gold-karats-explained/", "ক্যারেট ও বিশুদ্ধতা", "২২, ২১, ১৮ ক্যারেট আর সনাতন পদ্ধতি: কোনটিতে কতটা খাঁটি Gold, আর প্রতি গ্রাম খাঁটি Gold এর দাম। বাংলায়।"),
        ("/tools/gold-unit-converter/", "একক রূপান্তর", "গ্রাম, তোলা, ট্রয় আউন্স ও আরও একক। ইংরেজিতে।"),
    ]
    cards = "".join(f'<a class="tcard" href="{h}"><h3>{n}</h3><p>{d}</p><span class="go arrow">খুলুন </span></a>' for h, n, d in tools)
    faqs = [
        ("Gold Tally International কী?", "Gold এর দাম আর হিসাবের একটি বিনামূল্যের ওয়েবসাইট: ৩৬টি মুদ্রায় লাইভ দাম, দেশের দোকানের রেট, ক্যালকুলেটর আর গাইড। প্রতিটি দামের সাথে উৎস ও সময় দেখানো হয়।"),
        ("বাংলাদেশে Gold এর দাম কে ঠিক করে?", "বাংলাদেশ জুয়েলার্স সমিতি (BAJUS)। তাদের রেট সারা দেশে একই, আর ১৮ জুন ২০২৬ থেকে ভ্যাটসহ ঘোষণা করা হয়।"),
        ("আপনারা কি Gold এর দামের পূর্বাভাস দেন?", "না। আমরা উৎস আর সময়সহ দাম জানাই, প্রতিটি হিসাবের সূত্র দেখাই, কিন্তু কখনো পূর্বাভাস দিই না বা কাউকে কিনতে বা বেচতে বলি না।"),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div><h1>Gold এর দাম আর হিসাব, বাংলায়</h1>
<p class="lede">বাংলাদেশের দোকানের Gold এর দাম, ভরি থেকে গ্রামের হিসাব, আর আপনার গহনার মূল্য জানার বিনামূল্যের টুল। প্রতিটি দামের সাথে উৎস ও সময়, কোনো পূর্বাভাস নেই।</p>{snap}
<p><a class="btn" href="/bn/gold-price/bdt/">আজকের Gold এর দাম দেখুন</a></p></div></div></section>
<section class="band band-cream2"><div class="wrap"><div class="sec-head"><div><h2>টুল ও পাতা</h2><p>যেগুলো এখনো বাংলায় নেই, সেগুলোর পাশে লেখা আছে। আরও পাতা বাংলায় আসছে।</p></div></div><div class="tgrid">{cards}</div></div></section>
<section class="band"><div class="wrap two"><div class="prose">
<h2>দাম কীভাবে হিসাব করা হয়</h2>
<p>বিশ্ববাজারে Gold এর দাম ডলারে, প্রতি ট্রয় আউন্সে ঠিক হয়। এক ট্রয় আউন্স ৩১.১০৩৪৭৬৮ গ্রাম। আমরা সেই দামকে টাকায় রূপান্তর করি, গ্রামে ভাগ করি, তারপর ক্যারেট অনুযায়ী খাঁটিত্ব দিয়ে গুণ করি।</p>
<p><strong>প্রতি গ্রামের দাম = প্রতি আউন্সের স্পট দাম × বিনিময় হার ÷ ৩১.১০৩৪৭৬৮ × খাঁটিত্ব</strong></p>
<div class="tbl-wrap"><table class="tbl"><caption>ক্যারেট অনুযায়ী খাঁটিত্ব</caption><thead><tr><th scope="col">ক্যারেট</th><th scope="col">খাঁটিত্ব</th><th scope="col">হলমার্ক</th></tr></thead><tbody>
<tr><th scope="row">২৪ ক্যারেট</th><td>৯৯.৯%</td><td>999</td></tr><tr><th scope="row">২২ ক্যারেট</th><td>৯১.৬৭%</td><td>916</td></tr><tr><th scope="row">২১ ক্যারেট</th><td>৮৭.৫%</td><td>875</td></tr><tr><th scope="row">১৮ ক্যারেট</th><td>৭৫%</td><td>750</td></tr></tbody></table></div>
<p>দোকানের দামে এর সাথে দেশের বাজারের পার্থক্য, ভ্যাট আর মজুরি যোগ হয়। তাই বাংলাদেশে কেনাকাটার জন্য BAJUS রেটই আসল হিসাব। বিস্তারিত আমাদের <a href="/methodology/">পদ্ধতি ও তথ্যসূত্র</a> পাতায় (ইংরেজিতে)।</p>
</div><div><h2 style="margin-bottom:12px">সাধারণ প্রশ্ন</h2>{faq_html(faqs)}</div></div></section>'''
    title = "Gold এর দাম আর হিসাব, বাংলায়"
    desc = "বাংলাদেশে আজকের Gold এর দাম BAJUS রেটে, ভরি থেকে গ্রামের হিসাব, আর গহনার মূল্য জানার বিনামূল্যের টুল। প্রতিটি দামের সাথে উৎস ও সময়।"
    web = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": DOMAIN + "/bn/", "inLanguage": "bn",
           "description": desc, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/bn/", title, desc, body, schema=[web, faq_ld(faqs, "bn")], priority="0.8", lang="bn", alt_of="/")


# ---------------------------------------------------------------- /bn/my-gold/
def vault_page():
    """My Gold Vault in Bangla: the same tool (vault.js reads the page language), with its text rendered in Bangla
    before scripts run, and a short Bangla guide to units, values and zakat below it."""
    import content_vault
    body = content_vault.body
    swaps = [
        ('<h1 data-v="title">My Gold Vault</h1>', '<h1 data-v="title">আমার Gold ভল্ট</h1>'),
        ('<p class="lede" data-v="sub">Add each piece of gold you own. See what it is worth today, piece by piece and in total.</p>',
         '<p class="lede" data-v="sub">আপনার প্রতিটি Gold-এর গহনা যোগ করুন। আজ প্রতিটির দাম আর মোট মূল্য দেখুন।</p>'),
        ('data-add data-v="add">Add a piece of gold</button>', 'data-add data-v="add">Gold-এর গহনা যোগ করুন</button>'),
        ('data-example data-v="try_ex">See an example</button>', 'data-example data-v="try_ex">উদাহরণ দেখুন</button>'),
        ('<span data-i18n="live">Live</span>', '<span data-i18n="live">লাইভ</span>'),
        ('<h2 data-v="empty_t">Your vault is empty</h2><p data-v="empty_b">Add your first piece. It takes five quick questions.</p>',
         '<h2 data-v="empty_t">আপনার ভল্ট খালি</h2><p data-v="empty_b">প্রথম গহনাটি যোগ করুন। মাত্র পাঁচটি সহজ প্রশ্ন।</p>'),
        ('<span data-v="total">Your gold is worth</span>', '<span data-v="total">আপনার Gold-এর মোট মূল্য</span>'),
        ('<span data-v="pure">Pure gold</span>', '<span data-v="pure">খাঁটি Gold</span>'),
        ('<span data-v="weight_total">Total weight</span>', '<span data-v="weight_total">মোট ওজন</span>'),
        ('<h3 data-v="by_item">Value by piece</h3>', '<h3 data-v="by_item">গহনা অনুযায়ী মূল্য</h3>'),
        ('<h3 data-v="by_karat">Value by karat</h3>', '<h3 data-v="by_karat">ক্যারেট অনুযায়ী মূল্য</h3>'),
        ('<h3 data-v="zakat">Zakat</h3>', '<h3 data-v="zakat">যাকাত</h3>'),
        ('<h3 data-v="history">Your gold over time</h3>', '<h3 data-v="history">সময়ের সাথে আপনার Gold</h3>'),
        ('data-v="back">Back</button>', 'data-v="back">পেছনে</button>'),
        ('data-v="skip" hidden>Skip</button>', 'data-v="skip" hidden>বাদ দিন</button>'),
        ('data-v="next">Next</button>', 'data-v="next">পরবর্তী</button>'),
        ('aria-label="Gold vault"', 'aria-label="Gold ভল্ট"'),
        ('class="vw-close" aria-label="Close"', 'class="vw-close" aria-label="বন্ধ করুন"'),
    ]
    for a, b in swaps:
        assert a in body, a
        body = body.replace(a, b)
    faqs = [
        ("আমার Gold ভল্ট কী?", "একটি বিনামূল্যের টুল, যেখানে আপনার প্রতিটি Gold-এর গহনা, কয়েন বা বার ওজন আর ক্যারেটসহ যোগ করলে আজকের দামে প্রতিটির মূল্য আর মোট মূল্য দেখা যায়। বাংলাদেশে দোকানের দাম হিসাব হয় BAJUS এর সর্বশেষ রেটে।"),
        ("ভরি, আনা আর রতিতে ওজন দেওয়া যায়?", "হ্যাঁ। বাংলাদেশ থেকে খুললে ওজনের একক নিজে থেকেই ভরি, আনা, রতি আর পয়েন্ট হয়। চাইলে গ্রাম, তোলা বা ট্রয় আউন্সও বেছে নিতে পারেন। ১ ভরি = ১৬ আনা = ১১.৬৬৪ গ্রাম।"),
        ("আমার গহনার তথ্য কোথায় থাকে?", "সাইন ইন না করলে তথ্য শুধু আপনার ব্রাউজারেই থাকে, আমাদের কাছে আসে না। ইমেইল দিয়ে সাইন ইন করলে তালিকাটি আপনার অ্যাকাউন্টে সংরক্ষিত হয়, যাতে অন্য ডিভাইসেও দেখতে পারেন। পাসওয়ার্ড লাগে না।"),
        ("দোকানে বিক্রি করলে কি ঠিক এই দামই পাব?", "না, এটি একটি আনুমানিক হিসাব। দোকান পুরোনো গহনা কেনা বা বদলের সময় কিছু অংশ কেটে রাখে, আর তা দোকানভেদে আলাদা। ভল্টে কর্তনের হার নিচে লেখা থাকে। বিক্রির আগে দোকান থেকে নগদ বিক্রি আর বদল, দুটোর হিসাবই জেনে নিন।"),
        ("ভল্টের যাকাতের হিসাব কীভাবে হয়?", "আপনার সব গহনায় খাঁটি Gold এর মোট ওজন ৮৫ গ্রাম বা তার বেশি হলে মূল্যের ২.৫% দেখানো হয়। নিসাবের পরিমাণ আর ব্যবহারের গহনায় যাকাত লাগে কি না, তা নিয়ে মাযহাবভেদে মত আলাদা, তাই নির্ভরযোগ্য আলেমের সাথে নিশ্চিত হয়ে নিন।"),
    ]
    guide = f'''<section class="band band-cream2"><div class="wrap two"><div class="prose">
<h2>কীভাবে ব্যবহার করবেন</h2>
<p>প্রতিটি গহনার জন্য পাঁচটি প্রশ্ন: এটি কী (আংটি, চুড়ি, চেইন, কয়েন বা বার), ওজন কত, কত ক্যারেট, পাথর আছে কি না, আর কবে পেয়েছেন। পাথরের আনুমানিক ওজন দিলে তা বাদ দিয়ে শুধু Gold এর ওজনে হিসাব হয়। কেনার দাম দিলে কেনার পর থেকে মূল্য কতটা বদলেছে, তাও দেখা যায়।</p>
<p>বাংলাদেশ থেকে খুললে ক্যারেটের তালিকায় BAJUS এর চার ধরন থাকে: ২২, ২১, ১৮ ক্যারেট আর সনাতন পদ্ধতি, সাথে ২৪ ক্যারেট।</p>
<h2>ভরি, আনা, রতি: ভল্টের একক</h2>
<div class="tbl-wrap"><table class="tbl"><caption>ভল্টে ব্যবহৃত বাংলাদেশি একক</caption><thead><tr><th scope="col">একক</th><th scope="col">গ্রামে</th><th scope="col">হিসাব</th></tr></thead><tbody>
<tr><th scope="row">১ ভরি</th><td>১১.৬৬৪ গ্রাম</td><td>১৬ আনা</td></tr>
<tr><th scope="row">১ আনা</th><td>০.৭২৯ গ্রাম</td><td>৬ রতি</td></tr>
<tr><th scope="row">১ রতি</th><td>০.১২১৫ গ্রাম</td><td>১০ পয়েন্ট</td></tr>
<tr><th scope="row">১ পয়েন্ট</th><td>০.০১২১৫ গ্রাম</td><td>রতির ১০ ভাগের ১ ভাগ</td></tr>
</tbody></table></div>
<p>যেমন, ১ ভরি ৪ আনা ওজনের চুড়ি মানে ১১.৬৬৪ + (৪ × ০.৭২৯) = ১৪.৫৮ গ্রাম। গ্রাম থেকে ভরি, আনা, রতির পুরো টেবিল পাবেন <a href="/bn/guides/vori-to-gram/">১ ভরি Gold কত গ্রাম</a> পাতায়।</p>
<h2>চারটি মূল্য কেন দেখানো হয়</h2>
<ul>
<li><b>আজকের দোকানের দাম:</b> BAJUS এর সর্বশেষ রেটে, প্রতি গ্রাম হিসাবে, মজুরি ছাড়া।</li>
<li><b>নতুন গহনার সাথে বদল করলে:</b> দোকানের দাম থেকে বদলের কর্তন বাদ দিয়ে।</li>
<li><b>দোকানে বিক্রি করলে:</b> দোকানের দাম থেকে নগদ বিক্রির কর্তন বাদ দিয়ে।</li>
<li><b>আন্তর্জাতিক বাজারমূল্য:</b> বিশ্ববাজারের স্পট দাম টাকায় রূপান্তর করে, খাঁটিত্ব অনুযায়ী।</li>
</ul>
<p>কর্তনের হার আর রেটের তারিখ ভল্টের নিচে লেখা থাকে। প্রকৃত কর্তন দোকানভেদে আলাদা, তাই বিক্রি বা বদলের আগে দোকানে জেনে নিন।</p>
<p class="small muted">Gold Tally International কখনো দামের পূর্বাভাস দেয় না এবং কাউকে কিনতে বা বেচতে বলে না। এখানকার সংখ্যা শুধু তথ্যের জন্য।</p>
</div><div><h2 style="margin-bottom:12px">সাধারণ প্রশ্ন</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">আরও দেখুন</h2>
<ul>
<li><a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a>: BAJUS রেট প্রতি ভরি ও গ্রামে।</li>
<li><a href="/bn/guides/zakat-on-gold-explained/">Gold এর যাকাত</a>: নিসাব, ব্যবহারের গহনা নিয়ে মত আর পূর্ণ উদাহরণ।</li>
<li><a href="/bn/guides/bringing-gold-to-bangladesh/">বিদেশ থেকে কত Gold আনা যায়</a>: বিদেশ থেকে আনা গহনা ভল্টে যোগ করার আগে ১০০ গ্রামের শুল্কমুক্ত সীমা আর বারের শুল্ক জেনে নিন।</li>
<li><a href="/tools/zakat-on-gold-calculator/">যাকাত ক্যালকুলেটর</a>: Gold বা রুপার নিসাব ধরে বিস্তারিত হিসাব (ইংরেজিতে)।</li>
<li><a href="/my-gold/">My Gold Vault</a>: এই পাতার ইংরেজি সংস্করণ। একই ব্রাউজারে আপনার তালিকা দুই পাতাতেই একই থাকে।</li>
</ul>
{sources_html([SRC_BAJUS, SRC_BB, SRC_DT_DED, SRC_TBS_DED, SRC_FE_GUIDE])}</div></div></div></section>
'''
    i = body.index('<script src="{VAULT_JS}"')
    body = body[:i] + guide + body[i:]
    title = "আমার Gold ভল্ট: আপনার গহনার আজকের মূল্য"
    desc = "প্রতিটি Gold এর গহনা ভরি, আনা, রতি বা গ্রামে যোগ করুন। BAJUS রেটে দোকানের দাম, বিক্রি ও বদলের আনুমানিক মূল্য আর যাকাত দেখুন। বিনামূল্যে, বাংলায়।"
    app = {"@context": "https://schema.org", "@type": "WebApplication", "@id": DOMAIN + "/bn/my-gold/#app", "name": "আমার Gold ভল্ট",
           "url": DOMAIN + "/bn/my-gold/", "inLanguage": "bn", "publisher": ORG_REF, "applicationCategory": "FinanceApplication",
           "operatingSystem": "Any", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BDT"},
           "description": desc}
    page("/bn/my-gold/", title, desc, body, schema=[app, faq_ld(faqs, "bn")],
         crumbs=[(None, "আমার Gold ভল্ট")], nav="vault", priority="0.8", lang="bn", alt_of="/my-gold/")


# ---------------------------------------------------------------- /bn/guides/zakat-on-gold-explained/
SRC_ZAKAT = [
    ("যুগান্তর, ২২ ফেব্রুয়ারি ২০২৬: সাড়ে সাত ভরি Gold বা সাড়ে বায়ান্ন তোলা রূপার নিসাব", "https://www.jugantor.com/islam-life/1069066"),
    ("যুগান্তর, ২৫ ফেব্রুয়ারি ২০২৬: ২০২৬ সালের ফিতরা ও ৫২.৫ ভরি রুপা ধরে নিসাব ২,৩০,০০০ টাকা", "https://www.jugantor.com/islam-life/1070385"),
    ("National Zakat Foundation: ভরি, তোলা থেকে গ্রামে রূপান্তর (৮৭.৪৮ গ্রাম নিসাব)", "https://nzf.org.uk/knowledge/how-do-you-convert-your-gold-from-bhoris-tolas-and-voris-into-grams/"),
    ("Islamic Relief Worldwide: Nisab (৮৭.৪৮ গ্রাম Gold, ৬১২.৩৬ গ্রাম রুপা)", "https://islamic-relief.org/zakat/nisab/"),
    ("Zakat Foundation of America: How do you calculate zakat on gold (৮৫ গ্রাম নিসাব, গহনা নিয়ে মত)", "https://www.zakat.org/how-do-you-calculate-zakat-on-gold"),
    ("Islam Question and Answer 214221: How to calculate zakah on gold (ওজন × ক্যারেট ÷ ২৪)", "https://islamqa.info/en/answers/214221/how-to-calculate-zakah-on-gold"),
    ("SeekersGuidance, ১৭ মে ২০২৬: Is zakat due on gold alloys and mixed-karat jewelry? (হানাফি: ৫০% এর বেশি Gold হলে পুরো ওজন)", "https://seekersguidance.org/answers/hanafi-fiqh/is-zakat-due-on-gold-alloys-and-mixed-karat-jewelry/"),
    ("Darul Ifta Australia (islamqa.org): Calculating zakat on jewellery (হানাফি: পুরো ওজন, একই ক্যারেটের বাজারদর)", "https://islamqa.org/hanafi/fatwa-org-au/21495/calculating-zakat-on-jewellery/"),
    SRC_BAJUS,
]


def bn_dec(x, dp=2):
    return bn_digits(f"{x:.{dp}f}")


def zakat_page():
    NIS, NIS2 = 87.48, 85.0
    pur = [("২২ ক্যারেট", 0.9167), ("২১ ক্যারেট", 0.875), ("১৮ ক্যারেট", 0.75)]
    krow = "".join(f'<tr><th scope="row">{lab}</th><td>{bn_dec(NIS / p)} গ্রাম ({bn_dec(NIS / p / VORI)} ভরি)</td>'
                   f'<td>{bn_dec(NIS2 / p)} গ্রাম ({bn_dec(NIS2 / p / VORI)} ভরি)</td></tr>' for lab, p in pur)
    ex = ""
    if BD:
        when = bn_date(BD_DATE)
        g22 = BD["gold"]["22"]
        w = 10 * VORI
        pure = w * 22 / 24
        val = w * g22
        z = val * 0.025
        w5 = 5 * VORI
        ex = f'''<h2>উদাহরণ: ১০ ভরি ২২ ক্যারেটের গহনা</h2>
<ol>
<li><b>ওজন:</b> ১০ ভরি = ১০ × ১১.৬৬৪ = {bn_dec(w)} গ্রাম।</li>
<li><b>খাঁটি Gold:</b> {bn_dec(w)} × ২২ ÷ ২৪ = {bn_dec(pure)} গ্রাম। এটি সাড়ে সাত ভরির (৮৭.৪৮ গ্রাম) নিসাবের বেশি।</li>
<li><b>মূল্য:</b> {when} থেকে কার্যকর BAJUS রেটে ২২ ক্যারেট প্রতি গ্রাম {bn_num(g22)} টাকা ধরলে {bn_dec(w)} × {bn_num(g22)} = {bn_num(val)} টাকা।</li>
<li><b>যাকাত:</b> {bn_num(val)} × ২.৫% = <b>{bn_num(z)} টাকা</b>।</li>
</ol>
<p>একই হিসাবে ৫ ভরি ({bn_dec(w5)} গ্রাম) ২২ ক্যারেটের গহনায় খাঁটি Gold {bn_dec(w5 * 22 / 24)} গ্রাম, যা Gold এর নিসাবের কম। শুধু এই Gold থাকলে যাকাত আসে না। তবে সাথে নগদ টাকা বা অন্য যাকাতযোগ্য সম্পদ থাকলে সব যোগ করে রুপার নিসাবের সাথে মিলিয়ে দেখতে হয়, আর তখন যাকাত আসতে পারে।</p>
<div class="callout"><p class="mb0"><b>উদাহরণের দাম:</b> এই হিসাব {when} থেকে কার্যকর BAJUS রেট দিয়ে করা, শুধু পদ্ধতি বোঝানোর জন্য। BAJUS রেটে ভ্যাট ধরা থাকে, আর দোকান পুরোনো গহনা কেনার সময় এর চেয়ে কম দেয়। কোন দাম ধরবেন, তা আপনার আলেমের কাছে জেনে নিন। আজকের রেট দেখুন <a href="/bn/gold-price/bdt/">আজকের Gold এর দাম</a> পাতায়।</p></div>
<p>নিজের গহনার হিসাব করতে প্রতিটি গহনার ওজন আর ক্যারেট <a href="/bn/my-gold/">আমার Gold ভল্টে</a> যোগ করুন; মোট খাঁটি Gold আর যাকাত সেখানে নিজে থেকেই দেখা যায়।</p>'''
    # A33 (15 Dec): the nisab in taka, dated from the BAJUS 22K rate (page at 8.2 with 0 clicks; the money figure was missing).
    nis_tk, nis_faq = "", []
    if BD:
        when = bn_date(BD_DATE)
        g22 = BD["gold"]["22"]
        g24 = g22 * 24 / 22
        nis_tk = (f'<p><b>টাকায় নিসাব কত:</b> {when} থেকে কার্যকর BAJUS রেটে ২২ ক্যারেট প্রতি গ্রাম {bn_num(g22)} টাকা। এই রেট থেকে খাঁটি Gold প্রতি গ্রাম প্রায় '
                  f'{bn_num(g24)} টাকা ধরলে ৮৭.৪৮ গ্রাম খাঁটি Gold এর মূল্য প্রায় <b>{bn_num(NIS * g24)} টাকা</b>, আর ৮৫ গ্রামের প্রায় {bn_num(NIS2 * g24)} টাকা। '
                  f'হানাফি মতে গহনার পুরো ওজন ধরলে সাড়ে সাত ভরি ২২ ক্যারেটের গহনার মূল্য প্রায় {bn_num(NIS * g22)} টাকা। '
                  f'এটি হিসাব করে বের করা উদাহরণ: BAJUS রেটে ভ্যাট ধরা থাকে আর রেট প্রায়ই বদলায়, তাই যাকাতের দিনের রেটে আবার হিসাব করুন। রুপার নিসাব টাকার অঙ্কে অনেক কম (নিচে দেখুন)।</p>')
        nis_faq = [("Gold এর নিসাব কত টাকা?",
                    f"{when} থেকে কার্যকর BAJUS রেটে (২২ ক্যারেট প্রতি গ্রাম {bn_num(g22)} টাকা) হিসাব করলে ৮৭.৪৮ গ্রাম খাঁটি Gold এর মূল্য প্রায় {bn_num(NIS * g24)} টাকা, "
                    f"আর ৮৫ গ্রাম ধরলে প্রায় {bn_num(NIS2 * g24)} টাকা। রেট বদলালে এই অঙ্কও বদলায়, তাই যাকাতের দিনের রেটে হিসাব করুন। রুপার নিসাব টাকায় অনেক কম, যেমন ২০২৬ সালে এক দারুল ইফতা ২,৩০,০০০ টাকা ঘোষণা করেছিল।")]
    # A33 (26 Dec): zakat per vori and per gram by grade, from the same BAJUS rates (page 153 impressions at 8.1, 0 clicks; "১ ভরি Gold এর যাকাত কত" had no direct answer).
    per_vori, vori_faq = "", []
    if BD:
        when = bn_date(BD_DATE)
        grades = [("২২ ক্যারেট", "22"), ("২১ ক্যারেট", "21"), ("১৮ ক্যারেট", "18"), ("সনাতন পদ্ধতি", "trad")]
        vrows = "".join(f'<tr><th scope="row">{lab}</th><td>{bn_num(round(BD["gold"][k] * VORI))} টাকা</td>'
                        f'<td><b>{bn_num(round(BD["gold"][k] * VORI * 0.025))} টাকা</b></td><td>{bn_num(round(BD["gold"][k] * 0.025))} টাকা</td></tr>' for lab, k in grades)
        z22, z21 = round(BD["gold"]["22"] * VORI * 0.025), round(BD["gold"]["21"] * VORI * 0.025)
        per_vori = f'''<h2>১ ভরি Gold এর যাকাত কত টাকা?</h2>
<p><b>{when} থেকে কার্যকর BAJUS রেটে ১ ভরি ২২ ক্যারেটের গহনার যাকাত প্রায় {bn_num(z22)} টাকা, আর ২১ ক্যারেটের প্রায় {bn_num(z21)} টাকা</b> (ভরির দামের ২.৫%)। এই হার তখনই প্রযোজ্য, যখন আপনার মোট যাকাতযোগ্য সম্পদ নিসাবে পৌঁছায় আর এক চান্দ্র বছর পূর্ণ হয়; তখন যাকাত দিতে হয় সব Gold এর ওপর, প্রতিটি ভরির জন্য এই হারে।</p>
<div class="tbl-wrap"><table class="tbl"><caption>প্রতি ভরি ও প্রতি গ্রাম গহনায় যাকাত, {when} থেকে কার্যকর BAJUS রেটে (হিসাব করা উদাহরণ)</caption><thead><tr><th scope="col">মান</th><th scope="col">BAJUS রেট, প্রতি ভরি</th><th scope="col">যাকাত, প্রতি ভরি (২.৫%)</th><th scope="col">যাকাত, প্রতি গ্রাম</th></tr></thead><tbody>{vrows}</tbody></table></div>
<p>BAJUS রেটে ভ্যাট ধরা থাকে, আর দোকান পুরোনো গহনা এই রেটের চেয়ে কম দামে কেনে, তাই কেউ বিক্রয়মূল্য ধরলে যাকাতের অঙ্ক কম হবে। আপনার গহনা কত ভরি, সেই সংখ্যা দিয়ে এই হার গুণ করুন, যেমন ৩ ভরি ২২ ক্যারেট হলে {bn_num(z22)} × ৩ = {bn_num(z22 * 3)} টাকা। BAJUS রেট বছরে বহুবার বদলায়; কবে কত ছিল, তা <a href="/bn/guides/bajus-gold-price-history/">BAJUS রেটের ইতিহাস</a> পাতায় দেখুন।</p>'''
        vori_faq = [("১ ভরি Gold এর যাকাত কত টাকা?",
                     f"{when} থেকে কার্যকর BAJUS রেটে ১ ভরি ২২ ক্যারেটের গহনার যাকাত প্রায় {bn_num(z22)} টাকা, ২১ ক্যারেটের প্রায় {bn_num(z21)} টাকা, "
                     f"১৮ ক্যারেটের প্রায় {bn_num(round(BD['gold']['18'] * VORI * 0.025))} টাকা (ভরির দামের ২.৫%)। মোট যাকাতযোগ্য সম্পদ নিসাবে পৌঁছালে তবেই যাকাত ফরজ হয়, আর রেট বদলালে অঙ্কও বদলায়।")]
    faqs = [
        ("কত ভরি Gold থাকলে যাকাত দিতে হয়?",
         "প্রচলিত হিসাবে সাড়ে সাত ভরি, অর্থাৎ ৮৭.৪৮ গ্রাম Gold এক চান্দ্র বছর মালিকানায় থাকলে যাকাত ফরজ হয়। কিছু প্রতিষ্ঠান ৮৫ গ্রাম ধরে। হানাফি মতে ১৮ ক্যারেট বা তার বেশি গহনার পুরো ওজন গোনা হয়, তাই সাড়ে সাত ভরি ২২ ক্যারেটের গহনাতেই নিসাব পূর্ণ। যাঁরা শুধু খাঁটি Gold ধরেন, তাঁদের হিসাবে ২২ বা ২১ ক্যারেটে নিসাবে পৌঁছাতে ওজন বেশি লাগে।"),
        ("২২ ক্যারেটের কত ভরি গহনায় নিসাব পূর্ণ হয়?",
         f"হানাফি মতে গহনার পুরো ওজন ধরা হয়, তাই সাড়ে সাত ভরি (৮৭.৪৮ গ্রাম) ২২ ক্যারেটের গহনাতেই নিসাব পূর্ণ হয়। শুধু খাঁটি Gold ধরার মতে সাড়ে সাত ভরি খাঁটি Gold এর নিসাব ধরলে ২২ ক্যারেটের {bn_dec(NIS / 0.9167)} গ্রাম, অর্থাৎ প্রায় {bn_dec(NIS / 0.9167 / VORI)} ভরি গহনায় নিসাব পূর্ণ হয়। ২১ ক্যারেটে প্রায় {bn_dec(NIS / (21 / 24) / VORI)} ভরি, ১৮ ক্যারেটে ঠিক ১০ ভরি।"),
        ("ব্যবহারের গহনায় কি যাকাত দিতে হয়?",
         "এ বিষয়ে মত আলাদা। হানাফি মাযহাব মতে নিয়মিত পরা গহনাসহ সব Gold এ যাকাত ফরজ। মালিকি, শাফেয়ি ও হাম্বলি মাযহাবের অধিকাংশ আলেমের মতে প্রচলিত সীমার মধ্যে ব্যক্তিগত ব্যবহারের গহনায় যাকাত নেই। আপনার জন্য কোনটি প্রযোজ্য, নির্ভরযোগ্য আলেমের কাছে জেনে নিন।"),
        ("Gold এর যাকাত কোন দামে হিসাব করব?",
         "যেদিন যাকাত দেওয়ার তারিখ, সেদিনের বাজারদরে। বাংলাদেশে অনেকে BAJUS এর রেট ধরেন। কেউ কেউ দোকানে বিক্রি করলে যা পাওয়া যায় সেই দাম ধরেন, যা BAJUS রেটের চেয়ে কম। কোনটি ধরবেন, আলেমের সাথে পরামর্শ করুন।"),
        ("শুধু Gold আছে, নগদ টাকা নেই, তাহলে কোন নিসাব?",
         "শুধু Gold থাকলে অনেকে Gold এর নিসাব (সাড়ে সাত ভরি) ধরেন। Gold এর সাথে নগদ টাকা, ব্যাংকের সঞ্চয় বা ব্যবসার মাল থাকলে অনেক আলেম সব যোগ করে রুপার নিসাবের (সাড়ে বায়ান্ন তোলা রুপার মূল্য) সাথে মেলাতে বলেন, যা টাকার অঙ্কে অনেক কম।"),
    ]
    faqs[1:1] = nis_faq + vori_faq
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Gold এর যাকাত: নিসাব, হিসাব ও উদাহরণ</h1>
<p class="lede"><b>Gold এর যাকাত হলো যাকাতযোগ্য Gold এর মূল্যের ২.৫%, যদি এক চান্দ্র বছর ধরে আপনার কাছে নিসাব পরিমাণ Gold থাকে। প্রচলিত নিসাব সাড়ে সাত ভরি, অর্থাৎ ৮৭.৪৮ গ্রাম; কিছু প্রতিষ্ঠান ৮৫ গ্রাম ধরে।</b> হানাফি মতে ২২, ২১ বা ১৮ ক্যারেটের গহনার পুরো ওজন ধরা হয়; অন্য মতে শুধু খাঁটি Gold (ওজন × ক্যারেট ÷ ২৪)। মোট ওজন নিসাবে পৌঁছালে যাকাতের দিনের দামে মোট মূল্যের ২.৫% দিন।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<p class="small muted">Gold Tally International এখানে Gold এর যাকাত হিসাবের প্রচলিত পদ্ধতি তুলে ধরছে। কিছু বিষয়ে, বিশেষ করে ব্যবহারের গহনা আর কোন নিসাব ধরবেন তা নিয়ে, আলেমদের মত আলাদা। আপনার জন্য কোন বিধান প্রযোজ্য, তা একজন নির্ভরযোগ্য আলেমের কাছে নিশ্চিত হয়ে নিন।</p>
<h2>নিসাব কত: সাড়ে সাত ভরি Gold, সাড়ে বায়ান্ন তোলা রুপা</h2>
<p>যাকাত ফরজ হয় যখন কারও কাছে এক চান্দ্র বছর (হাওল) ধরে নিসাব পরিমাণ সম্পদ থাকে। বাংলাদেশে প্রচলিত হিসাব হলো সাড়ে সাত ভরি Gold বা সাড়ে বায়ান্ন তোলা রুপা, অথবা এর সমমূল্যের নগদ টাকা বা ব্যবসার সম্পদ (<a href="{SRC_ZAKAT[0][1]}" rel="noopener" target="_blank">যুগান্তর</a>)।</p>
<div class="tbl-wrap"><table class="tbl"><caption>যাকাতের নিসাব, গ্রাম ও ভরিতে</caption><thead><tr><th scope="col">নিসাব</th><th scope="col">প্রচলিত একক</th><th scope="col">গ্রামে</th></tr></thead><tbody>
<tr><th scope="row">Gold</th><td>সাড়ে সাত ভরি (৭.৫ তোলা)</td><td>৮৭.৪৮ গ্রাম খাঁটি Gold</td></tr>
<tr><th scope="row">Gold (অন্য হিসাব)</th><td>২০ মিসকাল</td><td>৮৫ গ্রাম খাঁটি Gold</td></tr>
<tr><th scope="row">রুপা</th><td>সাড়ে বায়ান্ন তোলা</td><td>৬১২.৩৬ গ্রাম খাঁটি রুপা</td></tr>
</tbody></table></div>
{nis_tk}
<p>৮৭.৪৮ আর ৮৫ গ্রাম, দুটোই ক্লাসিক্যাল ২০ মিসকালের রূপান্তর। <a href="{SRC_ZAKAT[3][1]}" rel="noopener" target="_blank">Islamic Relief Worldwide</a> আর যুক্তরাজ্যের <a href="{SRC_ZAKAT[2][1]}" rel="noopener" target="_blank">National Zakat Foundation</a> ৭.৫ তোলা ধরে ৮৭.৪৮ গ্রাম ব্যবহার করে; <a href="{SRC_ZAKAT[4][1]}" rel="noopener" target="_blank">Zakat Foundation of America</a> ৮৫ গ্রাম ব্যবহার করে। পার্থক্য মাত্র ২.৪৮ গ্রাম খাঁটি Gold, তাই আপনার Gold এই দুইয়ের মাঝামাঝি হলে তবেই প্রশ্নটি গুরুত্বপূর্ণ। এক ভরি ১১.৬৬৪ গ্রাম, তাই ৭.৫ ভরি = ৮৭.৪৮ গ্রাম (ভরি, আনা আর রতির পুরো হিসাব <a href="/bn/guides/vori-to-gram/">১ ভরি কত গ্রাম</a> পাতায়)।</p>
<h2>গহনার পুরো ওজন, না শুধু খাঁটি Gold?</h2>
<p>গহনার Gold এ অন্য ধাতু মেশানো থাকে। এটি কীভাবে গোনা হবে, তা নিয়ে দুই ধরনের হিসাব আছে, আর এতে নিসাবে পৌঁছানোর ওজন বদলে যায়।</p>
<p><b>হানাফি মত (বাংলাদেশে প্রচলিত মাযহাব):</b> গহনায় অর্ধেকের বেশি Gold থাকলে পুরো গহনাকেই Gold ধরা হয়, আর পুরো ওজন নিসাবের সাথে মেলানো হয়। ২৪, ২২, ২১ আর ১৮ ক্যারেটে অর্ধেকের বেশি Gold থাকে, তাই এগুলোর পুরো ওজন গোনা হয়; সাড়ে সাত ভরি (৮৭.৪৮ গ্রাম) ওজনের ২২ ক্যারেটের গহনাতেই নিসাব পূর্ণ (<a href="{SRC_ZAKAT[6][1]}" rel="noopener" target="_blank">SeekersGuidance</a>)। মূল্য ধরা হয় খাঁটি Gold এর নয়, ওই ক্যারেটের বাজারদরে (<a href="{SRC_ZAKAT[7][1]}" rel="noopener" target="_blank">Darul Ifta Australia</a>)। ৯ ক্যারেটের মতো যে গহনায় অর্ধেকের কম Gold, সেটি নিয়ে এই আলেমদের মধ্যেও মত আলাদা।</p>
<p><b>অন্য মত:</b> শুধু খাঁটি Gold এর ওজন গোনা হয়: <b>খাঁটি Gold = ওজন × ক্যারেট ÷ ২৪</b> (<a href="{SRC_ZAKAT[5][1]}" rel="noopener" target="_blank">IslamQA ২১৪২২১</a>)। এই হিসাবে ২২ বা ২১ ক্যারেটের গহনায় নিসাবে পৌঁছাতে সাড়ে সাত ভরির বেশি ওজন লাগে, যেমন নিচের টেবিলে।</p>
<div class="tbl-wrap"><table class="tbl"><caption>খাঁটি Gold ধরে হিসাব করলে কত ওজনের গহনায় নিসাব পূর্ণ হয় (হানাফি মতে ১৮ ক্যারেট বা বেশি হলে সাড়ে সাত ভরি ওজনেই)</caption><thead><tr><th scope="col">ক্যারেট</th><th scope="col">নিসাব ৮৭.৪৮ গ্রাম ধরলে</th><th scope="col">নিসাব ৮৫ গ্রাম ধরলে</th></tr></thead><tbody>{krow}</tbody></table></div>
<p>পাথর বসানো গহনায় পাথরের ওজন বাদ দিয়ে শুধু Gold এর ওজন ধরুন। কোন গহনা <a href="/bn/guides/gold-karats-explained/">কত ক্যারেট</a>, তা রসিদ বা হলমার্কে লেখা থাকে (৯১৬ মানে ২২ ক্যারেট, ৮৭৫ মানে ২১ ক্যারেট, ৭৫০ মানে ১৮ ক্যারেট)। কেনার সময় রসিদে কী কী লেখা থাকা উচিত, তা <a href="/bn/guides/how-to-buy-gold-in-bangladesh/">বাংলাদেশে Gold কেনার গাইডে</a> আছে।</p>
<h2>Gold এর নিসাব না রুপার নিসাব?</h2>
<p>রুপার দাম Gold এর চেয়ে অনেক কম, তাই টাকার অঙ্কে রুপার নিসাব অনেক ছোট। যেমন, ২০২৬ সালে ঢাকার জামিয়া রাহমানিয়া আরাবিয়ার দারুল ইফতা ৫২.৫ ভরি রুপার মূল্য ধরে নিসাব ২,৩০,০০০ টাকা ঘোষণা করেছিল (<a href="{SRC_ZAKAT[1][1]}" rel="noopener" target="_blank">যুগান্তর, ২৫ ফেব্রুয়ারি ২০২৬</a>)। শুধু Gold থাকলে অনেকে Gold এর নিসাব ধরেন। Gold এর সাথে নগদ টাকা, সঞ্চয় বা ব্যবসার মাল থাকলে অনেক আলেম সব যোগ করে রুপার নিসাবের সাথে মেলাতে বলেন, কারণ এতে বেশি সম্পদ যাকাতের আওতায় আসে।</p>
<h2>ব্যবহারের গহনা</h2>
<p>এটিই মতভেদের প্রধান জায়গা। হানাফি মাযহাব মতে নিয়মিত পরা গহনাসহ সব Gold এ যাকাত ফরজ। মালিকি, শাফেয়ি ও হাম্বলি মাযহাবের অধিকাংশ আলেমের মতে প্রচলিত সীমার মধ্যে ব্যক্তিগত ব্যবহারের গহনায় যাকাত নেই। সঞ্চয়, বিনিয়োগ বা ব্যবসার জন্য রাখা Gold এ সব মাযহাবেই যাকাত আছে। আপনার জন্য কোনটি প্রযোজ্য, আলেমের কাছে জেনে শুধু যাকাতযোগ্য Gold হিসাবে ধরুন।</p>
{ex}
{per_vori}
<h2>কোন তারিখ, কোন দাম</h2>
<p>যাকাতের তারিখে (অনেকে রমজানে একটি নির্দিষ্ট দিন ঠিক রাখেন) সেদিনের বাজারদরে মূল্য ধরুন। যাকাত টাকায় বা Gold দিয়ে, দুইভাবেই দেওয়া যায়; বেশিরভাগ মানুষ টাকায় দেন। প্রতি বছর নতুন করে হিসাব করুন, কারণ আপনার Gold আর তার দাম দুটোই বদলায়। ২.৫% দিতে হয় পুরো যাকাতযোগ্য সম্পদের ওপর, শুধু নিসাবের বাড়তি অংশের ওপর নয়।</p>
<p>প্রবাস থেকে আনা বা উপহার পাওয়া Gold ও আপনার মালিকানায় থাকলে একই নিয়মে হিসাবে ধরুন। বিদেশ থেকে কতটা Gold শুল্ক ছাড়া আনা যায়, তা দেখুন <a href="/bn/guides/bringing-gold-to-bangladesh/">বিদেশ থেকে কত Gold আনা যায়</a> পাতায়।</p>
<p class="small muted">এই পাতা সাধারণ তথ্য, আর্থিক বা ধর্মীয় ফতোয়া নয়। Gold Tally International কখনো দামের পূর্বাভাস দেয় না এবং কাউকে কিনতে বা বেচতে বলে না।</p>
</div><div><h2 style="margin-bottom:12px">সাধারণ প্রশ্ন</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">আরও দেখুন</h2>
<ul>
<li><a href="/bn/my-gold/">আমার Gold ভল্ট</a>: প্রতিটি গহনা ভরি, আনা, রতিতে যোগ করুন; মোট খাঁটি Gold আর যাকাত নিজে থেকেই দেখা যায়। বাংলায়।</li>
<li><a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a>: BAJUS রেট প্রতি ভরি ও গ্রামে।</li>
<li><a href="/tools/zakat-on-gold-calculator/">যাকাত ক্যালকুলেটর</a>: Gold বা রুপার নিসাব বেছে নিয়ে প্রতিটি ধাপসহ হিসাব (ইংরেজিতে)।</li>
<li><a href="/guides/how-to-pay-zakat-on-gold-step-by-step/">How to pay zakat on gold step by step</a>: তারিখ ঠিক করা থেকে পরিশোধ পর্যন্ত ধাপে ধাপে (ইংরেজিতে)।</li>
<li><a href="/guides/zakat-on-gold-explained/">Zakat on gold explained</a>: এই পাতার ইংরেজি সংস্করণ।</li>
</ul>
{sources_html(SRC_ZAKAT)}</div></div></div></section>'''
    title = "Gold এর যাকাত: সাড়ে সাত ভরি নিসাব, হিসাব ও উদাহরণ"
    desc = "কত ভরি Gold থাকলে যাকাত দিতে হয়, ২২ ও ২১ ক্যারেটে নিসাব কত ভরি, ব্যবহারের গহনা নিয়ে মত, আর BAJUS রেটে ২.৫% যাকাতের পূর্ণ উদাহরণ।"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": DOMAIN + "/bn/guides/zakat-on-gold-explained/",
           "inLanguage": "bn", "description": desc, "datePublished": "2026-12-11", "dateModified": "2027-01-02",
           "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/bn/guides/zakat-on-gold-explained/", title, desc, body, schema=[art, faq_ld(faqs, "bn")],
         crumbs=[(None, "Gold এর যাকাত")], nav="guides", og_type="article", priority="0.8", lang="bn",
         alt_of="/guides/zakat-on-gold-explained/")


# ---------------------------------------------------------------- /bn/guides/bringing-gold-to-bangladesh/
# A12, 17 Dec 2026: Bangla version of the baggage rules guide (English page 110 impressions at 6.9).
# Every fact below was re-opened this run (hsia.gov.bd, The Financial Express, The Daily Star, bdnews24).
SRC_BAGGAGE = [
    ("হযরত শাহজালাল আন্তর্জাতিক বিমানবন্দর: কাস্টমস ও ব্যাগেজ রুলস (SRO ২৬১, ২ জুন ২০২৫)", "https://www.hsia.gov.bd/content-details/10/Customs,-HSIA"),
    ("The Daily Star, ৪ জুন ২০২৫: Baggage rules for gold tightened", "https://www.thedailystar.net/business/news/baggage-rules-gold-tightened-3911786"),
    ("The Financial Express, ৪ জুন ২০২৫: বছরে একবার ১১৭ গ্রাম Gold বার", "https://thefinancialexpress.com.bd/trade/travellers-can-bring-gold-via-baggage-only-once-a-year"),
    ("bdnews24.com, ৪ জুন ২০২৫ (হালনাগাদ ২১ আগস্ট ২০২৬): বছরে একবার Gold বার", "https://bdnews24.com/business/28bb0c31cd05"),
]


def baggage_page():
    duty = lambda grams: grams / VORI * 5000  # noqa: E731  Tk 5,000 per 11.664 g
    rows = "".join(f'<tr><th scope="row">{bn_num(n)} ভরি ({bn_dec(n * VORI)} গ্রাম)</th><td>{bn_num(n * 5000)} টাকা</td></tr>' for n in (1, 2, 5))
    rows += f'<tr><th scope="row">১১৭ গ্রাম (সর্বোচ্চ, প্রায় ১০ ভরি)</th><td>প্রায় {bn_num(duty(117))} টাকা</td></tr>'
    faqs = [
        ("বিদেশ থেকে কত ভরি Gold আনা যায়?",
         f"শুল্কমুক্তভাবে সর্বোচ্চ ১০০ গ্রাম (প্রায় {bn_dec(100 / VORI)} ভরি) Gold এর গহনা, এক ধরনের গহনা ১২টির বেশি নয়। এর সাথে শুল্ক দিয়ে একটি Gold বার, সর্বোচ্চ ১১৭ গ্রাম (প্রায় ১০ ভরি)। ২০২৫ সালের ব্যাগেজ রুলস অনুযায়ী দুটোই বছরে একবার।"),
        ("Gold বারে শুল্ক কত?",
         f"প্রতি ১১.৬৬৪ গ্রাম (এক ভরি) Gold এ ৫,০০০ টাকা। পুরো ১১৭ গ্রামে প্রায় {bn_num(duty(117))} টাকা। শুল্ক ভরিপ্রতি নির্দিষ্ট অঙ্ক, তাই Gold এর দাম বাড়লে বা কমলে শুল্ক বদলায় না।"),
        ("বছরে একাধিকবার Gold বার আনা যায় কি?",
         "না। ২০২৫ সালের নিয়মে ১১৭ গ্রামের Gold বার বছরে একবারই আনা যায়। আগে প্রতিবার ভ্রমণে শুল্ক দিয়ে বার আনা যেত।"),
        ("১১৭ গ্রামের বেশি Gold আনলে কী হয়?",
         "বিমানবন্দরের কাস্টমস পাতা অনুযায়ী ১১৭ গ্রামের বেশি Gold বাজেয়াপ্ত বা আটক করা হয়। ঘোষণা না দিয়ে Gold আনলে যাত্রীকে আটক ও গ্রেপ্তার করা হয় এবং ফৌজদারি মামলা হয়।"),
        ("বিদেশ থেকে কত গ্রাম রুপা আনা যায়?",
         "শুল্কমুক্তভাবে সর্বোচ্চ ২০০ গ্রাম রুপার গহনা, এক ধরনের গহনা ১২টির বেশি নয়।"),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>বিদেশ থেকে কত Gold আনা যায়: বাংলাদেশের ব্যাগেজ রুলস</h1>
<p class="lede"><b>বিদেশ থেকে বাংলাদেশে আসা একজন যাত্রী সর্বোচ্চ ১০০ গ্রাম Gold এর গহনা শুল্ক ছাড়া আনতে পারেন, এক ধরনের গহনা ১২টির বেশি নয়। এর সাথে একটি Gold বার বা পিণ্ড, সর্বোচ্চ ১১৭ গ্রাম (প্রায় ১০ ভরি), ঘোষণা দিয়ে ভরিপ্রতি ৫,০০০ টাকা শুল্কে আনা যায়, পুরো ১১৭ গ্রামে প্রায় {bn_num(duty(117))} টাকা।</b> ২০২৫ সালের ব্যাগেজ রুলস অনুযায়ী দুটো সুবিধাই বছরে একবার।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<p class="small muted">নিয়ম বদলাতে পারে। ভ্রমণের আগে জাতীয় রাজস্ব বোর্ড (NBR) বা বিমানবন্দরের কাস্টমসের কাছে বর্তমান নিয়ম নিশ্চিত হয়ে নিন। এই পাতা নিয়মের ব্যাখ্যা, কেনার পরামর্শ নয়।</p>
<h2>এক নজরে Gold ও রুপা আনার সীমা</h2>
<div class="tbl-wrap"><table class="tbl"><caption>বাংলাদেশে আসা যাত্রীর জন্য Gold ও রুপার সীমা, ব্যাগেজ রুলস ২০২৫</caption><thead><tr><th scope="col">কী</th><th scope="col">সীমা</th><th scope="col">কতবার</th><th scope="col">শুল্ক</th></tr></thead><tbody>
<tr><th scope="row">Gold এর গহনা</th><td>১০০ গ্রাম পর্যন্ত, এক ধরনের ১২টির বেশি নয়</td><td>বছরে একবার (সংবাদপত্রের খবর)</td><td>শুল্কমুক্ত</td></tr>
<tr><th scope="row">রুপার গহনা</th><td>২০০ গ্রাম পর্যন্ত, এক ধরনের ১২টির বেশি নয়</td><td>বিমানবন্দরের পাতায় উল্লেখ নেই</td><td>শুল্কমুক্ত</td></tr>
<tr><th scope="row">Gold বার বা পিণ্ড</th><td>১১৭ গ্রাম (প্রায় ১০ ভরি) পর্যন্ত</td><td>বছরে একবার</td><td>ভরিপ্রতি ৫,০০০ টাকা</td></tr>
<tr><th scope="row">১১৭ গ্রামের বেশি Gold</th><td>অনুমতি নেই</td><td>প্রযোজ্য নয়</td><td>বাজেয়াপ্ত</td></tr>
</tbody></table></div>
<p>গহনা ও বারের সীমা <a href="{SRC_BAGGAGE[0][1]}" rel="noopener" target="_blank">শাহজালাল বিমানবন্দরের কাস্টমস পাতায়</a> দেওয়া আছে, যা ২ জুন ২০২৫ তারিখের SRO নং ২৬১ উল্লেখ করে। বারের ক্ষেত্রে বছরে একবারের সীমাও সেখানে লেখা। গহনার শুল্কমুক্ত সুবিধা বছরে একবারে সীমিত হয়েছে, এ কথা জানিয়েছে <a href="{SRC_BAGGAGE[1][1]}" rel="noopener" target="_blank">The Daily Star</a>; বিমানবন্দরের পাতার শুল্কমুক্ত তালিকায় এটি আলাদা করে লেখা নেই। বছরে দুইবার আসার পরিকল্পনা থাকলে কাস্টমসে জিজ্ঞেস করে নিন।</p>
<h2>২০২৫ সালে কী বদলেছে</h2>
<p>আগের নিয়মে প্রতিবার ভ্রমণে শুল্ক দিয়ে ১১৭ গ্রামের একটি বার আনা যেত, আর শুল্ক ছিল ভরিপ্রতি ৪,০০০ টাকা। জুন ২০২৫ এর নতুন নিয়মে বার আনা যায় বছরে একবার, আর শুল্ক বেড়ে ভরিপ্রতি ৫,০০০ টাকা হয়েছে (<a href="{SRC_BAGGAGE[1][1]}" rel="noopener" target="_blank">The Daily Star</a>, <a href="{SRC_BAGGAGE[2][1]}" rel="noopener" target="_blank">The Financial Express</a>, <a href="{SRC_BAGGAGE[3][1]}" rel="noopener" target="_blank">bdnews24.com</a>)। গহনার শুল্কমুক্ত সুবিধাও এখন বছরে একবার।</p>
<h2>Gold বারে কত শুল্ক</h2>
<p>শুল্ক Gold এর দামের শতাংশ নয়, ভরিপ্রতি নির্দিষ্ট ৫,০০০ টাকা। তাই বাজারে দাম যা-ই হোক, শুল্ক একই থাকে। এক ভরি ১১.৬৬৪ গ্রাম; রসিদের গ্রাম থেকে ভরি আর আনার হিসাব আছে <a href="/bn/guides/vori-to-gram/">ভরি থেকে গ্রাম</a> পাতায়।</p>
<div class="tbl-wrap"><table class="tbl"><caption>বাংলাদেশে আনা Gold বারের কাস্টমস শুল্ক</caption><thead><tr><th scope="col">বারের ওজন</th><th scope="col">শুল্ক</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>শুল্ক যোগ করার পর বারের মোট খরচ দেশের দামের সাথে মিলিয়ে দেখতে <a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a> পাতায় BAJUS রেট দেখুন, আর এ বছর রেট কতবার ও কতটা বদলেছে তা <a href="/bn/guides/bajus-gold-price-history/">BAJUS দামের ইতিহাস</a> পাতায়। দুবাই আর দেশের দামের তুলনা করতে <a href="/tools/dubai-vs-home-gold-price/">Dubai vs Home ক্যালকুলেটর</a> (ইংরেজিতে) ব্যবহার করুন।</p>
<h2>বিমানবন্দরে কীভাবে ঘোষণা দেবেন</h2>
<ol>
<li><b>ঘোষণাপত্র পূরণ করুন।</b> বিমানবন্দরের পাতা অনুযায়ী ঘোষণাপত্র (শিডিউল ১) নামার আগে বিমানে দেওয়া হয়, কাস্টমসেও পাওয়া যায়।</li>
<li><b>বার থাকলে অবশ্যই ঘোষণা দিন।</b> Gold বার কখনো শুল্কমুক্ত নয়, তাই কাস্টমসে ঘোষণা দিয়ে শুল্ক পরিশোধ করতে হয়।</li>
<li><b>দেরিতে ঘোষণা।</b> ভুলে বা অনিবার্য কারণে কাস্টমস হল ছাড়ার আগে ঘোষণা দিতে না পারলে, বিমানবন্দরের পাতা অনুযায়ী পৌঁছানোর ৭ দিনের মধ্যে বিমানবন্দরের পাশের কাস্টম হাউসে ঘোষণা দিতে হয়। The Daily Star জানিয়েছিল, ২০২৫ সালের নিয়মে এই সময় ৭ দিন থেকে বাড়িয়ে ৩০ দিন করা হয়েছে। দুই উৎসে সময় আলাদা, তাই ৭ দিনের মধ্যেই ঘোষণা দেওয়া নিরাপদ।</li>
<li><b>বৈদেশিক মুদ্রা।</b> ১০,০০০ মার্কিন ডলার বা সমমূল্যের বেশি বৈদেশিক মুদ্রা আনলে FMJ ফর্ম পূরণ করে কাস্টমসে ঘোষণা দিতে হয়।</li>
</ol>
<p>শুধু ১০০ গ্রামের মধ্যে গহনা থাকলে ফর্ম পূরণ লাগবে কিনা, তা নিয়ে খবরে ভিন্নতা আছে। নিশ্চিত না হলে ঘোষণা দিন: এতে খরচ নেই, আর ঘোষণাপত্র প্রমাণ রাখে যে আপনি বছরের সুবিধা নিয়ম মেনে নিয়েছেন। রসিদ সংরক্ষণ নিয়ে আরও জানতে পড়ুন <a href="/guides/how-to-declare-gold-at-customs/">How to declare gold at customs</a> (ইংরেজিতে)।</p>
<h2>অঘোষিত বা বাড়তি Gold এর কী হয়</h2>
<p>বিমানবন্দরের কাস্টমস পাতা অনুযায়ী ১১৭ গ্রামের বেশি Gold কাস্টমস বাজেয়াপ্ত বা আটক করে। ঘোষণা ছাড়া Gold বহনকারী যাত্রীকে আটক ও গ্রেপ্তার করা হয় এবং ফৌজদারি মামলা হয়। সীমা প্রতি যাত্রী ও প্রতি বছরের জন্য, তাই কেনার আগে হিসাব করে নিন।</p>
<h2>Gold এর কয়েন</h2>
<p>আমরা যে সরকারি তথ্য পড়েছি, তাতে গহনা আর বার বা পিণ্ডের সীমা আছে, কয়েনের কথা আলাদা করে নেই। বিদেশে কয়েন কেনার আগে বিমানবন্দরের কাস্টমসে জেনে নিন সেটি কীভাবে গণ্য হবে।</p>
<p class="small muted">এই পাতা সাধারণ তথ্য, আইনি পরামর্শ নয়। Gold Tally International কখনো দামের পূর্বাভাস দেয় না এবং কাউকে কিনতে বা বেচতে বলে না।</p>
</div><div><h2 style="margin-bottom:12px">সাধারণ প্রশ্ন</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">আরও দেখুন</h2>
<ul>
<li><a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a>: BAJUS রেট প্রতি ভরি ও গ্রামে। বাংলায়।</li>
<li><a href="/bn/my-gold/">আমার Gold ভল্ট</a>: আনা গহনা ভরি, আনা, রতিতে যোগ করে মোট মূল্য দেখুন। বাংলায়।</li>
<li><a href="/bn/guides/zakat-on-gold-explained/">Gold এর যাকাত</a>: সাড়ে সাত ভরি নিসাব আর হিসাবের উদাহরণ। বাংলায়।</li>
<li><a href="/guides/dubai-gold-customs-allowance/">Dubai gold customs allowance</a>: দুবাই থেকে Gold নিয়ে যাওয়ার নিয়ম (ইংরেজিতে)।</li>
<li><a href="/bn/guides/how-to-buy-gold-in-bangladesh/">বাংলাদেশে Gold কেনার নিয়ম</a>: দেশে কেনার আগে কী দেখবেন। বাংলায়।</li>
<li><a href="/guides/bringing-gold-to-bangladesh/">Gold allowance in Bangladesh</a>: এই পাতার ইংরেজি সংস্করণ।</li>
</ul>
{sources_html(SRC_BAGGAGE)}</div></div></div></section>'''
    title = "বিদেশ থেকে কত Gold আনা যায়: ১০০ গ্রাম গহনা, ১১৭ গ্রাম বার"
    desc = "বিদেশ থেকে বাংলাদেশে কত Gold আনা যায়: বছরে একবার ১০০ গ্রাম গহনা শুল্কমুক্ত, একটি ১১৭ গ্রামের বার ভরিপ্রতি ৫,০০০ টাকা শুল্কে, ঘোষণা আর বাজেয়াপ্তের নিয়ম।"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": DOMAIN + "/bn/guides/bringing-gold-to-bangladesh/",
           "inLanguage": "bn", "description": desc, "datePublished": "2026-12-17", "dateModified": "2026-12-17",
           "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/bn/guides/bringing-gold-to-bangladesh/", title, desc, body, schema=[art, faq_ld(faqs, "bn")],
         crumbs=[(None, "বিদেশ থেকে Gold আনা")], nav="guides", og_type="article", priority="0.8", lang="bn",
         alt_of="/guides/bringing-gold-to-bangladesh/")


# Bangla buying guide (A12, 22 Dec 2026). Sources opened 22 Dec via search then fetch: Daily Star 30 Jun 2026
# (fixed VAT Tk 2,500 per bhori on gold, 5% capital gains tax on gold sale profits), UNB 18 Jun 2026 (VAT inclusive
# BAJUS prices from 18 Jun 10:00, no separate VAT on gold, making charge by design), Dhaka Tribune 19 Dec 2026
# (rates, 9% exchange and 15% sale deduction on the price excluding making charge and stones), Financial Express
# 31 Oct 2026 (NBR: BIN before new gold-dealing licences). FE 2023 guidelines opened 18 Dec (receipt with seller NID).
SRC_BUY = [
    ("The Daily Star: Govt fixes flat VAT on gold, diamonds, silver, ৩০ জুন ২০২৬", "https://www.thedailystar.net/business/news/govt-fixes-flat-vat-gold-diamonds-silver-4212521"),
    ("UNB: Gold ornament prices fall as BAJUS adopts new VAT inclusive pricing system, ১৮ জুন ২০২৬", "https://unb.com.bd/category/Business/gold-ornament-prices-fall-as-bajus-adopts-new-vat-inclusive-pricing-system/188524"),
    ("ঢাকা ট্রিবিউন: Gold becomes cheaper by Tk3,150 per bhori, ১৯ ডিসেম্বর ২০২৬", "https://www.dhakatribune.com/business/428000/gold-becomes-cheaper-by-tk3-150-per-bhori"),
    ("দ্য ফিন্যান্সিয়াল এক্সপ্রেস: NBR takes DCs onboard to tighten jewellery oversight for VAT netting, ৩১ অক্টোবর ২০২৬", "https://thefinancialexpress.com.bd/trade/nbr-takes-dcs-onboard-to-tighten-jewellery-oversight-for-vat-netting"),
    SRC_FE_GUIDE,
    SRC_BAJUS,
]


def buy_page():
    v = _vori_rates()
    when = bn_date(BD_DATE)
    k22 = v["22"]
    vat_share = 2500 / k22 * 100
    rows = "".join(f'<tr><th scope="row">{lab}</th><td>{bn_num(v[k])} টাকা</td><td>{bn_num(v[k] / VORI)} টাকা</td><td>{bn_num(v[k] / 16)} টাকা</td></tr>'
                   for k, lab in GRADES_BN[:3] if k in v)
    if "trad" in BD["gold"]:
        tv = round(BD["gold"]["trad"] * VORI)
        try:
            r = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))["rows"][-1]
            if r["effective"] == BD["announced"]:
                tv = r["trad"]
        except Exception:
            pass
        rows += f'<tr><th scope="row">সনাতন পদ্ধতি</th><td>{bn_num(tv)} টাকা</td><td>{bn_num(tv / VORI)} টাকা</td><td>{bn_num(tv / 16)} টাকা</td></tr>'
    # Worked bill: a 4 ana 22K ring and a 1 bhori 22K chain, with an example making charge.
    ring = k22 / 4
    mk = 3000
    chain = k22
    mk2 = 10000
    ex_d, sale_d = 9, 15
    steps = [
        ("আজকের BAJUS রেট দেখে নিন", "BAJUS ২২, ২১, ১৮ ক্যারেট আর সনাতন পদ্ধতির Gold এর দাম প্রতি ভরিতে ঘোষণা করে, আর প্রায়ই বদলায়। দোকানে যাওয়ার আগে সর্বশেষ রেট জেনে নিন।"),
        ("ক্যারেট ঠিক করুন", "২২ ক্যারেটে খাঁটি Gold বেশি, তাই ভরিপ্রতি দামও বেশি। ২১ ও ১৮ ক্যারেট আর সনাতন পদ্ধতির Gold এর দাম ক্রমে কম।"),
        ("সামনে ওজন করিয়ে নিন", "গহনা আপনার সামনে ওজন করতে বলুন, আর ভরি, আনা, রতির সাথে গ্রামেও ওজন লিখে নিন।"),
        ("মজুরি আগে লিখিতভাবে ঠিক করুন", "মজুরি নকশা অনুযায়ী আলাদা হয় এবং Gold এর দামের উপর যোগ হয়। মোট মজুরি টাকায় লিখে নিন।"),
        ("ভ্যাট আলাদা দেবেন না", "১৮ জুন ২০২৬ থেকে BAJUS এর Gold এর দামে ভ্যাট ধরা থাকে। বিলে Gold এর উপর আলাদা ভ্যাট থাকলে প্রশ্ন করুন।"),
        ("পূর্ণ রসিদ নিন", "রসিদে ক্যারেট, ওজন, যে রেটে হিসাব হয়েছে, মজুরি আর মোট টাকা লেখা থাকবে। পরে বিক্রি বা বদলের জন্য রসিদটি রেখে দিন।"),
    ]
    faqs = [
        ("বাংলাদেশে Gold এর দাম কে ঠিক করে?",
         "বাংলাদেশ জুয়েলার্স সমিতি (BAJUS) ২২, ২১, ১৮ ক্যারেট আর সনাতন পদ্ধতির Gold এর দাম প্রতি ভরিতে ঘোষণা করে। দেশের জুয়েলাররা এই রেটে বিক্রি করে, আর বিশ্ববাজারের সাথে মিলিয়ে BAJUS প্রায়ই দাম বদলায়।"),
        ("Gold এর দামে কি ভ্যাট ধরা থাকে?",
         f"হ্যাঁ। ১৮ জুন ২০২৬ থেকে BAJUS এর ঘোষিত Gold এর দামে ভ্যাট ধরা থাকে, আর জুয়েলাররা ক্রেতার কাছ থেকে আলাদা ভ্যাট নিতে পারে না। অর্থ আইন ২০২৬ অনুযায়ী Gold এ ভ্যাট এখন ভরিপ্রতি নির্দিষ্ট ২,৫০০ টাকা, যা আগের ৫% এর জায়গায় এসেছে। মজুরি আলাদা।"),
        ("Gold এর মজুরি কত?",
         "মজুরির কোনো নির্দিষ্ট হার নেই। BAJUS এর ঘোষণায় বলা থাকে, মজুরি গহনার নকশা অনুযায়ী ঠিক হবে। তাই কেনার আগে কয়েকটি দোকানে মোট মজুরি টাকায় জেনে তুলনা করুন।"),
        ("পুরোনো গহনা বিক্রি বা বদল করলে কত কাটে?",
         f"১৯ ডিসেম্বর ২০২৬ এর BAJUS ঘোষণা অনুযায়ী বদলের সময় {bn_digits(ex_d)}% আর বিক্রির সময় {bn_digits(sale_d)}% কাটা হয়, মজুরি ও পাথরের দাম বাদ দিয়ে Gold এর দামের উপর। আলাদা ভ্যাট কাটা যায় না।"),
        ("Gold বিক্রি করলে কি কর দিতে হয়?",
         "The Daily Star জানিয়েছে, অর্থ আইন ২০২৬ এ Gold ও গহনা বিক্রির মুনাফায় মূলধনী লাভ কর ৫% রাখা হয়েছে (প্রস্তাব ছিল ১৫%)। কেনার রসিদ রাখুন, কারণ সেটিই আপনার ক্রয়মূল্যের প্রমাণ। নিজের ক্ষেত্রে কী প্রযোজ্য, তা কর উপদেষ্টা বা জাতীয় রাজস্ব বোর্ডের (NBR) কাছে নিশ্চিত হয়ে নিন।"),
        ("১ ভরি Gold কত গ্রাম?",
         "১ ভরি ১১.৬৬৪ গ্রাম। ১ ভরিতে ১৬ আনা, ১ আনা ০.৭২৯ গ্রাম, আর ১ আনায় ৬ রতি।"),
    ]
    li = "".join(f"<li><b>{a}।</b> {b}</li>" for a, b in steps)
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>বাংলাদেশে Gold কেনার নিয়ম: BAJUS রেট, ভ্যাট, মজুরি ও রসিদ</h1>
<p class="lede"><b>বাংলাদেশে Gold কিনতে প্রথমে আপনার ক্যারেটের সর্বশেষ BAJUS রেট দেখুন, দোকানে সামনে ওজন করিয়ে ভরি ও গ্রামে লিখে নিন, মজুরি আগে লিখিতভাবে ঠিক করুন, আর ক্যারেট, ওজন, রেট ও মোট টাকা লেখা রসিদ নিন।</b> ১৮ জুন ২০২৬ থেকে BAJUS এর দামে ভ্যাট ধরা থাকে, Gold এ ভ্যাট এখন ভরিপ্রতি নির্দিষ্ট ২,৫০০ টাকা, তাই বিলে আলাদা ভ্যাট যোগ হওয়ার কথা নয়। মজুরি আলাদা।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<p class="small muted">এই পাতা কেনার নিয়মের ব্যাখ্যা, কেনার পরামর্শ নয়। Gold Tally International কখনো দামের পূর্বাভাস দেয় না এবং কাউকে কিনতে বা বেচতে বলে না।</p>
<h2>ধাপে ধাপে Gold কেনা</h2>
<ol>{li}</ol>
<h2>BAJUS এর আজকের রেট</h2>
<p>BAJUS প্রতি ভরির দাম ঘোষণা করে; প্রতি গ্রাম আর প্রতি আনার দাম আমরা ভরির দাম থেকে হিসাব করেছি (১ ভরি ১১.৬৬৪ গ্রাম, ১৬ আনা)। দামে ভ্যাট ধরা আছে, মজুরি নেই।</p>
<div class="tbl-wrap"><table class="tbl"><caption>BAJUS ঘোষিত Gold এর দাম, কার্যকর {when} থেকে, ভ্যাটসহ</caption><thead><tr><th scope="col">ধরন</th><th scope="col">প্রতি ভরি</th><th scope="col">প্রতি গ্রাম (হিসাব)</th><th scope="col">প্রতি আনা (হিসাব)</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>এটি একটি তারিখসহ রেকর্ড; এরপর BAJUS নতুন দাম ঘোষণা করে থাকতে পারে। সর্বশেষ রেট আর টাকায় বিশ্ববাজারের লাইভ দাম দেখুন <a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a> পাতায়।</p>
<h2>Gold এ ভ্যাট কত?</h2>
<p><b>বাংলাদেশে Gold ও Gold এর গহনায় ভ্যাট ভরিপ্রতি নির্দিষ্ট ২,৫০০ টাকা, যা অর্থ আইন ২০২৬ আগের ৫% এর জায়গায় ঠিক করেছে, আর এটি BAJUS এর দামের ভেতরেই ধরা।</b> {when} এর ২২ ক্যারেট রেটে (ভরিপ্রতি {bn_num(k22)} টাকা) এটি দামের প্রায় {bn_dec(vat_share, 1)}%।</p>
<p><a href="{SRC_BUY[1][1]}" rel="noopener" target="_blank">UNB</a> জানিয়েছে, ১৮ জুন ২০২৬ সকাল ১০টা থেকে BAJUS ভ্যাটসহ দাম ঘোষণা শুরু করে, আর জুয়েলাররা ক্রেতার কাছ থেকে Gold এর উপর আলাদা ভ্যাট নিতে পারবে না। সংসদে পাস হওয়া সংশোধিত অর্থ বিলে Gold ও প্লাটিনামে ভরিপ্রতি ২,৫০০ টাকা আর রুপায় ভরিপ্রতি ১০০ টাকা ভ্যাট ঠিক হয় (<a href="{SRC_BUY[0][1]}" rel="noopener" target="_blank">The Daily Star</a>, ৩০ জুন ২০২৬)। ১৯ ডিসেম্বর ২০২৬ এর ঘোষণাতেও BAJUS আবার বলেছে, ক্রেতার কাছ থেকে আলাদা ভ্যাট নেওয়া যাবে না (<a href="{SRC_BUY[2][1]}" rel="noopener" target="_blank">ঢাকা ট্রিবিউন</a>)। প্রতিটি বাজেটে কর বদলাতে পারে, তাই বর্তমান হার NBR এর কাছে নিশ্চিত হয়ে নিন।</p>
<h2>মজুরি কীভাবে হিসাব হয়</h2>
<p>BAJUS এর প্রতিটি ঘোষণায় বলা থাকে, মজুরি গহনার নকশা অনুযায়ী ঠিক হবে। তাই একই ওজনের দুটি গহনার মজুরি আলাদা হতে পারে, আর দোকানভেদেও আলাদা। মজুরি শতাংশে না শুনে মোট টাকায় জেনে নিন, তারপর কয়েকটি দোকানে তুলনা করুন।</p>
<div class="callout"><p class="mb0"><b>উদাহরণ (মজুরির অঙ্কগুলো শুধু হিসাব দেখানোর জন্য ধরা):</b> {when} এর রেটে ৪ আনার একটি ২২ ক্যারেটের আংটির Gold এর দাম {bn_num(k22)} ÷ ৪ = {bn_num(ring)} টাকা। মজুরি {bn_num(mk)} টাকা হলে মোট {bn_num(ring + mk)} টাকা। ১ ভরির একটি ২২ ক্যারেটের চেইনে Gold {bn_num(chain)} টাকা, মজুরি {bn_num(mk2)} টাকা হলে মোট {bn_num(chain + mk2)} টাকা। দুটো বিলেই ভ্যাট আলাদা যোগ হয় না।</p></div>
<p>নিজের গহনার পুরো দাম বানাতে <a href="/tools/jewellery-price-calculator/">গহনার দাম ক্যালকুলেটর</a> (ইংরেজিতে) ব্যবহার করুন।</p>
<h2>ভরি, আনা ও গ্রাম</h2>
<p>দোকানে ওজন সাধারণত ভরি, আনা আর রতিতে বলা হয়। ১ ভরি ১১.৬৬৪ গ্রাম, ১ ভরিতে ১৬ আনা, ১ আনা ০.৭২৯ গ্রাম, আর ১ আনায় ৬ রতি (পুরো হিসাব <a href="/bn/guides/vori-to-gram/">ভরি, আনা ও রতি থেকে গ্রাম</a> পাতায়)। ওজন অনুযায়ী ২২ ও ২১ ক্যারেটের দাম:</p>
{weight_table()}
<h2>রসিদে কী লেখা থাকবে</h2>
<p>রসিদ পরে বিক্রি, বদল বা করের হিসাবে আপনার প্রমাণ। দেখে নিন এতে আছে:</p>
<ul>
<li>দোকানের নাম ও ঠিকানা, আর তারিখ;</li>
<li>গহনার ক্যারেট (২২, ২১, ১৮ বা সনাতন পদ্ধতি);</li>
<li>ওজন, ভরি-আনা-রতিতে আর গ্রামে;</li>
<li>যে ভরিপ্রতি রেটে হিসাব হয়েছে;</li>
<li>মজুরি টাকায়, আর পাথর থাকলে তার দাম আলাদা করে;</li>
<li>মোট টাকা।</li>
</ul>
<p>বিদেশ থেকে কেনা গহনার রসিদও রেখে দিন। দেশে আনার সময় বছরে একবার ১০০ গ্রাম পর্যন্ত গহনা শুল্কমুক্ত, আর Gold বারে শুল্ক দিতে হয়; বিস্তারিত পড়ুন <a href="/bn/guides/bringing-gold-to-bangladesh/">বিদেশ থেকে কত Gold আনা যায়</a> পাতায়।</p>
<p>জুয়েলারদের Gold ব্যবসার লাইসেন্স লাগে। <a href="{SRC_BUY[3][1]}" rel="noopener" target="_blank">দ্য ফিন্যান্সিয়াল এক্সপ্রেস</a> জানিয়েছে, ২০২৬ সালে NBR জেলা প্রশাসকদের বলেছে নতুন লাইসেন্স দেওয়ার আগে ব্যবসায় শনাক্তকরণ নম্বর (BIN) আছে কিনা দেখতে, যাতে লাইসেন্সধারী জুয়েলাররা ভ্যাট নিবন্ধনের আওতায় আসে।</p>
<h2>পরে বিক্রি বা বদল করলে কত কাটে</h2>
<p>১৯ ডিসেম্বর ২০২৬ এর BAJUS ঘোষণা অনুযায়ী, পুরোনো গহনা বদল করলে {bn_digits(ex_d)}% আর বিক্রি করলে {bn_digits(sale_d)}% কাটা হয়, মজুরি ও পাথরের দাম বাদ দিয়ে Gold এর দামের উপর; আলাদা ভ্যাট কাটা যায় না (<a href="{SRC_BUY[2][1]}" rel="noopener" target="_blank">ঢাকা ট্রিবিউন</a>)। মজুরি ফেরত আসে না, তাই কেনার সময় যত মজুরি দেন, বিক্রিতে তা পুরোটাই খরচ।</p>
<div class="tbl-wrap"><table class="tbl"><caption>১ ভরি ২২ ক্যারেট Gold, {when} এর রেটে, মজুরি ও পাথর বাদে</caption><thead><tr><th scope="col">কী করছেন</th><th scope="col">কাটা হয়</th><th scope="col">আপনি পাবেন (প্রায়)</th></tr></thead><tbody>
<tr><th scope="row">বদল (নতুন গহনা নেওয়া)</th><td>{bn_digits(ex_d)}% = {bn_num(k22 * ex_d / 100)} টাকা</td><td>{bn_num(k22 * (100 - ex_d) / 100)} টাকা</td></tr>
<tr><th scope="row">বিক্রি (নগদ টাকা)</th><td>{bn_digits(sale_d)}% = {bn_num(k22 * sale_d / 100)} টাকা</td><td>{bn_num(k22 * (100 - sale_d) / 100)} টাকা</td></tr>
</tbody></table></div>
<p>BAJUS এর ২০২৩ সালের নির্দেশিকা অনুযায়ী, দোকান পুরোনো গহনা কেনার সময় বিক্রেতার নাম, ঠিকানা, মোবাইল নম্বর ও জাতীয় পরিচয়পত্রের তথ্যসহ রসিদ দেবে, আর আসল মালিক ছাড়া অন্য কারো কাছ থেকে পুরোনো গহনা কেনা নিষেধ (<a href="{SRC_FE_GUIDE[1]}" rel="noopener" target="_blank">দ্য ফিন্যান্সিয়াল এক্সপ্রেস</a>)। তাই বিক্রি করতে গেলে জাতীয় পরিচয়পত্র আর কেনার রসিদ সাথে নিন।</p>
<h2>বিক্রির মুনাফায় কর</h2>
<p>The Daily Star জানিয়েছে, চূড়ান্ত অর্থ আইন ২০২৬ এ Gold ও গহনা বিক্রির মুনাফায় মূলধনী লাভ কর ১৫% প্রস্তাব থেকে কমিয়ে ৫% রাখা হয়েছে। কেনার রসিদই আপনার ক্রয়মূল্যের প্রমাণ। নিজের ক্ষেত্রে কর প্রযোজ্য কিনা, তা কর উপদেষ্টা বা NBR এর কাছে জেনে নিন।</p>
<h2>খাঁটি কিনা যাচাই</h2>
<p>দোকান ইলেকট্রনিক বা XRF যন্ত্রে গহনা পরীক্ষা করে রিডিং দেখাতে পারে কিনা জিজ্ঞেস করুন। গহনার গায়ের ছাপ কাজের, তবে রসিদে লেখা ক্যারেটই পরে আপনার নির্ভরযোগ্য প্রমাণ। সনাতন পদ্ধতির Gold কিনলে দোকান এর বিশুদ্ধতা কত ধরছে, তাও রসিদে লিখিয়ে নিন। কোন ক্যারেটে কতটা খাঁটি Gold থাকে, দেখুন <a href="/bn/guides/gold-karats-explained/">২২, ২১, ১৮ ক্যারেট ও সনাতন Gold</a> পাতায়। বিস্তারিত পড়ুন <a href="/guides/how-to-tell-if-gold-is-real/">How to tell if gold is real</a> (ইংরেজিতে)।</p>
</div><div><h2 style="margin-bottom:12px">সাধারণ প্রশ্ন</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">আরও দেখুন</h2>
<ul>
<li><a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a>: BAJUS রেট প্রতি ভরি ও গ্রামে। বাংলায়।</li>
<li><a href="/bn/my-gold/">আমার Gold ভল্ট</a>: কেনা গহনা ভরি, আনা, রতিতে যোগ করে আজকের দামে মোট মূল্য দেখুন। বাংলায়।</li>
<li><a href="/bn/guides/bringing-gold-to-bangladesh/">বিদেশ থেকে কত Gold আনা যায়</a>: বিদেশে কেনার আগে শুল্কমুক্ত সীমা আর বারের শুল্ক। বাংলায়।</li>
<li><a href="/bn/guides/zakat-on-gold-explained/">Gold এর যাকাত</a>: সাড়ে সাত ভরি নিসাব আর হিসাবের উদাহরণ। বাংলায়।</li>
<li><a href="/bn/guides/bajus-gold-price-history/">BAJUS এর Gold এর দামের ইতিহাস</a>: জুন ২০২৬ থেকে প্রতিটি দাম পরিবর্তন, তারিখ ও উৎসসহ। বাংলায়।</li>
<li><a href="/guides/how-to-buy-gold-in-bangladesh/">How to buy gold in Bangladesh</a>: এই পাতার ইংরেজি সংস্করণ।</li>
</ul>
{sources_html(SRC_BUY)}</div></div></div></section>'''
    title = "বাংলাদেশে Gold কেনার নিয়ম: BAJUS রেট, ভ্যাট ও মজুরি"
    desc = "বাংলাদেশে Gold কেনার নিয়ম: BAJUS রেট ভরি ও গ্রামে, দামের ভেতরে ভরিপ্রতি ২,৫০০ টাকা ভ্যাট, মজুরি, রসিদে কী থাকবে, আর বিক্রি বা বদলে কত কাটে।"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": DOMAIN + "/bn/guides/how-to-buy-gold-in-bangladesh/",
           "inLanguage": "bn", "description": desc, "datePublished": "2026-12-22", "dateModified": "2026-12-22",
           "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"},
           "citation": [u for _, u in SRC_BUY]}
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": "বাংলাদেশে Gold কেনার ধাপ", "inLanguage": "bn",
             "step": [{"@type": "HowToStep", "position": i + 1, "name": a, "text": b} for i, (a, b) in enumerate(steps)]}
    page("/bn/guides/how-to-buy-gold-in-bangladesh/", title, desc, body, schema=[art, howto, faq_ld(faqs, "bn")],
         crumbs=[(None, "Gold কেনার নিয়ম")], nav="guides", og_type="article", priority="0.8", lang="bn",
         alt_of="/guides/how-to-buy-gold-in-bangladesh/")


bdt_page()
home_page()
vault_page()
zakat_page()
baggage_page()
buy_page()

import content_local_ar  # noqa: E402,F401  Arabic pages (A12)
import content_local_ur  # noqa: E402,F401  Urdu pages (A12)
import content_local_hi  # noqa: E402,F401  Hindi pages (A12)
import content_local_bn_history  # noqa: E402,F401  Bangla BAJUS history (A12, 24 Dec)
import content_local_bn_units  # noqa: E402,F401  Bangla vori to gram (A12, 25 Dec)
import content_local_bn_karat  # noqa: E402,F401  Bangla karat guide (A12, 31 Dec)
import content_local_hi_916  # noqa: E402,F401  Hindi 916 guide (A12, 1 Jan 2027)
