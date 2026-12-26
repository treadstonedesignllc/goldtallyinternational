"""/bn/guides/bajus-gold-price-history/ (A12, 24 Dec 2026): Bangla twin of /guides/bajus-gold-price-history/.

Every figure comes from src/static/data/bajus-history.json (kept by A27), the same file the English page reads,
so both pages always show the same rows, counts and sources. The count basis follows the English page: the oldest
row is itself a change (A35, 22 Dec), and the 2026 full-year figure is BAJUS's own running count of 77 changes to
19 June plus every counted change in the record from 20 June (A35, 23 Dec). Row notes stay on the English page.
Owner's rule: "Gold" stays in English.
"""
import json, os, re, datetime
from html import escape
from registry import page, DOMAIN, ORG_REF
from locales import bn_num, bn_digits
from content_local import BN_MONTHS, VORI, bn_date, faq_html, faq_ld, sources_html

HERE = os.path.dirname(__file__)
BN_MON_SHORT = ["জানু", "ফেব্রু", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টে", "অক্টো", "নভে", "ডিসে"]


def _d(iso):
    return datetime.date.fromisoformat(iso[:10])


def _day(iso, year=False):
    d = _d(iso)
    return f"{bn_digits(d.day)} {BN_MONTHS[d.month - 1]}" + (f" {bn_digits(d.year)}" if year else "")


def _clock(t):
    """'10:00' -> 'সকাল ১০টা', '17:15' -> 'বিকেল ৫টা ১৫ মিনিট'."""
    h, m = (int(x) for x in t.split(":"))
    part = "সকাল" if 5 <= h < 12 else ("দুপুর" if 12 <= h < 15 else ("বিকেল" if 15 <= h < 18 else ("সন্ধ্যা" if 18 <= h < 20 else "রাত")))
    h12 = h if 1 <= h <= 12 else (h - 12 if h > 12 else 12)
    return f"{part} {bn_digits(h12)}টা" + (f" {bn_digits(m)} মিনিট" if m else "")


def _when(r, year=False):
    t = r.get("time")
    return _day(r["effective"], year) + (f", {_clock(t)}" if t else "")


def _tk(v):
    return f"{bn_num(v)} টাকা" if v else "খবরে নেই"


def _signed(v):
    return ("+" if v > 0 else "-") + bn_num(abs(v))


def _pct(a, b):
    p = (b - a) / a * 100
    return ("+" if p > 0 else "-") + bn_digits(f"{abs(p):.1f}") + "%"


def bajus_history_page():
    try:
        data = json.load(open(os.path.join(HERE, "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))
    except Exception:
        return
    rows = data["rows"]
    first, last = rows[0], rows[-1]
    checked = data["checked"]
    ch = [None] + [b["k22"] - a["k22"] for a, b in zip(rows, rows[1:])]
    m0 = re.search(r"from Tk ([\d,]+)", first.get("note", ""))
    ch0 = first["k22"] - int(m0.group(1).replace(",", "")) if m0 else None
    counted = ([ch0] if ch0 else []) + ch[1:]
    n, up, down = len(counted), sum(1 for c in counted if c > 0), sum(1 for c in counted if c < 0)
    cnt_rows = ([first] if ch0 else []) + rows[1:]
    n26 = sum(1 for r in cnt_rows if "2026-06-20" <= r["effective"][:10] <= "2026-12-31")
    y26 = 77 + n26
    y26_to = min(checked, "2026-12-31")
    hi = max(rows, key=lambda r: r["k22"])
    lo = min(rows, key=lambda r: r["k22"])
    bigdown = min(range(1, len(rows)), key=lambda i: ch[i])
    bigup = max(range(1, len(rows)), key=lambda i: ch[i])
    per_day = {}
    for r in rows[1:]:
        per_day[r["effective"]] = per_day.get(r["effective"], 0) + 1
    twice = [d for d, c in per_day.items() if c > 1]
    net = last["k22"] - first["k22"]
    start_d = _d(first["effective"]) + datetime.timedelta(days=0 if first.get("time") else 1)
    start = f"{bn_digits(start_d.day)} {BN_MONTHS[start_d.month - 1]}"
    since = f"{BN_MONTHS[start_d.month - 1]} {bn_digits(start_d.year)}"
    basis = (f", {_day(first['effective'])} তারিখের {bn_num(abs(ch0))} টাকা {'কমানো' if ch0 < 0 else 'বাড়ানো'} সহ" if ch0 else "")
    # longest run of consecutive cuts (largest total fall)
    run = (0, 0, 0)
    i = 1
    while i < len(rows):
        if ch[i] < 0:
            j = i
            while j + 1 < len(rows) and ch[j + 1] < 0:
                j += 1
            tot = rows[j]["k22"] - rows[i - 1]["k22"]
            if tot < run[0]:
                run = (tot, i - 1, j)
            i = j + 1
        else:
            i += 1
    run_a, run_b = rows[run[1]], rows[run[2]]

    # the table, newest first
    trs = ""
    for k in range(len(rows) - 1, -1, -1):
        r, c = rows[k], ch[k]
        src = ", ".join(f'<a href="{escape(s["url"])}" rel="noopener" target="_blank">{escape(s["publisher"])}</a>' for s in r["sources"])
        trs += (f'<tr><th scope="row">{_when(r, True)}</th><td>{_tk(r["k22"])}</td><td>{_tk(r["k21"])}</td><td>{_tk(r["k18"])}</td>'
                f'<td>{_tk(r["trad"])}</td><td>{"" if c is None else _signed(c)}</td><td>{src}</td></tr>')
    table = (f'<div class="tbl-wrap"><table class="tbl"><caption class="sr">{_day(first["effective"], True)} থেকে BAJUS এর প্রতিটি Gold এর দাম পরিবর্তন, প্রতি ভরি, ভ্যাটসহ</caption>'
             '<thead><tr><th scope="col">কার্যকর</th><th scope="col">২২ ক্যারেট</th><th scope="col">২১ ক্যারেট</th><th scope="col">১৮ ক্যারেট</th><th scope="col">সনাতন পদ্ধতি</th>'
             '<th scope="col">২২ ক্যারেটে পরিবর্তন (টাকা)</th><th scope="col">খবরের উৎস</th></tr></thead><tbody>' + trs + '</tbody></table></div>')

    # per gram and per ana for the latest row
    pg = "".join(f'<tr><th scope="row">{lab}</th><td>{bn_num(last[k])} টাকা</td><td>{bn_num(last[k] / VORI)} টাকা</td><td>{bn_num(last[k] / 16)} টাকা</td></tr>'
                 for k, lab in [("k22", "২২ ক্যারেট"), ("k21", "২১ ক্যারেট"), ("k18", "১৮ ক্যারেট"), ("trad", "সনাতন পদ্ধতি")] if last[k])

    # step chart of the 22K rate (same geometry as the English page)
    W, H, L, R, T, B = 720, 300, 64, 16, 16, 40
    d0, d1 = _d(first["effective"]), _d(checked)

    def tpos(r):
        t = (_d(r["effective"]) - d0).days
        if r.get("time"):
            h, m = (int(x) for x in r["time"].split(":"))
            return t + (h + m / 60) / 24
        return t + 10 / 24

    span = (d1 - d0).days + 1
    ymin = min(r["k22"] for r in rows) // 10000 * 10000
    ymax = -(-max(r["k22"] for r in rows) // 10000) * 10000
    X = lambda t: L + t / span * (W - L - R)  # noqa: E731
    Y = lambda v: T + (ymax - v) / (ymax - ymin) * (H - T - B)  # noqa: E731
    pts = []
    for k, r in enumerate(rows):
        x = X(tpos(r))
        if k:
            pts.append(f"{x:.1f},{Y(rows[k - 1]['k22']):.1f}")
        pts.append(f"{x:.1f},{Y(r['k22']):.1f}")
    pts.append(f"{X(span):.1f},{Y(last['k22']):.1f}")
    grid = "".join(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="currentColor" stroke-opacity=".15"/>'
                   f'<text x="{L - 8}" y="{Y(v) + 4:.1f}" text-anchor="end" font-size="14" fill="currentColor">{bn_num(v // 1000)} হা.</text>'
                   for v in range(ymin, ymax + 1, 10000))
    ticks, d = "", d0
    while d <= d1:
        if d.day == 1:
            x = X((d - d0).days)
            ticks += (f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{H - B}" y2="{H - B + 5}" stroke="currentColor" stroke-opacity=".4"/>'
                      f'<text x="{x:.1f}" y="{H - B + 20}" text-anchor="middle" font-size="14" fill="currentColor">{bn_digits(d.day)} {BN_MON_SHORT[d.month - 1]}</text>')
        d += datetime.timedelta(days=1)
    dots = "".join(f'<circle cx="{X(tpos(r)):.1f}" cy="{Y(r["k22"]):.1f}" r="3" fill="#C9A24B"><title>{_when(r)}: {bn_num(r["k22"])} টাকা</title></circle>' for r in rows)
    chart = (f'<figure class="chart"><svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="bjcbn" style="width:100%;height:auto;max-width:{W}px">'
             f'<title id="bjcbn">BAJUS এর ২২ ক্যারেট Gold এর দাম প্রতি ভরি, {_day(first["effective"], True)} থেকে {_day(checked, True)}: '
             f'সর্বোচ্চ {bn_num(hi["k22"])} টাকা ({_day(hi["effective"])}), সর্বনিম্ন {bn_num(lo["k22"])} টাকা ({_day(lo["effective"])}), সর্বশেষ {bn_num(last["k22"])} টাকা।</title>'
             f'{grid}{ticks}<polyline points="{" ".join(pts)}" fill="none" stroke="#C9A24B" stroke-width="2.5" stroke-linejoin="round"/>{dots}</svg>'
             f'<figcaption class="sm">২২ ক্যারেটের দাম প্রতি ভরি (১১.৬৬৪ গ্রাম), ভ্যাটসহ, হাজার টাকায়; প্রতিটি ধাপ BAJUS এর একটি পরিবর্তন। উৎস: নিচের টেবিলের খবরগুলো, সংকলন Gold Tally International।</figcaption></figure>')

    lede_fact = (f"{start} থেকে {_day(checked, True)} পর্যন্ত BAJUS বাংলাদেশে ২২ ক্যারেট Gold এর দাম {bn_num(n)} বার বদলেছে{basis}: "
                 f"{bn_num(up)} বার বেড়েছে, {bn_num(down)} বার কমেছে।")
    faqs = [
        ("BAJUS কত ঘন ঘন Gold এর দাম বদলায়?",
         f"খুব ঘন ঘন। {lede_fact} এর মধ্যে {bn_num(len(twice))}টি দিনে দুবার করে দাম বদলেছে। BAJUS এর নিজের হিসাব ধরলে ২০২৬ সালে {_day(y26_to, True)} পর্যন্ত মোট {bn_num(y26)} বার দাম বদলেছে।"),
        ("বাংলাদেশে Gold এর দাম কে ঠিক করে?",
         "বাংলাদেশ জুয়েলার্স সমিতি (BAJUS), তাদের মূল্য নির্ধারণ ও মূল্য পর্যবেক্ষণ বিষয়ক স্থায়ী কমিটির মাধ্যমে। ২২, ২১, ১৮ ক্যারেট আর সনাতন পদ্ধতির Gold এর জন্য সারা দেশে একই রেট চলে।"),
        ("BAJUS এর দামে কি ভ্যাট ধরা থাকে?",
         "হ্যাঁ। ১৮ জুন ২০২৬ থেকে BAJUS এর দামে ভ্যাট ধরা থাকে, যা প্রতি ভরিতে নির্দিষ্ট ২,৫০০ টাকা। মজুরি আলাদা দিতে হয়।"),
        (f"{since} থেকে ২২ ক্যারেটের সর্বোচ্চ দাম কত ছিল?",
         f"প্রতি ভরি {bn_num(hi['k22'])} টাকা, {_day(hi['effective'], True)} থেকে কার্যকর। সর্বনিম্ন ছিল {bn_num(lo['k22'])} টাকা, {_day(lo['effective'], True)} থেকে।"),
        ("এই তথ্য কি নিজের কাজে ব্যবহার করা যায়?",
         "হ্যাঁ। পুরো রেকর্ড Creative Commons Attribution 4.0 (CC BY 4.0) লাইসেন্সে দেওয়া। এই পাতা থেকে JSON বা CSV ফাইল নামিয়ে নিন এবং লিংকসহ Gold Tally International এর নাম উল্লেখ করুন। প্রতিটি সারিতে যে খবর থেকে দাম নেওয়া, তার লিংক আছে।"),
    ]
    _tw = [_day(x) for x in twice]
    tw = (", ".join(_tw[:-1]) + " ও " + _tw[-1]) if len(_tw) > 1 else "".join(_tw)
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>BAJUS এর Gold এর দামের ইতিহাস: {since} থেকে প্রতিটি পরিবর্তন</h1>
<p class="lede"><b>{lede_fact}</b> ২২ ক্যারেটের দাম {start} প্রতি ভরি {bn_num(first["k22"])} টাকা থেকে {_day(hi["effective"])} সর্বোচ্চ {bn_num(hi["k22"])} টাকায় ওঠে, {_day(lo["effective"])} সর্বনিম্ন {bn_num(lo["k22"])} টাকায় নামে, আর {_day(last["effective"])} থেকে {bn_num(last["k22"])} টাকা।</p></div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap prose">
<p>এটি আগের দামের রেকর্ড, আজকের দাম নয়, আর এটি দাম কোন দিকে যাবে সে বিষয়ে কিছু বলে না। আজকের রেট দেখুন <a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a> পাতায়। নিচের টেবিলে প্রতিটি পরিবর্তনের চার ধরনের দাম আর যে খবর থেকে দাম নেওয়া তার লিংক আছে, তাই যেকোনো সারি নিজে মিলিয়ে দেখতে পারেন।</p>
<h2>{since} থেকে ২২ ক্যারেটের দাম</h2>
{chart}
<h2>{_day(first["effective"], True)} থেকে BAJUS এর প্রতিটি দাম পরিবর্তন</h2>
<p>দাম বাংলাদেশি টাকায়, প্রতি ভরি (১১.৬৬৪ গ্রাম), ভ্যাটসহ, মজুরি ছাড়া। "কার্যকর" মানে যে তারিখে, আর খবরে সময় থাকলে যে সময় থেকে দামটি চালু হয়েছে। "পরিবর্তন" মানে আগের সারির তুলনায় ২২ ক্যারেটের দাম কত বদলেছে। সবচেয়ে পুরোনো সারিটি {start} তারিখে চালু থাকা দাম। নতুন পরিবর্তন সবার উপরে।</p>
{table}
<p>প্রতিটি উৎসের লিংকসহ পুরো রেকর্ড নামিয়ে নিন: <a href="/data/bajus-history.json">JSON</a> বা <a href="/data/bajus-history.csv">CSV</a>। রেকর্ডটি <a href="https://creativecommons.org/licenses/by/4.0/" rel="license noopener" target="_blank">Creative Commons Attribution 4.0 (CC BY 4.0)</a> লাইসেন্সে দেওয়া: লিংকসহ আমাদের নাম উল্লেখ করলে বাণিজ্যিক কাজেও কপি, শেয়ার ও পরিবর্তন করতে পারেন।</p>
<h2>রেকর্ডে যা দেখা যায়</h2>
<ul>
<li><b>টানা সবচেয়ে বড় পতন:</b> {_day(run_a["effective"])} থেকে {_day(run_b["effective"])} পর্যন্ত পরপর {bn_num(run[2] - run[1])} বার কমে ২২ ক্যারেটের দাম প্রতি ভরিতে {bn_num(-run[0])} টাকা কমেছে ({_pct(run_a["k22"], run_b["k22"])})। {_day(hi["effective"])} তারিখের সর্বোচ্চ দাম থেকে সর্বনিম্ন পর্যন্ত মোট পতন {bn_num(hi["k22"] - lo["k22"])} টাকা ({_pct(hi["k22"], lo["k22"])})।</li>
<li><b>একবারে সবচেয়ে বেশি কমানো হয় {bn_num(-ch[bigdown])} টাকা</b>, {_day(rows[bigdown]["effective"])}। {escape(rows[bigdown]["sources"][0]["publisher"])} এর খবর অনুযায়ী, এই এক দফায় ২২ ক্যারেট {bn_num(rows[bigdown - 1]["k22"])} টাকা থেকে {bn_num(rows[bigdown]["k22"])} টাকায় নামে।</li>
<li><b>একবারে সবচেয়ে বেশি বাড়ানো হয় {bn_num(ch[bigup])} টাকা</b>, {_day(rows[bigup]["effective"])}। {escape(rows[bigup]["sources"][0]["publisher"])} এর খবর অনুযায়ী, এতে ২২ ক্যারেট {bn_num(rows[bigup - 1]["k22"])} টাকা থেকে {bn_num(rows[bigup]["k22"])} টাকায় ওঠে।</li>
<li><b>{bn_num(len(twice))}টি দিনে দুবার করে দাম বদলেছে</b> ({tw})। ৪ ডিসেম্বর সকাল ১০টায় BAJUS ২২ ক্যারেটের দাম ভরিপ্রতি ২,০৯৯ টাকা বাড়ায়, আর দুপুর আড়াইটায় ঠিক ততটাই কমিয়ে দেয়।</li>
<li><b>পুরো সময়ে মোট পরিবর্তন:</b> {start} থেকে {_day(checked)} পর্যন্ত ২২ ক্যারেটের দাম প্রতি ভরিতে {bn_num(abs(net))} টাকা {"বেড়েছে" if net > 0 else "কমেছে"} ({_pct(first["k22"], last["k22"])})। {_day(lo["effective"])} তারিখের সর্বনিম্ন দাম থেকে সর্বশেষ দাম পর্যন্ত বেড়েছে {bn_num(last["k22"] - lo["k22"])} টাকা ({_pct(lo["k22"], last["k22"])})।</li>
<li><b>পুরো ২০২৬ সালে {_day(y26_to, True)} পর্যন্ত BAJUS মোট {bn_num(y26)} বার দাম বদলেছে</b>, একটি ভ্যাট সমন্বয়সহ: ১ জানুয়ারি থেকে ১৯ জুন পর্যন্ত BAJUS এর নিজের হিসাবে ৭৭ বার (ঢাকা ট্রিবিউনের খবরে ২২ জুনে মোট ৭৯ বার, তা থেকে এই রেকর্ডের ২০ ও ২২ জুনের দুটি বাদ), আর ২০ জুন থেকে {bn_num(n26)} বার। ডেইলি সান ১১ ডিসেম্বর BAJUS এর যে মোট সংখ্যা (১৫৬) জানিয়েছে, তা ওই দিনে এই রেকর্ডের সাথে মেলে।</li>
</ul>
<h2>BAJUS কীভাবে দাম ঠিক করে</h2>
<p>বাংলাদেশ জুয়েলার্স সমিতি (বাজুস, BAJUS) সারা দেশের জন্য একটাই খুচরা Gold এর দাম ঠিক করে। সিদ্ধান্ত নেয় সমিতির মূল্য নির্ধারণ ও মূল্য পর্যবেক্ষণ বিষয়ক স্থায়ী কমিটি, যা দাম ওঠানামা করলে বৈঠকে বসে, কখনো অল্প সময়ের নোটিশে। প্রতিটি পরিবর্তনের খবরে কারণ হিসেবে বলা হয় দেশের বাজারে খাঁটি Gold, যাকে ব্যবসায়ীরা তেজাবি Gold বলেন, তার দামের ওঠানামা আর বিশ্ববাজারের দাম।</p>
<p>BAJUS চার ধরনের দাম ঘোষণা করে: ২২, ২১, ১৮ ক্যারেট আর সনাতন পদ্ধতি। নতুন দাম সাধারণত সকাল ১০টা থেকে কার্যকর হয়, তবে এই রেকর্ডের কিছু পরিবর্তন দুপুর, বিকেল বা সন্ধ্যায় চালু হয়েছে। ১৮ জুন ২০২৬ থেকে ঘোষিত দামে ভ্যাট ধরা থাকে, যা প্রতি ভরিতে নির্দিষ্ট ২,৫০০ টাকা। মজুরি এর ওপর যোগ হয়, দোকান আর নকশাভেদে আলাদা।</p>
<p>পুরোনো গহনা বিক্রি বা বদল করলে দোকান BAJUS এর দাম থেকে একটি অংশ কেটে রাখে। রসিদে কী দেখবেন আর কত কাটে, তা পড়ুন <a href="/bn/guides/how-to-buy-gold-in-bangladesh/">বাংলাদেশে Gold কেনার নিয়ম</a> পাতায়।</p>
<h2>রেকর্ডের সর্বশেষ দাম: প্রতি গ্রাম ও প্রতি আনা</h2>
<p>{_day(last["effective"], True)} থেকে কার্যকর দাম, ১ ভরি = ১১.৬৬৪ গ্রাম = ১৬ আনা ধরে হিসাব করা। নিজের গহনার মোট মূল্য দেখতে <a href="/bn/my-gold/">আমার Gold ভল্ট</a> ব্যবহার করুন।</p>
<div class="tbl-wrap"><table class="tbl"><caption>রেকর্ডের সর্বশেষ BAJUS দাম</caption><thead><tr><th scope="col">ধরন</th><th scope="col">প্রতি ভরি</th><th scope="col">প্রতি গ্রাম (হিসাব)</th><th scope="col">প্রতি আনা (হিসাব)</th></tr></thead><tbody>{pg}</tbody></table></div>
<h2>রেকর্ডটি কীভাবে তৈরি</h2>
<p>BAJUS তাদের সব পরিবর্তনের এমন কোনো সংরক্ষণাগার প্রকাশ করে না, যা থেকে প্রতিটি সারির উৎস দেখানো যায়, আর পত্রিকা প্রতিটি খবরে একটি করে পরিবর্তনের কথা লেখে। আমরা {_day(first["effective"], True)} থেকে BAJUS এর প্রতিটি ঘোষণার খবর জাতীয় পত্রিকায় খুঁজে, প্রতিটি খবর খুলে তাতে ছাপা দাম তুলেছি। প্রতিটি সারিতে সেই খবরের লিংক আছে। পত্রিকাগুলোর সংখ্যায় অমিল হলে আগের ও পরের দাম আর প্রতি গ্রামের দামের সাথে কোনটি মেলে তা দেখে ঠিক করেছি; প্রতিটি সারির এমন নোট আছে <a href="/guides/bajus-gold-price-history/">ইংরেজি পাতায়</a>। যে দিনের সারি নেই, সেদিন দাম বদলায়নি। সর্বশেষ যাচাই: {_day(checked, True)}।</p>
<p>BAJUS এর ঘোষণার সাথে কোনো দাম না মিললে <a href="/contact/">যোগাযোগ পাতায়</a> জানান, আমরা যাচাই করে ঠিক করব।</p>
<p class="small muted">Gold Tally International কখনো দামের পূর্বাভাস দেয় না এবং কাউকে কিনতে বা বেচতে বলে না। এখানকার সংখ্যা শুধু তথ্যের জন্য।</p>
</div></section>
<section class="band band-cream2"><div class="wrap two"><div><h2 style="margin-bottom:12px">সাধারণ প্রশ্ন</h2>{faq_html(faqs)}</div>
<div class="prose"><h2 style="margin-bottom:12px">আরও দেখুন</h2>
<ul>
<li><a href="/bn/gold-price/bdt/">বাংলাদেশে আজকের Gold এর দাম</a>: BAJUS এর সর্বশেষ রেট প্রতি ভরি, আনা ও গ্রামে। বাংলায়।</li>
<li><a href="/bn/guides/how-to-buy-gold-in-bangladesh/">বাংলাদেশে Gold কেনার নিয়ম</a>: ভ্যাট, মজুরি, রসিদ আর বিক্রিতে কত কাটে। বাংলায়।</li>
<li><a href="/bn/guides/bringing-gold-to-bangladesh/">বিদেশ থেকে কত Gold আনা যায়</a>: ১০০ গ্রাম গহনা শুল্কমুক্ত, ১১৭ গ্রাম বারে ভরিপ্রতি ৫,০০০ টাকা শুল্ক। বাংলায়।</li>
<li><a href="/bn/guides/zakat-on-gold-explained/">Gold এর যাকাত</a>: সাড়ে সাত ভরি নিসাব আর হিসাবের উদাহরণ। বাংলায়।</li>
<li><a href="/guides/gold-price-history-explained/">Gold price history</a>: ১৯৭১ থেকে ডলারে বিশ্ববাজারের দামের ইতিহাস (ইংরেজিতে)।</li>
<li><a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a>: এই পাতার ইংরেজি সংস্করণ, প্রতিটি সারির নোটসহ।</li>
</ul>
{sources_html(SRC_HIST)}</div></div></section>'''
    title = f"BAJUS এর Gold এর দামের ইতিহাস: {since} থেকে প্রতিটি পরিবর্তন"
    desc = (f"{since} থেকে BAJUS এর প্রতিটি Gold এর দাম পরিবর্তন এক টেবিলে: ২২, ২১, ১৮ ক্যারেট ও সনাতন পদ্ধতি প্রতি ভরি, "
            f"তারিখ, সর্বোচ্চ-সর্বনিম্ন দাম ও খবরের উৎস।")
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "url": DOMAIN + "/bn/guides/bajus-gold-price-history/",
           "inLanguage": "bn", "description": desc, "datePublished": "2026-12-24", "dateModified": checked if checked > "2026-12-24" else "2026-12-24",
           "author": ORG_REF, "publisher": ORG_REF, "isPartOf": {"@id": DOMAIN + "/#website"},
           "isBasedOn": DOMAIN + "/data/bajus-history.csv", "citation": [u for _, u in SRC_HIST]}
    page("/bn/guides/bajus-gold-price-history/", title, desc, body, schema=[art, faq_ld(faqs, "bn")],
         crumbs=[("/bn/gold-price/bdt/", "আজকের Gold এর দাম"), (None, "BAJUS দামের ইতিহাস")], nav="guides", og_type="article",
         priority="0.8", lang="bn", alt_of="/guides/bajus-gold-price-history/")


# Same report list as the English page (each opened by A27 when the row was added); labels name the outlet and date.
SRC_HIST = [
    ("The Report: Gold prices fall again in Bangladesh (১৩ অক্টোবর ২০২৬)", "https://thereport.live/business/gold-prices-fall-again-in-bangladesh/42164"),
    ("bdnews24: Gold price goes up again across Bangladesh (২৯ অক্টোবর ২০২৬)", "https://bdnews24.com/bangladesh/0u5ry6fnlg"),
    ("bdnews24: Gold prices plunge, fall by Tk 10,964 per Bhori in a day (২০ নভেম্বর ২০২৬)", "https://bdnews24.com/business/avhsllim7i"),
    ("The Business Standard: Gold price jumps Tk6,823 per bhori (৫ ডিসেম্বর ২০২৬)", "https://www.tbsnews.net/bangladesh/gold-price-jumps-tk6823-bhori-biggest-single-day-hike-two-months-1623756"),
    ("UNB: Gold prices fall by Tk 4,199 in two rounds after four straight hikes (২ ডিসেম্বর ২০২৬)", "https://unb.com.bd/category/Business/gold-prices-fall-by-tk-4199-in-two-rounds-after-four-straight-hikes/201804"),
    ("ঢাকা ট্রিবিউন: Gold prices rise again after consecutive declines (২২ জুন ২০২৬, BAJUS এর হিসাবে ৭৯ বার)", "https://www.dhakatribune.com/business/413290/gold-prices-rise-again-after-consecutive-declines"),
    ("ডেইলি সান: BAJUS এর ১১ ডিসেম্বর ২০২৬ এর দাম পরিবর্তন (BAJUS এর হিসাবে ১৫৬ বার)", "https://www.daily-sun.com/business/914287"),
    ("Barlekha Today: একই দিনে সকালে বাড়িয়ে দুপুরে কমানো (৪ ডিসেম্বর ২০২৬)", "https://barlekhatoday.com/en/news/bn-20261204-17869"),
    ("bdnews24: Gold prices drop twice in three days (২২ ডিসেম্বর ২০২৬)", "https://bdnews24.com/business/d4densjcw1"),
]

bajus_history_page()
