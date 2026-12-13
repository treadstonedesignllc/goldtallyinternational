"""Charts drawn as plain SVG for A14's graphics (og images and social sets). Our own art only.

bajus_step_svg(): step chart of the BAJUS 22K rate per bhori from src/static/data/bajus-history.json,
with the high, the low and the latest rate labelled. Figures are read from the data file, never typed in.
"""
import json, os
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA = os.path.join(ROOT, "src", "static", "data", "bajus-history.json")
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def bajus_rows():
    d = json.load(open(DATA))
    rows = []
    for r in d["rows"]:
        t = datetime.strptime(r["effective"] + " " + (r.get("time") or "10:00"), "%Y-%m-%d %H:%M")
        rows.append((t, r["k22"], r["effective"]))
    return d, rows


def tk(n):
    return f"Tk {n:,}"


def day(iso):
    y, m, dd = iso.split("-")
    return f"{int(dd)} {MONTHS[int(m) - 1]}"


def bajus_summary():
    d, rows = bajus_rows()
    hi = max(rows, key=lambda r: r[1])
    lo = min(rows, key=lambda r: r[1])
    last = rows[-1]
    return dict(first=rows[0][2], checked=d["checked"], changes=len(rows) - 1, count=len(rows),
                high=hi[1], high_day=hi[2], low=lo[1], low_day=lo[2], last=last[1], last_day=last[2],
                per_gram=round(last[1] / 11.664))


def bajus_step_svg(w=1000, h=560, ink=False, font=1.0, labels=True):
    """Step chart; ink=True for a dark ground, False for cream."""
    d, rows = bajus_rows()
    end = datetime.strptime(d["checked"] + " 23:59", "%Y-%m-%d %H:%M")
    t0 = rows[0][0]
    span = (end - t0).total_seconds()
    vals = [r[1] for r in rows]
    vmin, vmax = min(vals), max(vals)
    pad_v = (vmax - vmin) * 0.12
    lo_v, hi_v = vmin - pad_v, vmax + pad_v
    L, R, T, B = 120 * font, 24, 40 * font, 56 * font
    pw, ph = w - L - R, h - T - B

    def X(t):
        return L + pw * (t - t0).total_seconds() / span

    def Y(v):
        return T + ph * (hi_v - v) / (hi_v - lo_v)

    line = "#C9A24B" if ink else "#8C6A1E"
    txt = "#CFC6B3" if ink else "#5A5246"
    grid = "#3A352B" if ink else "#E2D8C3"
    strong = "#FFFFFF" if ink else "#0F0E0C"
    fs = 20 * font
    pts = []
    for i, (t, v, _) in enumerate(rows):
        x = X(t)
        if i:
            pts.append(f"{x:.1f},{Y(rows[i - 1][1]):.1f}")
        pts.append(f"{x:.1f},{Y(v):.1f}")
    pts.append(f"{X(end):.1f},{Y(rows[-1][1]):.1f}")
    area = f"{L:.1f},{T + ph:.1f} " + " ".join(pts) + f" {X(end):.1f},{T + ph:.1f}"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Inter,sans-serif">']
    # horizontal grid every 10,000
    step = 10000
    g = (int(lo_v) // step + 1) * step
    while g < hi_v:
        y = Y(g)
        out.append(f'<line x1="{L}" x2="{L + pw}" y1="{y:.1f}" y2="{y:.1f}" stroke="{grid}" stroke-width="1.5"/>')
        out.append(f'<text x="{L - 12}" y="{y + fs * 0.35:.1f}" text-anchor="end" font-size="{fs}" fill="{txt}">{g // 1000}k</text>')
        g += step
    # month ticks
    t = datetime(t0.year, t0.month, 1)
    while t < end:  # every month start in the record (A14, 13 Dec: the record now starts 31 Jul)
        t = datetime(t.year + (t.month == 12), t.month % 12 + 1, 1)
        if t0 < t < end:
            x = X(t)
            out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{T}" y2="{T + ph}" stroke="{grid}" stroke-width="1.5" stroke-dasharray="4 6"/>')
            if X(end) - x > fs * 4.2:
                out.append(f'<text x="{x:.1f}" y="{T + ph + fs * 1.6:.1f}" text-anchor="middle" font-size="{fs}" fill="{txt}">1 {MONTHS[t.month - 1]}</text>')
    out.append(f'<text x="{L + pw:.1f}" y="{T + ph + fs * 1.6:.1f}" text-anchor="end" font-size="{fs}" fill="{txt}">{day(d["checked"])}</text>')
    out.append(f'<polygon points="{area}" fill="{line}" fill-opacity=".14"/>')
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{line}" stroke-width="{4 * font:.1f}" stroke-linejoin="round"/>')
    if labels:
        s = bajus_summary()
        hi = next(r for r in rows if r[1] == s["high"])
        lo = next(r for r in rows if r[1] == s["low"])
        last = rows[-1]
        for (t, v, iso), name, dy, anchor in ((hi, "High", -40, "start"), (lo, "Low", 6, "left"), (last, "Latest", 44, "end")):
            x, y = X(t), Y(v)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7 * font:.1f}" fill="{strong}" stroke="{line}" stroke-width="3"/>')
            if name == "Latest":  # sit above every step the label spans, so the line never crosses it
                lw = fs * 1.1 * 0.62 * len(f"{name} {tk(v)}")
                top = min([Y(r[1]) for i, r in enumerate(rows)
                           if X(rows[i + 1][0] if i + 1 < len(rows) else end) >= X(end) - 4 - lw] + [y])
                dy = (top - y) / font - fs * 1.6 / font
            tx = x + 12 if anchor == "start" else (x - 14 if anchor == "left" else X(end) - 4)
            anchor = "end" if anchor == "left" else anchor
            out.append(f'<text x="{tx:.1f}" y="{y + dy * font:.1f}" text-anchor="{anchor}" font-size="{fs * 1.1:.1f}" font-weight="700" fill="{strong}">{name} {tk(v)}</text>')
            out.append(f'<text x="{tx:.1f}" y="{y + dy * font + fs * 1.15:.1f}" text-anchor="{anchor}" font-size="{fs * 0.9:.1f}" fill="{txt}">from {day(iso)}</text>')
    out.append("</svg>")
    return "".join(out)
