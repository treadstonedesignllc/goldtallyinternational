"""Shared form controls and tool markup."""

KARATS = [(24, "999"), (22, "916"), (21, "875"), (18, "750"), (14, "585"), (10, "417"), (9, "375")]


def seg(name, options, default, label):
    items = "".join(
        f'<label><input type="radio" name="{name}" value="{v}"{" checked" if str(v) == str(default) else ""}><span>{t}</span></label>'
        for v, t in options)
    return f'<div class="seg" role="radiogroup" aria-label="{label}">{items}</div>'


def karat_seg(default=22, ks=(24, 22, 21, 18, 14, 10, 9), name="karat"):
    return seg(name, [(k, f"{k}K") for k in ks], default, "Karat")


def cur_select(id_, name="cur"):
    return f'<select id="{id_}" name="{name}" data-cur-select aria-label="Currency"><option>USD</option></select>'


def unit_select(name, units, default, label="Unit"):
    names = {"g": "grams", "tola": "tola", "vori": "vori (bhori)", "ozt": "troy oz", "dwt": "pennyweight", "kg": "kilograms"}
    o = "".join(f'<option value="{u}"{" selected" if u == default else ""}>{names[u]}</option>' for u in units)
    return f'<select name="{name}" aria-label="{label}">{o}</select>'


# Calculator stamp: the short dated reference line (source and time) instead of "Loading prices", which crawlers
# without scripts read as a broken tool (A34, 13 Dec). Short form, as on the home strip, so the live stamp does not move the layout.
from registry import ref_stamp as _ref_stamp
STAMP = f'<div class="stamp" data-stamp>{_ref_stamp(note=False)}</div>'


# Default results printed in the HTML (A34, 21 Dec, rendering audit, third pass). The value calculator (tools page and
# the 7 karat pages) and the unit converter showed "…" and empty rows until scripts ran, so crawlers and answer engines
# that do not run scripts read a tool with no answer. These print the result of the default inputs (USD, the dated
# reference price named in the stamp below) with the same formulas and formatting as app.js, which replaces them.
from registry import REF as _REF, OZT_G as _OZT, PURITY as _PUR


def _trim(v, dp=4):
    """Intl.NumberFormat("en-US", {maximumFractionDigits: dp}), as trim() in app.js."""
    t = f"{round(v, dp):,.{dp}f}"
    return t.rstrip("0").rstrip(".") if "." in t else t


def _usd(v):
    return f"${v:,.2f}"


def _value_defaults(k, w=10, pct=80):
    if not _REF:
        return None
    p, spot = _PUR[k], _REF["oz"] / _OZT
    pure = w * p
    shown = f"{p * 100:.{2 if p == 0.9167 else 1}f}"
    shown = shown[:-2] if shown.endswith(".0") else shown
    return {"value": _usd(pure * spot), "grams": f"{_trim(w, 3)} g", "pure": f"{_trim(pure, 3)} g", "perg": _usd(spot * p),
            "offer": _usd(pure * spot * pct / 100),
            "formula": (f"{_trim(w, 4)} g × {shown}% purity = {_trim(pure, 4)} g pure gold<br>"
                        f"{_trim(pure, 4)} g × {_usd(spot)} per gram (24K) = <b>{_usd(pure * spot)}</b>")}


def formula(title="Formula, with your numbers", body=""):
    return f'<div class="formula"><div class="formula-h">{title}</div><div data-o="formula">{body}</div></div>'


def value_tool(pfx="v", heading=True, k=14, nxt=False):
    h = '<h2>Gold value calculator</h2><p class="muted small">What your gold is worth as metal, today.</p>' if heading else ""
    d = _value_defaults(k) or {}
    nx = ('<p class="tool-next">To follow this value: add the piece to <a href="/my-gold/">My Gold Vault</a> to see what it is worth each day, '
          'or set a free <a href="/alerts/">price alert</a> to get an email when 24K gold reaches a price per gram you choose.</p>') if nxt else ""
    return f'''<form class="tool" data-tool="value" novalidate aria-label="Gold value calculator">
<div class="tool-in">{h}
<div class="fgrid">
<div class="field full"><label for="{pfx}-w">Weight</label><div class="combo"><input id="{pfx}-w" name="weight" type="number" inputmode="decimal" min="0" step="any" value="10">{unit_select("unit", ["g", "tola", "ozt", "dwt", "kg"], "g")}</div></div>
<div class="field full"><span class="lbl">Karat</span>{karat_seg(k)}</div>
<div class="field"><label for="{pfx}-c">Currency</label>{cur_select(pfx + "-c")}</div>
<div class="field"><label for="{pfx}-o">A buyer's offer, as % of melt</label><input id="{pfx}-o" name="offer" type="range" min="50" max="100" step="1" value="80"><small>Set this to the percentage a buyer quotes you. <b data-o="offerpct">80%</b> is an example.</small></div>
</div></div>
<div class="tool-out" aria-live="polite">
<div><div class="lbl">Melt value</div><div class="big" data-o="value">{d.get("value", "…")}</div></div>
<dl class="kv"><dt>Total weight</dt><dd data-o="grams">{d.get("grams", "")}</dd><dt>Pure gold content</dt><dd data-o="pure">{d.get("pure", "")}</dd><dt>Price per gram at this karat</dt><dd data-o="perg">{d.get("perg", "")}</dd>
<dt class="tot">At <span data-o="offerpct">80%</span> of melt, you would receive</dt><dd class="tot" data-o="offer">{d.get("offer", "")}</dd></dl>
<div class="note">Buyers pay less than melt value. Refiners, dealers and pawnbrokers deduct their refining cost and margin, so always ask what percentage of melt a buyer pays before you sell.</div>
{nx}
{formula(body=d.get("formula", ""))}
{STAMP}
</div></form>'''


def convert_tool():
    rows = [("g", "Grams"), ("ozt", "Troy ounces"), ("tola", "Tola (11.6638 g)"), ("vori", "Vori or bhori (11.664 g)"), ("pavan", "Pavan, sovereign or pawn (8 g)"), ("dwt", "Pennyweight"), ("kg", "Kilograms"),
            ("taelhk", "Tael, Hong Kong (37.429 g)"), ("macehk", "Mace, Hong Kong gold (3.7429 g)"), ("taelcn", "Tael, mainland China (50 g)"), ("tahil", "Tahil, Singapore (37.7994 g)"), ("avoz", "Ounce, avoirdupois (not used for gold)")]
    opts = "".join(f'<option value="{u}"{" selected" if u == "tola" else ""}>{t}</option>' for u, t in rows)
    g_of = {"g": 1, "ozt": _OZT, "tola": 11.6638, "vori": 11.664, "pavan": 8, "dwt": 1.55517384, "kg": 1000,
            "taelhk": 37.429, "macehk": 3.7429, "taelcn": 50, "tahil": 37.7994, "avoz": 28.349523125}  # GT.UNITS in calc.js
    g = g_of["tola"]  # default input: 1 tola
    FROM_CLS = ' class="is-from"'
    cv = {u: _trim(g / g_of[u], 6 if u == "kg" else 4) for u, _ in rows}
    trs = "".join(f'<tr data-unitrow="{u}"{FROM_CLS if u == "tola" else ""}><th scope="row">{t}</th><td data-o="u-{u}">{cv[u]}</td></tr>' for u, t in rows)
    worth = _usd(g * _REF["oz"] / _OZT) if _REF else ""
    return f'''<form class="tool" data-tool="convert" novalidate aria-label="Gold unit converter">
<div class="tool-in"><div class="fgrid">
<div class="field"><label for="c-a">Amount</label><input id="c-a" name="amount" type="number" inputmode="decimal" min="0" step="any" value="1"></div>
<div class="field"><label for="c-f">From</label><select id="c-f" name="from">{opts}</select></div>
<div class="field full"><span class="lbl">Show its value at</span>{karat_seg(24, (24, 22, 21, 18, 14))}</div>
<div class="field full"><label for="c-c">Currency</label>{cur_select("c-c")}</div>
</div>
<div class="tbl-wrap mt2"><table class="tbl conv"><caption class="sr">Converted amounts</caption><thead><tr><th scope="col">Unit</th><th scope="col">Amount</th></tr></thead><tbody>{trs}</tbody></table></div>
</div>
<div class="tool-out" aria-live="polite">
<div><div class="lbl">In grams</div><div class="big" data-o="u-g">{cv["g"]}</div></div>
<dl class="kv"><dt>Troy ounces</dt><dd data-o="u-ozt">{cv["ozt"]}</dd><dt>Tola</dt><dd data-o="u-tola">{cv["tola"]}</dd><dt>Pennyweight</dt><dd data-o="u-dwt">{cv["dwt"]}</dd>
<dt class="tot">Worth at <span data-o="worthk">24K</span></dt><dd class="tot" data-o="worth">{worth}</dd></dl>
{formula(body="1 tola × 11.6638 g = 11.6638 g")}
<div class="note">A troy ounce (31.1035 g) is heavier than the everyday ounce (28.3495 g). Gold is always priced in troy ounces.</div>
<p class="tool-next">Weighed gold you own? Add it to <a href="/my-gold/">My Gold Vault</a> to see what it is worth each day, or set a free <a href="/alerts/">price alert</a> to get an email when 24K gold reaches a price per gram you choose.</p>
{STAMP}
</div></form>'''


def jewel_tool():
    tax = [("0", "No tax"), ("5", "UAE VAT 5%"), ("3", "India GST 3%"), ("15", "Saudi VAT 15%"), ("20", "UK VAT 20%"), ("10", "Australia GST 10%"), ("5c", "Canada GST 5%")]
    topts = "".join(f'<option value="{v.rstrip("c")}">{t}</option>' for v, t in tax)
    return f'''<form class="tool" data-tool="jewel" novalidate aria-label="Jewellery price calculator">
<div class="tool-in"><div class="fgrid">
<div class="field full"><label for="j-w">Weight of the piece</label><div class="combo"><input id="j-w" name="weight" type="number" inputmode="decimal" min="0" step="any" value="10">{unit_select("unit", ["g", "tola"], "g")}</div></div>
<div class="field full"><span class="lbl">Karat</span>{karat_seg(22, (24, 22, 21, 18, 14))}</div>
<div class="field"><label for="j-c">Currency</label>{cur_select("j-c")}</div>
<div class="field"><span class="lbl">Gold rate</span>{seg("rateMode", [("spot", "Spot-based"), ("custom", "My jeweller's")], "spot", "Gold rate source")}</div>
<div class="field full"><label for="j-r">Rate per gram for this karat</label><input id="j-r" name="rate" type="number" inputmode="decimal" min="0" step="any"><small>Switch to "My jeweller's" to type the rate on the shop's board.</small></div>
<div class="field"><span class="lbl">Making charge</span>{seg("makingType", [("pct", "% of gold"), ("perg", "Per gram")], "pct", "Making charge type")}</div>
<div class="field"><label for="j-m">Making charge (<span data-o="makingunit">%</span>)</label><input id="j-m" name="making" type="number" inputmode="decimal" min="0" step="any" value="10"></div>
<div class="field"><label for="j-o">Stones and other charges</label><input id="j-o" name="other" type="number" inputmode="decimal" min="0" step="any" value="0"></div>
<div class="field"><label for="j-tp">Tax preset</label><select id="j-tp" name="taxPreset" data-taxpreset>{topts}</select></div>
<div class="field full"><label for="j-t">Tax rate (%)</label><input id="j-t" name="tax" type="number" inputmode="decimal" min="0" step="any" value="0"><small>Pick a preset or type your local rate. Rates change, so confirm with the shop.</small></div>
</div></div>
<div class="tool-out" aria-live="polite">
<div><div class="lbl">Total bill</div><div class="big" data-o="total">…</div></div>
<dl class="kv"><dt>Gold value (<span data-o="ratelabel"></span>)</dt><dd data-o="gold"></dd><dt>Making charge</dt><dd data-o="making"></dd><dt>Stones and other</dt><dd data-o="other"></dd><dt>Tax at <span data-o="taxpct"></span></dt><dd data-o="tax"></dd>
<dt class="tot">Effective price per gram</dt><dd class="tot" data-o="perg"></dd><dt>Above the gold value by</dt><dd data-o="over"></dd></dl>
<p class="tool-next">Comparing shops over a few days? Set a free <a href="/alerts/">price alert</a> to get an email when 24K gold reaches a price per gram you choose. Once the piece is yours, add it to <a href="/my-gold/">My Gold Vault</a> to see what its gold is worth each day.</p>
{formula()}
{STAMP}
</div></form>'''


def zakat_tool():
    rows = "".join(f'<div class="field"><label for="z-{k}">{k}K gold</label><input id="z-{k}" name="g{k}" type="number" inputmode="decimal" min="0" step="any" value="{100 if k == 22 else ""}" placeholder="0"></div>' for k in (24, 22, 21, 18, 14))
    return f'''<form class="tool" data-tool="zakat" novalidate aria-label="Zakat on gold calculator">
<div class="tool-in"><div class="fgrid">
<div class="field"><label for="z-u">Weights entered in</label>{unit_select("unit", ["g", "tola", "vori"], "g", "Weight unit")}</div>
<div class="field"><label for="z-c">Currency</label>{cur_select("z-c")}</div>
{rows}
<div class="field full"><label for="z-x">Cash and other zakatable assets (optional)</label><input id="z-x" name="other" type="number" inputmode="decimal" min="0" step="any" placeholder="0"><small>Savings, cash and business stock, if you assess them together with your gold.</small></div>
<div class="field full"><label for="z-d">Debts due now (optional)</label><input id="z-d" name="debts" type="number" inputmode="decimal" min="0" step="any" placeholder="0"><small>Subtracted before the nisab check. Schools differ on deducting debts, so please confirm with a scholar you trust.</small></div>
<div class="field full"><span class="lbl">Nisab threshold</span>{seg("basis", [("gold", "Gold, 85 g"), ("silver", "Silver, 595 g")], "gold", "Nisab basis")}<small>Many scholars use the silver nisab when gold is combined with cash and other assets. Follow the view of the scholar you trust.</small></div>
</div></div>
<div class="tool-out" aria-live="polite">
<div><div class="lbl">Zakat due on this wealth</div><div class="big gold" data-o="zakat">…</div><p class="mb0" data-o="status"></p></div>
<dl class="kv"><dt>Total zakatable wealth</dt><dd data-o="total"></dd><dt>Nisab today</dt><dd data-o="nisab"></dd><dt>Or give in gold</dt><dd data-o="zgold"></dd></dl>
<div class="formula"><div class="formula-h">Working</div><ol class="zsteps" data-o="steps"></ol></div>
<div class="note">This calculator applies the 2.5% rate to wealth held for a full lunar year. Schools of thought differ on jewellery worn regularly. Please confirm the ruling for your situation with a trusted scholar.</div>
{STAMP}
</div></form>'''


def karat_tool(rows=""):
    marks = "".join(f'<option value="{m}">{m} ({k}K)</option>' for k, m in KARATS)
    return f'''<form class="tool" data-tool="karat" novalidate aria-label="Karat and purity converter">
<div class="tool-in"><div class="fgrid">
<div class="field"><label for="k-k">Karat</label><input id="k-k" name="k" type="number" inputmode="decimal" min="0" max="24" step="any" value="18"></div>
<div class="field"><label for="k-p">Purity (%)</label><input id="k-p" name="pct" type="number" inputmode="decimal" min="0" max="100" step="any" value="75"></div>
<div class="field"><label for="k-m">Hallmark</label><select id="k-m" name="mark"><option value="">Not a standard mark</option>{marks}</select></div>
<div class="field"><label for="k-c">Currency</label>{cur_select("k-c")}</div>
</div>
<div class="tbl-wrap mt2"><table class="tbl"><caption class="sr">Standard gold grades</caption><thead><tr><th scope="col">Karat</th><th scope="col">Hallmark</th><th scope="col">Purity</th><th scope="col">Per gram</th></tr></thead><tbody data-o="table">{rows}</tbody></table></div>
</div>
<div class="tool-out" aria-live="polite">
<div><div class="lbl">Purity</div><div class="big" data-o="purity">…</div><p class="mb0 muted" data-o="parts"></p></div>
<dl class="kv"><dt>Value per gram</dt><dd data-o="perg"></dd><dt>Per 10 grams</dt><dd data-o="per10"></dd><dt>Per tola</dt><dd data-o="pertola"></dd><dt>Per troy ounce</dt><dd data-o="peroz"></dd></dl>
{formula()}
<p class="tool-next">Know the karat of your piece now? Add it to <a href="/my-gold/">My Gold Vault</a> with its weight to see what it is worth each day, or set a free <a href="/alerts/">price alert</a> to get an email when 24K gold reaches a price per gram you choose.</p>
{STAMP}
</div></form>'''


def compare_tool():
    countries = [("IN", "India"), ("PK", "Pakistan"), ("BD", "Bangladesh"), ("LK", "Sri Lanka"), ("NP", "Nepal"), ("GB", "United Kingdom"),
                 ("US", "United States"), ("CA", "Canada"), ("AU", "Australia"), ("SA", "Saudi Arabia"), ("EG", "Egypt"), ("PH", "Philippines")]
    copts = "".join(f'<option value="{c}">{n}</option>' for c, n in countries)
    return f'''<form class="tool" data-tool="compare" novalidate aria-label="Dubai versus home gold price comparison">
<div class="tool-in"><div class="fgrid">
<div class="field"><label for="d-h">Your home country</label><select id="d-h" name="country">{copts}</select></div>
<div class="field"><label for="d-g">Weight in grams</label><input id="d-g" name="grams" type="number" inputmode="decimal" min="0" step="any" value="20"></div>
<div class="field full"><span class="lbl">Karat</span>{karat_seg(22, (24, 22, 21, 18))}</div>
<div class="field"><label for="d-m">Dubai making charge (%)</label><input id="d-m" name="dMaking" type="number" inputmode="decimal" min="0" step="any" value="8"><small>Ask the shop. Example value.</small></div>
<div class="field"><span class="lbl">Dubai VAT</span><label class="check"><input type="checkbox" name="dVatOn" checked> Include 5% UAE VAT on jewellery</label><small>Visitors may reclaim part of it through the tourist refund scheme.</small></div>
<div class="field full"><span class="lbl">Home price</span>{seg("homeMode", [("est", "Estimate from spot"), ("quote", "I have a local quote")], "est", "Home price method")}</div>
<div class="field q-only"><label for="d-q">Local quoted rate per gram (<span data-o="cur"></span>)</label><input id="d-q" name="homeQuote" type="number" inputmode="decimal" min="0" step="any"></div>
<div class="field e-only"><label for="d-du">Import duty (%)</label><input id="d-du" name="hDuty" type="number" inputmode="decimal" min="0" step="any" value="6"></div>
<div class="field e-only"><label for="d-pr">Dealer premium (%)</label><input id="d-pr" name="hPremium" type="number" inputmode="decimal" min="0" step="any" value="0"></div>
<div class="field"><label for="d-hm">Home making charge (%)</label><input id="d-hm" name="hMaking" type="number" inputmode="decimal" min="0" step="any" value="8"></div>
<div class="field"><label for="d-t">Home tax (%)</label><input id="d-t" name="hTax" type="number" inputmode="decimal" min="0" step="any" value="3"></div>
<div class="field full"><div class="note note-light" data-o="note"></div></div>
</div></div>
<div class="tool-out" aria-live="polite">
<div><div class="lbl">Verdict for <span data-o="country"></span>, in <span data-o="cur"></span></div><div class="serif" style="font-size:clamp(22px,2.4vw,28px);color:#fff;line-height:1.2" data-o="verdict">…</div></div>
<div><div class="formula-h">1. Spot-based figures (same metal, same market)</div>
<dl class="kv"><dt>Dubai, per gram at this karat</dt><dd data-o="spotAED"></dd><dt>Home, per gram at this karat</dt><dd data-o="spotHome"></dd><dt>Metal value in Dubai</dt><dd data-o="metalD"></dd><dt>Metal value at home</dt><dd data-o="metalH"></dd></dl></div>
<div><div class="formula-h">2. Estimated retail bill</div>
<dl class="kv"><dt>Dubai making charge</dt><dd data-o="dMakingV"></dd><dt>Dubai VAT</dt><dd data-o="dVatV"></dd><dt class="tot">Dubai total</dt><dd class="tot" data-o="dTotal"></dd>
<dt>Home gold before costs</dt><dd data-o="hBase"></dd><dt>Duty and dealer premium</dt><dd data-o="hDutyV"></dd><dt>Home making charge</dt><dd data-o="hMakingV"></dd><dt>Home tax</dt><dd data-o="hTaxV"></dd><dt class="tot">Home total</dt><dd class="tot" data-o="hTotal"></dd></dl></div>
{formula()}
<div class="note">Not included: customs allowances or duty when you carry gold home, card fees and currency exchange spreads. Check your customs authority's rules before you travel.</div>
{STAMP}
</div></form>'''


def save_tool():
    return f'''<form class="tool" data-tool="save" novalidate aria-label="Gold savings planner">
<div class="tool-in"><div class="fgrid">
<div class="field full"><label for="s-t">Gold you want to own</label><div class="combo"><input id="s-t" name="target" type="number" inputmode="decimal" min="0" step="any" value="100">{unit_select("unit", ["g", "tola", "ozt"], "g")}</div></div>
<div class="field full"><span class="lbl">Karat</span>{karat_seg(24, (24, 22, 21, 18))}</div>
<div class="field"><label for="s-o">Gold you already own (same unit)</label><input id="s-o" name="owned" type="number" inputmode="decimal" min="0" step="any" value="0"></div>
<div class="field"><label for="s-b">Own it by</label><input id="s-b" name="by" type="month"></div>
<div class="field full"><label for="s-c">Currency</label>{cur_select("s-c")}</div>
</div></div>
<div class="tool-out" aria-live="polite">
<div><div class="lbl">Save each month</div><div class="big gold" data-o="monthly">…</div></div>
<dl class="kv"><dt>Gold still needed</dt><dd data-o="gap"></dd><dt>Cost at today's price</dt><dd data-o="cost"></dd><dt>Months to save</dt><dd data-o="months"></dd></dl>
<div><div class="formula-h">What if the price is different when you buy</div>
<div class="tbl-wrap"><table class="tbl"><caption class="sr">Monthly amount at different prices</caption><thead><tr><th scope="col">Price when you buy</th><th scope="col">Monthly saving</th></tr></thead><tbody data-o="scen"></tbody></table></div></div>
<div class="note">These are what-if figures, not forecasts. Gold Tally International never predicts prices. Recalculate as you go, and buy only from dealers you trust.</div>
<p class="tool-next">To follow your plan: add the gold you already own to <a href="/my-gold/">My Gold Vault</a> to see its value each day, and set a free <a href="/alerts/">price alert</a> to get an email when gold reaches a price you choose.</p>
{formula()}
{STAMP}
</div></form>'''


def board(full=False, fixed=None):
    from registry import REF, ref_stamp, ref_karat_g, ref_has, money_ref, OZT_G, TOLA_G, CURRENCIES
    attrs = f' data-board="{"full" if full else "compact"}"' + (f' data-fixed-cur="{fixed}"' if fixed else "")
    head = ("<tr><th scope=col>Karat</th><th scope=col>Per gram</th><th scope=col>Per 10 g</th><th scope=col>Per tola</th><th scope=col>Per troy oz</th><th scope=col>Per kilo</th></tr>"
            if full else "<tr><th scope=col>Karat</th><th scope=col>Per gram</th><th scope=col>Per tola</th></tr>")
    # The reference price (registry.REF) goes into the HTML for US dollar boards, and for other currencies
    # only when a dated fx-ref.json exists; otherwise "…" until the live feed converts it.
    pre = ref_has(fixed)
    usd = lambda v, dp=2: money_ref(v, fixed, dp)  # noqa: E731

    def cells(k):
        if not pre:
            return "<td>…</td>" * (5 if full else 2)
        g = ref_karat_g(k)
        v = [usd(g), usd(g * 10), usd(g * TOLA_G), usd(g * OZT_G), usd(g * 1000, 0)] if full else [usd(g), usd(g * TOLA_G)]
        return "".join(f"<td>{x}</td>" for x in v)
    rows = "".join(f"<tr><th scope=row>{k}K <small>{m}</small></th>" + cells(k) + "</tr>" for k, m in KARATS)
    curname, oz, g, tola, kg = next((n for c, n, _ in CURRENCIES if c == fixed), ""), "…", "", "", ""
    if pre:
        o = REF["oz"]
        curname = curname or "US dollar"
        oz, g, tola, kg = usd(o), usd(o / OZT_G), usd(o / OZT_G * TOLA_G), usd(o / OZT_G * 1000, 0)
    return f'''<section class="board"{attrs} aria-label="Gold price board">
<div class="board-art">{{BOARD_ART}}</div>
<div class="board-top"><div class="board-lbl">Gold spot price, <span data-o="curname">{curname}</span> per troy ounce</div>
<div class="board-oz" data-o="oz">{oz}</div><div data-o="change"></div></div>
<div class="board-units"><div><span>Per gram</span><b data-o="g">{g}</b></div><div><span>Per tola</span><b data-o="tola">{tola}</b></div><div><span>Per kilo</span><b data-o="kg">{kg}</b></div></div>
<div class="{"tbl-scroll" if full else ""}" style="overflow-x:auto"><table><caption class="sr">Gold price by karat</caption><thead>{head}</thead><tbody data-o="rows">{rows}</tbody></table></div>
<div class="board-foot dark"><div class="stamp" data-stamp>{ref_stamp()}</div></div>
</section>'''


# Recent days table under the history chart (A29, task 202612091039). Unit per currency page: per 10 g in India, per vori in Bangladesh.
RECENT_UNITS = {"INR": ("per 10 g", 10), "BDT": ("per vori (11.664 g)", 11.664)}
RECENT_KARATS = (24, 22, 21, 18)


def recent_table(fixed=None):
    """Last 10 daily closes and the 30-day high and low, per gram (or local unit) for 24K, 22K, 21K and 18K.
    Printed in the HTML from src/static/data/gold-closes.json when it is fresh; app.js refreshes it from the live history."""
    from registry import CLOSES, _ref_fx, CURRENCIES, OZT_G, PURITY
    cur = fixed or "USD"
    uname, umul = RECENT_UNITS.get(cur, ("per gram", 1))
    curname = next((n for c, n, _ in CURRENCIES if c == cur), cur)
    fx = _ref_fx() if cur != "USD" else {"rates": {"USD": 1.0}, "updated": None}
    rate = (fx or {}).get("rates", {}).get(cur) if fx else None
    head = "<tr><th scope=col>Date</th>" + "".join(f"<th scope=col>{k}K</th>" for k in RECENT_KARATS) + "</tr>"
    dp = 0 if umul > 1 else 2
    def fmt(v):  # numbers only; the heading names the currency. Lakh grouping where the live script uses it.
        t = f"{v:,.{dp}f}"
        if cur in ("INR", "PKR", "BDT", "NPR"):
            i, _, f = f"{v:.{dp}f}".partition(".")
            h, tail = i[:-3], i[-3:]
            g = []
            while len(h) > 2:
                g.insert(0, h[-2:]); h = h[:-2]
            t = ",".join(([h] if h else []) + g + [tail]) + (f".{f}" if f else "")
        return t
    rows, foot, note = "", "", ""
    if CLOSES and rate:
        pts = CLOSES["points"]
        val = lambda c, k: c * rate / OZT_G * PURITY[k] * umul  # noqa: E731
        if val(pts[-1][1], 24) >= 1000:
            dp = 0
        day = lambda d: f'<span class="wd">{d.strftime("%a")} </span>{d.day} {d.strftime("%b")}<span class="yr"> {d.year}</span>'  # noqa: E731
        full = lambda d: f'{d.strftime("%a")} {d.day} {d.strftime("%b %Y")}'  # noqa: E731
        for d, c in reversed(pts[-10:]):
            rows += f"<tr><th scope=row>{day(d)}</th>" + "".join(f"<td>{fmt(val(c, k))}</td>" for k in RECENT_KARATS) + "</tr>"
        last = pts[-1][0]
        win = [p for p in pts if (last - p[0]).days < 30]
        hi, lo = max(win, key=lambda p: p[1]), min(win, key=lambda p: p[1])
        foot = (f"<tr><th scope=row>30-day high <small>{day(hi[0])}</small></th>" + "".join(f"<td>{fmt(val(hi[1], k))}</td>" for k in RECENT_KARATS) + "</tr>"
                f"<tr><th scope=row>30-day low <small>{day(lo[0])}</small></th>" + "".join(f"<td>{fmt(val(lo[1], k))}</td>" for k in RECENT_KARATS) + "</tr>")
        conv = ("" if cur == "USD" else
                f', converted at the {fx["updated"].strftime("%d %B %Y").lstrip("0")} rate from <a href="https://www.exchangerate-api.com" rel="noopener">ExchangeRate-API</a>, so the table shows how gold moved, not the {curname}')
        note = (f'Daily closing spot prices in US dollars from <a href="https://xaus.com" rel="noopener">xaus.com</a>, to {full(last)}{conv}. '
                "Spot-based gold value, before tax, dealer premium and making charges.")
    else:
        rows = '<tr><td colspan="5">The table fills in with the daily closes when the price history loads.</td></tr>'
    return f'''<div class="recent" data-recent data-recent-mul="{umul}">
<p class="recent-h" aria-hidden="true">Gold price, last 10 daily closes, <span data-o="recentunit">{uname}, {curname} ({cur})</span></p>
<div class="tbl-wrap"><table class="tbl"><caption class="sr">Gold price, last 10 daily closes, <span data-o="recentunit">{uname}, {curname} ({cur})</span></caption>
<thead>{head}</thead><tbody data-o="recentrows">{rows}</tbody><tfoot data-o="recentfoot">{foot}</tfoot></table></div>
<p class="muted small mb0" data-o="recentnote">{note}</p></div>'''


def chart(fixed=None):
    attr = f' data-fixed-cur="{fixed}"' if fixed else ""
    return f'''<div class="card chart-card" data-view="graph">
<div class="chart-bar"><div><h3>Price history</h3><p class="muted small mb0"><span data-o="rangechg"></span>. <span data-o="chartnote"></span></p></div>
<div style="display:flex;gap:8px;flex-wrap:wrap"><div class="pills" role="group" aria-label="View"><button type="button" data-view="graph" aria-pressed="true">Graph</button><button type="button" data-view="table" aria-pressed="false">Table</button></div>
<div class="pills" data-graphctl role="group" aria-label="Range"><button type="button" data-range="30" aria-pressed="false">1M</button><button type="button" data-range="90" aria-pressed="true">3M</button><button type="button" data-range="182" aria-pressed="false">6M</button><button type="button" data-range="365" aria-pressed="false">1Y</button><button type="button" data-range="1826" aria-pressed="false">5Y</button></div>
<div class="pills" data-graphctl role="group" aria-label="Unit"><button type="button" data-unit="oz" aria-pressed="true">oz</button><button type="button" data-unit="g" aria-pressed="false">g</button></div></div></div>
<div class="fig" data-chart{attr}><svg role="img" aria-label="Gold price history chart"></svg><div class="chart-tip" hidden></div></div>
{recent_table(fixed)}
<p class="muted small mb0">This chart covers up to five years. Key prices since 1971, each with its source, are in our <a href="/guides/gold-price-history-explained/">gold price history</a>.</p>
<p class="small mb0 chart-next">To get an email when 24K gold reaches a price per gram you choose, set a free <a href="/alerts/">price alert</a>. To see what the gold you own is worth each day, add it to <a href="/my-gold/">My Gold Vault</a>.</p>
</div>'''


def alert_form(cur_id="al-c"):
    return f'''<form class="alert-form" name="price-alerts" method="POST" data-netlify="true" netlify-honeypot="company" action="{{THANKS}}" data-success="You're set. Check your inbox to confirm the alert.">
<input type="hidden" name="form-name" value="price-alerts"><p class="hp" aria-hidden="true"><label>Company <input name="company" tabindex="-1" autocomplete="off"></label></p>
<div class="fgrid">
<div class="field"><label for="{cur_id}-e">Email</label><input id="{cur_id}-e" name="email" type="email" required autocomplete="email" placeholder="you@example.com"></div>
<div class="field"><label for="{cur_id}">Currency</label>{cur_select(cur_id, "currency")}</div>
<div class="field"><label for="{cur_id}-p">24K target per gram</label><input id="{cur_id}-p" name="target" type="number" inputmode="decimal" min="0" step="any" required placeholder="Target price" aria-describedby="{cur_id}-h"><small id="{cur_id}-h" data-alert-now>We email you once when 24K gold reaches this price.</small></div>
<div class="field full"><label class="check"><input type="checkbox" name="weekly" value="yes"> Also send the weekly gold summary: prices, charts and new guides. No predictions, no spam.</label></div>
<div class="field full"><button class="btn" type="submit">Set my alert</button><small>Unsubscribe in one click. We never share your email. See our <a href="/privacy/">privacy policy</a>.</small><p class="form-msg" role="status" hidden></p><p class="form-next" hidden>While you wait for the confirmation email: add the gold you own to <a href="/my-gold/">My Gold Vault</a> to see what it is worth each day, or read the <a href="/gold-market-signal/">Gold Market Signal</a> for what is moving gold this week.</p></div>
</div></form>'''


def ondate_tool():
    """Gold price on a date (A29, task 202612091039). Filled by TOOLS.ondate in app.js from the live daily history only;
    the example series never fills it."""
    return f'''<form class="tool" data-tool="ondate" novalidate aria-label="Gold price on a date">
<div class="tool-in"><div class="fgrid">
<div class="field"><label for="d-d">Date</label><input id="d-d" name="date" type="date"></div>
<div class="field"><label for="d-c">Currency</label>{cur_select("d-c")}</div>
<div class="field full"><span class="lbl">Karat</span>{karat_seg(24, (24, 22, 21, 18, 14))}</div>
<div class="field full" data-o="fxfield"><label for="d-r">US dollar rate on that date (optional)</label><input id="d-r" name="rate" type="number" inputmode="decimal" min="0" step="any" placeholder="Units of your currency for 1 US dollar"><p class="small muted mb0" data-o="fxhelp">Your central bank publishes a rate for each day. We never convert a past price at today's rate.</p></div>
</div></div>
<div class="tool-out" aria-live="polite">
<div><div class="lbl" data-o="when">Gold price on the date</div><div class="big gold" data-o="pergram">…</div><div class="lbl" data-o="pergramlbl">per gram</div></div>
<dl class="kv"><dt>Per troy ounce</dt><dd data-o="oz"></dd><dt>Per 10 g</dt><dd data-o="g10"></dd><dt>Per tola (11.6638 g)</dt><dd data-o="tola"></dd></dl>
<div><div class="lbl">Change to the latest close</div><div data-o="chg" style="font-weight:600;color:#fff"></div></div>
<div class="note" data-o="note">The daily price history is loading.</div>
<p class="tool-next">Bought gold around that date? Add it to <a href="/my-gold/">My Gold Vault</a> with the year and price you paid to see what it is worth each day, or set a free <a href="/alerts/">price alert</a> to get an email when 24K gold reaches a price per gram you choose.</p>
<div><div class="formula-h">Closes around that date, 24K, US dollars</div>
<div class="tbl-wrap"><table class="tbl"><caption class="sr">Daily closes around the chosen date</caption><thead><tr><th scope="col">Date</th><th scope="col">Per troy ounce</th><th scope="col">Per gram</th></tr></thead><tbody data-o="around"></tbody></table></div></div>
{formula()}
<p class="lbl mb0" data-o="src">Daily closing spot prices from <a href="https://xaus.com" rel="noopener">xaus.com</a>, in US dollars per troy ounce.</p>
</div></form>'''


# Scrap gold calculator (A54, 31 Dec 2026, tier 1 queue row 4): a mixed lot of karats in grams, pennyweight or
# troy ounces, valued together, with the lot shown in US, British, Canadian and Australian money side by side.
SCRAP_ROWS = ((5, "dwt", 14), (3, "dwt", 10), ("", "dwt", 18), ("", "g", 9), ("", "g", 22))
SCRAP_CURS = ("USD", "GBP", "CAD", "AUD")
SCRAP_KS = (24, 22, 18, 14, 10, 9)


def _scrap_defaults():
    from registry import ref_has, money_ref
    if not _REF:
        return None
    spot = _REF["oz"] / _OZT
    grams = sum(float(w) * {"g": 1, "dwt": 1.55517384, "ozt": _OZT}[u] for w, u, k in SCRAP_ROWS if w != "")
    pure = sum(float(w) * {"g": 1, "dwt": 1.55517384, "ozt": _OZT}[u] * _PUR[k] for w, u, k in SCRAP_ROWS if w != "")
    v = pure * spot
    return {"value": _usd(v), "grams": f"{_trim(grams, 3)} g ({_trim(grams / 1.55517384, 2)} dwt)", "pure": f"{_trim(pure, 3)} g",
            "offer": _usd(v * 0.8), "cur": {c: (money_ref(v, c) if ref_has(c) else "") for c in SCRAP_CURS},
            "kt": {k: (_usd(spot * _PUR[k]), _usd(spot * _PUR[k] * 1.55517384)) for k in SCRAP_KS}}


def scrap_tool():
    d = _scrap_defaults() or {"cur": {}, "kt": {}}
    units = (("dwt", "dwt"), ("g", "g"), ("ozt", "oz t"))
    rows = ""
    for i, (w, u, k) in enumerate(SCRAP_ROWS, 1):
        uo = "".join(f'<option value="{v}"{" selected" if v == u else ""}>{t}</option>' for v, t in units)
        ko = "".join(f'<option value="{x}"{" selected" if x == k else ""}>{x}K</option>' for x in SCRAP_KS)
        rows += (f'<div class="lot-row" data-lot="{i}"><span class="lot-n" aria-hidden="true">{i}</span>'
                 f'<input name="w{i}" type="number" inputmode="decimal" min="0" step="any" value="{w}" placeholder="0" aria-label="Piece {i} weight">'
                 f'<select name="u{i}" aria-label="Piece {i} unit">{uo}</select><select name="k{i}" aria-label="Piece {i} karat">{ko}</select></div>')
    curs = "".join(f'<dt>{c}</dt><dd data-o="lot-{c}">{d["cur"].get(c, "")}</dd>' for c in SCRAP_CURS)
    kt = "".join(f'<tr><th scope="row">{k}K</th><td data-o="kg-{k}">{d["kt"].get(k, ("", ""))[0]}</td><td data-o="kd-{k}">{d["kt"].get(k, ("", ""))[1]}</td></tr>' for k in SCRAP_KS)
    return f'''<form class="tool" data-tool="scrap" novalidate aria-label="Scrap gold calculator">
<div class="tool-in">
<p class="muted small">One line per karat: weigh each group of pieces, then pick its unit (dwt is pennyweight) and karat. Leave unused lines empty.</p>
<div class="lot" role="group" aria-label="Your scrap gold">{rows}</div>
<div class="fgrid mt2">
<div class="field"><label for="s-c">Currency</label>{cur_select("s-c")}</div>
<div class="field"><label for="s-o">A buyer's offer, as % of melt</label><input id="s-o" name="offer" type="range" min="50" max="100" step="1" value="80"><small>Set this to the percentage a buyer quotes. <b data-o="offerpct">80%</b> is an example, not a typical rate.</small></div>
</div>
<div class="tbl-wrap mt2"><table class="tbl"><caption>Scrap gold price per gram and per pennyweight by karat (<span data-o="ktcur">USD</span>, melt value)</caption><thead><tr><th scope="col">Karat</th><th scope="col">Per gram</th><th scope="col">Per dwt</th></tr></thead><tbody>{kt}</tbody></table></div>
</div>
<div class="tool-out" aria-live="polite">
<div><div class="lbl">Melt value of your lot</div><div class="big" data-o="value">{d.get("value", "…")}</div></div>
<dl class="kv"><dt>Total weight</dt><dd data-o="grams">{d.get("grams", "")}</dd><dt>Pure gold content</dt><dd data-o="pure">{d.get("pure", "")}</dd>
<dt class="tot">At <span data-o="offerpct">80%</span> of melt, you would receive</dt><dd class="tot" data-o="offer">{d.get("offer", "")}</dd></dl>
<div><div class="lbl">The same lot in four currencies</div><dl class="kv">{curs}</dl></div>
{formula(body="")}
<div class="note">Melt value is the pure gold at the spot price. Buyers pay a share of it after refining cost and margin, so ask each buyer for its percentage of melt, its measured weight and the purity it found.</div>
{STAMP}
</div></form>'''


# Gold coin melt value table (A54, 1 Jan 2027, tier 1 tools list): the gold in each coin comes from the mint's own
# specification page (fine gold as the mint states it), priced live. Each row carries its fine gold in grams in
# data-fine, so app.js reads the same figures this table prints; there is one list of coin facts, here.
_US_EAGLE = "https://www.usmint.gov/learn/coins-and-medals/collectible-coins/american-eagle/gold-proof"
COIN_SRC = {
    "eagle": ("United States Mint: American Eagle gold coin specifications (1 oz weighs 33.931 g, 91.67% gold, 3% silver, balance copper, contains one troy ounce of gold)", _US_EAGLE),
    "buffalo": ("United States Mint: American Buffalo one ounce gold coin (99.99% gold, gold fine weight 1.000 troy ounce)", "https://www.usmint.gov/american-buffalo-2025-one-ounce-gold-proof-coin-25EL.html"),
    "maple": ("Royal Canadian Mint: 2026 Gold Maple Leaf 1 oz (31.11 g, 99.99% pure gold)", "https://www.mint.ca/en/shop/coins/2026/2026-gml-1-oz-9999-pure-gold-coin-bullion"),
    "britannia": ("The Royal Mint: Britannia one ounce gold bullion coin (31.210 g, 999.9 fine)", "https://www.royalmint.com/collect/archive/britannia-2018-one-ounce-gold-bullion-coin/"),
    "sovereign": ("The Royal Mint: The Sovereign gold bullion coin (7.980 g, 22 carat, 0.9167, 7.322 g gold content)", "https://www.royalmint.com/collect/archive/the-sovereign-2018-gold-bullion-coin/"),
    "sovsizes": ("The Royal Mint: gold sovereign sizes and weights (half sovereign 3.99 g, 916.7)", "https://www.royalmint.com/sovereign/weight/"),
    "kruger": ("The Royal Mint: South African Gold Krugerrand 1 oz (33.930 g, 22 carat, .9167, contains 1 troy ounce of gold)", "https://www.royalmint.com/collect/archive/south-african-2018-gold-krugerrand-one-ounce-gold-coin-7fa39e9e/"),
    "roo": ("The Perth Mint: Australian Kangaroo 2026 1oz gold bullion coin (99.99% gold, 1 troy oz gold content)", "https://www.perthmint.com/shop/bullion/bullion-coins/australian-kangaroo-2026-1oz-gold-bullion-coin/"),
}
_OZG = 31.1034768
# (id, coin, country, weight on a scale, purity, fine gold in grams, fine gold as the mint states it, source key, default quantity)
COINS = (
    ("eagle1", "American Gold Eagle 1 oz", "US", "33.931 g", "22K, 91.67%", _OZG, "1 troy oz", "eagle", 1),
    ("eagle12", "American Gold Eagle 1/2 oz", "US", "16.966 g", "22K, 91.67%", _OZG / 2, "0.5 troy oz", "eagle", 0),
    ("eagle14", "American Gold Eagle 1/4 oz", "US", "8.483 g", "22K, 91.67%", _OZG / 4, "0.25 troy oz", "eagle", 0),
    ("eagle110", "American Gold Eagle 1/10 oz", "US", "3.393 g", "22K, 91.67%", _OZG / 10, "0.1 troy oz", "eagle", 0),
    ("buffalo", "American Gold Buffalo 1 oz", "US", "not stated by the mint", "24K, 99.99%", _OZG, "1 troy oz", "buffalo", 0),
    ("maple", "Canadian Gold Maple Leaf 1 oz", "Canada", "31.11 g", "99.99%", _OZG, "1 troy oz", "maple", 0),
    ("britannia", "Britannia 1 oz gold", "UK", "31.210 g", "999.9", _OZG, "1 troy oz", "britannia", 0),
    ("sovereign", "Gold Sovereign (full)", "UK", "7.98 g", "22ct, 916.7", 7.322, "7.322 g", "sovereign", 1),
    ("halfsov", "Half Sovereign", "UK", "3.99 g", "22ct, 916.7", 3.661, "3.661 g (half of 7.322 g)", "sovsizes", 0),
    ("kruger", "Krugerrand 1 oz", "South Africa", "33.930 g", "22ct, .9167", _OZG, "1 troy oz", "kruger", 0),
    ("roo", "Australian Gold Kangaroo 1 oz", "Australia", "31.107 g minimum", "99.99%", _OZG, "1 troy oz", "roo", 0),
)
COIN_CURS = ("USD", "GBP", "CAD", "AUD")


def _coin_defaults():
    from registry import ref_has, money_ref
    if not _REF:
        return None
    spot = _REF["oz"] / _OZT
    pure = sum(f * q for _, _, _, _, _, f, _, _, q in COINS)
    return {"each": {c[0]: _usd(c[5] * spot) for c in COINS}, "value": _usd(pure * spot), "pure": f"{_trim(pure, 3)} g ({_trim(pure / _OZT, 4)} troy oz)",
            "n": str(sum(c[8] for c in COINS)), "cur": {c: (money_ref(pure * spot, c) if ref_has(c) else "") for c in COIN_CURS}}


def coin_tool():
    d = _coin_defaults() or {"each": {}, "cur": {}}
    rows = "".join(
        f'<tr data-coin="{i}" data-fine="{f:.4f}"><th scope="row"><b>{nm}</b><span class="coin-spec">{" · ".join(x for x in (pur, gw if gw[0].isdigit() else "", "fine gold " + ft) if x)}</span></th>'
        f'<td data-o="cm-{i}">{d["each"].get(i, "")}</td>'
        f'<td><input name="q-{i}" type="number" inputmode="numeric" min="0" step="1" value="{q or ""}" placeholder="0" aria-label="How many {nm}"></td></tr>'
        for i, nm, _, gw, pur, f, ft, _, q in COINS)
    curs = "".join(f'<dt>{c}</dt><dd data-o="coin-{c}">{d["cur"].get(c, "")}</dd>' for c in COIN_CURS)
    return f'''<form class="tool tool-coins" data-tool="coins" novalidate aria-label="Gold coin melt value">
<div class="tool-in">
<div class="fgrid"><div class="field"><label for="cm-c">Currency</label>{cur_select("cm-c")}</div></div>
<p class="muted small mt2">Melt value of one coin at the live spot price. Type how many of each coin you have to value them together.</p>
<div class="tbl-wrap"><table class="tbl coin-tbl"><caption>Gold coin melt value per coin (<span data-o="cmcur">USD</span>)</caption>
<thead><tr><th scope="col">Coin</th><th scope="col">Melt value</th><th scope="col">How many</th></tr></thead><tbody>{rows}</tbody></table></div>
</div>
<div class="tool-out" aria-live="polite">
<div><div class="lbl">Melt value of your coins</div><div class="big" data-o="value">{d.get("value", "…")}</div></div>
<dl class="kv"><dt>Coins</dt><dd data-o="count">{d.get("n", "")}</dd><dt>Fine gold in them</dt><dd data-o="pure">{d.get("pure", "")}</dd></dl>
<div><div class="lbl">The same coins in four currencies</div><dl class="kv">{curs}</dl></div>
{formula(body="")}
<div class="note">Melt value is the gold in the coin at the spot price. Dealers sell bullion coins above it and buy them back below it, and rare dates, proofs and graded coins can be worth more than their gold.</div>
{STAMP}
</div></form>'''
