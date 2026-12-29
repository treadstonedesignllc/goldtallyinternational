_id_set = 20 * g(21, "USD")
_id_set_over = _id_set - 500
_id_set_duty = _id_set_over * 0.10
_id_set_vat = (_id_set_over + _id_set_duty) * 11 / 12 * 0.12
_id_ring = 4 * g(18, "USD")
_id_bar = 100 * g(24, "USD")
_id_bar_bk = _id_bar * 0.10


def _id_usd_dated(faq=False):
    """Dated grams of gold worth USD 500 from the reference spot price (A43, 20 Dec); plain fallback without it."""
    from registry import REF, ref_has, ref_karat_g
    if not REF or not ref_has("USD"):
        if faq:
            return ("It depends on the day's price. Divide USD 500 by the dollar price per gram for your karat, and value new jewellery "
                    "at the price on its invoice, making charges included. The gold price in Indonesia page on this site has the rupiah rate.")
        return ('<p>The grams that fit inside USD 500 depend on the day\'s price; the <a href="/gold-price/idr/">gold price in Indonesia</a> '
                'page has today\'s rate per gram in rupiah.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    a18, a21, a24 = (500 / ref_karat_g(k) for k in (18, 21, 24))
    if faq:
        return (f"At the last reported world price ({when}), USD 500 bought the gold in about {a18:,.1f} g of 18K (75%), {a21:,.1f} g of 21K "
                f"or {a24:,.1f} g of 24K. Customs values new jewellery at what you paid, making charges included, so the weight that fits is smaller still.")
    return (f"<p><strong>At the last reported world price ({when}), USD 500 was the gold value of about {a18:,.1f} g of 18K (kadar 75%), "
            f"{a21:,.1f} g of 21K or {a24:,.1f} g of 24K.</strong> The allowance covers everything you bought abroad together, not each item, "
            "and new jewellery is valued at its invoice price, so one new bangle can use up the whole allowance.</p>")


guide("bringing-gold-to-indonesia", "Bringing Gold to Indonesia: USD 500 Allowance and Export Duty", "Bringing gold to Indonesia",
      "Bringing gold into Indonesia: USD 500 duty free per passenger, 10% duty plus VAT above it, and since 23 December 2025 export duty on gold bars taken out.",
      "dubai", 8, f'''
<p><strong>Indonesia sets no gram limit on gold a traveller brings in. Gold you bought abroad counts towards each passenger's duty-free allowance for personal goods of USD 500 (free on board value) per arrival; above that, customs charges 10% import duty and VAT on the part above USD 500, but no income tax. Jewellery you took out of Indonesia and bring back is not new goods if you can show it left with you. Going the other way, gold bars, ingots and granules carried out of Indonesia have paid export duty of 7.5% to 15% since 23 December 2025, and gold jewellery is not on that list.</strong></p>
<p>This page is built from Finance Minister Regulation (PMK) 203/PMK.04/2017 on goods carried by passengers and crew, as amended by PMK 34 of 2025, PMK 80 of 2025 on export duty on gold, and PMK 131 of 2024 on the VAT rate, all opened on 20 December 2026 on the Ministry of Finance legal database (JDIH) and the state regulations site. Guides written before June 2025 miss the 2025 amendment, which took income tax off passengers' personal goods.</p>
{_id_usd_dated()}

<h2>The rules in one table</h2>
{tbl(["What you carry", "Rule", "Source"], [
    ["Gold jewellery and other personal goods bought abroad", "Free of duty and taxes up to FOB USD 500 per passenger per arrival", "PMK 203/2017 Art. 12(1), as amended by PMK 34/2025"],
    ["Personal goods above USD 500", "10% import duty on the value above USD 500, plus VAT; income tax (PPh) not collected", "Art. 12(6) and 24(1), as amended"],
    ["Goods customs treats as not for personal use", "10% duty on the full value with no allowance, plus VAT and 5% income tax; red lane", "Art. 7, 17 and 24(3), as amended"],
    ["Special hajj pilgrims (jemaah haji khusus)", "Allowance of FOB USD 2,500 instead of USD 500", "Art. 12(2)(b), added by PMK 34/2025"],
    ["Cash or other payment instruments of Rp100 million or more", "Declare on arrival and on departure; red lane", "Art. 2(2)(c), 5 and 17"],
    ["Gold bars, ingots, granules and dore taken out", "Export duty of 7.5% to 15%, depending on the form and the reference price; jewellery not listed", "PMK 80/2025, Art. 3 and annex"],
    ["Gold jewellery taken out for sale", "Declared as export goods on an export notice (pemberitahuan ekspor barang)", "PMK 203/2017 Art. 2(2)(a) and 3"],
], "Indonesian customs rules for gold carried by travellers")}

<h2>Arriving: the USD 500 allowance</h2>
<p>Article 12(1) of PMK 203/2017 exempts a passenger's personal goods (barang pribadi) obtained outside Indonesia's customs area from import duty up to a customs value of "paling banyak FOB USD500.00" per person for each arrival. PMK 34 of 2025, signed on 26 May 2025 and in force from 6 June 2025, kept that figure and added that goods within it are also free of VAT and luxury goods sales tax and excluded from income tax (Article 12(5)). The allowance is per passenger, not per item, so a gold chain, a phone and gifts bought on the same trip all share the one USD 500.</p>
<p>Above the allowance, Article 24(1) as amended sets the charges on personal goods: import duty of 10%, calculated on the total value minus USD 500, then VAT (and luxury goods sales tax where it applies) at the rates in the tax laws, with income tax excluded. PMK 131 of 2024, in force since 1 January 2025, sets VAT at 12%, but for imports of goods outside the luxury goods tax it charges that 12% on "nilai lain" of 11/12 of the import value (Article 3), which works out at 11%.</p>
<p>The regulation has no special import rule for gold: jewellery, coins and bars are judged by the same personal goods test. Article 7 lets customs class goods as not for personal use on the basis of risk management, and those goods get no allowance: 10% duty on their full value, VAT and income tax of 5% of the import value (Article 24(3) as amended), with a physical check in the red lane. Several identical new pieces, or bars beyond what one person keeps, are the kind of gold that can be classed this way.</p>
<p><strong>Special hajj pilgrims</strong> get a larger allowance. PMK 34/2025 added an allowance of FOB USD 2,500 for jemaah haji khusus (Article 12(2)(b)), and lets regular hajj pilgrims, passengers over 60 and people with disabilities declare orally (Article 9(3)). Umrah travellers are not named, so the ordinary USD 500 applies to gold bought in Makkah or Jeddah on an umrah trip.</p>

<h2>Declaring at the airport</h2>
<p>Article 9 says goods brought in by a passenger must be declared to customs no later than arrival, orally where allowed or in writing on the Customs Declaration, on paper or electronically. Customs now takes the electronic form through the Customs Declaration on All Indonesia, the arrival declaration that travellers can fill in from three days before arrival, and goods above USD 500 must be reported on it (Bisnis.com, 2 January 2026). Declared gold above the allowance goes to the red lane, where an officer checks it and works out the duty and taxes on your invoice. Keep invoices: without one, the officer sets the value.</p>
<p>Gold sent ahead or after you in unaccompanied baggage counts as arriving with you only if it lands within 15 days after you for air travel (60 days for sea), or no more than 30 days before you (Article 8).</p>

<h2>Bringing your own jewellery back</h2>
<p>Gold you already owned in Indonesia is not a new import when you come home, but you may have to show that. Article 4 lets a passenger who takes goods out and will bring them back file a notice of goods to be brought back (pemberitahuan pembawaan barang untuk dibawa kembali) at departure; the officer inspects the goods and signs it, and Article 22 says you show it again when the goods return. For an expensive set worn on a trip to the Gulf or Malaysia, filing this notice on the way out is the simplest way to stop it being taxed as new on the way in.</p>

<h2>Worked example: a family back from umrah</h2>
{EX}
<p>A couple land at Soekarno-Hatta after umrah via Jeddah. The wife wears a 4 g 18K ring she took from Jakarta, with a return notice filed when they left. In her bag is a new 20 g 21K bangle set bought in Jeddah, with its invoice, and nothing else bought abroad. Her husband brought back dates and prayer mats worth less than USD 100.</p>
{tbl(["Item", "Example value", "How Indonesian customs treats it"], [
    ["4 g 18K ring, taken out and brought back", money(_id_ring, "USD", 0), "Not a new import: the return notice shows it left Indonesia"],
    ["New 20 g 21K bangle set", money(_id_set, "USD", 0) + " gold value", "Personal goods: " + money(_id_set_over, "USD", 0) + " above her USD 500 allowance"],
    ["10% import duty on the excess", money(_id_set_duty, "USD", 0), "Art. 24(1)(a) and (b)"],
    ["VAT, 12% on 11/12 of value plus duty", money(_id_set_vat, "USD", 0), "PMK 131/2024 Art. 3, assuming no luxury goods tax applies"],
    ["Total to pay", money(_id_set_duty + _id_set_vat, "USD", 0), "Paid in rupiah at the exchange rate customs applies"],
], "Worked example: gold brought into Indonesia after an umrah trip")}
<p>The husband's own allowance is not added to hers: each passenger's allowance covers that passenger's goods. Her invoice will include the Jeddah shop's making charge and Saudi VAT, so the real customs value, and the duty, is higher than the gold value shown here. Value each piece before you fly with the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>

<h2>Leaving Indonesia: export duty on gold bars</h2>
<p>PMK 80 of 2025, signed on 17 November 2025 by Finance Minister Purbaya Yudhi Sadewa and promulgated on 9 December 2025, puts export duty (bea keluar) on four kinds of gold, and took effect 14 days after promulgation, on 23 December 2025. The rate depends on the export reference price (harga referensi): one column applies from USD 2,800 up to less than USD 3,200 per troy ounce, and a higher column from USD 3,200 (Article 3(2)).</p>
{tbl(["Gold form (tariff code)", "Reference price USD 2,800 to under 3,200", "Reference price USD 3,200 or more"], [
    ["Minted bars (ex 7115.90.10)", "7.5%", "10%"],
    ["Unwrought gold in lumps, ingots and cast bars, not dore (ex 7108.12.10)", "7.5%", "10%"],
    ["Unwrought gold in granules and other forms, not dore (ex 7108.12.90)", "10%", "12.5%"],
    ["Dore in lumps, ingots, cast bars and other forms", "12.5%", "15%"],
], "Indonesian export duty rates on gold under PMK 80/2025")}
<p>The duty is the rate times the quantity times the export price per unit set by the Director General of Customs and Excise, times the exchange rate (Article 5). The regulation has no exemption for passengers or for small amounts, and it does not list gold jewellery (heading 7113) or gold coins. Customs has applied it to travellers: on 6 January 2026 a US citizen leaving Soekarno-Hatta with 3,000 g of minted bars declared them and paid export duty at 10%, reported as about Rp656 million (CNBC Indonesia, 8 January 2026).</p>
<p>At the example price on this page, a 100 g 24K minted bar worth {money(_id_bar, "USD", 0)} carried out when the higher column applies would pay about {money(_id_bar_bk, "USD", 0)} in export duty. Jewellery you wear out of the country is not in the duty table, but under Article 2(2)(a) and 3 of PMK 203/2017 gold jewellery in tariff chapter 71 taken out for trade must be declared on an export notice. Cash and other payment instruments of Rp100 million or more must be declared on departure as well as on arrival.</p>
<p>Many Indonesian travellers are flying to Saudi Arabia, which asks everyone entering or leaving with gold, jewellery and cash worth SAR 40,000 or more to declare it: see <a href="/guides/leaving-saudi-arabia-with-gold/">the Saudi declaration rule</a>. For the UAE limit, see <a href="/guides/dubai-gold-customs-allowance/">the Dubai gold customs allowance</a>.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Counting the USD 500 per item or per family.</strong> It is per passenger for each arrival and covers everything that passenger bought abroad.</li>
<li><strong>Using the gold value instead of the invoice.</strong> Customs values what you paid, making charges and foreign VAT included.</li>
<li><strong>Quoting income tax at 10% or 20%.</strong> Since the 2025 amendment, personal goods above the allowance pay duty and VAT but no income tax; 5% income tax applies only to goods classed as not for personal use.</li>
<li><strong>Taking jewellery abroad without a return notice.</strong> An expensive set with no record of leaving can be taxed as new on the way back.</li>
<li><strong>Assuming bars bought in Indonesia leave duty free.</strong> Since 23 December 2025, minted bars and ingots taken out pay export duty of 7.5% or 10%, more for granules and dore.</li>
<li><strong>Hiding gold on the body or in luggage.</strong> Customs at Lombok airport stopped about 5.29 kg of gold, including a 294.2 g bracelet found in a backpack, in October 2026 (Koran Jakarta, 14 October 2026).</li>
</ul>
<p>For the rupiah price per gram, Antam bar prices and the VAT that shops charge on jewellery, see the <a href="/gold-price/idr/">gold price in Indonesia</a>, and for the declaration rules country by country, <a href="/guides/how-to-declare-gold-at-customs/">how to declare gold at customs</a>. If you buy at home instead, <a href="/guides/how-to-buy-gold-in-indonesia/">how to buy gold in Indonesia</a> explains why no VAT is collected on a certified bar and the 0.25% tax on selling a bar above Rp10 million to a bullion bank. This page explains the published rules; it is not advice to buy or move gold. Allowances, rates and reference prices change, so confirm the current position with Indonesian Customs (Bea Cukai) before you travel.</p>''',
      faqs=[("How much gold can I bring into Indonesia?", "There is no gram limit. Gold bought abroad counts towards each passenger's duty-free allowance of FOB USD 500 per arrival under PMK 203/2017 as amended by PMK 34/2025; above it, customs charges 10% import duty on the excess plus VAT, and no income tax. Special hajj pilgrims have an allowance of USD 2,500."),
            ("How many grams of gold is USD 500?", _id_usd_dated(faq=True)),
            ("Do I pay tax on gold I bought in Saudi Arabia after umrah?", "If it is worth more than USD 500 together with everything else you bought abroad, yes: 10% import duty on the value above USD 500, then VAT, which for goods outside the luxury goods tax works out at 11%. The larger USD 2,500 allowance is for special hajj pilgrims only."),
            ("Is there export duty on gold leaving Indonesia?", "Yes for bars and raw gold. Since 23 December 2025, PMK 80/2025 charges 7.5% or 10% on minted bars and ingots, 10% or 12.5% on granules and 12.5% or 15% on dore, the higher rate applying when the reference price is USD 3,200 an ounce or more. Gold jewellery is not on the list."),
            ("How do I avoid paying duty on my own jewellery when I come back?", "File a notice of goods to be brought back with customs when you leave (Article 4 of PMK 203/2017); the officer inspects and signs it, and you show it when you return.")],
      tools=[("/gold-price/idr/", "Gold price in Indonesia"), ("/tools/gold-value-calculator/", "Gold Value Calculator"), ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home")],
      keyfigs=[("Gram limit", "None set"), ("Duty free", "USD 500 a passenger"), ("Export duty on bars", "7.5% to 15%")],
      date="2026-12-20",
      sources=[("PMK 203/PMK.04/2017 on export and import of goods carried by passengers and crew (Berita Negara 2017 No. 1900)", "https://peraturan.go.id/files/bn1900-2017.pdf"),
               ("PMK 34 of 2025 amending PMK 203/PMK.04/2017 (signed 26 May 2025, in force 6 June 2025)", "https://peraturan.go.id/files/permenkeu-no-34+-tahun-2025.pdf"),
               ("Ministry of Finance JDIH: PMK 203/PMK.04/2017 status and amendments", "https://jdih.kemenkeu.go.id/dok/203-pmk-04-2017/overview"),
               ("PMK 80 of 2025 on gold export goods subject to export duty and the rates (Ministry of Finance JDIH)", "https://jdih.kemenkeu.go.id/api/download/df176aea-0717-4e9a-8377-a9acd4cbfc85/2025pmkeuangan080.pdf"),
               ("PMK 131 of 2024 on VAT, in force 1 January 2025 (Ministry of Finance JDIH)", "https://jdih.kemenkeu.go.id/api/download/ad276b82-94bd-4197-b409-af33e2842cd6/2024pmkeuangan131.pdf"),
               ("Bisnis.com: goods above USD 500 pay import duty; declaration on All Indonesia, 2 January 2026", "https://ekonomi.bisnis.com/read/20260102/259/1941051/catat-bawa-barang-bawaan-di-atas-us500-kena-pungutan-bea-masuk"),
               ("CNBC Indonesia: US citizen pays export duty on 3,000 g of gold at Soekarno-Hatta, 8 January 2026", "https://www.cnbcindonesia.com/news/20260108090218-4-700547/bawa-3000-gram-emas-warga-as-ini-bayar-bk-rp656-juta-di-soetta"),
               ("Koran Jakarta: customs tightens checks on passengers' goods, Lombok gold case, 14 October 2026", "https://koran-jakarta.com/2026-10-14/bea-cukai-perketat-pengawasan-barang-dari-luar-negeri-penumpang-pesawat-harus-siap")])
