"""Hindi (hi) language versions (A12, Localisation Specialist). Framework: build/locales.py.

First Hindi page: /hi/gold-price/inr/, the Hindi version of /gold-price/inr/ (CEO decision 25, task 202612111733).
Owner's rule: the word "Gold" stays in English inside every language ("आज Gold का भाव"), titles and descriptions included.
Indian Hindi sites print rates in Western digits with lakh grouping (₹1,26,180), so figures follow that.
Shop figures: src/static/data/local-rates.json "IN" (India Bullion and Jewellers Association, kept by A04).
Duty, GST and hallmark facts mirror the English pages /gold-price/inr/ and /guides/check-bis-hallmark-huid/ and carry
their sources (Business Today and Khaleej Times 13 May 2026, CBIC, Ministry of Consumer Affairs via PIB, March 2023).
"""
import json, os, datetime
from registry import page, DOMAIN, ORG_REF, REF, ref_stamp, ref_karat_g, ref_has, money_ref, OZT_G, TOLA_G
from locales import group_south_asian
import ui

HERE = os.path.dirname(__file__)
HI_MONTHS = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]

SRC_IBJA = ("इंडिया बुलियन एंड ज्वैलर्स एसोसिएशन (IBJA): रोज़ के रेट", "https://www.ibjarates.com/")
SRC_DUTY_BT = ("Business Today: Gold और चांदी पर आयात शुल्क 15%, 13 मई 2026", "https://www.businesstoday.in/latest/economy/story/india-hikes-gold-silver-import-duty-to-15-to-curb-imports-but-industry-warns-grey-marketers-may-531170-2026-05-13")
SRC_DUTY_KT = ("Khaleej Times: भारत ने Gold और चांदी पर आयात शुल्क बढ़ाया, 13 मई 2026", "https://www.khaleejtimes.com/business/markets/indian-gold-silver-futures-jump-import-tariffs-raised")
SRC_CBIC = ("केंद्रीय अप्रत्यक्ष कर और सीमा शुल्क बोर्ड (CBIC)", "https://www.cbic.gov.in/")
SRC_PIB = ("उपभोक्ता मामले मंत्रालय, PIB प्रेस विज्ञप्ति: 1 अप्रैल 2023 से HUID के बिना हॉलमार्क वाले गहने नहीं बिकेंगे", "https://pib.gov.in/PressReleasePage.aspx?PRID=1904262")


def hi_date(d):
    return f"{d.day} {HI_MONTHS[d.month - 1]} {d.year}"


def rs(v):
    return "₹" + group_south_asian(v)


def _rates(code):
    try:
        r = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "local-rates.json"), encoding="utf-8"))[code]
        return r, datetime.date.fromisoformat(r["announced"])
    except Exception:
        return None, None


IN, IN_DATE = _rates("IN")


def faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "hi", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def sources_html(items):
    lis = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{lab}</a></li>' for lab, u in items)
    return f'<h2 id="sources">स्रोत</h2><ol class="sources">{lis}</ol>'


def board_hi(fixed="INR", curname="Indian rupee"):
    """The live price board (same data hooks as ui.board) with Hindi labels."""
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
    return f'''<section class="board" data-board="full" data-fixed-cur="{fixed}" aria-label="Gold का लाइव भाव">
<div class="board-art">{{BOARD_ART}}</div>
<div class="board-top"><div class="board-lbl">अंतरराष्ट्रीय बाज़ार में Gold का भाव, प्रति ट्रॉय औंस (<span data-o="curname">{curname}</span>)</div>
<div class="board-oz" data-o="oz">{oz}</div><div data-o="change"></div></div>
<div class="board-units"><div><span>प्रति ग्राम</span><b data-o="g">{g}</b></div><div><span>प्रति तोला</span><b data-o="tola">{tola}</b></div><div><span>प्रति किलो</span><b data-o="kg">{kg}</b></div></div>
<div class="tbl-scroll" style="overflow-x:auto"><table><caption class="sr">कैरेट के हिसाब से Gold का भाव</caption><thead><tr><th scope=col>कैरेट</th><th scope=col>प्रति ग्राम</th><th scope=col>प्रति 10 ग्राम</th><th scope=col>प्रति तोला</th><th scope=col>प्रति औंस</th><th scope=col>प्रति किलो</th></tr></thead><tbody data-o="rows">{rows}</tbody></table></div>
<div class="board-foot dark"><div class="stamp" data-stamp>{ref_stamp()}</div></div>
</section>'''


def chart_hi(fixed="INR"):
    return f'''<div class="card chart-card">
<div class="chart-bar"><div><h3>भाव का इतिहास</h3><p class="muted small mb0"><span data-o="rangechg"></span>. <span data-o="chartnote"></span></p></div>
<div style="display:flex;gap:8px;flex-wrap:wrap"><div class="pills" role="group" aria-label="अवधि"><button type="button" data-range="30" aria-pressed="false">1 महीना</button><button type="button" data-range="90" aria-pressed="true">3 महीने</button><button type="button" data-range="182" aria-pressed="false">6 महीने</button><button type="button" data-range="365" aria-pressed="false">1 साल</button><button type="button" data-range="1826" aria-pressed="false">5 साल</button></div>
<div class="pills" role="group" aria-label="इकाई"><button type="button" data-unit="oz" aria-pressed="true">oz</button><button type="button" data-unit="g" aria-pressed="false">g</button></div></div></div>
<div class="fig" data-chart data-fixed-cur="{fixed}"><svg role="img" aria-label="Gold के भाव के इतिहास का चार्ट"></svg><div class="chart-tip" hidden></div></div>
</div>'''


# ---------------------------------------------------------------- /hi/gold-price/inr/
def inr_page():
    if not IN or "24" not in IN.get("gold", {}):
        return
    when = hi_date(IN_DATE)
    gold = IN["gold"]
    g24 = gold["24"]
    # Grades IBJA did not publish in our record are worked from its 24K rate and labelled as calculated.
    share = {"24": 1.0, "22": 0.916, "18": 0.75, "14": 0.585}
    grams = {k: gold.get(k) or g24 * f for k, f in share.items()}
    announced = {k for k in share if k in gold}
    mark = {"24": "999", "22": "916", "18": "750", "14": "585"}
    c22 = "" if "22" in announced else " (24 कैरेट के रेट से गणना)"
    rows = "".join(
        f'<tr><th scope="row">{k} कैरेट ({mark[k]})</th><td>{rs(grams[k])}</td><td>{rs(grams[k] * 10)}</td>'
        f'<td>{"IBJA द्वारा जारी" if k in announced else "गणना"}</td></tr>'
        for k in ("24", "22", "18", "14"))
    # Worked example: 10 g of 22K, example making charge 10% of the gold value (labelled as an example), then 3% GST on the whole bill.
    ex_gold = grams["22"] * 10
    ex_make = ex_gold * 0.10
    ex_gst = (ex_gold + ex_make) * 0.03
    unit_rows = "".join(f'<tr><th scope="row">{lab}</th><td>{val}</td></tr>' for lab, val in (
        ("1 ग्राम", "1 ग्राम"),
        ("10 ग्राम", "10 ग्राम (भारत में भाव आम तौर पर इसी पर बताया जाता है)"),
        ("1 तोला", "11.6638 ग्राम"),
        ("1 ट्रॉय औंस", "31.1035 ग्राम"),
        ("1 किलो", "1,000 ग्राम"),
    ))
    faqs = [
        ("आज 10 ग्राम Gold का भाव क्या है?",
         f"IBJA के {when} के रेट के अनुसार 24 कैरेट (999) Gold {rs(g24 * 10)} प्रति 10 ग्राम ({rs(g24)} प्रति ग्राम) और 22 कैरेट (916) {rs(grams['22'] * 10)} प्रति 10 ग्राम{c22} है। "
         "यह रेट 3% GST और मेकिंग चार्ज से पहले का है। IBJA हर कारोबारी दिन नया रेट जारी करता है, इसलिए खरीदने से पहले ibjarates.com या अपने ज्वैलर से आज का रेट पूछ लें।"),
        ("22 कैरेट और 24 कैरेट Gold में क्या फ़र्क है?",
         "24 कैरेट Gold 99.9% शुद्ध होता है और उस पर 999 लिखा होता है। 22 कैरेट में 91.6% शुद्ध Gold होता है, इसलिए उसे 916 कहते हैं। गहने ज़्यादातर 22 कैरेट में बनते हैं, क्योंकि 24 कैरेट बहुत नरम होता है। "
         "22 कैरेट का भाव निकालने के लिए 24 कैरेट के भाव को 0.916 से गुणा करें, 18 कैरेट के लिए 0.75 से और 14 कैरेट के लिए 0.585 से।"),
        ("क्या मेकिंग चार्ज पर भी GST लगता है?",
         "हाँ। Gold के गहनों पर 3% GST पूरे बिल पर लगता है, यानी Gold की कीमत और मेकिंग चार्ज दोनों पर। ड्यूटी और GST की दरें बजट और अधिसूचनाओं के साथ बदल सकती हैं, इसलिए मौजूदा दर CBIC से जांच लें।"),
        ("भारत में Gold पर आयात शुल्क कितना है?",
         "13 मई 2026 से 15%: 10% बेसिक कस्टम ड्यूटी और 5% कृषि अवसंरचना और विकास उपकर (AIDC)। इससे पहले यह 6% था। यह बदलाव 12 मई 2026 की कस्टम अधिसूचना 15/2026 और 16/2026 से हुआ। मौजूदा दर CBIC से जांच लें।"),
        ("इस पेज का लाइव भाव ज्वैलर के रेट से कम क्यों है?",
         "लाइव बोर्ड अंतरराष्ट्रीय बाज़ार में डॉलर में Gold के भाव को रुपये में बदलकर ग्राम और तोले पर बांटता है। इसमें आयात शुल्क, GST और डीलर का मार्जिन शामिल नहीं है, इसलिए यह IBJA रेट से नीचे रहता है। "
         "दुकान के भाव के लिए IBJA रेट और दुनिया के बाज़ार की दिशा देखने के लिए बोर्ड का इस्तेमाल करें।"),
        ("HUID क्या है और इसे कैसे जांचें?",
         "HUID छह अंकों और अक्षरों का एक कोड है, जो हर हॉलमार्क वाले गहने पर अलग होता है। उपभोक्ता मामले मंत्रालय के अनुसार 1 अप्रैल 2023 से अनिवार्य हॉलमार्किंग वाले ज़िलों में हॉलमार्क वाले गहने HUID के बिना नहीं बेचे जा सकते। "
         "आज के हॉलमार्क में तीन निशान होते हैं: BIS लोगो, शुद्धता (जैसे 22K916) और HUID। HUID को BIS Care ऐप में डालकर गहने की शुद्धता और जांच केंद्र देखा जा सकता है।"),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>आज Gold का भाव भारत में: 24 और 22 कैरेट, 10 ग्राम और 1 ग्राम</h1>
<p class="lede"><strong>इंडिया बुलियन एंड ज्वैलर्स एसोसिएशन (IBJA) के {when} के रेट के अनुसार 24 कैरेट (999) Gold {rs(g24 * 10)} प्रति 10 ग्राम ({rs(g24)} प्रति ग्राम) है, और 22 कैरेट (916) {rs(grams['22'] * 10)} प्रति 10 ग्राम{c22}।</strong> इसी दिन 18 कैरेट {rs(grams['18'] * 10)} और 14 कैरेट {rs(grams['14'] * 10)} प्रति 10 ग्राम रहा। ये भाव 3% GST और मेकिंग चार्ज से पहले के हैं। नीचे रुपये में अंतरराष्ट्रीय बाज़ार का लाइव भाव भी है।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2 id="ibja-rate">IBJA रेट: प्रति ग्राम और प्रति 10 ग्राम</h2>
<p>{when} के IBJA क्लोज़िंग रेट, 3% GST और मेकिंग चार्ज के बिना। प्रति 10 ग्राम का भाव प्रति ग्राम रेट को 10 से गुणा करके निकाला गया है। IBJA शनिवार, रविवार और एक्सचेंज की छुट्टियों पर रेट जारी नहीं करता। स्रोत: <a href="{IN.get("source_url", "")}" rel="noopener" target="_blank">IBJA रेट, TimesBull की रिपोर्ट</a> और <a href="{SRC_IBJA[1]}" rel="noopener" target="_blank">ibjarates.com</a>।</p>
<div class="tbl-wrap"><table class="tbl"><caption>भारत में Gold का IBJA रेट, {when}</caption><thead><tr><th scope="col">कैरेट</th><th scope="col">प्रति ग्राम</th><th scope="col">प्रति 10 ग्राम</th><th scope="col">रेट का प्रकार</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>यह तारीख वाला रिकॉर्ड है, लाइव भाव नहीं। हो सकता है {when} के बाद नया रेट जारी हो चुका हो। ज़्यादातर ज्वैलर IBJA रेट से शुरू करके अपना मार्जिन जोड़ते हैं, इसलिए शहर और दुकान के हिसाब से भाव थोड़ा अलग होता है। जिस कैरेट का गहना खरीद रहे हैं, उसी का भाव पूछें।</p>
</div><div class="prose">
<h2>वज़न की इकाइयाँ और कैरेट</h2>
<p>भारत में Gold का भाव आम तौर पर 10 ग्राम पर बताया जाता है, और बिल में वज़न ग्राम में लिखा जाता है।</p>
<div class="tbl-wrap"><table class="tbl"><caption>Gold के वज़न की इकाइयाँ</caption><thead><tr><th scope="col">इकाई</th><th scope="col">ग्राम में</th></tr></thead><tbody>{unit_rows}</tbody></table></div>
<div class="tbl-wrap"><table class="tbl"><caption>कैरेट और शुद्ध Gold</caption><thead><tr><th scope="col">कैरेट</th><th scope="col">शुद्ध Gold</th><th scope="col">हॉलमार्क</th></tr></thead><tbody>
<tr><th scope="row">24 कैरेट</th><td>99.9%</td><td>999</td></tr>
<tr><th scope="row">22 कैरेट</th><td>91.6%</td><td>22K916</td></tr>
<tr><th scope="row">18 कैरेट</th><td>75%</td><td>18K750</td></tr>
<tr><th scope="row">14 कैरेट</th><td>58.5%</td><td>14K585</td></tr>
</tbody></table></div>
<p>916 का मतलब और उसकी कीमत समझने के लिए <a href="/guides/what-is-916-gold/">What is 916 gold</a>, और हॉलमार्क जांचने के लिए <a href="/guides/check-bis-hallmark-huid/">How to check a BIS hallmark and HUID</a> देखें (अंग्रेज़ी में)।</p>
</div></div></section>
<section class="band band-cream2"><div class="wrap" style="display:grid;gap:20px">
<div class="sec-head"><div><h2>रुपये में Gold का लाइव अंतरराष्ट्रीय भाव</h2><p>अंतरराष्ट्रीय स्पॉट भाव भारतीय रुपये में, आयात शुल्क, GST, मेकिंग चार्ज और डीलर के मार्जिन के बिना। यह दुकान का भाव नहीं है।</p></div></div>
{board_hi()}{chart_hi()}</div></section>
<section class="band"><div class="wrap two"><div class="prose">
<h2>भारत में Gold का भाव कैसे बनता है</h2>
<p>भारत का भाव परतों में बनता है: पहले अंतरराष्ट्रीय भाव रुपये में बदला जाता है, फिर उसमें आयात शुल्क जुड़ता है, जिससे बुलियन रेट बनता है। उसके बाद मेकिंग चार्ज और आख़िर में GST जुड़ता है। IBJA हर कारोबारी दिन 999, 995, 916, 750 और 585 Gold के लिए सुबह और शाम के रेट जारी करता है, और ज़्यादातर ज्वैलर इसी को आधार मानते हैं।</p>
<p>13 मई 2026 से Gold पर आयात शुल्क 15% है: 10% बेसिक कस्टम ड्यूटी और 5% कृषि अवसंरचना और विकास उपकर (AIDC)। इससे पहले यह 6% था (<a href="{SRC_DUTY_BT[1]}" rel="noopener" target="_blank">Business Today</a>, <a href="{SRC_DUTY_KT[1]}" rel="noopener" target="_blank">Khaleej Times</a>, 13 मई 2026)। विदेश से Gold लाने वाले यात्रियों के नियम <a href="/guides/bringing-gold-to-india-from-abroad/">How much gold can you bring to India</a> में हैं (अंग्रेज़ी में)।</p>
<h2>GST और हॉलमार्क</h2>
<p>Gold के गहनों पर GST 3% है, और यह पूरे बिल पर लगता है, मेकिंग चार्ज समेत। दरें बजट और अधिसूचनाओं के साथ बदल सकती हैं, इसलिए मौजूदा दर <a href="{SRC_CBIC[1]}" rel="noopener" target="_blank">CBIC</a> से जांच लें।</p>
<p>उपभोक्ता मामले मंत्रालय के अनुसार 1 अप्रैल 2023 से अनिवार्य हॉलमार्किंग वाले ज़िलों में हॉलमार्क वाले गहने छह अंकों के HUID के बिना नहीं बेचे जा सकते (<a href="{SRC_PIB[1]}" rel="noopener" target="_blank">PIB, मार्च 2023</a>)। गहने पर BIS लोगो, शुद्धता (जैसे 22K916) और HUID देखें, और बिल पर कैरेट, वज़न, Gold का रेट और मेकिंग चार्ज अलग-अलग लिखवाएं।</p>
<h2>उदाहरण: 22 कैरेट का 10 ग्राम का गहना</h2>
<p>{when} के IBJA रेट पर 22 कैरेट Gold {rs(grams['22'])} प्रति ग्राम{c22} है, इसलिए 10 ग्राम में Gold की कीमत {rs(ex_gold)} होती है। अगर मेकिंग चार्ज उदाहरण के लिए Gold की कीमत का 10% यानी {rs(ex_make)} हो, तो दोनों मिलकर {rs(ex_gold + ex_make)} होते हैं। इस पूरी रकम पर 3% GST {rs(ex_gst)} जुड़कर बिल लगभग {rs(ex_gold + ex_make + ex_gst)} बनता है।</p>
<div class="callout"><p class="mb0"><b>उदाहरण के भाव:</b> ये आंकड़े {when} के रेट पर सिर्फ़ समझाने के लिए हैं। मेकिंग चार्ज दुकान और डिज़ाइन के हिसाब से अलग होता है, इसलिए एक ही गहने के लिए कई दुकानों से रुपये में पूछकर तुलना करें। अपना बिल बनाने के लिए <a href="/tools/jewellery-price-calculator/">Jewellery price calculator</a> इस्तेमाल करें (अंग्रेज़ी में)।</p></div>
</div><div><h2 style="margin-bottom:12px">अक्सर पूछे जाने वाले सवाल</h2>{faq_html(faqs)}</div></div></section>
<section class="band band-cream2"><div class="wrap prose">
<h2>और पढ़ें</h2>
<ul>
<li><a href="/gold-price/inr/">Gold rate in India</a>: इस पेज का अंग्रेज़ी संस्करण, पिछले दिनों के IBJA रेट के साथ।</li>
<li><a href="/guides/how-to-buy-gold-in-india/">How to buy gold in India</a>: हॉलमार्क, बिल और मेकिंग चार्ज (अंग्रेज़ी में)।</li>
<li><a href="/guides/gold-rate-in-mumbai-today/">Mumbai</a>, <a href="/guides/gold-rate-in-delhi-today/">Delhi</a>, <a href="/guides/gold-rate-in-lucknow-today/">Lucknow</a>, <a href="/guides/gold-rate-in-chennai-today/">Chennai</a>, <a href="/guides/gold-rate-in-kolkata-today/">Kolkata</a> और <a href="/guides/gold-rate-in-hyderabad-today/">Hyderabad</a> में Gold का भाव (अंग्रेज़ी में)।</li>
<li><a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">Tax on selling gold in India</a>: Gold बेचने पर टैक्स (अंग्रेज़ी में)।</li>
<li><a href="/silver-price/inr/">Silver rate in India</a>: चांदी प्रति ग्राम और किलो (अंग्रेज़ी में)।</li>
</ul>
{sources_html([("IBJA रेट, TimesBull की रिपोर्ट के अनुसार", IN.get("source_url", "")), SRC_IBJA, SRC_DUTY_BT, SRC_DUTY_KT, SRC_CBIC, SRC_PIB])}
<p class="small muted">Gold Tally International भाव का अनुमान नहीं लगाता और किसी को खरीदने या बेचने की सलाह नहीं देता। यहां दिए आंकड़े सिर्फ़ जानकारी के लिए हैं।</p>
</div></section>'''
    title = "आज Gold का भाव भारत में: 24 और 22 कैरेट, 10 ग्राम"
    desc = "आज भारत में Gold का भाव प्रति ग्राम और 10 ग्राम: 24, 22, 18 और 14 कैरेट का IBJA रेट, 3% GST, HUID हॉलमार्क और रुपये में लाइव भाव।"
    web = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": DOMAIN + "/hi/gold-price/inr/", "inLanguage": "hi",
           "description": desc, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/hi/gold-price/inr/", title, desc, body, schema=[web, faq_ld(faqs)],
         crumbs=[(None, "भारत में Gold का भाव")], nav="price", priority="0.9", lang="hi", alt_of="/gold-price/inr/")


inr_page()
