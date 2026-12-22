_V = 11.664              # grams in 1 vori (bhori), as BAJUS prices and bdnews24 states
_ANA = _V / 16            # 16 ana in a vori (bdnews24, 22 Oct 2026)
_RATI = _V / 96           # 96 rati in a vori, so 6 rati in an ana (bdnews24)
_TOLA = 11.6638038        # 180 grains of 64.79891 mg (NIST Handbook 44)


def _g(x, dp=3):
    return f"{x:,.{dp}f}".rstrip("0").rstrip(".")


_unit_rows = [
    ["1 vori (bhori)", "16 ana = 96 rati", _g(_V) + " g"],
    ["1 ana", "6 rati", _g(_ANA, 4) + " g"],
    ["1 rati", "one sixth of an ana", _g(_RATI, 4) + " g"],
    ["1 gram", _g(1 / _V, 4) + " vori = " + _g(16 / _V, 3) + " ana = " + _g(96 / _V, 2) + " rati", "1 g"],
]

_weights = [("1 rati", _RATI), ("1 ana", _ANA), ("2 ana", 2 * _ANA), ("4 ana (quarter vori)", 4 * _ANA),
            ("8 ana (half vori)", 8 * _ANA), ("1 vori", _V), ("2 vori", 2 * _V), ("5 vori", 5 * _V),
            ("7.5 vori", 7.5 * _V), ("10 vori", 10 * _V)]
_pure_rows = [[n, _g(w, 3) + " g", _g(w * 22 / 24, 3) + " g", _g(w * 21 / 24, 3) + " g", _g(w * 18 / 24, 3) + " g"]
              for n, w in _weights]

# Worked example: a 25 gram necklace in vori, ana and rati
_n = 25 / _V
_nv = int(_n)
_na_f = (_n - _nv) * 16
_na = int(_na_f)
_nr = (_na_f - _na) * 6

# Labelled example price: BAJUS 22K per vori, in force from 11 December 2026 (Kaler Kantho, 18 Dec 2026)
_P = 206803

_cmp_rows = [
    ["Grams", _g(_TOLA, 4), _g(_V, 3)],
    ["Where it is used", "India, Pakistan, Nepal, the Gulf", "Bangladesh"],
    ["Smaller units", "masha and ratti", "16 ana, 96 rati"],
    ["Basis", "180 grains", "the tola rounded to 11.664 g"],
]

guide("vori-to-gram", "1 Vori Gold in Gram: Vori, Ana and Rati Conversion Table", "1 vori gold in gram",
      "1 vori (bhori) of gold is 11.664 grams, 1 ana is 0.729 g and 1 rati is 0.1215 g. Vori, ana and rati conversion tables, with pure gold at 22K, 21K and 18K.",
      "tola", 6, f'''
<p><strong>1 vori (bhori) of gold is 11.664 grams. A vori is divided into 16 ana, and each ana into 6 rati, so 1 ana is 0.729 g and 1 rati is about 0.1215 g.</strong> The Bangladesh Jewellers Association (BAJUS) announces gold prices per vori of 11.664 g, and Bangladeshi newspapers state the same weight, for example Jugantor on 17 December 2026 and bdnews24 on 22 October 2026, which also gives the 16 ana and 96 rati split.</p>

{tbl(["Unit", "Equal to", "In grams"], _unit_rows, "Vori, ana and rati in grams")}

<h2>How to convert vori to grams</h2>
<p>Multiply the number of vori by 11.664. For ana, multiply by 0.729. For rati, multiply by 0.1215. To go the other way, divide grams by 11.664 to get vori, then turn what is left over into ana (multiply the remainder by 16) and rati (multiply the remainder of that by 6).</p>
<p>Worked example: a 25 gram necklace is {_g(_n, 4)} vori. That is {_nv} vori with {_g(_n - _nv, 4)} vori left over. The remainder times 16 is {_g(_na_f, 2)} ana, so {_na} ana, and the last {_g(_na_f - _na, 2)} ana times 6 is {_g(_nr, 1)} rati. A Bangladeshi receipt would show it as {_nv} vori, {_na} ana and about {round(_nr)} rati. The <a href="/tools/gold-unit-converter/">gold unit converter</a> turns grams into vori and back in one step.</p>

<h2>Vori, ana and rati to grams, with pure gold by karat</h2>
<p>The weight on a receipt is the weight of the whole piece. The pure gold in it depends on the karat: 22K is 22 parts in 24, 21K is 21 parts and 18K is 18 parts. BAJUS publishes prices for 22K, 21K and 18K gold and for traditional gold, whose purity it does not state as a karat, so it is left out of the table.</p>
{tbl(["Weight", "Grams", "Pure gold at 22K", "Pure gold at 21K", "Pure gold at 18K"], _pure_rows, "Vori, ana and rati to grams and pure gold")}
<p>Karat fractions are explained on our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page. To value a piece you own at today's rate, save it in <a href="/my-gold/">My Gold Vault</a>, which takes the weight and karat and uses the latest BAJUS rate.</p>

<h2>Is a vori the same as a tola?</h2>
<p>Almost. The tola is defined as 180 grains, and a grain is exactly 64.79891 milligrams in the US National Institute of Standards and Technology Handbook 44, so a tola is 11.6638 g. The vori is the same weight rounded to 11.664 g. The difference is 0.0002 g per vori, about 0.002%, less than a milligram on a single vori. What differs is how each unit is split: in Bangladesh a vori is 16 ana and 96 rati, while in India and Pakistan a tola is split into masha and ratti. Our <a href="/guides/tola-to-grams/">tola to grams</a> guide covers the masha and ratti. Sri Lanka and Chennai use a smaller unit, the sovereign or pawn of 8 g, explained in <a href="/guides/sovereign-gold-weight/">sovereign gold weight</a>.</p>
{tbl(["", "Tola", "Vori (bhori)"], _cmp_rows, "Tola and vori compared")}
<p>Some zakat bodies round further. The National Zakat Foundation in the United Kingdom treats a vori, bhori or Indian tola as 11.66 g. On one vori the gap from 11.664 g is 4 milligrams, but on 10 vori it is 0.04 g, so use 11.664 g when you check a Bangladeshi receipt.</p>

<h2>Turning a price per vori into a price per ana or gram</h2>
<p>BAJUS sets the price per vori, and newspapers report it with the matching price per gram. Divide the price per vori by 11.664 for a gram, by 16 for an ana, and by 96 for a rati.</p>
<p class="callout"><strong>Example price, not today's rate:</strong> from 11 December 2026 BAJUS priced 22K gold jewellery at Tk {_P:,} per vori (reported by Kaler Kantho on 18 December 2026). That works out at Tk {round(_P / _V):,} per gram, Tk {round(_P / 16):,} per ana and Tk {round(_P / 96):,} per rati. For the current figures see the <a href="/gold-price/bdt/">gold price in Bangladesh</a> page, or the same rates in Bangla on <a href="/bn/gold-price/bdt/">/bn/gold-price/bdt/</a>.</p>
<p>Jugantor reports the BAJUS price as including VAT. Making charges and the share a shop deducts when it buys gold back are separate. Our guide <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a> explains each charge with its source.</p>

<h2>How many vori of gold before zakat is due?</h2>
<p>The National Zakat Foundation states the gold nisab as 87.48 grams, which it gives as 7.5 vori or bhori. Bodies that use a nisab of 85 grams arrive at about 7.29 vori (85 ÷ 11.664). Schools differ on the nisab and on whether jewellery that is worn counts, so confirm the figure with a scholar you trust. Our guide to <a href="/guides/zakat-on-gold-explained/">zakat on gold</a> sets out the common method, and the <a href="/tools/zakat-on-gold-calculator/">zakat on gold calculator</a> accepts weights in vori directly and does the sum for you.</p>''',
      faqs=[("How many grams is 1 vori of gold?", "1 vori (bhori) of gold is 11.664 grams. It is the unit BAJUS uses for gold prices in Bangladesh."),
            ("How many grams is 1 ana of gold?", "1 ana is one sixteenth of a vori: 11.664 ÷ 16 = 0.729 grams."),
            ("How many grams is 1 rati of gold?", "A vori has 96 rati, so 1 rati is 11.664 ÷ 96 = about 0.1215 grams. There are 6 rati in an ana."),
            ("How many ana are in 1 vori?", "There are 16 ana in 1 vori, and 96 rati, so each ana is 6 rati."),
            ("Is 1 vori equal to 1 tola?", "Nearly. A tola is 11.6638 g (180 grains) and a vori is 11.664 g, the tola rounded to three decimals. The difference is 0.0002 g.")],
      tools=[("/tools/gold-unit-converter/", "Gold Unit Converter"), ("/gold-price/bdt/", "Gold price in Bangladesh"), ("/my-gold/", "My Gold Vault")],
      keyfigs=[("1 vori", "11.664 g"), ("1 ana", "0.729 g"), ("1 rati", "0.1215 g")],
      sources=[("bdnews24, 22 October 2026: what drives Bangladesh's gold prices (1 bhori = 11.664 g = 16 annas = 96 ratis; BAJUS pricing)", "https://bdnews24.com/business/z0ac0ea9n4"),
               ("Jugantor, 17 December 2026: today's gold price (one vori, 11.664 grams; BAJUS rates)", "https://www.jugantor.com/economics/1200118"),
               ("Kaler Kantho, 18 December 2026: gold price per vori today (BAJUS 22K Tk 2,06,803)", "https://www.kalerkantho.com/online/business/2026/12/18/1781815"),
               ("NIST Handbook 44 (2026), Appendix C: General Tables of Units of Measurement (grain = 64.79891 mg)", "https://www.nist.gov/document/2026-nist-handbook-44-appendix-c"),
               ("National Zakat Foundation: converting bhoris, tolas and voris into grams (11.66 g, nisab 87.48 g = 7.5 vori)", "https://nzf.org.uk/knowledge/how-do-you-convert-your-gold-from-bhoris-tolas-and-voris-into-grams/")],
      date="2026-12-19")
