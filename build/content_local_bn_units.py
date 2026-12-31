"""/bn/guides/vori-to-gram/ (A12, 25 Dec 2026): Bangla twin of /guides/vori-to-gram/.

Same facts and sources as the English guide (A03, 19 Dec): 1 vori (bhori) = 11.664 g = 16 ana = 96 rati
(bdnews24, Jugantor), tola = 180 grains of 64.79891 mg (NIST Handbook 44), NZF's 11.66 g and 87.48 g nisab.
The price example reads the latest row of src/static/data/bajus-history.json, labelled with its date,
so it never goes stale silently. Owner's rule: "Gold" stays in English.
"""
import json, os, datetime
from html import escape
from registry import page, DOMAIN, ORG_REF
from locales import bn_num, bn_digits
from content_local import BN_MONTHS, faq_html, faq_ld, sources_html

HERE = os.path.dirname(__file__)
V = 11.664                # grams in 1 vori (bhori)
ANA = V / 16              # 0.729 g
RATI = V / 96             # 0.1215 g
TOLA = 11.6638038         # 180 grains of 64.79891 mg


def g(x, dp=3):
    """Decimal in Bangla digits, trailing zeros dropped: 0.7290 -> ০.৭২৯."""
    s = f"{x:,.{dp}f}".rstrip("0").rstrip(".")
    return bn_digits(s)


def _day(iso):
    d = datetime.date.fromisoformat(iso[:10])
    return f"{bn_digits(d.day)} {BN_MONTHS[d.month - 1]} {bn_digits(d.year)}"


def _latest():
    try:
        rows = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))["rows"]
        return rows[-1]
    except Exception:
        return None


SRC = [
    ("bdnews24, ২২ অক্টোবর ২০২৬: বাংলাদেশে Gold এর দাম কীভাবে ঠিক হয় (১ ভরি = ১১.৬৬৪ গ্রাম = ১৬ আনা = ৯৬ রতি)", "https://bdnews24.com/business/z0ac0ea9n4"),
    ("যুগান্তর, ১৭ ডিসেম্বর ২০২৬: আজকের Gold এর দাম (এক ভরি ১১.৬৬৪ গ্রাম; BAJUS রেট)", "https://www.jugantor.com/economics/1200118"),
    ("NIST Handbook 44 (2026), Appendix C: এককের সাধারণ টেবিল (১ গ্রেইন = ৬৪.৭৯৮৯১ মিলিগ্রাম)", "https://www.nist.gov/document/2026-nist-handbook-44-appendix-c"),
    ("National Zakat Foundation: ভরি, তোলা ও ভোরি থেকে গ্রাম (১১.৬৬ গ্রাম; নিসাব ৮৭.৪৮ গ্রাম = ৭.৫ ভরি)", "https://nzf.org.uk/knowledge/how-do-you-convert-your-gold-from-bhoris-tolas-and-voris-into-grams/"),
]


def vori_page():
    last = _latest()
    tbl = lambda head, rows, cap: ('<div class="tbl-wrap"><table class="tbl"><caption>' + cap + '</caption><thead><tr>'  # noqa: E731
                                   + "".join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead><tbody>'
                                   + "".join('<tr><th scope="row">' + r[0] + "</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
                                   + "</tbody></table></div>")

    units = tbl(["একক", "সমান", "গ্রামে"], [
        ["১ ভরি", "১৬ আনা = ৯৬ রতি", g(V) + " গ্রাম"],
        ["১ আনা", "৬ রতি", g(ANA, 4) + " গ্রাম"],
        ["১ রতি", "আনার ৬ ভাগের ১ ভাগ", g(RATI, 4) + " গ্রাম"],
        ["১ গ্রাম", f"{g(1 / V, 4)} ভরি = {g(16 / V, 3)} আনা = {g(96 / V, 2)} রতি", "১ গ্রাম"],
    ], "ভরি, আনা ও রতি গ্রামে")

    weights = [("১ রতি", RATI), ("১ আনা", ANA), ("২ আনা", 2 * ANA), ("৪ আনা (সিকি ভরি)", 4 * ANA), ("৮ আনা (আধা ভরি)", 8 * ANA),
               ("১২ আনা", 12 * ANA), ("১ ভরি", V), ("২ ভরি", 2 * V), ("৫ ভরি", 5 * V), ("৭.৫ ভরি", 7.5 * V), ("১০ ভরি", 10 * V)]
    pure = tbl(["ওজন", "গ্রাম", "২২ ক্যারেটে খাঁটি Gold", "২১ ক্যারেটে খাঁটি Gold", "১৮ ক্যারেটে খাঁটি Gold"],
               [[bn_digits(n), g(w) + " গ্রাম", g(w * 22 / 24) + " গ্রাম", g(w * 21 / 24) + " গ্রাম", g(w * 18 / 24) + " গ্রাম"] for n, w in weights],
               "ভরি, আনা ও রতি থেকে গ্রাম আর খাঁটি Gold")

    grams = [1, 2, 5, 8, 10, 20, 25, 50, 100]

    def split(x):
        n = x / V
        v = int(n)
        a_f = (n - v) * 16
        a = int(a_f)
        r = (a_f - a) * 6
        return v, a, r

    def vor(x):
        v, a, r = split(x)
        parts = ([f"{bn_digits(v)} ভরি"] if v else []) + ([f"{bn_digits(a)} আনা"] if a else []) + [f"{g(r, 1)} রতি"]
        return " ".join(parts)

    back = tbl(["গ্রাম", "ভরিতে", "ভরি, আনা, রতিতে"], [[f"{bn_digits(x)} গ্রাম", g(x / V, 4) + " ভরি", vor(x)] for x in grams],
               "গ্রাম থেকে ভরি, আনা ও রতি")

    # worked examples
    n25 = 25 / V
    v25, a25, r25 = split(25)
    a25_f = (n25 - v25) * 16
    ex2 = 1 * V + 4 * ANA + 2 * RATI     # 1 vori 4 ana 2 rati

    cmp = tbl(["", "তোলা", "ভরি"], [
        ["গ্রামে", g(TOLA, 4), g(V)],
        ["কোথায় চলে", "ভারত, পাকিস্তান, নেপাল, উপসাগরীয় দেশ", "বাংলাদেশ"],
        ["ছোট একক", "মাশা ও রত্তি", "১৬ আনা, ৯৬ রতি"],
        ["ভিত্তি", "১৮০ গ্রেইন", "তোলাকে তিন দশমিকে গোল করা ১১.৬৬৪ গ্রাম"],
    ], "তোলা আর ভরির তুলনা")

    if last:
        p = last["k22"]
        when = _day(last["effective"])
        price = (f'<p class="callout"><strong>উদাহরণ, আজকের দাম নয়:</strong> {when} থেকে কার্যকর BAJUS রেটে ২২ ক্যারেট Gold এর দাম প্রতি ভরি {bn_num(p)} টাকা, ভ্যাটসহ। '
                 f'এই হিসাবে প্রতি গ্রাম {bn_num(p / V)} টাকা, প্রতি আনা {bn_num(p / 16)} টাকা আর প্রতি রতি {bn_num(p / 96)} টাকা। '
                 f'উৎস: <a href="{escape(last["sources"][0]["url"])}" rel="noopener" target="_blank">{escape(last["sources"][0]["publisher"])}</a>। '
                 f'সর্বশেষ রেট দেখুন <a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a> পাতায়, আর আগের সব রেট <a href="/bn/guides/bajus-gold-price-history/">BAJUS দামের ইতিহাস</a> পাতায়।</p>')
    else:
        price = '<p>সর্বশেষ রেট দেখুন <a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a> পাতায়।</p>'

    faqs = [
        ("১ ভরি Gold কত গ্রাম?", "১ ভরি Gold ১১.৬৬৪ গ্রাম। বাংলাদেশ জুয়েলার্স সমিতি (BAJUS) এই ওজন ধরেই প্রতি ভরির দাম ঘোষণা করে।"),
        ("১ আনা Gold কত গ্রাম?", "১ আনা হলো ভরির ১৬ ভাগের ১ ভাগ: ১১.৬৬৪ ÷ ১৬ = ০.৭২৯ গ্রাম।"),
        ("১ রতি Gold কত গ্রাম?", "এক ভরিতে ৯৬ রতি, তাই ১ রতি = ১১.৬৬৪ ÷ ৯৬ = প্রায় ০.১২১৫ গ্রাম। এক আনায় ৬ রতি।"),
        ("১ গ্রাম Gold কত আনা?", f"১ গ্রাম = {g(16 / V, 3)} আনা, অর্থাৎ ১ আনা আর প্রায় {g((16 / V - 1) * 6, 1)} রতি। ভরির হিসাবে ১ গ্রাম = {g(1 / V, 4)} ভরি।"),
        ("ভরি আর তোলা কি একই?", "প্রায় একই। ১ তোলা = ১১.৬৬৩৮ গ্রাম (১৮০ গ্রেইন), আর ১ ভরি = ১১.৬৬৪ গ্রাম, অর্থাৎ তোলাকে তিন দশমিকে গোল করা। পার্থক্য ভরিতে মাত্র ০.০০০২ গ্রাম।"),
        ("কত ভরি Gold থাকলে যাকাত দিতে হয়?", "যুক্তরাজ্যের National Zakat Foundation নিসাব ধরে ৮৭.৪৮ গ্রাম, যা ৭.৫ ভরি। যারা ৮৫ গ্রাম ধরেন, তাদের হিসাবে তা প্রায় ৭.২৯ ভরি। আলেমদের মতভেদ আছে, তাই আপনার আস্থার আলেমের কাছে নিশ্চিত হয়ে নিন।"),
    ]

    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>১ ভরি Gold কত গ্রাম? ভরি, আনা ও রতির হিসাব</h1>
<p class="lede"><b>১ ভরি Gold ১১.৬৬৪ গ্রাম। এক ভরি ১৬ আনা, আর এক আনা ৬ রতি, তাই ১ আনা ০.৭২৯ গ্রাম আর ১ রতি প্রায় ০.১২১৫ গ্রাম।</b> বাংলাদেশ জুয়েলার্স সমিতি (BAJUS) এই ওজনেই প্রতি ভরির দাম ঘোষণা করে, আর পত্রিকাও একই ওজন লেখে, যেমন যুগান্তর (১৭ ডিসেম্বর ২০২৬) আর bdnews24 (২২ অক্টোবর ২০২৬), যেখানে ১৬ আনা ও ৯৬ রতির ভাগও দেওয়া আছে।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap prose">
{units}
<h2>ভরি থেকে গ্রাম, গ্রাম থেকে ভরি: কীভাবে হিসাব করবেন</h2>
<p>ভরিকে গ্রাম করতে ১১.৬৬৪ দিয়ে গুণ করুন। আনাকে গ্রাম করতে ০.৭২৯ দিয়ে, আর রতিকে গ্রাম করতে ০.১২১৫ দিয়ে গুণ করুন। উল্টো দিকে, গ্রামকে ১১.৬৬৪ দিয়ে ভাগ করলে ভরি পাবেন; ভাগশেষকে ১৬ দিয়ে গুণ করলে আনা, আর তার ভাগশেষকে ৬ দিয়ে গুণ করলে রতি।</p>
<p><b>উদাহরণ ১:</b> রসিদে লেখা "১ ভরি ৪ আনা ২ রতি"। গ্রামে: ১১.৬৬৪ + (৪ × ০.৭২৯) + (২ × ০.১২১৫) = {g(ex2)} গ্রাম।</p>
<p><b>উদাহরণ ২:</b> ২৫ গ্রামের একটি হার হলো {g(n25, 4)} ভরি। এর মধ্যে পুরো ভরি {bn_digits(v25)}টি, বাকি {g(n25 - v25, 4)} ভরি। বাকিটুকু × ১৬ = {g(a25_f, 2)} আনা, অর্থাৎ {bn_digits(a25)} আনা; শেষের {g(a25_f - a25, 2)} আনা × ৬ = {g(r25, 1)} রতি। বাংলাদেশের রসিদে এটি লেখা হবে {bn_digits(v25)} ভরি {bn_digits(a25)} আনা প্রায় {bn_digits(round(r25))} রতি।</p>
<h2>গ্রাম থেকে ভরি, আনা, রতি: তৈরি টেবিল</h2>
<p>দোকানের ডিজিটাল পাল্লা সাধারণত গ্রামে ওজন দেখায়। নিচের টেবিলে সাধারণ কিছু ওজন ভরি, আনা আর রতিতে দেওয়া হলো (রতি এক দশমিকে গোল করা)।</p>
{back}
<h2>ভরি, আনা, রতি থেকে গ্রাম, ক্যারেট অনুযায়ী খাঁটি Gold সহ</h2>
<p>রসিদের ওজন পুরো গহনার ওজন। এর মধ্যে খাঁটি Gold কতটুকু, তা ক্যারেটের ওপর নির্ভর করে: ২২ ক্যারেট মানে ২৪ ভাগের ২২ ভাগ, ২১ ক্যারেট ২১ ভাগ, ১৮ ক্যারেট ১৮ ভাগ। BAJUS সনাতন পদ্ধতির Gold এর দামও দেয়, কিন্তু তার বিশুদ্ধতা ক্যারেটে বলে না, তাই টেবিলে সেটি রাখা হয়নি। ক্যারেট আর সনাতন পদ্ধতির পুরো ব্যাখ্যা আছে <a href="/bn/guides/gold-karats-explained/">কোন ক্যারেট কতটা খাঁটি</a> পাতায়।</p>
{pure}
<p>নিজের গহনার আজকের মূল্য জানতে <a href="/bn/my-gold/">আমার Gold ভল্টে</a> ভরি, আনা, রতি আর ক্যারেট দিয়ে গহনাটি যোগ করুন; ভল্ট সর্বশেষ BAJUS রেটে হিসাব করে।</p>
<h2>ভরি আর তোলা কি একই?</h2>
<p>প্রায় একই। তোলার সংজ্ঞা ১৮০ গ্রেইন, আর যুক্তরাষ্ট্রের National Institute of Standards and Technology (NIST) এর Handbook 44 অনুযায়ী ১ গ্রেইন ঠিক ৬৪.৭৯৮৯১ মিলিগ্রাম, তাই ১ তোলা ১১.৬৬৩৮ গ্রাম। ভরি হলো সেই ওজনকে তিন দশমিকে গোল করা ১১.৬৬৪ গ্রাম। পার্থক্য ভরিতে ০.০০০২ গ্রাম, প্রায় ০.০০২%, এক ভরিতে এক মিলিগ্রামেরও কম। আসল পার্থক্য ভাগে: বাংলাদেশে ভরি ১৬ আনা ও ৯৬ রতিতে ভাগ হয়, আর ভারত ও পাকিস্তানে তোলা ভাগ হয় মাশা ও রত্তিতে।</p>
{cmp}
<p>কিছু যাকাত সংস্থা আরও গোল করে। যুক্তরাজ্যের National Zakat Foundation এক ভরি বা তোলাকে ১১.৬৬ গ্রাম ধরে। এক ভরিতে ১১.৬৬৪ গ্রাম থেকে পার্থক্য ৪ মিলিগ্রাম, কিন্তু ১০ ভরিতে তা ০.০৪ গ্রাম, তাই বাংলাদেশি রসিদ মেলাতে ১১.৬৬৪ গ্রামই ব্যবহার করুন।</p>
<h2>প্রতি ভরির দাম থেকে প্রতি আনা ও প্রতি গ্রামের দাম</h2>
<p>BAJUS দাম ঘোষণা করে প্রতি ভরিতে, আর পত্রিকা তার সাথে প্রতি গ্রামের দামও লেখে। প্রতি ভরির দামকে ১১.৬৬৪ দিয়ে ভাগ করলে প্রতি গ্রাম, ১৬ দিয়ে ভাগ করলে প্রতি আনা, আর ৯৬ দিয়ে ভাগ করলে প্রতি রতির দাম পাবেন।</p>
{price}
<p>BAJUS এর দামে ভ্যাট ধরা থাকে, মজুরি আলাদা। পুরোনো গহনা বিক্রি বা বদলে দোকান কত কাটে, তা পড়ুন <a href="/bn/guides/how-to-buy-gold-in-bangladesh/">বাংলাদেশে Gold কেনার নিয়ম</a> পাতায়।</p>
<h2>কত ভরি Gold থাকলে যাকাত দিতে হয়?</h2>
<p>National Zakat Foundation Gold এর নিসাব ধরে ৮৭.৪৮ গ্রাম, যা তারা ৭.৫ ভরি হিসেবে দেয়। যারা ৮৫ গ্রাম নিসাব ধরেন, তাদের হিসাবে তা প্রায় ৭.২৯ ভরি (৮৫ ÷ ১১.৬৬৪)। নিসাব আর ব্যবহারের গহনায় যাকাত নিয়ে মাযহাবভেদে মত আলাদা, তাই আপনার আস্থার আলেমের কাছে নিশ্চিত হয়ে নিন। পুরো হিসাব উদাহরণসহ আছে <a href="/bn/guides/zakat-on-gold-explained/">Gold এর যাকাত</a> পাতায়।</p>
<p class="small muted">Gold Tally International কখনো দামের পূর্বাভাস দেয় না এবং কাউকে কিনতে বা বেচতে বলে না। এখানকার সংখ্যা শুধু তথ্যের জন্য।</p>
</div></section>
<section class="band band-cream2"><div class="wrap two"><div><h2 style="margin-bottom:12px">সাধারণ প্রশ্ন</h2>{faq_html(faqs)}</div>
<div class="prose"><h2 style="margin-bottom:12px">আরও দেখুন</h2>
<ul>
<li><a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a>: BAJUS এর সর্বশেষ রেট প্রতি ভরি, আনা ও গ্রামে। বাংলায়।</li>
<li><a href="/bn/my-gold/">আমার Gold ভল্ট</a>: ভরি, আনা, রতিতে প্রতিটি গহনা যোগ করুন, মোট মূল্য দেখুন। বাংলায়।</li>
<li><a href="/bn/guides/zakat-on-gold-explained/">Gold এর যাকাত</a>: সাড়ে সাত ভরি নিসাব আর হিসাবের উদাহরণ। বাংলায়।</li>
<li><a href="/tools/gold-unit-converter/">Gold unit converter</a>: গ্রাম, তোলা, ট্রয় আউন্স আর ভরি এক ধাপে (ইংরেজিতে)।</li>
<li><a href="/guides/tola-to-grams/">Tola to grams</a>: তোলা, মাশা আর রত্তির হিসাব (ইংরেজিতে)।</li>
<li><a href="/guides/vori-to-gram/">1 vori gold in gram</a>: এই পাতার ইংরেজি সংস্করণ।</li>
</ul>
{sources_html(SRC)}</div></div></section>'''
    title = "১ ভরি Gold কত গ্রাম? ভরি, আনা ও রতির হিসাব টেবিল"
    desc = "১ ভরি Gold ১১.৬৬৪ গ্রাম, ১ আনা ০.৭২৯ গ্রাম, ১ রতি ০.১২১৫ গ্রাম। ভরি থেকে গ্রাম, গ্রাম থেকে ভরি-আনা-রতির টেবিল, ২২, ২১ ও ১৮ ক্যারেটে খাঁটি Gold সহ।"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": DOMAIN + "/bn/guides/vori-to-gram/",
           "inLanguage": "bn", "description": desc, "datePublished": "2026-12-25", "dateModified": "2026-12-25",
           "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}, "citation": [u for _, u in SRC]}
    page("/bn/guides/vori-to-gram/", title, desc, body, schema=[art, faq_ld(faqs, "bn")],
         crumbs=[("/bn/gold-price/bdt/", "আজকের Gold এর দাম"), (None, "ভরি থেকে গ্রাম")], nav="guides", og_type="article",
         priority="0.8", lang="bn", alt_of="/guides/vori-to-gram/")


vori_page()
