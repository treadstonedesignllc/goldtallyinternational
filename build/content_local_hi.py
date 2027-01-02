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
<div class="board-foot dark"><div class="stamp" data-stamp>{ref_stamp(lang="hi")}</div></div>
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
<p>916 का मतलब और उसकी कीमत समझने के लिए हिंदी में <a href="/hi/guides/what-is-916-gold/">916 Gold क्या है</a>, और हॉलमार्क जांचने के लिए हिंदी में <a href="/hi/guides/check-bis-hallmark-huid/">BIS हॉलमार्क और HUID कैसे चेक करें</a> देखें।</p>
</div></div></section>
<section class="band band-cream2"><div class="wrap" style="display:grid;gap:20px">
<div class="sec-head"><div><h2>रुपये में Gold का लाइव अंतरराष्ट्रीय भाव</h2><p>अंतरराष्ट्रीय स्पॉट भाव भारतीय रुपये में, आयात शुल्क, GST, मेकिंग चार्ज और डीलर के मार्जिन के बिना। यह दुकान का भाव नहीं है।</p></div></div>
{board_hi()}{chart_hi()}</div></section>
<section class="band"><div class="wrap two"><div class="prose">
<h2>भारत में Gold का भाव कैसे बनता है</h2>
<p>भारत का भाव परतों में बनता है: पहले अंतरराष्ट्रीय भाव रुपये में बदला जाता है, फिर उसमें आयात शुल्क जुड़ता है, जिससे बुलियन रेट बनता है। उसके बाद मेकिंग चार्ज और आख़िर में GST जुड़ता है। IBJA हर कारोबारी दिन 999, 995, 916, 750 और 585 Gold के लिए सुबह और शाम के रेट जारी करता है, और ज़्यादातर ज्वैलर इसी को आधार मानते हैं।</p>
<p>13 मई 2026 से Gold पर आयात शुल्क 15% है: 10% बेसिक कस्टम ड्यूटी और 5% कृषि अवसंरचना और विकास उपकर (AIDC)। इससे पहले यह 6% था (<a href="{SRC_DUTY_BT[1]}" rel="noopener" target="_blank">Business Today</a>, <a href="{SRC_DUTY_KT[1]}" rel="noopener" target="_blank">Khaleej Times</a>, 13 मई 2026)। विदेश से Gold लाने वाले यात्रियों के नियम हमारी हिंदी गाइड <a href="/hi/guides/bringing-gold-to-india-from-abroad/">विदेश से भारत कितना Gold ला सकते हैं</a> में हैं।</p>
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
<li><a href="/hi/my-gold/">मेरा Gold खज़ाना</a>: अपने गहने तोला या ग्राम में जोड़ें और IBJA रेट पर उनकी आज की कीमत देखें। हिंदी में।</li>
<li><a href="/gold-price/inr/">Gold rate in India</a>: इस पेज का अंग्रेज़ी संस्करण, पिछले दिनों के IBJA रेट के साथ।</li>
<li><a href="/hi/guides/how-to-buy-gold-in-india/">भारत में Gold कैसे ख़रीदें</a>: हॉलमार्क, GST, मेकिंग चार्ज और बिल की जांच। हिंदी में।</li>
<li><a href="/guides/gold-rate-in-mumbai-today/">Mumbai</a>, <a href="/guides/gold-rate-in-delhi-today/">Delhi</a>, <a href="/guides/gold-rate-in-lucknow-today/">Lucknow</a>, <a href="/guides/gold-rate-in-chennai-today/">Chennai</a>, <a href="/guides/gold-rate-in-kolkata-today/">Kolkata</a> और <a href="/guides/gold-rate-in-hyderabad-today/">Hyderabad</a> में Gold का भाव (अंग्रेज़ी में)।</li>
<li><a href="/hi/guides/how-to-pay-tax-on-selling-gold-in-india/">Gold बेचने पर टैक्स</a>: 24 महीने के बाद 12.5%, विरासत का Gold और SGB। हिंदी में।</li>
<li><a href="/hi/guides/selling-gold-in-india/">भारत में Gold कैसे बेचें</a>: भाव, कटौती, एक्सचेंज और ₹2 लाख नक़द सीमा। हिंदी में।</li>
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


# ---------------------------------------------------------------- /hi/guides/bringing-gold-to-india-from-abroad/
# Hindi twin of /guides/bringing-gold-to-india-from-abroad/ (A12, 23 Dec 2026). Every rule, notification number and date
# mirrors the English guide (updated 15 Dec 2026), which opened these sources; web fetch refused them in this run.
SRC_BAG_IN = [
    ("Union Budget 2026: Baggage Rules, 2026, अधिसूचना संख्या 14/2026-Customs (N.T.)", "https://www.indiabudget.gov.in/doc/cen/cus1426.pdf"),
    ("पत्र सूचना कार्यालय (PIB): Baggage Rules, 2026 अधिसूचित, 2 फ़रवरी 2026", "https://pib.gov.in/PressReleasePage.aspx?PRID=2222384"),
    ("बेंगलुरु कस्टम्स: Baggage Rules, 2026 पर यात्रियों के सवाल (FAQ)", "https://bangalorecustoms.gov.in/wp-content/uploads/2026/02/cco_faq_2026.pdf"),
    ("TaxGuru: अधिसूचना संख्या 15/2026-Customs का पाठ, Gold पर शुल्क 10%", "https://taxguru.in/custom-duty/customs-duty-gold-silver-increased-10-percent.html"),
    ("मुंबई कस्टम्स ज़ोन III: Gold और क़ीमती सामान के आयात के दिशानिर्देश (14 दिसंबर 2026 को अपडेट)", "https://mumbaicustomszone3.gov.in/import-guidelines-for-gold-valuable"),
    ("Union Budget 2026: अधिसूचना संख्या 02/2026-Customs", "https://www.indiabudget.gov.in/doc/cen/cus0226.pdf"),
    ("Xinhua: India hikes import duty on gold, silver, 13 मई 2026", "https://english.news.cn/asiapacific/20260513/1a86f0de8f6e48ab831e6bf605695390/c.html"),
]


def baggage_page():
    g22 = (IN or {}).get("gold", {}).get("22")
    g24 = (IN or {}).get("gold", {}).get("24")
    when = hi_date(IN_DATE) if IN_DATE else ""
    lede_rs = duty_tbl = faq_rs = ""
    if g22 and g24:
        lede_rs = (f'<p><b>रुपये में:</b> {when} के IBJA रेट पर (22 कैरेट {rs(g22)} और 24 कैरेट {rs(g24)} प्रति ग्राम) 22 कैरेट के 40 ग्राम गहनों की क़ीमत लगभग {rs(40 * g22)} '
                   f'और 20 ग्राम की लगभग {rs(20 * g22)} होती है। 24 कैरेट के 10 ग्राम के Gold बार पर 10% बेसिक कस्टम ड्यूटी लगभग {rs(g24)} बनती है, और 5% उपकर भी लगे (कुल 15%) तो लगभग {rs(1.5 * g24)}। '
                   'कस्टम्स अपनी तरफ़ से मूल्य तय करता है, इसलिए इन आंकड़ों को बिल के अंदाज़े की तरह देखें।</p>')
        rows = "".join(f'<tr><th scope="row">{group_south_asian(w)} ग्राम बार या सिक्का, 999</th><td>{rs(w * g24)}</td><td>{rs(w * g24 * 0.10)}</td><td>{rs(w * g24 * 0.15)}</td></tr>' for w in (10, 20, 50, 100, 1000))
        duty_tbl = (f'<p>यह तालिका {when} के IBJA 24 कैरेट रेट ({rs(g24)} प्रति ग्राम) पर बार और सिक्कों पर 10% बेसिक कस्टम ड्यूटी दिखाती है। आख़िरी कॉलम में 5% उपकर भी जुड़ा है, यानी कुल 15%। '
                    'कस्टम अधिकारी जो मूल्य तय करें, बिल उसी पर बनता है, इसलिए असली रक़म अलग हो सकती है।</p>'
                    f'<div class="tbl-wrap"><table class="tbl"><caption>{when} के IBJA रेट पर भारत लाए गए Gold बार और सिक्कों पर कस्टम ड्यूटी</caption><thead><tr><th scope="col">क्या ला रहे हैं</th><th scope="col">IBJA रेट पर मूल्य</th><th scope="col">10% बेसिक कस्टम ड्यूटी</th><th scope="col">5% उपकर के साथ, 15%</th></tr></thead><tbody>{rows}</tbody></table></div>')
        faq_rs = f" {when} के IBJA 24 कैरेट रेट ({rs(g24)} प्रति ग्राम) पर यह 10 ग्राम के बार पर लगभग {rs(g24)} और 100 ग्राम पर लगभग {rs(10 * g24)} बनता है।"
    faqs = [
        ("विदेश से भारत कितना Gold ला सकते हैं?",
         "Baggage Rules, 2026 के तहत, जो भारतीय मूल का यात्री एक साल से ज़्यादा विदेश में रहा हो, वह 40 ग्राम (महिला) या 20 ग्राम (बाकी सभी) Gold के गहने बिना शुल्क ला सकता है। बार और सिक्कों पर कोई छूट नहीं है। पात्र यात्री छह महीने विदेश में रहने के बाद 1 किलो तक Gold 10% बेसिक कस्टम ड्यूटी और जहां लागू हो 5% उपकर देकर ला सकता है।"),
        ("महिला कितने ग्राम Gold के गहने बिना ड्यूटी ला सकती है?",
         "40 ग्राम तक, अगर वह भारतीय निवासी या भारतीय मूल की पर्यटक है और एक साल से ज़्यादा विदेश में रही है। यह Baggage Rules, 2026 के नियम 6 में है।"),
        ("दुबई से पुरुष कितना Gold ला सकता है?",
         "एक साल से ज़्यादा विदेश में रहने के बाद 20 ग्राम तक गहने बिना ड्यूटी। इसके अलावा पात्र यात्री कम से कम छह महीने विदेश में रहने के बाद 1 किलो तक Gold, बार और सिक्के समेत, 10% बेसिक कस्टम ड्यूटी देकर ला सकता है।"),
        ("क्या Gold के सिक्के या बार बिना ड्यूटी ला सकते हैं?",
         "नहीं। Baggage Rules, 2026 गहनों के अलावा किसी भी रूप में Gold या चांदी को हर मुफ़्त छूट से बाहर रखते हैं। बार और सिक्कों को घोषित करना और ड्यूटी देना ज़रूरी है।"),
        ("यात्रियों के Gold पर कस्टम ड्यूटी कितनी है?",
         "13 मई 2026 से पात्र यात्री के Gold पर बेसिक कस्टम ड्यूटी 10% है (अधिसूचना 45/2025-Customs, जिसे अधिसूचना 15/2026-Customs ने बदला)। मुंबई कस्टम्स यात्रियों के Gold के लिए अधिसूचना 16/2026-Customs भी गिनाता है, जो 5% उपकर तय करती है, इसलिए कुल 15% तक का हिसाब रखें। ड्यूटी विदेशी मुद्रा में दी जाती है।" + faq_rs),
        ("क्या किसी भी देश से आने पर नियम एक ही हैं?",
         "हां। सिंगापुर, थाईलैंड, सऊदी अरब, अमेरिका या दुबई, कहीं से भी आएं, भारत की सीमा वही रहती है: एक साल से ज़्यादा विदेश में रहने पर महिला के लिए 40 ग्राम और बाकी के लिए 20 ग्राम गहने बिना ड्यूटी।"),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>विदेश से भारत कितना Gold ला सकते हैं: 2026 के नियम</h1>
<p class="lede"><b>भारत के Baggage Rules, 2026 के तहत, जो भारतीय निवासी या भारतीय मूल का पर्यटक एक साल से ज़्यादा विदेश में रहा हो, वह महिला होने पर 40 ग्राम और बाकी सभी 20 ग्राम तक Gold के गहने बिना ड्यूटी ला सकते हैं। Gold बार और सिक्कों पर कोई मुफ़्त छूट नहीं है: पात्र यात्री कम से कम छह महीने विदेश में रहने के बाद 1 किलो तक Gold ड्यूटी देकर ला सकता है, यानी 13 मई 2026 से 10% बेसिक कस्टम ड्यूटी और जहां लागू हो 5% उपकर, कुल 15% तक।</b></p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
{lede_rs}
<p>ये नियम 1 फ़रवरी 2026 की अधिसूचना संख्या 14/2026-Customs (N.T.) से आए और 2 फ़रवरी 2026 से लागू हैं। इन्होंने Baggage Rules, 2016 की जगह ली। नियम आप किसी भी देश से आएं, एक जैसे हैं। कस्टम्स के नियम बदलते रहते हैं, इसलिए सफ़र से पहले केंद्रीय अप्रत्यक्ष कर और सीमा शुल्क बोर्ड (CBIC) से मौजूदा स्थिति ज़रूर जांच लें।</p>
<h2>एक नज़र में Gold लाने की सीमा</h2>
<div class="tbl-wrap"><table class="tbl"><caption>Baggage Rules, 2026 के तहत भारत आने वाले यात्रियों के लिए Gold की सीमा</caption><thead><tr><th scope="col">क्या ला रहे हैं</th><th scope="col">किस पर लागू</th><th scope="col">2026 का नियम</th></tr></thead><tbody>
<tr><th scope="row">गहने, बिना ड्यूटी</th><td>महिला निवासी या भारतीय मूल की पर्यटक, एक साल से ज़्यादा विदेश में</td><td>40 ग्राम तक</td></tr>
<tr><th scope="row">गहने, बिना ड्यूटी</th><td>बाकी सभी निवासी या भारतीय मूल के पर्यटक, एक साल से ज़्यादा विदेश में</td><td>20 ग्राम तक</td></tr>
<tr><th scope="row">Gold बार और सिक्के</th><td>हर यात्री</td><td>कोई मुफ़्त छूट नहीं, घोषित करना ज़रूरी</td></tr>
<tr><th scope="row">यात्री दर पर Gold बार, सिक्के या गहने</th><td>पात्र यात्री: भारतीय पासपोर्ट धारक या भारतीय मूल का व्यक्ति, कम से कम छह महीने विदेश में</td><td>1 किलो तक, 10% बेसिक कस्टम ड्यूटी, विदेशी मुद्रा में</td></tr>
<tr><th scope="row">दूसरे सामान की सामान्य छूट</th><td>निवासी या भारतीय मूल का पर्यटक, हवाई या समुद्री रास्ते से</td><td>₹75,000 तक का सामान</td></tr>
<tr><th scope="row">दूसरे सामान की सामान्य छूट</th><td>विदेशी मूल का पर्यटक</td><td>₹25,000 तक का सामान</td></tr>
</tbody></table></div>
<p class="small muted">स्रोत: Baggage Rules, 2026, नियम 5 और 6 और अनुलग्नक I; बेंगलुरु कस्टम्स का 2026 का यात्री FAQ; अधिसूचना 15/2026-Customs।</p>
<h2>2026 में क्या बदला</h2>
<p>पुराने नियमों में बिना ड्यूटी गहनों पर वज़न के साथ मूल्य की सीमा भी थी। PIB के अनुसार नई सीमा सिर्फ़ वज़न पर आधारित है और पुरानी मूल्य सीमाएं हटा दी गई हैं। दूसरे सामान की सामान्य छूट निवासियों और भारतीय मूल के पर्यटकों के लिए बढ़कर ₹75,000 हो गई। ज़मीनी रास्ते से आने वाले यात्रियों को सिर्फ़ रोज़मर्रा के इस्तेमाल का पुराना निजी सामान मिलता है।</p>
<p>नियम 2 के अनुसार गहने वे चीज़ें हैं जो आम तौर पर पहनने के लिए होती हैं। इसीलिए बार या सिक्का, कितना भी छोटा हो, गहना नहीं गिना जाता। अनुलग्नक I तो साफ़ कहता है कि "गहनों के अलावा किसी भी रूप में Gold या चांदी" हर मुफ़्त छूट से बाहर है।</p>
<h2>Gold बार के लिए पात्र यात्री कौन है?</h2>
<p>2026 के नियमों पर कस्टम्स के यात्री FAQ के अनुसार भारतीय मूल का या वैध भारतीय पासपोर्ट वाला पात्र यात्री 24 अक्टूबर 2025 की अधिसूचना संख्या 45/2025-Customs के तहत Gold और गहने ला सकता है, अगर:</p>
<ul>
<li>वह कम से कम छह महीने विदेश में रहकर लौट रहा है;</li>
<li>ड्यूटी परिवर्तनीय विदेशी मुद्रा में दी जाती है; और</li>
<li>मात्रा प्रति पात्र यात्री एक किलो Gold से ज़्यादा नहीं है।</li>
</ul>
<p>उस अधिसूचना की क्रम संख्या 194(i) में रिफ़ाइनर के खुदे सीरियल नंबर और मीट्रिक वज़न वाले Gold बार (तोला बार को छोड़कर) और कम से कम 99.5% शुद्धता वाले Gold सिक्के आते हैं। क्रम संख्या 194(ii) में बाकी हर रूप का Gold आता है, तोला बार और गहने समेत, पर नग या मोती जड़े गहने नहीं। अधिसूचना 15/2026-Customs ने 13 मई 2026 से दोनों की दर 5% से बढ़ाकर 10% की। अधिसूचना 02/2026-Customs के अनुसार ये प्रविष्टियां 31 मार्च 2027 के बाद लागू नहीं रहेंगी, इसलिए उसके बाद सफ़र करें तो दर दोबारा जांचें।</p>
<h2>यात्रियों के Gold पर ड्यूटी 10% है या 15%?</h2>
<p>यहां दो अलग अधिसूचनाएं हैं और ख़बरों में अक्सर दोनों मिला दी जाती हैं। पात्र यात्री के Gold पर <b>बेसिक कस्टम ड्यूटी</b> 10% है: 12 मई 2026 की अधिसूचना 15/2026-Customs ने क्रम संख्या 194 के आगे "5%" की जगह "10%" किया, जो 13 मई 2026 से लागू है। Gold आयात के लिए बताया जाने वाला <b>15%</b>, जैसा Xinhua ने 13 मई 2026 को बताया, इसी 10% और अधिसूचना 16/2026-Customs के 5% कृषि अवसंरचना और विकास उपकर (AIDC) का जोड़ है।</p>
<p>मुंबई कस्टम्स ज़ोन III के Gold आयात दिशानिर्देश (14 दिसंबर 2026 को अपडेट) पात्र यात्री के लिए अधिसूचना 45/2025, 15/2026 और 16/2026 तीनों का हवाला देते हैं। उपकर वाली अधिसूचना यात्रियों के लिए भी गिनाई गई है, इसलिए 10% के ऊपर उपकर मानकर कुल 15% तक का हिसाब रखें, और भुगतान से पहले कस्टम अधिकारी से कुल दर पूछ लें।</p>
<h2>Gold बार पर कितनी ड्यूटी: उदाहरण</h2>
{duty_tbl}
<p>आज के रुपये के भाव के लिए <a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a> देखें। दुबई की दुकान के भाव से तुलना के लिए <a href="/ar/gold-price/aed/">दुबई में Gold का भाव</a> (अरबी में) या <a href="/gold-price/aed/">Gold rate in Dubai</a> (अंग्रेज़ी में) देखें। ग्राम, तोला और औंस बदलने के लिए <a href="/tools/gold-unit-converter/">Gold unit converter</a> (अंग्रेज़ी में) है।</p>
<h2>क्या पहने हुए गहने भी सीमा में गिने जाते हैं?</h2>
<p>नियम "वास्तविक सामान" (bona fide baggage) में गहनों की बात करता है। CBIC के FAQ के अनुसार यात्री के इस्तेमाल किए हुए निजी गहने, जितने उसे सामान्य रूप से चाहिए, बिना ड्यूटी छोड़े जाते हैं, और उससे ज़्यादा निजी गहनों पर ड्यूटी लगती है। बच्चों के लिए गहनों की अलग सीमा नियमों में नहीं है। छूट जोड़ी नहीं जा सकती: हर यात्री की छूट उसकी अपनी है, दूसरे यात्री की छूट से मिलाई नहीं जा सकती।</p>
<h2>भारतीय हवाई अड्डे पर Gold कैसे घोषित करें</h2>
<ol>
<li><b>घोषणा भरें।</b> ड्यूटी वाला या प्रतिबंधित सामान लाने वाले यात्री फ़ॉर्म CBD-I में इलेक्ट्रॉनिक घोषणा करते हैं, ICEGATE या Atithi ऐप से, पहुंचने से तीन दिन पहले तक।</li>
<li><b>रेड चैनल से जाएं।</b> CBIC के FAQ में Gold बुलियन उन चीज़ों में है जिनके साथ रेड चैनल से जाना होता है। ग्रीन चैनल सिर्फ़ उनके लिए है जिनके पास घोषित करने को कुछ नहीं है।</li>
<li><b>ड्यूटी चुकाएं।</b> पात्र यात्री Gold पर ड्यूटी परिवर्तनीय विदेशी मुद्रा में देते हैं, इसलिए पर्याप्त विदेशी मुद्रा साथ रखें या पहले भुगतान के तरीके जांच लें।</li>
<li><b>रसीद संभालें।</b> कस्टम्स की रसीद को दुकान के बिल के साथ रखें, जिसमें वज़न और शुद्धता लिखी हो।</li>
</ol>
<p>नाबालिग की घोषणा परिवार का सदस्य या क़ानूनी अभिभावक भरता है। 5,000 अमेरिकी डॉलर से ज़्यादा विदेशी नोट, या नोट और ट्रैवलर्स चेक मिलाकर 10,000 डॉलर से ज़्यादा हों, तो अलग करेंसी डिक्लेरेशन फ़ॉर्म भरना होता है।</p>
<h2>अपने गहने विदेश ले जाकर वापस लाना</h2>
<p>अगर आप क़ीमती गहने पहनकर भारत से बाहर जा रहे हैं और उन्हें वापस लाएंगे, तो CBIC के FAQ के अनुसार जाने से पहले फ़ॉर्म CBD-III में एक्सपोर्ट सर्टिफ़िकेट ले सकते हैं, ताकि लौटने पर बिना सवाल छूट मिले। यह सर्टिफ़िकेट पहली वापसी तक या छह महीने तक, जो पहले हो, मान्य है।</p>
<h2>Gold घोषित न करें तो क्या होता है?</h2>
<p>CBIC के FAQ के अनुसार बिना घोषित या ग़लत घोषित सामान रोका जा सकता है और उस पर Customs Act, 1962 के तहत कार्रवाई होती है। रोका गया ड्यूटी वाला सामान ड्यूटी, ब्याज और भंडारण शुल्क देकर छुड़ाया जा सकता है। व्यापारिक मात्रा का सामान बैगेज माना ही नहीं जाता। रेड और ग्रीन चैनल और रसीदों पर विस्तार से <a href="/guides/how-to-declare-gold-at-customs/">How to declare gold at customs</a> (अंग्रेज़ी में) में पढ़ें।</p>
<p class="small muted">यह पेज नियमों की सामान्य जानकारी है, क़ानूनी सलाह नहीं, और विदेश से Gold ख़रीदने की सलाह भी नहीं। Gold Tally International भाव का अनुमान नहीं लगाता और किसी को ख़रीदने या बेचने की सलाह नहीं देता।</p>
</div><div><h2 style="margin-bottom:12px">अक्सर पूछे जाने वाले सवाल</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">और पढ़ें</h2>
<ul>
<li><a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a>: 24, 22, 18 और 14 कैरेट का IBJA रेट। हिंदी में।</li>
<li><a href="/hi/my-gold/">मेरा Gold खज़ाना</a>: विदेश से लाए गहने तोला या ग्राम में जोड़ें और आज की कीमत देखें। हिंदी में।</li>
<li><a href="/guides/bringing-gold-to-india-from-abroad/">Gold allowance India</a>: इस पेज का अंग्रेज़ी संस्करण।</li>
<li><a href="/guides/dubai-gold-customs-allowance/">Dubai gold customs allowance</a>: दुबई से Gold ले जाने के नियम (अंग्रेज़ी में)।</li>
<li><a href="/guides/is-gold-cheaper-in-dubai/">Is gold cheaper in Dubai</a>: वे ख़र्चे जो बचत ख़त्म कर सकते हैं (अंग्रेज़ी में)।</li>
<li><a href="/tools/dubai-vs-home-gold-price/">Dubai vs Home calculator</a>: ड्यूटी समेत कुल ख़र्च की तुलना (अंग्रेज़ी में)।</li>
<li><a href="/hi/guides/check-bis-hallmark-huid/">BIS हॉलमार्क और HUID कैसे चेक करें</a>: भारत में ख़रीदे गहनों की जांच। हिंदी में।</li>
<li><a href="/hi/guides/what-is-916-gold/">916 Gold क्या है</a>: 22 कैरेट गहनों पर 916 निशान का मतलब। हिंदी में।</li>
</ul>
{sources_html(SRC_BAG_IN)}</div></div></div></section>'''
    title = "विदेश से भारत कितना Gold ला सकते हैं: 2026 के नियम"
    desc = "विदेश से भारत कितना Gold ला सकते हैं: महिला 40 ग्राम और पुरुष 20 ग्राम गहने बिना ड्यूटी, बार और सिक्कों पर 10% ड्यूटी और 5% उपकर, 1 किलो तक, घोषणा के नियम।"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": DOMAIN + "/hi/guides/bringing-gold-to-india-from-abroad/",
           "inLanguage": "hi", "description": desc, "datePublished": "2026-12-23", "dateModified": "2026-12-23",
           "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/hi/guides/bringing-gold-to-india-from-abroad/", title, desc, body, schema=[art, faq_ld(faqs)],
         crumbs=[(None, "विदेश से Gold लाना")], nav="guides", og_type="article", priority="0.8", lang="hi",
         alt_of="/guides/bringing-gold-to-india-from-abroad/")


baggage_page()


# ---------------------------------------------------------------- /hi/my-gold/ (A12, 26 Dec 2026)
SRC_NIST = ("NIST Handbook 44 (2026), Appendix C: इकाइयों की सामान्य तालिका (1 ग्रेन = 64.79891 मिलीग्राम; 1 तोला = 180 ग्रेन)", "https://www.nist.gov/document/2026-nist-handbook-44-appendix-c")


def vault_page():
    """My Gold Vault in Hindi: the same tool (vault.js reads the page language and already carries Hindi strings), with its
    text rendered in Hindi before scripts run, and a short Hindi guide to units, values and zakat below it. Strings match vault.js."""
    import content_vault
    body = content_vault.body
    swaps = [
        ('<h1 data-v="title">My Gold Vault</h1>', '<h1 data-v="title">मेरा Gold खज़ाना</h1>'),
        ('<p class="lede" data-v="sub">Add each piece of gold you own. See what it is worth today, piece by piece and in total.</p>',
         '<p class="lede" data-v="sub">अपने हर Gold के गहने को जोड़ें। देखें आज हर एक की और कुल कितनी कीमत है।</p>'),
        ('data-add data-v="add">Add a piece of gold</button>', 'data-add data-v="add">Gold का गहना जोड़ें</button>'),
        ('data-example data-v="try_ex">See an example</button>', 'data-example data-v="try_ex">उदाहरण देखें</button>'),
        ('<span data-i18n="live">Live</span>', '<span data-i18n="live">लाइव</span>'),
        ('<h2 data-v="empty_t">Your vault is empty</h2><p data-v="empty_b">Add your first piece. It takes five quick questions.</p>',
         '<h2 data-v="empty_t">आपका खज़ाना खाली है</h2><p data-v="empty_b">पहला गहना जोड़ें। बस पाँच आसान सवाल।</p>'),
        ('<span data-v="total">Your gold is worth</span>', '<span data-v="total">आपके Gold की कुल कीमत</span>'),
        ('<span data-v="pure">Pure gold</span>', '<span data-v="pure">शुद्ध Gold</span>'),
        ('<span data-v="weight_total">Total weight</span>', '<span data-v="weight_total">कुल वज़न</span>'),
        ('<h3 data-v="by_item">Value by piece</h3>', '<h3 data-v="by_item">गहनों के अनुसार कीमत</h3>'),
        ('<h3 data-v="by_karat">Value by karat</h3>', '<h3 data-v="by_karat">कैरेट के अनुसार कीमत</h3>'),
        ('<h3 data-v="zakat">Zakat</h3>', '<h3 data-v="zakat">ज़कात</h3>'),
        ('<h3 data-v="history">Your gold over time</h3>', '<h3 data-v="history">समय के साथ आपका Gold</h3>'),
        ('data-v="back">Back</button>', 'data-v="back">पीछे</button>'),
        ('data-v="skip" hidden>Skip</button>', 'data-v="skip" hidden>छोड़ें</button>'),
        ('data-v="next">Next</button>', 'data-v="next">आगे</button>'),
        ('aria-label="Gold vault"', 'aria-label="Gold खज़ाना"'),
        ('class="vw-close" aria-label="Close"', 'class="vw-close" aria-label="बंद करें"'),
    ]
    for a, b in swaps:
        assert a in body, a
        body = body.replace(a, b)

    g22 = (IN or {}).get("gold", {}).get("22")
    when = hi_date(IN_DATE) if IN_DATE else ""
    ex = ""
    if g22:
        w = 20  # example: a 20 g 22K chain
        shop = w * g22
        ex = (f'<p><b>उदाहरण:</b> 20 ग्राम की 22 कैरेट की चेन। {when} के IBJA रेट ({rs(g22)} प्रति ग्राम) पर खज़ाना इसका दुकान भाव {rs(shop)} दिखाएगा। '
              f'उदाहरण की कटौती से बदलने पर (10%) लगभग {rs(shop * 0.90)} और बेचने पर (15%) लगभग {rs(shop * 0.85)}। '
              'असली रकम आपके ज्वैलर की कटौती और उस दिन के रेट पर निर्भर है।</p>')
    tola = 11.6638
    faqs = [
        ("मेरा Gold खज़ाना क्या है?", "यह एक मुफ़्त टूल है। अपने हर Gold के गहने, सिक्के या बार को वज़न और कैरेट के साथ जोड़ें, और आज के भाव पर हर एक की और कुल कीमत देखें। भारत में दुकान भाव IBJA के ताज़ा रेट से गिना जाता है।"),
        ("क्या वज़न तोला और माशा में डाल सकते हैं?", f"हाँ। भारत से खोलने पर वज़न की इकाई अपने आप तोला, माशा और रत्ती हो जाती है। चाहें तो ग्राम या ट्रॉय औंस चुन सकते हैं। 1 तोला = {tola} ग्राम = 12 माशा, और 1 माशा = 8 रत्ती।"),
        ("मेरे गहनों की जानकारी कहाँ रहती है?", "साइन इन न करें तो जानकारी सिर्फ़ आपके ब्राउज़र में रहती है, हमारे पास नहीं आती। ईमेल से साइन इन करने पर सूची आपके खाते में सेव होती है, ताकि दूसरे फ़ोन या कंप्यूटर पर भी दिखे। पासवर्ड की ज़रूरत नहीं।"),
        ("क्या दुकान पर बेचने पर यही रकम मिलेगी?", "नहीं, यह अनुमान है। भारत के लिए खज़ाना बदलने पर 10% और बेचने पर 15% की उदाहरण कटौती लेता है। ये IBJA के जारी आंकड़े नहीं, हमारे अनुमान हैं; हर ज्वैलर की कटौती अपनी होती है। बेचने से पहले नकद और बदलने, दोनों का हिसाब लिखित में मांगें।"),
        ("खज़ाना ज़कात कैसे गिनता है?", "आपके सब गहनों में शुद्ध Gold का कुल वज़न 85 ग्राम या उससे ज़्यादा हो तो कीमत का 2.5% दिखाया जाता है। निसाब की मात्रा और पहने जाने वाले गहनों पर ज़कात को लेकर मसलकों में राय अलग है, इसलिए किसी भरोसेमंद आलिम से पुष्टि करें।"),
    ]
    guide = f'''<section class="band band-cream2"><div class="wrap two"><div class="prose">
<h2>कैसे इस्तेमाल करें</h2>
<p>हर गहने के लिए पाँच सवाल: यह क्या है (अंगूठी, चूड़ी, चेन, सिक्का या बार), वज़न कितना है, कितने कैरेट का है, उसमें नग या पत्थर है या नहीं, और कब मिला। पत्थर का अंदाज़न वज़न डालने पर उसे घटाकर सिर्फ़ Gold के वज़न पर हिसाब होता है। ख़रीद की कीमत डालें तो यह भी दिखता है कि तब से कीमत कितनी बदली।</p>
<p>कैरेट हॉलमार्क पर लिखा होता है, जैसे 22K916 या 18K750। BIS हॉलमार्क में BIS लोगो, शुद्धता और छह अंकों-अक्षरों का HUID होता है (<a href="{SRC_PIB[1]}" rel="noopener" target="_blank">उपभोक्ता मामले मंत्रालय</a>)। जो कैरेट हॉलमार्क में है, वही चुनें।</p>
<h2>तोला, माशा, रत्ती: खज़ाने की इकाइयाँ</h2>
<div class="tbl-wrap"><table class="tbl"><caption>खज़ाने में इस्तेमाल होने वाली भारतीय इकाइयाँ</caption><thead><tr><th scope="col">इकाई</th><th scope="col">ग्राम में</th><th scope="col">हिसाब</th></tr></thead><tbody>
<tr><th scope="row">1 तोला</th><td>{tola} ग्राम</td><td>12 माशा</td></tr>
<tr><th scope="row">1 माशा</th><td>{tola / 12:.4f} ग्राम</td><td>8 रत्ती</td></tr>
<tr><th scope="row">1 रत्ती</th><td>{tola / 96:.4f} ग्राम</td><td>माशे का 8वाँ हिस्सा</td></tr>
<tr><th scope="row">10 ग्राम</th><td>10 ग्राम</td><td>{10 / tola:.4f} तोला</td></tr>
</tbody></table></div>
<p>तोला 180 ग्रेन का होता है, और अमेरिका के National Institute of Standards and Technology (NIST) के अनुसार 1 ग्रेन ठीक 64.79891 मिलीग्राम है, इसलिए 1 तोला {tola} ग्राम। तोला 10 ग्राम से 1.6638 ग्राम भारी है, इसलिए प्रति तोला और प्रति 10 ग्राम के भाव को एक न समझें। बिल पर ग्राम में वज़न लिखा हो तो खज़ाने में ग्राम ही चुनें।</p>
<h2>चार कीमतें क्यों दिखती हैं</h2>
<ul>
<li><b>आज का दुकान भाव:</b> IBJA के ताज़ा रेट से, प्रति ग्राम, 3% GST और मेकिंग चार्ज के बिना।</li>
<li><b>नए गहनों से बदलने पर:</b> दुकान भाव में से बदलने की कटौती घटाकर।</li>
<li><b>दुकान पर बेचने पर:</b> दुकान भाव में से नकद बिक्री की कटौती घटाकर।</li>
<li><b>अंतरराष्ट्रीय हाजिर मूल्य:</b> दुनिया के बाज़ार का हाजिर भाव रुपये में, शुद्धता के हिसाब से।</li>
</ul>
<p>भारत के लिए किसी संस्था की जारी की हुई कटौती हमारे पास नहीं है, इसलिए खज़ाना 10% और 15% की उदाहरण कटौती लेता है और यह बात कीमतों के नीचे लिखी रहती है। रेट की तारीख़ भी वहीं दिखती है।</p>
{ex}
<p class="small muted">Gold Tally International कभी भाव का अनुमान नहीं लगाता और किसी को ख़रीदने या बेचने की सलाह नहीं देता। यहाँ के आंकड़े सिर्फ़ जानकारी के लिए हैं।</p>
</div><div><h2 style="margin-bottom:12px">आम सवाल</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">और देखें</h2>
<ul>
<li><a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a>: 24, 22, 18 और 14 कैरेट का IBJA रेट। हिंदी में।</li>
<li><a href="/hi/guides/bringing-gold-to-india-from-abroad/">विदेश से भारत कितना Gold ला सकते हैं</a>: विदेश से लाए गहने खज़ाने में जोड़ने से पहले ड्यूटी-फ़्री सीमा जान लें। हिंदी में।</li>
<li><a href="/hi/guides/check-bis-hallmark-huid/">BIS हॉलमार्क और HUID कैसे चेक करें</a>: हॉलमार्क से कैरेट पहचानें। हिंदी में।</li>
<li><a href="/tools/zakat-on-gold-calculator/">Zakat calculator</a>: Gold या चांदी के निसाब से विस्तार से हिसाब (अंग्रेज़ी में)।</li>
<li><a href="/my-gold/">My Gold Vault</a>: इस पेज का अंग्रेज़ी संस्करण। एक ही ब्राउज़र में आपकी सूची दोनों पेजों पर एक जैसी रहती है।</li>
</ul>
{sources_html([SRC_IBJA, SRC_PIB, SRC_NIST])}</div></div></div></section>
'''
    i = body.index('<script src="{VAULT_JS}"')
    body = body[:i] + guide + body[i:]
    title = "मेरा Gold खज़ाना: अपने गहनों की आज की कीमत"
    desc = "हर Gold के गहने को तोला, माशा या ग्राम में जोड़ें। IBJA रेट पर दुकान भाव, बदलने और बेचने की अनुमानित कीमत और ज़कात देखें। मुफ़्त, हिंदी में।"
    app = {"@context": "https://schema.org", "@type": "WebApplication", "@id": DOMAIN + "/hi/my-gold/#app", "name": "मेरा Gold खज़ाना",
           "url": DOMAIN + "/hi/my-gold/", "inLanguage": "hi", "publisher": ORG_REF, "applicationCategory": "FinanceApplication",
           "operatingSystem": "Any", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
           "description": desc}
    page("/hi/my-gold/", title, desc, body, schema=[app, faq_ld(faqs)],
         crumbs=[(None, "मेरा Gold खज़ाना")], nav="vault", priority="0.8", lang="hi", alt_of="/my-gold/")


vault_page()


# ---------------------------------------------------------------- /hi/guides/how-to-buy-gold-in-india/ (A12, 27 Dec 2026)
# Hindi version of /guides/how-to-buy-gold-in-india/ (build/articles/2026-12-07-g07-how-to-buy-gold-in-india.py).
# Every fact mirrors the English guide and carries the same sources. The two-shop example uses
# the IBJA 22K rate from local-rates.json "IN"; the making charges in it are our example figures.
SRC_BUY_IN = [
    SRC_IBJA, SRC_PIB,
    ("कर्नाटक वाणिज्यिक कर विभाग: CGST दरों की अनुसूची, 31 मार्च 2021 तक, अधिसूचना 1/2017-Central Tax (Rate) (अनुसूची V, 1.5% केंद्रीय GST: शीर्ष 7108 और 7113)", "https://gst.kar.nic.in/Documents/General/GSTratescheduleforgoodsason31032021.pdf"),
    ("CBIC टैक्स सूचना पोर्टल: केंद्रीय माल और सेवा कर अधिनियम, 2017, धारा 2 (माल 2(52), प्रतिभूति 2(101) और सेवा 2(102) की परिभाषाएं)", "https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/acts/2017_CGST_act/active/chapter1/section2_v1.00.html"),
    SRC_DUTY_KT, SRC_DUTY_BT,
    ("अधिसूचना संख्या 107/2026-Customs (N.T.), 15 दिसंबर 2026: 16 दिसंबर 2026 से Gold का टैरिफ़ मूल्य 1,185 अमेरिकी डॉलर प्रति 10 ग्राम (World Trade Scanner पर प्रकाशित पाठ)", "https://worldtradescanner.com/107-Cus(NT)-15.12.2026.htm"),
    ("आयकर विभाग: लेन-देन के तरीके (धारा 269ST, धारा 271DA के तहत जुर्माना)", "https://www.incometaxindia.gov.in/w/mode-of-receipts-and-payments"),
]


def buy_page():
    g22 = (IN or {}).get("gold", {}).get("22")
    when = hi_date(IN_DATE) if IN_DATE else ""
    example = ""
    if g22:
        gold = 10 * g22
        a_make, b_make = 10 * 900, round(gold * 0.08)
        a_gst, b_gst = round((gold + a_make) * 0.03), round((gold + b_make) * 0.03)
        a_tot, b_tot = gold + a_make + a_gst, gold + b_make + b_gst
        cheaper = "पहली" if a_tot < b_tot else "दूसरी"
        example = (f'<h2>मेकिंग चार्ज की तुलना: दो दुकानों का उदाहरण</h2>'
                   f'<p>मान लीजिए 10 ग्राम की 22 कैरेट चेन के लिए एक दुकान मेकिंग चार्ज ₹900 प्रति ग्राम बताती है और दूसरी Gold की कीमत का 8%। दोनों को रुपये में बदले बिना तुलना नहीं हो सकती। {when} के IBJA रेट ({rs(g22)} प्रति ग्राम) पर हिसाब यह बनता है:</p>'
                   f'<div class="tbl-wrap"><table class="tbl"><caption>{when} के IBJA 22 कैरेट रेट पर 10 ग्राम की चेन: दो तरह से बताया गया मेकिंग चार्ज (उदाहरण के आंकड़े)</caption>'
                   f'<thead><tr><th scope="col"></th><th scope="col">दुकान 1: ₹900 प्रति ग्राम</th><th scope="col">दुकान 2: Gold की कीमत का 8%</th></tr></thead><tbody>'
                   f'<tr><th scope="row">Gold की कीमत, 10 ग्राम</th><td>{rs(gold)}</td><td>{rs(gold)}</td></tr>'
                   f'<tr><th scope="row">मेकिंग चार्ज</th><td>{rs(a_make)}</td><td>{rs(b_make)}</td></tr>'
                   f'<tr><th scope="row">मेकिंग चार्ज, Gold की कीमत के प्रतिशत में</th><td>{a_make / gold * 100:.1f}%</td><td>8.0%</td></tr>'
                   f'<tr><th scope="row">3% GST, पूरी रकम पर</th><td>{rs(a_gst)}</td><td>{rs(b_gst)}</td></tr>'
                   f'<tr><th scope="row">कुल बिल (हॉलमार्किंग शुल्क के बिना)</th><td>{rs(a_tot)}</td><td>{rs(b_tot)}</td></tr>'
                   f'</tbody></table></div>'
                   f'<p>इस उदाहरण में {cheaper} दुकान का बिल {rs(abs(a_tot - b_tot))} कम है। रेट बदलते ही प्रति ग्राम वाला चार्ज प्रतिशत में बदल जाता है, इसलिए यह तुलना उसी दिन के रेट पर करें। ₹900 और 8% हमारे उदाहरण के आंकड़े हैं, किसी दुकान के नहीं। यह भी पूछें कि वेस्टेज अलग से जुड़ता है या नहीं।</p>')
    steps = [
        ("आज का रेट देखें", "जाने से पहले अपने शहर का 22 और 24 कैरेट का रेट प्रति ग्राम या प्रति 10 ग्राम देख लें, और ज्वैलर से पूछें कि वह कौन सा रेट लगा रहा है।"),
        ("Gold का रूप चुनें", "गहने, सिक्के और बार, या Gold ETF जैसा नियमित पेपर तरीका। हर एक का ख़र्च अलग है।"),
        ("HUID वाला BIS हॉलमार्क मांगें", "गहने पर BIS लोगो, शुद्धता ग्रेड और छह अक्षरों का HUID होना चाहिए। HUID को BIS CARE ऐप में जांचें।"),
        ("मेकिंग चार्ज लिखित में लें", "पूरे गहने के लिए रुपये में पूछें, फिर दुकानों में Gold की कीमत के प्रतिशत के रूप में तुलना करें।"),
        ("बिल की हर लाइन जांचें", "बिल में हर गहना, उसका शुद्ध Gold वज़न, कैरेट और शुद्धता, हॉलमार्किंग शुल्क, मेकिंग चार्ज और GST अलग-अलग लिखा हो।"),
        ("ऐसे तरीके से भुगतान करें जिसका रिकॉर्ड रहे", "बड़ी रकम कार्ड, UPI या बैंक ट्रांसफ़र से दें। क़ानून के तहत विक्रेता एक व्यक्ति से एक लेन-देन में ₹2 लाख या उससे ज़्यादा नकद नहीं ले सकता।"),
        ("बिल और HUID का रिकॉर्ड संभालें", "शुद्धता की शिकायत, बेचने या बदलने और टैक्स के रिकॉर्ड के लिए बिल की ज़रूरत पड़ेगी।"),
    ]
    faqs = [
        ("भारत में Gold कहां से ख़रीद सकते हैं?",
         "हॉलमार्क वाले गहने BIS में पंजीकृत ज्वैलर से; सिक्के और बार ज्वैलर, रिफ़ाइनर, बुलियन डीलर और कुछ बैंकों से; Gold ETF ब्रोकर के ज़रिए स्टॉक एक्सचेंज पर; और डिजिटल Gold ऐप से। गहनों पर HUID जांचें, और सिक्कों और बार का प्रति ग्राम भाव उस दिन के 24 कैरेट रेट से मिलाएं।"),
        ("क्या Gold के गहनों पर हॉलमार्क ज़रूरी है?",
         "हां, अधिसूचित ज़िलों में। 1 अप्रैल 2023 से हॉलमार्क वाले Gold के गहनों पर BIS लोगो और शुद्धता ग्रेड के साथ छह अक्षरों का HUID होना ज़रूरी है।"),
        ("हॉलमार्क असली है या नहीं, कैसे जांचें?",
         "BIS CARE ऐप के verify HUID फ़ीचर में HUID डालें। ऐप ज्वैलर, शुद्धता, गहने का प्रकार और हॉलमार्किंग केंद्र दिखाता है।"),
        ("क्या मेकिंग चार्ज पर भी GST लगता है?",
         "हां। 3% GST गहने के पूरे लेन-देन मूल्य पर लगता है, मेकिंग चार्ज समेत, चाहे बिल में मेकिंग चार्ज अलग लिखा हो या नहीं।"),
        ("क्या बिना GST के Gold ख़रीद सकते हैं?",
         "पंजीकृत विक्रेता से भौतिक Gold नहीं: गहने, सिक्के और बार पर 3% GST लगता है। Gold ETF यूनिट और सॉवरेन Gold बॉन्ड प्रतिभूतियां हैं, जिन्हें CGST अधिनियम, 2017 माल की परिभाषा से बाहर रखता है (धारा 2(52)), इसलिए यूनिट या बॉन्ड पर GST नहीं लगता, पर ब्रोकरेज जैसी सेवाओं पर लगता है।"),
        ("भारत में Gold पर आयात शुल्क कितना है?",
         "13 मई 2026 से Gold पर शुल्क 6% से बढ़कर 15% हो गया: 10% बेसिक कस्टम ड्यूटी और 5% AIDC। 3% IGST के साथ असरदार दर लगभग 18.4% है। भरोसा करने से पहले मौजूदा दर जांच लें।"),
        ("ज्वैलर को कितना नकद दे सकते हैं?",
         "आयकर अधिनियम, 1961 की धारा 269ST के तहत कोई व्यक्ति एक व्यक्ति से एक दिन में, एक लेन-देन में या एक मौक़े के लिए ₹2 लाख या उससे ज़्यादा नकद नहीं ले सकता। आयकर विभाग इसका जुर्माना ली गई पूरी रकम बताता है (धारा 271DA)।"),
    ]
    grades = "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td><td>{c}</td></tr>" for a, b, c in
                     [("24K995", "24 कैरेट", "99.5%"), ("23K958", "23 कैरेट", "95.8%"), ("22K916", "22 कैरेट", "91.6%"),
                      ("20K833", "20 कैरेट", "83.3%"), ("18K750", "18 कैरेट", "75%"), ("14K585", "14 कैरेट", "58.5%")])
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>भारत में Gold कैसे ख़रीदें: हॉलमार्क, GST और बिल की जांच</h1>
<p class="lede"><b>भारत में Gold के गहने ख़रीदने से पहले उस दिन का रेट देखें, सिर्फ़ छह अक्षरों के HUID वाला BIS हॉलमार्क लगा गहना लें, मेकिंग चार्ज लिखित में लेकर दुकानों में तुलना करें, और देखें कि बिल में वज़न, कैरेट, मेकिंग चार्ज और 3% GST अलग-अलग लिखा हो।</b> सिक्के और बार ज्वैलर, बैंक और रिफ़ाइनर बेचते हैं, और SEBI से नियमित Gold ETF बिना रखवाली की चिंता के Gold के भाव से जुड़ने का तरीका है। नीचे हर जांच का तरीका है।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>भारत में Gold कहां से ख़रीदें?</h2>
<div class="tbl-wrap"><table class="tbl"><caption>भारत में Gold कहां से ख़रीदें और क्या जांचें</caption><thead><tr><th scope="col">कहां</th><th scope="col">क्या मिलता है</th><th scope="col">क्या जांचें</th></tr></thead><tbody>
<tr><th scope="row">BIS में पंजीकृत ज्वैलर</th><td>हॉलमार्क वाले गहने; कई सिक्के और बार भी बेचते हैं</td><td>हर गहने पर BIS लोगो, शुद्धता ग्रेड और HUID; मेकिंग चार्ज लिखित में</td></tr>
<tr><th scope="row">रिफ़ाइनर, बुलियन डीलर और कुछ बैंक</th><td>सिक्के और बार, आम तौर पर 995 या 999 शुद्धता</td><td>प्रति ग्राम भाव बनाम 24 कैरेट रेट, रिफ़ाइनर का निशान, सील बंद पैकिंग, वापस ख़रीदने की शर्तें</td></tr>
<tr><th scope="row">स्टॉक एक्सचेंज, ब्रोकर के ज़रिए</th><td>SEBI से नियमित Gold ETF</td><td>एक्सपेंस रेशियो, डीमैट और ट्रेडिंग खाते के शुल्क</td></tr>
<tr><th scope="row">ऐप और प्लेटफ़ॉर्म</th><td>डिजिटल Gold</td><td>Gold कौन रखता है, उसका ऑडिट कौन करता है, और कौन सा नियामक, अगर कोई है, इस पर नज़र रखता है</td></tr>
</tbody></table></div>
<p>आप जहां से भी ख़रीदें, भाव एक ही राष्ट्रीय रेट के पीछे चलता है। फ़र्क मेकिंग चार्ज, प्रीमियम, शुल्क और वापस बेचने की आसानी में होता है। आज का रेट <a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a> पेज पर है, 24, 22, 18 और 14 कैरेट के लिए।</p>
<h2>क़दम दर क़दम</h2>
<ol>{"".join(f"<li><b>{a}।</b> {b}</li>" for a, b in steps)}</ol>
<h2>BIS हॉलमार्क और HUID</h2>
<p>अधिसूचित ज़िलों में Gold के गहनों पर हॉलमार्किंग 23 जून 2021 से अनिवार्य है। उपभोक्ता मामले मंत्रालय के अनुसार 1 अप्रैल 2023 से हॉलमार्क वाले गहने छह अक्षरों के अल्फ़ान्यूमेरिक HUID (Hallmark Unique Identification) के बिना नहीं बेचे जा सकते। आज के हॉलमार्क में तीन निशान होते हैं: BIS लोगो, शुद्धता ग्रेड और HUID। पुराने चार निशान वाले हॉलमार्क के गहने ग्राहक के पास रखने के लिए मान्य रहते हैं।</p>
<div class="tbl-wrap"><table class="tbl"><caption>BIS के Gold शुद्धता ग्रेड</caption><thead><tr><th scope="col">BIS ग्रेड</th><th scope="col">कैरेट</th><th scope="col">शुद्ध Gold</th></tr></thead><tbody>{grades}</tbody></table></div>
<p>ज़्यादातर पारंपरिक भारतीय गहने 22K916 होते हैं। इस निशान का पूरा मतलब हिंदी में <a href="/hi/guides/what-is-916-gold/">916 Gold क्या है</a> में है।</p>
<p>किसी भी HUID को BIS CARE ऐप के "verify HUID" फ़ीचर में जांच सकते हैं। ऐप ज्वैलर का पंजीकरण, शुद्धता, गहने का प्रकार और हॉलमार्किंग केंद्र दिखाता है। अगर हॉलमार्क वाला गहना बाद में लिखी शुद्धता से कम निकले, तो BIS नियमों के तहत ग्राहक को कमी के मूल्य का दोगुना और जांच का शुल्क मिलता है। ऐप का पूरा तरीका हमारी हिंदी गाइड <a href="/hi/guides/check-bis-hallmark-huid/">Gold पर BIS हॉलमार्क और HUID कैसे चेक करें</a> में है।</p>
<h2>Gold पर GST</h2>
<p>Gold और Gold के गहनों पर GST 3% है। केंद्रीय अप्रत्यक्ष कर और सीमा शुल्क बोर्ड (CBIC) के अनुसार गहनों पर 3% पूरे लेन-देन मूल्य पर लगता है, चाहे मेकिंग चार्ज बिल में अलग लिखा हो या नहीं। यानी ₹1,00,000 के Gold और ₹10,000 के मेकिंग चार्ज वाले गहने पर GST ₹3,300 बनता है।</p>
<p><b>क्या बिना GST के Gold ख़रीद सकते हैं?</b> पंजीकृत विक्रेता से भौतिक Gold नहीं: गहने, सिक्के और बार माल हैं और बिल पर 3% GST लगता है। Gold ETF यूनिट और सॉवरेन Gold बॉन्ड अलग हैं, क्योंकि CGST अधिनियम, 2017 माल को "पैसे और प्रतिभूतियों के अलावा" चल संपत्ति बताता है (धारा 2(52)), इसलिए यूनिट या बॉन्ड पर GST नहीं लगता। उनसे जुड़ी सेवाएं छूट में नहीं हैं: ब्रोकरेज पर GST लगता है। ऐप पर बिकने वाला डिजिटल Gold आपके लिए रखा गया भौतिक Gold है, इसलिए उसके इनवॉइस पर GST की लाइन देखें।</p>
{example}
<h2>आयात शुल्क: 2026 का बदलाव</h2>
<p>भारत में Gold के भाव में आयात शुल्क शामिल है, इसीलिए यह रुपये में बदले गए अंतरराष्ट्रीय स्पॉट भाव से अलग होता है। 13 मई 2026 से सरकार ने Gold पर शुल्क 6% से बढ़ाकर 15% किया: बेसिक कस्टम ड्यूटी 5% से 10%, और कृषि अवसंरचना और विकास उपकर (AIDC) 1% से 5%। Khaleej Times और Business Today ने CBIC की अधिसूचना के हवाले से यह बढ़ोतरी बताई। इससे पहले की 6% दर 24 जुलाई 2024 से लागू थी, जब 15% से कटौती हुई थी।</p>
<div class="tbl-wrap"><table class="tbl"><caption>भारत में Gold पर आयात शुल्क, 2024 से 2026</caption><thead><tr><th scope="col">अवधि</th><th scope="col">बेसिक कस्टम ड्यूटी</th><th scope="col">AIDC</th><th scope="col">कुल शुल्क</th><th scope="col">3% IGST के साथ</th></tr></thead><tbody>
<tr><th scope="row">24 जुलाई 2024 से 12 मई 2026</th><td>5%</td><td>1%</td><td>6%</td><td>लगभग 9.2%</td></tr>
<tr><th scope="row">13 मई 2026 से</th><td>10%</td><td>5%</td><td>15%</td><td>लगभग 18.4%</td></tr>
</tbody></table></div>
<p>शुल्क इनवॉइस के भाव पर नहीं, टैरिफ़ मूल्य पर लगता है। CBIC इसे महीने में लगभग दो बार अमेरिकी डॉलर में बदलता है। 15 दिसंबर 2026 की अधिसूचना संख्या 107/2026-Customs (N.T.) ने 16 दिसंबर 2026 से रिफ़ाइनर के सीरियल नंबर और मीट्रिक वज़न वाले Gold बार (तोला बार को छोड़कर) के लिए यह मूल्य 1,185 अमेरिकी डॉलर प्रति 10 ग्राम तय किया। 15% शुल्क पर इस मूल्य से आयात हुए 10 ग्राम के बार पर IGST से पहले लगभग 178 डॉलर शुल्क बनता है। टैरिफ़ मूल्य दुनिया के भाव के साथ चलता है और कुछ ही हफ़्तों में फिर बदलता है, इसलिए भरोसा करने से पहले मौजूदा दर CBIC से जांच लें।</p>
<h2>विदेश से Gold के गहने लाना</h2>
<p>Baggage Rules, 2026 के तहत एक साल से ज़्यादा विदेश में रहे पात्र यात्री महिला होने पर 40 ग्राम और बाकी सभी 20 ग्राम तक Gold के गहने बिना ड्यूटी ला सकते हैं। 2026 के नियमों ने पुरानी मूल्य सीमा हटा दी, अब सिर्फ़ वज़न की सीमा है। बार और सिक्कों पर ड्यूटी और हवाई अड्डे पर घोषणा का तरीका हमारे हिंदी गाइड <a href="/hi/guides/bringing-gold-to-india-from-abroad/">विदेश से भारत कितना Gold ला सकते हैं</a> में है।</p>
<h2>सिक्के, बार और पेपर Gold</h2>
<ul>
<li><b>सिक्के और बार।</b> ज्वैलर, कुछ बैंक और रिफ़ाइनर बेचते हैं, आम तौर पर 24 कैरेट 995 या 999 शुद्धता में। प्रति ग्राम भाव 24 कैरेट रेट से मिलाएं।</li>
<li><b>Gold ETF।</b> SEBI से नियमित एक्सचेंज ट्रेडेड फ़ंड जो भौतिक Gold रखते हैं। डीमैट और ट्रेडिंग खाता चाहिए। विस्तार से <a href="/guides/gold-etfs-explained/">Gold ETFs explained</a> (अंग्रेज़ी में) में।</li>
<li><b>डिजिटल Gold।</b> ऐप और प्लेटफ़ॉर्म बेचते हैं। इस्तेमाल से पहले देखें कि Gold कौन रखता है, ऑडिट कौन करता है और कौन सा नियामक, अगर कोई है, इस पर नज़र रखता है।</li>
</ul>
<h2>भुगतान कैसे करें</h2>
<p>आयकर अधिनियम, 1961 की धारा 269ST के तहत कोई व्यक्ति एक व्यक्ति से एक दिन में, एक लेन-देन में या एक मौक़े के लिए ₹2 लाख या उससे ज़्यादा नकद नहीं ले सकता, और आयकर विभाग इसका जुर्माना ली गई पूरी रकम बताता है (धारा 271DA)। इसलिए बड़ी ख़रीद पर ज्वैलर नकद के अलावा भुगतान मांगेगा। भुगतान का रिकॉर्ड बिल के साथ रखें: बिल और भुगतान के रिकॉर्ड से ही परिवार दिखा पाता है कि उसका Gold कहां से आया। आयकर अधिनियम, 2025 पुराने अधिनियम की कई धाराओं के नंबर बदलता है, इसलिए मौजूदा प्रावधान आयकर विभाग से जांच लें।</p>
<p>ख़रीदे गहने <a href="/hi/my-gold/">मेरा Gold खज़ाना</a> में तोला या ग्राम में जोड़ें, तो IBJA रेट पर उनकी आज की कीमत दिखती रहेगी।</p>
<p class="small muted">यह पेज सामान्य जानकारी है, क़ानूनी या टैक्स सलाह नहीं। Gold Tally International भाव का अनुमान नहीं लगाता और किसी को ख़रीदने या बेचने की सलाह नहीं देता।</p>
</div><div><h2 style="margin-bottom:12px">अक्सर पूछे जाने वाले सवाल</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">और पढ़ें</h2>
<ul>
<li><a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a>: 24, 22, 18 और 14 कैरेट का IBJA रेट। हिंदी में।</li>
<li><a href="/hi/guides/bringing-gold-to-india-from-abroad/">विदेश से भारत कितना Gold ला सकते हैं</a>: 2026 की ड्यूटी-फ़्री सीमा। हिंदी में।</li>
<li><a href="/guides/how-to-buy-gold-in-india/">How to buy gold in India</a>: इस पेज का अंग्रेज़ी संस्करण, शहरों के रेट पेजों के लिंक के साथ।</li>
<li><a href="/guides/gold-making-charges-explained/">Gold making charges explained</a>: मेकिंग चार्ज के पूरे बिल (अंग्रेज़ी में)।</li>
<li><a href="/tools/jewellery-price-calculator/">Jewellery price calculator</a>: रेट, मेकिंग चार्ज और GST से पूरा भाव (अंग्रेज़ी में)।</li>
<li><a href="/hi/guides/how-to-pay-tax-on-selling-gold-in-india/">Gold बेचने पर टैक्स</a>: 24 महीने के बाद 12.5%, विरासत का Gold और SGB। हिंदी में।</li>
<li><a href="/hi/guides/selling-gold-in-india/">भारत में Gold कैसे बेचें</a>: भाव, कटौती, एक्सचेंज और ₹2 लाख नक़द सीमा। हिंदी में।</li>
</ul>
{sources_html(SRC_BUY_IN)}</div></div></div></section>'''
    title = "भारत में Gold कैसे ख़रीदें: हॉलमार्क, GST और बिल की जांच"
    desc = "भारत में Gold कैसे ख़रीदें: BIS हॉलमार्क और HUID की जांच, 3% GST, 2026 में 15% आयात शुल्क, मेकिंग चार्ज की तुलना, नकद की सीमा और बिल में क्या लिखा हो।"
    url = DOMAIN + "/hi/guides/how-to-buy-gold-in-india/"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": url, "inLanguage": "hi", "description": desc,
           "datePublished": "2026-12-27", "dateModified": "2026-12-27", "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": "भारत में Gold ख़रीदने के क़दम", "inLanguage": "hi",
             "step": [{"@type": "HowToStep", "position": i + 1, "name": a, "text": b} for i, (a, b) in enumerate(steps)]}
    page("/hi/guides/how-to-buy-gold-in-india/", title, desc, body, schema=[art, howto, faq_ld(faqs)],
         crumbs=[(None, "भारत में Gold ख़रीदना")], nav="guides", og_type="article", priority="0.8", lang="hi",
         alt_of="/guides/how-to-buy-gold-in-india/")


buy_page()


# Hindi twin of /guides/check-bis-hallmark-huid/ (A12, 28 Dec 2026). Facts and sources mirror the English guide
# (PIB 4 March 2023 and 4 December 2025, BIS hallmarking FAQ, Business Standard 21 July 2025).
SRC_HUID = [
    ("उपभोक्ता मामले मंत्रालय, PIB प्रेस विज्ञप्ति, 4 मार्च 2023: 1 अप्रैल 2023 से छह अंकों का HUID अनिवार्य (Verify HUID, मुआवज़ा)", "https://pib.gov.in/PressReleasePage.aspx?PRID=1904262"),
    ("उपभोक्ता मामले मंत्रालय, PIB प्रेस विज्ञप्ति, 4 दिसंबर 2025: अनिवार्य HUID की स्थिति (373 ज़िले, 56 करोड़ गहने, BIS CARE ऐप, चांदी पर HUID)", "https://pib.gov.in/PressReleasePage.aspx?PRID=2198764"),
    ("उपभोक्ता मामले मंत्रालय, PIB प्रेस विज्ञप्ति, 13 मार्च 2026: अनिवार्य हॉलमार्किंग के छठे चरण में 7 नए ज़िले (कुल 380)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2239540&reg=48&lang=2"),
    ("भारतीय मानक ब्यूरो (BIS): अनिवार्य Gold हॉलमार्किंग के तहत ज़िलों की चरणवार सूची (3 अगस्त 2026 तक के चरण)", "https://www.bis.gov.in/wp-content/uploads/2026/09/Phase-wise-coverage-of-districts-under-gold-mandatory-hallmarking.pdf"),
    ("भारतीय मानक ब्यूरो (BIS): हॉलमार्किंग FAQ (IS 1417 के ग्रेड)", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq"),
    ("Business Standard, 21 जुलाई 2025: 9 कैरेट Gold को BIS हॉलमार्किंग की मंज़ूरी", "https://www.business-standard.com/india-news/9-carat-gold-gets-bis-hallmarking-approval-affordable-jewellery-125072100728_1.html"),
]


def hallmark_page():
    g = (IN or {}).get("gold", {})
    when = hi_date(IN_DATE) if IN_DATE else ""
    example = ('<p>एक उदाहरण: 20 ग्राम का गहना अगर सच में 22K916 है, तो उसमें लगभग 18.3 ग्राम शुद्ध Gold है। अगर वही गहना असल में 18 कैरेट निकले, '
               'तो उसमें सिर्फ़ 15 ग्राम शुद्ध Gold होगा। यानी 3 ग्राम से ज़्यादा Gold का फ़र्क।</p>')
    if g.get("22") and g.get("18"):
        v22, v18 = 20 * g["22"], 20 * g["18"]
        example += (f'<div class="tbl-wrap"><table class="tbl"><caption>{when} के IBJA रेट पर 20 ग्राम का गहना: 22 कैरेट बनाम 18 कैरेट (उदाहरण के आंकड़े, मेकिंग चार्ज और GST के बिना)</caption>'
                    f'<thead><tr><th scope="col">शुद्धता</th><th scope="col">IBJA रेट, प्रति ग्राम</th><th scope="col">20 ग्राम की कीमत</th></tr></thead><tbody>'
                    f'<tr><th scope="row">22K916</th><td>{rs(g["22"])}</td><td>{rs(v22)}</td></tr>'
                    f'<tr><th scope="row">18K750</th><td>{rs(g["18"])}</td><td>{rs(v18)}</td></tr>'
                    f'<tr><th scope="row">फ़र्क</th><td></td><td>{rs(v22 - v18)}</td></tr></tbody></table></div>'
                    f'<p>इस उदाहरण में ग़लत शुद्धता का मतलब {rs(v22 - v18)} कम कीमत का Gold है। यह हिसाब {when} के IBJA रेट पर है, और रेट रोज़ बदलता है। आज का रेट <a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a> पेज पर है।</p>')
    steps = [
        ("BIS CARE ऐप इंस्टॉल करें", "यह भारतीय मानक ब्यूरो का मुफ़्त ऐप है, Google Play Store और Apple App Store दोनों पर।"),
        ("Verify HUID चुनें", "ऐप खोलें और \"Verify HUID\" विकल्प पर जाएं।"),
        ("गहने पर HUID पढ़ें", "कोड बहुत छोटा होता है। दुकान का लेंस (लूप) या फ़ोन कैमरे का ज़ूम इस्तेमाल करें।"),
        ("छह अक्षर टाइप करके भेजें", "अक्षर O और अंक 0 जैसे मिलते-जुलते अक्षरों पर ध्यान दें।"),
        ("नतीजा गहने और बिल से मिलाएं", "ऐप ज्वैलर का नाम और पंजीकरण नंबर, शुद्धता, गहने का प्रकार और हॉलमार्किंग केंद्र दिखाता है। ये तीनों जगह एक जैसे हों।"),
    ]
    faqs = [
        ("BIS हॉलमार्क क्या है?",
         "BIS हॉलमार्क भारतीय मानक ब्यूरो की योजना के तहत लगने वाला आधिकारिक निशान है, जो BIS से मान्यता प्राप्त जांच और हॉलमार्किंग केंद्र में जांच के बाद Gold के गहने की शुद्धता प्रमाणित करता है। इसके तीन हिस्से हैं: BIS लोगो, 22K916 जैसा शुद्धता ग्रेड और छह अक्षरों का HUID।"),
        ("Gold पर HUID क्या होता है?",
         "HUID का मतलब Hallmark Unique Identification है। यह अक्षरों और अंकों का छह अक्षरों वाला कोड है जो भारत में हॉलमार्क वाले हर गहने पर अलग होता है। इसे BIS CARE ऐप के Verify HUID में डालकर जांचा जाता है।"),
        ("HUID नंबर कैसे चेक करें?",
         "BIS CARE ऐप खोलें, Verify HUID चुनें, गहने पर लिखे छह अक्षर टाइप करें और भेजें। ऐप जो ज्वैलर, शुद्धता और गहने का प्रकार दिखाए, उसे गहने और बिल से मिलाएं।"),
        ("क्या बिना HUID वाला गहना नकली है?",
         "ज़रूरी नहीं। HUID से पहले ख़रीदे गए या कभी हॉलमार्क न हुए पुराने गहने असली हो सकते हैं। बेचने या बदलने से पहले उनकी शुद्धता की जांच करवाएं।"),
        ("HUID कब से अनिवार्य है?",
         "छह अक्षरों वाला HUID 1 जुलाई 2021 से शुरू हुआ। 1 अप्रैल 2023 से सिर्फ़ HUID वाले हॉलमार्क Gold गहने ही बेचे जा सकते हैं।"),
        ("916 हॉलमार्क का मतलब क्या है?",
         "916 का मतलब है कि गहने में 1000 में से 916 हिस्से, यानी 91.6%, शुद्ध Gold है। यह 22 कैरेट है, और BIS ग्रेड में 22K916 लिखा जाता है।"),
    ]
    grades = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in
                     [("24K995", "24 कैरेट", "99.5%"), ("23K958", "23 कैरेट", "95.8%"), ("22K916", "22 कैरेट", "91.6%"),
                      ("20K833", "20 कैरेट", "83.3%"), ("18K750", "18 कैरेट", "75%"), ("14K585", "14 कैरेट", "58.5%"), ("9K375", "9 कैरेट", "37.5%")])
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Gold पर BIS हॉलमार्क और HUID कैसे चेक करें</h1>
<p class="lede"><b>BIS हॉलमार्क भारत में बिकने वाले Gold के गहनों पर शुद्धता का आधिकारिक निशान है, और इसके तीन हिस्से होते हैं: BIS लोगो, 22K916 जैसा शुद्धता ग्रेड और छह अक्षरों का HUID, जो हर गहने पर अलग होता है।</b> HUID जांचने के लिए मुफ़्त BIS CARE ऐप खोलें, "Verify HUID" चुनें और कोड डालें: ऐप ज्वैलर, शुद्धता और गहने का प्रकार दिखाता है। अगर कोई रिकॉर्ड न मिले या जानकारी गहने से मेल न खाए, तो भुगतान से पहले ज्वैलर से पूछें।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>हॉलमार्क के तीन निशान</h2>
<div class="tbl-wrap"><table class="tbl"><caption>BIS हॉलमार्क के तीन निशान</caption><thead><tr><th scope="col">निशान</th><th scope="col">क्या बताता है</th><th scope="col">क्या देखें</th></tr></thead><tbody>
<tr><th scope="row">BIS लोगो</th><td>गहने की जांच और हॉलमार्किंग भारतीय मानक ब्यूरो की योजना के तहत हुई</td><td>छोटा तिकोना लोगो</td></tr>
<tr><th scope="row">शुद्धता ग्रेड</th><td>कैरेट और शुद्धता, जैसे 22K916</td><td>बिल पर लिखे कैरेट से मेल खाए</td></tr>
<tr><th scope="row">HUID</th><td>अक्षरों और अंकों का छह अक्षरों वाला कोड, हर गहने का अलग</td><td>साफ़ और पूरे छह अक्षर</td></tr>
</tbody></table></div>
<p>पुराने हॉलमार्क में चार निशान होते थे, जिनमें ज्वैलर का निशान, जांच केंद्र का निशान और साल का अक्षर था। 1 जुलाई 2021 से छह अक्षरों के HUID ने यह तरीका बदल दिया। उपभोक्ता मामले मंत्रालय के अनुसार 1 अप्रैल 2023 से ज्वैलर सिर्फ़ HUID वाले हॉलमार्क Gold गहने ही बेच सकते हैं। ग्राहकों के पास पहले से रखे पुराने हॉलमार्क वाले गहने मान्य रहते हैं।</p>
<p>हॉलमार्किंग पूरे देश में नहीं, अधिसूचित ज़िलों में अनिवार्य है। मंत्रालय के अनुसार दिसंबर 2025 तक ये 373 ज़िले थे, जबकि 23 जून 2021 को शुरुआत 256 ज़िलों से हुई थी। तब तक 56 करोड़ से ज़्यादा गहनों पर हॉलमार्क लग चुका था। 2 मार्च 2026 से लागू छठे चरण में 7 नए ज़िले जुड़े, जिससे कुल संख्या 380 हो गई (PIB, 13 मार्च 2026)। भारतीय मानक ब्यूरो की चरणवार ज़िला सूची में 28 अप्रैल 2026 के आदेश से 5 और 3 अगस्त 2026 के आदेश से 7 और ज़िले जुड़े, यानी कुल 392 ज़िले। यह सूची हर कुछ महीनों में बदलती है, इसलिए अपने ज़िले की स्थिति BIS वेबसाइट की मौजूदा सूची में देखें।</p>
<h2>शुद्धता ग्रेड कैसे पढ़ें</h2>
<p>ग्रेड में पहले कैरेट और फिर हज़ार में शुद्धता लिखी होती है। Gold के गहनों के आम ग्रेड ये हैं:</p>
<div class="tbl-wrap"><table class="tbl"><caption>BIS के Gold शुद्धता ग्रेड</caption><thead><tr><th scope="col">BIS ग्रेड</th><th scope="col">कैरेट</th><th scope="col">शुद्ध Gold</th></tr></thead><tbody>{grades}</tbody></table></div>
<p>जुलाई 2025 में 9 कैरेट (375) को हॉलमार्किंग ग्रेड में जोड़ा गया, इसलिए कम कीमत वाले 9 कैरेट गहनों पर भी अब BIS हॉलमार्क लग सकता है। ज़्यादातर पारंपरिक भारतीय गहने 22K916 होते हैं, और हीरे या नग जड़े गहने आम तौर पर 18K750। 22 कैरेट का पूरा मतलब हिंदी में <a href="/hi/guides/what-is-916-gold/">916 Gold क्या है</a> में है, और हर ग्रेड का हिसाब <a href="/tools/karat-purity-converter/">karat and purity converter</a> से कर सकते हैं।</p>
<h2>HUID कैसे चेक करें: क़दम दर क़दम</h2>
<ol>{"".join(f"<li><b>{a}।</b> {b}</li>" for a, b in steps)}</ol>
<p>सही रिकॉर्ड यह पक्का करता है कि कोड किसी हॉलमार्क वाले गहने के लिए जारी हुआ था। ऐप बिल का वज़न नहीं दिखाता, इसलिए वज़न दुकान के तराज़ू पर अलग से जांचें।</p>
<h2>कुछ मेल न खाए तो क्या करें</h2>
<ul>
<li>ऐप कोई रिकॉर्ड न दिखाए, तो पहले देखें कि कोड सही टाइप हुआ है।</li>
<li>शुद्धता या गहने का प्रकार मेल न खाए, तो ज्वैलर से लिखित में कारण लिए बिना न ख़रीदें।</li>
<li>हॉलमार्किंग से जुड़ी शिकायत BIS CARE ऐप से दर्ज की जा सकती है।</li>
<li>BIS नियम, 2018 के तहत अगर हॉलमार्क वाला गहना लिखी शुद्धता से कम निकले, तो ग्राहक को उस वज़न पर कमी के मूल्य का दोगुना और जांच का शुल्क मुआवज़े के रूप में मिलता है।</li>
</ul>
<h2>हॉलमार्क से कीमत पर क्या फ़र्क पड़ता है</h2>
<p>Gold के गहने की कीमत इस पर टिकी है कि उसमें कितना शुद्ध Gold है। इसलिए हॉलमार्क की शुद्धता और बिल का कैरेट एक होना ज़रूरी है।</p>
{example}
<h2>बिना HUID के पुराने गहने</h2>
<p>HUID का नियम हॉलमार्क वाले गहने बेचने वाले ज्वैलरों पर लागू होता है। HUID से पहले ख़रीदे गए या कभी हॉलमार्क न हुए अपने पुराने गहने रखने, पहनने या बेचने पर यह रोक नहीं लगाता। ऐसे गहने बेचते या बदलते समय ज्वैलर उनकी शुद्धता जांचेगा, अक्सर XRF मशीन से, और नतीजे पर दाम लगाएगा। जांच का नतीजा देखें और एक से ज़्यादा दुकानों के दाम मिलाएं। बेचने का पूरा तरीका और ज्वैलर की कटौती हमारी हिंदी गाइड <a href="/hi/guides/selling-gold-in-india/">भारत में Gold कैसे बेचें</a> में है।</p>
<h2>चांदी पर भी HUID</h2>
<p>भारत में चांदी की हॉलमार्किंग स्वैच्छिक है, पर 1 सितंबर 2025 से हॉलमार्क वाली हर चांदी की चीज़ पर भी छह अक्षरों का HUID ज़रूरी है, उपभोक्ता मामले मंत्रालय के अनुसार। उसे भी BIS CARE ऐप के Verify HUID से इसी तरह जांचा जाता है।</p>
<p>ख़रीदे गए गहनों को <a href="/hi/my-gold/">मेरा Gold खज़ाना</a> में ग्राम या तोला और कैरेट के साथ जोड़ें, तो IBJA रेट पर उनकी आज की कीमत दिखती रहेगी। ख़रीदारी के बाकी क़दम, GST और मेकिंग चार्ज हमारी हिंदी गाइड <a href="/hi/guides/how-to-buy-gold-in-india/">भारत में Gold कैसे ख़रीदें</a> में हैं।</p>
<p class="small muted">यह पेज सामान्य जानकारी है, क़ानूनी सलाह नहीं। नियम बदल सकते हैं, इसलिए मौजूदा नियम BIS से जांच लें। Gold Tally International भाव का अनुमान नहीं लगाता और किसी को ख़रीदने या बेचने की सलाह नहीं देता।</p>
</div><div><h2 style="margin-bottom:12px">अक्सर पूछे जाने वाले सवाल</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">और पढ़ें</h2>
<ul>
<li><a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a>: 24, 22, 18 और 14 कैरेट का IBJA रेट। हिंदी में।</li>
<li><a href="/hi/guides/how-to-buy-gold-in-india/">भारत में Gold कैसे ख़रीदें</a>: हॉलमार्क, GST और बिल की जांच। हिंदी में।</li>
<li><a href="/hi/guides/bringing-gold-to-india-from-abroad/">विदेश से भारत कितना Gold ला सकते हैं</a>: 2026 की ड्यूटी-फ़्री सीमा। हिंदी में।</li>
<li><a href="/guides/check-bis-hallmark-huid/">BIS hallmark and HUID</a>: इस पेज का अंग्रेज़ी संस्करण।</li>
<li><a href="/guides/gold-hallmarks-explained/">Gold hallmarks explained</a>: दूसरे देशों के हॉलमार्क (अंग्रेज़ी में)।</li>
</ul>
{sources_html(SRC_HUID)}</div></div></div></section>'''
    title = "Gold पर BIS हॉलमार्क और HUID कैसे चेक करें"
    desc = "Gold पर BIS हॉलमार्क के तीन निशान, 22K916 जैसे शुद्धता ग्रेड, और BIS CARE ऐप में HUID चेक करने के 5 क़दम। गड़बड़ी मिले तो क्या करें और मुआवज़े का नियम।"
    url = DOMAIN + "/hi/guides/check-bis-hallmark-huid/"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": url, "inLanguage": "hi", "description": desc,
           "datePublished": "2026-12-28", "dateModified": "2026-12-28", "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": "BIS CARE ऐप में HUID कैसे चेक करें", "inLanguage": "hi",
             "step": [{"@type": "HowToStep", "position": i + 1, "name": a, "text": b} for i, (a, b) in enumerate(steps)]}
    page("/hi/guides/check-bis-hallmark-huid/", title, desc, body, schema=[art, howto, faq_ld(faqs)],
         crumbs=[(None, "BIS हॉलमार्क और HUID")], nav="guides", og_type="article", priority="0.8", lang="hi",
         alt_of="/guides/check-bis-hallmark-huid/")


hallmark_page()


# Hindi twin of /guides/how-to-pay-tax-on-selling-gold-in-india/ (A12, 29 Dec 2026). Every rule, rate, date and section
# number mirrors the English guide (A02, 10 Dec, updated 15 Dec, checked by A10 and A11) and carries its sources.
# The sale price in the example is the dated IBJA 24K rate from local-rates.json "IN"; the purchase cost is an
# illustrative figure, labelled as such, exactly as on the English page.
SRC_TAX_IN = [
    ("आयकर विभाग: दीर्घकालिक पूंजीगत लाभ पर टैक्स (ट्यूटोरियल, वित्त अधिनियम 2025 तक संशोधित)", "https://incometaxindia.gov.in/Tutorials/15-%20LTCG.pdf"),
    ("आयकर विभाग: धारा 112, दीर्घकालिक पूंजीगत लाभ पर टैक्स", "https://www.incometaxindia.gov.in/w/section-112-63"),
    ("आयकर विभाग: अल्पकालिक पूंजीगत लाभ पर टैक्स", "https://www.incometaxindia.gov.in/w/tax-on-short-term-capital-gains%E2%80%8B"),
    ("आयकर विभाग: पूंजीगत लाभ शीर्ष के तहत आय", "https://incometaxindia.gov.in/Documents/Left%20Menu/income-from-capital-gains.htm"),
    ("आयकर विभाग: पूंजीगत लाभ", "https://incometaxindia.gov.in/w/capital-gain"),
    ("आयकर विभाग, प्रेस विज्ञप्ति: आयकर अधिनियम, 2025 1 अप्रैल 2026 से लागू", "https://www.incometaxindia.gov.in/documents/d/guest/press-release-income-tax-act-2025-comes-into-force-from-01-april-2026-pdf"),
    ("Business Today: 1 अप्रैल 2026 से SGB पर छूट सिर्फ़ मूल ख़रीदार को, परिपक्वता तक रखने पर", "https://www.businesstoday.in/personal-finance/investment/story/up-to-39-tax-on-sgb-gains-investors-face-up-tough-tax-trap-after-budget-2026-clarifies-exemption-rules-514178-2026-02-02"),
    ("NISM: बजट 2026 से Sovereign Gold Bond पर टैक्स कैसे बदला", "https://www.nism.ac.in/blog/how-budget-2026-changes-sovereign-gold-bond-sgb-taxation"),
]


def tax_page():
    tb = lambda cap, head, rows: ('<div class="tbl-wrap"><table class="tbl"><caption>' + cap + '</caption><thead><tr>'  # noqa: E731
                                  + "".join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead><tbody>'
                                  + "".join('<tr><th scope="row">' + r[0] + "</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
                                  + "</tbody></table></div>")
    steps = [
        ("ख़रीद की तारीख़ और लागत निकालें", "हर गहने या सिक्के का बिल ढूंढें। विरासत या तोहफ़े में मिले Gold के लिए पिछले मालिक की ख़रीद की तारीख़ और लागत ली जाती है। 1 अप्रैल 2001 से पहले लिए गए Gold के लिए लागत की जगह 1 अप्रैल 2001 का उचित बाज़ार मूल्य लिया जा सकता है।"),
        ("देखें कि Gold कितने समय रखा", "गहने, सिक्के और बिस्किट जैसा भौतिक Gold 24 महीने से ज़्यादा रखा हो तो दीर्घकालिक पूंजीगत संपत्ति है। 24 महीने या उससे कम रखा हो तो लाभ अल्पकालिक है।"),
        ("लाभ का हिसाब लगाएं", "बिक्री की रकम में से ख़रीद की लागत घटाएं। 23 जुलाई 2024 या उसके बाद बेचे गए Gold पर इंडेक्सेशन नहीं मिलता।"),
        ("सही दर लगाएं", "23 जुलाई 2024 से दीर्घकालिक लाभ पर 12.5% टैक्स है। अल्पकालिक लाभ आपकी कुल आय में जुड़ता है और आपके स्लैब की दर से टैक्स लगता है।"),
        ("छूट देखें", "धारा 54F के तहत दीर्घकालिक लाभ रिहायशी मकान में लगाने पर, शर्तों के साथ, छूट मिल सकती है। इस पर भरोसा करने से पहले टैक्स सलाहकार से पुष्टि करें।"),
        ("रिटर्न में दिखाएं", "लाभ को आयकर रिटर्न में पूंजीगत लाभ शीर्ष में दिखाएं, और ख़रीद और बिक्री के काग़ज़ संभाल कर रखें।"),
    ]
    g24 = ((IN or {}).get("gold") or {}).get("24")
    when = hi_date(IN_DATE) if IN_DATE else ""
    cost_pg, w = 4800, 50
    if g24:
        sale, cost = w * g24, w * cost_pg
        gain = sale - cost
        lt = gain * 0.125 * 1.04
        example = (f'<p class="callout"><b>उदाहरण, असली सौदा नहीं:</b> मान लीजिए आपने 50 ग्राम 24 कैरेट Gold के बिस्किट {rs(cost_pg)} प्रति ग्राम की <b>उदाहरण लागत</b> पर ख़रीदे '
                   f'और 24 महीने से ज़्यादा रखकर 23 जुलाई 2024 के बाद {when} के IBJA रेट, {rs(g24)} प्रति ग्राम, पर बेचे। लागत का आंकड़ा सिर्फ़ हिसाब दिखाने के लिए है, कोई पुराना रेट नहीं।</p>'
                   + tb("भारत में 50 ग्राम Gold बेचने पर पूंजीगत लाभ टैक्स का उदाहरण", ["मद", "उदाहरण का आंकड़ा"], [
                       [f"बिक्री की रकम, 50 ग्राम × {rs(g24)}", rs(sale)],
                       [f"ख़रीद की लागत, 50 ग्राम × {rs(cost_pg)}", rs(cost)],
                       ["दीर्घकालिक पूंजीगत लाभ", rs(gain)],
                       ["12.5% टैक्स और 4% सेस", rs(lt)],
                       ["अगर 24 महीने के भीतर बेचा होता", rs(gain) + " आपकी आय में जुड़ता, स्लैब की दर से टैक्स"],
                   ]) + f'<p>IBJA रेट रोज़ बदलता है और इसमें GST और मेकिंग चार्ज नहीं है। आज का रेट <a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a> पेज पर है, और अपने गहनों की आज की कीमत <a href="/hi/my-gold/">मेरा Gold खज़ाना</a> में देख सकते हैं।</p>')
    else:
        example = '<p>आज का रेट <a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a> पेज पर है।</p>'
    faqs = [
        ("भारत में Gold बेचने पर कितना टैक्स लगता है?", "23 जुलाई 2024 या उसके बाद बिक्री पर, 24 महीने से ज़्यादा रखे Gold के लाभ पर 12.5% टैक्स और सेस लगता है, बिना इंडेक्सेशन के। 24 महीने या उससे कम रखे Gold का लाभ आपकी आय में जुड़ता है और स्लैब की दर से टैक्स लगता है।"),
        ("क्या विरासत में मिले Gold को बेचने पर टैक्स लगता है?", "हां, बेचने पर लाभ पर टैक्स लगता है। लागत पिछले मालिक की लागत मानी जाती है और उनके रखने का समय आपके समय में जुड़ता है, इसलिए लाभ आम तौर पर दीर्घकालिक होता है।"),
        ("क्या Gold पर अब भी इंडेक्सेशन मिलता है?", "23 जुलाई 2024 या उसके बाद बेचे गए Gold पर नहीं। आयकर विभाग के अनुसार उस तारीख़ के बाद इंडेक्सेशन सिर्फ़ 23 जुलाई 2024 से पहले ख़रीदी गई ज़मीन या मकान पर, निवासी व्यक्ति और HUF के लिए बचा है।"),
        ("क्या Sovereign Gold Bond भुनाने पर टैक्स लगता है?", "1 अप्रैल 2026 से छूट सिर्फ़ उसे मिलती है जिसने मूल निर्गम में बॉन्ड लिया और परिपक्वता तक रखा। समय से पहले भुनाने पर, पांचवें साल के बाद भी, और एक्सचेंज से ख़रीदे बॉन्ड पर पूंजीगत लाभ टैक्स लगता है।"),
        ("क्या पहने जाने वाले Gold के गहने बेचने पर भी टैक्स है?", "हां, लाभ पर टैक्स लग सकता है। आयकर विभाग Gold, चांदी और प्लैटिनम के गहनों को पूंजीगत संपत्ति मानता है, चाहे वे निजी इस्तेमाल के लिए रखे हों।"),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Gold बेचने पर टैक्स: 24 महीने के बाद 12.5%</h1>
<p class="lede"><b>भारत में 24 महीने से ज़्यादा रखा Gold दीर्घकालिक पूंजीगत संपत्ति है, और 23 जुलाई 2024 या उसके बाद बेचने पर उसके लाभ पर 12.5% टैक्स लगता है, बिना इंडेक्सेशन के।</b> 24 महीने या उससे कम रखे Gold का लाभ अल्पकालिक है: वह आपकी कुल आय में जुड़ता है और आपके स्लैब की दर से टैक्स लगता है। पहने जाने वाले गहने भी पूंजीगत संपत्ति हैं, इसलिए यही नियम गहनों, सिक्कों और बिस्किट पर लागू है।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<p class="callout">टैक्स के नियम बदलते रहते हैं। यह पेज आयकर विभाग की प्रकाशित जानकारी पर है, जैसी दिसंबर 2026 में जांची गई। रिटर्न भरने से पहले मौजूदा दरें और अपनी स्थिति किसी चार्टर्ड अकाउंटेंट या आयकर विभाग से पक्की कर लें।</p>
<h2>क़दम दर क़दम</h2>
<ol>{"".join(f"<li><b>{a}।</b> {b}</li>" for a, b in steps)}</ol>
<h2>क्या Gold के गहने पूंजीगत संपत्ति हैं?</h2>
<p>हां। कपड़े और फ़र्नीचर जैसी निजी चीज़ें पूंजीगत संपत्ति नहीं हैं, पर आयकर विभाग साफ़ कहता है कि Gold, चांदी और प्लैटिनम के गहने निजी इस्तेमाल के लिए रखे हों तब भी पूंजीगत संपत्ति हैं। इसलिए उन्हें बेचने पर पूंजीगत लाभ बन सकता है। Gold के बिस्किट और सिक्के भी इसी तरह पूंजीगत संपत्ति हैं, और विभाग के दीर्घकालिक लाभ वाले ट्यूटोरियल का अपना उदाहरण भी भौतिक Gold का है।</p>
<p>कुछ Gold उत्पाद पूंजीगत संपत्ति की परिभाषा से बाहर हैं: 1977 और 1980 में जारी Gold बॉन्ड, Gold Deposit Bond, और Gold Monetisation Scheme, 2015 के जमा प्रमाणपत्र।</p>
<h2>अल्पकालिक या दीर्घकालिक: 24 महीने का नियम</h2>
<p>कितने समय Gold रखा, इसी से दर तय होती है। आयकर विभाग के अनुसार 24 महीने से ज़्यादा रखी संपत्ति दीर्घकालिक है, जबकि सूचीबद्ध शेयर और इक्विटी फ़ंड की यूनिट 12 महीने बाद दीर्घकालिक हो जाती हैं। 23 जुलाई 2024 से पहले की बिक्री पर आम अवधि 36 महीने थी।</p>
{tb("भारत में भौतिक Gold पर दीर्घकालिक पूंजीगत लाभ टैक्स", ["Gold कब बेचा", "दीर्घकालिक, अगर इतना रखा", "दीर्घकालिक दर", "इंडेक्सेशन"], [
    ["23 जुलाई 2024 से पहले", "36 महीने से ज़्यादा", "20%", "मिलता था"],
    ["23 जुलाई 2024 या उसके बाद", "24 महीने से ज़्यादा", "12.5%", "नहीं मिलता"],
])}
<p>Gold और चांदी समेत, सूचीबद्ध इक्विटी के अलावा दूसरी संपत्तियों के अल्पकालिक लाभ पर आपकी कुल आय वाली सामान्य दरें लगती हैं, और धारा 80C से 80U की कटौतियां इनके सामने ली जा सकती हैं। वित्त वर्ष 2025 से 26 के अपने उदाहरण में विभाग 60 साल से कम उम्र के निवासी व्यक्ति के लिए पुरानी व्यवस्था के ये स्लैब लेता है:</p>
{tb("आयकर विभाग के उदाहरण में अल्पकालिक लाभ के स्लैब, वित्त वर्ष 2025 से 26, पुरानी व्यवस्था", ["कुल आय", "विभाग के उदाहरण में दर"], [
    ["₹2.5 लाख तक", "शून्य"],
    ["₹2.5 लाख से ₹5 लाख", "5%"],
    ["₹5 लाख से ₹10 लाख", "20%"],
    ["₹10 लाख से ऊपर", "30%"],
    ["स्वास्थ्य और शिक्षा सेस", "टैक्स का 4%"],
])}
<p>ये उस उदाहरण की दरें हैं, ज़रूरी नहीं कि आप पर यही लागू हों। देखें कि आप किस टैक्स व्यवस्था में हैं और उसके मौजूदा स्लैब क्या हैं।</p>
<p>Gold ETF और Gold म्यूचुअल फ़ंड की अवधि और दर के अपने नियम हैं, जो फ़ंड की श्रेणी और यूनिट ख़रीदने की तारीख़ पर टिके हैं। बेचने से पहले फ़ंड हाउस का टैक्स नोट और मौजूदा क़ानून देखें। फ़ंड कैसे काम करते हैं, यह हमारी <a href="/guides/gold-etfs-explained/">Gold ETF</a> गाइड (अंग्रेज़ी में) में है।</p>
<h2>एक उदाहरण से हिसाब</h2>
{example}
<h2>विरासत या तोहफ़े में मिले Gold की लागत क्या मानी जाती है?</h2>
<p>तोहफ़े या विरासत में मिले Gold पर आयकर विभाग पिछले मालिक की लागत को आपकी लागत मानता है, और पिछले मालिक ने जितने समय Gold रखा, वह आपकी अवधि में जुड़ जाता है। इसलिए माता-पिता का बरसों पहले ख़रीदा Gold बेचने पर लाभ आम तौर पर दीर्घकालिक होता है।</p>
<p>1 अप्रैल 2001 से पहले लिए गए Gold के लिए मूल क़ीमत की जगह 1 अप्रैल 2001 का उचित बाज़ार मूल्य लागत माना जा सकता है। उस मूल्य का सबूत, जैसे वैल्यूएशन रिपोर्ट, रखें। परिवार के Gold को तौलने और सूची बनाने का तरीका हमारी <a href="/guides/how-to-value-inherited-gold/">inherited gold</a> गाइड (अंग्रेज़ी में) में है।</p>
<h2>Gold के कौन से लेन-देन बिक्री नहीं माने जाते?</h2>
<ul>
<li><b>Sovereign Gold Bond भुनाना।</b> 1 अप्रैल 2026 से भुनाने पर लाभ की छूट सिर्फ़ उस व्यक्ति को है जिसने मूल निर्गम में बॉन्ड लिया और परिपक्वता तक रखा (आयकर अधिनियम, 2025 की धारा 70(1)(x), Business Today और NISM के अनुसार)। समय से पहले भुनाने और एक्सचेंज से ख़रीदे बॉन्ड पर पूंजीगत लाभ टैक्स लगता है। तरीका <a href="/guides/how-to-redeem-sovereign-gold-bonds/">how to redeem Sovereign Gold Bonds</a> (अंग्रेज़ी में) में है।</li>
<li><b>Electronic Gold Receipt।</b> भौतिक Gold को Electronic Gold Receipt में बदलना, या रसीद को वापस भौतिक Gold में बदलना, धारा 47(viid) के तहत हस्तांतरण नहीं है। मूल Gold की अवधि आगे गिनी जाती है।</li>
</ul>
<h2>क्या मकान में पैसा लगाने से टैक्स कम होता है?</h2>
<p>धारा 54F के तहत मकान के अलावा किसी संपत्ति, जैसे Gold, के दीर्घकालिक लाभ पर छूट मिल सकती है, अगर बिक्री की रकम रिहायशी मकान में लगाई जाए और शर्तें पूरी हों। बिक्री की तारीख़ पर आपके पास एक से ज़्यादा मकान हों तो यह छूट नहीं मिलती। जो रकम अभी नहीं लगाई, उसे रिटर्न की नियत तारीख़ से पहले Capital Gains Accounts Scheme में जमा किया जा सकता है। शर्तें बारीक हैं, इसलिए अपने मामले की पुष्टि टैक्स सलाहकार से करें।</p>
<h2>आयकर अधिनियम, 2025 से क्या बदला?</h2>
<p>आयकर अधिनियम, 2025 1 अप्रैल 2026 से लागू हुआ और इसने आयकर अधिनियम, 1961 की जगह ली। संसद ने इसे 12 अगस्त 2025 को पारित किया, 21 अगस्त 2025 को इसे मंज़ूरी मिली, और आयकर नियम, 2026 20 मार्च 2026 को अधिसूचित हुए। विभाग के अनुसार नया अधिनियम क़ानून को सरल बनाता है, टैक्स नीति नहीं बदलता। Sovereign Gold Bond वाले नियम के अलावा इस पेज की धाराएं (47(viid), 54F, 112) 1961 के अधिनियम की हैं, और 2025 के अधिनियम में नंबर बदल गए हैं, इसलिए रिटर्न भरने से पहले मौजूदा प्रावधान देख लें।</p>
<h2>बिक्री को रिटर्न में कैसे दिखाएं?</h2>
<p>बिक्री वाले साल के आयकर रिटर्न में लाभ को पूंजीगत लाभ शीर्ष में दिखाएं, ख़रीद और बिक्री की तारीख़, बिक्री की रकम और लागत के साथ। ख़रीद का बिल, बिक्री का बिल या भुगतान का बैंक रिकॉर्ड, और कोई वैल्यूएशन रिपोर्ट संभाल कर रखें। ख़रीदार भाव और कटौती कैसे तय करता है, यह हमारी हिंदी गाइड <a href="/hi/guides/selling-gold-in-india/">भारत में Gold कैसे बेचें</a> में है। ख़रीदते समय हॉलमार्क, HUID और GST की जांच के लिए हमारी हिंदी गाइड <a href="/hi/guides/how-to-buy-gold-in-india/">भारत में Gold कैसे ख़रीदें</a> और <a href="/hi/guides/check-bis-hallmark-huid/">BIS हॉलमार्क और HUID कैसे चेक करें</a> पढ़ें।</p>
<p class="small muted">यह पेज सामान्य जानकारी है, टैक्स या क़ानूनी सलाह नहीं। Gold Tally International भाव का अनुमान नहीं लगाता और किसी को ख़रीदने या बेचने की सलाह नहीं देता।</p>
</div><div><h2 style="margin-bottom:12px">अक्सर पूछे जाने वाले सवाल</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">और पढ़ें</h2>
<ul>
<li><a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a>: 24, 22, 18 और 14 कैरेट का IBJA रेट। हिंदी में।</li>
<li><a href="/hi/my-gold/">मेरा Gold खज़ाना</a>: अपने गहनों की आज की कीमत ग्राम या तोला में। हिंदी में।</li>
<li><a href="/hi/guides/how-to-buy-gold-in-india/">भारत में Gold कैसे ख़रीदें</a>: हॉलमार्क, GST और बिल की जांच। हिंदी में।</li>
<li><a href="/hi/guides/selling-gold-in-india/">भारत में Gold कैसे बेचें</a>: भाव, कटौती, एक्सचेंज और ₹2 लाख नक़द सीमा। हिंदी में।</li>
<li><a href="/hi/guides/bringing-gold-to-india-from-abroad/">विदेश से भारत कितना Gold ला सकते हैं</a>: 2026 की ड्यूटी-फ़्री सीमा। हिंदी में।</li>
<li><a href="/guides/how-to-pay-tax-on-selling-gold-in-india/">Tax on selling gold in India</a>: इस पेज का अंग्रेज़ी संस्करण।</li>
</ul>
{sources_html(SRC_TAX_IN)}</div></div></div></section>'''
    title = "Gold बेचने पर टैक्स: 24 महीने के बाद 12.5%"
    desc = "भारत में Gold बेचने पर टैक्स: 24 महीने से ज़्यादा रखा तो लाभ पर 12.5%, बिना इंडेक्सेशन; कम रखा तो स्लैब दर। विरासत का Gold, SGB, 54F और उदाहरण।"
    url = DOMAIN + "/hi/guides/how-to-pay-tax-on-selling-gold-in-india/"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": url, "inLanguage": "hi", "description": desc,
           "datePublished": "2026-12-29", "dateModified": "2026-12-29", "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": "भारत में Gold बेचने पर टैक्स का हिसाब कैसे लगाएं", "inLanguage": "hi",
             "step": [{"@type": "HowToStep", "position": i + 1, "name": a, "text": b} for i, (a, b) in enumerate(steps)]}
    page("/hi/guides/how-to-pay-tax-on-selling-gold-in-india/", title, desc, body, schema=[art, howto, faq_ld(faqs)],
         crumbs=[(None, "Gold बेचने पर टैक्स")], nav="guides", og_type="article", priority="0.8", lang="hi",
         alt_of="/guides/how-to-pay-tax-on-selling-gold-in-india/")


tax_page()


# Hindi twin of /guides/selling-gold-in-india/ (A12, 30 Dec 2026). Every rule and quote mirrors the English guide
# (A03, 86d15af, 30 Dec) and carries its sources (BIS hallmarking FAQs, Income Tax Department on section 269ST).
# The worked example uses the dated IBJA 22K rate from local-rates.json "IN"; the deduction rates only show the arithmetic.
SRC_SELL_IN = [
    ("भारतीय मानक ब्यूरो (BIS): हॉलमार्किंग FAQ, अनिवार्य हॉलमार्किंग", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/mandatory/?lang=en"),
    ("भारतीय मानक ब्यूरो (BIS): हॉलमार्किंग FAQ, आम ग्राहक", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/common-consumer-faq/?lang=en"),
    ("आयकर विभाग: धारा 269ST", "https://www.incometaxindia.gov.in/w/section-269st"),
    ("आयकर विभाग: लेन-देन में भुगतान और प्राप्ति का तरीका", "https://www.incometaxindia.gov.in/w/mode-of-receipts-and-payments"),
    SRC_IBJA,
]


def _tb(cap, head, rows):
    return ('<div class="tbl-wrap"><table class="tbl"><caption>' + cap + '</caption><thead><tr>'
            + "".join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead><tbody>'
            + "".join('<tr><th scope="row">' + r[0] + "</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
            + "</tbody></table></div>")


def sell_page():
    g = (IN or {}).get("gold") or {}
    when = hi_date(IN_DATE) if IN_DATE else ""
    if g.get("22"):
        prows = [[f"{k} कैरेट ({m})", rs(g[k]), rs(g[k] * 10)] for k, m in (("24", "999"), ("22", "916"), ("18", "750"), ("14", "585")) if g.get(k)]
        w, r22 = 25, g["22"]
        val = w * r22
        drows = [[f"{d}%", rs(val * d / 100), rs(val * (100 - d) / 100)] for d in (0, 3, 5, 10)]
        rate_block = (f'<p>नीचे की तालिका {when} के IBJA रेट पर है: शुद्धता के हिसाब से Gold की कीमत, किसी कटौती से पहले, और बिना GST और मेकिंग चार्ज के। ख़रीदार का बायबैक रेट इससे कम होता है। आज का रेट <a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a> पेज पर है।</p>'
                      + _tb(f"शुद्धता के हिसाब से पुराने Gold की कीमत, IBJA रेट {when}", ["शुद्धता", "प्रति ग्राम", "10 ग्राम"], prows))
        example = (f'<h2>उदाहरण: 25 ग्राम का 22 कैरेट हार बेचना</h2>'
                   f'<p class="callout"><b>उदाहरण, असली सौदा नहीं:</b> बिना नग का {w} ग्राम 22 कैरेट (916) हार लीजिए। {when} के IBJA 22 कैरेट रेट, {rs(r22)} प्रति ग्राम, पर इसकी Gold कीमत {rs(val)} बनती है। तालिका चार कटौती दरों पर हाथ में आने वाली रकम दिखाती है। ये दरें सिर्फ़ हिसाब समझाने के लिए हैं, किसी ख़रीदार का भाव नहीं।</p>'
                   + _tb("भारत में 25 ग्राम 22 कैरेट हार की बिक्री का उदाहरण", ["ख़रीदार की कटौती", "कटौती की रकम (उदाहरण)", "आपको मिलेगा (उदाहरण)"], drows)
                   + '<p>हर ख़रीदार से दो आंकड़े अलग-अलग पूछें: उसने कितनी शुद्धता नापी, और वह प्रति ग्राम कौन सा रेट दे रहा है। तब आप अलग-अलग ऑफ़र को एक ही आधार पर मिला सकते हैं। अपने गहनों की आज की कीमत <a href="/hi/my-gold/">मेरा Gold खज़ाना</a> में ग्राम या तोला में देख सकते हैं।</p>')
    else:
        rate_block = '<p>आज का रेट <a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a> पेज पर है।</p>'
        example = ""
    faqs = [
        ("क्या बिना बिल के पुराना Gold बेच सकते हैं?", "हर ख़रीदार का नियम अलग है, इसलिए जाने से पहले पूछ लें। बिल न हो तो ख़रीदार अपनी जांच से शुद्धता और वज़न तय करता है। बिल में ख़रीद की तारीख़ और क़ीमत भी होती है, जो पूंजीगत लाभ टैक्स के लिए ज़रूरी है।"),
        ("क्या बिना हॉलमार्क वाला Gold बिक सकता है?", "हां। BIS कहता है कि ग्राहक अपने पुराने हॉलमार्क वाले या बिना हॉलमार्क वाले गहने ज्वैलर को बेच सकते हैं। पुराने गहनों पर बाद में हॉलमार्क नहीं लगता, इसलिए ख़रीदार उनकी जांच करेगा।"),
        ("ज्वैलर पुराने Gold के बदले कितना नक़द दे सकता है?", "आयकर विभाग के अनुसार धारा 269ST के तहत एक व्यक्ति से एक दिन में, एक लेन-देन में या एक मौक़े के लिए ₹2 लाख या उससे ज़्यादा नक़द नहीं लिया जा सकता। इससे ऊपर की रकम बैंक ट्रांसफ़र या अकाउंट पेयी चेक से लें।"),
        ("Gold बेचना बेहतर है या एक्सचेंज करना?", "यह पूरे हिसाब पर टिका है। एक्सचेंज में नए गहने पर अपना मेकिंग चार्ज और GST लगता है। बिक्री में हाथ आने वाली रकम की तुलना एक्सचेंज की असल लागत से करें।"),
        ("क्या बेचते समय मेकिंग चार्ज वापस मिलता है?", "नहीं। ख़रीदार सिर्फ़ Gold का पैसा देता है, उसकी शुद्धता के अपने रेट पर और अपनी कटौती घटाकर, इसलिए ख़रीदते समय दिया मेकिंग चार्ज वापस नहीं आता।"),
    ]
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>भारत में Gold कैसे बेचें: भाव, कटौती और नियम</h1>
<p class="lede"><b>भारत में Gold बेचते समय ख़रीदार उसकी शुद्धता जांचता है, वज़न करता है, और उस दिन उस शुद्धता का रेट देकर अपनी तय की हुई कटौती घटा लेता है; ख़रीदते समय दिया मेकिंग चार्ज वापस नहीं मिलता।</b> आप ज्वैलर को बेच सकते हैं, पुराने Gold को नए गहने से बदल सकते हैं, या Gold ख़रीदने वाली कंपनी को बेच सकते हैं। BIS के अनुसार पुराने गहने, हॉलमार्क वाले हों या नहीं, ज्वैलर को बेचे जा सकते हैं। रकम ₹2 लाख या उससे ज़्यादा हो तो आयकर नियमों के हिसाब से भुगतान बैंक ट्रांसफ़र या अकाउंट पेयी चेक से लें, नक़द नहीं।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>ख़रीदार आपके Gold का भाव कैसे लगाता है</h2>
<ol>
<li><b>शुद्धता।</b> ख़रीदार XRF मशीन, कसौटी या एसिड टेस्ट से कैरेट जांचता है। छह अक्षर वाले HUID के साथ BIS हॉलमार्क शुद्धता बताता है, फिर भी ख़रीदार जांच कर सकता है।</li>
<li><b>शुद्ध वज़न।</b> नग, मीना, लाख और हुक Gold नहीं हैं, इसलिए ख़रीदार सिर्फ़ Gold का वज़न लेता है या इनका अंदाज़ा घटा देता है।</li>
<li><b>रेट।</b> ख़रीदार उस दिन उस शुद्धता का अपना ख़रीद रेट लगाता है। इंडिया बुलियन एंड ज्वैलर्स एसोसिएशन (IBJA) जैसे प्रकाशित रेट एक पैमाना हैं; हर ख़रीदार अपना रेट ख़ुद तय करता है।</li>
<li><b>कटौती।</b> ख़रीदार अपना मार्जिन घटाता है, जिसे कभी गलाई का नुक़सान या रिफ़ाइनिंग चार्ज कहा जाता है। यह हर ख़रीदार के यहां अलग है, और नक़द बिक्री और एक्सचेंज में भी अलग हो सकता है।</li>
</ol>
<p>मेकिंग चार्ज गहने की कारीगरी की लागत है, इसलिए दोबारा बेचने पर वह चला जाता है। ख़रीदते समय यह बिल में कैसे जुड़ता है, यह हमारी हिंदी गाइड <a href="/hi/guides/how-to-buy-gold-in-india/">भारत में Gold कैसे ख़रीदें</a> में है।</p>
<h2>शुद्धता के हिसाब से पुराने Gold की कीमत</h2>
{rate_block}
{example}
<h2>नक़द में बेचें या नए गहने से बदलें</h2>
{_tb("भारत में पुराना Gold बेचना और एक्सचेंज करना", ["", "पैसे के लिए बेचना", "नए गहने से बदलना"], [
    ["आपको क्या मिलता है", "Gold की कीमत घटा कटौती, भुगतान के रूप में", "नए गहने के बदले पुराने Gold का क्रेडिट"],
    ["कटौती", "ख़रीदार तय करता है", "ज्वैलर तय करता है, और यह उसके नक़द ऑफ़र से अलग हो सकती है"],
    ["नए गहने पर ख़र्च", "कोई नहीं", "नए गहने का मेकिंग चार्ज और GST पूरा देना होता है"],
    ["भुगतान का नियम", "₹2 लाख या ज़्यादा: बैंक ट्रांसफ़र या अकाउंट पेयी चेक", "सिर्फ़ बाक़ी रकम का लेन-देन होता है"]])}
<p>अगर ज्वैलर एक्सचेंज पर कम काटे, तब भी नए गहने का मेकिंग चार्ज और टैक्स लगेगा। पूरा बिल मिलाकर देखें।</p>
<h2>क्या बिना हॉलमार्क वाला पुराना Gold बिक सकता है?</h2>
<p>हां। भारतीय मानक ब्यूरो (BIS) अपने हॉलमार्किंग FAQ में साफ़ कहता है कि ग्राहक अपने पास रखे पुराने हॉलमार्क वाले या बिना हॉलमार्क वाले गहने ज्वैलर को बेच सकते हैं। यानी हॉलमार्किंग के नियम पुराने गहने बेचने से नहीं रोकते।</p>
<p>BIS यह भी कहता है कि पुराने गहनों पर हॉलमार्क नहीं लगाया जा सकता, और सिर्फ़ BIS में पंजीकृत ज्वैलर ही गहने हॉलमार्किंग के लिए परख और हॉलमार्किंग (A&amp;H) केंद्र भेज सकते हैं। ग्राहक अपने हॉलमार्क वाले गहने की शुद्धता किसी भी BIS मान्यता प्राप्त A&amp;H केंद्र पर जंचवा सकता है। अगर हॉलमार्क वाला गहना लिखी शुद्धता से कम निकले, तो BIS नियम, 2018 की धारा 49 के अनुसार मुआवज़ा शुद्धता की कमी से निकले अंतर का दोगुना, और जांच का शुल्क है।</p>
<p>हॉलमार्क वाले गहने बेचने से पहले HUID जांच लें। BIS के अनुसार BIS Care ऐप की "Verify HUID" सुविधा से HUID जांचा जा सकता है, और इसमें ज्वैलर का पंजीकरण नंबर भी दिखता है। पूरा तरीका हमारी हिंदी गाइड <a href="/hi/guides/check-bis-hallmark-huid/">BIS हॉलमार्क और HUID कैसे चेक करें</a> में है।</p>
<h2>₹2 लाख नक़द का नियम</h2>
<p>आयकर विभाग धारा 269ST को ऐसे बताता है: कोई व्यक्ति किसी एक व्यक्ति से एक दिन में, एक लेन-देन में, या एक घटना या मौक़े से जुड़े लेन-देन में ₹2 लाख या उससे ज़्यादा, अकाउंट पेयी चेक, अकाउंट पेयी बैंक ड्राफ़्ट या बैंक खाते से इलेक्ट्रॉनिक क्लियरिंग के अलावा किसी और तरीके से नहीं ले सकता। विभाग इसे तोड़ने का जुर्माना धारा 271DA के तहत ली गई पूरी रकम, यानी 100%, बताता है। यह नियम पैसा लेने वाले पर है, इसलिए बेचने वाले के तौर पर ₹2 लाख या ज़्यादा का भुगतान बैंक ट्रांसफ़र या चेक से ही लें।</p>
<p>ये धाराएं आयकर अधिनियम, 1961 की हैं। आयकर अधिनियम, 2025 ने 1 अप्रैल 2026 से उसकी जगह ली है, जैसा हमारी हिंदी गाइड <a href="/hi/guides/how-to-pay-tax-on-selling-gold-in-india/">Gold बेचने पर टैक्स</a> में बताया है, इसलिए मौजूदा प्रावधान और धारा नंबर विभाग या टैक्स सलाहकार से पक्का कर लें।</p>
<h2>साथ क्या ले जाएं</h2>
<ul>
<li><b>असली बिल</b>, अगर है। इसमें ख़रीदी गई शुद्धता और वज़न दर्ज है, और ख़रीद की तारीख़ भी, जो पूंजीगत लाभ टैक्स के लिए मायने रखती है।</li>
<li><b>पहचान पत्र</b>, जो ख़रीदार मांगे। हर ख़रीदार की मांग अलग है, इसलिए पहले पूछ लें।</li>
<li><b>बैंक खाते का ब्योरा</b>, ₹2 लाख या ज़्यादा के भुगतान के लिए।</li>
</ul>
<p>ख़रीदार की रसीद संभाल कर रखें, जिसमें वज़न, शुद्धता, रेट और दी गई रकम लिखी हो। लाभ पर टैक्स बने तो इसकी ज़रूरत पड़ेगी।</p>
<h2>Gold बेचने पर टैक्स</h2>
<p>Gold के गहने, सिक्के या बिस्किट बेचने का लाभ पूंजीगत लाभ है। टैक्स इस पर टिका है कि आपने Gold कितने समय रखा: 24 महीने से ज़्यादा रखा हो तो 12.5%, बिना इंडेक्सेशन। दरें, अवधि और Sovereign Gold Bond के नियम हमारी हिंदी गाइड <a href="/hi/guides/how-to-pay-tax-on-selling-gold-in-india/">Gold बेचने पर टैक्स</a> में हैं। टैक्स के नियम बदलते हैं, इसलिए रिटर्न भरने से पहले आयकर विभाग या सलाहकार से मौजूदा दर पक्की करें।</p>
<p class="small muted">यह पेज सामान्य जानकारी है, टैक्स या क़ानूनी सलाह नहीं। Gold Tally International भाव का अनुमान नहीं लगाता और किसी को ख़रीदने या बेचने की सलाह नहीं देता।</p>
</div><div><h2 style="margin-bottom:12px">अक्सर पूछे जाने वाले सवाल</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">और पढ़ें</h2>
<ul>
<li><a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a>: 24, 22, 18 और 14 कैरेट का IBJA रेट। हिंदी में।</li>
<li><a href="/hi/my-gold/">मेरा Gold खज़ाना</a>: अपने गहनों की आज की कीमत ग्राम या तोला में। हिंदी में।</li>
<li><a href="/hi/guides/how-to-pay-tax-on-selling-gold-in-india/">Gold बेचने पर टैक्स</a>: 24 महीने के बाद 12.5%, विरासत का Gold और SGB। हिंदी में।</li>
<li><a href="/hi/guides/check-bis-hallmark-huid/">BIS हॉलमार्क और HUID कैसे चेक करें</a>: BIS Care ऐप से जांच। हिंदी में।</li>
<li><a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">Best price selling gold jewellery</a>: ख़रीदारों की तुलना कैसे करें (अंग्रेज़ी में)।</li>
<li><a href="/guides/selling-gold-in-india/">Selling gold in India</a>: इस पेज का अंग्रेज़ी संस्करण।</li>
</ul>
{sources_html(SRC_SELL_IN)}</div></div></div></section>'''
    title = "भारत में Gold कैसे बेचें: भाव, कटौती और नियम"
    desc = "भारत में Gold बेचना: ख़रीदार भाव कैसे लगाता है, बिक्री या एक्सचेंज, बिना हॉलमार्क Gold पर BIS का नियम, ₹2 लाख नक़द सीमा, बिल और टैक्स।"
    url = DOMAIN + "/hi/guides/selling-gold-in-india/"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": url, "inLanguage": "hi", "description": desc,
           "datePublished": "2026-12-30", "dateModified": "2026-12-30", "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}}
    page("/hi/guides/selling-gold-in-india/", title, desc, body, schema=[art, faq_ld(faqs)],
         crumbs=[(None, "भारत में Gold बेचना")], nav="guides", og_type="article", priority="0.8", lang="hi",
         alt_of="/guides/selling-gold-in-india/")


sell_page()
