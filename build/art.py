"""Custom SVG illustrations for Gold Tally International. Palette: ink, gold family, cream. Motion classes from site.css."""

G_TOP, G_FRONT, G_SIDE, G_EDGE, INK = "#E9CF8C", "#C9A24B", "#9E7A2C", "#F7E6B5", "#0F0E0C"

DEFS = """<defs>
<linearGradient id="{p}gf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D9B460"/><stop offset="1" stop-color="#B38B37"/></linearGradient>
<linearGradient id="{p}gt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4DE9F"/><stop offset="1" stop-color="#D8B566"/></linearGradient>
<linearGradient id="{p}gs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#A8822F"/><stop offset="1" stop-color="#7E5F1F"/></linearGradient>
<radialGradient id="{p}coin" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#F7E3A6"/><stop offset=".55" stop-color="#D2AC55"/><stop offset="1" stop-color="#9E7A2C"/></radialGradient>
<linearGradient id="{p}sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>"""


def bar(p, x, y, w=120, h=30, dx=20, dy=13, mark=""):
    top = f"{x+8},{y} {x+w-8},{y} {x+w-8+dx},{y-dy} {x+8+dx},{y-dy}"
    front = f"{x},{y+h} {x+w},{y+h} {x+w-8},{y} {x+8},{y}"
    side = f"{x+w-8},{y} {x+w-8+dx},{y-dy} {x+w+dx},{y+h-dy} {x+w},{y+h}"
    m = (f'<text x="{x+w/2}" y="{y+h/2+5}" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" '
         f'font-size="13" fill="#7A5A17" opacity=".85">{mark}</text>') if mark else ""
    return (f'<polygon points="{front}" fill="url(#{p}gf)"/><polygon points="{side}" fill="url(#{p}gs)"/>'
            f'<polygon points="{top}" fill="url(#{p}gt)"/><polyline points="{x+8},{y} {x+w-8},{y}" stroke="{G_EDGE}" stroke-width="1.5" fill="none"/>{m}'), [front, side, top]


def coin(p, cx, cy, r, cls="", label=""):
    t = (f'<text x="{cx}" y="{cy+r*0.22}" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" '
         f'font-size="{r*0.62:.1f}" fill="#7A5A17">{label}</text>') if label else ""
    return (f'<g class="{cls}"><ellipse cx="{cx}" cy="{cy+r*0.14}" rx="{r}" ry="{r}" fill="#8A6A26"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{p}coin)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.78}" fill="none" stroke="#F4DE9F" stroke-opacity=".7" stroke-width="1.5"/>{t}</g>')


def shadow(cx, cy, rx, ry=10, o=0.22):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#0F0E0C" opacity="{o}"/>'


def shine_clip(p, polys, w=400, h=300):
    clip = "".join(f'<polygon points="{pt}"/>' for pt in polys)
    return (f'<clipPath id="{p}clip">{clip}</clipPath><g clip-path="url(#{p}clip)">'
            f'<rect class="a-shine" x="0" y="0" width="90" height="{h}" fill="url(#{p}sh)"/></g>')


def svg(p, body, vb="0 0 400 300", label="", cls="anim"):
    role = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="{vb}" {role} xmlns="http://www.w3.org/2000/svg">{DEFS.format(p=p)}{body}</svg>'


def board_art():
    p = "ba"
    parts, polys = [], []
    for (x, y, m) in [(250, 110, "999.9"), (380, 110, ""), (312, 78, "1 kg")]:
        s, pl = bar(p, x, y, mark=m); parts.append(s); polys += pl
    line = ('<polyline class="a-draw" style="--len:420" points="10,120 60,104 100,112 140,82 180,92 220,60 260,70 300,40" '
            'fill="none" stroke="#E4C77F" stroke-width="2.5" stroke-linejoin="round" opacity=".9"/>'
            '<circle class="a-pulse" cx="300" cy="40" r="5" fill="#E4C77F"/>')
    body = shadow(390, 146, 160, 10, .5) + "".join(parts) + shine_clip(p, polys, 520, 160) + line + coin(p, 222, 120, 18, "a-float", "GT")
    return svg(p, body, "0 0 540 160")


def hero_bars():
    p = "hb"
    parts, polys = [], []
    for (x, y, m) in [(70, 210, "999.9"), (196, 210, "999.9"), (133, 174, "1 kg")]:
        s, pl = bar(p, x, y, mark=m); parts.append(s); polys += pl
    body = (shadow(200, 252, 170, 14) + "".join(parts) + shine_clip(p, polys) +
            coin(p, 322, 120, 30, "a-float", "24K") + coin(p, 70, 110, 22, "a-float2", "GT"))
    return svg(p, body, label="Gold bars and coins")


def art_value():
    p = "av"
    chain = "".join(f'<ellipse cx="{60+i*24}" cy="{150+((i%2)*6)+ (i*i)*0.9}" rx="14" ry="9" fill="none" stroke="{"#D8B566" if i%2 else "#B38B37"}" stroke-width="6"/>' for i in range(8))
    tag = ('<g class="a-tilt"><line x1="300" y1="60" x2="300" y2="96" stroke="#0F0E0C" stroke-width="2"/>'
           '<rect x="246" y="96" width="108" height="64" rx="10" fill="#0F0E0C"/>'
           '<circle cx="300" cy="108" r="4" fill="#E4C77F"/>'
           '<text x="300" y="140" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="22" fill="#E4C77F">14K</text></g>')
    s, pl = bar(p, 210, 236, 110, 26, mark="585")
    return svg(p, shadow(200, 270, 160, 12) + chain + s + shine_clip(p, pl) + tag + coin(p, 92, 232, 26, "a-float", "GT"), label="Gold chain with a price tag")


def art_convert():
    p = "ac"
    body = (shadow(200, 262, 150, 12) +
            '<rect x="70" y="200" width="260" height="14" rx="7" fill="#0F0E0C"/>'
            '<polygon points="200,214 180,256 220,256" fill="#0F0E0C"/>' +
            '<g class="a-float"><rect x="86" y="150" width="88" height="50" rx="10" fill="url(#acgf)"/>'
            '<text x="130" y="183" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="20" fill="#5E4512">1 tola</text></g>'
            '<g class="a-float2"><rect x="226" y="150" width="88" height="50" rx="10" fill="#0F0E0C"/>'
            '<text x="270" y="183" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="19" fill="#E4C77F">11.66 g</text></g>'
            '<path d="M150 104 C 180 70, 220 70, 250 104" fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linecap="round"/>'
            '<polygon points="250,104 238,92 256,90" fill="#0F0E0C"/>'
            + coin(p, 200, 60, 20, "a-spin", ""))
    return svg(p, body, label="Balance comparing a tola and grams")


def art_jewel():
    p = "aj"
    body = (shadow(170, 262, 120, 12) +
            '<g class="a-float"><ellipse cx="170" cy="190" rx="78" ry="70" fill="none" stroke="url(#ajgf)" stroke-width="18"/>'
            '<ellipse cx="170" cy="190" rx="78" ry="70" fill="none" stroke="#F4DE9F" stroke-width="2" opacity=".7"/>'
            '<polygon points="140,118 200,118 214,100 170,70 126,100" fill="#F6F1E6" stroke="#0F0E0C" stroke-width="3" stroke-linejoin="round"/>'
            '<polyline points="126,100 214,100" stroke="#0F0E0C" stroke-width="2.5" fill="none"/>'
            '<polyline points="150,100 170,70 190,100 170,118 150,100" stroke="#0F0E0C" stroke-width="1.6" fill="none"/></g>'
            '<g transform="rotate(6 320 150)"><rect x="262" y="70" width="112" height="170" rx="8" fill="#FFFCF6" stroke="#0F0E0C" stroke-width="3"/>'
            '<rect x="276" y="88" width="60" height="8" rx="4" fill="#0F0E0C"/>'
            + "".join(f'<rect x="276" y="{112+i*24}" width="{84 - (i%2)*24}" height="6" rx="3" fill="#C9A24B"/>' for i in range(4)) +
            '<rect x="276" y="212" width="84" height="12" rx="4" fill="#0F0E0C"/></g>')
    return svg(p, body, label="Gold ring beside an itemised bill")


def art_zakat():
    p = "az"
    body = (shadow(200, 268, 150, 12) +
            '<rect x="194" y="70" width="12" height="190" rx="5" fill="#0F0E0C"/>'
            '<rect x="140" y="252" width="120" height="14" rx="7" fill="#0F0E0C"/>'
            '<circle cx="200" cy="64" r="12" fill="#C9A24B" stroke="#0F0E0C" stroke-width="3"/>'
            '<g class="a-tilt" style="transform-origin:200px 86px"><rect x="74" y="82" width="252" height="9" rx="4.5" fill="#0F0E0C"/>'
            '<path d="M90 90 L60 170 M90 90 L120 170 M310 90 L280 170 M310 90 L340 170" stroke="#0F0E0C" stroke-width="2.5"/>'
            '<path d="M54 170 Q90 204 126 170 Z" fill="#0F0E0C"/><path d="M274 170 Q310 204 346 170 Z" fill="#0F0E0C"/>'
            + coin(p, 80, 152, 14) + coin(p, 102, 156, 14) + coin(p, 91, 136, 14) +
            '<text x="310" y="162" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="22" fill="#9E7A2C">85 g</text></g>'
            '<g class="a-float"><rect x="292" y="210" width="82" height="40" rx="10" fill="#C9A24B"/>'
            '<text x="333" y="237" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="20" fill="#0F0E0C">2.5%</text></g>')
    return svg(p, body, label="Balance weighing gold against the nisab")


def art_karat(mark="750"):
    p = "ak"
    rows = [("24K", 1.0), ("22K", .9167), ("18K", .75), ("14K", .585)]
    bars = "".join(
        f'<text x="196" y="{96+i*44}" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="17" fill="#0F0E0C">{k}</text>'
        f'<rect x="240" y="{80+i*44}" width="130" height="20" rx="6" fill="#E2D5B8"/>'
        f'<rect x="240" y="{80+i*44}" width="{130*v:.1f}" height="20" rx="6" fill="url(#akgf)"/>' for i, (k, v) in enumerate(rows))
    stamp = (f'<g class="a-float"><rect x="34" y="96" width="132" height="110" rx="20" fill="#0F0E0C"/>'
             '<rect x="46" y="108" width="108" height="86" rx="12" fill="none" stroke="#C9A24B" stroke-width="2.5"/>'
             f'<text x="100" y="165" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="40" fill="#E4C77F">{mark}</text></g>')
    return svg(p, shadow(100, 240, 70, 9) + stamp + bars, label="Hallmark stamp and purity bars")


def art_compare():
    p = "ad"
    sky = ('<path d="M20 250 V190 h22 v-30 h16 v30 h14 v-56 h20 v56 h10 V120 l8 -60 l8 60 V250 Z" fill="#0F0E0C"/>'
           '<path d="M118 250 V60 l6 -40 l6 40 V250 Z" fill="#0F0E0C"/>'
           '<path d="M138 250 V170 h24 v-24 h18 v104 Z" fill="#0F0E0C"/>')
    globe = ('<g class="a-float"><circle cx="300" cy="150" r="74" fill="url(#adgf)"/>'
             '<ellipse cx="300" cy="150" rx="74" ry="26" fill="none" stroke="#7E5F1F" stroke-width="2"/>'
             '<ellipse cx="300" cy="150" rx="30" ry="74" fill="none" stroke="#7E5F1F" stroke-width="2"/>'
             '<line x1="226" y1="150" x2="374" y2="150" stroke="#7E5F1F" stroke-width="2"/></g>')
    arrows = ('<path d="M190 120 H 236" stroke="#0F0E0C" stroke-width="4" stroke-linecap="round"/><polygon points="240,120 228,112 228,128" fill="#0F0E0C"/>'
              '<path d="M240 184 H 196" stroke="#C9A24B" stroke-width="4" stroke-linecap="round"/><polygon points="190,184 202,176 202,192" fill="#C9A24B"/>')
    return svg(p, shadow(200, 262, 180, 10, .18) + sky + globe + arrows + '<rect x="0" y="250" width="400" height="6" fill="#0F0E0C"/>', label="City skyline and globe compared")


def art_save():
    p = "as"
    stack = "".join(coin(p, 150, 226 - i * 13, 34) for i in range(6))
    jar = ('<rect x="212" y="110" width="124" height="148" rx="22" fill="#FFFCF6" stroke="#0F0E0C" stroke-width="4"/>'
           '<rect x="226" y="92" width="96" height="22" rx="6" fill="#0F0E0C"/>'
           '<rect x="226" y="180" width="96" height="66" rx="10" fill="url(#asgf)"/>'
           '<text x="274" y="221" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="20" fill="#5E4512">100 g</text>')
    drop = coin(p, 274, 60, 15, "a-rise", "")
    cal = ('<g transform="rotate(-8 70 120)"><rect x="30" y="80" width="80" height="78" rx="10" fill="#0F0E0C"/>'
           '<rect x="30" y="80" width="80" height="22" rx="10" fill="#C9A24B"/>'
           + "".join(f'<rect x="{40+(i%4)*17}" y="{112+(i//4)*14}" width="10" height="8" rx="2" fill="#E4C77F" opacity="{.4 if i>6 else 1}"/>' for i in range(12)) + '</g>')
    return svg(p, shadow(220, 262, 160, 12) + stack + jar + drop + cal, label="Coins growing in a savings jar")


def art_date():
    """Calendar page with a marked day beside a price line (A29, gold price on a date tool)."""
    p = "ad"
    cal = ('<rect x="40" y="70" width="170" height="170" rx="18" fill="#FFFCF6" stroke="#0F0E0C" stroke-width="4"/>'
           '<rect x="40" y="70" width="170" height="42" rx="18" fill="#0F0E0C"/><rect x="40" y="96" width="170" height="16" fill="#0F0E0C"/>'
           '<rect x="76" y="54" width="10" height="32" rx="5" fill="#C9A24B"/><rect x="164" y="54" width="10" height="32" rx="5" fill="#C9A24B"/>'
           + "".join(f'<rect x="{56+(i%5)*30}" y="{126+(i//5)*28}" width="20" height="16" rx="4" fill="{"#C9A24B" if i == 8 else "#E4C77F"}" opacity="{1 if i == 8 else .45}"/>' for i in range(20)))
    ring = '<circle cx="156" cy="160" r="20" fill="none" stroke="#0F0E0C" stroke-width="4"/>'
    line = ('<polyline class="a-draw" style="--len:300" points="236,200 262,178 288,188 314,140 340,152 366,110" fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
            '<circle class="a-pulse" cx="314" cy="140" r="8" fill="#C9A24B" stroke="#0F0E0C" stroke-width="3"/>')
    return svg(p, shadow(200, 262, 180, 10) + cal + ring + line + '<rect x="230" y="250" width="150" height="4" fill="#0F0E0C"/>', label="Calendar with one day marked beside a gold price line")


def art_price():
    p = "ap"
    bars_ = "".join(f'<rect x="{40+i*30}" y="{250-h}" width="18" height="{h}" rx="4" fill="{"#C9A24B" if i%3 else "#0F0E0C"}" opacity=".9"/>'
                    for i, h in enumerate([60, 80, 70, 110, 96, 130, 120, 150, 140, 170, 162]))
    line = ('<polyline class="a-draw" style="--len:520" points="49,170 79,150 109,160 139,118 169,132 199,96 229,104 259,74 289,84 319,52 349,60" '
            'fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
            '<circle class="a-pulse" cx="349" cy="60" r="8" fill="#C9A24B" stroke="#0F0E0C" stroke-width="3"/>')
    return svg(p, '<rect x="30" y="250" width="350" height="4" fill="#0F0E0C"/>' + bars_ + line, label="Gold price chart")


def art_guide(kind):
    """Small emblems for guide cards, drawn on an ink ground."""
    p = "g" + kind[:3]
    k = {
        "chain": "".join(f'<ellipse cx="{70+i*30}" cy="{100+(i%2)*8}" rx="17" ry="11" fill="none" stroke="{"#E4C77F" if i%2 else "#C9A24B"}" stroke-width="7"/>' for i in range(9)),
        "karat": "".join(f'<rect x="{90+i*120}" y="{180-h}" width="90" height="{h}" rx="8" fill="url(#{p}gf)"/><text x="{135+i*120}" y="200" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="22" fill="#E4C77F">{t}</text>' for i, (h, t) in enumerate([(110, "22K"), (120, "24K")])),
        "mark": '<rect x="120" y="50" width="160" height="110" rx="18" fill="none" stroke="#C9A24B" stroke-width="4"/><text x="200" y="128" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="56" fill="#E4C77F">916</text>',
        "tola": '<rect x="70" y="80" width="110" height="64" rx="12" fill="url(#gtolgf)"/><text x="125" y="120" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="22" fill="#5E4512">1 tola</text><text x="200" y="122" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="30" fill="#C9A24B">=</text><text x="290" y="124" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="30" fill="#E4C77F">11.66 g</text>',
        "bill": '<rect x="140" y="30" width="120" height="160" rx="10" fill="#FFFCF6"/>' + "".join(f'<rect x="158" y="{54+i*24}" width="{84-(i%2)*30}" height="7" rx="3" fill="#C9A24B"/>' for i in range(5)) + '<rect x="158" y="166" width="84" height="12" rx="4" fill="#0F0E0C"/>',
        "zakat": '<text x="200" y="135" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="76" fill="#E4C77F">2.5%</text><rect x="110" y="160" width="180" height="6" rx="3" fill="#C9A24B"/>',
        "dubai": '<path d="M80 200 V150 h20 v-30 h18 v80 Z M130 200 V60 l8 -40 l8 40 V200 Z M158 200 V130 h26 v70 Z" fill="#C9A24B"/><circle cx="280" cy="120" r="56" fill="none" stroke="#E4C77F" stroke-width="4"/><ellipse cx="280" cy="120" rx="22" ry="56" fill="none" stroke="#E4C77F" stroke-width="3"/><line x1="224" y1="120" x2="336" y2="120" stroke="#E4C77F" stroke-width="3"/>',
        "sell": '<rect x="90" y="150" width="220" height="10" rx="5" fill="#C9A24B"/><rect x="170" y="110" width="60" height="40" rx="6" fill="url(#gselgf)"/><rect x="130" y="160" width="140" height="40" rx="8" fill="#E4C77F"/><text x="200" y="188" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="20" fill="#0F0E0C">10.00 g</text>',
    }[kind]
    return svg(p, k, "0 0 400 225", cls="")


# 30x30 line icons for the tool grid, drawn in gold on ink tiles
ICONS = {
    "price": '<polyline points="3,22 10,14 15,18 26,6" fill="none" stroke="#E4C77F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="19,6 26,6 26,13" fill="none" stroke="#E4C77F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>',
    "value": '<polygon points="4,22 26,22 22,12 8,12" fill="#C9A24B"/><polygon points="8,12 22,12 20,6 10,6" fill="#E4C77F"/>',
    "convert": '<path d="M5 10h18l-4-4M25 20H7l4 4" fill="none" stroke="#E4C77F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>',
    "jewel": '<circle cx="15" cy="18" r="8" fill="none" stroke="#C9A24B" stroke-width="3"/><polygon points="11,8 19,8 21,5 15,1 9,5" fill="#E4C77F"/>',
    "zakat": '<path d="M15 4v22M6 9h18M9 9l-4 9h8zM21 9l-4 9h8z" fill="none" stroke="#E4C77F" stroke-width="2.2" stroke-linejoin="round"/><rect x="10" y="25" width="10" height="2.6" rx="1.3" fill="#C9A24B"/>',
    "karat": '<rect x="4" y="7" width="22" height="16" rx="4" fill="none" stroke="#E4C77F" stroke-width="2.4"/><text x="15" y="19.5" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="9.5" fill="#C9A24B">750</text>',
    "compare": '<path d="M5 26V14h4v-4h3v16M14 26V4l2-2 2 2v22" fill="#C9A24B"/><circle cx="24" cy="16" r="5" fill="none" stroke="#E4C77F" stroke-width="2.2"/>',
    "date": '<rect x="4" y="6" width="22" height="20" rx="4" fill="none" stroke="#E4C77F" stroke-width="2.4"/><rect x="4" y="6" width="22" height="6" rx="3" fill="#E4C77F"/><rect x="9" y="3" width="2.6" height="6" rx="1.3" fill="#C9A24B"/><rect x="18.4" y="3" width="2.6" height="6" rx="1.3" fill="#C9A24B"/><rect x="15" y="16" width="6" height="6" rx="1.5" fill="#C9A24B"/>',
    "save": '<rect x="7" y="9" width="16" height="17" rx="4" fill="none" stroke="#E4C77F" stroke-width="2.4"/><rect x="9" y="5" width="12" height="4" rx="1.5" fill="#E4C77F"/><rect x="10" y="17" width="10" height="6" rx="2" fill="#C9A24B"/>',
}


def icon(name):
    return f'<svg viewBox="0 0 30 30" aria-hidden="true">{ICONS[name]}</svg>'


LOGO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#C9A24B"/>'
        '<text x="20" y="29.5" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="27" fill="#0F0E0C">G</text></svg>')
