"""/bn/guides/gold-karats-explained/ (A12, 31 Dec 2026): Bangla karat guide for Bangladesh, language twin of
/guides/gold-karats-explained/ (hreflang), written for BAJUS grades rather than translated.

Facts and sources, all opened 31 Dec 2026 through the web fetch agent:
- Purity by 24 parts, 22K 91.67%, 21K 87.5%, 18K 75%, 24K about 99.9%: Ittefaq and Jugantor, both 1 Dec 2026.
- Fineness numbers 916, 875, 750: UNB via Daily Ittefaq English, 3 Nov 2025.
- Gold Policy 2018 Article 10 names BSTI as the quality verification and certification body; BSTI lacked the
  capacity, recognised institutions may test; compulsory mark pending an SRO: TBS, 8 Dec 2020 (dated as such).
- No source we opened states the purity of BAJUS "sanaton" (traditional) gold, so the page says so and gives only
  our own labelled arithmetic. Rates come from local-rates.json (A04) and bajus-history.json via _vori_rates().
Owner's rule: "Gold" stays in English.
"""
from registry import page, DOMAIN, ORG_REF
from locales import bn_num, bn_digits
from content_local import BD, BD_DATE, VORI, bn_date, faq_html, faq_ld, sources_html, _vori_rates, SRC_BAJUS, SRC_DT_DED

PATH = "/bn/guides/gold-karats-explained/"
SRC = [
    ("দৈনিক ইত্তেফাক, ১ ডিসেম্বর ২০২৬: ২৪, ২২, ২১ নাকি ১৮ ক্যারেট, কোন স্বর্ণ কতটা খাঁটি", "https://www.ittefaq.com.bd/823965/https:/favicon.ico"),
    ("যুগান্তর, ১ ডিসেম্বর ২০২৬: কত ক্যারেটের স্বর্ণ বেশি খাঁটি", "https://www.jugantor.com/economics/1192761"),
    ("UNB / Daily Ittefaq (ইংরেজি), ৩ নভেম্বর ২০২৫: What does gold carat mean (৯১৬, ৮৭৫, ৭৫০)", "https://en.ittefaq.com.bd/14069/what-does-gold-carat-mean-decoding-gold-purity"),
    ("দ্য বিজনেস স্ট্যান্ডার্ড, ৮ ডিসেম্বর ২০২০: Imported gold to require BSTI certification", "https://www.tbsnews.net/economy/trade/imported-gold-require-bsti-certificate-169123"),
    SRC_BAJUS,
    SRC_DT_DED,
]

KARATS = [("22", 22, "২২ ক্যারেট", "৯১.৬৭%", "৯১৬"), ("21", 21, "২১ ক্যারেট", "৮৭.৫%", "৮৭৫"), ("18", 18, "১৮ ক্যারেট", "৭৫%", "৭৫০")]


def _d(x, dp=2):
    return bn_digits(f"{x:.{dp}f}".rstrip("0").rstrip("."))


def karat_page():
    if not BD:
        return
    v = _vori_rates()
    if not {"22", "21", "18"} <= set(v):
        return
    when = bn_date(BD_DATE)
    trad_g = BD["gold"].get("trad")

    purity = "".join(
        f'<tr><th scope="row">{lab}</th><td>২৪ ভাগের {bn_digits(k)} ভাগ</td><td>{pct}</td><td>{fin}</td><td>{_d(VORI * k / 24, 3)} গ্রাম</td></tr>'
        for _, k, lab, pct, fin in KARATS)
    purity = ('<tr><th scope="row">২৪ ক্যারেট</th><td>২৪ ভাগের ২৪ ভাগ</td><td>প্রায় ৯৯.৯%</td><td>৯৯৯</td><td>প্রায় ১১.৬৫২ গ্রাম</td></tr>' + purity
              + '<tr><th scope="row">সনাতন পদ্ধতি</th><td colspan="3">BAJUS দাম দেয়, বিশুদ্ধতা বলে না</td><td>দোকানের লিখিত হিসাব দেখুন</td></tr>')

    fine = {key: v[key] / VORI / (k / 24) for key, k, *_ in KARATS}
    cost = "".join(
        f'<tr><th scope="row">{lab}</th><td>{bn_num(v[key])} টাকা</td><td>{bn_num(v[key] / VORI)} টাকা</td><td>{bn_num(fine[key])} টাকা</td></tr>'
        for key, k, lab, *_ in KARATS)
    lo, hi = min(fine.values()), max(fine.values())
    spread = (hi - lo) / lo * 100
    ref22 = fine["22"]
    trad_line = ""
    if trad_g:
        tv = trad_g * VORI
        implied = trad_g / ref22 * 100
        trad_line = (f"<p>সনাতন পদ্ধতির রেট {when} থেকে প্রতি গ্রাম {bn_num(trad_g)} টাকা (ভরিতে প্রায় {bn_num(tv)} টাকা)। "
                     f"২২ ক্যারেটের মতো একই হারে খাঁটি Gold এর দাম ধরলে এই রেট প্রায় {_d(implied, 1)}% খাঁটি Gold এর দামের সমান। "
                     "এটি শুধু আমাদের ভাগ করে পাওয়া হিসাব, BAJUS এর ঘোষিত বিশুদ্ধতা নয়। আমরা যে সূত্রগুলো পড়েছি, তার কোনোটিতে সনাতন পদ্ধতির Gold এর বিশুদ্ধতা লেখা নেই, "
                     "আর গহনাভেদে তা আলাদা হতে পারে। তাই সনাতন পদ্ধতির গহনা কেনা বা বেচার সময় দোকান কত বিশুদ্ধতা ধরছে, তা রসিদে লিখিয়ে নিন।</p>")

    ex = 2 * VORI  # 2 vori example
    ex_rows = "".join(
        f'<tr><th scope="row">{lab}</th><td>{_d(ex * k / 24, 2)} গ্রাম</td><td>{bn_num(v[key] * 2)} টাকা</td></tr>'
        for key, k, lab, *_ in KARATS)
    ded = (BD.get("deductions") or {}).get("cash_pct", 15)

    faqs = [
        ("২২ ক্যারেট Gold কতটা খাঁটি?",
         "২২ ক্যারেট মানে ২৪ ভাগের ২২ ভাগ খাঁটি Gold, অর্থাৎ ৯১.৬৭%। বাকি ২ ভাগ তামা, রুপা বা অন্য ধাতু, যা গহনাকে শক্ত করে। এর বিশুদ্ধতার সংখ্যা ৯১৬, তাই একে ৯১৬ Gold-ও বলা হয়।"),
        ("২১ ক্যারেট আর ২২ ক্যারেটের পার্থক্য কী?",
         "২১ ক্যারেটে খাঁটি Gold ৮৭.৫%, ২২ ক্যারেটে ৯১.৬৭%। একই ওজনের গহনায় ২১ ক্যারেটে খাঁটি Gold প্রায় ৪.৫% কম, তাই BAJUS রেটও কম। ২১ ক্যারেটে অন্য ধাতু বেশি থাকায় তা একটু শক্ত।"),
        ("১৮ ক্যারেট Gold কি আসল Gold?",
         "হ্যাঁ। ১৮ ক্যারেটে ২৪ ভাগের ১৮ ভাগ, অর্থাৎ ৭৫% খাঁটি Gold থাকে, বিশুদ্ধতার সংখ্যা ৭৫০। পাথর বসানো আর সূক্ষ্ম নকশার গহনায় এটি বেশি ব্যবহার হয়, কারণ এটি শক্ত।"),
        ("সনাতন পদ্ধতির Gold কত ক্যারেট?",
         "BAJUS সনাতন পদ্ধতির Gold এর আলাদা দাম ঘোষণা করে, কিন্তু তার বিশুদ্ধতা ক্যারেটে বলে না, আর আমরা যে সূত্র পড়েছি তাতেও নির্দিষ্ট সংখ্যা নেই। দাম ১৮ ক্যারেটের চেয়ে কম। দোকান কত বিশুদ্ধতা ধরছে, তা রসিদে লিখিয়ে নিন।"),
        ("কোন ক্যারেটে টাকার বিনিময়ে বেশি Gold পাওয়া যায়?",
         f"{when} এর BAJUS রেটে প্রতি গ্রাম খাঁটি Gold এর দাম ২২, ২১ আর ১৮ ক্যারেটে প্রায় একই (পার্থক্য {_d(spread, 1)}% এর মধ্যে)। তাই ক্যারেট বেছে নেওয়ার আসল পার্থক্য মজুরি, টেকসই ভাব আর রঙে। এটি তথ্য, কেনার পরামর্শ নয়।"),
        ("বাংলাদেশে কি হলমার্ক বাধ্যতামূলক?",
         "দ্য বিজনেস স্ট্যান্ডার্ড ২০২০ সালে জানিয়েছিল, স্বর্ণ নীতিমালা ২০১৮ অনুযায়ী Gold এর মান যাচাই ও সনদের দায়িত্ব BSTI এর, আর বাধ্যতামূলক সনদ চালু হবে প্রজ্ঞাপন (SRO) জারির পর। বর্তমান অবস্থা BSTI এর কাছে জেনে নিন, আর গহনার ক্যারেট রসিদে লিখিয়ে নিন।"),
    ]

    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>২২, ২১, ১৮ ক্যারেট ও সনাতন Gold: কোনটি কতটা খাঁটি</h1>
<p class="lede"><b>ক্যারেট মানে ২৪ ভাগের কত ভাগ খাঁটি Gold: ২২ ক্যারেট ৯১.৬৭%, ২১ ক্যারেট ৮৭.৫%, ১৮ ক্যারেট ৭৫%।</b> বাংলাদেশে বাংলাদেশ জুয়েলার্স সমিতি (বাজুস, BAJUS) এই তিন ক্যারেট আর সনাতন পদ্ধতির Gold এর আলাদা দাম ঘোষণা করে। নিচে প্রতিটির বিশুদ্ধতা, এক ভরিতে কত গ্রাম খাঁটি Gold থাকে, আর {when} এর রেটে প্রতি গ্রাম খাঁটি Gold এর দাম।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>ক্যারেট কীভাবে হিসাব হয়</h2>
<p>খাঁটি Gold কে ২৪টি সমান ভাগে ভাগ করে ক্যারেট হিসাব করা হয় (দৈনিক ইত্তেফাক ও যুগান্তর, ১ ডিসেম্বর ২০২৬)। ২২ ক্যারেটের গহনায় ২২ ভাগ Gold আর ২ ভাগ অন্য ধাতু। খাঁটি Gold নরম, তাই গহনা শক্ত করতে তামা, রুপা বা অন্য ধাতু মেশানো হয়। ক্যারেট যত কম, মিশ্র ধাতু তত বেশি, গহনা তত শক্ত, আর রং তত হালকা।</p>
<div class="tbl-wrap"><table class="tbl"><caption>ক্যারেট, বিশুদ্ধতা আর ১ ভরিতে খাঁটি Gold (১ ভরি = ১১.৬৬৪ গ্রাম)</caption><thead><tr><th scope="col">ধরন</th><th scope="col">ভাগ</th><th scope="col">খাঁটি Gold</th><th scope="col">বিশুদ্ধতার সংখ্যা</th><th scope="col">১ ভরিতে খাঁটি Gold</th></tr></thead><tbody>{purity}</tbody></table></div>
<p>বিশুদ্ধতার সংখ্যা হলো প্রতি হাজার ভাগে খাঁটি Gold এর ভাগ: ৯১৬ মানে ৯১.৬%, ৮৭৫ মানে ৮৭.৫%, ৭৫০ মানে ৭৫% (UNB, ৩ নভেম্বর ২০২৫)। গহনার গায়ে "22K", "916" বা "21K" লেখা থাকলে তা ক্যারেটের দাবি। ভরি, আনা আর রতির পুরো হিসাব আছে <a href="/bn/guides/vori-to-gram/">১ ভরি Gold কত গ্রাম</a> পাতায়।</p>
<h2>BAJUS রেটে প্রতি গ্রাম খাঁটি Gold এর দাম</h2>
<p>ক্যারেট কম হলে দাম কম, কারণ খাঁটি Gold কম। BAJUS এর রেটকে বিশুদ্ধতা দিয়ে ভাগ করলে দেখা যায়, প্রতি গ্রাম খাঁটি Gold এর দাম তিন ক্যারেটেই প্রায় সমান।</p>
<div class="tbl-wrap"><table class="tbl"><caption>BAJUS রেট, কার্যকর {when} থেকে, ভ্যাটসহ, মজুরি ছাড়া; শেষ কলাম আমাদের হিসাব</caption><thead><tr><th scope="col">ক্যারেট</th><th scope="col">প্রতি ভরি</th><th scope="col">প্রতি গ্রাম</th><th scope="col">প্রতি গ্রাম খাঁটি Gold</th></tr></thead><tbody>{cost}</tbody></table></div>
<p>এই রেটে সবচেয়ে কম আর সবচেয়ে বেশি প্রতি-গ্রাম-খাঁটি-Gold দামের পার্থক্য {_d(spread, 1)}%। অর্থাৎ ২১ বা ১৮ ক্যারেট বেছে নিলে আপনি কম দাম দেন কারণ কম Gold পান, সস্তায় Gold পান বলে নয়। তবে মজুরি ক্যারেট অনুযায়ী নয়, নকশা অনুযায়ী ঠিক হয়, তাই হালকা গহনায় মোট বিলে মজুরির ভাগ বেশি হতে পারে। এটি একটি তারিখসহ রেকর্ড; সর্বশেষ রেট দেখুন <a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a> পাতায়।</p>
<h2>সনাতন পদ্ধতির Gold</h2>
<p>BAJUS ২২, ২১ আর ১৮ ক্যারেটের পাশাপাশি "সনাতন পদ্ধতি" নামে চতুর্থ একটি দাম ঘোষণা করে, যা সবচেয়ে কম।</p>
{trad_line}
<h2>উদাহরণ: ২ ভরির গহনায় কতটা খাঁটি Gold</h2>
<p>একই ২ ভরি ({_d(ex, 3)} গ্রাম) ওজনের তিনটি গহনা, তিন ক্যারেটে। Gold এর দাম {when} এর BAJUS রেটে, মজুরি ছাড়া।</p>
<div class="tbl-wrap"><table class="tbl"><caption>২ ভরি ওজনের গহনা, ক্যারেট অনুযায়ী</caption><thead><tr><th scope="col">ক্যারেট</th><th scope="col">খাঁটি Gold</th><th scope="col">Gold এর দাম</th></tr></thead><tbody>{ex_rows}</tbody></table></div>
<p>বিক্রির সময়ও ক্যারেট গুরুত্বপূর্ণ: দোকান আপনার গহনার ক্যারেটের সেদিনের রেট ধরে, তারপর কাটে। ঢাকা ট্রিবিউন ২ ডিসেম্বর ২০২৬ জানিয়েছে, বিক্রিতে {bn_digits(ded)}% কাটা হয়, মজুরি ও পাথর বাদে। বিস্তারিত <a href="/bn/guides/how-to-buy-gold-in-bangladesh/">বাংলাদেশে Gold কেনার নিয়ম</a> পাতায়।</p>
<h2>ক্যারেট কীভাবে যাচাই করবেন</h2>
<ul>
<li><b>রসিদে ক্যারেট লিখিয়ে নিন।</b> গহনার ছাপের চেয়ে দোকানের লিখিত রসিদই পরে বিক্রি বা বদলে আপনার প্রমাণ।</li>
<li><b>ছাপ দেখুন।</b> "22K" বা "916", "21K" বা "875", "18K" বা "750"। ছাপ দোকানের দাবি, তাই সন্দেহ হলে পরীক্ষা করান।</li>
<li><b>যন্ত্রে পরীক্ষা চান।</b> অনেক দোকান XRF বা ইলেকট্রনিক যন্ত্রে বিশুদ্ধতা মেপে দেখাতে পারে; রিডিং কত, জিজ্ঞেস করুন।</li>
</ul>
<p>বাংলাদেশে হলমার্ক নিয়ে: দ্য বিজনেস স্ট্যান্ডার্ড ৮ ডিসেম্বর ২০২০ জানিয়েছিল, স্বর্ণ নীতিমালা ২০১৮ এর ১০ নম্বর অনুচ্ছেদে বাংলাদেশ স্ট্যান্ডার্ডস অ্যান্ড টেস্টিং ইনস্টিটিউশনকে (BSTI) Gold এর মান যাচাই ও সনদদাতা সংস্থা বলা হয়েছে। তখন BSTI এর নিজের পরীক্ষার সক্ষমতা ছিল না, তাই স্বীকৃত প্রতিষ্ঠানে পরীক্ষার কথা বলা হয়, আর বাধ্যতামূলক সনদ চালু হওয়ার কথা প্রজ্ঞাপন (SRO) জারির পর। এরপর কী বদলেছে, তা এই প্রতিবেদনে নেই, তাই বর্তমান নিয়ম BSTI এর কাছে জেনে নিন। ভারতের BIS হলমার্কের নিয়ম আলাদা; তা পড়ুন <a href="/hi/guides/check-bis-hallmark-huid/">BIS हॉलमार्क और HUID</a> (হিন্দিতে) পাতায়।</p>
<p class="small muted">এই পাতা তথ্যের জন্য, কেনা বা বেচার পরামর্শ নয়। Gold Tally International কখনো দামের পূর্বাভাস দেয় না।</p>
</div><div><h2 style="margin-bottom:12px">সাধারণ প্রশ্ন</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">আরও দেখুন</h2>
<ul>
<li><a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a>: BAJUS এর সর্বশেষ রেট, চার ধরনেই। বাংলায়।</li>
<li><a href="/bn/my-gold/">আমার Gold ভল্ট</a>: প্রতিটি গহনা ক্যারেট আর ভরি-আনা-রতিতে যোগ করে আজকের মূল্য দেখুন। বাংলায়।</li>
<li><a href="/bn/guides/vori-to-gram/">১ ভরি Gold কত গ্রাম</a>: ভরি, আনা, রতি থেকে গ্রাম। বাংলায়।</li>
<li><a href="/bn/guides/how-to-buy-gold-in-bangladesh/">বাংলাদেশে Gold কেনার নিয়ম</a>: রেট, ভ্যাট, মজুরি ও রসিদ। বাংলায়।</li>
<li><a href="/tools/karat-purity-converter/">Karat and purity converter</a>: যেকোনো ক্যারেট বা বিশুদ্ধতার সংখ্যা থেকে আজকের দাম (ইংরেজিতে)।</li>
<li><a href="/guides/gold-karats-explained/">Gold karats explained</a>: ৯ থেকে ২৪ ক্যারেট, ইংরেজিতে।</li>
</ul>
{sources_html(SRC)}</div></div></div></section>'''
    title = "২২, ২১, ১৮ ক্যারেট ও সনাতন Gold: কোনটি কতটা খাঁটি"
    desc = "২২ ক্যারেট ৯১.৬৭%, ২১ ক্যারেট ৮৭.৫%, ১৮ ক্যারেট ৭৫% খাঁটি Gold। ১ ভরিতে কত খাঁটি Gold, BAJUS রেটে তার দাম, আর সনাতন পদ্ধতি।"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": DOMAIN + PATH,
           "inLanguage": "bn", "description": desc, "datePublished": "2026-12-31", "dateModified": "2026-12-31",
           "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}, "citation": [u for _, u in SRC]}
    page(PATH, title, desc, body, schema=[art, faq_ld(faqs, "bn")],
         crumbs=[("/bn/gold-price/bdt/", "আজকের Gold এর দাম"), (None, "ক্যারেট ও বিশুদ্ধতা")], nav="guides", og_type="article",
         priority="0.8", lang="bn", alt_of="/guides/gold-karats-explained/")


karat_page()
