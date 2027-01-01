"""/hi/guides/what-is-916-gold/ (A12, 1 Jan 2027): Hindi guide to 916 (22 carat) Gold for India, language twin of
/guides/what-is-916-gold/ (hreflang), written for Indian buyers rather than translated.

Demand (Search Console 28 days to 1 Jan 04:55Z): the English 916 guide has 118 impressions from India, 0 clicks
("916 gold" 106 at 18.4, "916 gold meaning" 101 at 48.3); Bing "916 gold rate today" 135, "today 916 gold rate" 102.
Facts and sources, opened 1 Jan 2027 through the web fetch agent:
- IS 1417:2016 grade table (916 = 22 carat; no negative tolerance on gold content): BIS standard via consumerhelpline.gov.in.
- Hallmark of three marks (BIS logo, purity, HUID), HUID six characters alphanumeric, Verify HUID in BIS CARE:
  BIS hallmarking FAQ (modified 26 Nov 2025) and PIB 4 Mar 2023 (already a source of /hi/guides/check-bis-hallmark-huid/).
- KDM means cadmium based solder and is not a BIS term: IIFL, 9 Oct 2025; GoodReturns, 19 Apr 2021. We do not state
  whether it is banned: the two pages disagree and the standard text we read does not say.
- Rates: IBJA 22K and 24K from local-rates.json "IN" (A04), dated on the page.
Owner's rule: "Gold" stays in English.
"""
from registry import page, DOMAIN, ORG_REF, TOLA_G
from content_local_hi import IN, IN_DATE, hi_date, rs, faq_html, faq_ld, sources_html, SRC_IBJA

PATH = "/hi/guides/what-is-916-gold/"
SRC = [
    ("भारतीय मानक ब्यूरो: IS 1417:2016, Gold और Gold मिश्रधातु, गहने और कलाकृतियां: शुद्धता और मार्किंग", "https://consumerhelpline.gov.in/public/assets/docs/bis/1417.pdf"),
    ("भारतीय मानक ब्यूरो (BIS): हॉलमार्किंग FAQ (ग्रेड, HUID, BIS CARE ऐप)", "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq/?lang=en"),
    ("उपभोक्ता मामले मंत्रालय, PIB प्रेस विज्ञप्ति, 4 मार्च 2023: 1 अप्रैल 2023 से HUID अनिवार्य", "https://pib.gov.in/PressReleasePage.aspx?PRID=1904262"),
    ("IIFL Finance, 9 अक्टूबर 2025: What is KDM gold", "https://www.iifl.com/blogs/gold-loan/kdm-gold"),
    ("GoodReturns, 19 अप्रैल 2021: Understanding gold hallmark, KDM, 916 gold", "https://www.goodreturns.in/personal-finance/planning/understanding-gold-hallmark-kdm-916-gold-before-buying-1208960.html"),
    SRC_IBJA,
]


def _g(x, dp=3):
    return f"{x:,.{dp}f}"


def page_916():
    g = (IN or {}).get("gold", {})
    if not (g.get("22") and g.get("24") and IN_DATE):
        return
    when = hi_date(IN_DATE)
    r22, r24 = g["22"], g["24"]
    ratio = r22 / r24 * 100

    units = [("1 ग्राम", 1.0), ("8 ग्राम (एक पवन या सॉवरेन, दक्षिण भारत)", 8.0), ("10 ग्राम (भाव इसी पर बताया जाता है)", 10.0), ("1 तोला", TOLA_G)]
    unit_rows = "".join(
        f'<tr><th scope="row">{lab}</th><td>{_g(w, 3 if w != int(w) else 0)} ग्राम</td><td>{_g(w * 22 / 24)} ग्राम</td><td>{_g(w * 2 / 24)} ग्राम</td></tr>'
        for lab, w in units)
    rate_rows = "".join(
        f'<tr><th scope="row">{lab}</th><td>{mark}</td><td>{rs(g[k])}</td><td>{rs(g[k] * 10)}</td></tr>'
        for k, lab, mark in (("24", "24 कैरेट", "999"), ("22", "22 कैरेट", "916"), ("18", "18 कैरेट", "750")) if g.get(k))
    w = 20
    ex = (f'<p class="callout"><b>उदाहरण, असली सौदा नहीं:</b> 20 ग्राम की 916 चेन में {_g(w * 22 / 24)} ग्राम शुद्ध Gold है। '
          f'{when} के IBJA 22 कैरेट रेट, {rs(r22)} प्रति ग्राम, पर इसकी Gold कीमत {rs(r22 * w)} बनती है, मेकिंग चार्ज और 3% GST से पहले। '
          f'अगर यही चेन असल में 18 कैरेट (750) निकले, तो उसमें सिर्फ़ 15 ग्राम शुद्ध Gold होगा'
          + (f' और उसी दिन के 18 कैरेट रेट पर उसकी कीमत {rs(g["18"] * w)} होगी, यानी {rs((r22 - g["18"]) * w)} कम।</p>' if g.get("18") else '।</p>'))

    faqs = [
        ("916 Gold का मतलब क्या है?",
         "916 का मतलब है कि गहने के हर 1000 हिस्सों में 916 हिस्से शुद्ध Gold हैं, यानी 91.6%। यह 22 कैरेट Gold है। बाकी 8.4% तांबा, चांदी या दूसरी धातु होती है, जो गहने को मज़बूत बनाती है।"),
        ("916 और 22 कैरेट में क्या फ़र्क है?",
         "कोई फ़र्क नहीं। 22 कैरेट का मतलब 24 में से 22 हिस्से Gold है, और 22 को 24 से भाग देने पर 0.9167 आता है। हॉलमार्क पर यही शुद्धता हज़ार में लिखी जाती है: 916। BIS हॉलमार्क में दोनों साथ लिखे होते हैं, जैसे 22K916।"),
        ("क्या 916 Gold असली Gold है?",
         "हां, 916 Gold में 91.6% शुद्ध Gold होता है। पर गहने पर सिर्फ़ 916 लिखा होना दुकान का दावा है। भारत में BIS हॉलमार्क वाले गहने पर BIS लोगो, 22K916 और छह अक्षरों का HUID होता है, जिसे BIS CARE ऐप में जांचा जा सकता है।"),
        ("916 और 24 कैरेट में से गहनों के लिए कौन सा होता है?",
         "ज़्यादातर भारतीय गहने 22 कैरेट (916) में बनते हैं, क्योंकि 24 कैरेट (999) Gold बहुत नरम होता है और रोज़ पहनने में मुड़ या घिस जाता है। 24 कैरेट आम तौर पर सिक्कों और बिस्कुट (बार) में मिलता है।"),
        ("916 Gold का भाव कैसे निकालें?",
         f"24 कैरेट के भाव को 0.916 से गुणा करें। {when} को IBJA ने 22 कैरेट {rs(r22)} प्रति ग्राम और 24 कैरेट {rs(r24)} प्रति ग्राम बताया, यानी 22 कैरेट का रेट 24 कैरेट का {ratio:.1f}% था। दुकान का बिल इसमें मेकिंग चार्ज और 3% GST जोड़ता है।"),
        ("KDM Gold क्या होता है?",
         "KDM शब्द कैडमियम वाले टांके (सोल्डर) से आता है, जिससे पहले गहनों के हिस्से जोड़े जाते थे। यह BIS का कोई ग्रेड नहीं है और Gold की शुद्धता नहीं बताता। शुद्धता के लिए 22K916 हॉलमार्क और बिल देखें।"),
    ]

    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>916 Gold क्या है: 22 कैरेट, 91.6% शुद्ध, हॉलमार्क का मतलब</h1>
<p class="lede"><b>916 Gold का मतलब 22 कैरेट Gold है: गहने के हर 1000 हिस्सों में 916 हिस्से शुद्ध Gold, यानी 91.6%।</b> बाकी 8.4% तांबा, चांदी या दूसरी धातु होती है, जो गहने को मज़बूत बनाती है। भारत में BIS हॉलमार्क पर यह 22K916 लिखा जाता है। नीचे 916 का हिसाब, 10 ग्राम और एक तोले में कितना शुद्ध Gold होता है, {when} का IBJA रेट और हॉलमार्क पढ़ने का तरीका है।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap two"><div class="prose">
<h2>916 का अंक कहां से आता है</h2>
<p>कैरेट Gold को 24 हिस्सों में नापता है। 22 कैरेट का मतलब 24 में से 22 हिस्से Gold, और 22 ÷ 24 = 0.9167। हॉलमार्क शुद्धता को हज़ार में लिखता है, इसलिए 0.9167 का 916 बनता है। भारतीय मानक IS 1417:2016 में 22 कैरेट का ग्रेड 916 ही है, और यह मानक Gold की मात्रा में कोई नकारात्मक छूट नहीं देता: 916 लिखे गहने में 916 से कम Gold नहीं होना चाहिए।</p>
<div class="tbl-wrap"><table class="tbl"><caption>हॉलमार्क का अंक, कैरेट और शुद्ध Gold</caption><thead><tr><th scope="col">अंक</th><th scope="col">कैरेट</th><th scope="col">शुद्ध Gold</th></tr></thead><tbody>
<tr><th scope="row">999 या 995</th><td>24 कैरेट</td><td>99.9% या 99.5%</td></tr>
<tr><th scope="row">958</th><td>23 कैरेट</td><td>95.8%</td></tr>
<tr><th scope="row">916</th><td>22 कैरेट</td><td>91.6%</td></tr>
<tr><th scope="row">833</th><td>20 कैरेट</td><td>83.3%</td></tr>
<tr><th scope="row">750</th><td>18 कैरेट</td><td>75%</td></tr>
<tr><th scope="row">585</th><td>14 कैरेट</td><td>58.5%</td></tr>
</tbody></table></div>
<p>BIS के पूरे ग्रेड, 9 कैरेट (375) समेत, हमारी हिंदी गाइड <a href="/hi/guides/check-bis-hallmark-huid/">BIS हॉलमार्क और HUID कैसे चेक करें</a> में हैं।</p>
<h2>916 गहने में कितना शुद्ध Gold होता है</h2>
<p>916 Gold के हर ग्राम में 0.917 ग्राम शुद्ध Gold और 0.083 ग्राम दूसरी धातु होती है। किसी गहने का शुद्ध Gold निकालने के लिए उसके वज़न को 22 से गुणा करके 24 से भाग दें।</p>
<div class="tbl-wrap"><table class="tbl"><caption>916 (22 कैरेट) Gold में शुद्ध Gold, इकाई के हिसाब से (1 तोला = 11.6638 ग्राम)</caption><thead><tr><th scope="col">इकाई</th><th scope="col">वज़न</th><th scope="col">शुद्ध Gold</th><th scope="col">दूसरी धातु</th></tr></thead><tbody>{unit_rows}</tbody></table></div>
<p>नग या मोती जड़े गहने में पहले नग का वज़न घटाया जाता है, फिर शुद्धता लगती है। ग्राम, तोला और दूसरी इकाइयों का हिसाब <a href="/tools/gold-unit-converter/">gold unit converter</a> से कर सकते हैं।</p>
<h2>916 Gold का आज का भाव</h2>
<p>इंडिया बुलियन एंड ज्वैलर्स एसोसिएशन (IBJA) हर कारोबारी दिन 999, 916 और 750 Gold के रेट जारी करता है, और ज़्यादातर ज्वैलर इसी को आधार मानते हैं।</p>
<div class="tbl-wrap"><table class="tbl"><caption>IBJA रेट, {when} (GST और मेकिंग चार्ज के बिना)</caption><thead><tr><th scope="col">कैरेट</th><th scope="col">अंक</th><th scope="col">प्रति ग्राम</th><th scope="col">प्रति 10 ग्राम</th></tr></thead><tbody>{rate_rows}</tbody></table></div>
<p>इस दिन 22 कैरेट का रेट 24 कैरेट का {ratio:.1f}% था, जो 916 की शुद्धता के बराबर है। यानी 916 गहने में आप उतना ही कम देते हैं जितना कम Gold पाते हैं। दुकान के बिल में इसके ऊपर मेकिंग चार्ज और 3% GST जुड़ते हैं। यह तारीख़ वाला रिकॉर्ड है; आज का रेट <a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a> पेज पर है।</p>
{ex}
<h2>916 हॉलमार्क कैसे पढ़ें</h2>
<p>भारत में हॉलमार्क वाले Gold गहने पर तीन निशान होते हैं: BIS लोगो, शुद्धता ग्रेड (22 कैरेट के लिए 22K916) और HUID, जो अक्षरों और अंकों का छह अक्षरों वाला कोड है और हर गहने पर अलग होता है। उपभोक्ता मामले मंत्रालय के अनुसार 1 अप्रैल 2023 से अनिवार्य हॉलमार्किंग वाले ज़िलों में ज्वैलर सिर्फ़ HUID वाले हॉलमार्क गहने ही बेच सकते हैं।</p>
<ul>
<li><b>पहले शुद्धता देखें:</b> 22K916। सिर्फ़ "916" और दुकान के नाम के अक्षर हों, तो यह दुकान का दावा है, जांच केंद्र की जांच नहीं।</li>
<li><b>फिर BIS लोगो और HUID:</b> HUID को मुफ़्त BIS CARE ऐप के "Verify HUID" में डालें। ऐप ज्वैलर, शुद्धता और गहने का प्रकार दिखाता है।</li>
<li><b>बिल से मिलाएं:</b> बिल पर कैरेट, वज़न, Gold का रेट और मेकिंग चार्ज अलग-अलग लिखे हों, और कैरेट हॉलमार्क से मेल खाए।</li>
</ul>
<p>पूरे क़दम, और गड़बड़ी मिलने पर शिकायत का तरीका, <a href="/hi/guides/check-bis-hallmark-huid/">BIS हॉलमार्क और HUID</a> गाइड में हैं।</p>
<h2>916 और KDM</h2>
<p>पुरानी दुकानों में 22 कैरेट गहनों को कभी-कभी "KDM" कहा जाता है। यह शब्द कैडमियम वाले टांके (सोल्डर) से आया है, जिससे गहनों के हिस्से जोड़े जाते थे। KDM BIS का कोई ग्रेड नहीं है (IIFL, 9 अक्टूबर 2025) और यह Gold की शुद्धता के बारे में कुछ नहीं बताता। इसलिए गहने को KDM शब्द से नहीं, 22K916 हॉलमार्क, HUID और बिल से परखें।</p>
<h2>गहनों में 22 कैरेट ही क्यों</h2>
<p>24 कैरेट (999) Gold बहुत नरम होता है, इसलिए चूड़ियां, चेन और शादी के सेट आम तौर पर 22 कैरेट में बनते हैं: इसमें Gold ज़्यादा है, रंग गहरा पीला रहता है, और थोड़ी दूसरी धातु इसे पहनने लायक मज़बूत बनाती है। हीरे या छोटे नग वाले गहने अक्सर 18 कैरेट (750) में बनते हैं, क्योंकि 22 कैरेट नग को उतनी मज़बूती से नहीं पकड़ता। सिक्के और बिस्कुट (बार) आम तौर पर 24 कैरेट होते हैं।</p>
<h2>916 गहना बेचते समय</h2>
<p>ज्वैलर गहने की शुद्धता, अक्सर XRF मशीन से, जांचता है और उस दिन के 22 कैरेट रेट पर दाम लगाकर अपनी कटौती घटाता है। मेकिंग चार्ज और GST वापस नहीं मिलते। कटौती की आम दरें और पूरा तरीका <a href="/hi/guides/selling-gold-in-india/">भारत में Gold कैसे बेचें</a> में है, और बेचने पर टैक्स <a href="/hi/guides/how-to-pay-tax-on-selling-gold-in-india/">Gold बेचने पर टैक्स</a> में।</p>
<p class="small muted">यह पेज सामान्य जानकारी है, ख़रीदने या बेचने की सलाह नहीं। Gold Tally International भाव का अनुमान नहीं लगाता।</p>
</div><div><h2 style="margin-bottom:12px">अक्सर पूछे जाने वाले सवाल</h2>{faq_html(faqs)}
<div class="prose"><h2 style="margin:28px 0 12px">और पढ़ें</h2>
<ul>
<li><a href="/hi/gold-price/inr/">भारत में आज Gold का भाव</a>: 24, 22, 18 और 14 कैरेट का IBJA रेट। हिंदी में।</li>
<li><a href="/hi/guides/check-bis-hallmark-huid/">BIS हॉलमार्क और HUID कैसे चेक करें</a>: BIS CARE ऐप के 5 क़दम। हिंदी में।</li>
<li><a href="/hi/guides/how-to-buy-gold-in-india/">भारत में Gold कैसे ख़रीदें</a>: GST, मेकिंग चार्ज और बिल की जांच। हिंदी में।</li>
<li><a href="/hi/my-gold/">मेरा Gold खज़ाना</a>: अपने गहने ग्राम या तोला और कैरेट के साथ जोड़ें। हिंदी में।</li>
<li><a href="/tools/karat-purity-converter/">Karat and purity converter</a>: किसी भी कैरेट या अंक से आज की कीमत (अंग्रेज़ी में)।</li>
<li><a href="/guides/what-is-916-gold/">What is 916 gold</a>: इस पेज का अंग्रेज़ी संस्करण, दूसरे देशों के 916 हॉलमार्क के साथ।</li>
</ul>
{sources_html(SRC)}</div></div></div></section>'''
    title = "916 Gold क्या है: 22 कैरेट, 91.6% शुद्ध, हॉलमार्क का मतलब"
    desc = "916 Gold यानी 22 कैरेट, 91.6% शुद्ध Gold। 22K916 हॉलमार्क कैसे पढ़ें, 10 ग्राम और एक तोले में कितना शुद्ध Gold, IBJA का 22 कैरेट रेट और KDM का मतलब।"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": DOMAIN + PATH,
           "inLanguage": "hi", "description": desc, "datePublished": "2027-01-01", "dateModified": "2027-01-01",
           "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"}, "citation": [u for _, u in SRC]}
    page(PATH, title, desc, body, schema=[art, faq_ld(faqs)],
         crumbs=[("/hi/gold-price/inr/", "भारत में Gold का भाव"), (None, "916 Gold क्या है")], nav="guides", og_type="article",
         priority="0.8", lang="hi", alt_of="/guides/what-is-916-gold/")


page_916()
