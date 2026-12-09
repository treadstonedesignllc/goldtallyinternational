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
<div class="board-foot dark"><div class="stamp" data-stamp>{ref_stamp()}</div></div>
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


SRC_BAJUS = ("বাংলাদেশ জুয়েলার্স সমিতি (BAJUS): Gold এর দাম", "https://www.bajus.org/gold-price")
SRC_BB = ("বণিক বার্তা: BAJUS এর দাম পরিবর্তনের খবর", "https://en.bonikbarta.com/business/Yuq9q56YITtzECF9")


def sources_html(items):
    lis = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{lab}</a></li>' for lab, u in items)
    return f'<h2 id="sources">তথ্যসূত্র</h2><ol class="sources">{lis}</ol>'


# ---------------------------------------------------------------- /bn/gold-price/bdt/
def bdt_page():
    if not BD:
        return
    when = bn_date(BD_DATE)
    g22, g21 = BD["gold"]["22"], BD["gold"]["21"]
    half = g22 * VORI / 2
    mk = half * 0.06
    ana_ring = 2 * 0.729 * g21
    faqs = [
        ("আজ বাংলাদেশে ২২ ক্যারেট Gold এর দাম কত?",
         f"আমাদের কাছে থাকা সর্বশেষ BAJUS রেট অনুযায়ী, {when} থেকে ২২ ক্যারেট Gold এর দাম প্রতি গ্রাম {bn_num(g22)} টাকা, অর্থাৎ প্রতি ভরি প্রায় {bn_num(g22 * VORI)} টাকা, ভ্যাটসহ। BAJUS যেকোনো দিন নতুন দাম ঘোষণা করতে পারে, তাই কেনার আগে bajus.org দেখে নিন।"),
        ("এক ভরিতে কত গ্রাম?",
         "এক ভরি (ভরিকে অনেকে ভোরিও বলেন) ১১.৬৬৪ গ্রাম। এক ভরি ১৬ আনা, এক আনা ৬ রতি। তাই এক আনা ০.৭২৯ গ্রাম আর এক রতি ০.১২১৫ গ্রাম।"),
        ("ঢাকা আর চট্টগ্রামে কি Gold এর দাম আলাদা?",
         "না। BAJUS এর রেট সারা দেশে একই। দোকানভেদে পার্থক্য হয় মজুরিতে, আর পুরোনো Gold কিনে নেওয়ার সময় দোকান কত কেটে রাখে তাতে।"),
        ("BAJUS এর দামে কি ভ্যাট ধরা থাকে?",
         "হ্যাঁ। ১৮ জুন ২০২৬ থেকে BAJUS ভ্যাটসহ দাম ঘোষণা করে। Gold এর ওপর ভ্যাট এখন প্রতি ভরিতে নির্দিষ্ট ২,৫০০ টাকা, শতাংশ হিসাবে নয়। মজুরি আলাদা দিতে হয়।"),
        ("লাইভ বোর্ডের দাম BAJUS এর দামের সাথে মেলে না কেন?",
         "লাইভ বোর্ড বিশ্ববাজারের দামকে টাকায় রূপান্তর করে দেখায়। এতে ভ্যাট, দেশের বাজারে তেজাবি Gold এর বাড়তি দাম বা ব্যবসায়ীর লাভ ধরা নেই। দোকানের দামের জন্য BAJUS রেট দেখুন, বিশ্ববাজারের ওঠানামা বুঝতে বোর্ড দেখুন।"),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>বাংলাদেশে আজকের Gold এর দাম</h1>
<p class="lede">বাংলাদেশ জুয়েলার্স সমিতি (BAJUS) ঘোষিত ২২, ২১, ১৮ ক্যারেট ও সনাতন পদ্ধতির Gold এর দাম, প্রতি ভরি ও প্রতি গ্রামে। সাথে টাকায় বিশ্ববাজারের লাইভ দাম, ভ্যাট আর মজুরির হিসাব।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>BAJUS ঘোষিত দাম: প্রতি ভরি ও প্রতি গ্রাম</h2>
<p>নিচের দাম {when} থেকে কার্যকর, ভ্যাটসহ, মজুরি ছাড়া। প্রতি ভরির দাম হলো প্রতি গ্রামের দাম গুণ ১১.৬৬৪। উৎস: <a href="{BD.get("source_url", SRC_BAJUS[1])}" rel="noopener" target="_blank">বাংলাদেশ জুয়েলার্স সমিতি (BAJUS)</a>।</p>
{bajus_table()}
<p>এটি একটি তারিখসহ রেকর্ড, লাইভ দাম নয়। {when} এর পর BAJUS নতুন দাম ঘোষণা করে থাকতে পারে।</p>
</div><div class="prose">
<h2>ভরি, আনা, রতি: গ্রামে কত</h2>
<div class="tbl-wrap"><table class="tbl"><caption>বাংলাদেশে Gold মাপার একক</caption><thead><tr><th scope="col">একক</th><th scope="col">গ্রামে</th><th scope="col">হিসাব</th></tr></thead><tbody>
<tr><th scope="row">১ ভরি</th><td>১১.৬৬৪ গ্রাম</td><td>১৬ আনা</td></tr>
<tr><th scope="row">১ আনা</th><td>০.৭২৯ গ্রাম</td><td>৬ রতি</td></tr>
<tr><th scope="row">১ রতি</th><td>০.১২১৫ গ্রাম</td><td>ভরির ৯৬ ভাগের ১ ভাগ</td></tr>
<tr><th scope="row">১ তোলা</th><td>১১.৬৬৩৮ গ্রাম</td><td>ভরির প্রায় সমান</td></tr>
</tbody></table></div>
<p>প্রতি ভরির দাম থেকে প্রতি গ্রামের দাম পেতে ১১.৬৬৪ দিয়ে ভাগ করুন। প্রতি গ্রাম থেকে প্রতি ভরি পেতে ১১.৬৬৪ দিয়ে গুণ করুন।</p>
</div></div></section>
<section class="band band-cream2"><div class="wrap" style="display:grid;gap:20px">
<div class="sec-head"><div><h2>টাকায় বিশ্ববাজারের লাইভ দাম</h2><p>আন্তর্জাতিক স্পট দাম টাকায় রূপান্তর করা, ভ্যাট ও মজুরির আগে। এটি দোকানের দাম নয়।</p></div></div>
{board_bn()}{chart_bn()}</div></section>
<section class="band"><div class="wrap two"><div class="prose">
<h2>BAJUS কীভাবে দাম ঠিক করে</h2>
<p>বাংলাদেশে দোকানে Gold এর দাম ঠিক করে বাংলাদেশ জুয়েলার্স সমিতি (BAJUS)। সারা দেশে একটাই রেট চলে, তাই ঢাকা, চট্টগ্রাম বা অন্য যেকোনো শহরের দোকান প্রতিটি ধরনের জন্য একই দাম থেকে হিসাব শুরু করে। BAJUS চার ধরনের Gold এর দাম প্রতি ভরিতে ঘোষণা করে: ২২ ক্যারেট, ২১ ক্যারেট, ১৮ ক্যারেট আর সনাতন পদ্ধতি।</p>
<p>দেশের বাজারে খাঁটি Gold, যাকে ব্যবসায়ীরা তেজাবি Gold বলেন, তার দাম আর বিশ্ববাজার দেখে BAJUS রেট পর্যালোচনা করে। এক সপ্তাহে একাধিকবারও দাম বদলাতে পারে। নতুন দাম সাধারণত ঘোষণার দিন সকাল ১০টা থেকে কার্যকর হয়, আর <a href="{SRC_BB[1]}" rel="noopener" target="_blank">বণিক বার্তার</a> মতো জাতীয় পত্রিকা প্রতিটি পরিবর্তনের খবর দেয়। সরকারি তালিকা পাবেন <a href="{SRC_BAJUS[1]}" rel="noopener" target="_blank">BAJUS এর ওয়েবসাইটে</a>।</p>
<h2>ভ্যাট আর মজুরি</h2>
<p>১৮ জুন ২০২৬ থেকে BAJUS ভ্যাটসহ Gold এর দাম ঘোষণা করছে। Gold এর ওপর ভ্যাট এখন শতাংশ হিসাবে নয়, প্রতি ভরিতে নির্দিষ্ট ২,৫০০ টাকা, আর জুয়েলাররা Gold এর ওপর আলাদা করে ভ্যাট যোগ করতে পারেন না। মজুরি এর ওপরে যোগ হয় এবং নকশাভেদে আলাদা। বাজেটে ভ্যাটের নিয়ম বদলাতে পারে, তাই জাতীয় রাজস্ব বোর্ডের (NBR) কাছ থেকে বর্তমান নিয়ম নিশ্চিত হয়ে নিন।</p>
<h2>উদাহরণ: আধা ভরির ২২ ক্যারেট আংটি</h2>
<p>আধা ভরি (৮ আনা) মানে ৫.৮৩২ গ্রাম। ২২ ক্যারেটের রেট প্রতি গ্রাম {bn_num(g22)} টাকা ধরলে Gold এর দাম ৫.৮৩২ × {bn_num(g22)} = {bn_num(half)} টাকা, ভ্যাটসহ। উদাহরণ হিসেবে ৬% মজুরি ধরলে তা {bn_num(mk)} টাকা, মোট বিল {bn_num(half + mk)} টাকা। মজুরি দোকান আর নকশাভেদে আলাদা, তাই দোকানে মজুরি টাকার অঙ্কে জেনে নিন।</p>
<p>আরেকটি উদাহরণ: ২ আনা (১.৪৫৮ গ্রাম) ওজনের ২১ ক্যারেটের নাকফুল বা আংটিতে, প্রতি গ্রাম {bn_num(g21)} টাকা ধরে, Gold এর দাম {bn_num(ana_ring)} টাকা, মজুরি আলাদা।</p>
<div class="callout"><p class="mb0"><b>উদাহরণের দাম:</b> এই হিসাবগুলো {when} থেকে কার্যকর BAJUS রেট দিয়ে করা, শুধু বোঝানোর জন্য। আজকের দামে হিসাব করতে <a href="/tools/jewellery-price-calculator/">গহনার দাম ক্যালকুলেটর</a> (ইংরেজিতে) ব্যবহার করুন।</p></div>
</div><div><h2 style="margin-bottom:12px">সাধারণ প্রশ্ন</h2>{faq_html(faqs)}</div></div></section>
<section class="band band-cream2"><div class="wrap prose">
<h2>আরও পড়ুন</h2>
<ul>
<li><a href="/my-gold/">আমার Gold ভল্ট</a>: ভরি, আনা, রতিতে প্রতিটি গহনা যোগ করুন, BAJUS রেটে মোট মূল্য দেখুন। বাংলায় ব্যবহার করা যায়।</li>
<li><a href="/gold-price/bdt/">Gold price in Bangladesh</a>: এই পাতার ইংরেজি সংস্করণ।</li>
<li><a href="/guides/gold-rate-in-dhaka-today/">Gold rate in Dhaka</a> ও <a href="/guides/gold-rate-in-chattogram-today/">Gold rate in Chattogram</a>: শহরের বাজার ও দোকানের তথ্য (ইংরেজিতে)।</li>
<li><a href="/guides/how-to-buy-gold-in-bangladesh/">How to buy gold in Bangladesh</a>: কেনার আগে কী দেখবেন (ইংরেজিতে)।</li>
<li><a href="/tools/zakat-on-gold-calculator/">যাকাত ক্যালকুলেটর</a>: Gold এর যাকাত হিসাব (ইংরেজিতে)।</li>
</ul>
{sources_html([SRC_BAJUS, SRC_BB])}
<p class="small muted">Gold Tally International কখনো দামের পূর্বাভাস দেয় না এবং কাউকে কিনতে বা বেচতে বলে না। এখানকার সংখ্যা শুধু তথ্যের জন্য।</p>
</div></section>'''
    title = "বাংলাদেশে আজকের Gold এর দাম: প্রতি ভরি ও গ্রাম"
    desc = "BAJUS ঘোষিত ২২, ২১, ১৮ ক্যারেট ও সনাতন Gold এর দাম প্রতি ভরি ও গ্রামে, ভ্যাট ও মজুরির হিসাব, ভরি থেকে গ্রাম, আর টাকায় বিশ্ববাজারের লাইভ দাম।"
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
        ("/my-gold/", "আমার Gold ভল্ট", "প্রতিটি গহনা ভরি, আনা বা গ্রামে যোগ করুন, আজকের দামে মোট মূল্য দেখুন। বাংলায় ব্যবহার করা যায়।"),
        ("/gold-market-signal/", "Gold Market Signal", "দিনে চারবার Gold বাজারের অবস্থা: সুদের হার, ডলার, কেন্দ্রীয় ব্যাংক ও খবর। ইংরেজিতে।"),
        ("/tools/jewellery-price-calculator/", "গহনার দাম ক্যালকুলেটর", "Gold এর দাম, মজুরি আর ভ্যাট মিলিয়ে আসল বিল। ইংরেজিতে।"),
        ("/tools/zakat-on-gold-calculator/", "যাকাত ক্যালকুলেটর", "Gold বা রুপার নিসাব ধরে ২.৫% যাকাত, প্রতিটি ধাপ দেখানো। ইংরেজিতে।"),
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


bdt_page()
home_page()
