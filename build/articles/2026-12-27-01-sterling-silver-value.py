import json as _sj, os as _so
from datetime import datetime as _sdt, timezone as _stz


def _silver_ref():
    """Dated silver spot from src/static/data/silver-ref.json (written every 6 hours); None when missing or older than 96 hours."""
    try:
        d = _sj.load(open(_so.path.join(_STATIC, "data", "silver-ref.json"), encoding="utf-8"))
        up = _sdt.fromisoformat(d["updated"].replace("Z", "+00:00"))
        oz = float(d["usd_oz"])
        if not (5 < oz < 500) or (_sdt.now(_stz.utc) - up).total_seconds() > 96 * 3600:
            return None
        return oz, up
    except Exception:
        return None


_sr = _silver_ref()
if _sr:
    _soz, _sup = _sr
    _sw = _sup.strftime("%d %B %Y").lstrip("0")
    _sbasis = f"the last reported silver spot price of ${_soz:,.2f} a troy ounce ({_sw})"
    _slabel = f"at the spot price of {_sw}"
else:
    _soz = SILVER
    _sbasis = f"an <strong>example</strong> silver price of {money(SILVER)} a troy ounce"
    _slabel = "at the example price"
_spg = _soz / OZT
_ster_g = _spg * 0.925

_stds = [("999", "Fine silver", 0.999), ("958", "Britannia silver", 0.9584), ("925", "Sterling silver", 0.925), ("800", "800 silver", 0.8)]
_std_rows = [[m, n, {"999": "99.9%", "958": "95.84%", "925": "92.5%", "800": "80%"}[m], f"${_spg * f:,.3f}", f"${_spg * f * OZT:,.2f}"] for m, n, f in _stds]

_wts = [(10, "10 g (a light chain or ring)"), (31.1034768, "1 troy ounce, 31.10 g"), (50, "50 g"), (100, "100 g"), (250, "250 g"), (500, "500 g"), (1000, "1 kg")]
_wt_rows = [[lab, f"{w * 0.925:,.2f} g", f"${w * _ster_g:,.2f}"] for w, lab in _wts]

guide("sterling-silver-value", "How Much Is Sterling Silver Worth? Price Per Gram", "Sterling silver value",
      "How much sterling silver is worth: 92.5% of its weight times the silver price. 925 value per gram and per ounce, a value table by weight and what 925 proves.",
      "sell", 7, f'''
<p><strong>Sterling silver is worth the value of the pure silver in it: its weight in grams × 0.925 × the price of one gram of pure silver.</strong> At {_sbasis}, one gram of pure silver was worth ${_spg:,.3f}, so one gram of sterling silver held ${_ster_g:,.3f} of silver and 100 grams about ${100 * _ster_g:,.2f}. That is the melt value. A scrap buyer pays less than it, and an antique or a piece by a known maker can be worth more.</p>
<p>The figure moves with the silver price every trading day. For today's price per gram in your currency, see the live <a href="/silver-price/">silver price</a> page, which also lists 925 silver per gram.</p>

<h2>What does 925 mean on silver?</h2>
<p>925 means 925 parts of pure silver in every 1,000 parts of the metal, or 92.5%. The other 7.5% is other metals. The Birmingham Assay Office explains that the number in a silver fineness mark is the parts of pure silver per thousand, and that a hallmark reading 925 confirms sterling silver. The UK Hallmarking Act 1973 lists four silver standards, each shown by its number:</p>
{tbl(["Mark", "Name", "Silver content", f"Value per gram {_slabel}", "Value per troy ounce"], _std_rows, "Silver standards in the Hallmarking Act 1973 and their melt value")}
<p>In the Act the Britannia standard is 958.4 parts per thousand, marked 958. Under the Act a lion passant may also be struck on 925 silver as an optional pictorial mark; pieces marked by the Edinburgh Assay Office carry a lion rampant instead. Our <a href="/guides/gold-hallmarks-explained/">hallmarks guide</a> explains the other parts of a UK hallmark.</p>

<h2>How much is sterling silver worth by weight?</h2>
<p>Melt value of sterling silver {_slabel}, in US dollars. Weigh the silver on its own, without stones, glass, steel blades or other parts that are not silver.</p>
{tbl(["Weight of sterling silver", "Pure silver in it", "Melt value"], _wt_rows, f"Melt value of sterling silver by weight {_slabel}")}
<p>Silver is priced by the troy ounce of 31.1035 grams, not the ordinary ounce of 28.35 grams. A troy ounce of sterling silver holds 28.77 grams of pure silver, so it is worth 92.5% of the spot price per troy ounce. To change grams, troy ounces or tola, use the <a href="/tools/gold-unit-converter/">unit converter</a>; the conversion factors are the same for silver as for gold.</p>

<h2>How to work out the value of your own sterling silver</h2>
<ol class="steps-list">
<li>Check the mark: 925, a lion passant or a lion rampant on a UK piece, or "sterling".</li>
<li>Weigh the piece in grams on a scale that reads to at least one gram. Take off or subtract anything that is not silver.</li>
<li>Multiply the weight by 0.925 to get the grams of pure silver.</li>
<li>Divide today's silver spot price per troy ounce by 31.1035 to get the price of one gram of pure silver.</li>
<li>Multiply the two results. That is the melt value.</li>
</ol>
<p>For example, {_slabel}: 250 g × 0.925 = 231.25 g of pure silver; ${_soz:,.2f} ÷ 31.1035 = ${_spg:,.3f} a gram; 231.25 × ${_spg:,.3f} = <strong>${231.25 * _spg:,.2f}</strong>.</p>

<h2>Does a 925 stamp prove a piece is sterling silver?</h2>
<p>Not on its own. The Birmingham Assay Office notes that many items are stamped 925 without carrying a full UK hallmark. In the UK, hallmarking is a legal requirement for silver items weighing 7.78 grams or more, according to both the Birmingham Assay Office and the Hallmarking Guidance Notes of the UK assay offices (November 2022). A UK hallmark is struck by an assay office after it has tested the metal. Outside the UK, a 925 stamp is a maker's claim, so a buyer will test the metal before paying for it.</p>
<p>A gold coloured piece stamped 925 is gold plated sterling silver, valued as silver, not as gold. Our guide to <a href="/guides/gold-plated-vs-gold-filled-vs-vermeil/">plated, filled and vermeil</a> explains that layer.</p>

<h2>What will a buyer pay for sterling silver?</h2>
<p>Melt value is the most the silver content is worth to a refiner, so a scrap buyer offers less: the difference covers testing, refining and the buyer's margin, and it varies between buyers. Ask each buyer for their price per gram, which purity they assume and whether they deduct anything for non-silver parts, then compare that with your own melt value.</p>
<p>Some pieces are worth more than their metal: antique silver, pieces by known makers and complete sets. The Birmingham Assay Office offers valuations for insurance, probate, family division and private sale. A valuation like that, not the melt value, tells you what such a piece may fetch. For the same weight and purity logic applied to gold, see <a href="/guides/how-to-value-inherited-gold/">how to value inherited gold</a>, and for silver you owe zakat on, <a href="/guides/zakat-on-silver/">zakat on silver</a>.</p>
<p class="callout">Gold Tally International shows prices and the method for working out value. It does not predict silver prices or advise anyone to buy or sell.</p>''',
      faqs=[("How much is 925 silver worth per gram?", f"92.5% of the price of one gram of pure silver. {_slabel[0].upper() + _slabel[1:]} that was ${_ster_g:,.3f} a gram of sterling silver, before any buyer's deduction. The live silver price page gives today's figure in your currency."),
            ("How much is a troy ounce of sterling silver worth?", f"92.5% of the silver spot price per troy ounce, because a troy ounce of sterling holds 28.77 g of pure silver. {_slabel[0].upper() + _slabel[1:]} that was ${_soz * 0.925:,.2f}."),
            ("Does 925 mean real silver?", "925 means 92.5% silver, the sterling standard. A stamp alone can be applied by anyone; a full UK hallmark is struck by an assay office after testing. If a piece has no hallmark, have it tested before you rely on the stamp."),
            ("Is sterling silver worth anything if it is tarnished?", "Yes. The melt value depends on weight and purity, not on how the surface looks. Buyers test and weigh the metal whatever it looks like.")],
      tools=[("/tools/gold-unit-converter/", "Unit Converter"), ("/tools/zakat-on-gold-calculator/", "Zakat Calculator (gold or silver)")],
      keyfigs=[("Sterling silver", "925 = 92.5%"), ("Troy ounce", "31.1035 g"), ("UK hallmark needed from", "7.78 g")],
      date="2026-12-27",
      sources=[("Birmingham Assay Office: Silver assay and hallmarking (fineness marks, 925, 800, 958, 999, lion passant, 7.78 g, valuations)", "https://www.theassayoffice.co.uk/our-services/hallmarking/silver-assay-and-hallmarking/"),
               ("Hallmarking Act 1973, Schedule 2 Part I: approved hallmarks (silver 800, 925, 958.4, 999; lion passant and lion rampant)", "https://www.legislation.gov.uk/ukpga/1973/43/schedule/2/part/I/data.pdf"),
               ("Assay Offices of Great Britain: Hallmarking Guidance Notes, November 2022 (millesimal fineness, 7.78 g silver exemption)", "https://assets.publishing.service.gov.uk/media/63a333b9d3bf7f37654767e0/hallmarking-guidance-notes.pdf")])
