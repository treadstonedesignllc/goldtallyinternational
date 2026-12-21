_vn_ring_tael = 137_700_000          # VnExpress, 5 Dec 2026: plain 24K rings, VND per tael (as on the Vietnam buying guide)
_vn_allow = 10_000_000               # Decree 134/2016 Art. 6(1)(d)
_vn_allow_g = _vn_allow / _vn_ring_tael * 37.5
_vn_allow_chi = _vn_allow_g / 3.75
_vn_neck = 30_000_000                # example invoice, new necklace
_vn_over = _vn_neck - _vn_allow


def _vnd(v):
    return f"VND {v:,.0f}"


guide("bringing-gold-to-vietnam", "Bringing Gold to Vietnam: 300 g Rule and Gold Bar Ban", "Bringing gold to Vietnam",
      "Bringing gold to Vietnam: declare jewellery of 300 g or more, gold bars may not be carried, VND 10 million duty free, and the 2026 fines for not declaring.",
      "dubai", 8, f'''
<p><strong>Travellers entering or leaving Vietnam on a passport may carry gold jewellery with no upper limit, but must declare it to customs when the total reaches 300 g (8 lượng, or 80 chỉ) or more. Gold bars (vàng miếng, including SJC bars) and raw gold may not be carried in or out at all; a foreigner who arrives with them must leave them in a customs warehouse or send them abroad. Separately, new goods bought abroad, jewellery included, are duty free only up to a customs value of VND 10 million per entry.</strong></p>
<p>The gold rules come from State Bank of Vietnam Circular 11/2014/TT-NHNN, which customs reminded its airport branches to enforce on 9 April 2026. The duty-free allowance is in Article 6 of Government Decree 134/2016/ND-CP, and since 1 July 2026 the fines for not declaring are set by Decree 169/2026/ND-CP. All were checked on 21 December 2026.</p>
<p><strong>VND 10 million does not buy much gold in Vietnam: at the plain 24K ring price of VND 137.7 million per lượng reported on 5 December 2026, it was about {_vn_allow_g:.1f} g, or {_vn_allow_chi:.2f} chỉ.</strong> A single new ring or chain bought abroad can use up the whole allowance.</p>

<h2>The rules in one table</h2>
{tbl(["What you carry", "Rule", "Source"], [
    ["Gold jewellery and decorative gold (vàng trang sức, mỹ nghệ), passport holders", "No limit; declare to customs when the total is 300 g or more, entering or leaving", "Circular 11/2014/TT-NHNN, Art. 2(2)"],
    ["Gold bars (vàng miếng) and raw gold (vàng nguyên liệu), passport holders", "Not permitted, entering or leaving", "Circular 11/2014/TT-NHNN, Art. 2(1)"],
    ["Foreigners arriving with bars or raw gold", "Deposit them in a customs warehouse and take them out when leaving, or complete procedures to send them abroad, at their own cost", "Circular 11/2014/TT-NHNN, Art. 2(1)"],
    ["Border pass and border ID holders", "Only jewellery worn on the body (rings, necklaces, bracelets, earrings, pins); declare 300 g or more", "Circular 11/2014/TT-NHNN, Art. 3"],
    ["Vietnamese emigrating to settle abroad", "Declare 300 g to under 1 kg; 1 kg or more needs a State Bank permit as well", "Circular 11/2014/TT-NHNN, Art. 4(2) and 5"],
    ["Foreigners permitted to settle in Vietnam", "Declare any gold of 300 g or more", "Circular 11/2014/TT-NHNN, Art. 4(1)"],
    ["New goods bought abroad, jewellery included", "Duty free up to a total customs value of VND 10,000,000 per entry; the excess is taxed", "Decree 134/2016/ND-CP, Art. 6(1)(d)"],
    ["Cash", "Declare foreign currency above USD 5,000 or dong above VND 15 million", "State Bank rules, as reported by the Ha Tinh provincial portal, 19 May 2026"],
], "Vietnamese rules for gold carried by travellers")}

<h2>The 300 g declaration rule</h2>
<p>Article 2(2) of Circular 11/2014/TT-NHNN, signed on 28 March 2014 and in force from 15 May 2014, says that Vietnamese and foreign individuals leaving or entering Vietnam on a passport who carry gold jewellery or decorative gold with a total weight of 300 g or more must declare it to customs. The rule counts all the jewellery you carry, worn and packed, and it applies on the way in and on the way out. It is a declaration rule, not a limit: declared jewellery above 300 g is allowed.</p>
<p>Because gold in Vietnam is weighed in lượng (also called cây, 37.5 g) and chỉ (3.75 g), the threshold is exactly 8 lượng, or 80 chỉ. "300 g or more" means a passenger carrying exactly 8 lượng must declare.</p>
{tbl(["Weight", "Grams", "Declare under Art. 2(2)?"], [
    ["5 chỉ (half a lượng)", "18.75 g", "No"],
    ["5 lượng", "187.5 g", "No"],
    ["7 lượng 9 chỉ", "296.25 g", "No"],
    ["8 lượng (80 chỉ)", "300 g", "Yes"],
    ["10 lượng", "375 g", "Yes"],
], "Vietnamese gold weights against the 300 g declaration threshold")}
<p>On 9 April 2026 the Customs Department sent letter 15029/CHQ-GSQL to the Region I customs branch, reminding officers of the 300 g rule and of the papers needed when baggage is above the duty-free allowance (Thời báo Tài chính Việt Nam, 9 April 2026). Under Article 60(2) of Decree 08/2015/ND-CP, as amended by Decree 167/2025/ND-CP, those papers are two originals of the customs declaration, a copy of the passport, the original entry declaration confirmed by the customs branch, and, for unaccompanied baggage, a copy of the transport document.</p>
<p>Proof of origin is the open question. On 9 January 2026 the Ministry of Finance asked the State Bank, in letter 279/BTC-CHQ, to add a requirement for invoices from licensed gold traders or other proof, so officers can tell personal jewellery from gold for trade. In April 2026 customs said it would keep applying the existing rules until the State Bank issued guidance. Carrying the purchase invoice for every new piece costs nothing and answers the question if an officer asks it.</p>

<h2>Why you cannot bring gold bars</h2>
<p>Article 2(1) of the Circular says passport holders, Vietnamese and foreign, "không được phép mang theo vàng miếng, vàng nguyên liệu": they may not carry gold bars or raw gold when leaving or entering. That covers SJC bars and the bars of the other licensed makers allowed since Decree 232/2025/ND-CP ended SJC's monopoly in October 2025, and it covers foreign bars and coins bought abroad. A foreigner who arrives with bars or raw gold must deposit them in a customs warehouse and collect them on leaving, or complete the procedures to send them abroad, at their own expense. The Circular gives Vietnamese citizens no such option. The only route for bars is Article 4: people emigrating to settle abroad may take gold with them under the emigration rules below.</p>

<h2>The VND 10 million duty-free allowance</h2>
<p>Article 6(1) of Decree 134/2016/ND-CP, issued on 1 September 2016, sets the duty-free baggage of each person entering on a passport, "cho từng lần nhập cảnh" (for each entry): 1.5 litres of spirits of 20 degrees or more, 200 cigarettes, personal belongings suited to the trip, and, under point (d), other goods with a total customs value of no more than VND 10,000,000. New jewellery bought abroad falls under point (d), so it shares the VND 10 million with gifts and everything else you bought. If you carry several items, the decree lets you choose which ones the allowance covers.</p>
<p>Goods above the allowance are declared and taxed as imports on the excess, through the red channel. A Ministry of Finance draft decree published in October 2026 kept the VND 10 million figure unchanged (Kinh tế và Tiêu dùng, 15 October 2026), so confirm with customs whether a new decree is in force when you travel. Leaving Vietnam, Article 6(3) makes passengers' baggage duty free with no value limit, but the 300 g declaration rule and the ban on bars still apply.</p>

<h2>Worked example: a wedding trip to Ho Chi Minh City</h2>
{EX}
<p>A woman with a foreign passport flies to Ho Chi Minh City for her wedding. She carries family jewellery she owns, worn and packed, of 7 lượng 2 chỉ (270 g), plus a new 18K necklace of 30 g that she bought abroad for {_vnd(_vn_neck)}, with its invoice. Relatives have also given her a 1 lượng gold bar, and she has USD 4,000 in cash.</p>
{tbl(["Item", "What Vietnamese customs rules say", "What she does"], [
    ["Jewellery in total: 270 g + 30 g = 300 g", "300 g or more of jewellery must be declared (Circular 11/2014, Art. 2(2))", "Declares all of it on the customs declaration"],
    ["New necklace, invoice " + _vnd(_vn_neck), "Other goods are duty free up to VND 10,000,000 per entry (Decree 134/2016, Art. 6(1)(d))", _vnd(_vn_over) + " above the allowance is declared and taxed as an import"],
    ["1 lượng (37.5 g) gold bar", "Passport holders may not carry gold bars (Art. 2(1))", "As a foreigner, deposits it in the customs warehouse and takes it out when she leaves, or sends it abroad"],
    ["USD 4,000 in cash", "Declare foreign currency above USD 5,000", "Nothing to declare for the cash"],
], "Worked example: gold carried into Vietnam for a wedding")}
<p>Had she left the necklace at home, her jewellery would have been 270 g, below the threshold, and she would have had nothing to declare except the bar, which she still could not bring in. Convert lượng, chỉ and grams with the <a href="/tools/gold-unit-converter/">gold unit converter</a>, and see <a href="/guides/gold-weight-units-around-the-world/">gold weight units around the world</a> for how the Vietnamese lượng compares with the Hong Kong tael.</p>

<h2>Emigrating with gold</h2>
<p>Article 4(2) of the Circular lets Vietnamese citizens permitted to settle abroad take gold with them, including bars. From 300 g to under 1 kg they declare it to customs. From 1 kg they also need a "Giấy phép mang vàng khi xuất cảnh định cư ở nước ngoài", a permit from the State Bank branch in the province where they live. Article 5 sets the file: an application on the form in Appendix 1, papers showing the gold was lawfully acquired, the passport and visa, and the settlement decision. The branch decides within 15 working days of a complete file, and the permit is valid for 6 months. Foreigners permitted to settle in Vietnam declare any gold of 300 g or more when they enter (Article 4(1)).</p>

<h2>Fines since 1 July 2026</h2>
<p>Decree 169/2026/ND-CP on customs penalties, signed on 15 May 2026, took effect on 1 July 2026 and replaced Decree 128/2020/ND-CP (VCCI, 20 May 2026). Its Article 11 covers passengers who fail to declare, or wrongly declare, foreign currency, dong cash and gold above the limits. According to the Ha Tinh provincial government portal (19 May 2026), fines on leaving run from VND 1 million to VND 50 million depending on the value, with VND 30 million to 50 million where the goods are worth VND 100 million or more and the case is not criminal; on arriving, fines reach VND 20 million where the goods are worth VND 100 million or more. Precious metals and gemstones that must be declared carry fines of up to VND 50 million. The value is counted after deducting the amount you could carry without declaring. Bars and raw gold are a separate matter, because they may not be carried at all.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Reading 300 g as a limit.</strong> It is the point at which you must declare. You may carry more jewellery if you declare it.</li>
<li><strong>Counting only new jewellery.</strong> The 300 g counts every piece of jewellery you carry, including what you wear.</li>
<li><strong>Packing an SJC bar as a gift.</strong> Passport holders may not carry gold bars in or out, whatever their size, unless they are emigrating under Article 4.</li>
<li><strong>Treating VND 10 million as per family.</strong> It applies to each person for each entry, and covers all new goods bought abroad, not gold alone.</li>
<li><strong>Leaving invoices in checked luggage.</strong> Officers may ask where new pieces came from; keep invoices with the gold.</li>
</ul>
<p>For buying in Vietnam, the lượng and chỉ, SJC bars and the bank transfer rule for payments of VND 20 million or more, see <a href="/guides/how-to-buy-gold-in-vietnam/">how to buy gold in Vietnam</a>, and for declaration rules country by country, <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>. This page explains the published rules; it is not advice to buy or move gold. Thresholds and fines change, so confirm the current position with Vietnam Customs before you travel.</p>''',
      faqs=[("How much gold can I bring into Vietnam?", "There is no upper limit on gold jewellery, but passport holders must declare jewellery of 300 g (8 lượng) or more, entering or leaving, under Circular 11/2014/TT-NHNN. Gold bars and raw gold may not be carried. New goods bought abroad, jewellery included, are duty free only up to VND 10 million per entry."),
            ("Can I bring SJC or other gold bars into or out of Vietnam?", "No. Article 2(1) of Circular 11/2014/TT-NHNN bars passport holders from carrying gold bars or raw gold. A foreigner who arrives with them must leave them in a customs warehouse or send them abroad. Vietnamese emigrating to settle abroad are the exception, with a declaration from 300 g and a State Bank permit from 1 kg."),
            ("Is 300 g of gold the same as 8 cây?", "Yes. One lượng or cây is 37.5 g, so 8 lượng is exactly 300 g, or 80 chỉ. Because the rule says 300 g or more, 8 lượng must be declared."),
            ("What is the fine for not declaring gold in Vietnam?", "Under Decree 169/2026/ND-CP, in force since 1 July 2026, fines for not declaring cash or gold above the limits run from VND 1 million to VND 50 million on leaving, by value, and up to VND 20 million on arriving where the goods are worth VND 100 million or more, as reported by the Ha Tinh provincial portal.")],
      tools=[("/tools/gold-unit-converter/", "Gold Unit Converter"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/gold-price/usd/", "Gold price in US dollars")],
      keyfigs=[("Declare jewellery from", "300 g (8 lượng)"), ("Gold bars", "Not permitted"), ("Duty free", "VND 10 million an entry")],
      date="2026-12-21",
      sources=[("State Bank of Vietnam: Circular 11/2014/TT-NHNN on carrying gold by individuals on exit and entry (National Legal Database)", "https://vbpl.vn/FileData/TW/Lists/vbpq/Attachments/44162/VanBanGoc_11.2014.TT.NHNN.pdf"),
               ("Decree 134/2016/ND-CP detailing the Law on Export and Import Duties, Article 6 (VCCI legal database)", "https://vcci.com.vn/van-ban-phap-luat/nghi-dinh-1342016nd-cp-cua-chinh-phu-ve-viec-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-thue-xuat-khau-thue-nhap-khau"),
               ("Ha Tinh Provincial People's Committee portal: fines of up to VND 50 million for false declarations of currency and gold, 19 May 2026", "https://hatinh.gov.vn/vi/bai-viet/khai-bao-khong-trung-thuc-ve-ngoai-te-vang-khi-xuat-nhap-canh-co-the-bi-phat-den-50-trieu-dong"),
               ("VCCI: what is new in Decree 169/2026/ND-CP on customs penalties, 20 May 2026", "https://vcci.com.vn/news/nhung-diem-moi-ve-xu-phat-vi-pham-hanh-chinh-trong-linh-vuc-hai-quan"),
               ("Thời báo Tài chính Việt Nam (Ministry of Finance): Decree 169/2026 in force from 1 July 2026, 21 May 2026", "https://thoibaotaichinhvietnam.vn/hoa-toc-trien-khai-nghi-dinh-moi-ve-xu-phat-vi-pham-trong-linh-vuc-hai-quan-197698.html"),
               ("Thời báo Tài chính Việt Nam: customs letter 15029/CHQ-GSQL on the 300 g threshold, 9 April 2026", "https://thoibaotaichinhvietnam.vn/nguong-300g-vang-khong-khai-bao-khi-nhap-canh-co-the-vi-pham-195386.html"),
               ("Thuế và Hải quan (Tạp chí Kinh tế Tài chính): papers for baggage above the allowance, Decree 08/2015 as amended by Decree 167/2025, 9 April 2026", "https://thuehaiquan.tapchikinhtetaichinh.vn/mang-tren-300-gram-vang-trang-suc-khi-nhap-canh-coi-chung-bi-chan-neu-thieu-to-khai-153276.html"),
               ("Soha: customs warning on proof of origin, Ministry of Finance letter 279/BTC-CHQ, 10 April 2026", "https://soha.vn/cuc-hai-quan-phat-canh-bao-nguoi-mang-vang-trang-suc-xuat-nhap-canh-can-khai-bao-co-the-phai-chung-minh-nguon-goc-198260410220954627.htm"),
               ("Tuổi Trẻ: rules for carrying gold jewellery and cash in and out of Vietnam, 4 June 2026", "https://tuoitre.vn/video/quy-dinh-mang-vang-trang-suc-va-tien-mat-khi-xuat-nhap-canh-viet-nam-moi-nhat-2026-198332.htm"),
               ("VnExpress: tax on goods above VND 10 million when entering Vietnam, 17 December 2026", "https://vnexpress.net/hieu-dung-ve-quy-dinh-nhap-canh-mang-qua-vuot-10-trieu-dong-phai-nop-thue-5156927.html"),
               ("Kinh tế và Tiêu dùng: Ministry of Finance draft keeps baggage allowances, 15 October 2026", "https://kinhtetieudung.vn/de-xuat-dinh-muc-mien-thue-voi-hanh-ly-cua-nguoi-xuat-nhap-canh-dinh-muc-mien-thue-qua-bieu-tang-a30765.html")])
