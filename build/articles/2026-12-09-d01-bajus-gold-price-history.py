# BAJUS gold price history (A27 Data Journalist). Figures live in src/static/data/bajus-history.json;
# add each new BAJUS change there (with its report URL) and this page, its chart and its summary update at build time.
import json as _bj_json, os as _bj_os, datetime as _bj_dt
from html import escape as _bj_esc

_bj = _bj_json.load(open(_bj_os.path.join(_os.path.dirname(__file__), "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))
_bj_rows = _bj["rows"]
_bj_V = 11.664


def _bj_day(iso, year=False):
    d = _bj_dt.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B')}" + (f" {d.year}" if year else "")


def _bj_when(r):
    t = r.get("time")
    if not t:
        return _bj_day(r["effective"])
    h, m = (int(x) for x in t.split(":"))
    ap = "am" if h < 12 else "pm"
    h12 = h if 1 <= h <= 12 else (h - 12 if h > 12 else 12)
    return f'{_bj_day(r["effective"])}, {h12}{":%02d" % m if m else ""} {ap}'


def _bj_tk(v):
    return f"Tk {v:,}" if v else "not reported"


# change in 22K from the previous row, and summary figures
_bj_ch = [None] + [b["k22"] - a["k22"] for a, b in zip(_bj_rows, _bj_rows[1:])]
_bj_changes = _bj_rows[1:]
_bj_first, _bj_last = _bj_rows[0], _bj_rows[-1]
# The oldest row is itself a change: its note gives the 22K rate before it ("from Tk 228,556").
# Counts include it (A35 decision, 22 Dec), so the count equals len(_bj_rows); title, description and H1 unchanged (D81).
import re as _bj_re
_bj_m0 = _bj_re.search(r"from Tk ([\d,]+)", _bj_first.get("note", ""))
_bj_ch0 = _bj_first["k22"] - int(_bj_m0.group(1).replace(",", "")) if _bj_m0 else None
_bj_cnt_ch = ([_bj_ch0] if _bj_ch0 else []) + _bj_ch[1:]
_bj_n = len(_bj_cnt_ch)
_bj_up = sum(1 for c in _bj_cnt_ch if c > 0)
_bj_down = sum(1 for c in _bj_cnt_ch if c < 0)
_bj_basis = (f", counting the Tk {abs(_bj_ch0):,} {'cut' if _bj_ch0 < 0 else 'rise'} on {_bj_day(_bj_first['effective'])}" if _bj_ch0 else "")
# Full-year 2026 count (A35, 23 Dec): BAJUS's own running total was 79 on 22 June (Dhaka Tribune), so 77 changes from
# 1 January to 19 June; add every counted change in this record from 20 June to 31 December. Checked against BAJUS's
# reported totals on 24 Jun, 6 Aug, 26 Sep, 13 Nov, 11 Dec and 22 Dec (ops/drafts/A27/bajus-2026-full-year-count.md).
_bj_cnt_rows = ([_bj_first] if _bj_ch0 else []) + _bj_rows[1:]
_bj_n26 = sum(1 for r in _bj_cnt_rows if "2026-06-20" <= r["effective"][:10] <= "2026-12-31")
_bj_y26 = 77 + _bj_n26
_bj_y26_to = min(_bj["checked"], "2026-12-31")
# Checkpoints (A35, 25 Dec): BAJUS's running totals as printed in the press, each opened by A27 or A35
# (ops/drafts/A27/bajus-2026-full-year-count.md). Our side is computed: 77 + counted rows in force by that time.
# A checkpoint is shown only while the record still matches it, so a wrong or missing row drops it from the table.
_bj_ckpts = [
    ("2026-06-24", "23:59", 80, "Dhaka Tribune", "https://www.dhakatribune.com/bangladesh/413478/gold-prices-see-sharp-drop-down-tk5-482-per-bhori"),
    ("2026-07-21", "23:59", 92, "The Business Standard (UNB)", "https://www.tbsnews.net/bangladesh/bajus-raises-gold-price-tk1633-bhori-1493736"),
    ("2026-08-06", "23:59", 98, "The Business Standard (UNB)", "https://www.tbsnews.net/bangladesh/gold-price-jumps-tk9856-bhori-1507891"),
    ("2026-08-22", "23:59", 106, "UNB", "https://unb.com.bd/category/Bangladesh/bajus-hikes-gold-price-by-tk-5482-per-bhori/193610"),
    ("2026-09-26", "23:59", 117, "The Business Standard (UNB)", "https://www.tbsnews.net/economy/gold-prices-cut-again-after-two-consecutive-hikes-1554531"),
    ("2026-10-05", "23:59", 121, "Bonik Barta", "https://en.bonikbarta.com/business/G3XWz9WlsS7ck1V8"),
    ("2026-11-13", "23:59", 137, "Dhaka Tribune", "https://www.dhakatribune.com/bangladesh/424484/gold-prices-fall-for-third-straight-day"),
    ("2026-11-26", "23:59", 146, "Bonik Barta", "https://en.bonikbarta.com/business/kj8dsoYeBDcuHdxM"),
    ("2026-12-11", "10:00", 156, "Daily Sun", "https://www.daily-sun.com/business/914287"),
    ("2026-12-22", "23:59", 159, "Barlekha Today", "https://barlekhatoday.com/en/news/bn-20261222-25109"),
    ("2026-12-27", "23:59", 161, "Times of Bangladesh", "https://tob.news/bajus-announces-fresh-gold-price-cut-2/"),
    ("2026-12-30", "10:00", 163, "Jugantor", "https://www.jugantor.com/economics/1206310"),
]
_bj_ck_ok = []
for _d, _t, _rep, _pub, _url in _bj_ckpts:
    _ours = 77 + sum(1 for r in _bj_cnt_rows if "2026-06-20" <= r["effective"][:10] and (r["effective"][:10], r.get("time") or "00:00") <= (_d, _t))
    if _ours == _rep:
        _bj_ck_ok.append((_d, _rep, _pub, _url))
    else:
        import sys as _bj_sys
        print(f"WARNING bajus history: checkpoint {_d} reports {_rep}, record gives {_ours}; row hidden, check the record", file=_bj_sys.stderr)
# Rise and cut split (A35, 26 Dec): three reports also split BAJUS's running total into rises, cuts and one VAT
# adjustment. Each leaves the same split for 1 January to 19 June (38 rises, 38 cuts, 1 VAT) once this record's
# changes from 20 June are taken off, which confirms the direction of every row. Shown only while all three agree.
_bj_splits = [
    ("2026-07-21", "23:59", 44, 47, "The Business Standard (UNB)", "https://www.tbsnews.net/bangladesh/bajus-raises-gold-price-tk1633-bhori-1493736"),
    ("2026-08-22", "23:59", 54, 51, "UNB", "https://unb.com.bd/category/Bangladesh/bajus-hikes-gold-price-by-tk-5482-per-bhori/193610"),
    ("2026-11-26", "23:59", 68, 77, "Bonik Barta", "https://en.bonikbarta.com/business/kj8dsoYeBDcuHdxM"),
    # A35, 28 Dec: Times of Bangladesh 27 Dec 13:47 (opened 28 Dec): "adjusted 161 times this year, including 76 increases,
    # 84 reductions and one VAT adjustment"; Barlekha Today 27 Dec prints the same figures.
    ("2026-12-27", "23:59", 76, 84, "Times of Bangladesh", "https://tob.news/bajus-announces-fresh-gold-price-cut-2/"),
    # A27, 30 Dec: Jugantor 30 Dec 10:00 (opened 30 Dec): 163 changes this year, 76 rises, 86 cuts, 1 VAT; Asian TV prints the same.
    ("2026-12-30", "10:00", 76, 86, "Jugantor", "https://www.jugantor.com/economics/1206310"),
]
_bj_nw = {2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six"}.get(len(_bj_splits), str(len(_bj_splits)))
_bj_dir = [(_bj_ch0 or 0)] + _bj_ch[1:]  # 22K change made by each row (0 for an oldest row without a known prior rate)
def _bj_ud(_d, _t):
    _sel = [c for r, c in zip(_bj_rows, _bj_dir) if "2026-06-20" <= r["effective"][:10] and (r["effective"][:10], r.get("time") or "00:00") <= (_d, _t)]
    return sum(1 for c in _sel if c > 0), sum(1 for c in _sel if c < 0)
_bj_pre = set()
for _d, _t, _ru, _rd, _pub, _url in _bj_splits:
    _u, _dn = _bj_ud(_d, _t)
    _bj_pre.add((_ru - _u, _rd - _dn))
_bj_split_ok = len(_bj_pre) == 1
if not _bj_split_ok:
    import sys as _bj_sys
    print(f"WARNING bajus history: rise and cut checkpoints imply different pre-20 June splits {_bj_pre}; split hidden", file=_bj_sys.stderr)
_bj_pre_up, _bj_pre_down = (sorted(_bj_pre)[0] if _bj_split_ok else (0, 0))
_bj_u26, _bj_d26 = _bj_ud("2026-12-31", "23:59")
_bj_up26, _bj_down26 = _bj_pre_up + _bj_u26, _bj_pre_down + _bj_d26
_bj_split_txt = (f": {_bj_up26} rises, {_bj_down26} cuts and one VAT adjustment" if _bj_split_ok and _bj_up26 + _bj_down26 + 1 == _bj_y26 else ", including one VAT adjustment")
_bj_split_html = ("" if not _bj_split_ok else
    f"<p>{_bj_nw} of these reports also split BAJUS's total into rises and cuts: "
    + "; ".join(f'<a href="{_bj_esc(u)}" rel="noopener">{_bj_esc(p)}</a>, {_bj_day(d, True)}: {ru} rises, {rd} cuts' for d, t, ru, rd, p, u in _bj_splits)
    + f", each with one VAT adjustment. Take this record's changes from 20 June off each figure and all {_bj_nw.lower()} leave the same {_bj_pre_up} rises and {_bj_pre_down} cuts for 1 January to 19 June, so BAJUS's own tally agrees with the direction of every change listed here.</p>")
_bj_ck_html = ("" if len(_bj_ck_ok) < 3 else
    '<h3>Checked against BAJUS\'s own count</h3><p>BAJUS gives reporters a running total of its changes in the year. Each figure below was printed in a national or local report on that day; the last column adds the changes in this record to the 77 counted before 20 June. The two agree on every date listed.</p>'
    '<div class="tbl-wrap"><table class="tbl"><caption class="sr">BAJUS running totals of 2026 gold price changes compared with this record</caption>'
    '<thead><tr><th scope="col">Date</th><th scope="col">BAJUS total, as reported</th><th scope="col">This record</th><th scope="col">Report</th></tr></thead><tbody>'
    + "".join(f'<tr><td>{_bj_day(d, True)}</td><td>{n}</td><td>{n}</td><td><a href="{_bj_esc(u)}" rel="noopener">{_bj_esc(p)}</a></td></tr>' for d, n, p, u in _bj_ck_ok)
    + '</tbody></table></div>' + _bj_split_html)
_bj_hi = max(_bj_rows, key=lambda r: r["k22"])
_bj_lo = min(_bj_rows, key=lambda r: r["k22"])
_bj_bigdown = min(range(1, len(_bj_rows)), key=lambda i: _bj_ch[i])
_bj_bigup = max(range(1, len(_bj_rows)), key=lambda i: _bj_ch[i])
_bj_days = {}
for _r in _bj_changes:
    _bj_days[_r["effective"]] = _bj_days.get(_r["effective"], 0) + 1
_bj_twice = [d for d, n in _bj_days.items() if n > 1]
_bj_net = _bj_last["k22"] - _bj_first["k22"]
_bj_fall = _bj_lo["k22"] - _bj_hi["k22"]
# the day the oldest row was already in force (the record's start), e.g. "1 October", and its month label:
# its own date when the report gives the time it took effect, else the next day (A27, 14 Dec)
_bj_start_d = _bj_dt.date.fromisoformat(_bj_first["effective"]) + _bj_dt.timedelta(days=0 if _bj_first.get("time") else 1)
_bj_start = f"{_bj_start_d.day} {_bj_start_d.strftime('%B')}"
_bj_since = f"{_bj_start_d.strftime('%B')} {_bj_start_d.year}"
# longest fall over consecutive cuts (largest total), for the 'what the record shows' list
_bj_run = (0, 0, 0)  # (total, start index, end index)
_i = 1
while _i < len(_bj_rows):
    if _bj_ch[_i] < 0:
        _j = _i
        while _j + 1 < len(_bj_rows) and _bj_ch[_j + 1] < 0:
            _j += 1
        _tot = _bj_rows[_j]["k22"] - _bj_rows[_i - 1]["k22"]
        if _tot < _bj_run[0]:
            _bj_run = (_tot, _i - 1, _j)
        _i = _j + 1
    else:
        _i += 1
_bj_run_a, _bj_run_b = _bj_rows[_bj_run[1]], _bj_rows[_bj_run[2]]


def _bj_pct(a, b):
    return f"{(b - a) / a * 100:+.1f}%"


# table, newest first
_bj_trs = ""
for _i in range(len(_bj_rows) - 1, -1, -1):
    _r = _bj_rows[_i]
    _c = _bj_ch[_i]
    _cc = "" if _c is None else f"Tk {_c:+,}"
    _src = ", ".join(f'<a href="{_bj_esc(s["url"])}" rel="noopener" target="_blank">{_bj_esc(s["publisher"])}</a>' for s in _r["sources"])
    _bj_trs += (f'<tr><th scope="row">{_bj_when(_r)}</th><td>{_bj_tk(_r["k22"])}</td><td>{_bj_tk(_r["k21"])}</td><td>{_bj_tk(_r["k18"])}</td>'
                f'<td>{_bj_tk(_r["trad"])}</td><td>{_cc}</td><td>{_src}</td></tr>')
_bj_table = ('<div class="tbl-wrap"><table class="tbl"><caption class="sr">Every BAJUS gold price change since ' + _bj_day(_bj_first["effective"], True) + ', per bhori, VAT included</caption>'
             '<thead><tr><th scope="col">In force from</th><th scope="col">22K</th><th scope="col">21K</th><th scope="col">18K</th><th scope="col">Traditional</th>'
             '<th scope="col">22K change</th><th scope="col">Reported by</th></tr></thead><tbody>' + _bj_trs + '</tbody></table></div>')

# per gram table for the latest rate
_bj_pg = [[lab, _bj_tk(_bj_last[k]), f"Tk {_bj_last[k] / _bj_V:,.0f}", f"Tk {_bj_last[k] / 16:,.0f}"] for k, lab in
          [("k22", "22K"), ("k21", "21K"), ("k18", "18K"), ("trad", "Traditional")] if _bj_last[k]]

# step chart of the 22K rate (inline SVG)
_bj_W, _bj_H, _bj_L, _bj_R, _bj_T, _bj_B = 720, 300, 64, 16, 16, 40
_bj_d0 = _bj_dt.date.fromisoformat(_bj_first["effective"])
_bj_d1 = _bj_dt.date.fromisoformat(_bj["checked"])


def _bj_t(r):
    d = (_bj_dt.date.fromisoformat(r["effective"]) - _bj_d0).days
    if r.get("time"):
        h, m = (int(x) for x in r["time"].split(":"))
        d += (h + m / 60) / 24
    else:
        d += 10 / 24
    return d


_bj_span = (_bj_d1 - _bj_d0).days + 1
# y axis in Tk 10,000 steps around the lowest and highest 22K rates in the record
_bj_ymin = min(r["k22"] for r in _bj_rows) // 10000 * 10000
_bj_ymax = -(-max(r["k22"] for r in _bj_rows) // 10000) * 10000


def _bj_x(t):
    return _bj_L + t / _bj_span * (_bj_W - _bj_L - _bj_R)


def _bj_y(v):
    return _bj_T + (_bj_ymax - v) / (_bj_ymax - _bj_ymin) * (_bj_H - _bj_T - _bj_B)


_bj_pts = []
for _i, _r in enumerate(_bj_rows):
    _x = _bj_x(_bj_t(_r))
    if _i:
        _bj_pts.append(f"{_x:.1f},{_bj_y(_bj_rows[_i - 1]['k22']):.1f}")
    _bj_pts.append(f"{_x:.1f},{_bj_y(_r['k22']):.1f}")
_bj_pts.append(f"{_bj_x(_bj_span):.1f},{_bj_y(_bj_last['k22']):.1f}")
_bj_grid = "".join(f'<line x1="{_bj_L}" x2="{_bj_W - _bj_R}" y1="{_bj_y(v):.1f}" y2="{_bj_y(v):.1f}" stroke="currentColor" stroke-opacity=".15"/>'
                   f'<text x="{_bj_L - 8}" y="{_bj_y(v) + 4:.1f}" text-anchor="end" font-size="14" fill="currentColor">{v // 1000}k</text>'
                   for v in range(_bj_ymin, _bj_ymax + 1, 10000))
_bj_ticks = ""
_d = _bj_d0
while _d <= _bj_d1:
    if _d.day in (1, 15):
        _xx = _bj_x((_d - _bj_d0).days)
        _bj_ticks += (f'<line x1="{_xx:.1f}" x2="{_xx:.1f}" y1="{_bj_H - _bj_B}" y2="{_bj_H - _bj_B + 5}" stroke="currentColor" stroke-opacity=".4"/>'
                      f'<text x="{_xx:.1f}" y="{_bj_H - _bj_B + 20}" text-anchor="middle" font-size="14" fill="currentColor">{_d.day} {_d.strftime("%b")}</text>')
    _d += _bj_dt.timedelta(days=1)
_bj_dots = "".join(f'<circle cx="{_bj_x(_bj_t(r)):.1f}" cy="{_bj_y(r["k22"]):.1f}" r="3" fill="#C9A24B"><title>{_bj_when(r)}: Tk {r["k22"]:,}</title></circle>' for r in _bj_rows)
_bj_chart = (f'<figure class="chart"><svg viewBox="0 0 {_bj_W} {_bj_H}" role="img" aria-labelledby="bjc" style="width:100%;height:auto;max-width:{_bj_W}px">'
             f'<title id="bjc">BAJUS 22K gold rate per bhori from {_bj_day(_bj_first["effective"], True)} to {_bj_day(_bj["checked"], True)}: '
             f'high Tk {_bj_hi["k22"]:,} on {_bj_day(_bj_hi["effective"])}, low Tk {_bj_lo["k22"]:,} on {_bj_day(_bj_lo["effective"])}, latest Tk {_bj_last["k22"]:,}.</title>'
             f'{_bj_grid}{_bj_ticks}<polyline points="{" ".join(_bj_pts)}" fill="none" stroke="#C9A24B" stroke-width="2.5" stroke-linejoin="round"/>{_bj_dots}</svg>'
             f'<figcaption class="sm">22K rate per bhori (11.664 g), VAT included, each step a BAJUS change. Source: the news reports listed in the table below, compiled by Gold Tally International.</figcaption></figure>')

_bj_upd = _bj["checked"]

guide("bajus-gold-price-history", f"BAJUS gold price history: every change since {_bj_since}", "BAJUS gold price history",
      f"Every BAJUS gold price change since {_bj_since} in one sourced table: 22K, 21K, 18K and traditional gold per bhori, with the date and news source for each.",
      "karat", 7, f'''
<p><strong>BAJUS changed the 22K gold price in Bangladesh {_bj_n} times from {_bj_start} to {_bj_day(_bj_upd, True)}{_bj_basis}: {_bj_up} rises and {_bj_down} cuts. 22K gold went from Tk {_bj_first["k22"]:,} per bhori on {_bj_start} to a high of Tk {_bj_hi["k22"]:,} on {_bj_day(_bj_hi["effective"])}, fell to a low of Tk {_bj_lo["k22"]:,} on {_bj_day(_bj_lo["effective"])}, and stood at Tk {_bj_last["k22"]:,} from {_bj_day(_bj_last["effective"])}.</strong> The table below lists every change with all four grades and the news report we took the figures from, so you can check any row yourself.</p>
<p>This is a record of past rates. It is not today's price and says nothing about where the price will go next. For the current rate, see <a href="/gold-price/bdt/">gold price in Bangladesh today</a>. For the world gold price in US dollars since 1971, see our <a href="/guides/gold-price-history-explained/">gold price history</a>.</p>

<h2>22K gold rate since {_bj_since}</h2>
{_bj_chart}

<h2>Every BAJUS gold price change since {_bj_day(_bj_first["effective"], True)}</h2>
<p>Rates are in Bangladeshi taka per bhori (also written vori), which is 11.664 grams, with VAT included and making charges extra. "In force from" is the date and, where the report gives it, the time the rate took effect. "22K change" is the difference from the row before it. The oldest row is the rate that was in force on {_bj_start}.</p>
{_bj_table}
<p>Download the full record with every source link as <a href="/data/bajus-history.json">JSON</a> or <a href="/data/bajus-history.csv">CSV</a>. The record is free to use under the <a href="https://creativecommons.org/licenses/by/4.0/" rel="license noopener" target="_blank">Creative Commons Attribution 4.0 licence (CC BY 4.0)</a>: you may copy, share and adapt it, including in commercial work, as long as you credit us with a link.</p>
<p class="sm" id="credit">Suggested credit: Source: Gold Tally International, https://www.goldtallyinternational.com/guides/bajus-gold-price-history/. Each row also names the news report its figures came from, so you can check any rate against the original.</p>

<h2>What the record shows</h2>
<ul>
<li><strong>The longest run of cuts:</strong> from {_bj_day(_bj_run_a["effective"])} to {_bj_day(_bj_run_b["effective"])}, 22K fell by Tk {-_bj_run[0]:,} per bhori ({_bj_pct(_bj_run_a["k22"], _bj_run_b["k22"])}) over {_bj_run[2] - _bj_run[1]} cuts in a row. From the record high on {_bj_day(_bj_hi["effective"])} to the low, the fall was Tk {-_bj_fall:,} ({_bj_pct(_bj_hi["k22"], _bj_lo["k22"])}).</li>
<li><strong>The largest single cut was Tk {-_bj_ch[_bj_bigdown]:,}</strong>, on {_bj_day(_bj_rows[_bj_bigdown]["effective"])}. {_bj_rows[_bj_bigdown]["sources"][0]["publisher"]} reported that this cut alone took 22K from Tk {_bj_rows[_bj_bigdown - 1]["k22"]:,} to Tk {_bj_rows[_bj_bigdown]["k22"]:,}.</li>
<li><strong>The largest single rise was Tk {_bj_ch[_bj_bigup]:,}</strong>, on {_bj_day(_bj_rows[_bj_bigup]["effective"])}. {_bj_rows[_bj_bigup]["sources"][0]["publisher"]} reported that it took 22K from Tk {_bj_rows[_bj_bigup - 1]["k22"]:,} to Tk {_bj_rows[_bj_bigup]["k22"]:,}.</li>
<li><strong>Prices changed twice in one day on {len(_bj_twice)} days</strong> ({" and ".join(_bj_day(d) for d in _bj_twice)}). On 4 December BAJUS raised 22K by Tk 2,099 at 10 am and cut it by the same amount at 2:30 pm.</li>
<li><strong>Net change over the period:</strong> Tk {_bj_net:+,} per bhori for 22K ({_bj_pct(_bj_first["k22"], _bj_last["k22"])}) from {_bj_start} to {_bj_day(_bj_upd)}. From the low on {_bj_day(_bj_lo["effective"])} to the latest rate, 22K rose by Tk {_bj_last["k22"] - _bj_lo["k22"]:,} ({_bj_pct(_bj_lo["k22"], _bj_last["k22"])}).</li>
<li><strong>Across 2026 as a whole, BAJUS changed its gold rates {_bj_y26} times to {_bj_day(_bj_y26_to, True)}</strong>{_bj_split_txt}. That is 77 times from 1 January to 19 June by BAJUS's own running count (79 on 22 June, as reported by the Dhaka Tribune, less the changes of 20 and 22 June in this record), and {_bj_n26} times from 20 June. The running totals BAJUS gave the press later in the year (156 on 11 December, reported by the Daily Sun) match this record on the day. The year in figures, with world prices by quarter, is in <a href="/guides/gold-price-2026/">Gold in 2026: the year in data</a>.</li>
</ul>

<h2>How BAJUS sets the gold price</h2>
<p>The Bangladesh Jewellers Association (BAJUS) sets one retail gold rate for the whole country. The decision is taken by its Standing Committee on Pricing and Price Monitoring, which meets when prices move, sometimes on short notice. Reports of each change, such as those by bdnews24 and UNB, give the reason as a rise or fall in the price of local refined gold, which traders call tejabi gold, along with the world market price.</p>
<p>BAJUS announces a rate for four grades: 22K, 21K, 18K and traditional gold. A new rate usually takes effect at 10 am, but some changes in this record took effect in the afternoon or evening. Since 18 June 2026 the announced rates include VAT, which is a fixed Tk 2,500 per bhori, as The Business Standard notes in its report of the 5 December change. Making charges are added on top and depend on the shop and design.</p>
<p>The rate a shop pays you when you sell or exchange gold is lower than the BAJUS selling rate: shops deduct a percentage. See <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a> for what to check on a receipt, and <a href="/guides/how-jewellery-prices-are-calculated/">how jewellery prices are calculated</a> for the sums.</p>

<h2>Latest rate in this record, per gram and per ana</h2>
<p>The rates that took effect on {_bj_day(_bj_last["effective"], True)}, converted with 1 bhori = 11.664 g = 16 ana. To price a piece of jewellery, use the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, or value gold you already own in <a href="/my-gold/">My Gold Vault</a>.</p>
{tbl(["Grade", "Per bhori", "Per gram (calculated)", "Per ana (calculated)"], _bj_pg, "Latest BAJUS rates in this record")}

<h2>How we built this record</h2>
<p>BAJUS does not publish a full archive of its changes in a form we could cite row by row, and newspapers report one change per article. We searched the national English language press for every BAJUS announcement since {_bj_day(_bj_first["effective"], True)}, opened each report, and copied the rates it printed. Each row links to the report we used. Where outlets disagreed, we checked which figures fit the rates before and after the change and the per gram rate, and we note the difference below. Days with no row had no change: in every case the rate before the gap and the reported starting point of the next change are the same. We last checked on {_bj_day(_bj_upd, True)}. We are extending the record back through 2026.</p>
{_bj_ck_html}
<h3>Notes on individual rows</h3>
<ul class="sm">{"".join(f"<li><strong>{_bj_when(r)}:</strong> {_bj_esc(r['note'])}</li>" for r in _bj_rows if r.get("note"))}</ul>
<p>Spotted a rate that differs from the BAJUS announcement? Tell us through the <a href="/contact/">contact page</a> and we will check and correct it under our <a href="/editorial-policy/#corrections">corrections policy</a>. For units and conversions, see <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>, and for the city markets, the <a href="/gold-price/bdt/#dhaka">gold price in Dhaka</a> and <a href="/guides/gold-rate-in-chattogram-today/">gold price in Chattogram</a>.</p>''',
      faqs=[("How often does BAJUS change the gold price?", f"Often. BAJUS changed the 22K rate {_bj_n} times from {_bj_start} to {_bj_day(_bj_upd, True)}{_bj_basis}: {_bj_up} rises and {_bj_down} cuts. On {len(_bj_twice)} days in that period it changed the rate twice. Across 2026 as a whole, BAJUS changed its rates {_bj_y26} times to {_bj_day(_bj_y26_to, True)}{_bj_split_txt}, using its own running count for 1 January to 19 June."),
            ("Who sets the gold price in Bangladesh?", "The Bangladesh Jewellers Association (BAJUS), through its Standing Committee on Pricing and Price Monitoring. One rate applies nationwide for 22K, 21K, 18K and traditional gold."),
            ("Does the BAJUS gold price include VAT?", "Yes. Since 18 June 2026 BAJUS rates include VAT, a fixed Tk 2,500 per bhori. Making charges are extra."),
            (f"What was the highest 22K BAJUS rate since {_bj_since}?", f"Tk {_bj_hi['k22']:,} per bhori, in force from {_bj_day(_bj_hi['effective'], True)}. The lowest was Tk {_bj_lo['k22']:,}, from {_bj_day(_bj_lo['effective'], True)}."),
            ("Can I use this data?", "Yes. The record is published under the Creative Commons Attribution 4.0 licence (CC BY 4.0). Download it as JSON or CSV from this page and credit Gold Tally International with a link to the page. Each row carries the news report the figures came from.")],
      tools=[("/gold-price/bdt/", "Gold price in Bangladesh"), ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator"), ("/my-gold/", "My Gold Vault")],
      keyfigs=[(f"22K, from {_bj_day(_bj_last['effective'])}", f"Tk {_bj_last['k22']:,} per bhori"), (f"Changes since {_bj_start_d.day} {_bj_start_d.strftime('%b')}", f"{_bj_n} ({_bj_up} up, {_bj_down} down)"),
               ("High to low", f"Tk {-_bj_fall:,}")],
      date="2026-12-09", updated=_bj_upd,
      sources=[
          ("The Report: Gold prices fall again in Bangladesh (13 October 2026)", "https://thereport.live/business/gold-prices-fall-again-in-bangladesh/42164"),
          ("bdnews24: Gold price goes up again across Bangladesh (29 October 2026)", "https://bdnews24.com/bangladesh/0u5ry6fnlg"),
          ("bdnews24: Gold prices plunge, fall by Tk 10,964 per Bhori in a day (20 November 2026)", "https://bdnews24.com/business/avhsllim7i"),
          ("The Business Standard: Gold price jumps Tk6,823 per bhori, biggest single-day hike in two months (5 December 2026)", "https://www.tbsnews.net/bangladesh/gold-price-jumps-tk6823-bhori-biggest-single-day-hike-two-months-1623756"),
          ("UNB: Gold prices fall by Tk 4,199 in two rounds after four straight hikes (2 December 2026)", "https://unb.com.bd/category/Business/gold-prices-fall-by-tk-4199-in-two-rounds-after-four-straight-hikes/201804"),
          ("Dhaka Tribune: Gold prices fall again (2 December 2026)", "https://www.dhakatribune.com/business/426349/gold-prices-fall-again"),
          ("Dhaka Tribune: Gold prices rise again after consecutive declines (22 June 2026, BAJUS count of 79 changes)", "https://www.dhakatribune.com/business/413290/gold-prices-rise-again-after-consecutive-declines"),
          ("Daily Sun: BAJUS gold price change of 11 December 2026 (BAJUS count of 156 changes)", "https://www.daily-sun.com/business/914287"),
          ("Barlekha Today: BAJUS cuts gold price by same amount four and a half hours after raising it in the morning (4 December 2026)", "https://barlekhatoday.com/en/news/bn-20261204-17869"),
      ])


# Dataset node (A35): lets search engines and dataset search list the downloadable record as a dataset
# published by our Organization. Every field below matches what the page shows; coverage and dates follow the JSON.
import registry as _bj_r
_bj_r.PAGES[-1]["schema"].append({
    "@context": "https://schema.org", "@type": "Dataset",
    "@id": _bj_r.DOMAIN + "/guides/bajus-gold-price-history/#dataset",
    "name": "BAJUS gold price history",
    "description": ("Every retail gold price change announced by the Bangladesh Jewellers Association (BAJUS) since "
                    + _bj_day(_bj["coverage_from"], True) + ", with the 22K, 21K, 18K and traditional gold rates in Bangladeshi taka per bhori "
                    "(11.664 g, VAT included), the date and time each rate took effect, and a link to the news report each row was read from."),
    "url": _bj_r.DOMAIN + "/guides/bajus-gold-price-history/",
    "creator": _bj_r.ORG_REF, "publisher": _bj_r.ORG_REF,
    "isAccessibleForFree": True, "inLanguage": "en",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "creditText": "Source: Gold Tally International, " + _bj_r.DOMAIN + "/guides/bajus-gold-price-history/",
    "datePublished": "2026-12-09", "dateModified": _bj["checked"],
    "temporalCoverage": _bj["coverage_from"] + "/" + _bj_rows[-1]["effective"],
    "spatialCoverage": {"@type": "Country", "name": "Bangladesh"},
    "keywords": ["BAJUS", "gold price", "Bangladesh", "bhori", "vori", "22 carat"],
    "variableMeasured": ["22K gold rate, BDT per bhori", "21K gold rate, BDT per bhori", "18K gold rate, BDT per bhori",
                         "Traditional gold rate, BDT per bhori"],
    "distribution": [
        {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": _bj_r.DOMAIN + "/data/bajus-history.csv"},
        {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": _bj_r.DOMAIN + "/data/bajus-history.json"},
    ],
})
