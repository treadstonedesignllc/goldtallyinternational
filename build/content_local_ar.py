"""Arabic (ar) language versions (A12, Localisation Specialist). Framework: build/locales.py.

First Arabic page: /ar/gold-price/aed/, the Arabic version of /gold-price/aed/ (CEO decision 25).
Owner's decision 127 (31 Dec 2026): Arabic pages use the Arabic word الذهب ("سعر الذهب اليوم في دبي"); every other language keeps "Gold" in English.
Gulf readers use Western digits for prices, so figures stay in 0 to 9 with Arabic text around them.
Shop figures: src/static/data/local-rates.json "AE" (Dubai Gold and Jewellery Group, kept by A04).
Sources opened on 12 Dec 2026: u.ae VAT sectors guide, Ministry of Finance (Cabinet Decision 127 of 2024),
The National (dirham peg).
"""
import json, re, os, datetime
from registry import page, DOMAIN, ORG_REF, REF, ref_stamp, ref_karat_g, ref_has, money_ref, OZT_G, TOLA_G
import ui

HERE = os.path.dirname(__file__)
AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
GRADES_AR = [("24", "عيار 24"), ("22", "عيار 22"), ("21", "عيار 21"), ("18", "عيار 18")]

SRC_VAT = ("بوابة حكومة الإمارات (u.ae): دليل ضريبة القيمة المضافة حسب القطاع", "https://u.ae/-/media/Information-and-services/Finance-and-Investment/VAt-guidelines/VAT-sectors-En.pdf")
SRC_MOF = ("وزارة المالية: قرار مجلس الوزراء رقم 127 لسنة 2024 بشأن المعادن والأحجار الثمينة", "https://mof.gov.ae/en/news/the-cabinet-issues-a-decision-on-the-application-of-the-reverse-charge-mechanism-for-precious-metals-and-stones-among-vat-registered-businesses-in-the-uae/")
SRC_REG = ("وزارة المالية: اللائحة التنفيذية لضريبة القيمة المضافة، قرار مجلس الوزراء رقم 52 لسنة 2017 وتعديلاته، المادة 36", "https://mof.gov.ae/wp-content/uploads/2025/10/Cabinet-Decision-No.-52-of-2017-of-the-Executive-Regulation-of-the-Federal-Decree-Law-No.-8-of-2017-on-Value-Added-Tax-and-its-amendments.pdf")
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


def board_ar(fixed="AED", curname="الدرهم الإماراتي", gram="غرام"):
    """The live price board (same data hooks as ui.board) with Arabic labels. The currency name is plain Arabic text,
    not a data-o="curname" hook, because app.js would overwrite it with the English name (A32 note, 22 Dec).
    gram: "غرام" on the UAE page, "جرام" on the Saudi and Egyptian pages to match their prose and searches."""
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
    return f'''<section class="board" data-board="full" data-fixed-cur="{fixed}" aria-label="سعر الذهب المباشر">
<div class="board-art">{{BOARD_ART}}</div>
<div class="board-top"><div class="board-lbl">السعر العالمي للذهب، للأونصة ({curname})</div>
<div class="board-oz" data-o="oz">{oz}</div><div data-o="change"></div></div>
<div class="board-units"><div><span>لل{gram}</span><b data-o="g">{g}</b></div><div><span>للتولة</span><b data-o="tola">{tola}</b></div><div><span>للكيلو</span><b data-o="kg">{kg}</b></div></div>
<div class="tbl-scroll" style="overflow-x:auto"><table><caption class="sr">سعر الذهب حسب العيار</caption><thead><tr><th scope=col>العيار</th><th scope=col>لل{gram}</th><th scope=col>لـ 10 {gram}ات</th><th scope=col>للتولة</th><th scope=col>للأونصة</th><th scope=col>للكيلو</th></tr></thead><tbody data-o="rows">{rows}</tbody></table></div>
<div class="board-foot dark"><div class="stamp" data-stamp>{ref_stamp(lang="ar")}</div></div>
</section>'''


def chart_ar(fixed="AED"):
    return f'''<div class="card chart-card">
<div class="chart-bar"><div><h3>تاريخ السعر</h3><p class="muted small mb0"><span data-o="rangechg"></span>. <span data-o="chartnote"></span></p></div>
<div style="display:flex;gap:8px;flex-wrap:wrap"><div class="pills" role="group" aria-label="المدة"><button type="button" data-range="30" aria-pressed="false">شهر</button><button type="button" data-range="90" aria-pressed="true">3 أشهر</button><button type="button" data-range="182" aria-pressed="false">6 أشهر</button><button type="button" data-range="365" aria-pressed="false">سنة</button><button type="button" data-range="1826" aria-pressed="false">5 سنوات</button></div>
<div class="pills" role="group" aria-label="الوحدة"><button type="button" data-unit="oz" aria-pressed="true">oz</button><button type="button" data-unit="g" aria-pressed="false">g</button></div></div></div>
<div class="fig" data-chart data-fixed-cur="{fixed}"><svg role="img" aria-label="رسم بياني لتاريخ سعر الذهب"></svg><div class="chart-tip" hidden></div></div>
</div>'''


def dubai_table():
    when = ar_date(AE_DATE)
    rows = "".join(f'<tr><th scope="row">{lab}</th><td>{aed(AE["gold"][k])}</td><td>{aed(AE["gold"][k] * TOLA_G)}</td></tr>'
                   for k, lab in GRADES_AR if k in AE.get("gold", {}))
    return f'''<div class="tbl-wrap"><table class="tbl"><caption>أسعار الذهب في دبي حسب Dubai Gold and Jewellery Group، {when}</caption><thead><tr><th scope="col">العيار</th><th scope="col">للغرام</th><th scope="col">للتولة</th></tr></thead><tbody>{rows}</tbody></table></div>'''


# ---------------------------------------------------------------- /ar/gold-price/aed/
def _src_label(entry):
    """Arabic source label from the entry's "body" text, for example "Dubai Gold and Jewellery Group (reported by Gulf News)"."""
    body = entry.get("body", "Dubai Gold and Jewellery Group")
    m = re.match(r"^(.*?)\s*\(reported by (.+?)\)\s*$", body)
    return f"{m.group(1)}، كما نشرتها {m.group(2)}" if m else body


def aed_page():
    if not AE:
        return
    when = ar_date(AE_DATE)
    gold = AE["gold"]
    g24 = gold.get("24")
    # 21K is the Gulf karat, but some days the paper A04 reads prints no 21K figure (Gulf News, 18 Dec). Then the
    # 21K answer, lede figure and worked example switch to 22K and say so; nothing is derived (A12, 19 Dec, task 202612190327).
    ek = "21" if "21" in gold else "22"
    ge = gold[ek]
    src_rate = AE.get("source_url", "")
    src_lab = _src_label(AE)
    lede_rates = "، و".join(f"عيار {k} بسعر {aed(gold[k])}" + (" للغرام" if i == 0 else "") for i, k in enumerate(k for k in ("24", "22", "21", "18", "14") if k in gold))
    no21 = "" if ek == "21" else f" لم يذكر المصدر سعر عيار 21 في {when}، فذكرنا عيار 22 بدلا منه."
    # Worked example: 10 g of 21K (22K when no 21K figure was published), example making charge AED 30 per gram, 5% VAT on the bill.
    ex_gold = 10 * ge
    ex_make = 10 * 30
    ex_vat = (ex_gold + ex_make) * 0.05
    ex_total = ex_gold + ex_make + ex_vat
    faqs = [
        ("كم سعر الذهب عيار 21 اليوم في دبي؟",
         f"حسب آخر سعر لدينا من Dubai Gold and Jewellery Group، بتاريخ {when}، سعر عيار {ek} هو {aed(ge)} للغرام، أي نحو {aed(ge * TOLA_G)} للتولة، قبل ضريبة القيمة المضافة 5% والمصنعية.{no21} تنشر المجموعة أسعارا جديدة كل يوم، فتأكد من السعر المعروض في المحل."),
    ] + ([] if g24 is None else [
        ("كم سعر تولة الذهب عيار 24 في دبي؟",
         f"بسعر {aed(g24)} للغرام في {when}، تساوي التولة الواحدة (11.6638 غرام) من عيار 24 نحو {aed(g24 * TOLA_G)}، وسبيكة العشر تولات (116.64 غرام) نحو {aed(g24 * 116.64)}، قبل أي هامش للتاجر."),
    ]) + [
        ("من يحدد سعر الذهب في دبي؟",
         "تنشر Dubai Gold and Jewellery Group أسعارا يومية مقترحة للبيع بالتجزئة لكل غرام من كل عيار، ويعرضها معظم محلات المجوهرات في دبي. تضاف المصنعية وضريبة القيمة المضافة فوق هذا السعر."),
        ("هل على الذهب ضريبة في الإمارات؟",
         "نعم على المجوهرات: ضريبة القيمة المضافة 5%. أما الذهب الاستثماري بنقاوة 99% أو أكثر وفي شكل قابل للتداول في أسواق السبائك العالمية، مثل السبائك، فنسبته صفر، بحسب المادة 36 من اللائحة التنفيذية لضريبة القيمة المضافة. ولا تدخل المجوهرات في ذلك مهما كانت نقاوتها."),
        ("لماذا يختلف سعر اللوحة المباشرة عن سعر المحل؟",
         "اللوحة المباشرة تحول السعر العالمي للذهب بالدولار إلى الدرهم وتقسمه على الغرامات، ولا تشمل هامش السوق المحلي ولا المصنعية ولا الضريبة. سعر المحل يبدأ من سعر Dubai Gold and Jewellery Group. استخدم اللوحة لمتابعة حركة السوق، وسعر المجموعة لحساب فاتورة الشراء."),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>سعر الذهب اليوم في دبي والإمارات</h1>
<p class="lede">آخر سعر من Dubai Gold and Jewellery Group، بتاريخ {when}: {lede_rates}، قبل ضريبة القيمة المضافة 5% والمصنعية. وتجد أدناه سعر الذهب العالمي مباشرة بالدرهم.</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>سعر الذهب في دبي للغرام والتولة</h2>
<p>أسعار التجزئة عند افتتاح السوق في {when}، للغرام، قبل الضريبة والمصنعية. سعر التولة هو سعر الغرام مضروبا في 11.6638. المصدر: <a href="{src_rate}" rel="noopener" target="_blank">{src_lab}</a>.{no21}</p>
{dubai_table()}
<p>هذا سجل مؤرخ وليس سعرا مباشرا. قد تكون المجموعة أعلنت سعرا أحدث بعد {when}.</p>
</div><div class="prose">
<h2>العيار والنقاوة والوحدات</h2>
<div class="tbl-wrap"><table class="tbl"><caption>عيارات الذهب الشائعة في الإمارات</caption><thead><tr><th scope="col">العيار</th><th scope="col">النقاوة</th><th scope="col">الدمغة</th></tr></thead><tbody>
<tr><th scope="row">عيار 24</th><td>99.9%</td><td>999</td></tr>
<tr><th scope="row">عيار 22</th><td>91.67%</td><td>916</td></tr>
<tr><th scope="row">عيار 21</th><td>87.5%</td><td>875</td></tr>
<tr><th scope="row">عيار 18</th><td>75%</td><td>750</td></tr>
</tbody></table></div>
<div class="tbl-wrap"><table class="tbl"><caption>وحدات الوزن المستخدمة في محلات الذهب</caption><thead><tr><th scope="col">الوحدة</th><th scope="col">بالغرام</th></tr></thead><tbody>
<tr><th scope="row">تولة واحدة</th><td>11.6638 غرام</td></tr>
<tr><th scope="row">سبيكة عشر تولات</th><td>116.64 غرام</td></tr>
<tr><th scope="row">أونصة تروي</th><td>31.1034768 غرام</td></tr>
</tbody></table></div>
<p>عيار 21 شائع في الخليج، وعيار 22 شائع لدى المشترين من جنوب آسيا. التفاصيل في <a href="/guides/gold-facts-and-figures/">صفحة حقائق وأرقام الذهب</a> (بالإنجليزية).</p>
</div></div></section>
<section class="band band-cream2"><div class="wrap" style="display:grid;gap:20px">
<div class="sec-head"><div><h2>سعر الذهب العالمي مباشرة بالدرهم</h2><p>السعر الفوري العالمي محولا إلى الدرهم الإماراتي، قبل الضريبة والمصنعية وهامش التاجر. هذا ليس سعر المحل.</p></div></div>
{board_ar()}{chart_ar()}</div></section>
<section class="band"><div class="wrap two"><div class="prose">
<h2>كيف يتحدد سعر الذهب في دبي</h2>
<p>تنشر Dubai Gold and Jewellery Group كل يوم أسعارا للغرام لعيارات 24 و22 و21 و18، ولذلك يعرض معظم المحلات في دبي الأسعار نفسها. الفرق بين محل وآخر يكون غالبا في المصنعية.</p>
<p>الدرهم مربوط بالدولار الأمريكي بسعر 3.6725 درهم للدولار منذ نوفمبر 1997، بحسب <a href="{SRC_PEG[1]}" rel="noopener" target="_blank">The National</a>. ولأن الذهب يسعر عالميا بالدولار، يتحرك سعره بالدرهم مع سعره بالدولار تقريبا دون أثر لسعر الصرف.</p>
<h2>ضريبة القيمة المضافة على الذهب في الإمارات</h2>
<p>بحسب <a href="{SRC_VAT[1]}" rel="noopener" target="_blank">دليل ضريبة القيمة المضافة على بوابة حكومة الإمارات</a> والمادة 36 من <a href="{SRC_REG[1]}" rel="noopener" target="_blank">اللائحة التنفيذية لضريبة القيمة المضافة</a>:</p>
<ul>
<li>المجوهرات: 5%.</li>
<li>الذهب والفضة والبلاتين الاستثمارية بنقاوة 99% أو أكثر وفي شكل قابل للتداول في أسواق السبائك العالمية: 0%.</li>
<li>المعادن الاستثمارية بنقاوة أقل من 99%: 5%.</li>
</ul>
<p>وفي يناير 2025 أعلنت <a href="{SRC_MOF[1]}" rel="noopener" target="_blank">وزارة المالية</a> قرار مجلس الوزراء رقم 127 لسنة 2024، الذي يطبق آلية الاحتساب العكسي على المعادن والأحجار الثمينة بين الشركات المسجلة في ضريبة القيمة المضافة، فيحتسب المشتري المسجل الضريبة بدلا من المورد. القرار يخص التعامل بين الشركات المسجلة. قواعد الضريبة قد تتغير، فتأكد من القاعدة الحالية لدى الهيئة الاتحادية للضرائب.</p>
<h2>مثال: قطعة عيار {ek} وزنها 10 غرامات</h2>
<p>بسعر عيار {ek} البالغ {aed(ge)} للغرام في {when}، تساوي 10 غرامات {aed(ex_gold)}. لو كانت المصنعية على سبيل المثال 30 درهما للغرام، أي {aed(ex_make)}، وأضيفت ضريبة 5% على المجموع، أي {aed(ex_vat)}، تصبح الفاتورة {aed(ex_total)}.</p>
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
<li><a href="/ar/gold-price/sar/">سعر الذهب اليوم في السعودية</a>: عيار 21 و22 و24 و18 بالريال.</li>
<li><a href="/tools/zakat-on-gold-calculator/">حاسبة زكاة الذهب</a>: النصاب و2.5% مع كل خطوة (بالإنجليزية).</li>
</ul>
{sources_html([(src_lab, src_rate), SRC_VAT, SRC_REG, SRC_MOF, SRC_PEG])}
<p class="small muted">Gold Tally International لا تتوقع الأسعار ولا تنصح أحدا بالشراء أو البيع. الأرقام هنا للمعلومات فقط.</p>
</div></section>'''
    title = "سعر الذهب اليوم في دبي: عيار 24 و22 و21 للغرام"
    desc = f"سعر الذهب اليوم في دبي من Dubai Gold and Jewellery Group لعيار 24 و22 و21 و18 للغرام والتولة، مع ضريبة القيمة المضافة والمصنعية والسعر العالمي بالدرهم."
    web = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": DOMAIN + "/ar/gold-price/aed/", "inLanguage": "ar",
           "description": desc, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/ar/gold-price/aed/", title, desc, body, schema=[web, faq_ld(faqs)],
         crumbs=[(None, "سعر الذهب في دبي")], nav="price", priority="0.9", lang="ar", alt_of="/gold-price/aed/")


aed_page()


# ---------------------------------------------------------------- /ar/gold-price/egp/
# Second Arabic page (A12, 13 Dec 2026, CEO decision 25). Shop prices from local-rates.json "EG" sit above the
# karat tables (A29, 25 Dec); the other dated figures are the reference spot price (Gold Market Signal brief) converted to pounds.
# Egyptian usage: جرام (not غرام), المصنعية, عيار 21 first. Sources opened on 13 Dec 2026: ETA VAT Law 67 of 2016
# (Articles 3 and 10), VAT Executive Regulations (Article 11), Daily News Egypt (10 Aug 2026, stamping),
# Egyptian Streets (4 May 2026), Al Ain (9 Oct 2023, gold pound weight).
SRC_EG_LAW = ("مصلحة الضرائب المصرية: قانون الضريبة على القيمة المضافة رقم 67 لسنة 2016، المادتان 3 و10", "https://eta.gov.eg/sites/default/files/2024-02/Law-english-no.67-2016.pdf.pdf")
SRC_EG_REG = ("مصلحة الضرائب المصرية: اللائحة التنفيذية لقانون الضريبة على القيمة المضافة، المادة 11", "https://eta.gov.eg/sites/default/files/2024-02/VAT-Executive-Regulations-English.pdf")
SRC_EG_STAMP = ("Daily News Egypt: وزارة التموين تطور منظومة دمغ الذهب، 10 أغسطس 2026", "https://www.dailynewsegypt.com/2026/08/10/egypts-supply-ministry-to-upgrade-gold-stamping-systems-with-modern-technology-to-tighten-market-regulation/")
SRC_EG_ST = ("Egyptian Streets: سوق الذهب في مصر، 4 مايو 2026", "https://egyptianstreets.com/2026/05/04/egypts-gold-boom-makes-fakes-harder-to-spot/")
SRC_EG_POUND = ("العين الإخبارية: أنواع الجنيه وأوزانه، 9 أكتوبر 2023", "https://al-ain.com/article/types-of-gold-pounds")


def eg_shop_block():
    """Egyptian shop prices per gram from local-rates.json "EG" (A04 keeps it from the national press), dated, with the
    gold pound. A29, 25 Dec 2026, task 202612250330. Empty when the entry is missing. Labels follow this page's usage."""
    eg, d = _rates("EG")
    g = (eg or {}).get("gold", {})
    if not g or not d:
        return "", None
    when = ar_date(d)
    egp = lambda v: f"{v:,.0f} جنيه"  # noqa: E731
    rows = "".join(f'<tr><th scope="row">عيار {k}</th><td>{egp(g[k])}</td><td>{egp(g[k] * 8)}</td></tr>' for k in ("21", "24", "18", "14") if k in g)
    src = eg.get("source_url", "")
    gp = eg.get("gold_pound")
    pound = (f'<p>وذكر التقرير نفسه سعر جنيه الذهب (8 جرامات عيار 21) عند {egp(gp)}. اسأل المحل عن سعر بيعه للجنيه وسعر شرائه منك في اليوم نفسه.</p>' if gp else "")
    html = (f'<h2 id="eg-shop-rate">سعر جرام الذهب في محلات مصر</h2>'
            f'<p>أسعار الجرام في محلات الذهب المصرية كما نشرتها <a href="{src}" rel="noopener" target="_blank">جريدة اليوم السابع</a> في {when}، رقم واحد لكل عيار. '
            'فاتورة الصائغ تضيف المصنعية وضريبة القيمة المضافة 14% عليها، والمحل يدفع أقل عند الشراء من الزبون، فاسأل هل السعر يشمل المصنعية.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>سعر الذهب في محلات مصر حسب اليوم السابع، {when}</caption><thead><tr><th scope="col">العيار</th><th scope="col">للجرام</th><th scope="col">لـ 8 جرامات</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'{pound}<p>هذا سجل مؤرخ وليس سعرا مباشرا، وقد يتغير السعر بعد {when}. الأرقام أدناه محسوبة من السعر العالمي، ولذلك تختلف عن سعر المحل.</p>')
    return html, ("اليوم السابع: أسعار الذهب في مصر، " + when, src)


def egp_page():
    from registry import REF_FX
    if not ref_has("EGP"):
        return
    rate = REF_FX["rates"]["EGP"]
    gram = lambda k: ref_karat_g(k) * rate  # noqa: E731
    egp = lambda v: f"{v:,.0f} جنيه"  # noqa: E731
    upd = REF["updated"]
    when = f"{ar_date(upd)}، الساعة {upd:%H:%M} بتوقيت UTC"
    g24, g21, g18 = gram(24), gram(21), gram(18)
    pound = g21 * 8
    # Worked example: a 10 g 21K bracelet, example masna'eya EGP 300 per gram, 14% VAT on the masna'eya only.
    w, mk = 10, 300
    ex_gold = w * round(g21)  # from the shown whole-pound gram figure, so the sum adds up on the page (A32, 22 Dec)
    ex_make = w * mk
    ex_vat = round(ex_make * 0.14)
    ex_total = ex_gold + ex_make + ex_vat
    karat_rows = "".join(
        f'<tr><th scope="row">{lab}</th><td>{pur}</td><td>{egp(gram(k))}</td><td>{egp(gram(k) * 8)}</td></tr>'
        for k, lab, pur in ((24, "عيار 24", "99.9%"), (21, "عيار 21", "87.5%"), (18, "عيار 18", "75%")))
    pound_rows = "".join(
        f'<tr><th scope="row">{lab}</th><td>{wt:g} جرام</td><td>{egp(g21 * wt)}</td></tr>'
        for lab, wt in (("جنيه", 8), ("نصف جنيه", 4), ("ربع جنيه", 2)))
    shop_html, shop_src = eg_shop_block()
    shop_sec = f'<section class="band" style="padding-top:clamp(28px,4vw,48px);padding-bottom:0"><div class="wrap prose">{shop_html}</div></section>\n' if shop_html else ""
    faqs = [
        ("كم سعر جرام الذهب عيار 21 اليوم في مصر؟",
         f"حسب آخر سعر مسجل ({when})، قيمة الذهب في جرام عيار 21 هي {egp(g21)}، وهي سعر عيار 24 ({egp(g24)}) مضروبا في 0.875. "
         "سعر البيع في المحل يضيف المصنعية وضريبة القيمة المضافة عليها، وسعر الشراء من الزبون أقل. اللوحة في هذه الصفحة تعرض السعر المباشر."),
        ("كم سعر جرام الذهب عيار 24 اليوم في مصر؟",
         f"حسب آخر سعر مسجل ({when})، قيمة الذهب في جرام عيار 24 هي {egp(g24)}، محسوبة من السعر العالمي للأوقية (31.1035 جرام) بسعر صرف الجنيه. "
         "عيار 24 نقاوته 99.9% ويباع غالبا سبائك وعملات، وسعر المحل يضيف المصنعية وهامش التاجر. قارن أي سعر بهذا الرقم."),
        ("كم سعر جرام الذهب عيار 18 اليوم في مصر؟",
         f"حسب آخر سعر مسجل ({when})، قيمة الذهب في جرام عيار 18 هي {egp(g18)}، وهي سعر عيار 24 ({egp(g24)}) مضروبا في 0.75. "
         "عيار 18 فيه 75% من الذهب الخالص، ويستخدم كثيرا في المشغولات ذات الأحجار والتصميمات الخفيفة. سعر المحل يضيف المصنعية والضريبة عليها، وسعر الشراء من الزبون أقل."),
        ("كم سعر جنيه الذهب اليوم في مصر؟",
         f"جنيه الذهب وزنه 8 جرامات من عيار 21، أي فيه 7 جرامات من الذهب الخالص. بآخر سعر مسجل ({when}) قيمة الذهب فيه نحو {egp(pound)}. "
         "المحل يبيع الجنيه بأعلى من قيمة الذهب فيه ويشتريه بأقل منها، فاسأل عن السعرين."),
        ("هل على الذهب ضريبة قيمة مضافة في مصر؟",
         "على المشغولات الذهبية، تحسب الضريبة على قيمة المصنعية فقط وليس على قيمة الذهب، بحسب المادة 10 من قانون الضريبة على القيمة المضافة رقم 67 لسنة 2016. "
         "وتعرف اللائحة التنفيذية قيمة المصنعية بأنها الفرق بين سعر الجرام المعلن والقيمة الواردة في الفاتورة. السعر العام للضريبة 14%. تأكد من السعر الحالي لدى مصلحة الضرائب المصرية."),
        ("من يدمغ الذهب في مصر؟",
         "مصلحة الدمغة والموازين، بالتنسيق مع وزارة التموين والتجارة الداخلية. يجب فحص الذهب ودمغه رسميا قبل بيعه، والدمغة تبين عيار القطعة."),
        ("لماذا يختلف سعر اللوحة عن سعر محل الذهب؟",
         "اللوحة تحول السعر العالمي للذهب بالدولار إلى الجنيه المصري وتقسمه على الجرامات. لا تشمل المصنعية ولا الضريبة ولا هامش التاجر. "
         "وكل تاجر في مصر يحدد سعر البيع والشراء بنفسه من السعر العالمي وسعر صرف الجنيه، فقارن أي سعر بهذه الأرقام."),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>سعر الذهب اليوم في مصر: عيار 21 و24 و18 بالجنيه</h1>
<p class="lede">حسب آخر سعر مسجل ({when})، قيمة الذهب في جرام عيار 21 هي {egp(g21)}، وعيار 24 {egp(g24)}، وعيار 18 {egp(g18)}، وقيمة الذهب في الجنيه (8 جرامات عيار 21) نحو {egp(pound)}. هذه قيمة الذهب قبل المصنعية والضريبة عليها وهامش التاجر. اللوحة أدناه تعرض السعر المباشر بالجنيه.</p></div></div></section>
{shop_sec}<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>سعر جرام الذهب حسب العيار</h2>
<p>قيمة الذهب في الجرام وفي 8 جرامات (وزن الجنيه) لكل عيار، بآخر سعر مسجل. هذه أرقام مؤرخة للتوضيح وليست سعرا مباشرا.</p>
<div class="tbl-wrap"><table class="tbl"><caption>قيمة الذهب بالجنيه المصري حسب العيار، {ar_date(upd)}</caption><thead><tr><th scope="col">العيار</th><th scope="col">النقاوة</th><th scope="col">للجرام</th><th scope="col">لـ 8 جرامات</th></tr></thead><tbody>{karat_rows}</tbody></table></div>
<p>عيار 21 هو الأكثر تداولا في مصر، ولذلك تذكر معظم الأسعار المحلية به، بحسب <a href="{SRC_EG_ST[1]}" rel="noopener" target="_blank">Egyptian Streets</a>. يليه عيار 18 ثم عيار 24 الذي يكاد يكون خالصا.</p>
</div><div class="prose">
<h2>جنيه الذهب وأجزاؤه</h2>
<p>وزن الجنيه القياسي 8 جرامات من عيار 21، أي فيه 87.5% من الذهب الخالص، ويتداول أيضا نصف الجنيه وربعه، بحسب <a href="{SRC_EG_POUND[1]}" rel="noopener" target="_blank">العين الإخبارية</a>.</p>
<div class="tbl-wrap"><table class="tbl"><caption>قيمة الذهب في الجنيه وأجزائه، {ar_date(upd)}</caption><thead><tr><th scope="col">القطعة</th><th scope="col">الوزن عيار 21</th><th scope="col">قيمة الذهب فيها</th></tr></thead><tbody>{pound_rows}</tbody></table></div>
<p>سعر الجنيه في المحل أعلى من قيمة الذهب فيه بسبب مصنعية السك وهامش التاجر، وسعر شرائه من الزبون أقل منها. اسأل عن السعرين وقارن الفرق بينهما.</p>
</div></div></section>
<section class="band band-cream2"><div class="wrap" style="display:grid;gap:20px">
<div class="sec-head"><div><h2>سعر الذهب العالمي مباشرة بالجنيه المصري</h2><p>السعر الفوري العالمي محولا إلى الجنيه المصري، قبل المصنعية والضريبة وهامش التاجر. هذا ليس سعر المحل.</p></div></div>
{board_ar("EGP", "الجنيه المصري", "جرام")}{chart_ar("EGP")}</div></section>
<section class="band"><div class="wrap two"><div class="prose">
<h2>كيف يتحدد سعر الذهب في مصر</h2>
<p>لا تنشر جهة رسمية سعرا يوميا موحدا للبيع بالتجزئة. يتحرك السعر المحلي مع السعر العالمي ومع سعر صرف الجنيه أمام الدولار، بحسب <a href="{SRC_EG_ST[1]}" rel="noopener" target="_blank">Egyptian Streets</a>. ولذلك قد يتغير سعر الجرام في يوم واحد بسبب الدولار حتى لو ثبت السعر العالمي.</p>
<p>يضيف الصائغ المصنعية على كل جرام فوق سعر الذهب، ويدفع عند الشراء من الزبون أقل من سعر الذهب.</p>
<h2>الدمغة</h2>
<p>يجب فحص الذهب ودمغه رسميا قبل بيعه في مصر. تتولى ذلك مصلحة الدمغة والموازين بالتنسيق مع وزارة التموين والتجارة الداخلية، التي أعلنت في أغسطس 2026 تطوير منظومة الدمغ بتقنيات حديثة حتى تحمل المنتجات الدمغة الرسمية، بحسب <a href="{SRC_EG_STAMP[1]}" rel="noopener" target="_blank">Daily News Egypt</a>. اطلب أن يكتب العيار والوزن في الفاتورة.</p>
<h2>ضريبة القيمة المضافة على المشغولات الذهبية</h2>
<p>تنص المادة 10 من <a href="{SRC_EG_LAW[1]}" rel="noopener" target="_blank">قانون الضريبة على القيمة المضافة رقم 67 لسنة 2016</a> على أن الضريبة على بيع المشغولات الذهبية والفضية والبلاتينية تحسب على قيمة المصنعية. وتعرف المادة 11 من <a href="{SRC_EG_REG[1]}" rel="noopener" target="_blank">اللائحة التنفيذية</a> قيمة المصنعية بأنها الفرق بين سعر الجرام المعلن والقيمة الواردة في الفاتورة. السعر العام للضريبة 14% منذ السنة المالية 2017/2018 (المادة 3). قواعد الضريبة قد تتغير، فتأكد من السعر الحالي لدى مصلحة الضرائب المصرية.</p>
<h2>مثال: إسورة عيار 21 وزنها 10 جرامات</h2>
<p>بقيمة {egp(g21)} لجرام عيار 21، تساوي 10 جرامات {egp(ex_gold)}. لو كانت المصنعية على سبيل المثال {mk} جنيه للجرام، أي {egp(ex_make)}، تحسب الضريبة 14% على المصنعية فقط، أي {egp(ex_vat)}، وليس على الفاتورة كلها. المجموع {egp(ex_total)}.</p>
<div class="callout"><p class="mb0"><b>أسعار المثال:</b> هذه الأرقام مثال بسعر {ar_date(upd)} للتوضيح فقط. المصنعية تختلف حسب المحل والتصميم، فاسأل عنها بالجنيه للجرام وقارنها للقطعة نفسها. لحساب فاتورتك استخدم <a href="/tools/jewellery-price-calculator/">حاسبة سعر المجوهرات</a> (بالإنجليزية).</p></div>
</div><div><h2 style="margin-bottom:12px">أسئلة شائعة</h2>{faq_html(faqs)}</div></div></section>
<section class="band band-cream2"><div class="wrap prose">
<h2>اقرأ أيضا</h2>
<ul>
<li><a href="/gold-price/egp/">Gold price in Egypt</a>: النسخة الإنجليزية من هذه الصفحة (بالإنجليزية).</li>
<li><a href="/guides/how-to-buy-gold-in-egypt/">How to buy gold in Egypt</a>: العيارات والدمغة والمصنعية (بالإنجليزية).</li>
<li><a href="/guides/21k-gold-explained/">21K gold explained</a>: كل شيء عن عيار 21 (بالإنجليزية).</li>
<li><a href="/guides/gold-making-charges-explained/">Making charges explained</a>: كيف تحسب المصنعية وتقارنها (بالإنجليزية).</li>
<li><a href="/ar/gold-price/aed/">سعر الذهب اليوم في دبي والإمارات</a>.</li>
<li><a href="/ar/gold-price/sar/">سعر الذهب اليوم في السعودية</a>.</li>
<li><a href="/tools/zakat-on-gold-calculator/">حاسبة زكاة الذهب</a>: النصاب و2.5% مع كل خطوة (بالإنجليزية).</li>
</ul>
{sources_html([SRC_EG_LAW, SRC_EG_REG, SRC_EG_STAMP, SRC_EG_ST, SRC_EG_POUND] + ([shop_src] if shop_src else []))}
<p class="small muted">Gold Tally International لا تتوقع الأسعار ولا تنصح أحدا بالشراء أو البيع. الأرقام هنا للمعلومات فقط.</p>
</div></section>'''
    title = "سعر الذهب اليوم في مصر: عيار 21 و24 و18 للجرام"
    # Dated figures first in the snippet (A12, 20 Dec, task 202612190535): 21, 18 and 24 karat per gram, rebuilt each build.
    desc = (f"سعر الذهب في مصر ({ar_date(upd)}): جرام عيار 21 {egp(g21)}، وعيار 18 {egp(g18)}، وعيار 24 {egp(g24)}، "
            "مع جنيه الذهب والمصنعية والدمغة والسعر العالمي المباشر.")
    web = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": DOMAIN + "/ar/gold-price/egp/", "inLanguage": "ar",
           "description": desc, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/ar/gold-price/egp/", title, desc, body, schema=[web, faq_ld(faqs)],
         crumbs=[(None, "سعر الذهب في مصر")], nav="price", priority="0.9", lang="ar", alt_of="/gold-price/egp/")


egp_page()


# ---------------------------------------------------------------- /ar/gold-price/sar/
# Third Arabic page (A12, 21 Dec 2026, task 202612210245 from A32). Saudi Arabia has no national body that publishes a
# daily retail gold rate, so the dated figures are the reference spot price converted at the 3.75 peg (as on /gold-price/sar/),
# and the page never speaks of an "official rate". Saudi usage: جرام, المصنعية, عيار 21 first, ريال.
# Sources are the ones already cited on /gold-price/sar/, the Saudi buying guide, 21K explained and the Saudi customs guide.
SRC_SA_ZATCA = ("هيئة الزكاة والضريبة والجمارك: دليل قطاع المعادن الاستثمارية وفق أحكام ضريبة القيمة المضافة، الإصدار الثاني، مايو 2026", "https://zatca.gov.sa/en/HelpCenter/guidelines/Documents/Guideline-For-the-Investment-Metals-Sector-under-VAT-Provisions.pdf")
SRC_SA_REG = ("اللائحة التنفيذية لنظام المعادن الثمينة والأحجار الكريمة، القرار الوزاري رقم 74 لسنة 2025، المادتان 3 و4", "https://qanoniah.com/en/File/R3BwpVm2vnpwrAP71AgM0bXra-Implementing-Regulation-of-the-Law-of-Precious-Metals-and-Gemstones")
SRC_SA_MC = ("وزارة التجارة: تعديلات نظام المعادن الثمينة والأحجار الكريمة النافذة من 11 أكتوبر 2025", "https://mc.gov.sa/en/mediacenter/News/Pages/16-10-25-02.aspx")
SRC_SA_DECL = ("هيئة الزكاة والضريبة والجمارك: إقرار المسافرين عن النقد والذهب والمعادن الثمينة والمجوهرات", "https://zatca.gov.sa/en/RulesRegulations/Taxes/Pages/customs-individual/Travel-pages/declare.aspx")


def sar_page():
    from registry import REF_FX
    if not ref_has("SAR"):
        return
    rate = REF_FX["rates"]["SAR"]
    gram = lambda k: ref_karat_g(k) * rate  # noqa: E731
    sar = lambda v, dp=2: f"{v:,.{dp}f} ريال"  # noqa: E731
    upd = REF["updated"]
    when = f"{ar_date(upd)}، الساعة {upd:%H:%M} بتوقيت UTC"
    g24, g22, g21, g18 = gram(24), gram(22), gram(21), gram(18)
    # Worked example (same as /gold-price/sar/): a 20 g 21K bracelet, example making charge SAR 20 per gram, 15% VAT on gold and making charge.
    w, mk = 20, 20
    ex_gold = w * round(g21, 2)  # from the shown gram figure, so the sum adds up on the page (A32, 22 Dec)
    ex_make = w * mk
    ex_vat = round((ex_gold + ex_make) * 0.15, 2)
    ex_total = ex_gold + ex_make + ex_vat
    karat_rows = "".join(
        f'<tr><th scope="row">{lab}</th><td>{mark}</td><td>{sar(gram(k))}</td><td>{sar(gram(k) * 10)}</td><td>{sar(gram(k) * OZT_G)}</td></tr>'
        for k, lab, mark in ((21, "عيار 21", "875"), (22, "عيار 22", "916"), (24, "عيار 24", "999.9"), (18, "عيار 18", "750")))
    faqs = [
        ("كم سعر جرام الذهب عيار 21 اليوم في السعودية؟",
         f"حسب آخر سعر مسجل ({when})، قيمة الذهب في جرام عيار 21 هي {sar(g21)}، و{sar(g21 * 10)} لكل 10 جرامات. "
         "هذه قيمة الذهب فقط، وهي سعر عيار 24 مضروبا في 0.875. المحل يضيف المصنعية وضريبة القيمة المضافة 15%، فسعر البيع أعلى، وسعر الشراء من الزبون أقل."),
        ("كم سعر جرام الذهب عيار 24 اليوم في السعودية؟",
         f"حسب آخر سعر مسجل ({when})، قيمة الذهب في جرام عيار 24 هي {sar(g24)}، محسوبة من السعر العالمي للأونصة (31.1035 جرام) بسعر صرف 3.75 ريال للدولار. "
         "عيار 24 يباع غالبا سبائك وعملات، وما كان منها للاستثمار بنقاوة 99% أو أكثر يخضع لنسبة صفر من ضريبة القيمة المضافة وفق دليل الهيئة."),
        ("كم سعر جرام الذهب عيار 18 وعيار 22 اليوم في السعودية؟",
         f"حسب آخر سعر مسجل ({when})، قيمة الذهب في جرام عيار 18 هي {sar(g18)} (سعر عيار 24 مضروبا في 0.75)، وفي جرام عيار 22 {sar(g22)}. "
         "سعر المحل يضيف المصنعية وضريبة القيمة المضافة 15%."),
        ("هل على الذهب ضريبة قيمة مضافة في السعودية؟",
         "نعم على المجوهرات: 15% على قيمة الذهب والمصنعية معا. أما الذهب الاستثماري بنقاوة 99% أو أكثر، بشكل قابل للتداول في سوق السبائك الدولية مثل السبائك والعملات المسكوكة، فيخضع لنسبة صفر "
         "وفق دليل قطاع المعادن الاستثمارية الصادر عن هيئة الزكاة والضريبة والجمارك (الإصدار الثاني، مايو 2026). المجوهرات لا تعد معدنا استثماريا حتى لو كان الذهب مكونها الرئيسي."),
        ("من يحدد سعر الذهب في السعودية؟",
         "لا توجد جهة وطنية تنشر سعرا يوميا موحدا للبيع بالتجزئة. كل محل يحدد سعر الجرام لكل عيار من السعر العالمي للذهب بالدولار، والريال مربوط بالدولار عند 3.75، "
         "ثم يضيف المصنعية وهامشه. لذلك قارن سعر أي محل بأرقام هذه الصفحة واطلب المصنعية رقما منفصلا."),
        ("ما العيارات المسموح بها للمشغولات الذهبية في السعودية؟",
         "تحدد المادة 3 من اللائحة التنفيذية لنظام المعادن الثمينة والأحجار الكريمة أربعة عيارات للمشغولات الذهبية: عيار 24 (999.9) وعيار 22 (916) وعيار 21 (875) وعيار 18 (750). "
         "وعيار 14 ليس منها. ويجب أن تحمل القطعة دمغة المملكة وعلامة مسجلة وعيارها (المادة 4)."),
        ("ماذا أحتاج عند بيع الذهب لمحل في السعودية؟",
         "منذ تعديلات النظام النافذة في 11 أكتوبر 2025، يجب على المحل الذي يشتري الذهب من فرد أن يصدر فاتورة خاصة تذكر اسم البائع ورقم هويته وجنسيته، فخذ هويتك معك. "
         "وتساعدك فاتورة الشراء الأصلية في إثبات الوزن والعيار."),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>سعر الذهب اليوم في السعودية: عيار 21 و22 و24 و18 بالريال</h1>
<p class="lede">حسب آخر سعر مسجل ({when})، قيمة الذهب في جرام عيار 21 هي {sar(g21)}، وعيار 24 {sar(g24)}، وعيار 22 {sar(g22)}، وعيار 18 {sar(g18)}. هذه قيمة الذهب قبل المصنعية وضريبة القيمة المضافة 15% وهامش المحل. اللوحة أدناه تعرض السعر المباشر بالريال.</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>سعر جرام الذهب حسب العيار</h2>
<p>قيمة الذهب في الجرام وفي 10 جرامات وفي الأونصة لكل عيار، بآخر سعر مسجل وبسعر صرف 3.75 ريال للدولار. هذه أرقام مؤرخة للتوضيح وليست سعر محل.</p>
<div class="tbl-wrap"><table class="tbl"><caption>قيمة الذهب بالريال السعودي حسب العيار، {ar_date(upd)}</caption><thead><tr><th scope="col">العيار</th><th scope="col">الدمغة</th><th scope="col">للجرام</th><th scope="col">لـ 10 جرامات</th><th scope="col">للأونصة</th></tr></thead><tbody>{karat_rows}</tbody></table></div>
<p>عيار 21 هو الأكثر انتشارا في مجوهرات السعودية، ويليه عيار 18 وعيار 22، أما السبائك والعملات فهي غالبا عيار 24. كل محل يعلن سعرا مستقلا لجرام كل عيار، فلا تقارن سعر عيار 21 بسعر عيار 24 مباشرة.</p>
</div><div class="prose">
<h2>كيف يتحدد سعر الذهب في السعودية</h2>
<p>لا توجد جهة وطنية تنشر سعرا يوميا موحدا للذهب بالتجزئة. يحسب كل محل سعر الجرام من السعر العالمي بالدولار. ولأن الريال مربوط بالدولار عند 3.75، يتحرك سعر الجرام بالريال مع السعر العالمي وحده تقريبا، دون أثر لسعر الصرف.</p>
<p>سعر البيع في المحل يساوي الوزن مضروبا في سعر جرام العيار، مضافا إليه المصنعية، ثم ضريبة القيمة المضافة 15% على المجموع. والمحل يشتري الذهب المستعمل بأقل من قيمته في اللوحة.</p>
</div></div></section>
<section class="band band-cream2"><div class="wrap" style="display:grid;gap:20px">
<div class="sec-head"><div><h2>سعر الذهب العالمي مباشرة بالريال السعودي</h2><p>السعر الفوري العالمي محولا إلى الريال، قبل المصنعية والضريبة وهامش المحل. هذا ليس سعر المحل.</p></div></div>
{board_ar("SAR", "الريال السعودي", "جرام")}{chart_ar("SAR")}</div></section>
<section class="band"><div class="wrap two"><div class="prose">
<h2>ضريبة القيمة المضافة على الذهب</h2>
<p>تفرض ضريبة القيمة المضافة بنسبة 15% على المجوهرات الذهبية، وتحسب على قيمة الذهب والمصنعية معا. وبحسب <a href="{SRC_SA_ZATCA[1]}" rel="noopener" target="_blank">دليل قطاع المعادن الاستثمارية</a> الصادر عن هيئة الزكاة والضريبة والجمارك (الإصدار الثاني، مايو 2026)، يخضع لنسبة صفر الذهب المورد للاستثمار بنقاوة لا تقل عن 99% وبشكل قابل للتداول في سوق السبائك الدولية، مثل السبائك والرقائق والعملات المسكوكة. المجوهرات لا تعد معدنا استثماريا حتى لو كان الذهب مكونها الرئيسي. والنسخة العربية من الدليل هي المعتمدة، فتأكد من الإصدار الحالي قبل الاعتماد على النسبة الصفرية.</p>
<h2>العيارات والدمغة</h2>
<p>تحدد المادة 3 من <a href="{SRC_SA_REG[1]}" rel="noopener" target="_blank">اللائحة التنفيذية لنظام المعادن الثمينة والأحجار الكريمة</a> أربعة عيارات قانونية للمشغولات الذهبية: 999.9 لعيار 24، و916 لعيار 22، و875 لعيار 21، و750 لعيار 18. وتشترط المادة 4 أن تحمل القطعة دمغة المملكة وعلامة تجارية مسجلة وعيارها، وتقبل الدمغة الأجنبية إذا بينت عيارا قانونيا.</p>
<p>وبحسب <a href="{SRC_SA_MC[1]}" rel="noopener" target="_blank">وزارة التجارة</a>، ألغت تعديلات النظام النافذة في 11 أكتوبر 2025 التفاوت المسموح به في العيار الذي كان يصل إلى أربعة قراريط، وألزمت المحل الذي يشتري الذهب من فرد بإصدار فاتورة خاصة تذكر اسم البائع ورقم هويته وجنسيته. ويجب أن يذكر الإعلان نوع القطعة ووزنها وعيارها وسعرها.</p>
<h2>الفاتورة</h2>
<p>اطلب فاتورة ضريبية إلكترونية تذكر اسم المحل ورقمه الضريبي، ولكل قطعة الوزن والعيار وسعر الجرام والمصنعية والضريبة في سطور منفصلة. احتفظ بها لأي شكوى في العيار وعند البيع لاحقا.</p>
<h2>مثال: إسورة عيار 21 وزنها 20 جراما</h2>
<p>بقيمة {sar(g21)} لجرام عيار 21، تساوي 20 جراما {sar(ex_gold)}. لو كانت المصنعية على سبيل المثال {mk} ريالا للجرام، أي {sar(ex_make)}، تحسب الضريبة 15% على الذهب والمصنعية معا، أي {sar(ex_vat)}. المجموع {sar(ex_total)}.</p>
<div class="callout"><p class="mb0"><b>أسعار المثال:</b> هذه الأرقام مثال بسعر {ar_date(upd)} للتوضيح فقط، وليست عرض سعر من محل. المصنعية تختلف حسب المحل والتصميم، فاسأل عنها بالريال للجرام وقارنها للقطعة نفسها. لحساب فاتورتك استخدم <a href="/tools/jewellery-price-calculator/">حاسبة سعر المجوهرات</a> (بالإنجليزية).</p></div>
<h2>السفر بالذهب</h2>
<p>على المسافر القادم إلى المملكة أو المغادر منها أن يقر لدى الجمارك بما معه من نقد والذهب ومعادن ثمينة ومجوهرات إذا بلغت قيمتها معا 40,000 ريال أو أكثر، بما فيها المجوهرات التي يلبسها، بحسب <a href="{SRC_SA_DECL[1]}" rel="noopener" target="_blank">هيئة الزكاة والضريبة والجمارك</a>. وكان الحد 60,000 ريال حتى يونيو 2026.</p>
</div><div><h2 style="margin-bottom:12px">أسئلة شائعة</h2>{faq_html(faqs)}</div></div></section>
<section class="band band-cream2"><div class="wrap prose">
<h2>اقرأ أيضا</h2>
<ul>
<li><a href="/gold-price/sar/">Gold price in Saudi Arabia</a>: النسخة الإنجليزية من هذه الصفحة (بالإنجليزية).</li>
<li><a href="/guides/how-to-buy-gold-in-saudi-arabia/">Buying gold in Saudi Arabia</a>: الضريبة والدمغة والفاتورة بالتفصيل (بالإنجليزية).</li>
<li><a href="/guides/leaving-saudi-arabia-with-gold/">Leaving Saudi Arabia with gold</a>: الإقرار الجمركي والنماذج والغرامات (بالإنجليزية).</li>
<li><a href="/guides/21k-gold-explained/">21K gold explained</a>: كل شيء عن عيار 21 (بالإنجليزية).</li>
<li><a href="/guides/gold-making-charges-explained/">Making charges explained</a>: كيف تحسب المصنعية وتقارنها (بالإنجليزية).</li>
<li><a href="/ar/gold-price/aed/">سعر الذهب اليوم في دبي والإمارات</a> و<a href="/ar/gold-price/egp/">سعر الذهب اليوم في مصر</a>.</li>
<li><a href="/tools/zakat-on-gold-calculator/">حاسبة زكاة الذهب</a>: النصاب و2.5% مع كل خطوة (بالإنجليزية).</li>
</ul>
{sources_html([SRC_SA_ZATCA, SRC_SA_REG, SRC_SA_MC, SRC_SA_DECL])}
<p class="small muted">Gold Tally International لا تتوقع الأسعار ولا تنصح أحدا بالشراء أو البيع. الأرقام هنا للمعلومات فقط.</p>
</div></section>'''
    title = "سعر الذهب اليوم في السعودية: عيار 21 و22 و24 للجرام"
    desc = (f"سعر الذهب في السعودية ({ar_date(upd)}): جرام عيار 21 {sar(g21, 0)}، وعيار 22 {sar(g22, 0)}، وعيار 24 {sar(g24, 0)}، "
            "مع ضريبة 15% والمصنعية والدمغة والسعر المباشر.")
    web = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": DOMAIN + "/ar/gold-price/sar/", "inLanguage": "ar",
           "description": desc, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/ar/gold-price/sar/", title, desc, body, schema=[web, faq_ld(faqs)],
         crumbs=[(None, "سعر الذهب في السعودية")], nav="price", priority="0.9", lang="ar", alt_of="/gold-price/sar/")


sar_page()
