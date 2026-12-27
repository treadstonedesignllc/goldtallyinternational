"""Urdu (ur) language versions (A12, Localisation Specialist). Framework: build/locales.py.

First Urdu page: /ur/gold-price/pkr/, the Urdu version of /gold-price/pkr/ (CEO decision 25, task 202612111733).
Owner's rule: the word "Gold" stays in English inside every language ("آج Gold کا ریٹ").
Pakistani Urdu sites print rates in Western digits, so figures stay in 0 to 9 with Urdu text around them.
Shop figures: src/static/data/local-rates.json "PK" (All Pakistan Sarafa Gems and Jewellers Association, kept by A04).
Market and tax facts mirror the English page /gold-price/pkr/ and carry its sources (Competition Commission of
Pakistan press release 704, FBR Sales Tax Act 1990 as of 30 June 2026), opened by the content team there.
"""
import json, os, datetime
from registry import page, DOMAIN, ORG_REF, REF, ref_stamp, ref_karat_g, ref_has, money_ref, OZT_G, TOLA_G
import ui

HERE = os.path.dirname(__file__)
UR_MONTHS = ["جنوری", "فروری", "مارچ", "اپریل", "مئی", "جون", "جولائی", "اگست", "ستمبر", "اکتوبر", "نومبر", "دسمبر"]
MASHA_G = 0.972
RATTI_G = 0.1215

SRC_CCP = ("مسابقتی کمیشن آف پاکستان (Competition Commission of Pakistan): Gold مارکیٹ پر پہلی رپورٹ، پریس ریلیز، نومبر 2025", "https://cc.gov.pk/home/viewpressreleases/704")
SRC_FBR = ("فیڈرل بورڈ آف ریونیو: سیلز ٹیکس ایکٹ 1990، 30 جون 2026 تک کی ترامیم کے ساتھ، آٹھواں شیڈول، جدول 1، سیریل 78", "https://download1.fbr.gov.pk/Docs/20267171373418951SalesTaxAct1990updatedupto30.06.2026.pdf")
SRC_FBR_HOME = ("فیڈرل بورڈ آف ریونیو", "https://fbr.gov.pk/")


def ur_date(d):
    return f"{d.day} {UR_MONTHS[d.month - 1]} {d.year}"


def rs(v):
    return f"{v:,.0f} روپے"


def _rates(code):
    try:
        r = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "local-rates.json"), encoding="utf-8"))[code]
        return r, datetime.date.fromisoformat(r["announced"])
    except Exception:
        return None, None


PK, PK_DATE = _rates("PK")


def faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "ur", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def sources_html(items):
    lis = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{lab}</a></li>' for lab, u in items)
    return f'<h2 id="sources">ذرائع</h2><ol class="sources">{lis}</ol>'


def board_ur(fixed="PKR", curname="Pakistani rupee"):
    """The live price board (same data hooks as ui.board) with Urdu labels."""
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
    return f'''<section class="board" data-board="full" data-fixed-cur="{fixed}" aria-label="Gold کی لائیو قیمت">
<div class="board-art">{{BOARD_ART}}</div>
<div class="board-top"><div class="board-lbl">عالمی منڈی میں Gold کی قیمت، فی ٹرائے اونس (<span data-o="curname">{curname}</span>)</div>
<div class="board-oz" data-o="oz">{oz}</div><div data-o="change"></div></div>
<div class="board-units"><div><span>فی گرام</span><b data-o="g">{g}</b></div><div><span>فی تولہ</span><b data-o="tola">{tola}</b></div><div><span>فی کلو</span><b data-o="kg">{kg}</b></div></div>
<div class="tbl-scroll" style="overflow-x:auto"><table><caption class="sr">قیراط کے لحاظ سے Gold کی قیمت</caption><thead><tr><th scope=col>قیراط</th><th scope=col>فی گرام</th><th scope=col>فی 10 گرام</th><th scope=col>فی تولہ</th><th scope=col>فی اونس</th><th scope=col>فی کلو</th></tr></thead><tbody data-o="rows">{rows}</tbody></table></div>
<div class="board-foot dark"><div class="stamp" data-stamp>{ref_stamp(lang="ur")}</div></div>
</section>'''


def chart_ur(fixed="PKR"):
    return f'''<div class="card chart-card">
<div class="chart-bar"><div><h3>قیمت کی تاریخ</h3><p class="muted small mb0"><span data-o="rangechg"></span>. <span data-o="chartnote"></span></p></div>
<div style="display:flex;gap:8px;flex-wrap:wrap"><div class="pills" role="group" aria-label="مدت"><button type="button" data-range="30" aria-pressed="false">1 ماہ</button><button type="button" data-range="90" aria-pressed="true">3 ماہ</button><button type="button" data-range="182" aria-pressed="false">6 ماہ</button><button type="button" data-range="365" aria-pressed="false">1 سال</button><button type="button" data-range="1826" aria-pressed="false">5 سال</button></div>
<div class="pills" role="group" aria-label="اکائی"><button type="button" data-unit="oz" aria-pressed="true">oz</button><button type="button" data-unit="g" aria-pressed="false">g</button></div></div></div>
<div class="fig" data-chart data-fixed-cur="{fixed}"><svg role="img" aria-label="Gold کی قیمت کی تاریخ کا چارٹ"></svg><div class="chart-tip" hidden></div></div>
</div>'''


# ---------------------------------------------------------------- /ur/gold-price/pkr/
def pkr_page():
    if not PK or "24" not in PK.get("gold", {}):
        return
    when = ur_date(PK_DATE)
    gold = PK["gold"]
    g24 = gold["24"]
    # Karats the association did not announce are worked from its 24K rate and labelled as calculated.
    share = {"24": 1.0, "22": 22 / 24, "21": 0.875, "18": 0.75}
    grams = {k: gold.get(k) or g24 * f for k, f in share.items()}
    announced = {k for k in share if k in gold}
    T = TOLA_G
    c22 = "" if "22" in announced else " (24 قیراط کے ریٹ سے حساب شدہ)"
    rows = "".join(
        f'<tr><th scope="row">{k} قیراط</th><td>{rs(grams[k])}</td><td>{rs(grams[k] * T)}</td><td>{rs(grams[k] * 10)}</td>'
        f'<td>{"ایسوسی ایشن کا اعلان کردہ" if k in announced else "حساب شدہ"}</td></tr>'
        for k in ("24", "22", "21", "18"))
    # Worked example: one tola of 22K, example making charge Rs 3,000 per tola (labelled as an example).
    ex_gold = grams["22"] * T
    ex_make = 3000
    unit_rows = "".join(f'<tr><th scope="row">{lab}</th><td>{val}</td></tr>' for lab, val in (
        ("1 تولہ", "11.6638 گرام (12 ماشے)"),
        ("1 ماشہ", f"{MASHA_G} گرام (8 رتی)"),
        ("1 رتی", f"{RATTI_G} گرام"),
        ("10 گرام", "تقریبا 0.857 تولہ"),
        ("1 ٹرائے اونس", "31.1035 گرام"),
    ))
    faqs = [
        ("آج پاکستان میں Gold کا ریٹ فی تولہ کتنا ہے؟",
         f"آل پاکستان صرافہ جیمز اینڈ جیولرز ایسوسی ایشن کے {when} کے ریٹ کے مطابق 24 قیراط Gold تقریبا {rs(g24 * T)} فی تولہ ({rs(g24)} فی گرام) ہے، "
         f"اور 22 قیراط تقریبا {rs(grams['22'] * T)} فی تولہ{c22}۔ یہ ریٹ بنوائی اور زیورات پر 3% سیلز ٹیکس سے پہلے کا ہے۔ "
         "ایسوسی ایشن زیادہ تر کاروباری دنوں میں نیا ریٹ جاری کرتی ہے، اس لیے خریدنے سے پہلے اپنے جیولر سے آج کا ریٹ پوچھ لیں۔"),
        ("10 گرام Gold کا ریٹ کتنا ہے؟",
         f"{when} کے صرافہ ریٹ پر 10 گرام 24 قیراط Gold {rs(g24 * 10)} اور 10 گرام 22 قیراط تقریبا {rs(grams['22'] * 10)} ہے{c22}، بنوائی اور سیلز ٹیکس کے بغیر۔"),
        ("ایک تولہ میں کتنے گرام ہوتے ہیں؟",
         "ایک تولہ 11.6638 گرام کا ہوتا ہے، اور اس میں 12 ماشے ہوتے ہیں۔ ایک ماشہ 0.972 گرام اور ایک رتی 0.1215 گرام ہے۔ 10 گرام تقریبا 0.857 تولہ بنتے ہیں۔"),
        ("22 قیراط کا ریٹ 24 قیراط کے ریٹ سے کیسے نکالیں؟",
         "24 قیراط کے ریٹ کو 0.9167 سے ضرب دیں۔ 21 قیراط کے لیے 0.875 اور 18 قیراط کے لیے 0.75 سے ضرب دیں۔ تولے کے ریٹ کو 11.6638 پر تقسیم کریں تو فی گرام ریٹ ملتا ہے۔"),
        ("اس صفحے کا لائیو ریٹ صراف کے ریٹ سے مختلف کیوں ہے؟",
         "لائیو بورڈ عالمی منڈی میں ڈالر میں Gold کی قیمت کو روپے میں بدل کر گرام اور تولے پر تقسیم کرتا ہے۔ اس میں مقامی پریمیم، بنوائی اور ٹیکس شامل نہیں۔ "
         "صرافہ ایسوسی ایشن اور دکان کا ریٹ اپنا پریمیم شامل کرتا ہے اور مقامی منڈی میں روپے کی قیمت کو ظاہر کرتا ہے۔ بازار کی سمت دیکھنے کے لیے بورڈ، اور بل کے حساب کے لیے صرافہ ریٹ استعمال کریں۔"),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>آج Gold کا ریٹ پاکستان میں: 24 اور 22 قیراط فی تولہ</h1>
<p class="lede"><strong>آل پاکستان صرافہ جیمز اینڈ جیولرز ایسوسی ایشن کے {when} کے ریٹ کے مطابق 24 قیراط Gold تقریبا {rs(g24 * T)} فی تولہ ({rs(g24)} فی گرام) ہے، اور 22 قیراط تقریبا {rs(grams['22'] * T)} فی تولہ{c22}۔</strong> اسی ریٹ پر 21 قیراط تقریبا {rs(grams['21'] * T)} اور 18 قیراط تقریبا {rs(grams['18'] * T)} فی تولہ بنتا ہے۔ یہ قیمتیں بنوائی اور زیورات پر 3% سیلز ٹیکس سے پہلے کی ہیں۔ نیچے روپے میں عالمی منڈی کا لائیو ریٹ بھی موجود ہے۔</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2 id="sarafa-rate">صرافہ ریٹ: فی تولہ، فی گرام اور فی 10 گرام</h2>
<p>{when} کے ریٹ، بنوائی اور سیلز ٹیکس کے بغیر۔ فی تولہ قیمت فی گرام ریٹ کو 11.6638 سے ضرب دے کر نکالی گئی ہے، اس لیے اعلان کردہ تولہ ریٹ سے چند روپے کا فرق ہو سکتا ہے۔ جن قیراط کا ریٹ ایسوسی ایشن نے جاری نہیں کیا، وہ 24 قیراط کے ریٹ سے خالص Gold کے تناسب سے نکالے گئے ہیں (22 قیراط 22/24، 21 قیراط 0.875، 18 قیراط 0.75)۔ ماخذ: <a href="{PK.get("source_url", "")}" rel="noopener" target="_blank">آل پاکستان صرافہ جیمز اینڈ جیولرز ایسوسی ایشن، بحوالہ ARY News</a>۔</p>
<div class="tbl-wrap"><table class="tbl"><caption>پاکستان میں Gold کا صرافہ ریٹ، {when}</caption><thead><tr><th scope="col">قیراط</th><th scope="col">فی گرام</th><th scope="col">فی تولہ</th><th scope="col">فی 10 گرام</th><th scope="col">ریٹ کی قسم</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>یہ ایک تاریخ والا ریکارڈ ہے، لائیو ریٹ نہیں۔ ممکن ہے {when} کے بعد نیا ریٹ جاری ہو چکا ہو۔ جیولر کا اپنا ریٹ تھوڑا مختلف ہو سکتا ہے، اس لیے جس قیراط کا زیور خرید رہے ہیں اسی کا ریٹ پوچھیں۔</p>
</div><div class="prose">
<h2>تولہ، ماشہ اور رتی</h2>
<p>پاکستان میں Gold تولے اور 10 گرام کے حساب سے بکتا ہے، اور چھوٹے وزن ماشے اور رتی میں بتائے جاتے ہیں۔</p>
<div class="tbl-wrap"><table class="tbl"><caption>Gold کے وزن کی اکائیاں</caption><thead><tr><th scope="col">اکائی</th><th scope="col">گرام میں</th></tr></thead><tbody>{unit_rows}</tbody></table></div>
<div class="tbl-wrap"><table class="tbl"><caption>قیراط اور خالص Gold</caption><thead><tr><th scope="col">قیراط</th><th scope="col">خالص Gold</th><th scope="col">مہر</th></tr></thead><tbody>
<tr><th scope="row">24 قیراط</th><td>99.9%</td><td>999</td></tr>
<tr><th scope="row">22 قیراط</th><td>91.67%</td><td>916</td></tr>
<tr><th scope="row">21 قیراط</th><td>87.5%</td><td>875</td></tr>
<tr><th scope="row">18 قیراط</th><td>75%</td><td>750</td></tr>
</tbody></table></div>
<p>تولے کو گرام اور ماشے میں بدلنے کے لیے <a href="/guides/tola-to-grams/">Tola to grams</a> اور 916 کی وضاحت کے لیے <a href="/guides/what-is-916-gold/">What is 916 gold</a> دیکھیں (انگریزی میں)۔</p>
</div></div></section>
<section class="band band-cream2"><div class="wrap" style="display:grid;gap:20px">
<div class="sec-head"><div><h2>روپے میں Gold کا لائیو عالمی ریٹ</h2><p>عالمی اسپاٹ قیمت پاکستانی روپے میں، بنوائی، ٹیکس اور دکاندار کے منافع کے بغیر۔ یہ دکان کا ریٹ نہیں ہے۔</p></div></div>
{board_ur()}{chart_ur()}</div></section>
<section class="band"><div class="wrap two"><div class="prose">
<h2>پاکستان میں Gold کا ریٹ کیسے طے ہوتا ہے</h2>
<p>روزانہ کا ریٹ صرافہ ایسوسی ایشنز جاری کرتی ہیں، اور اخبارات آل پاکستان صرافہ جیمز اینڈ جیولرز ایسوسی ایشن کا ریٹ رپورٹ کرتے ہیں۔ ریٹ 24 قیراط کے لیے فی تولہ اور فی 10 گرام بتایا جاتا ہے، اور کم قیراط کا ریٹ اسی سے خالص Gold کے تناسب سے نکلتا ہے۔</p>
<p>مسابقتی کمیشن آف پاکستان کی Gold مارکیٹ پر پہلی رپورٹ (<a href="{SRC_CCP[1]}" rel="noopener" target="_blank">نومبر 2025</a>) کے مطابق روزانہ کے ریٹ پر شفاف منڈی کے بجائے زیادہ تر ایسوسی ایشنز کا اثر ہوتا ہے، اور Gold کی 90% سے زیادہ تجارت رسمی نظام سے باہر ہوتی ہے۔ رپورٹ کے مطابق ملک میں سالانہ 60 سے 90 ٹن Gold استعمال ہوتا ہے، اور خالصیت جانچنے اور ہال مارکنگ کی سہولتیں ناکافی ہیں۔ اس لیے الیکٹرانک یا XRF ٹیسٹ کروائیں اور رسید پر قیراط اور وزن لکھوائیں۔</p>
<h2>زیورات پر سیلز ٹیکس</h2>
<p>مقامی طور پر بنے Gold کے زیورات پر سیلز ٹیکس 3% ہے، اور اس پر ان پٹ ٹیکس ایڈجسٹمنٹ نہیں ملتی۔ یہ شرح <a href="{SRC_FBR[1]}" rel="noopener" target="_blank">سیلز ٹیکس ایکٹ 1990</a> کے آٹھویں شیڈول کے جدول 1 کے سیریل 78 میں ہے، جیسا کہ ایکٹ 30 جون 2026 کو تھا۔ مانیٹری Gold چھٹے شیڈول کے تحت مستثنیٰ ہے۔ ہر فنانس ایکٹ کے ساتھ شرح بدل سکتی ہے، اس لیے موجودہ شرح <a href="{SRC_FBR_HOME[1]}" rel="noopener" target="_blank">فیڈرل بورڈ آف ریونیو</a> سے تصدیق کریں اور دیکھیں کہ آپ کی رسید پر ٹیکس الگ لکھا ہو۔</p>
<h2>مثال: 22 قیراط کا ایک تولہ زیور</h2>
<p>{when} کے ریٹ پر 22 قیراط Gold تقریبا {rs(grams['22'])} فی گرام{c22} ہے، اس لیے ایک تولہ (11.6638 گرام) میں Gold کی قیمت تقریبا {rs(ex_gold)} بنتی ہے۔ اگر بنوائی مثال کے طور پر {rs(ex_make)} فی تولہ ہو تو Gold اور بنوائی مل کر {rs(ex_gold + ex_make)} بنتے ہیں، اور اس پر 3% سیلز ٹیکس رسید میں الگ لگتا ہے۔</p>
<div class="callout"><p class="mb0"><b>مثال کی قیمتیں:</b> یہ اعداد {when} کے ریٹ پر صرف سمجھانے کے لیے ہیں۔ بنوائی دکان اور ڈیزائن کے لحاظ سے مختلف ہوتی ہے، اس لیے ایک ہی زیور کے لیے کئی دکانوں سے روپوں میں پوچھ کر موازنہ کریں۔ اپنا بل بنانے کے لیے <a href="/tools/jewellery-price-calculator/">Jewellery price calculator</a> استعمال کریں (انگریزی میں)۔</p></div>
</div><div><h2 style="margin-bottom:12px">عام سوالات</h2>{faq_html(faqs)}</div></div></section>
<section class="band band-cream2"><div class="wrap prose">
<h2>مزید پڑھیں</h2>
<ul>
<li><a href="/gold-price/pkr/">Gold rate in Pakistan</a>: اس صفحے کا انگریزی ورژن، پچھلے دس دن کے ریٹ کے ساتھ۔</li>
<li><a href="/guides/how-to-buy-gold-in-pakistan/">How to buy gold in Pakistan</a>: تولہ ریٹ، ٹیسٹ اور رسید (انگریزی میں)۔</li>
<li><a href="/guides/bringing-gold-to-pakistan/">How much gold can I bring to Pakistan?</a>: ایئرپورٹ کے قواعد (انگریزی میں)۔</li>
<li><a href="/guides/gold-rate-in-karachi-today/">Gold rate in Karachi</a>، <a href="/guides/gold-rate-in-lahore-today/">Gold rate in Lahore</a>، <a href="/guides/gold-rate-in-islamabad-today/">Gold rate in Islamabad</a>، <a href="/guides/gold-rate-in-faisalabad-today/">Gold rate in Faisalabad</a> اور <a href="/guides/gold-rate-in-peshawar-today/">Gold rate in Peshawar</a>: شہروں کے بازار (انگریزی میں)۔</li>
<li><a href="/silver-price/pkr/">Silver rate in Pakistan</a>: چاندی فی تولہ اور 10 گرام (انگریزی میں)۔</li>
<li><a href="/tools/zakat-on-gold-calculator/">Zakat on gold calculator</a>: نصاب اور 2.5% ہر قدم کے ساتھ (انگریزی میں)۔</li>
</ul>
{sources_html([("آل پاکستان صرافہ جیمز اینڈ جیولرز ایسوسی ایشن کا ریٹ، بحوالہ ARY News", PK.get("source_url", "")), SRC_CCP, SRC_FBR, SRC_FBR_HOME])}
<p class="small muted">Gold Tally International قیمتوں کی پیش گوئی نہیں کرتا اور کسی کو خریدنے یا بیچنے کا مشورہ نہیں دیتا۔ یہاں دیے گئے اعداد صرف معلومات کے لیے ہیں۔</p>
</div></section>'''
    title = "آج Gold کا ریٹ پاکستان میں: 24 اور 22 قیراط فی تولہ"
    desc = "آج پاکستان میں Gold کا ریٹ فی تولہ، فی گرام اور 10 گرام: 24، 22، 21 اور 18 قیراط کا صرافہ ریٹ، 3% سیلز ٹیکس، بنوائی کی مثال اور روپے میں لائیو عالمی ریٹ۔"
    web = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": DOMAIN + "/ur/gold-price/pkr/", "inLanguage": "ur",
           "description": desc, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/ur/gold-price/pkr/", title, desc, body, schema=[web, faq_ld(faqs)],
         crumbs=[(None, "پاکستان میں Gold کا ریٹ")], nav="price", priority="0.9", lang="ur", alt_of="/gold-price/pkr/")


pkr_page()
