# A43, 29 Dec 2026 UTC (expansion-plan A43 queue item 20). Sources opened in this run: OJK press release SP 178/GKPB/OJK/XI/2024
# (14 Nov 2024), POJK 17 of 2024 on bullion business (text to Article 42), OJK FAQ on POJK 17/2024, OJK press release 26 Feb 2025
# (launch), OJK press release SP 48/GKPB/OJK/III/2026 (6 Mar 2026, bullion roadmap and tonnages), Bisnis.com 7 Aug 2026 (two licensed
# players); PMK 48/2023 text (peraturan.go.id), PMK 51/2025 and PMK 52/2025 abstracts (Ministry of Finance JDIH), Kontan 31 Jul 2025,
# DDTCNews 1 Aug 2025 and 17 Apr 2025; PPATK Regulation 2 of 2021 (Berita Negara 2021 No. 71), Hukumonline 3 Jul 2015 (PP 43/2015),
# Kontan 3 Nov 2021 (PP 109/2021 late fines). Antam (logammulia.com) and Pegadaian product pages did not open in this run, so no Antam
# price list, buyback terms or Tabungan Emas fees are quoted.
_ib_bar_g = 10               # example bar weight in grams
_ib_small_g = 4              # second example bar (below the Rp10 million line at late-2026 prices)
_ib_ring_g = 10              # example 18K bracelet weight
_ib_make = 0.10              # example workmanship charge, 10% of the gold value (assumption, each shop sets its own)
_ib_vat_trader = 0.011       # PMK 48/2023 Art. 14(4)(a): 10% of the VAT rate, 1.1% (DJP, May 2023)
_ib_pph_sell = 0.0025        # PMK 51/2025: 0.25% on a final consumer's bar sale to a bullion LJK above Rp10 million (Kontan, 31 Jul 2025)
_ib_line = 10_000_000        # Rp10 million line


def _ib_example():
    """Worked example in rupiah from the site's reference price (dated); a plain method note without it."""
    from registry import REF, REF_FX, ref_has, ref_karat_g, money_ref
    if not REF or not ref_has("IDR"):
        return ('<p>The rupiah figures depend on the day\'s price; the <a href="/gold-price/idr/">gold price in Indonesia</a> page has '
                'today\'s rate per gram by kadar. For a bar, multiply the weight by the 24K price per gram; for jewellery, multiply by the purity, '
                'add the workmanship charge, then add VAT at 1.1% of the price.</p>')
    when = REF["updated"].strftime("%d %B %Y").lstrip("0")
    fx = REF_FX["rates"]["IDR"]
    r = lambda v: money_ref(v, "IDR", 0)
    g24, g18 = ref_karat_g(24), ref_karat_g(18)
    bar = _ib_bar_g * g24
    small = _ib_small_g * g24
    ring_gold = _ib_ring_g * g18
    ring_make = ring_gold * _ib_make
    ring_vat = (ring_gold + ring_make) * _ib_vat_trader
    sale_pph = lambda usd: usd * _ib_pph_sell if usd * fx > _ib_line else 0
    rows = [
        [f"{_ib_bar_g} g 24K bar from a seller", r(bar) + " gold value", "None collected from a final consumer", "None collected from a final consumer", r(bar) + " plus the seller's premium"],
        [f"{_ib_ring_g} g 18K bracelet from a trader with a tax invoice for it", r(ring_gold) + " gold, " + r(ring_make) + " workmanship (example 10%)", r(ring_vat) + " (1.1%)", "None collected from a final consumer", r(ring_gold + ring_make + ring_vat)],
    ]
    sell_rows = [
        [f"{_ib_small_g} g bar", r(small), "Rp10 million or less" if small * fx <= _ib_line else "Above Rp10 million", r(sale_pph(small)) if sale_pph(small) else "Nothing collected"],
        [f"{_ib_bar_g} g bar", r(bar), "Rp10 million or less" if bar * fx <= _ib_line else "Above Rp10 million", r(sale_pph(bar)) if sale_pph(bar) else "Nothing collected"],
    ]
    return (f'<p>At the last reported world price ({when}), one gram of 24K gold was worth {r(g24)} and one gram of 18K (kadar 75%) {r(g18)}. '
            'Here is what the tax rules mean for a bar and a bracelet bought by a final consumer.</p>'
            + tbl(["Purchase", "Price before tax", "VAT", "PPh 22", "You pay"], rows,
                  f"Worked example: buying gold in Indonesia as a final consumer, at the reference price of {when}")
            + '<p>If you later sell a bar back to a licensed bullion institution (Pegadaian or BSI), the institution collects PPh 22 only when the payment is above Rp10 million. '
              'Using the gold value as the sale price (a real buyback is lower):</p>'
            + tbl(["Bar sold to a bullion institution", "Example sale price", "Against the Rp10 million line", "PPh 22 at 0.25%"], sell_rows,
                  f"Worked example: PPh 22 when a final consumer sells a gold bar to a bullion institution, at the reference price of {when}"))


_ib_steps = [
    ("Choose the form", "A bar of 99.99% gold, jewellery priced by kadar plus workmanship, or gold held for you by a bullion institution. The tax and the rules differ for each."),
    ("Check the day's price per gram", "Compare any quote with the gold value for its purity; a bar seller's price and its buyback price are both shown separately from the world price."),
    ("Ask what tax is on the bill", "A trader adds VAT of 1.1% on jewellery when it holds a tax invoice for the piece; no PPh 22 is collected from you as a final consumer, and you need no exemption letter."),
    ("Keep the certificate and invoice", "A bar's certificate is what makes it a 99.99% bar for tax purposes and what a buyer will ask for when you sell."),
    ("If a bullion institution holds your gold, know which account it is", "A gold deposit (simpanan emas) is unallocated and the institution may use most of it; custody (penitipan emas) is allocated and must be returned as deposited."),
    ("Expect ID and reports on large deals", "Jewellery and precious metal dealers report transactions of Rp500 million or more in a day to PPATK within 14 working days."),
]

guide("how-to-buy-gold-in-indonesia", "How to Buy Gold in Indonesia: Bars, Bullion Banks and Tax", "How to buy gold in Indonesia",
      "How to buy gold in Indonesia: VAT and PPh 22 on bars and jewellery, OJK bullion banks Pegadaian and BSI, the Rp500 million PPATK report, worked example.",
      "bill", 8, live("IDR", "Indonesia") + f'''
<p><strong>In Indonesia you can buy gold as bars (99.99% gold, sold with a certificate), as jewellery priced by its kadar plus a workmanship charge, or as gold held for you by one of the two bullion institutions licensed by the Financial Services Authority (OJK): Pegadaian and Bank Syariah Indonesia (BSI). A final consumer pays no PPh 22 income tax on either bars or jewellery, and no VAT is collected on a certified bar; jewellery bought from a trader carries VAT of 1.1% of the price.</strong> Selling a bar back to a bullion institution costs nothing in tax up to Rp10 million, and 0.25% above that.</p>
<p>The rupiah price per gram is on the <a href="/gold-price/idr/">gold price in Indonesia</a> page, which also explains the jewellery VAT rates. This guide covers what is new since 2024: the bullion business rules in OJK Regulation (POJK) 17 of 2024, the gold tax changes of 1 August 2025 (PMK 51/2025 and PMK 52/2025), and the report dealers must file with the financial intelligence unit, PPATK. It was checked on 29 December 2026 against the regulations and OJK's own releases. Antam's daily bar price list could not be opened for this update, so no Antam price is quoted here.</p>

<h2>Step by step</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _ib_steps)}</ol>

<h2>The three ways to buy gold in Indonesia</h2>
{tbl(["Route", "Where", "Tax for a final consumer", "Main rule", "Source"], [
    ["Gold bars (emas batangan)", "Antam boutiques, Pegadaian, banks and licensed sellers", "VAT not collected on a certified 99.99% bar; no PPh 22", "Keep the certificate: it proves the purity", "PP 49/2022 Art. 25 (DDTCNews); PMK 48/2023 Art. 5(1)(a)"],
    ["Jewellery (emas perhiasan)", "Gold shops (toko emas) and manufacturers", "VAT 1.1% from a trader with a tax invoice, 1.65% without one or from a manufacturer; no PPh 22", "Priced by kadar plus workmanship (ongkos)", "PMK 48/2023 Art. 14(3) and (4)"],
    ["Gold held by a bullion institution", "Pegadaian and BSI, the only OJK licensed bullion institutions", "As for bars; 0.25% PPh 22 when you sell above Rp10 million", "Unallocated deposit or allocated custody: different protection", "POJK 17/2024; PMK 51/2025"],
], "Ways to buy gold in Indonesia, as of 29 December 2026")}

<h2>Tax when you buy: VAT and PPh 22</h2>
<p>Finance Minister Regulation (PMK) 48 of 2023, in force since 1 May 2023, sets the taxes on gold jewellery and gold bars. Article 2(5) has sellers collect PPh 22 income tax of <strong>0.25% of the selling price</strong>, but Article 5(1)(a) excludes sales to a final consumer (konsumen akhir). A person buying for themselves does not pay it and, as DDTCNews reported on 17 April 2025, does not need to show an exemption letter (surat keterangan bebas) to avoid it.</p>
<p>PMK 52 of 2025, the second amendment to PMK 48/2023, signed on 25 July 2025 and in force since 1 August 2025, widened the list of buyers from whom PPh 22 is not collected: final consumers, taxpayers on the final small business (UMKM) tax, holders of an exemption letter, Bank Indonesia, sales through the digital gold physical market, and sales to a bullion institution licensed by OJK (Ministry of Finance abstract; Kontan, 31 July 2025). Kontan reported that the change ended a double collection, in which a supplier took 0.25% and the bullion institution another 1.5% on the same purchase.</p>
<p>VAT works differently for the two forms:</p>
<ul>
<li><strong>Bars.</strong> DDTCNews reported that under Article 25 of Government Regulation (PP) 49 of 2022, VAT is not collected on the delivery of gold bars that are not for the state's foreign exchange reserve, and that a gold bar for this purpose has a purity of at least 99.99%, shown by a certificate.</li>
<li><strong>Jewellery.</strong> PMK 48/2023 charges VAT at a set share of the normal rate. Under Article 14(4), a trader (pedagang) selling to a consumer charges 10% of the VAT rate times the selling price when it holds a tax invoice for the piece, and 15% when it does not; under Article 14(3)(b) a manufacturer (pabrikan) selling to a consumer charges 15%. The Directorate General of Taxes put these at 1.1% and 1.65% of the price when the rule took effect.</li>
</ul>
<p>So a certified bar carries no VAT or income tax for you, while a bracelet from a shop carries 1.1% on its whole price, workmanship included. The seller's premium over the gold value is a price, not a tax, and is not limited by any of these rules.</p>

<h2>Bullion banks: Pegadaian and BSI under POJK 17/2024</h2>
<p>OJK announced POJK 17 of 2024 on bullion business (kegiatan usaha bulion) on 14 November 2024, and the President launched the first services on 26 February 2025. Article 2(1) lists the activities: gold deposits (simpanan emas), gold financing (pembiayaan emas), gold trading (perdagangan emas), gold custody (penitipan emas) and other activities. Gold here means bars or plates of at least 99.9% gold (Article 1).</p>
<p>Only financial institutions whose main business is lending or financing may apply, not rural banks or microfinance institutions (Article 21), and they need core capital or equity of at least <strong>Rp14 trillion</strong> (Article 22(1)); an institution offering only custody is exempt from that figure. In August 2026 OJK said no institution other than Pegadaian and BSI had been licensed (Bisnis.com, 7 August 2026). OJK's bullion roadmap of 6 March 2026 put the gold they managed at 153.05 tonnes in February 2026, of which Pegadaian's gold savings (tabungan emas) held 19.25 tonnes and BSI's gold deposits 26.62 kg.</p>
{tbl(["", "Gold deposit (simpanan emas)", "Gold custody (penitipan emas)"], [
    ["Type of account", "Unallocated (Article 5(1))", "Allocated (Article 14(2))"],
    ["Can the institution use your gold?", "Yes, to fund gold financing or trading (Article 5(2)), up to 70% of unallocated deposits in the first stage, 80% in the second and 90% in the third (Articles 28 to 30)", "No (Article 17)"],
    ["What you get back", "Gold of the same amount under your agreement", "Your own gold, in the condition it was deposited (Article 14(1)(b))"],
    ["If the institution fails", "No special protection in the regulation", "Custody gold is not part of the bankruptcy estate and goes back to customers (Article 16)"],
], "Gold deposits and gold custody under POJK 17 of 2024")}
<p>The difference matters if you keep a large amount with an institution: a deposit is a claim on the institution for gold, while custody is your metal held for you. The regulation also requires that gold trading be physical (Article 13(1)). OJK names a separate regulation, POJK 2 of 2026 of 23 February 2026, for gold ETFs; for how such funds work, see <a href="/guides/gold-etfs-explained/">gold ETFs explained</a>.</p>

<h2>Selling back: the Rp10 million line</h2>
<p>PMK 51 of 2025 (signed 25 July 2025, in force 1 August 2025) makes licensed bullion institutions PPh 22 collectors when they buy gold bars. Kontan reported that when a final consumer sells gold to a bullion institution, nothing is collected on a sale of up to <strong>Rp10 million</strong>; above that the institution collects <strong>0.25% of the purchase price</strong>. DDTCNews reported the same line from the Directorate General of Taxes on 1 August 2025, naming Pegadaian and BSI as the two bullion banks. PPh 22 is a prepayment of income tax, not a separate fee. For how to compare buyback offers, see <a href="/guides/how-to-sell-gold-bars/">how to sell gold bars</a>.</p>

<h2>Large purchases: the Rp500 million report to PPATK</h2>
<p>Jewellery and precious metal dealers (pedagang permata dan perhiasan/logam mulia) are reporting parties under Government Regulation 43 of 2015, which requires them to apply know-your-customer rules (Hukumonline, 3 July 2015). PPATK Regulation No. 2 of 2021, promulgated on 29 January 2021, sets the report:</p>
<ul>
<li>A dealer selling to an end user reports any transaction, in rupiah or foreign currency, of <strong>Rp500 million or more</strong> (Article 2(1)(a) and Article 4). The rule covers the transaction whatever the payment method, not only cash.</li>
<li>Several transactions on one day that add up to Rp500 million count together (Article 3(2)), so splitting a purchase over several bills on the same day does not avoid the report.</li>
<li>The report goes to PPATK through its goAML system within <strong>14 working days</strong> of the transaction (Articles 27 and 29), and the dealer keeps the documents for at least 5 years (Article 38).</li>
</ul>
<p>Late reports cost the dealer Rp25,000 per report per day for up to 40 days under PP 109 of 2021 (Kontan, 3 November 2021). For you, this means a dealer asking for your ID and details on a large bridal set or a 500 g bar is following the law.</p>

<h2>Worked example: a bar and a bracelet</h2>
{_ib_example()}
<p class="sm">Example only, at the dated reference price. The 10% workmanship charge is an assumption; each shop sets its own, see <a href="/guides/gold-making-charges-explained/">gold making charges explained</a>. Bar sellers add a premium over the gold value that is not shown. The bracelet's gold value uses 75% purity; check the kadar stamped on the piece.</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Paying PPh 22 as a private buyer.</strong> Sellers do not collect it from final consumers, and you need no exemption letter.</li>
<li><strong>Expecting VAT on a certified bar.</strong> VAT is not collected on 99.99% bars with a certificate; if a bill adds it, ask why. Thailand also charges no VAT on bars of at least 96.5% gold; see <a href="/guides/how-to-buy-gold-in-thailand/">how to buy gold in Thailand</a>.</li>
<li><strong>Losing the bar's certificate.</strong> It proves the purity that the tax treatment depends on, and buyers ask for it.</li>
<li><strong>Treating a gold deposit like custody.</strong> Deposited gold is unallocated and may be lent out; only custody gold stays yours if the institution fails.</li>
<li><strong>Splitting a large purchase on one day.</strong> Same-day transactions are added together for the Rp500 million report.</li>
<li><strong>Buying bars without checking them.</strong> Read <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a> before paying a seller you do not know.</li>
<li><strong>Forgetting the export duty when you travel.</strong> Bars carried out of Indonesia pay export duty of 7.5% to 15%; see <a href="/guides/bringing-gold-to-indonesia/">bringing gold to Indonesia</a>.</li>
</ul>
<p>This guide explains how buying gold works in Indonesia. It is not legal, tax or investment advice and does not recommend any seller, institution or product. Confirm current rules with the Directorate General of Taxes (DJP), OJK and PPATK, and speak to a licensed adviser before investing.</p>''',
      faqs=[("Do I pay tax when I buy gold in Indonesia?", "As a final consumer you pay no PPh 22 income tax on bars or jewellery (PMK 48/2023 Article 5(1)(a)), and VAT is not collected on certified 99.99% gold bars. Jewellery from a trader carries VAT of 1.1% of the price, or 1.65% if the trader has no tax invoice for the piece or you buy from a manufacturer."),
            ("Which bullion banks are licensed in Indonesia?", "Pegadaian and Bank Syariah Indonesia (BSI). In August 2026 OJK said no other institution had a bullion licence under POJK 17 of 2024, which requires core capital or equity of at least Rp14 trillion."),
            ("Is there tax when I sell gold bars to Pegadaian or BSI?", "Not on a sale of up to Rp10 million. Above that, the bullion institution collects PPh 22 of 0.25% of the purchase price under PMK 51/2025, in force since 1 August 2025.")],
      tools=[("/gold-price/idr/", "Gold price in Indonesia"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/tools/gold-value-calculator/", "Gold Value Calculator")],
      keyfigs=[("VAT on certified bars", "Not collected"), ("Bullion banks licensed", "2 (Pegadaian, BSI)"), ("Dealer report from", "Rp500 million")],
      howto=_ib_steps, date="2026-12-29", cat="howto",
      sources=[("OJK: press release SP 178/GKPB/OJK/XI/2024, OJK issues POJK on bullion business, 14 November 2024", "https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Pages/OJK-Terbitkan-POJK-Penyelenggaraan-Kegiatan-Usaha-Bulion.aspx"),
               ("OJK: POJK 17 of 2024 on bullion business (Penyelenggaraan Kegiatan Usaha Bulion)", "https://ojk.go.id/id/regulasi/Documents/Pages/POJK-17-Tahun-2024-Penyelenggaraan-Kegiatan-Usaha-Bulion/POJK%2017%20Tahun%202024%20Penyelenggaraan%20Kegiatan%20Usaha%20Bulion.pdf"),
               ("OJK: FAQ on POJK 17 of 2024", "https://ojk.go.id/id/regulasi/Documents/Pages/POJK-17-Tahun-2024-Penyelenggaraan-Kegiatan-Usaha-Bulion/FAQ%20POJK%2017%20Tahun%202024%20Penyelenggaraan%20Kegiatan%20Usaha%20Bulion.pdf"),
               ("OJK: bullion business (gold bank services) in Indonesia, 26 February 2025", "https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Pages/Kegiatan-Usaha-Bulion-Layanan-Bank-Emas-di-Indonesia--.aspx"),
               ("OJK: press release SP 48/GKPB/OJK/III/2026, bullion roadmap 2026 to 2031, 6 March 2026", "https://www.ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Documents/Pages/OJK-Luncurkan-Roadmap-Bulion-2026-2031/SP%2048%20OJK%20Luncurkan%20Roadmap%20Pengembangan%20dan%20Penguatan%20Kegiatan%20Usaha%20dan%20Ekosistem%20Bulion%202026-2031.pdf"),
               ("PMK 48 of 2023 on income tax and VAT on gold jewellery and gold bars", "https://peraturan.go.id/files/permenkeu-no-48-tahun-2023.pdf"),
               ("Ministry of Finance JDIH: PMK 51 of 2025 (signed 25 July 2025, in force 1 August 2025)", "https://jdih.kemenkeu.go.id/api/download/f40b0da8-a70e-4328-ad47-d11514c29f0c/51%20Tahun%202025.pdf"),
               ("Ministry of Finance JDIH: PMK 52 of 2025, second amendment to PMK 48/2023", "https://jdih.kemenkeu.go.id/api/download/84f0d758-4fab-4656-9e83-003359dde37b/52%20Tahun%202025.pdf"),
               ("PPATK Regulation No. 2 of 2021 on reports by providers of goods and services through goAML (Berita Negara 2021 No. 71)", "https://peraturan.go.id/files/bn71-2021.pdf"),
               ("Kontan: DJP issues gold tax rules for bullion banks, final consumers stay tax free, 31 July 2025", "https://nasional.kontan.co.id/news/djp-terbitkan-aturan-pajak-emas-di-bank-bulion-konsumen-akhir-tetap-bebas-pajak"),
               ("DDTCNews: Pegadaian and BSI appointed bullion banks, now collect PPh 22, 1 August 2025", "https://news.ddtc.co.id/berita/nasional/1812599/pegadaian-dan-bsi-ditunjuk-jadi-bank-bulion-kini-pungut-pph-pasal-22"),
               ("DDTCNews: final consumers buying gold bars pay no PPh 22 or VAT, 17 April 2025", "https://news.ddtc.co.id/berita/nasional/1810112/beli-emas-batangan-konsumen-akhir-tak-kena-pph-pasal-22-dan-ppn"),
               ("Bisnis.com: bullion ecosystem passes 150 tonnes, only 2 players licensed by OJK, 7 August 2026", "https://market.bisnis.com/read/20260807/235/1994414/ekosistem-bullion-capai-150-ton-emas-baru-2-pemain-kantongi-izin-ojk"),
               ("Hukumonline: the parties required to report to PPATK (PP 43 of 2015), 3 July 2015", "https://www.hukumonline.com/berita/a/ini-pihak-pihak-wajib-lapor-ppatk-terkait-transaksi-mencurigakan-lt559610dc5d3be"),
               ("Kontan: PP 109/2021 and PPATK late reporting fines, 3 November 2021", "https://nasional.kontan.co.id/news/ada-pp-1092021-ppatk-berharap-tingkat-kepatuhan-pihak-pelapor-meningkat?page=all")])
