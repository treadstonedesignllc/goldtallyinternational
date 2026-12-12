"""Arabic (ar) language versions (A12, Localisation Specialist). Framework: build/locales.py.

First Arabic page: /ar/gold-price/aed/, the Arabic version of /gold-price/aed/ (CEO decision 25).
Owner's rule: the word "Gold" stays in English inside every language ("سعر Gold اليوم في دبي").
Gulf readers use Western digits for prices, so figures stay in 0 to 9 with Arabic text around them.
Shop figures: src/static/data/local-rates.json "AE" (Dubai Gold and Jewellery Group, kept by A04).
Sources opened on 12 Dec 2026: u.ae VAT sectors guide, Ministry of Finance (Cabinet Decision 127 of 2024),
The National (dirham peg).
"""
import json, os, datetime
from registry import page, DOMAIN, ORG_REF, REF, ref_stamp, ref_karat_g, ref_has, money_ref, OZT_G, TOLA_G
import ui

HERE = os.path.dirname(__file__)
AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
GRADES_AR = [("24", "عيار 24"), ("22", "عيار 22"), ("21", "عيار 21"), ("18", "عيار 18")]

SRC_VAT = ("بوابة حكومة الإمارات (u.ae): دليل ضريبة القيمة المضافة حسب القطاع", "https://u.ae/-/media/Information-and-services/Finance-and-Investment/VAt-guidelines/VAT-sectors-En.pdf")
SRC_MOF = ("وزارة المالية: قرار مجلس الوزراء رقم 127 لسنة 2024 بشأن المعادن والأحجار الثمينة", "https://mof.gov.ae/en/news/the-cabinet-issues-a-decision-on-the-application-of-the-reverse-charge-mechanism-for-precious-metals-and-stones-among-vat-registered-businesses-in-the-uae/")
SRC_PEG = ("The National: ربط الدرهم بالدولار منذ 1997", "https://www.thenationalnews.com/lifestyle/2024/11/22/uae-dirham-dollar-peg/")


def ar_date(d):
    return f"{d.day} {AR_MONTHS[d.month - 1]} {d.year}"


def aed(x, dp=2):
    return f"{x:,.{dp}f} درهم"


def _rates(code):
    try:
        r = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "local-rates.json"), encoding="utf-8"))[code]
        return r, datetime.date.fromisoformat(r["announced"])
    except Exception:
        return None, None


AE, AE_DATE = _rates("AE")


def faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "ar", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def sources_html(items):
    lis = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{lab}</a></li>' for lab, u in items)
    return f'<h2 id="sources">المصادر</h2><ol class="sources">{lis}</ol>'


def board_ar(fixed="AED"):
    """The live price board (same data hooks as ui.board) with Arabic labels."""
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
    return f'''<section class="board" data-board="full" data-fixed-cur="{fixed}" aria-label="سعر Gold المباشر">
<div class="board-art">{{BOARD_ART}}</div>
<div class="board-top"><div class="board-lbl">السعر العالمي لـ Gold، للأونصة (<span data-o="curname">UAE dirham</span>)</div>
<div class="board-oz" data-o="oz">{oz}</div><div data-o="change"></div></div>
<div class="board-units"><div><span>للغرام</span><b data-o="g">{g}</b></div><div><span>للتولة</span><b data-o="tola">{tola}</b></div><div><span>للكيلو</span><b data-o="kg">{kg}</b></div></div>
<div class="tbl-scroll" style="overflow-x:auto"><table><caption class="sr">سعر Gold حسب العيار</caption><thead><tr><th scope=col>العيار</th><th scope=col>للغرام</th><th scope=col>لـ 10 غرامات</th><th scope=col>للتولة</th><th scope=col>للأونصة</th><th scope=col>للكيلو</th></tr></thead><tbody data-o="rows">{rows}</tbody></table></div>
<div class="board-foot dark"><div class="stamp" data-stamp>{ref_stamp()}</div></div>
</section>'''


def chart_ar(fixed="AED"):
    return f'''<div class="card chart-card">
<div class="chart-bar"><div><h3>تاريخ السعر</h3><p class="muted small mb0"><span data-o="rangechg"></span>. <span data-o="chartnote"></span></p></div>
<div style="display:flex;gap:8px;flex-wrap:wrap"><div class="pills" role="group" aria-label="المدة"><button type="button" data-range="30" aria-pressed="false">شهر</button><button type="button" data-range="90" aria-pressed="true">3 أشهر</button><button type="button" data-range="182" aria-pressed="false">6 أشهر</button><button type="button" data-range="365" aria-pressed="false">سنة</button><button type="button" data-range="1826" aria-pressed="false">5 سنوات</button></div>
<div class="pills" role="group" aria-label="الوحدة"><button type="button" data-unit="oz" aria-pressed="true">oz</button><button type="button" data-unit="g" aria-pressed="false">g</button></div></div></div>
<div class="fig" data-chart data-fixed-cur="{fixed}"><svg role="img" aria-label="رسم بياني لتاريخ سعر Gold"></svg><div class="chart-tip" hidden></div></div>
</div>'''


def dubai_table():
    when = ar_date(AE_DATE)
    rows = "".join(f'<tr><th scope="row">{lab}</th><td>{aed(AE["gold"][k])}</td><td>{aed(AE["gold"][k] * TOLA_G)}</td></tr>'
                   for k, lab in GRADES_AR if k in AE.get("gold", {}))
    return f'''<div class="tbl-wrap"><table class="tbl"><caption>أسعار Gold في دبي حسب Dubai Gold and Jewellery Group، {when}</caption><thead><tr><th scope="col">العيار</th><th scope="col">للغرام</th><th scope="col">للتولة</th></tr></thead><tbody>{rows}</tbody></table></div>'''


# ---------------------------------------------------------------- /ar/gold-price/aed/
def aed_page():
    if not AE:
        return
    when = ar_date(AE_DATE)
    g24, g22, g21, g18 = (AE["gold"][k] for k in ("24", "22", "21", "18"))
    src_rate = AE.get("source_url", "")
    # Worked example: 10 g of 21K, example making charge AED 30 per gram, 5% VAT on the bill.
    ex_gold = 10 * g21
    ex_make = 10 * 30
    ex_vat = (ex_gold + ex_make) * 0.05
    ex_total = ex_gold + ex_make + ex_vat
    faqs = [
        ("كم سعر Gold عيار 21 اليوم في دبي؟",
         f"حسب آخر سعر لدينا من Dubai Gold and Jewellery Group، بتاريخ {when}، سعر عيار 21 هو {aed(g21)} للغرام، أي نحو {aed(g21 * TOLA_G)} للتولة، قبل ضريبة القيمة المضافة 5% والمصنعية. تنشر المجموعة أسعارا جديدة كل يوم، فتأكد من السعر المعروض في المحل."),
        ("كم سعر تولة Gold عيار 24 في دبي؟",
         f"بسعر {aed(g24)} للغرام في {when}، تساوي التولة الواحدة (11.6638 غرام) من عيار 24 نحو {aed(g24 * TOLA_G)}، وسبيكة العشر تولات (116.64 غرام) نحو {aed(g24 * 116.64)}، قبل أي هامش للتاجر."),
        ("من يحدد سعر Gold في دبي؟",
         "تنشر Dubai Gold and Jewellery Group أسعارا يومية مقترحة للبيع بالتجزئة لكل غرام من كل عيار، ويعرضها معظم محلات المجوهرات في دبي. تضاف المصنعية وضريبة القيمة المضافة فوق هذا السعر."),
        ("هل على Gold ضريبة في الإمارات؟",
         "نعم على المجوهرات: ضريبة القيمة المضافة 5%. أما Gold الاستثماري الذي تزيد نقاوته على 99% ويمكن تداوله في الأسواق العالمية، مثل السبائك، فنسبته صفر، بحسب دليل الضريبة المنشور على بوابة حكومة الإمارات."),
        ("لماذا يختلف سعر اللوحة المباشرة عن سعر المحل؟",
         "اللوحة المباشرة تحول السعر العالمي لـ Gold بالدولار إلى الدرهم وتقسمه على الغرامات، ولا تشمل هامش السوق المحلي ولا المصنعية ولا الضريبة. سعر المحل يبدأ من سعر Dubai Gold and Jewellery Group. استخدم اللوحة لمتابعة حركة السوق، وسعر المجموعة لحساب فاتورة الشراء."),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>سعر Gold اليوم في دبي والإمارات</h1>
<p class="lede">آخر سعر من Dubai Gold and Jewellery Group، بتاريخ {when}: عيار 24 بسعر {aed(g24)} للغرام، وعيار 22 بسعر {aed(g22)}، وعيار 21 بسعر {aed(g21)}، وعيار 18 بسعر {aed(g18)}، قبل ضريبة القيمة المضافة 5% والمصنعية. وتجد أدناه سعر Gold العالمي مباشرة بالدرهم.</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>سعر Gold في دبي للغرام والتولة</h2>
<p>أسعار التجزئة عند افتتاح السوق في {when}، للغرام، قبل الضريبة والمصنعية. سعر التولة هو سعر الغرام مضروبا في 11.6638. المصدر: <a href="{src_rate}" rel="noopener" target="_blank">Dubai Gold and Jewellery Group، كما نشرتها Khaleej Times</a>.</p>
{dubai_table()}
<p>هذا سجل مؤرخ وليس سعرا مباشرا. قد تكون المجموعة أعلنت سعرا أحدث بعد {when}.</p>
</div><div class="prose">
<h2>العيار والنقاوة والوحدات</h2>
<div class="tbl-wrap"><table class="tbl"><caption>عيارات Gold الشائعة في الإمارات</caption><thead><tr><th scope="col">العيار</th><th scope="col">النقاوة</th><th scope="col">الدمغة</th></tr></thead><tbody>
<tr><th scope="row">عيار 24</th><td>99.9%</td><td>999</td></tr>
<tr><th scope="row">عيار 22</th><td>91.67%</td><td>916</td></tr>
<tr><th scope="row">عيار 21</th><td>87.5%</td><td>875</td></tr>
<tr><th scope="row">عيار 18</th><td>75%</td><td>750</td></tr>
</tbody></table></div>
<div class="tbl-wrap"><table class="tbl"><caption>وحدات الوزن المستخدمة في محلات Gold</caption><thead><tr><th scope="col">الوحدة</th><th scope="col">بالغرام</th></tr></thead><tbody>
<tr><th scope="row">تولة واحدة</th><td>11.6638 غرام</td></tr>
<tr><th scope="row">سبيكة عشر تولات</th><td>116.64 غرام</td></tr>
<tr><th scope="row">أونصة تروي</th><td>31.1034768 غرام</td></tr>
</tbody></table></div>
<p>عيار 21 شائع في الخليج، وعيار 22 شائع لدى المشترين من جنوب آسيا. التفاصيل في <a href="/guides/gold-facts-and-figures/">صفحة حقائق وأرقام Gold</a> (بالإنجليزية).</p>
</div></div></section>
<section class="band band-cream2"><div class="wrap" style="display:grid;gap:20px">
<div class="sec-head"><div><h2>سعر Gold العالمي مباشرة بالدرهم</h2><p>السعر الفوري العالمي محولا إلى الدرهم الإماراتي، قبل الضريبة والمصنعية وهامش التاجر. هذا ليس سعر المحل.</p></div></div>
{board_ar()}{chart_ar()}</div></section>
<section class="band"><div class="wrap two"><div class="prose">
<h2>كيف يتحدد سعر Gold في دبي</h2>
<p>تنشر Dubai Gold and Jewellery Group كل يوم أسعارا للغرام لعيارات 24 و22 و21 و18، ولذلك يعرض معظم المحلات في دبي الأسعار نفسها. الفرق بين محل وآخر يكون غالبا في المصنعية.</p>
<p>الدرهم مربوط بالدولار الأمريكي بسعر 3.6725 درهم للدولار منذ نوفمبر 1997، بحسب <a href="{SRC_PEG[1]}" rel="noopener" target="_blank">The National</a>. ولأن Gold يسعر عالميا بالدولار، يتحرك سعره بالدرهم مع سعره بالدولار تقريبا دون أثر لسعر الصرف.</p>
<h2>ضريبة القيمة المضافة على Gold في الإمارات</h2>
<p>بحسب <a href="{SRC_VAT[1]}" rel="noopener" target="_blank">دليل ضريبة القيمة المضافة على بوابة حكومة الإمارات</a>:</p>
<ul>
<li>المجوهرات: 5%.</li>
<li>Gold والفضة والبلاتين الاستثمارية بنقاوة تزيد على 99% وقابلة للتداول في الأسواق العالمية: 0%.</li>
<li>المعادن الاستثمارية بنقاوة أقل من 99%: 5%.</li>
</ul>
<p>وفي يناير 2025 أعلنت <a href="{SRC_MOF[1]}" rel="noopener" target="_blank">وزارة المالية</a> قرار مجلس الوزراء رقم 127 لسنة 2024، الذي يطبق آلية الاحتساب العكسي على المعادن والأحجار الثمينة بين الشركات المسجلة في ضريبة القيمة المضافة، فيحتسب المشتري المسجل الضريبة بدلا من المورد. القرار يخص التعامل بين الشركات المسجلة. قواعد الضريبة قد تتغير، فتأكد من القاعدة الحالية لدى الهيئة الاتحادية للضرائب.</p>
<h2>مثال: قطعة عيار 21 وزنها 10 غرامات</h2>
<p>بسعر عيار 21 البالغ {aed(g21)} للغرام في {when}، تساوي 10 غرامات {aed(ex_gold)}. لو كانت المصنعية على سبيل المثال 30 درهما للغرام، أي {aed(ex_make)}، وأضيفت ضريبة 5% على المجموع، أي {aed(ex_vat)}، تصبح الفاتورة {aed(ex_total)}.</p>
<div class="callout"><p class="mb0"><b>أسعار المثال:</b> هذه الأرقام مثال بسعر {when} للتوضيح فقط. المصنعية تختلف حسب المحل والتصميم، فاسأل عنها بالدرهم وقارنها للقطعة نفسها. لحساب فاتورة اليوم استخدم <a href="/tools/jewellery-price-calculator/">حاسبة سعر المجوهرات</a> (بالإنجليزية).</p></div>
</div><div><h2 style="margin-bottom:12px">أسئلة شائعة</h2>{faq_html(faqs)}</div></div></section>
<section class="band band-cream2"><div class="wrap prose">
<h2>اقرأ أيضا</h2>
<ul>
<li><a href="/gold-price/aed/">Gold price in UAE dirhams</a>: النسخة الإنجليزية من هذه الصفحة، مع جدول آخر عشرة أيام.</li>
<li><a href="/guides/how-to-buy-gold-in-dubai/">How to buy gold in Dubai</a>: الأسعار والمصنعية والضريبة واسترداد الضريبة للزوار (بالإنجليزية).</li>
<li><a href="/guides/dubai-gold-customs-allowance/">How much gold can I take from Dubai?</a>: قواعد الجمارك عند السفر (بالإنجليزية).</li>
<li><a href="/guides/gold-rate-in-abu-dhabi-today/">Gold rate in Abu Dhabi</a> و<a href="/guides/gold-rate-in-sharjah-today/">Gold rate in Sharjah</a>: أسواق المدن (بالإنجليزية).</li>
<li><a href="/tools/dubai-vs-home-gold-price/">Dubai vs Home</a>: قارن سعر دبي بسعر بلدك (بالإنجليزية).</li>
<li><a href="/tools/zakat-on-gold-calculator/">حاسبة زكاة Gold</a>: النصاب و2.5% مع كل خطوة (بالإنجليزية).</li>
</ul>
{sources_html([("Dubai Gold and Jewellery Group، كما نشرتها Khaleej Times", src_rate), SRC_VAT, SRC_MOF, SRC_PEG])}
<p class="small muted">Gold Tally International لا تتوقع الأسعار ولا تنصح أحدا بالشراء أو البيع. الأرقام هنا للمعلومات فقط.</p>
</div></section>'''
    title = "سعر Gold اليوم في دبي: عيار 24 و22 و21 للغرام"
    desc = f"سعر Gold اليوم في دبي من Dubai Gold and Jewellery Group لعيار 24 و22 و21 و18 للغرام والتولة، مع ضريبة القيمة المضافة والمصنعية والسعر العالمي بالدرهم."
    web = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": DOMAIN + "/ar/gold-price/aed/", "inLanguage": "ar",
           "description": desc, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/ar/gold-price/aed/", title, desc, body, schema=[web, faq_ld(faqs)],
         crumbs=[(None, "سعر Gold في دبي")], nav="price", priority="0.9", lang="ar", alt_of="/gold-price/aed/")


aed_page()
