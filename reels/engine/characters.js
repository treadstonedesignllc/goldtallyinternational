/* Gold Tally reels: original cast, settings, props and emotes, drawn in SVG.
   Every function returns an SVG string; render(t) redraws the parts that move (eyes, mouths, arms, emotes). */
const CAST = {
  tally: { kind: "coin", name: "Tally" },
  mira:  { kind: "human", name: "Mira",  skin: "#C68A5E", skin2: "#A96F47", hair: "#2B1A12", top: "#1F6F66", top2: "#17544D", style: "bun", jewel: true },
  dev:   { kind: "human", name: "Dev",   skin: "#9A6440", skin2: "#7E4F31", hair: "#1A1210", top: "#2D3E6B", top2: "#22305A", style: "short", beard: true },
  karim: { kind: "human", name: "Karim", skin: "#B98058", skin2: "#9A6742", hair: "#BDB6AA", top: "#6E2431", top2: "#541A25", style: "bald", glasses: true, moustache: true, apron: true },
  aisha: { kind: "human", name: "Aisha", skin: "#E0B08A", skin2: "#C69270", hair: "#4A2C1E", top: "#8A5A9E", top2: "#6E4580", style: "long", jewel: true },
  leo:   { kind: "human", name: "Leo",   skin: "#8A5A3C", skin2: "#70462D", hair: "#15100C", top: "#D8433A", top2: "#B5352D", style: "short", singlet: true },
  ada:   { kind: "human", name: "Dr. Ada", skin: "#EBC6A6", skin2: "#D3A887", hair: "#5B4636", top: "#F4F4F2", top2: "#DCDCD8", style: "bun", glasses: true, coat: true },
  omar:  { kind: "human", name: "Omar",  skin: "#B9835C", skin2: "#9C6A47", hair: "#221812", top: "#2F6B4F", top2: "#24553F", style: "short", beard: true },
  yuki:  { kind: "human", name: "Yuki",  skin: "#F1D2B6", skin2: "#DDB896", hair: "#141012", top: "#3B4A8C", top2: "#2E3B72", style: "long" },
  miner: { kind: "human", name: "Miner", skin: "#E8B996", skin2: "#CF9C78", hair: "#5A3E2A", top: "#B9824A", top2: "#9A6A3A", style: "short", beard: true, hat: true, braces: true },
  sam:   { kind: "human", name: "Sam",   skin: "#F0C8A8", skin2: "#D9AC8A", hair: "#7A4E2A", top: "#C9A24B", top2: "#A8853A", style: "curly" }
};

/* ---------- faces ---------- */
function brows(expr, lx, rx, y) {
  const d = { happy: [-4, -4, 0], worried: [8, 8, 1], surprised: [-16, -16, 0], thinking: [-12, 2, 0], sad: [6, 6, 1], angry: [6, 6, -1], confident: [-6, 0, 0], neutral: [0, 0, 0] }[expr] || [0, 0, 0];
  const tilt = d[2] * 9;
  return `<path d="M${lx - 26} ${y + d[0] + tilt} Q${lx} ${y - 8 + d[0]} ${lx + 26} ${y + d[0] - tilt}" stroke="#1B120C" stroke-width="9" fill="none" stroke-linecap="round"/>` +
         `<path d="M${rx - 26} ${y + d[1] - tilt} Q${rx} ${y - 8 + d[1]} ${rx + 26} ${y + d[1] + tilt}" stroke="#1B120C" stroke-width="9" fill="none" stroke-linecap="round"/>`;
}
function eyes(expr, lx, rx, y, blink, look, big) {
  const r = (expr === "surprised" ? 15 : 12) * (big || 1);
  const ry = Math.max(1.5, r * (1 - blink));
  const lxo = look || 0, lyo = expr === "thinking" ? -6 : 0;
  const one = (x) => blink > .85
    ? `<path d="M${x - r} ${y} Q${x} ${y + 6} ${x + r} ${y}" stroke="#1B120C" stroke-width="7" fill="none" stroke-linecap="round"/>`
    : `<ellipse cx="${x}" cy="${y}" rx="${r * 1.25}" ry="${ry * 1.25}" fill="#fff"/><ellipse cx="${x + lxo}" cy="${y + lyo}" rx="${r * .78}" ry="${ry * .78}" fill="#1B120C"/><circle cx="${x + lxo + r * .3}" cy="${y + lyo - r * .3}" r="${r * .25}" fill="#fff"/>`;
  return one(lx) + one(rx);
}
function mouth(expr, cx, cy, open, w) {
  w = w || 34;
  if (open > .12) {
    const h = 6 + open * 30;
    return `<path d="M${cx - w * .8} ${cy - 4} Q${cx} ${cy - 10} ${cx + w * .8} ${cy - 4} Q${cx + w * .7} ${cy + h} ${cx} ${cy + h + 4} Q${cx - w * .7} ${cy + h} ${cx - w * .8} ${cy - 4}Z" fill="#5A1E1E"/><path d="M${cx - w * .45} ${cy + h * .8} Q${cx} ${cy + h * .45} ${cx + w * .45} ${cy + h * .8}" fill="#E86A6A"/>`;
  }
  switch (expr) {
    case "happy": case "confident": return `<path d="M${cx - w} ${cy - 6} Q${cx} ${cy + 26} ${cx + w} ${cy - 6}" stroke="#1B120C" stroke-width="8" fill="${expr === "happy" ? "#5A1E1E" : "none"}" stroke-linecap="round"/>`;
    case "surprised": return `<ellipse cx="${cx}" cy="${cy + 6}" rx="14" ry="18" fill="#5A1E1E"/>`;
    case "worried": return `<path d="M${cx - w * .8} ${cy + 6} Q${cx - w * .4} ${cy - 4} ${cx} ${cy + 4} Q${cx + w * .4} ${cy + 12} ${cx + w * .8} ${cy + 2}" stroke="#1B120C" stroke-width="7" fill="none" stroke-linecap="round"/>`;
    case "sad": case "angry": return `<path d="M${cx - w * .8} ${cy + 10} Q${cx} ${cy - 10} ${cx + w * .8} ${cy + 10}" stroke="#1B120C" stroke-width="8" fill="none" stroke-linecap="round"/>`;
    case "thinking": return `<path d="M${cx - w * .6} ${cy + 4} L${cx + w * .6} ${cy}" stroke="#1B120C" stroke-width="8" stroke-linecap="round"/>`;
    default: return `<path d="M${cx - w * .7} ${cy} Q${cx} ${cy + 12} ${cx + w * .7} ${cy}" stroke="#1B120C" stroke-width="8" fill="none" stroke-linecap="round"/>`;
  }
}

/* ---------- arms ---------- */
function arm(side, pose, c, t, wave) {
  // side: -1 left, 1 right; shoulder at (200 + side*118, 372)
  const sx = 200 + side * 118, sy = 372;
  let ex, ey, hx, hy;
  switch (pose) {
    case "point": if (side === 1) { ex = sx + 70; ey = sy - 30; hx = sx + 150; hy = sy - 90; } else return ""; break;
    case "wave": if (side === 1) { const a = Math.sin(t * 9) * 18; ex = sx + 60; ey = sy - 60; hx = sx + 70 + a; hy = sy - 170; } else return ""; break;
    case "shrug": ex = sx + side * 70; ey = sy + 30; hx = sx + side * 110; hy = sy - 40; break;
    case "hold": ex = sx + side * 30; ey = sy + 90; hx = 200 + side * 38; hy = sy + 60; break;
    case "think": if (side === 1) { ex = sx + 30; ey = sy + 70; hx = 232; hy = 300; } else return ""; break;
    case "cheer": ex = sx + side * 60; ey = sy - 70; hx = sx + side * 80; hy = sy - 190 + Math.sin(t * 8) * 8; break;
    case "explain": if (side === 1) { ex = sx + 40; ey = sy + 80; hx = sx + 60 + Math.sin(t * 5.2) * 26; hy = sy + 10 + Math.cos(t * 4.1) * 28; } else { ex = sx - 30; ey = sy + 90; hx = sx - 20 + Math.sin(t * 3.7 + 1) * 14; hy = sy + 60 + Math.cos(t * 3.1) * 12; } break;
    default: return "";
  }
  return `<path d="M${sx} ${sy} Q${ex} ${ey} ${hx} ${hy}" stroke="${c.top2}" stroke-width="44" fill="none" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="25" fill="${c.skin}"/>` + (pose === "point" ? `<path d="M${hx + 8} ${hy - 8} l34 -20" stroke="${c.skin}" stroke-width="16" stroke-linecap="round"/>` : "");
}

/* ---------- hair ---------- */
function hairBack(c) {
  if (c.style === "long") return `<path d="M108 210 Q100 120 200 96 Q300 120 292 210 L300 360 Q200 390 100 360Z" fill="${c.hair}"/>`;
  if (c.style === "bun") return `<circle cx="200" cy="92" r="46" fill="${c.hair}"/>`;
  return "";
}
function hairFront(c) {
  switch (c.style) {
    case "bun": case "long": return `<path d="M110 200 Q112 118 200 108 Q290 116 292 200 Q262 150 210 150 Q160 150 132 178 Q118 190 110 200Z" fill="${c.hair}"/>`;
    case "short": return `<path d="M112 196 Q110 108 200 102 Q292 106 290 196 Q280 150 250 140 Q200 128 150 142 Q120 152 112 196Z" fill="${c.hair}"/>`;
    case "curly": return `<g fill="${c.hair}">${[[130, 150], [160, 122], [200, 112], [240, 122], [270, 150], [118, 186], [284, 186]].map(p => `<circle cx="${p[0]}" cy="${p[1]}" r="34"/>`).join("")}</g>`;
    case "bald": return `<path d="M112 222 Q108 180 124 168 L128 230Z M288 222 Q292 180 276 168 L272 230Z" fill="${c.hair}"/>`;
  }
  return "";
}

/* ---------- people ---------- */
function human(id, o) {
  const c = CAST[id];
  const { expr = "neutral", blink = 0, open = 0, pose = "idle", t = 0, look = 0, tilt = 0 } = o;
  const body = `<path d="M50 520 C50 420 100 362 200 362 C300 362 350 420 350 520Z" fill="${c.top}"/>` +
    (c.apron ? `<path d="M140 380 L260 380 L282 520 L118 520Z" fill="#2B2420"/><path d="M150 380 L120 362 M250 380 L280 362" stroke="#2B2420" stroke-width="10"/>` : "") +
    `<path d="M160 362 L200 412 L240 362" fill="${c.top2}"/>`;
  const coat = c.coat ? `<path d="M168 366 L200 470 L232 366" fill="#5C86C4"/><path d="M160 364 L200 470 L148 520 L118 520 L132 400Z M240 364 L200 470 L252 520 L282 520 L268 400Z" fill="#E6E6E2"/><rect x="262" y="440" width="44" height="34" rx="6" fill="none" stroke="#C9C9C4" stroke-width="5"/><path d="M272 440 l0 -14" stroke="#3E6FB5" stroke-width="6"/>` : "";
  const singlet = c.singlet ? `<path d="M120 380 Q200 360 280 380 L262 520 L138 520Z" fill="${c.top}"/><path d="M150 372 Q200 420 250 372" stroke="#F4F1E8" stroke-width="10" fill="none"/><rect x="168" y="440" width="64" height="44" rx="6" fill="#F4F1E8"/><text x="200" y="472" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#1B120C">7</text>` : "";
  const medal = o.medal ? `<path d="M164 360 L200 448 L236 360" stroke="#2B5CB8" stroke-width="16" fill="none"/><path d="M178 360 L200 420 L222 360" stroke="#E5443B" stroke-width="7" fill="none"/><circle cx="200" cy="462" r="38" fill="#B07D22"/><circle cx="200" cy="458" r="36" fill="#F0C75A" stroke="#A8761C" stroke-width="4"/><circle cx="200" cy="458" r="24" fill="none" stroke="#FFF2C4" stroke-width="3" opacity=".7"/>` : "";
  const jewel = c.jewel ? `<path d="M150 372 Q200 430 250 372" stroke="#E9C46A" stroke-width="7" fill="none"/><circle cx="200" cy="418" r="11" fill="#F0D48A" stroke="#B8862B" stroke-width="3"/>` : "";
  const neck = `<rect x="174" y="292" width="52" height="80" rx="20" fill="${c.skin2}"/>`;
  const head = `<ellipse cx="112" cy="222" rx="18" ry="26" fill="${c.skin2}"/><ellipse cx="288" cy="222" rx="18" ry="26" fill="${c.skin2}"/>` +
    (c.jewel ? `<circle cx="110" cy="252" r="9" fill="#F0D48A"/><circle cx="290" cy="252" r="9" fill="#F0D48A"/>` : "") +
    `<ellipse cx="200" cy="210" rx="90" ry="104" fill="${c.skin}"/>` +
    `<ellipse cx="148" cy="248" rx="16" ry="9" fill="#E07B6A" opacity="${expr === "happy" ? .45 : .2}"/><ellipse cx="252" cy="248" rx="16" ry="9" fill="#E07B6A" opacity="${expr === "happy" ? .45 : .2}"/>` +
    (c.beard ? `<path d="M118 232 Q122 300 200 318 Q278 300 282 232 Q270 280 200 290 Q130 280 118 232Z" fill="${c.hair}" opacity=".9"/>` : "") +
    eyes(expr, 165, 235, 208, blink, look) + brows(expr, 165, 235, 172) +
    `<path d="M200 220 Q188 246 196 250" stroke="${c.skin2}" stroke-width="6" fill="none" stroke-linecap="round"/>` +
    (c.moustache ? `<path d="M164 262 Q200 248 236 262 Q220 272 200 266 Q180 272 164 262Z" fill="${c.hair}"/>` : "") +
    mouth(expr, 200, 274, open) +
    (c.glasses ? `<g fill="none" stroke="#1B120C" stroke-width="5"><circle cx="165" cy="208" r="28"/><circle cx="235" cy="208" r="28"/><path d="M193 208 L207 208"/></g>` : "");
  const T = `rotate(${tilt} 200 300)`;
  return `<svg viewBox="0 0 400 520" xmlns="http://www.w3.org/2000/svg"><g transform="${T}">${hairBack(c)}</g>${body}${c.braces ? `<path d="M150 372 L160 520 M250 372 L240 520" stroke="#3A2C20" stroke-width="14"/>` : ""}${coat}${singlet}${jewel}${medal}${arm(-1, pose, c, t)}${neck}<g transform="${T}">${head}${hairFront(c)}${c.hat ? `<ellipse cx="200" cy="132" rx="150" ry="26" fill="#5A4636"/><path d="M118 132 Q118 52 200 48 Q282 52 282 132Z" fill="#6E5844"/><path d="M120 118 Q200 104 280 118" stroke="#3A2C20" stroke-width="12" fill="none"/>` : ""}</g>${arm(1, pose, c, t)}</svg>`;
}

/* ---------- Tally, the coin mascot ---------- */
/* ---------- TALLY: the series' main character (locked design, see reels/CHARACTER.md) ---------- */
const TALLY = { gold: "#F0C75A", goldL: "#FFF0B8", goldD: "#B07D22", edge: "#8A5E12", edgeD: "#5E3F0A", scarf: "#1F3A68", scarfD: "#152A4E", trim: "#F0C75A", glove: "#FFFFFF", line: "#2A2118", shoe: "#1F3A68" };
function tallyArm(x0, y0, x1, y1, cx, cy) {
  const T = TALLY;
  return `<path d="M${x0} ${y0} Q${cx} ${cy} ${x1} ${y1}" stroke="${T.line}" stroke-width="15" fill="none" stroke-linecap="round"/>` +
    `<circle cx="${x1}" cy="${y1}" r="24" fill="${T.glove}" stroke="${T.line}" stroke-width="5"/><path d="M${x1 - 10} ${y1 - 18} q10 -8 20 0" stroke="${T.line}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".5"/>`;
}
/* silver: 0..1 blends Tally's gold body towards plain silver (used on "without relativity, gold would look like silver") */
function mixHex(a, b, q) { const p = (h) => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); const A = p(a), B = p(b); return "#" + A.map((v, k) => Math.round(v + (B[k] - v) * q).toString(16).padStart(2, "0")).join(""); }
const SILVER = { gold: "#C9CED6", goldL: "#FFFFFF", goldD: "#7D848E", edge: "#5E646E", edgeD: "#3A3F47", ring: "#8A929E", hi: "#F2F4F7" };
function coin(o) {
  const { expr = "happy", blink = 0, open = 0, pose = "idle", t = 0, look = 0, tilt = 0, silver = 0 } = o;
  const sv = Math.max(0, Math.min(1, silver));
  const T = sv > 0 ? Object.assign({}, TALLY, { gold: mixHex(TALLY.gold, SILVER.gold, sv), goldL: mixHex(TALLY.goldL, SILVER.goldL, sv), goldD: mixHex(TALLY.goldD, SILVER.goldD, sv), edge: mixHex(TALLY.edge, SILVER.edge, sv), edgeD: mixHex(TALLY.edgeD, SILVER.edgeD, sv) }) : TALLY;
  const G = sv > 0 ? "s" : "", RING = mixHex("#C99A3A", SILVER.ring, sv), HI = mixHex("#FFE7A0", SILVER.hi, sv), w = Math.sin(t * 9) * 14, sw = Math.sin(t * 3.1) * 10;
  const L = {
    idle: tallyArm(64, 290, 36, 386, 26, 336), point: tallyArm(64, 290, 36, 386, 26, 336), hold: tallyArm(64, 290, 36, 386, 26, 336),
    wave: tallyArm(64, 290, 36, 386, 26, 336), think: tallyArm(64, 290, 36, 386, 26, 336),
    cheer: tallyArm(66, 250, 40, 112, 26, 180), shrug: tallyArm(66, 262, 26, 182, 14, 246),
    explain: tallyArm(66, 280, 14, 300 + sw, 30, 320)
  };
  const R = {
    idle: tallyArm(336, 290, 364, 386, 374, 336), point: tallyArm(336, 268, 414, 182, 396, 246) + `<path d="M426 170 l24 -24" stroke="${T.glove}" stroke-width="14" stroke-linecap="round"/><path d="M426 170 l24 -24" stroke="${T.line}" stroke-width="4" stroke-linecap="round" opacity=".35"/>`,
    wave: tallyArm(336, 258, 370 + w, 128, 384, 196), cheer: tallyArm(334, 250, 360, 112, 374, 180), shrug: tallyArm(334, 262, 374, 182, 386, 246),
    think: tallyArm(330, 300, 262, 304, 300, 340), hold: tallyArm(336, 290, 392, 330, 384, 312), explain: tallyArm(334, 280, 386, 300 - sw, 370, 320)
  };
  const shine = 0.35 + 0.25 * Math.sin(t * 2.2);
  const tail = `<path d="M290 398 Q340 404 ${372 + sw} ${446 + sw * .5} L${398 + sw} ${428 + sw * .5} Q360 386 306 382Z" fill="${T.scarf}"/><path d="M${372 + sw} ${446 + sw * .5} L${398 + sw} ${428 + sw * .5}" stroke="${T.trim}" stroke-width="7" stroke-linecap="round"/><path d="M296 404 Q330 430 ${340 + sw * .6} 474 L${362 + sw * .6} 470 Q350 420 310 392Z" fill="${T.scarfD}"/><path d="M${340 + sw * .6} 474 L${362 + sw * .6} 470" stroke="${T.trim}" stroke-width="7" stroke-linecap="round"/>`;
  return `<svg viewBox="-20 0 460 530" xmlns="http://www.w3.org/2000/svg"><defs>` +
    `<radialGradient id="tg${G}" cx=".36" cy=".3" r=".78"><stop offset="0" stop-color="${T.goldL}"/><stop offset=".48" stop-color="${T.gold}"/><stop offset="1" stop-color="${T.goldD}"/></radialGradient>` +
    `<linearGradient id="te${G}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${T.edge}"/><stop offset="1" stop-color="${T.edgeD}"/></linearGradient></defs>` +
    `<ellipse cx="200" cy="514" rx="120" ry="12" fill="#000" opacity=".28"/>` +
    `<path d="M168 410 L160 488 M232 410 L240 488" stroke="${T.line}" stroke-width="16" stroke-linecap="round"/>` +
    `<path d="M118 498 Q120 476 160 478 L176 480 Q182 506 164 510 L124 510Q116 508 118 498Z" fill="${T.shoe}"/><path d="M118 506 L178 506" stroke="${T.trim}" stroke-width="7" stroke-linecap="round"/>` +
    `<path d="M282 498 Q280 476 240 478 L224 480 Q218 506 236 510 L276 510Q284 508 282 498Z" fill="${T.shoe}"/><path d="M222 506 L282 506" stroke="${T.trim}" stroke-width="7" stroke-linecap="round"/>` +
    `<g transform="rotate(${tilt} 200 300)">` + (L[pose] || L.idle) +
    `<circle cx="212" cy="272" r="150" fill="url(#te${G})"/><circle cx="212" cy="272" r="146" fill="none" stroke="${T.edgeD}" stroke-width="7" stroke-dasharray="3 7"/>` +
    `<circle cx="200" cy="262" r="146" fill="url(#tg${G})"/><circle cx="200" cy="262" r="146" fill="none" stroke="${HI}" stroke-width="3" opacity=".6"/>` +
    `<circle cx="200" cy="262" r="126" fill="none" stroke="${RING}" stroke-width="5" opacity=".75"/><circle cx="200" cy="262" r="118" fill="none" stroke="#FFF2C4" stroke-width="2" opacity=".4"/>` +
    `<path d="M104 176 Q146 120 222 116" stroke="#FFF7D6" stroke-width="14" fill="none" stroke-linecap="round" opacity="${shine}"/>` +
    `<circle cx="138" cy="290" r="17" fill="#E8875A" opacity=".33"/><circle cx="262" cy="290" r="17" fill="#E8875A" opacity=".33"/>` +
    eyes(expr, 154, 246, 236, blink, look, 1.9) + brows(expr, 154, 246, 178) + mouth(expr, 200, 312, open, 50) +
    `<path d="M74 352 Q200 418 326 352 L330 384 Q200 456 70 384Z" fill="${T.scarf}"/><path d="M72 370 Q200 436 328 370" stroke="${T.scarfD}" stroke-width="5" fill="none" opacity=".6"/>` +
    `<path d="M74 352 Q200 418 326 352" stroke="${T.trim}" stroke-width="6" fill="none"/><path d="M70 384 Q200 456 330 384" stroke="${T.trim}" stroke-width="6" fill="none"/>` +
    tail + `<circle cx="296" cy="392" r="16" fill="${T.scarfD}" stroke="${T.trim}" stroke-width="4"/>` +
    (R[pose] || R.idle) + `</g>` +
    [[30, 90, 0], [380, 56, 1.3], [410, 330, 2.6], [0, 300, 3.9]].map(p => { const k = Math.max(0, Math.sin(t * 2.6 + p[2])); return `<path transform="translate(${p[0]} ${p[1]}) scale(${.3 + .7 * k})" d="M0 -22 L5 -5 L22 0 L5 5 L0 22 L-5 5 L-22 0 L-5 -5Z" fill="#FFF2C4" opacity="${k}"/>`; }).join("") + `</svg>`;
}

function drawChar(id, o) { return CAST[id] && CAST[id].kind === "coin" ? coin(o) : (CAST[id] ? human(id, o) : ""); }

/* ---------- Royal Bank Plaza style gold towers (68.json): faceted sawtooth glass towers, gold coated windows ---------- */
// one faceted gold tower: left x, top y, width, height, storeys; id = unique gradient prefix; dim = 0..1 darkening (0 = full gold)
function goldTower(x, y, w, h, storeys, id, grey) {
  const n = Math.max(3, Math.round(w / 64)), fw = w / n, out = [];
  const L = grey ? ["#9AA6B6", "#6A7688"] : ["#FFEFB0", "#E8B442"], D = grey ? ["#5E6A7C", "#3A4454"] : ["#C98E2A", "#7A5210"];
  out.push(`<defs><linearGradient id="${id}l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${L[0]}"/><stop offset="1" stop-color="${L[1]}"/></linearGradient><linearGradient id="${id}d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${D[0]}"/><stop offset="1" stop-color="${D[1]}"/></linearGradient></defs>`);
  for (let k = 0; k < n; k++) {
    const x0 = x + k * fw, x1 = x0 + fw, xm = x0 + fw * .5, top = y + (Math.abs(k - (n - 1) / 2) / ((n - 1) / 2 || 1)) * h * .06;
    out.push(`<path d="M${x0.toFixed(1)} ${(top + 14).toFixed(1)} L${xm.toFixed(1)} ${top.toFixed(1)} L${xm.toFixed(1)} ${y + h} L${x0.toFixed(1)} ${y + h}Z" fill="url(#${id}l)"/>`);
    out.push(`<path d="M${xm.toFixed(1)} ${top.toFixed(1)} L${x1.toFixed(1)} ${(top + 14).toFixed(1)} L${x1.toFixed(1)} ${y + h} L${xm.toFixed(1)} ${y + h}Z" fill="url(#${id}d)"/>`);
  }
  const fl = h / storeys;
  for (let f = 1; f < storeys; f++) out.push(`<path d="M${x} ${(y + h * .06 + f * fl * .94).toFixed(1)} L${x + w} ${(y + h * .06 + f * fl * .94).toFixed(1)}" stroke="${grey ? "#2A3240" : "#5E3F0A"}" stroke-width="${fl > 18 ? 2.4 : 1.6}" opacity=".45"/>`);
  out.push(`<path d="M${x + fw * .2} ${y + 40} L${x + fw * .2} ${y + h - 20}" stroke="#FFFFFF" stroke-width="6" opacity="${grey ? .12 : .35}" stroke-linecap="round"/>`);
  return out.join("");
}

/* ---------- settings (full 1080 x 1920 backdrops, three parallax layers) ---------- */
function setting(name) {
  const L = (cls, svg) => `<div class="layer ${cls}"><svg viewBox="0 0 1080 1920" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">${svg}</svg></div>`;
  switch (name) {
    case "shop": return L("far", `<defs><linearGradient id="sw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A2616"/><stop offset="1" stop-color="#1A110A"/></linearGradient><radialGradient id="lamp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFD98A" stop-opacity=".55"/><stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#sw)"/>` +
        [180, 540, 900].map(x => `<line x1="${x}" y1="0" x2="${x}" y2="300" stroke="#0E0906" stroke-width="4"/><path d="M${x - 60} 300 L${x + 60} 300 L${x + 36} 250 L${x - 36} 250Z" fill="#C9A24B"/><circle cx="${x}" cy="420" r="300" fill="url(#lamp)"/>`).join("") +
        [700, 900].map(y => `<rect x="60" y="${y}" width="960" height="16" fill="#5A3A22"/>` + Array.from({ length: 9 }, (_, i) => `<ellipse cx="${120 + i * 106}" cy="${y - 24}" rx="34" ry="22" fill="none" stroke="#E9C46A" stroke-width="6" opacity=".8"/>`).join("")).join("")) +
      L("near", `<defs><linearGradient id="glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".18"/><stop offset="1" stop-color="#FFFFFF" stop-opacity=".04"/></linearGradient></defs><rect x="-40" y="1560" width="1160" height="400" fill="#4A2E1A"/><rect x="-40" y="1540" width="1160" height="30" fill="#6B4528"/><rect x="0" y="1440" width="1080" height="110" fill="url(#glass)" stroke="#E9C46A" stroke-opacity=".35" stroke-width="3"/>` +
        Array.from({ length: 6 }, (_, i) => `<path d="M${90 + i * 170} 1470 Q${140 + i * 170} 1530 ${190 + i * 170} 1470" stroke="#F0D48A" stroke-width="7" fill="none"/>`).join(""));
    case "home": return L("far", `<defs><linearGradient id="hw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E2A3E"/><stop offset="1" stop-color="#121822"/></linearGradient><radialGradient id="hl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFC970" stop-opacity=".5"/><stop offset="1" stop-color="#FFC970" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#hw)"/>` +
        `<rect x="560" y="340" width="400" height="560" rx="16" fill="#0B1020" stroke="#3A4560" stroke-width="14"/><circle cx="900" cy="560" r="40" fill="#F2E6C8"/>` + Array.from({ length: 14 }, (_, i) => `<rect x="${590 + (i * 53) % 340}" y="${660 + (i % 4) * 50}" width="16" height="22" fill="#FFD98A" opacity="${.4 + (i % 3) * .2}"/>`).join("") +
        `<line x1="760" y1="340" x2="760" y2="900" stroke="#3A4560" stroke-width="10"/><circle cx="220" cy="760" r="340" fill="url(#hl)"/><path d="M170 560 L270 560 L240 470 L200 470Z" fill="#C9A24B"/><line x1="220" y1="560" x2="220" y2="980" stroke="#2A2A2A" stroke-width="8"/>`) +
      L("near", `<path d="M-40 1500 Q540 1430 1120 1500 L1120 1960 L-40 1960Z" fill="#3B2A4A"/><rect x="-40" y="1600" width="1160" height="400" fill="#2E2139"/>`);
    case "market": return L("far", `<defs><linearGradient id="mk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B1430"/><stop offset=".6" stop-color="#3A1F2E"/><stop offset="1" stop-color="#1A0F14"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#mk)"/>` +
        Array.from({ length: 40 }, (_, i) => `<circle cx="${(i * 97) % 1080}" cy="${160 + (i * 53) % 420}" r="${2 + i % 3}" fill="#FFF" opacity="${.2 + (i % 5) * .1}"/>`).join("") +
        `<path d="M0 640 Q270 700 540 640 Q810 700 1080 640" stroke="#4A3A2A" stroke-width="4" fill="none"/>` + Array.from({ length: 12 }, (_, i) => `<circle cx="${45 + i * 90}" cy="${662 + Math.sin(i) * 12}" r="12" fill="#FFD98A"/><circle cx="${45 + i * 90}" cy="${662 + Math.sin(i) * 12}" r="34" fill="#FFD98A" opacity=".18"/>`).join("") +
        [0, 360, 720].map((x, k) => `<path d="M${x} 760 L${x + 360} 760 L${x + 330} 880 L${x + 30} 880Z" fill="${k % 2 ? "#8C2A3A" : "#C9A24B"}"/>` + Array.from({ length: 6 }, (_, i) => `<path d="M${x + 30 + i * 50} 880 q25 40 50 0" fill="${k % 2 ? "#C9A24B" : "#8C2A3A"}"/>`).join("") + `<rect x="${x + 40}" y="880" width="280" height="560" fill="#24161C"/>`).join("")) +
      L("near", `<rect x="-40" y="1520" width="1160" height="440" fill="#2A1A20"/><rect x="-40" y="1500" width="1160" height="30" fill="#4A2E36"/>`);
    case "stadium": return L("far", `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1330"/><stop offset=".55" stop-color="#16285A"/><stop offset="1" stop-color="#0B1022"/></linearGradient><radialGradient id="fl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".85"/><stop offset=".25" stop-color="#CFE3FF" stop-opacity=".35"/><stop offset="1" stop-color="#CFE3FF" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#sk)"/>` +
        [90, 990].map(x => `<rect x="${x - 8}" y="600" width="16" height="300" fill="#1A2140"/><rect x="${x - 60}" y="572" width="120" height="48" rx="8" fill="#DDE8FF"/><circle cx="${x}" cy="596" r="210" fill="url(#fl)" opacity=".8"/>`).join("") +
        `<path d="M-40 900 Q540 760 1120 900 L1120 1240 L-40 1240Z" fill="#141B38"/><path d="M-40 1000 Q540 880 1120 1000" stroke="#24305E" stroke-width="40" fill="none"/><path d="M-40 1100 Q540 990 1120 1100" stroke="#24305E" stroke-width="40" fill="none"/>` +
        Array.from({ length: 160 }, (_, i) => `<circle cx="${(i * 67) % 1100}" cy="${930 + ((i * 37) % 260)}" r="5" fill="${["#E8E2D0", "#C94A4A", "#4A7AC9", "#E8C24A"][i % 4]}" opacity=".55"/>`).join("") + `<rect x="-40" y="1240" width="1160" height="340" fill="#2F7A4A"/><path d="M-40 1240 L1120 1240" stroke="#3E9660" stroke-width="10"/><g transform="translate(540 1330)"><rect x="-120" y="-70" width="240" height="120" rx="6" fill="#F4F1E8"/><rect x="-360" y="-30" width="240" height="80" rx="6" fill="#DCD7CA"/><rect x="120" y="-14" width="240" height="64" rx="6" fill="#DCD7CA"/><text y="18" text-anchor="middle" font-family="Inter" font-weight="900" font-size="64" fill="#C9A24B">1</text><text x="-240" y="32" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#8C95A8">2</text><text x="240" y="38" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#A8744A">3</text></g>`) +
      L("near", `<rect x="-40" y="1560" width="1160" height="400" fill="#B8402F"/><path d="M-40 1580 L1120 1580" stroke="#F4F1E8" stroke-width="6" opacity=".7"/><path d="M-40 1680 L1120 1680" stroke="#F4F1E8" stroke-width="6" opacity=".5"/>` +
        ``);
    case "lab": return L("far", `<defs><linearGradient id="lb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0F2A33"/><stop offset="1" stop-color="#0A171C"/></linearGradient><radialGradient id="lg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7FE0E8" stop-opacity=".35"/><stop offset="1" stop-color="#7FE0E8" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#lb)"/>` +
        `<g class="wallart"><rect x="580" y="300" width="420" height="300" rx="20" fill="#071318" stroke="#2E6672" stroke-width="8"/><circle cx="790" cy="450" r="260" fill="url(#lg)"/><rect x="690" y="340" width="200" height="220" rx="14" fill="#F0C75A"/><text x="712" y="390" font-family="Inter" font-weight="800" font-size="34" fill="#5A3F0E">79</text><text x="790" y="490" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-weight="800" font-size="110" fill="#3A280A">Au</text><text x="790" y="540" text-anchor="middle" font-family="Inter" font-weight="700" font-size="28" fill="#5A3F0E">Gold</text></g>` +
        [760, 960].map(y => `<rect x="60" y="${y}" width="960" height="14" fill="#1E3E47"/>` + Array.from({ length: 8 }, (_, i) => { const x = 110 + i * 118, h = 60 + (i % 3) * 24, col = ["#4FD1C5", "#F0C75A", "#E86A7A", "#7FA8F0"][i % 4]; return `<path d="M${x - 16} ${y} L${x - 16} ${y - h + 20} L${x - 30} ${y - h} L${x + 30} ${y - h} L${x + 16} ${y - h + 20} L${x + 16} ${y}Z" fill="rgba(255,255,255,.12)" stroke="#9FD8DE" stroke-width="3"/><rect x="${x - 14}" y="${y - h * .5}" width="28" height="${h * .5 - 2}" fill="${col}" opacity=".75"/>`; }).join("")).join("")) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#16323A"/><rect x="-40" y="1520" width="1160" height="30" fill="#2B5560"/>`);
    case "space": return L("far", `<defs><radialGradient id="neb1" cx=".3" cy=".25" r=".6"><stop offset="0" stop-color="#5B3FA0" stop-opacity=".55"/><stop offset="1" stop-color="#5B3FA0" stop-opacity="0"/></radialGradient><radialGradient id="neb2" cx=".8" cy=".7" r=".6"><stop offset="0" stop-color="#1E6E9A" stop-opacity=".5"/><stop offset="1" stop-color="#1E6E9A" stop-opacity="0"/></radialGradient><radialGradient id="neb3" cx=".6" cy=".45" r=".35"><stop offset="0" stop-color="#F0C75A" stop-opacity=".22"/><stop offset="1" stop-color="#F0C75A" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="#060714"/><rect width="1080" height="1920" fill="url(#neb1)"/><rect width="1080" height="1920" fill="url(#neb2)"/><rect width="1080" height="1920" fill="url(#neb3)"/>` +
        Array.from({ length: 140 }, (_, i) => `<circle cx="${(i * 197) % 1080}" cy="${(i * 331) % 1920}" r="${1 + (i % 4) * .7}" fill="#FFF" opacity="${.25 + (i % 5) * .14}"/>`).join("") +
        `<g class="planet"><circle cx="860" cy="420" r="120" fill="#C9A24B" opacity=".9"/><circle cx="860" cy="420" r="120" fill="url(#neb2)"/><path d="M740 430 Q860 380 980 410" stroke="#F0D48A" stroke-width="6" fill="none" opacity=".5"/></g>`) +
      L("near", `<circle cx="160" cy="2320" r="760" fill="#2A3350"/><circle cx="160" cy="2320" r="760" fill="none" stroke="#8FB4FF" stroke-width="10" opacity=".35"/>` + Array.from({ length: 9 }, (_, i) => `<circle cx="${80 + i * 120}" cy="${1640 + (i % 3) * 40}" r="${16 + (i % 3) * 8}" fill="#1E2540"/>`).join(""));
    case "vault": return L("far", `<defs><radialGradient id="vl" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#3A2A12"/><stop offset="1" stop-color="#0E0904"/></radialGradient><radialGradient id="vd" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#9AA3AE"/><stop offset="1" stop-color="#4A525C"/></radialGradient><linearGradient id="gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9A8"/><stop offset="1" stop-color="#C9952F"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#vl)"/>` +
        `<circle cx="790" cy="760" r="300" fill="#2A2E34"/><circle cx="790" cy="760" r="270" fill="url(#vd)"/><circle cx="790" cy="760" r="200" fill="none" stroke="#3A4048" stroke-width="16"/>` +
        Array.from({ length: 12 }, (_, i) => { const a = i * Math.PI / 6; return `<circle cx="${790 + Math.cos(a) * 238}" cy="${760 + Math.sin(a) * 238}" r="14" fill="#C9CED6"/>`; }).join("") +
        `<circle cx="790" cy="760" r="70" fill="#C9A24B"/><path d="M790 680 L790 840 M710 760 L870 760 M733 703 L847 817 M847 703 L733 817" stroke="#8A6A22" stroke-width="16" stroke-linecap="round"/>` +
        [0, 1, 2, 3].map(r => Array.from({ length: 6 - r }, (_, i) => { const x = 40 + r * 44 + i * 88, y = 1300 - r * 48; return `<path d="M${x} ${y} L${x + 84} ${y} L${x + 74} ${y - 44} L${x + 10} ${y - 44}Z" fill="url(#gb)" stroke="#A8761C" stroke-width="3"/>`; }).join("")).join("") +
        `<rect x="0" y="1300" width="560" height="22" fill="#4A3418"/>` +
        [0, 1, 2].map(r => Array.from({ length: 4 - r }, (_, i) => { const x = 40 + r * 44 + i * 88, y = 960 - r * 48; return `<path d="M${x} ${y} L${x + 84} ${y} L${x + 74} ${y - 44} L${x + 10} ${y - 44}Z" fill="url(#gb)" stroke="#A8761C" stroke-width="3"/>`; }).join("")).join("") +
        `<rect x="0" y="960" width="420" height="22" fill="#4A3418"/>`) +
      L("near", `<rect x="-40" y="1560" width="1160" height="400" fill="#2A1D0C"/><rect x="-40" y="1548" width="1160" height="16" fill="#C9A24B" opacity=".55"/>`);
    case "goldfield": return L("far", `<defs><linearGradient id="gsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1530"/><stop offset=".35" stop-color="#7A2E3A"/><stop offset=".7" stop-color="#C8643A"/><stop offset="1" stop-color="#E89A5A"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#gsky)"/><circle cx="840" cy="900" r="120" fill="#FFD08A" opacity=".85"/>` +
        `<path d="M-40 1000 Q200 900 420 960 Q640 880 860 940 Q980 900 1120 950 L1120 1300 L-40 1300Z" fill="#8A4E2E"/><path d="M-40 1100 Q300 1020 600 1080 Q860 1030 1120 1080 L1120 1400 L-40 1400Z" fill="#6E3E26"/>` +
        `<path d="M150 1150 L150 620 Q170 600 190 620 L190 1150Z" fill="#D8CFC2"/><path d="M170 700 Q80 600 40 640 M170 760 Q280 640 330 680 M170 640 Q170 520 230 500" stroke="#D8CFC2" stroke-width="18" fill="none" stroke-linecap="round"/>` +
        [[60, 600], [300, 640], [210, 480]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="110" ry="70" fill="#6E8C4A" opacity=".9"/>`).join("") +
        `<path d="M760 1080 L840 1000 L920 1080Z" fill="#9A6A3A"/><rect x="770" y="1080" width="140" height="70" fill="#8A5E34"/>`) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#8A5A34"/><path d="M-40 1544 Q540 1520 1120 1544" stroke="#6E8C3A" stroke-width="18" fill="none"/>` + Array.from({ length: 12 }, (_, i) => `<circle cx="${(i * 97) % 1080}" cy="${1600 + (i * 53) % 240}" r="${6 + i % 3 * 4}" fill="#6B4528"/>`).join(""));
    case "temple": return L("far", `<defs><linearGradient id="tpw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1408"/><stop offset=".6" stop-color="#4A230E"/><stop offset="1" stop-color="#1E0E06"/></linearGradient><radialGradient id="tpl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFC970" stop-opacity=".5"/><stop offset="1" stop-color="#FFC970" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#tpw)"/>` +
        `<path d="M540 260 L1000 560 L80 560Z" fill="#6E2A14"/><path d="M540 300 L940 560 L140 560Z" fill="#8C3A1C"/><path d="M540 260 L540 170" stroke="#E0A63A" stroke-width="10"/><path d="M80 560 Q40 540 30 500 M1000 560 Q1040 540 1050 500" stroke="#E0A63A" stroke-width="14" fill="none" stroke-linecap="round"/><rect x="60" y="560" width="960" height="26" fill="#C9A24B"/>` +
        [120, 330, 750, 960].map(x => `<rect x="${x - 26}" y="586" width="52" height="760" fill="#7A2E18"/><rect x="${x - 34}" y="586" width="68" height="22" fill="#C9A24B"/><rect x="${x - 34}" y="1326" width="68" height="22" fill="#C9A24B"/>`).join("") +
        `<circle cx="540" cy="900" r="360" fill="url(#tpl)"/>` + [[230, 1250], [850, 1250]].map(([x, y]) => `<rect x="${x - 10}" y="${y - 70}" width="20" height="70" fill="#F2E6C8"/><path d="M${x} ${y - 100} Q${x + 12} ${y - 82} ${x} ${y - 72} Q${x - 12} ${y - 82} ${x} ${y - 100}Z" fill="#FFC94A"/><circle cx="${x}" cy="${y - 84}" r="60" fill="url(#tpl)"/>`).join("")) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#3A1A0C"/><rect x="-40" y="1524" width="1160" height="22" fill="#C9A24B" opacity=".6"/>` + Array.from({ length: 8 }, (_, i) => `<rect x="${i * 140 - 20}" y="1560" width="130" height="380" fill="none" stroke="#2A1208" stroke-width="6"/>`).join(""));
    case "egyptian": return L("far", `<defs><linearGradient id="egw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6A4A2A"/><stop offset=".55" stop-color="#9A7040"/><stop offset="1" stop-color="#5A3E22"/></linearGradient><radialGradient id="egl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFC970" stop-opacity=".5"/><stop offset="1" stop-color="#FFC970" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#egw)"/>` + /* warm sandstone hall, torch-lit (183.json hook): block courses, two plain columns with torches, no paintings */
        Array.from({ length: 14 }, (_, r) => `<path d="M0 ${360 + r * 86} L1080 ${360 + r * 86}" stroke="#4A3018" stroke-width="4" opacity=".3"/>` + Array.from({ length: 6 }, (_, c) => `<path d="M${(c * 200 + (r % 2) * 100) % 1080} ${360 + r * 86} L${(c * 200 + (r % 2) * 100) % 1080} ${446 + r * 86}" stroke="#4A3018" stroke-width="3" opacity=".22"/>`).join("")).join("") +
        [70, 1010].map(x => `<circle cx="${x}" cy="520" r="230" fill="url(#egl)"/><rect x="${x - 50}" y="300" width="100" height="1240" fill="#B98A52" stroke="#5A3E22" stroke-width="6"/><rect x="${x - 66}" y="290" width="132" height="34" fill="#A87A44" stroke="#5A3E22" stroke-width="6"/><path d="M${x} 470 Q${x + 16} 492 ${x} 506 Q${x - 16} 492 ${x} 470Z" fill="#FFC94A"/>`).join("") +
        `<path d="M0 1540 L1080 1540" stroke="#D2A86A" stroke-width="6" opacity=".6"/>`) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#3A2614"/>` + Array.from({ length: 9 }, (_, i) => `<path d="M${i * 140 - 40} 1960 L${i * 140 + 60} 1544" stroke="#2A1A0C" stroke-width="5"/>`).join("") + `<rect x="-40" y="1530" width="1160" height="16" fill="#8A6236"/>`);
    case "museum": return L("far", `<defs><linearGradient id="msw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#18203A"/><stop offset="1" stop-color="#0C1022"/></linearGradient><radialGradient id="msl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE7A0" stop-opacity=".45"/><stop offset="1" stop-color="#FFE7A0" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#msw)"/>` +
        `<rect x="0" y="660" width="1080" height="14" fill="#2A3456"/>` + [[170, 900, 200, 250], [540, 860, 260, 320], [910, 900, 200, 250]].map(([x, y, w, h], k) => `<circle cx="${x}" cy="${y}" r="${w}" fill="url(#msl)"/><rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" fill="#C9A24B" stroke="#7A5A1C" stroke-width="6"/><rect x="${x - w / 2 + 18}" y="${y - h / 2 + 18}" width="${w - 36}" height="${h - 36}" fill="${["#2E4A5A", "#4A3A5E", "#5A3A2E"][k]}"/><path d="M${x - w / 2 + 18} ${y + h / 2 - 60} Q${x} ${y - 20} ${x + w / 2 - 18} ${y + h / 2 - 90} L${x + w / 2 - 18} ${y + h / 2 - 18} L${x - w / 2 + 18} ${y + h / 2 - 18}Z" fill="${["#3E6A4E", "#6A5A8A", "#8A5A3A"][k]}" opacity=".8"/><circle cx="${x + w / 5}" cy="${y - h / 5}" r="${w / 10}" fill="#F0D48A" opacity=".7"/>`).join("") +
        [60, 1020].map(x => `<rect x="${x - 30}" y="300" width="60" height="1240" fill="#222C4C"/><rect x="${x - 40}" y="300" width="80" height="26" fill="#2E3A60"/>`).join("") +
        `<path d="M0 1540 L1080 1540" stroke="#C9A24B" stroke-width="6" opacity=".5"/>`) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#141A30"/>` + Array.from({ length: 9 }, (_, i) => `<path d="M${i * 140 - 40} 1960 L${i * 140 + 60} 1544" stroke="#1E2644" stroke-width="5"/>`).join("") + `<rect x="-40" y="1530" width="1160" height="16" fill="#2E3A60"/>`);
    case "railroad": return L("far", `<defs><linearGradient id="rrsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E2A5A"/><stop offset=".45" stop-color="#7A3E5A"/><stop offset=".8" stop-color="#E0784A"/><stop offset="1" stop-color="#F2A65A"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#rrsk)"/><circle cx="820" cy="1000" r="120" fill="#FFD08A" opacity=".9"/>` +
        `<path d="M-40 1130 L40 1130 L90 1010 L250 1010 L300 1130 L420 1130 L470 1060 L560 1060 L600 1130 L1120 1130 L1120 1240 L-40 1240Z" fill="#5A2E3E" opacity=".9"/><path d="M640 1130 L700 1040 L860 1040 L920 1130Z" fill="#4A2434" opacity=".9"/>` +
        `<path d="M-40 1200 Q260 1150 560 1190 Q820 1150 1120 1180 L1120 1500 L-40 1500Z" fill="#B87A48"/>` +
        [80, 380, 680, 980].map(x => `<rect x="${x - 6}" y="980" width="12" height="230" fill="#4A2E1A"/><rect x="${x - 34}" y="992" width="68" height="10" fill="#4A2E1A"/>`).join("") + `<path d="M-40 997 Q80 1012 80 997 Q230 1022 380 997 Q530 1022 680 997 Q830 1022 980 997 Q1060 1010 1120 1000" stroke="#2A1A10" stroke-width="3" fill="none"/>` +
        `<path d="M-40 1420 L1120 1300 L1120 1330 L-40 1460Z" fill="#6E4A2E"/>` + Array.from({ length: 16 }, (_, i) => { const x = -40 + i * 76, y = 1418 - i * 7.9; return `<rect x="${x}" y="${y - 6}" width="34" height="52" rx="4" fill="#5E3A1C" transform="rotate(-6 ${x} ${y})"/>`; }).join("") +
        `<path d="M-40 1424 L1120 1302" stroke="#C9CFD8" stroke-width="8"/><path d="M-40 1452 L1120 1326" stroke="#C9CFD8" stroke-width="8"/>` +
        [[150, 1270], [560, 1250], [900, 1230]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="60" ry="26" fill="#7A8A5A" opacity=".85"/><ellipse cx="${x + 30}" cy="${y - 12}" rx="34" ry="20" fill="#8A9A6A" opacity=".85"/>`).join("")) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#C08A54"/><path d="M-40 1544 Q540 1510 1120 1544" stroke="#D8A06A" stroke-width="18" fill="none"/>` + Array.from({ length: 10 }, (_, i) => `<circle cx="${(i * 113) % 1080}" cy="${1610 + (i * 47) % 220}" r="${6 + i % 3 * 4}" fill="#9A6A3E"/>`).join(""));
    case "siberia": return L("far", `<defs><linearGradient id="sbsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070E24"/><stop offset=".5" stop-color="#162A55"/><stop offset=".85" stop-color="#3E5E8E"/><stop offset="1" stop-color="#6E8EB6"/></linearGradient><linearGradient id="sbsn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4EEF8"/><stop offset="1" stop-color="#A8BED6"/></linearGradient><radialGradient id="sbmn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#F4F8FF" stop-opacity=".55"/><stop offset="1" stop-color="#F4F8FF" stop-opacity="0"/></radialGradient><radialGradient id="sbgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".95"/><stop offset="1" stop-color="#FFB83A" stop-opacity="0"/></radialGradient><linearGradient id="sbgo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sbsk)"/>` +
        Array.from({ length: 34 }, (_, i) => `<circle cx="${(i * 197) % 1080}" cy="${60 + (i * 131) % 700}" r="${i % 3 ? 2 : 3.2}" fill="#FFFFFF" opacity=".55"/>`).join("") +
        `<circle cx="210" cy="760" r="200" fill="url(#sbmn)"/><circle cx="210" cy="760" r="62" fill="#EEF4FF" opacity=".9"/>` +
        `<path d="M-40 1060 L120 940 L260 1010 L420 900 L560 990 L720 890 L880 980 L1120 900 L1120 1200 L-40 1200Z" fill="#5A7096"/><path d="M120 940 L160 970 L200 960 L260 1010 L220 1000Z M420 900 L470 940 L520 930 L560 990Z M720 890 L770 930 L820 920 L880 980Z" fill="#E4EEF8" opacity=".8"/>` +
        Array.from({ length: 22 }, (_, i) => { const x = -20 + i * 52, h = 70 + (i * 37) % 60, y = 1140; return `<path d="M${x} ${y} L${x + 18} ${y - h} L${x + 36} ${y}Z" fill="#1A2A44"/><path d="M${x + 6} ${y - h * .45} L${x + 18} ${y - h} L${x + 30} ${y - h * .45}Z" fill="#E4EEF8" opacity=".55"/>`; }).join("") +
        `<path d="M-40 1130 Q300 1100 560 1124 Q820 1146 1120 1116 L1120 1600 L-40 1600Z" fill="url(#sbsn)"/>` +
        `<path d="M-40 1262 L1120 1262" stroke="#5A6478" stroke-width="7"/><path d="M-40 1284 L1120 1284" stroke="#5A6478" stroke-width="7"/>` + Array.from({ length: 30 }, (_, i) => `<rect x="${-30 + i * 40}" y="1258" width="14" height="32" fill="#4A3A2E" opacity=".55"/>`).join("") +
        `<g class="sbtrain"><g class="sbtail">` + [0].map(k => `<rect x="60" y="1150" width="170" height="96" rx="8" fill="#3A2A1E" stroke="#1A120C" stroke-width="5"/>` + Array.from({ length: 5 }, (_, j) => `<rect class="sbslat" x="${76 + j * 30}" y="1166" width="16" height="64" fill="url(#sbgo)" opacity=".85"/>`).join("") + `<path d="M60 1150 L230 1150" stroke="#E4EEF8" stroke-width="8"/><circle cx="95" cy="1256" r="16" fill="#1A120C"/><circle cx="195" cy="1256" r="16" fill="#1A120C"/>`).join("") + `<circle class="sbglow" cx="145" cy="1198" r="120" fill="url(#sbgl)" opacity=".5"/></g>` +
        [1, 2].map(k => { const x = 60 + k * 190; return `<rect x="${x}" y="1150" width="170" height="96" rx="8" fill="#3A2A1E" stroke="#1A120C" stroke-width="5"/>` + Array.from({ length: 5 }, (_, j) => `<rect class="sbslat" x="${x + 16 + j * 30}" y="1166" width="16" height="64" fill="url(#sbgo)" opacity=".85"/>`).join("") + `<path d="M${x} 1150 L${x + 170} 1150" stroke="#E4EEF8" stroke-width="8"/><circle cx="${x + 35}" cy="1256" r="16" fill="#1A120C"/><circle cx="${x + 135}" cy="1256" r="16" fill="#1A120C"/><path d="M${x - 20} 1226 L${x} 1226" stroke="#1A120C" stroke-width="6"/><circle class="sbglow" cx="${x + 85}" cy="1198" r="120" fill="url(#sbgl)" opacity=".5"/>`; }).join("") +
        `<path d="M610 1226 L630 1226" stroke="#1A120C" stroke-width="6"/><rect x="630" y="1120" width="120" height="126" rx="8" fill="#26324A" stroke="#0E1422" stroke-width="5"/><rect x="650" y="1140" width="36" height="34" fill="#FFD98A"/><rect x="740" y="1166" width="150" height="80" rx="30" fill="#1E283C" stroke="#0E1422" stroke-width="5"/><rect x="830" y="1112" width="30" height="60" fill="#1E283C" stroke="#0E1422" stroke-width="5"/><path d="M890 1246 L926 1246 L890 1206Z" fill="#8A2A20"/><circle cx="670" cy="1256" r="20" fill="#0E1422"/><circle cx="760" cy="1256" r="26" fill="#0E1422"/><circle cx="840" cy="1256" r="26" fill="#0E1422"/><circle cx="845" cy="1180" r="10" fill="#FFE9A8"/>` +
        `<g class="sbsmoke">` + Array.from({ length: 6 }, (_, j) => `<circle cx="${845 - j * 46}" cy="${1086 - j * 26}" r="${22 + j * 9}" fill="#C8D4E4" opacity="${(.7 - j * .1).toFixed(2)}"/>`).join("") + `</g></g>`) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#D4E2F0"/><path d="M-40 1546 Q540 1506 1120 1546" stroke="#F4F8FC" stroke-width="20" fill="none"/>` + Array.from({ length: 9 }, (_, i) => `<ellipse cx="${(i * 131) % 1080}" cy="${1620 + (i * 53) % 220}" rx="${30 + i % 3 * 14}" ry="8" fill="#B4C8DC"/>`).join(""));
    case "heathrow": return L("far", `<defs><linearGradient id="bmwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A0C12"/><stop offset=".6" stop-color="#151A24"/><stop offset="1" stop-color="#1E2430"/></linearGradient><radialGradient id="bmgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFB83A" stop-opacity="0"/></radialGradient><linearGradient id="bmbm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF6D2" stop-opacity=".55"/><stop offset="1" stop-color="#FFF6D2" stop-opacity=".12"/></linearGradient><linearGradient id="bmgo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="bmcb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C89A5E"/><stop offset="1" stop-color="#8E6634"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#bmwall)"/>` +
        Array.from({ length: 14 }, (_, k) => `<path d="M0 ${560 + k * 72} L1080 ${560 + k * 72}" stroke="#232A36" stroke-width="3"/>`).join("") +
        `<rect x="700" y="560" width="300" height="420" rx="10" fill="#1A1F2A" stroke="#2E3644" stroke-width="8"/><rect x="730" y="590" width="240" height="360" rx="6" fill="#121620"/>` + Array.from({ length: 6 }, (_, k) => `<path d="M${750 + k * 40} 590 L${750 + k * 40} 950" stroke="#2A3240" stroke-width="10"/>`).join("") +
        `<rect x="0" y="1440" width="1080" height="170" fill="#141820"/><path d="M0 1440 L1080 1440" stroke="#2A3240" stroke-width="6"/>` +
        `<g transform="translate(0 -150)"><g class="bmpile">` +
        [[150, 1300], [370, 1300], [260, 1184]].map(([x, y], k) => `<g transform="translate(${x} ${y})"><rect x="-100" y="-116" width="200" height="116" rx="4" fill="url(#bmcb)" stroke="#4A3010" stroke-width="5"/><path d="M-100 -60 L100 -60" stroke="#6A4A20" stroke-width="3" opacity=".5"/><path d="M-30 -116 L-30 0" stroke="#D8B47A" stroke-width="10" opacity=".55"/>` +
          (k === 2 ? `<path d="M-100 -116 L-130 -170 L70 -170 L100 -116Z" fill="#B0844A" stroke="#4A3010" stroke-width="5"/>` + [[-46, -116], [0, -116], [46, -116], [-23, -138], [23, -138]].map(([bx, by]) => `<g transform="translate(${bx} ${by})"><path d="M-30 0 L-21 -21 L21 -21 L30 0Z" fill="url(#bmgo)" stroke="#8A5E12" stroke-width="4" stroke-linejoin="round"/></g>`).join("") : `<path d="M-100 -116 L100 -116" stroke="#4A3010" stroke-width="6"/>`) + `</g>`).join("") +
        [0, 1, 2, 3].map(r => Array.from({ length: 6 - r }, (_, i) => { const x = 70 + r * 37 + i * 74, y = 1430 - r * 34; return `<path d="M${x} ${y} L${x + 70} ${y} L${x + 60} ${y - 32} L${x + 10} ${y - 32}Z" fill="url(#bmgo)" stroke="#8A5E12" stroke-width="4" stroke-linejoin="round"/><path d="M${x + 12} ${y - 30} L${x + 58} ${y - 30}" stroke="#FFF6D2" stroke-width="3" opacity=".6"/>`; }).join("")).join("") +
        `</g>` +
        `<circle class="bmglow" cx="290" cy="1260" r="380" fill="url(#bmgl)" opacity="0"/>` +
        `<rect class="bmdark" x="0" y="1000" width="660" height="460" fill="#07090E" opacity=".9"/>` +
        `<g class="bmglints">` + [[120, 1330], [260, 1300], [420, 1370], [200, 1400], [330, 1050], [480, 1400]].map(([x, y]) => `<path transform="translate(${x} ${y})" d="M0 -22 L5 -5 L22 0 L5 5 L0 22 L-5 5 L-22 0 L-5 -5Z" fill="#FFF6D2"/>`).join("") + `</g></g>` +
        `<path class="bmbeam" d="M-60 520 L300 1100 L500 1100Z" fill="url(#bmbm)" opacity="0"/>` +
        `<g class="bmcloud" opacity="0"><circle cx="300" cy="760" r="90" fill="#E8ECF2"/><circle cx="200" cy="790" r="70" fill="#E8ECF2"/><circle cx="400" cy="790" r="70" fill="#E8ECF2"/><rect x="170" y="780" width="260" height="90" rx="40" fill="#E8ECF2"/><circle cx="140" cy="920" r="18" fill="#E8ECF2"/><circle cx="110" cy="960" r="11" fill="#E8ECF2"/>` +
          [[-70, 0], [0, -14], [70, 0]].map(([dx, dy]) => `<g transform="translate(${300 + dx} ${810 + dy})"><rect x="-50" y="-26" width="100" height="52" rx="6" fill="#7FA88A" stroke="#2E4A36" stroke-width="5"/><rect x="-50" y="-16" width="100" height="6" fill="#5E8A6A"/><rect x="-12" y="-26" width="24" height="52" fill="#E8D8B0" stroke="#2E4A36" stroke-width="3"/></g>`).join("") + `</g>` +
        `<g class="bmtag" opacity="0"><rect x="150" y="720" width="300" height="76" rx="38" fill="#F0C75A" stroke="#5A3F0E" stroke-width="5"/><text x="300" y="771" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#2A1C06">3 tonnes</text></g>`) +
      L("near", `<rect x="-40" y="1600" width="1160" height="360" fill="#1A1E26"/><path d="M-40 1602 L1120 1602" stroke="#3A4252" stroke-width="8"/>`);
    case "arctic": return L("far", `<defs><linearGradient id="arsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121A2E"/><stop offset=".45" stop-color="#2E3E5A"/><stop offset=".85" stop-color="#6A7E98"/><stop offset="1" stop-color="#9AAEC2"/></linearGradient><linearGradient id="arsea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3E5470"/><stop offset=".5" stop-color="#26364C"/><stop offset="1" stop-color="#16202E"/></linearGradient><linearGradient id="arhull" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8C96A4"/><stop offset=".6" stop-color="#5E6876"/><stop offset="1" stop-color="#3A424E"/></linearGradient><radialGradient id="argl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".95"/><stop offset="1" stop-color="#FFB83A" stop-opacity="0"/></radialGradient><linearGradient id="argo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#arsk)"/>` +
        Array.from({ length: 6 }, (_, k) => `<path d="M${(k * 263) % 1000 - 80} ${260 + k * 120} q120 -34 240 0 q80 -22 160 0" stroke="#8E9EB6" stroke-width="${26 - k * 2}" fill="none" stroke-linecap="round" opacity=".22"/>`).join("") +
        `<path d="M-40 1080 L60 1040 L150 1062 L260 1020 L360 1058 L470 1034 L560 1066 L-40 1080Z" fill="#C8D6E4" opacity=".55"/><path d="M640 1078 L760 1030 L860 1056 L980 1024 L1120 1060 L1120 1080Z" fill="#C8D6E4" opacity=".55"/>` +
        `<rect x="-40" y="1076" width="1160" height="500" fill="url(#arsea)"/>` +
        Array.from({ length: 22 }, (_, k) => `<path d="M${(k * 151) % 1080} ${1100 + (k % 7) * 56} q22 -9 44 0" stroke="#D8E4F0" stroke-width="5" fill="none" opacity=".5" stroke-linecap="round"/>`).join("") +
        [[860, 1120, 90], [960, 1200, 60], [140, 1330, 80], [620, 1290, 50], [900, 1400, 110]].map(([x, y, w]) => `<path d="M${x - w} ${y} L${x - w * .6} ${y - 14} L${x + w * .7} ${y - 12} L${x + w} ${y} L${x + w * .5} ${y + 10} L${x - w * .7} ${y + 8}Z" fill="#E6EEF6"/><path d="M${x - w} ${y} L${x - w * .7} ${y + 8} L${x + w * .5} ${y + 10} L${x + w} ${y}" stroke="#9AB0C6" stroke-width="5" fill="none"/>`).join("") +
        `<g class="arship"><g class="arhullg">` +
        `<path d="M60 1150 L640 1150 L600 1196 L110 1196Z" fill="url(#arhull)" stroke="#262C36" stroke-width="6" stroke-linejoin="round"/><path d="M70 1162 L632 1162" stroke="#A8B2BE" stroke-width="4" opacity=".6"/>` +
        `<rect x="250" y="1086" width="150" height="66" rx="6" fill="#7A8492" stroke="#262C36" stroke-width="5"/><rect x="300" y="1040" width="70" height="50" rx="5" fill="#8C96A4" stroke="#262C36" stroke-width="5"/><path d="M335 1040 L335 960 M310 986 L360 986" stroke="#262C36" stroke-width="6"/>` +
        `<path d="M410 1150 L420 1070 L460 1070 L466 1150Z" fill="#6A7482" stroke="#262C36" stroke-width="5"/><path d="M480 1150 L490 1078 L528 1078 L532 1150Z" fill="#6A7482" stroke="#262C36" stroke-width="5"/><rect x="416" y="1066" width="48" height="10" fill="#262C36"/><rect x="486" y="1074" width="46" height="10" fill="#262C36"/>` +
        `<rect x="140" y="1120" width="70" height="32" rx="8" fill="#7A8492" stroke="#262C36" stroke-width="5"/><path d="M140 1130 L80 1124 M140 1140 L80 1136" stroke="#262C36" stroke-width="7" stroke-linecap="round"/><rect x="560" y="1120" width="64" height="32" rx="8" fill="#7A8492" stroke="#262C36" stroke-width="5"/><path d="M624 1130 L680 1124 M624 1140 L680 1136" stroke="#262C36" stroke-width="7" stroke-linecap="round"/>` +
        `<circle class="arglow" cx="250" cy="1132" r="110" fill="url(#argl)" opacity=".35"/>` +
        [0, 1, 2].map(j => `<g transform="translate(${226 + (j % 2) * 34 - (j === 2 ? 17 : 0)} ${j === 2 ? 1112 : 1132})"><path d="M-16 18 L-11 0 L11 0 L16 18Z" fill="url(#argo)" stroke="#8A5E12" stroke-width="3"/></g>`).join("") +
        `<g class="arsmoke">` + Array.from({ length: 5 }, (_, j) => `<circle cx="${440 - j * 40}" cy="${1046 - j * 24}" r="${18 + j * 8}" fill="#AAB6C6" opacity="${(.55 - j * .09).toFixed(2)}"/>`).join("") + `</g></g>` +
        `<g class="artag" opacity="0"><rect x="40" y="900" width="210" height="58" rx="29" fill="#F0C75A" stroke="#5A3F0E" stroke-width="4"/><text x="145" y="940" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#2A1C06">465 bars</text></g></g>` +
        `<g class="artorp" opacity="0"><path class="arwake" d="M-60 1420 Q140 1330 380 1198" stroke="#F4F8FC" stroke-width="12" fill="none" stroke-linecap="round" opacity=".85"/><g class="arhead"><rect x="-26" y="-8" width="52" height="16" rx="8" fill="#3A424E"/><g transform="translate(-8 -42)"><path d="M0 0 L0 34" stroke="#262C36" stroke-width="4"/><g transform="translate(0 0)"><rect width="46" height="28" fill="#1F3A8A"/><path d="M0 0 L46 28 M46 0 L0 28" stroke="#FFFFFF" stroke-width="6"/><path d="M0 0 L46 28 M46 0 L0 28" stroke="#C8102E" stroke-width="2"/><path d="M23 0 L23 28 M0 14 L46 14" stroke="#FFFFFF" stroke-width="9"/><path d="M23 0 L23 28 M0 14 L46 14" stroke="#C8102E" stroke-width="5"/></g></g></g></g>` +
        `<g class="arsplash" opacity="0">` + Array.from({ length: 9 }, (_, j) => `<circle cx="${380 + ((j * 37) % 90) - 45}" cy="${1170 - (j % 4) * 46}" r="${26 + (j % 3) * 14}" fill="#F4F8FC"/>`).join("") + `</g>`) +
      L("near", `<path d="M-40 1560 L140 1532 L420 1548 L700 1526 L1120 1546 L1120 1960 L-40 1960Z" fill="#D4E2F0"/><path d="M-40 1560 L140 1532 L420 1548 L700 1526 L1120 1546" stroke="#F4F8FC" stroke-width="18" fill="none"/>` + Array.from({ length: 9 }, (_, i) => `<ellipse cx="${(i * 131) % 1080}" cy="${1630 + (i * 53) % 220}" rx="${30 + i % 3 * 14}" ry="8" fill="#B4C8DC"/>`).join(""));
    case "nightmail": return L("far", `<defs><linearGradient id="nmsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060C22"/><stop offset=".55" stop-color="#14244C"/><stop offset=".9" stop-color="#2E4470"/><stop offset="1" stop-color="#3C5482"/></linearGradient><radialGradient id="nmmn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF4D0" stop-opacity=".5"/><stop offset="1" stop-color="#FFF4D0" stop-opacity="0"/></radialGradient><radialGradient id="nmlp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFD27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFB040" stop-opacity="0"/></radialGradient><radialGradient id="sbgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFB83A" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#nmsk)"/>` +
        Array.from({ length: 36 }, (_, i) => `<circle cx="${(i * 197) % 1080}" cy="${60 + (i * 131) % 760}" r="${i % 3 ? 2 : 3.2}" fill="#FFFFFF" opacity=".6"/>`).join("") +
        `<circle cx="210" cy="770" r="190" fill="url(#nmmn)"/><circle cx="210" cy="770" r="58" fill="#F4EED8" opacity=".92"/><circle cx="192" cy="756" r="10" fill="#D8D0B4" opacity=".6"/><circle cx="226" cy="790" r="7" fill="#D8D0B4" opacity=".6"/>` +
        `<path d="M-40 1140 L-40 1010 L40 1010 L40 980 L60 980 L60 1010 L130 1010 L130 960 L210 960 L210 1000 L260 1000 L260 940 L272 940 L272 900 L284 940 L300 940 L300 1000 L380 1000 L380 970 L470 970 L470 1010 L520 1010 L520 930 Q560 860 600 930 L600 1010 L660 1010 L660 960 L676 960 L676 930 L690 930 L690 960 L760 960 L760 1000 L840 1000 L840 950 L930 950 L930 1000 L1000 1000 L1000 970 L1120 970 L1120 1140Z" fill="#101A34"/><path d="M548 880 L560 850 L572 880Z" fill="#101A34"/>` +
        [[80, 1030], [160, 990], [330, 1020], [420, 995], [560, 970], [720, 990], [880, 980], [1040, 1000], [240, 1030], [790, 1030]].map(([x, y]) => `<rect x="${x}" y="${y}" width="16" height="22" fill="#FFD98A" opacity=".8"/>`).join("") +
        `<rect x="-40" y="1130" width="1160" height="140" fill="#3A2A2E"/>` + Array.from({ length: 9 }, (_, i) => `<path d="M${i * 130 - 20} 1270 L${i * 130 - 20} 1190 Q${i * 130 + 45} 1140 ${i * 130 + 110} 1190 L${i * 130 + 110} 1270" fill="#22161A"/>`).join("") +
        `<path d="M-40 1262 L1120 1262" stroke="#6A7080" stroke-width="7"/><path d="M-40 1284 L1120 1284" stroke="#6A7080" stroke-width="7"/>` + Array.from({ length: 30 }, (_, i) => `<rect x="${-30 + i * 40}" y="1258" width="14" height="32" fill="#4A3A2E" opacity=".6"/>`).join("") +
        `<g class="sbtrain"><g class="sbtail"><rect x="60" y="1146" width="170" height="100" rx="8" fill="#3E2C20" stroke="#1A120C" stroke-width="5"/><rect x="60" y="1136" width="170" height="16" rx="6" fill="#2A1E16"/><rect x="92" y="1170" width="40" height="34" rx="4" fill="#FFD98A"/><rect x="156" y="1170" width="44" height="60" rx="4" fill="#2A1E16" stroke="#1A120C" stroke-width="3"/><circle cx="66" cy="1180" r="9" fill="#E0483A"/><circle cx="95" cy="1256" r="16" fill="#1A120C"/><circle cx="195" cy="1256" r="16" fill="#1A120C"/><circle class="sbglow" cx="112" cy="1188" r="90" fill="url(#sbgl)" opacity=".5"/></g>` +
        [1, 2].map(k => { const x = 60 + k * 190; return `<rect x="${x}" y="1146" width="170" height="100" rx="8" fill="#6A1E28" stroke="#2A0C10" stroke-width="5"/><rect x="${x}" y="1136" width="170" height="16" rx="6" fill="#3A1016"/>` + [0, 1, 2].map(j => `<rect x="${x + 16 + j * 52}" y="1168" width="36" height="34" rx="5" fill="#FFD98A"/>`).join("") + `<path d="M${x} 1214 L${x + 170} 1214" stroke="#C9A24B" stroke-width="4"/><circle cx="${x + 35}" cy="1256" r="16" fill="#1A120C"/><circle cx="${x + 135}" cy="1256" r="16" fill="#1A120C"/><path d="M${x - 20} 1226 L${x} 1226" stroke="#1A120C" stroke-width="6"/><circle class="sbglow" cx="${x + 85}" cy="1186" r="110" fill="url(#sbgl)" opacity=".5"/>`; }).join("") +
        `<path d="M610 1226 L630 1226" stroke="#1A120C" stroke-width="6"/><rect x="630" y="1116" width="120" height="130" rx="8" fill="#1E4A34" stroke="#0C2418" stroke-width="5"/><rect x="650" y="1138" width="36" height="34" fill="#FFD98A"/><rect x="740" y="1162" width="150" height="84" rx="30" fill="#1E4A34" stroke="#0C2418" stroke-width="5"/><path d="M760 1170 L760 1240 M800 1166 L800 1244" stroke="#C9A24B" stroke-width="6"/><path d="M826 1162 L826 1100 L818 1090 L868 1090 L860 1100 L860 1162Z" fill="#14301F" stroke="#0C2418" stroke-width="5"/><path d="M890 1246 L926 1246 L890 1206Z" fill="#8A2A20"/><circle cx="670" cy="1256" r="20" fill="#0E1422"/><circle cx="760" cy="1256" r="26" fill="#0E1422"/><circle cx="840" cy="1256" r="26" fill="#0E1422"/><circle cx="896" cy="1186" r="11" fill="#FFE9A8"/>` +
        `<g class="sbsmoke">` + Array.from({ length: 6 }, (_, j) => `<circle cx="${843 - j * 46}" cy="${1064 - j * 26}" r="${22 + j * 9}" fill="#9AA6BC" opacity="${(.6 - j * .08).toFixed(2)}"/>`).join("") + `</g></g>` +
        [110, 970].map(x => `<circle cx="${x}" cy="1330" r="120" fill="url(#nmlp)"/><rect x="${x - 7}" y="1330" width="14" height="230" fill="#14161E"/><path d="M${x - 24} 1306 L${x + 24} 1306 L${x + 16} 1352 L${x - 16} 1352Z" fill="#FFE2A0" stroke="#14161E" stroke-width="5"/><path d="M${x - 30} 1306 L${x} 1286 L${x + 30} 1306Z" fill="#14161E"/>`).join("")) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#4A4C56"/><rect x="-40" y="1530" width="1160" height="18" fill="#E8C766"/>` + Array.from({ length: 10 }, (_, i) => `<path d="M${i * 120 - 40} 1548 L${i * 120 - 40} 1960" stroke="#3A3C46" stroke-width="5"/>`).join("") + Array.from({ length: 4 }, (_, i) => `<path d="M-40 ${1640 + i * 90} L1120 ${1640 + i * 90}" stroke="#3A3C46" stroke-width="4"/>`).join(""));
    case "antarctica": return L("far", `<defs><linearGradient id="ansk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1A3A"/><stop offset=".5" stop-color="#1E3E6A"/><stop offset=".85" stop-color="#5E8AB0"/><stop offset="1" stop-color="#A8C8DE"/></linearGradient><linearGradient id="anau" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4CE0A8" stop-opacity="0"/><stop offset=".5" stop-color="#4CE0A8" stop-opacity=".35"/><stop offset="1" stop-color="#4CE0A8" stop-opacity="0"/></linearGradient><linearGradient id="anrock" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5A5E6E"/><stop offset="1" stop-color="#2A2C36"/></linearGradient><radialGradient id="anglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FF9A3A" stop-opacity=".9"/><stop offset="1" stop-color="#FF5A1A" stop-opacity="0"/></radialGradient><linearGradient id="anice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8F4FC"/><stop offset="1" stop-color="#B4D2E6"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#ansk)"/>` +
        Array.from({ length: 26 }, (_, i) => `<circle cx="${(i * 197) % 1080}" cy="${80 + (i * 131) % 640}" r="${i % 3 ? 2 : 3.5}" fill="#FFFFFF" opacity=".7"/>`).join("") +
        `<path d="M-40 420 Q200 300 420 400 Q700 520 1120 360" stroke="url(#anau)" stroke-width="70" fill="none"/><path d="M-40 520 Q260 430 520 520 Q800 610 1120 470" stroke="url(#anau)" stroke-width="40" fill="none" opacity=".7"/>` +
        [[640, 660, 70], [690, 560, 90], [760, 450, 110], [850, 340, 130]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#E8EEF4" opacity=".28"/>`).join("") +
        `<circle cx="600" cy="770" r="150" fill="url(#anglow)"/>` +
        `<path d="M60 1260 L500 790 Q600 760 700 790 L1140 1260Z" fill="url(#anrock)"/><path d="M500 790 Q600 760 700 790 L760 860 L700 880 L660 840 L610 900 L560 846 L510 890 L460 850Z" fill="#F2F8FC"/><path d="M380 920 L440 900 L410 960Z M780 920 L840 960 L800 990Z M300 1020 L350 1000 L330 1050Z M880 1040 L940 1080 L900 1100Z" fill="#F2F8FC" opacity=".9"/>` +
        `<ellipse cx="600" cy="790" rx="70" ry="14" fill="#FF7A2A"/><ellipse cx="600" cy="788" rx="44" ry="8" fill="#FFD27A"/>` +
        `<path d="M-40 1200 Q300 1150 560 1220 Q820 1170 1120 1210 L1120 1540 L-40 1540Z" fill="url(#anice)"/><path d="M-40 1330 Q360 1290 700 1340 Q900 1310 1120 1330" stroke="#FFFFFF" stroke-width="10" fill="none" opacity=".7"/>`) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#DCEAF4"/><path d="M-40 1544 Q540 1508 1120 1544" stroke="#FFFFFF" stroke-width="18" fill="none"/>` + Array.from({ length: 9 }, (_, i) => `<ellipse cx="${(i * 131) % 1080}" cy="${1620 + (i * 53) % 220}" rx="${30 + i % 3 * 14}" ry="8" fill="#B8D2E4"/>`).join(""));
    case "yakutsk": return L("far", `<defs><linearGradient id="yksk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6F8FB4"/><stop offset=".55" stop-color="#B8CADC"/><stop offset=".85" stop-color="#E6EDF4"/><stop offset="1" stop-color="#F2F6FA"/></linearGradient><radialGradient id="yksn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF8E4" stop-opacity=".9"/><stop offset="1" stop-color="#FFF8E4" stop-opacity="0"/></radialGradient></defs><rect x="-40" y="0" width="1160" height="1960" fill="url(#yksk)"/>` + /* yakutsk (194.json): a winter airport in daylight; a low generic terminal and control tower (no name, no logo), snowy ground and a runway running toward the viewer */
        `<circle cx="820" cy="700" r="220" fill="url(#yksn)"/><circle cx="820" cy="700" r="60" fill="#FFF8E4" opacity=".9"/>` +
        [[200, 420, 160], [640, 340, 200]].map(([x, y, w]) => `<g opacity=".7"><ellipse cx="${x}" cy="${y}" rx="${w}" ry="${w * .26}" fill="#FFFFFF"/><ellipse cx="${x + w * .35}" cy="${y - w * .1}" rx="${w * .5}" ry="${w * .26}" fill="#FFFFFF"/></g>`).join("") +
        `<path d="M-40 1060 Q180 1010 380 1040 Q620 1000 860 1035 Q1000 1015 1120 1030 L1120 1110 L-40 1110Z" fill="#9AAEC2" opacity=".8"/>` +
        `<rect x="80" y="1020" width="560" height="90" fill="#8A96A6" stroke="#4A5668" stroke-width="5"/><rect x="80" y="1010" width="560" height="16" fill="#5E6A7C"/>` + Array.from({ length: 12 }, (_, i) => `<rect x="${100 + i * 45}" y="1048" width="30" height="34" fill="#DCE8F4" opacity=".9"/>`).join("") +
        `<rect x="780" y="900" width="44" height="210" fill="#8A96A6" stroke="#4A5668" stroke-width="5"/><path d="M752 900 L852 900 L838 850 L766 850Z" fill="#3A4A62" stroke="#4A5668" stroke-width="5"/><rect x="770" y="862" width="64" height="26" fill="#CFE2F2" opacity=".85"/>` +
        `<rect x="-40" y="1108" width="1160" height="860" fill="#EEF3F8"/>` +
        `<path d="M430 1108 L650 1108 L1180 1560 L-100 1560 Z" fill="#6E7682"/>` +
        Array.from({ length: 5 }, (_, i) => { const y = 1130 + i * 90, w = 6 + i * 6, h = 20 + i * 14; return `<rect x="${540 - w / 2}" y="${y}" width="${w}" height="${h}" fill="#F4F6F8" opacity=".9"/>`; }).join("") +
        Array.from({ length: 18 }, (_, i) => `<ellipse cx="${(i * 131) % 1080}" cy="${1140 + (i * 53) % 380}" rx="${18 + i % 4 * 8}" ry="6" fill="#FFFFFF" opacity=".7"/>`).join("")) +
      L("near", `<path d="M-40 1540 L1120 1540 L1120 1960 L-40 1960Z" fill="#E4ECF4"/><path d="M-40 1540 Q540 1520 1120 1540" stroke="#FFFFFF" stroke-width="14" fill="none"/>` + Array.from({ length: 10 }, (_, i) => `<ellipse cx="${(i * 149) % 1080}" cy="${1600 + (i * 67) % 300}" rx="${26 + i % 3 * 10}" ry="8" fill="#C8D6E4" opacity=".7"/>`).join(""));
    case "farmland": return L("far", `<defs><linearGradient id="fmsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6E96C4"/><stop offset=".5" stop-color="#B6CCE0"/><stop offset=".8" stop-color="#E4ECEE"/><stop offset="1" stop-color="#EEF0E4"/></linearGradient></defs><rect x="-40" y="0" width="1160" height="1960" fill="url(#fmsk)"/>` +
        [[180, 360, 150], [620, 300, 190], [900, 470, 130], [380, 560, 110]].map(([x, y, w]) => `<g opacity=".85"><ellipse cx="${x}" cy="${y}" rx="${w}" ry="${w * .32}" fill="#FFFFFF"/><ellipse cx="${x - w * .4}" cy="${y + 8}" rx="${w * .55}" ry="${w * .26}" fill="#F4F6F8"/><ellipse cx="${x + w * .35}" cy="${y - w * .12}" rx="${w * .5}" ry="${w * .3}" fill="#FFFFFF"/></g>`).join("") +
        `<path d="M-40 1080 Q200 990 430 1050 Q660 980 880 1040 Q1000 1010 1120 1030 L1120 1400 L-40 1400Z" fill="#8FB06A"/>` +
        `<path d="M-40 1150 Q260 1080 540 1140 Q800 1090 1120 1130 L1120 1500 L-40 1500Z" fill="#74A04E"/>` +
        Array.from({ length: 24 }, (_, i) => `<circle cx="${-30 + i * 50}" cy="${1136 - 14 * Math.sin(i * .7) + (i % 2) * 6}" r="${26 + (i * 7) % 12}" fill="#3E6A34"/>`).join("") +
        [[120, 1120, 1], [760, 1100, 1.2], [980, 1124, .8]].map(([x, y, q]) => `<path d="M${x} ${y} L${x} ${y - 90 * q}" stroke="#4A3420" stroke-width="${14 * q}"/><circle cx="${x}" cy="${y - 130 * q}" r="${62 * q}" fill="#3A6230"/><circle cx="${x - 30 * q}" cy="${y - 104 * q}" r="${42 * q}" fill="#4A7A3C"/><circle cx="${x + 34 * q}" cy="${y - 112 * q}" r="${40 * q}" fill="#34582A"/>`).join("") +
        `<path d="M-40 1250 Q300 1190 640 1240 Q880 1210 1120 1230 L1120 1620 L-40 1620Z" fill="#6A9444"/>` +
        Array.from({ length: 12 }, (_, i) => `<path d="M${20 + i * 92} ${1290 + (i * 41) % 150} q10 -24 20 0 M${34 + i * 92} ${1296 + (i * 41) % 150} q8 -18 16 0" stroke="#4E7A30" stroke-width="5" fill="none" stroke-linecap="round"/>`).join("")) +
      L("near", `<path d="M-40 1540 Q300 1510 600 1530 Q860 1550 1120 1524 L1120 1960 L-40 1960Z" fill="#7A5230"/><path d="M-40 1540 Q300 1510 600 1530 Q860 1550 1120 1524" stroke="#5E8A3A" stroke-width="16" fill="none"/>` + Array.from({ length: 5 }, (_, i) => `<path d="M-40 ${1610 + i * 70} Q540 ${1590 + i * 70} 1120 ${1614 + i * 70}" stroke="#5E3E22" stroke-width="8" fill="none" opacity=".7"/>`).join("") + Array.from({ length: 8 }, (_, i) => `<ellipse cx="${(i * 137) % 1080}" cy="${1640 + (i * 61) % 220}" rx="${8 + i % 3 * 5}" ry="6" fill="#4A3018"/>`).join(""));
    case "gaul": return L("far", `<defs><linearGradient id="glsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4E8CC8"/><stop offset=".42" stop-color="#A6CBE6"/><stop offset=".72" stop-color="#F6DCA6"/><stop offset="1" stop-color="#F2C27A"/></linearGradient><radialGradient id="glsun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF6D0" stop-opacity=".95"/><stop offset="1" stop-color="#FFE7A0" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#glsk)"/>` +
        `<circle cx="820" cy="640" r="240" fill="url(#glsun)"/><circle cx="820" cy="640" r="70" fill="#FFF6D0"/>` +
        Array.from({ length: 4 }, (_, k) => `<ellipse cx="${(k * 287) % 1000 + 60}" cy="${330 + k * 90}" rx="${110 + k * 14}" ry="24" fill="#FFFFFF" opacity=".5"/>`).join("") +
        `<path d="M-40 1120 Q160 1010 360 1070 Q560 990 760 1060 Q940 1000 1120 1050 L1120 1400 L-40 1400Z" fill="#C9A06A" opacity=".8"/>` +
        `<path d="M-40 1190 Q220 1110 480 1170 Q760 1120 1120 1160 L1120 1500 L-40 1500Z" fill="#B88446"/>` +
        [[90, 1180, 1], [150, 1172, .8], [880, 1160, 1.1], [960, 1168, .8]].map(([x, y, q]) => `<ellipse cx="${x}" cy="${y - 90 * q}" rx="${22 * q}" ry="${96 * q}" fill="#3E5A2A"/><ellipse cx="${x - 5 * q}" cy="${y - 100 * q}" rx="${9 * q}" ry="${70 * q}" fill="#56743A" opacity=".7"/>`).join("") +
        `<path d="M-40 1300 Q300 1240 640 1290 Q880 1260 1120 1280 L1120 1600 L-40 1600Z" fill="#D9A860"/>` +
        Array.from({ length: 10 }, (_, i) => `<path d="M${40 + i * 110} ${1330 + (i * 47) % 150} q16 -30 32 0" stroke="#A67C3A" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>`).join("")) +
      L("near", `<path d="M-40 1550 Q300 1520 600 1545 Q860 1565 1120 1535 L1120 1960 L-40 1960Z" fill="#B27A3C"/><path d="M-40 1550 Q300 1520 600 1545 Q860 1565 1120 1535" stroke="#D9A860" stroke-width="12" fill="none"/>` + Array.from({ length: 8 }, (_, i) => `<circle cx="${(i * 137) % 1080}" cy="${1630 + (i * 61) % 220}" r="${5 + i % 3 * 4}" fill="#8A5A2A"/>`).join(""));
    case "mountain": return L("far", `<defs><linearGradient id="mtsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B2550"/><stop offset=".45" stop-color="#6A4A8A"/><stop offset=".75" stop-color="#E98A6A"/><stop offset="1" stop-color="#F7C27A"/></linearGradient><linearGradient id="mtmist" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity=".35"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient><radialGradient id="mtsun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE7B0" stop-opacity=".95"/><stop offset="1" stop-color="#FFC07A" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#mtsk)"/>` +
        Array.from({ length: 30 }, (_, i) => `<circle cx="${(i * 197) % 1080}" cy="${60 + (i * 131) % 520}" r="${i % 3 ? 2 : 3.2}" fill="#FFFFFF" opacity=".55"/>`).join("") +
        `<circle cx="300" cy="1020" r="260" fill="url(#mtsun)"/>` +
        `<path d="M-40 1160 L120 980 L240 1060 L420 880 L560 1010 L700 900 L860 1040 L1120 920 L1120 1400 L-40 1400Z" fill="#7A5A8A" opacity=".75"/>` +
        `<path d="M-60 1080 Q540 1040 1140 1100" stroke="url(#mtmist)" stroke-width="70" fill="none"/>` +
        `<path d="M-40 1300 L160 1120 L300 1200 L480 1060 L640 1180 L820 1080 L1120 1220 L1120 1600 L-40 1600Z" fill="#4A3A68"/>` +
        `<path d="M-60 1250 Q540 1200 1140 1270" stroke="url(#mtmist)" stroke-width="90" fill="none"/>` +
        `<path d="M-40 1440 L200 1320 L420 1400 L640 1300 L880 1390 L1120 1330 L1120 1700 L-40 1700Z" fill="#2E2648"/>`) +
      L("near", `<path d="M-40 1560 L200 1530 L520 1550 L840 1520 L1120 1545 L1120 1960 L-40 1960Z" fill="#3A3346"/><path d="M-40 1560 L200 1530 L520 1550 L840 1520 L1120 1545" stroke="#5A5068" stroke-width="12" fill="none"/>`);
    case "marsh": return L("far", `<defs><linearGradient id="mrsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1C2A48"/><stop offset=".5" stop-color="#4A5A78"/><stop offset=".85" stop-color="#C98E6A"/><stop offset="1" stop-color="#E8B486"/></linearGradient><linearGradient id="mrsea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E7894"/><stop offset="1" stop-color="#3A5270"/></linearGradient><linearGradient id="mrmud" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A7254"/><stop offset="1" stop-color="#5E4A34"/></linearGradient><radialGradient id="mrsun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE2A8" stop-opacity=".9"/><stop offset="1" stop-color="#FFC07A" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#mrsk)"/><circle cx="820" cy="1040" r="220" fill="url(#mrsun)"/><circle cx="820" cy="1060" r="70" fill="#FFE2A8" opacity=".85"/>` +
        Array.from({ length: 5 }, (_, k) => `<path d="M${(k * 263) % 1000 - 60} ${300 + k * 130} q90 -30 180 0 q60 -20 120 0" stroke="#8A9AB8" stroke-width="22" fill="none" stroke-linecap="round" opacity=".35"/>`).join("") +
        `<rect x="-40" y="1100" width="1160" height="120" fill="url(#mrsea)"/>` + Array.from({ length: 12 }, (_, k) => `<path d="M${(k * 97) % 1080} ${1120 + (k % 4) * 24} q18 -8 36 0" stroke="#C8D8EA" stroke-width="4" fill="none" opacity=".5"/>`).join("") +
        `<path d="M-40 1200 Q260 1170 560 1196 Q820 1220 1120 1190 L1120 1600 L-40 1600Z" fill="url(#mrmud)"/>` + Array.from({ length: 9 }, (_, k) => `<path d="M${40 + (k * 131) % 1000} ${1260 + (k * 53) % 240} q60 -14 120 0" stroke="#A8C4DA" stroke-width="6" fill="none" opacity=".45" stroke-linecap="round"/>`).join("") +
        [[70, 1230], [300, 1215], [990, 1225]].map(([x, y]) => Array.from({ length: 7 }, (_, i) => `<path d="M${x + i * 12} ${y} q${(i - 3) * 6} -70 ${(i - 3) * 10} -${110 + (i % 3) * 30}" stroke="#6E6A3A" stroke-width="7" fill="none" stroke-linecap="round"/>`).join("")).join("")) +
      L("near", `<path d="M-40 1550 Q300 1520 600 1545 Q860 1565 1120 1535 L1120 1960 L-40 1960Z" fill="#4E3C2A"/><path d="M-40 1550 Q300 1520 600 1545 Q860 1565 1120 1535" stroke="#7A6044" stroke-width="12" fill="none"/>` + Array.from({ length: 6 }, (_, k) => `<path d="M${60 + k * 180} ${1610 + (k % 2) * 40} q40 -10 80 0" stroke="#A8C4DA" stroke-width="6" fill="none" opacity=".35" stroke-linecap="round"/>`).join(""));
    case "bay": return L("far", `<defs><linearGradient id="bysk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16224A"/><stop offset=".42" stop-color="#5A3A6E"/><stop offset=".72" stop-color="#D9784E"/><stop offset="1" stop-color="#FFC36A"/></linearGradient><linearGradient id="bysea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A5A86"/><stop offset="1" stop-color="#1A2A4A"/></linearGradient><radialGradient id="bysun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF2C0" stop-opacity="1"/><stop offset=".35" stop-color="#FFD36A" stop-opacity=".8"/><stop offset="1" stop-color="#FFB050" stop-opacity="0"/></radialGradient><linearGradient id="bypath" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE7A0" stop-opacity=".95"/><stop offset="1" stop-color="#F0C75A" stop-opacity=".15"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#bysk)"/>` +
        Array.from({ length: 28 }, (_, i) => `<circle cx="${(i * 197) % 1080}" cy="${60 + (i * 131) % 560}" r="${i % 3 ? 2 : 3.2}" fill="#FFFFFF" opacity=".5"/>`).join("") +
        Array.from({ length: 4 }, (_, k) => `<path d="M${(k * 291) % 900 - 40} ${640 + k * 90} q110 -28 220 0 q70 -18 140 0" stroke="#F7B88A" stroke-width="20" fill="none" stroke-linecap="round" opacity=".28"/>`).join("") +
        `<circle cx="540" cy="1120" r="330" fill="url(#bysun)"/><circle cx="540" cy="1128" r="78" fill="#FFE9B0"/>` +
        `<rect x="-40" y="1120" width="1160" height="480" fill="url(#bysea)"/>` +
        `<path d="M500 1124 L580 1124 L700 1560 L380 1560Z" fill="url(#bypath)" opacity=".7"/>` +
        Array.from({ length: 16 }, (_, k) => `<path d="M${(k * 151) % 1040} ${1150 + (k % 5) * 70} q22 -9 44 0" stroke="#C8D8EA" stroke-width="5" fill="none" opacity=".45" stroke-linecap="round"/>`).join("") +
        `<path d="M-40 1160 L-40 900 Q60 860 160 900 Q260 830 360 940 Q420 1010 470 1130 L440 1150 Z" fill="#3E2E48"/><path d="M-40 1160 L-40 1000 Q120 950 250 1010 Q380 1060 470 1130 L440 1160Z" fill="#2A2036"/>` +
        `<path d="M1120 1160 L1120 920 Q1020 880 920 930 Q800 880 720 990 Q650 1070 615 1130 L640 1160 Z" fill="#3E2E48"/><path d="M1120 1160 L1120 1020 Q980 980 860 1030 Q720 1080 615 1132 L640 1160Z" fill="#2A2036"/>` +
        `<path d="M300 1110 q30 -6 60 0 M760 1106 q30 -6 60 0" stroke="#FFE7A0" stroke-width="4" fill="none" opacity=".5"/>`) +
      L("near", `<path d="M-40 1580 Q200 1520 460 1560 Q760 1600 1120 1540 L1120 1960 L-40 1960Z" fill="#4A3A2E"/><path d="M-40 1580 Q200 1520 460 1560 Q760 1600 1120 1540" stroke="#7A6044" stroke-width="12" fill="none"/>` +
        [[60, 1570], [180, 1555], [900, 1560], [1010, 1548]].map(([x, y]) => Array.from({ length: 6 }, (_, i) => `<path d="M${x + i * 12} ${y} q${(i - 3) * 5} -50 ${(i - 3) * 8} -${70 + (i % 3) * 20}" stroke="#7A8A3A" stroke-width="6" fill="none" stroke-linecap="round"/>`).join("")).join("") +
        `<ellipse cx="760" cy="1640" rx="90" ry="34" fill="#5E4A3A"/><ellipse cx="300" cy="1700" rx="120" ry="40" fill="#5E4A3A"/>`);
    case "city": return L("far", `<defs><linearGradient id="cysk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101A3E"/><stop offset=".45" stop-color="#3A3A6E"/><stop offset=".75" stop-color="#C9705A"/><stop offset="1" stop-color="#FFB870"/></linearGradient><radialGradient id="cysun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF2C0" stop-opacity=".95"/><stop offset=".4" stop-color="#FFC86A" stop-opacity=".6"/><stop offset="1" stop-color="#FFB050" stop-opacity="0"/></radialGradient><linearGradient id="cyhall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE7A0" stop-opacity=".85"/><stop offset="1" stop-color="#B07D22" stop-opacity=".9"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#cysk)"/>` +
        Array.from({ length: 30 }, (_, i) => `<circle cx="${(i * 197) % 1080}" cy="${50 + (i * 131) % 520}" r="${i % 3 ? 2 : 3.2}" fill="#FFFFFF" opacity=".5"/>`).join("") +
        `<circle cx="560" cy="1060" r="420" fill="url(#cysun)"/>` +
        `<path d="M470 1250 L470 640 L478 640 L478 520 L484 300 L490 520 L496 640 L504 640 L504 1250Z" fill="#2A2C4E" opacity=".8"/><ellipse cx="487" cy="660" rx="30" ry="18" fill="#2A2C4E" opacity=".8"/>` +
        [[330, 820, 120], [420, 900, 90], [560, 760, 110], [660, 860, 120], [180, 960, 120], [890, 900, 120], [990, 980, 100]].map(([x, y, w], k) => `<rect x="${x}" y="${y}" width="${w}" height="${1250 - y}" fill="${k % 2 ? "#2E3456" : "#3A3E62"}"/>` + Array.from({ length: 12 }, (_, j) => `<rect x="${x + 14 + (j % 3) * (w - 28) / 3}" y="${y + 24 + Math.floor(j / 3) * 46}" width="${(w - 28) / 3 - 10}" height="18" fill="#FFD98A" opacity="${.15 + ((j * 7 + k) % 4) * .12}"/>`).join("")).join("") +
        goldTower(40, 600, 300, 650, 41, "cyta") + goldTower(780, 860, 240, 390, 26, "cytb") +
        `<path d="M330 1250 L330 1120 L780 1040 L780 1250Z" fill="url(#cyhall)"/>` + Array.from({ length: 9 }, (_, k) => `<path d="M${380 + k * 50} ${1110 - k * 9} L${380 + k * 50} 1250" stroke="#7A5210" stroke-width="4" opacity=".5"/>`).join("") +
        `<rect x="-40" y="1250" width="1160" height="360" fill="#2A2438"/><path d="M-40 1380 L1120 1380" stroke="#F0C75A" stroke-width="6" stroke-dasharray="60 50" opacity=".45"/>` +
        `<path d="M40 1250 L340 1250 L300 1600 L-40 1600Z" fill="#FFD36A" opacity=".10"/><path d="M780 1250 L1020 1250 L1120 1600 L760 1600Z" fill="#FFD36A" opacity=".10"/>`) +
      L("near", `<path d="M-40 1560 L1120 1560 L1120 1960 L-40 1960Z" fill="#3A3346"/><path d="M-40 1560 L1120 1560" stroke="#6A5E78" stroke-width="12"/>` +
        Array.from({ length: 8 }, (_, k) => `<path d="M${k * 150} 1566 L${k * 150 - 40} 1960" stroke="#2A2434" stroke-width="5"/>`).join("") +
        [[90, 1560], [990, 1560]].map(([x, y]) => `<rect x="${x - 5}" y="${y - 260}" width="10" height="260" fill="#1E1A28"/><path d="M${x} ${y - 260} q40 0 46 24" stroke="#1E1A28" stroke-width="10" fill="none"/><circle cx="${x + 46}" cy="${y - 228}" r="14" fill="#FFE7A0"/><circle cx="${x + 46}" cy="${y - 228}" r="44" fill="#FFE7A0" opacity=".18"/>`).join(""));
    case "outback": return L("far", `<defs><linearGradient id="obsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1E4A"/><stop offset=".45" stop-color="#8A3A4A"/><stop offset=".8" stop-color="#E0703A"/><stop offset="1" stop-color="#F4A050"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#obsk)"/><circle cx="250" cy="990" r="120" fill="#FFD890" opacity=".9"/>` +
        `<path d="M-40 1130 L60 1130 L100 1070 L330 1064 L370 1130 L620 1130 L650 1090 L820 1084 L860 1130 L1120 1130 L1120 1240 L-40 1240Z" fill="#5A2A3A" opacity=".9"/>` +
        `<path d="M-40 1210 Q260 1150 560 1200 Q820 1160 1120 1196 L1120 1400 L-40 1400Z" fill="#C0582E"/><path d="M-40 1320 Q300 1260 640 1310 Q880 1270 1120 1300 L1120 1500 L-40 1500Z" fill="#A8461E"/>` +
        [[110, 1250], [930, 1230]].map(([x, y]) => `<path d="M${x} ${y} L${x - 4} ${y - 170} M${x - 2} ${y - 110} Q${x - 40} ${y - 150} ${x - 70} ${y - 160} M${x} ${y - 140} Q${x + 40} ${y - 180} ${x + 64} ${y - 190}" stroke="#3A2A1A" stroke-width="14" fill="none" stroke-linecap="round"/><ellipse cx="${x - 56}" cy="${y - 190}" rx="60" ry="36" fill="#4A5A2A"/><ellipse cx="${x + 30}" cy="${y - 214}" rx="68" ry="40" fill="#56682E"/>`).join("") +
        Array.from({ length: 9 }, (_, i) => { const x = 40 + i * 120, y = 1260 + (i * 47) % 160; return `<path d="M${x - 34} ${y} Q${x - 26} ${y - 40} ${x - 10} ${y - 6} Q${x} ${y - 52} ${x + 10} ${y - 6} Q${x + 26} ${y - 40} ${x + 34} ${y}Z" fill="#B8A04A" opacity=".85"/>`; }).join("")) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#B44E26"/><path d="M-40 1544 Q540 1500 1120 1544" stroke="#D0703A" stroke-width="18" fill="none"/>` + Array.from({ length: 10 }, (_, i) => `<circle cx="${(i * 113) % 1080}" cy="${1610 + (i * 59) % 240}" r="${6 + i % 3 * 4}" fill="#8A3A18"/>`).join(""));
    case "outbackday": return L("far", `<defs><linearGradient id="obdk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A78C0"/><stop offset=".55" stop-color="#7AB0E0"/><stop offset=".85" stop-color="#E8D0A8"/><stop offset="1" stop-color="#F2D8A8"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#obdk)"/><circle cx="860" cy="560" r="90" fill="#FFF4C8" opacity=".95"/><circle cx="860" cy="560" r="160" fill="#FFF4C8" opacity=".25"/>` +
        `<path d="M-40 1130 L60 1130 L100 1070 L330 1064 L370 1130 L620 1130 L650 1090 L820 1084 L860 1130 L1120 1130 L1120 1240 L-40 1240Z" fill="#9A5A4A" opacity=".85"/>` +
        `<path d="M-40 1210 Q260 1150 560 1200 Q820 1160 1120 1196 L1120 1400 L-40 1400Z" fill="#C0582E"/><path d="M-40 1320 Q300 1260 640 1310 Q880 1270 1120 1300 L1120 1500 L-40 1500Z" fill="#A8461E"/>` +
        [[110, 1250], [930, 1230]].map(([x, y]) => `<path d="M${x} ${y} L${x - 4} ${y - 170} M${x - 2} ${y - 110} Q${x - 40} ${y - 150} ${x - 70} ${y - 160} M${x} ${y - 140} Q${x + 40} ${y - 180} ${x + 64} ${y - 190}" stroke="#3A2A1A" stroke-width="14" fill="none" stroke-linecap="round"/><ellipse cx="${x - 56}" cy="${y - 190}" rx="60" ry="36" fill="#4A5A2A"/><ellipse cx="${x + 30}" cy="${y - 214}" rx="68" ry="40" fill="#56682E"/>`).join("") +
        Array.from({ length: 9 }, (_, i) => { const x = 40 + i * 120, y = 1260 + (i * 47) % 160; return `<path d="M${x - 34} ${y} Q${x - 26} ${y - 40} ${x - 10} ${y - 6} Q${x} ${y - 52} ${x + 10} ${y - 6} Q${x + 26} ${y - 40} ${x + 34} ${y}Z" fill="#B8A04A" opacity=".85"/>`; }).join("")) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#B44E26"/><path d="M-40 1544 Q540 1500 1120 1544" stroke="#D0703A" stroke-width="18" fill="none"/>` + Array.from({ length: 10 }, (_, i) => `<circle cx="${(i * 113) % 1080}" cy="${1610 + (i * 59) % 240}" r="${6 + i % 3 * 4}" fill="#8A3A18"/>`).join(""));
    case "desert": return L("far", `<defs><linearGradient id="dsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E2A5A"/><stop offset=".45" stop-color="#7A3E5A"/><stop offset=".8" stop-color="#E0784A"/><stop offset="1" stop-color="#F2A65A"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#dsk)"/><circle cx="260" cy="980" r="130" fill="#FFD08A" opacity=".9"/>` +
        `<path d="M-40 1120 L80 1120 L80 1060 L110 1040 L140 1060 L140 1120 L230 1120 L230 960 L240 940 L250 960 L250 1120 L330 1120 Q380 1030 430 1120 L560 1120 L560 1040 L610 1010 L660 1040 L660 1120 L760 1120 L760 930 L770 910 L780 930 L780 1120 L850 1120 Q900 1040 950 1120 L1120 1120 L1120 1240 L-40 1240Z" fill="#3A2238" opacity=".85"/>` +
        `<path d="M-40 1220 Q260 1120 560 1210 Q820 1140 1120 1200 L1120 1400 L-40 1400Z" fill="#C9844A"/><path d="M-40 1320 Q300 1240 640 1310 Q880 1260 1120 1300 L1120 1500 L-40 1500Z" fill="#B0703C"/>` +
        [[120, 1230], [940, 1210]].map(([x, y]) => `<path d="M${x} ${y} L${x} ${y - 200}" stroke="#5A3A20" stroke-width="14"/><path d="M${x} ${y - 200} q-70 10 -110 50 M${x} ${y - 200} q70 10 110 50 M${x} ${y - 200} q-40 -40 -90 -40 M${x} ${y - 200} q40 -40 90 -40" stroke="#4E7A3A" stroke-width="18" fill="none" stroke-linecap="round"/>`).join("")) +
      L("near", `<rect x="-40" y="1540" width="1160" height="420" fill="#D89A5A"/><path d="M-40 1544 Q540 1500 1120 1544" stroke="#E8B070" stroke-width="18" fill="none"/>`);
    default: return "";
  }
}


/* ---------- seated statue (episode 19, the Golden Buddha): one drawing, plaster or gold ---------- */
function statueGrad(id, gold) {
  return gold ? `<linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>`
              : `<linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E6DFD0"/><stop offset=".55" stop-color="#C4BBAA"/><stop offset="1" stop-color="#8E8574"/></linearGradient>`;
}
function statueSvg(cx, base, k, fill, ink) {
  const X = v => (cx + v * k).toFixed(1), Y = v => (base - v * k).toFixed(1), R = v => (v * k).toFixed(1);
  const sw = R(4);
  const petals = Array.from({ length: 9 }, (_, i) => { const x = -200 + i * 50; return `<path d="M${X(x - 26)} ${Y(64)} Q${X(x)} ${Y(104)} ${X(x + 26)} ${Y(64)}Z" fill="${fill}" stroke="${ink}" stroke-width="${sw}"/>`; }).join("");
  return `<rect x="${X(-235)}" y="${Y(66)}" width="${R(470)}" height="${R(66)}" rx="${R(18)}" fill="${fill}" stroke="${ink}" stroke-width="${sw}"/>` + petals +
    `<ellipse cx="${X(0)}" cy="${Y(118)}" rx="${R(222)}" ry="${R(58)}" fill="${fill}" stroke="${ink}" stroke-width="${sw}"/>` +
    `<path d="M${X(-150)} ${Y(330)} Q${X(-205)} ${Y(300)} ${X(-200)} ${Y(200)} L${X(-188)} ${Y(122)} L${X(188)} ${Y(122)} L${X(200)} ${Y(200)} Q${X(205)} ${Y(300)} ${X(150)} ${Y(330)} Q${X(0)} ${Y(356)} ${X(-150)} ${Y(330)}Z" fill="${fill}" stroke="${ink}" stroke-width="${sw}"/>` +
    `<path d="M${X(-140)} ${Y(326)} Q${X(10)} ${Y(250)} ${X(150)} ${Y(135)}" stroke="${ink}" stroke-width="${R(3)}" fill="none" opacity=".55"/>` +
    `<ellipse cx="${X(0)}" cy="${Y(150)}" rx="${R(72)}" ry="${R(26)}" fill="${fill}" stroke="${ink}" stroke-width="${sw}"/>` +
    `<rect x="${X(-30)}" y="${Y(362)}" width="${R(60)}" height="${R(40)}" fill="${fill}" stroke="${ink}" stroke-width="${R(3)}"/>` +
    `<ellipse cx="${X(-74)}" cy="${Y(410)}" rx="${R(15)}" ry="${R(46)}" fill="${fill}" stroke="${ink}" stroke-width="${sw}"/><ellipse cx="${X(74)}" cy="${Y(410)}" rx="${R(15)}" ry="${R(46)}" fill="${fill}" stroke="${ink}" stroke-width="${sw}"/>` +
    `<path d="M${X(0)} ${Y(592)} Q${X(-16)} ${Y(540)} ${X(-10)} ${Y(512)} L${X(10)} ${Y(512)} Q${X(16)} ${Y(540)} ${X(0)} ${Y(592)}Z" fill="${fill}" stroke="${ink}" stroke-width="${R(3)}"/>` +
    `<circle cx="${X(0)}" cy="${Y(498)}" r="${R(36)}" fill="${fill}" stroke="${ink}" stroke-width="${sw}"/>` +
    `<ellipse cx="${X(0)}" cy="${Y(422)}" rx="${R(70)}" ry="${R(80)}" fill="${fill}" stroke="${ink}" stroke-width="${sw}"/>` +
    `<path d="M${X(-42)} ${Y(430)} Q${X(-26)} ${Y(420)} ${X(-12)} ${Y(430)} M${X(12)} ${Y(430)} Q${X(26)} ${Y(420)} ${X(42)} ${Y(430)}" stroke="${ink}" stroke-width="${R(4)}" fill="none" stroke-linecap="round"/>` +
    `<path d="M${X(-16)} ${Y(384)} Q${X(0)} ${Y(374)} ${X(16)} ${Y(384)}" stroke="${ink}" stroke-width="${R(3.5)}" fill="none" stroke-linecap="round"/>`;
}

/* ---------- episode 20: the Third Imperial egg (ribbed gold egg on a tripod stand, lid, watch) ---------- */
function eggGrad(id) { return `<linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#A8761C"/></linearGradient>`; }
function eggStand(cx, cy, k, fill) {
  const H = 112 * k, low = cy + .85 * H, foot = low + 70 * k, R = v => (v * k).toFixed(1);
  return `<ellipse cx="${cx}" cy="${(low - 4 * k).toFixed(1)}" rx="${R(46)}" ry="${R(12)}" fill="${fill}" stroke="#7A5514" stroke-width="${R(4)}"/>` +
    [-1, 0, 1].map(d => `<path d="M${(cx + d * 22 * k).toFixed(1)} ${low.toFixed(1)} Q${(cx + d * 64 * k).toFixed(1)} ${(low + 30 * k).toFixed(1)} ${(cx + d * 58 * k).toFixed(1)} ${foot.toFixed(1)}" stroke="#7A5514" stroke-width="${R(15)}" fill="none" stroke-linecap="round"/><path d="M${(cx + d * 22 * k).toFixed(1)} ${low.toFixed(1)} Q${(cx + d * 64 * k).toFixed(1)} ${(low + 30 * k).toFixed(1)} ${(cx + d * 58 * k).toFixed(1)} ${foot.toFixed(1)}" stroke="${fill}" stroke-width="${R(9)}" fill="none" stroke-linecap="round"/><ellipse cx="${(cx + d * 58 * k).toFixed(1)}" cy="${(foot + 4 * k).toFixed(1)}" rx="${R(14)}" ry="${R(9)}" fill="${fill}" stroke="#7A5514" stroke-width="${R(3)}"/>`).join("");
}
function eggLower(cx, cy, k, fill) {
  const W = 88 * k, H = 112 * k, h = .85 * H, R = v => (v * k).toFixed(1);
  let reeds = ""; for (let i = -3; i <= 3; i++) { const x = cx + i / 4 * W; reeds += `<path d="M${x.toFixed(1)} ${cy} Q${(cx + i / 4 * W * .75).toFixed(1)} ${(cy + h * .8).toFixed(1)} ${cx} ${(cy + h).toFixed(1)}" stroke="#B07D22" stroke-width="${R(3)}" fill="none" opacity=".8"/>`; }
  return `<path d="M${(cx - W).toFixed(1)} ${cy} A${W.toFixed(1)} ${h.toFixed(1)} 0 0 0 ${(cx + W).toFixed(1)} ${cy}Z" fill="${fill}" stroke="#7A5514" stroke-width="${R(5)}"/>` + reeds +
    `<rect x="${(cx - W).toFixed(1)}" y="${(cy - 1 * k).toFixed(1)}" width="${(2 * W).toFixed(1)}" height="${R(14)}" rx="${R(6)}" fill="#E3B54A" stroke="#7A5514" stroke-width="${R(3)}"/>` +
    [-.7, -.35, 0, .35, .7].map(f => `<circle cx="${(cx + f * W).toFixed(1)}" cy="${(cy + 6 * k).toFixed(1)}" r="${R(6)}" fill="#FFFFFF" stroke="#9AA6B8" stroke-width="${R(1.5)}"/>`).join("");
}
function eggLid(cx, cy, k, fill) {
  const W = 88 * k, H = 112 * k, R = v => (v * k).toFixed(1);
  let reeds = ""; for (let i = -3; i <= 3; i++) { const x = cx + i / 4 * W; reeds += `<path d="M${x.toFixed(1)} ${cy} Q${(cx + i / 4 * W * .75).toFixed(1)} ${(cy - H * .8).toFixed(1)} ${cx} ${(cy - H).toFixed(1)}" stroke="#B07D22" stroke-width="${R(3)}" fill="none" opacity=".8"/>`; }
  return `<path d="M${(cx - W).toFixed(1)} ${cy} A${W.toFixed(1)} ${H.toFixed(1)} 0 0 1 ${(cx + W).toFixed(1)} ${cy}Z" fill="${fill}" stroke="#7A5514" stroke-width="${R(5)}"/>` + reeds +
    `<path d="M${(cx - W * .5).toFixed(1)} ${(cy - H * .62).toFixed(1)} Q${(cx - W * .3).toFixed(1)} ${(cy - H * .86).toFixed(1)} ${(cx - W * .05).toFixed(1)} ${(cy - H * .9).toFixed(1)}" stroke="#FFF6DC" stroke-width="${R(9)}" fill="none" stroke-linecap="round" opacity=".75"/>` +
    `<path d="M${cx} ${(cy - H - 16 * k).toFixed(1)} l${R(12)} ${R(16)} l${R(-12)} ${R(16)} l${R(-12)} ${R(-16)}Z" fill="#CFE6FF" stroke="#5D86B8" stroke-width="${R(2.5)}"/>`;
}
function eggWatch(cx, cy, k) {
  const R = v => (v * k).toFixed(1);
  return `<circle cx="${cx}" cy="${cy}" r="${R(46)}" fill="#E3B54A" stroke="#7A5514" stroke-width="${R(5)}"/>` +
    Array.from({ length: 16 }, (_, i) => { const a = i * Math.PI / 8; return `<circle cx="${(cx + Math.cos(a) * 42 * k).toFixed(1)}" cy="${(cy + Math.sin(a) * 42 * k).toFixed(1)}" r="${R(3.2)}" fill="#FFFFFF"/>`; }).join("") +
    `<circle cx="${cx}" cy="${cy}" r="${R(34)}" fill="#FFFDF6" stroke="#B07D22" stroke-width="${R(2)}"/>` +
    Array.from({ length: 12 }, (_, i) => { const a = i * Math.PI / 6; return `<line x1="${(cx + Math.cos(a) * 26 * k).toFixed(1)}" y1="${(cy + Math.sin(a) * 26 * k).toFixed(1)}" x2="${(cx + Math.cos(a) * 31 * k).toFixed(1)}" y2="${(cy + Math.sin(a) * 31 * k).toFixed(1)}" stroke="#2A2E36" stroke-width="${R(2.5)}"/>`; }).join("") +
    `<path d="M${cx} ${cy} L${cx} ${(cy - 22 * k).toFixed(1)} M${cx} ${cy} L${(cx + 15 * k).toFixed(1)} ${(cy + 6 * k).toFixed(1)}" stroke="#1B120C" stroke-width="${R(3.5)}" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="${R(4)}" fill="#1B120C"/>` +
    `<rect x="${(cx - 8 * k).toFixed(1)}" y="${(cy - 60 * k).toFixed(1)}" width="${R(16)}" height="${R(14)}" rx="${R(4)}" fill="#E3B54A" stroke="#7A5514" stroke-width="${R(3)}"/>`;
}
function eggSvg(cx, cy, k, id) { const f = "url(#" + id + ")"; return eggStand(cx, cy, k, f) + eggLower(cx, cy, k, f) + eggLid(cx, cy, k, f); }

/* ---------- props ---------- */

/* ---------- the Berlin Gold Hat (episode 33): a tall cone of beaten gold covered in rows of stamped symbols ---------- */
function hatHW(y) { const t = Math.min(1, Math.max(0, -y / 430)); return 110 - 86 * Math.pow(t, .85); }
function hatParts() {
  // local coords: base centre at 0,0, tip cap top at about -470
  let L = "M-110 0", R = "";
  for (let y = 0; y >= -430; y -= 10) L += " L" + (-hatHW(y)).toFixed(1) + " " + y;
  for (let y = -430; y <= 0; y += 10) R += " L" + hatHW(y).toFixed(1) + " " + y;
  const outline = L + " Q-24 -476 0 -476 Q24 -476 24 -430" + R + "Z";
  const rows = [[-38, 15, "disc"], [-92, 13, "moon"], [-144, 12, "disc"], [-194, 11, "eye"], [-242, 10, "disc"], [-288, 9, "moon"], [-330, 8, "disc"], [-370, 7, "eye"], [-404, 6, "disc"]];
  const orn = []; let ridges = "";
  rows.forEach(([y, r, kind], ri) => {
    const hw = hatHW(y) - r - 6, step = r * 2.7, n = Math.max(1, Math.floor(2 * hw / step) + 1), x0 = -((n - 1) * step) / 2;
    for (let k = 0; k < n; k++) orn.push({ x: x0 + k * step, y, r, kind, row: ri });
    const yr = y - r - 8, w = hatHW(yr) - 2;
    ridges += '<path d="M' + (-w).toFixed(1) + ' ' + yr + ' Q0 ' + (yr + 6) + ' ' + w.toFixed(1) + ' ' + yr + '" stroke="#8A5E12" stroke-width="3" fill="none" opacity=".7"/>';
  });
  return { outline, orn, ridges };
}
function hatOrn(o, fill) {
  const r = o.r, st = ' stroke="#7A5514" stroke-width="' + Math.max(1.5, r * .16).toFixed(1) + '"';
  if (o.kind === "moon") return '<path d="M' + (-r) + ' 0 A' + r + ' ' + r + ' 0 1 0 ' + r + ' 0 A' + (r * 1.1) + ' ' + (r * .75) + ' 0 1 1 ' + (-r) + ' 0Z" fill="' + fill + '"' + st + '/>';
  if (o.kind === "eye") return '<path d="M' + (-r * 1.2) + ' 0 Q0 ' + (-r * 1.1) + ' ' + (r * 1.2) + ' 0 Q0 ' + (r * 1.1) + ' ' + (-r * 1.2) + ' 0Z" fill="' + fill + '"' + st + '/><circle r="' + (r * .38).toFixed(1) + '" fill="#8A5E12"/>';
  return '<circle r="' + r + '" fill="' + fill + '"' + st + '/><circle r="' + (r * .55).toFixed(1) + '" fill="none"' + st + '/><circle r="' + (r * .16).toFixed(1) + '" fill="#8A5E12"/>';
}
function hatStar(sz) { let d = ""; for (let k = 0; k < 16; k++) { const a = Math.PI / 8 * k - Math.PI / 2, rr = k % 2 ? sz * .42 : sz; d += (k ? " L" : "M") + (Math.cos(a) * rr).toFixed(1) + " " + (Math.sin(a) * rr).toFixed(1); } return '<path d="' + d + 'Z" fill="#FFF0B8" stroke="#8A5E12" stroke-width="2.5"/>'; }
function hatGrad(id) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9A6A16"/><stop offset=".3" stop-color="#F0C75A"/><stop offset=".48" stop-color="#FFF0B8"/><stop offset=".7" stop-color="#E3B54A"/><stop offset="1" stop-color="#8A5E12"/></linearGradient>'; }
function goldHatSvg(id, orns) {
  const P = hatParts();
  return '<ellipse cx="0" cy="4" rx="196" ry="40" fill="#8A5E12"/><ellipse cx="0" cy="0" rx="192" ry="34" fill="url(#' + id + ')" stroke="#7A5514" stroke-width="5"/>' +
    '<path d="' + P.outline + '" fill="url(#' + id + ')" stroke="#7A5514" stroke-width="5" stroke-linejoin="round"/>' + P.ridges +
    (orns === false ? "" : P.orn.map(o => '<g transform="translate(' + o.x.toFixed(1) + ' ' + o.y + ')">' + hatOrn(o, "url(#" + id + ")") + '</g>').join("")) +
    '<g transform="translate(0 -452)">' + hatStar(20) + '</g>' +
    '<path d="M-60 -20 Q-70 -200 -14 -420" stroke="#FFFFFF" stroke-width="10" fill="none" opacity=".28" stroke-linecap="round"/>';
}
/* the Asante Golden Stool (39.json): curved seat on a waisted column, base platform, bells; base centre at 0,0, about 400 x 270 */
function stoolCloth(w) {
  const cols = ["#E0A82E", "#1E7A46", "#C23B2E", "#14181F", "#E0A82E", "#1E7A46", "#C23B2E"];
  let s = '<path d="M' + (-w) + ' 4 L' + w + ' 4 L' + (w - 30) + ' 40 L' + (-w + 30) + ' 40Z" fill="#2A1A10"/>';
  const n = 14; for (let k = 0; k < n; k++) { const x0 = -w + k * 2 * w / n, x1 = x0 + 2 * w / n; s += '<path d="M' + x0.toFixed(1) + ' 0 L' + x1.toFixed(1) + ' 0 L' + (x1 * (w - 30) / w).toFixed(1) + ' 36 L' + (x0 * (w - 30) / w).toFixed(1) + ' 36Z" fill="' + cols[k % cols.length] + '"/>'; }
  return s + '<path d="M' + (-w) + ' 12 L' + w + ' 12 M' + (-w + 14) + ' 26 L' + (w - 14) + ' 26" stroke="#F7E08A" stroke-width="3" opacity=".7"/>';
}
function goldenStoolSvg(id, bells) {
  const st = ' stroke="#6E4A0C" stroke-width="5" stroke-linejoin="round"';
  let s = '<path d="M-160 -34 L160 -34 L170 -4 L-170 -4Z" fill="url(#' + id + ')"' + st + '/>' +
    '<path d="M-150 -34 L150 -34" stroke="#FFF0B8" stroke-width="4" opacity=".6"/>';
  // four corner posts and the waisted central column
  [-120, 120].forEach(x => { s += '<path d="M' + (x - 14) + ' -34 Q' + x + ' -100 ' + (x - 14) + ' -168 L' + (x + 14) + ' -168 Q' + x + ' -100 ' + (x + 14) + ' -34Z" fill="url(#' + id + ')"' + st + '/>'; });
  s += '<path d="M-60 -34 C-20 -80 -20 -120 -60 -168 L60 -168 C20 -120 20 -80 60 -34Z" fill="url(#' + id + ')"' + st + '/>';
  for (let k = 0; k < 4; k++) { const y = -60 - k * 28; s += '<path d="M-14 ' + y + ' L0 ' + (y - 12) + ' L14 ' + y + ' L0 ' + (y + 12) + 'Z" fill="#8A5E12" opacity=".75"/>'; }
  // crescent seat
  s += '<path d="M-205 -238 Q-170 -176 0 -172 Q170 -176 205 -238 Q214 -226 206 -208 Q170 -150 0 -146 Q-170 -150 -206 -208 Q-214 -226 -205 -238Z" fill="url(#' + id + ')"' + st + '/>' +
    '<path d="M-180 -214 Q-120 -168 0 -164" stroke="#FFF6CF" stroke-width="7" fill="none" stroke-linecap="round" opacity=".65"/>';
  for (let k = -3; k <= 3; k++) s += '<circle cx="' + (k * 46) + '" cy="-158" r="5" fill="#8A5E12" opacity=".7"/>';
  if (bells !== false) [-196, 196].forEach(x => { s += '<path d="M' + x + ' -214 L' + x + ' -168" stroke="#6E4A0C" stroke-width="4"/><path d="M' + (x - 16) + ' -140 Q' + (x - 16) + ' -172 ' + x + ' -172 Q' + (x + 16) + ' -172 ' + (x + 16) + ' -140Z" fill="url(#' + id + ')"' + st + '/><circle cx="' + x + '" cy="-136" r="6" fill="#6E4A0C"/>'; });
  return s;
}
/* the golden spike (44.json): a railroad spike centred on 0,0, about 120 wide and 330 tall, head at the top, tip at the bottom; id must be unique per svg */
function goldSpikeSvg(id, iron) {
  const a = iron ? "#C9CFD8" : "#FFF0B8", b = iron ? "#6E7682" : "#F0C75A", c = iron ? "#3A3F48" : "#B07D22", ink = iron ? "#22252C" : "#7A5514";
  return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="${c}"/><stop offset=".35" stop-color="${a}"/><stop offset=".7" stop-color="${b}"/><stop offset="1" stop-color="${c}"/></linearGradient></defs>` +
    `<path d="M-30 -128 L30 -128 L28 104 L0 168 L-28 104Z" fill="url(#${id})" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/>` +
    `<path d="M-62 -166 L44 -166 Q60 -166 60 -150 L60 -136 Q60 -122 44 -122 L-62 -122 Q-74 -122 -74 -136 L-74 -152 Q-74 -166 -62 -166Z" fill="url(#${id})" stroke="${ink}" stroke-width="6"/>` +
    `<path d="M-16 -110 L-14 96" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".55"/>` +
    (iron ? "" : `<path d="M-22 -80 L22 -80 M-22 -40 L22 -40 M-22 0 L22 0 M-22 40 L22 40" stroke="${ink}" stroke-width="3" opacity=".45"/>`);
}
/* a gold crystal (45.json): an octahedron centred on 0,0, about 260 tall at scale 1, faces in four golds */
function goldCrystalSvg(k) {
  const a = 130 * (k || 1), b = 92 * (k || 1), c = 34 * (k || 1);
  return `<path d="M0 ${-a} L${-b} ${-c * .2} L${-c} ${c} Z" fill="#FFF0B8" stroke="#8A5E12" stroke-width="6" stroke-linejoin="round"/><path d="M0 ${-a} L${-c} ${c} L${b} ${c * .2} Z" fill="#F0C75A" stroke="#8A5E12" stroke-width="6" stroke-linejoin="round"/>` +
    `<path d="M0 ${a} L${-b} ${-c * .2} L${-c} ${c} Z" fill="#D9A93A" stroke="#8A5E12" stroke-width="6" stroke-linejoin="round"/><path d="M0 ${a} L${-c} ${c} L${b} ${c * .2} Z" fill="#B07D22" stroke="#8A5E12" stroke-width="6" stroke-linejoin="round"/>` +
    `<path d="M${-b * .55} ${-a * .32} L${-b * .2} ${-a * .72}" stroke="#FFFFFF" stroke-width="${8 * (k || 1)}" stroke-linecap="round" opacity=".75"/>`;
}
/* ---------- probe: a spacecraft wrapped in gold-coloured insulation (51.json). Centre 0,0, about 420 wide, 400 tall. id must be unique. ---------- */
function probeSvg(id) {
  const crink = [[-84,-120,-30,-60],[-40,-130,20,-90],[10,-100,80,-130],[-80,-40,0,-10],[20,-60,86,-20],[-70,10,-10,40],[30,0,90,30],[-100,60,-30,100],[-20,50,50,90],[40,80,100,120],[-90,110,-20,140],[0,110,70,145]];
  const facets = crink.map(([a,b,c,d], k) => '<path d="M' + a + ' ' + b + ' L' + c + ' ' + (b + 14) + ' L' + (c - 10) + ' ' + d + ' L' + (a + 8) + ' ' + (d - 10) + 'Z" fill="' + (k % 2 ? '#FFF6D2' : '#8A5E12') + '" opacity="' + (k % 2 ? .45 : .28) + '"/>').join("") +
    crink.map(([a,b,c,d]) => '<path d="M' + a + ' ' + b + ' L' + ((a + c) / 2 + 6) + ' ' + ((b + d) / 2 - 8) + ' L' + c + ' ' + d + '" stroke="#7A5010" stroke-width="2.5" fill="none" opacity=".5"/>').join("");
  return '<defs><linearGradient id="' + id + 'f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>' +
    '<linearGradient id="' + id + 'd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#B8C0CA"/></linearGradient>' +
    '<clipPath id="' + id + 'c"><rect x="-90" y="-140" width="180" height="172" rx="14"/><path d="M-112 30 L112 30 L96 150 L-96 150Z"/></clipPath></defs>' +
    '<path d="M70 -40 L215 -92" stroke="#7D8794" stroke-width="7" stroke-linecap="round"/><rect x="204" y="-108" width="30" height="30" rx="6" fill="#D8DDE3" stroke="#4A5260" stroke-width="4"/>' +
    '<g transform="rotate(-24 -100 40)"><rect x="-210" y="28" width="110" height="24" rx="10" fill="#5E6672" stroke="#2A2E36" stroke-width="4"/>' + [-196,-176,-156,-136,-116].map(x => '<path d="M' + x + ' 28 L' + x + ' 52" stroke="#2A2E36" stroke-width="3"/>').join("") + '</g>' +
    '<path d="M-26 150 L-40 192 L-8 192 L-14 150Z M14 150 L8 192 L40 192 L26 150Z" fill="#6E7682" stroke="#2A2E36" stroke-width="4"/>' +
    '<rect x="-90" y="-140" width="180" height="172" rx="14" fill="url(#' + id + 'f)" stroke="#8A5E12" stroke-width="5"/>' +
    '<path d="M-112 30 L112 30 L96 150 L-96 150Z" fill="url(#' + id + 'f)" stroke="#8A5E12" stroke-width="5"/>' +
    '<g clip-path="url(#' + id + 'c)">' + facets + '</g>' +
    '<path d="M-180 -150 Q0 -80 180 -150 Q0 -222 -180 -150Z" fill="url(#' + id + 'd)" stroke="#4A5260" stroke-width="6"/>' +
    '<path d="M-130 -150 Q0 -108 130 -150" stroke="#9AA3AE" stroke-width="3" fill="none"/>' +
    '<path d="M0 -150 L0 -214" stroke="#4A5260" stroke-width="6"/><circle cx="0" cy="-218" r="10" fill="#D8DDE3" stroke="#4A5260" stroke-width="4"/>';
}
/* ---------- folding gold crown (52.json, Tillya Tepe): a band and five tree-shaped peaks that fold down for travel ---------- */
function bactPeakSvg(id, tall) {
  const h = tall ? 150 : 120, s = 'fill="url(#' + id + ')" stroke="#7A5514" stroke-width="4"';
  let p = '<path d="M-7 0 L-4 ' + (-h) + ' L4 ' + (-h) + ' L7 0Z" ' + s + '/>';
  const br = [[-.28, -1], [-.5, 1], [-.72, -1], [-.86, 1]];
  br.forEach(([f, d]) => { const y = h * f; p += '<path d="M0 ' + y.toFixed(0) + ' Q' + (d * 26) + ' ' + (y - 14).toFixed(0) + ' ' + (d * 46) + ' ' + (y - 40).toFixed(0) + '" stroke="#7A5514" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M0 ' + y.toFixed(0) + ' Q' + (d * 26) + ' ' + (y - 14).toFixed(0) + ' ' + (d * 46) + ' ' + (y - 40).toFixed(0) + '" stroke="url(#' + id + ')" stroke-width="5" fill="none" stroke-linecap="round"/>'; });
  br.forEach(([f, d]) => { const x = d * 46, y = h * f - 40; p += '<path d="M' + x + ' ' + (y - 16) + ' Q' + (x + 12) + ' ' + y + ' ' + x + ' ' + (y + 12) + ' Q' + (x - 12) + ' ' + y + ' ' + x + ' ' + (y - 16) + 'Z" ' + s + '/>'; p += '<line x1="' + (x - d * 10) + '" y1="' + (y + 12) + '" x2="' + (x - d * 10) + '" y2="' + (y + 26) + '" stroke="#7A5514" stroke-width="2"/><circle cx="' + (x - d * 10) + '" cy="' + (y + 31) + '" r="6" ' + s + '/>'; });
  p += '<circle cx="0" cy="' + (-h - 14) + '" r="18" ' + s + '/><circle cx="0" cy="' + (-h - 14) + '" r="7" fill="#FFF6D2" opacity=".8"/>';
  return p;
}
function bactBandSvg(id) {
  let b = '<rect x="-236" y="-24" width="472" height="48" rx="12" fill="url(#' + id + ')" stroke="#7A5514" stroke-width="5"/><path d="M-226 -10 L226 -10" stroke="#FFF6D2" stroke-width="4" opacity=".55"/>';
  for (let k = 0; k < 9; k++) { const x = -200 + k * 50; b += '<circle cx="' + x + '" cy="2" r="13" fill="#E3B54A" stroke="#7A5514" stroke-width="4"/><circle cx="' + x + '" cy="2" r="5" fill="' + (k % 2 ? "#3FA88A" : "#C0392B") + '"/>'; }
  return b;
}
const BACT_PEAKS = [[-184, 0], [-92, 0], [0, 1], [92, 0], [184, 0]];
function bactCrownSvg(id) {
  return BACT_PEAKS.map(([x, t]) => '<g transform="translate(' + x + ' -18)">' + bactPeakSvg(id, t) + '</g>').join("") + bactBandSvg(id);
}
/* Crown of the Andes (53.json): gold diadem band, four arches, orb and cross, set with emeralds.
   Centred on the band's top edge at 0,0; about 460 wide, from y -370 (cross) to y 110 (band bottom). */
function andesGrads(id) {
  return hatGrad(id) + '<linearGradient id="' + id + 'e" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9BF2C4"/><stop offset=".45" stop-color="#1FA866"/><stop offset="1" stop-color="#0A4A2C"/></linearGradient>';
}
function andesEm(id, x, y, r, rot) {
  const p = [[0, -r], [r * .7, -r * .55], [r * .7, r * .55], [0, r], [-r * .7, r * .55], [-r * .7, -r * .55]].map(([a, b]) => (x + a).toFixed(1) + "," + (y + b).toFixed(1)).join(" ");
  return '<g transform="rotate(' + (rot || 0) + ' ' + x + ' ' + y + ')"><polygon points="' + p + '" fill="url(#' + id + 'e)" stroke="#06331E" stroke-width="' + Math.max(2, r * .16).toFixed(1) + '"/><path d="M' + (x - r * .3).toFixed(1) + ' ' + (y - r * .45).toFixed(1) + ' L' + (x + r * .1).toFixed(1) + ' ' + (y - r * .6).toFixed(1) + '" stroke="#E6FFF2" stroke-width="' + Math.max(2, r * .18).toFixed(1) + '" stroke-linecap="round" opacity=".8"/></g>';
}
// emerald positions, in drawing order, so scenes can light them one by one
function andesGemSpots() {
  const g = [];
  for (let k = 0; k < 9; k++) { const x = -190 + k * 47.5, y = 52 + 14 * (1 - Math.pow(x / 220, 2)); g.push([x, y, k === 4 ? 26 : 16, "band"]); }
  const arch = (x0, ctl) => { for (let k = 1; k <= 5; k++) { const u = k / 6, x = (1 - u) * (1 - u) * x0 + 2 * (1 - u) * u * ctl + 0, y = (1 - u) * (1 - u) * 0 + 2 * (1 - u) * u * -300 + u * u * -250; g.push([x, y, 11, "arch"]); } };
  arch(-205, -230); arch(205, 230); arch(-85, -95); arch(85, 95);
  g.push([0, -292, 12, "top"], [0, -338, 9, "top"]);
  return g;
}
function andesBandSvg(id) {
  let b = '<path d="M-222 0 Q0 30 222 0 L212 96 Q0 128 -212 96Z" fill="url(#' + id + ')" stroke="#7A5514" stroke-width="6"/>' +
    '<path d="M-214 14 Q0 42 214 14" stroke="#FFF6D2" stroke-width="5" fill="none" opacity=".55"/><path d="M-210 84 Q0 114 210 84" stroke="#8A5E12" stroke-width="5" fill="none" opacity=".6"/>';
  for (let k = 0; k < 8; k++) { const x = -166 + k * 47.5; b += '<path d="M' + x.toFixed(1) + ' ' + (36 + 8 * (1 - Math.pow(x / 220, 2))).toFixed(1) + ' q8 10 0 22 q-8 -10 0 -22Z" fill="#B07D22" opacity=".8"/>'; }
  return b;
}
function andesArchesSvg(id) {
  const a = (x0, ctl) => '<path d="M' + x0 + ' 4 Q' + ctl + ' -300 0 -250" stroke="#7A5514" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M' + x0 + ' 4 Q' + ctl + ' -300 0 -250" stroke="url(#' + id + ')" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M' + x0 + ' 4 Q' + ctl + ' -300 0 -250" stroke="#FFF6D2" stroke-width="4" fill="none" opacity=".5" stroke-dasharray="3 16"/>';
  return a(-85, -95) + a(85, 95) + a(-205, -230) + a(205, 230);
}
function andesTopSvg(id) {
  return '<circle cx="0" cy="-286" r="36" fill="url(#' + id + ')" stroke="#7A5514" stroke-width="6"/><path d="M-36 -286 L36 -286" stroke="#7A5514" stroke-width="5"/>' +
    '<rect x="-10" y="-372" width="20" height="58" rx="5" fill="url(#' + id + ')" stroke="#7A5514" stroke-width="4"/><rect x="-28" y="-352" width="56" height="18" rx="5" fill="url(#' + id + ')" stroke="#7A5514" stroke-width="4"/>';
}
function andesGemsSvg(id, filter) { return andesGemSpots().filter(g => !filter || g[3] === filter).map(([x, y, r], k) => andesEm(id, x, y, r, (k * 23) % 30 - 15)).join(""); }
function andesCrownSvg(id) {
  return andesArchesSvg(id) + andesGemsSvg(id, "arch") + andesTopSvg(id) + andesGemsSvg(id, "top") + andesBandSvg(id) + andesGemsSvg(id, "band");
}

/* St Edward's Crown (60.json): a generic drawing of a solid gold crown with a purple cap, an ermine band, crosses and fleurs on the rim,
   two dipping arches, a monde and a cross. Base centre at 0,0; about 250 wide, the cross tip at about y -330. */
function edGrads(id) {
  return hatGrad(id) +
    '<linearGradient id="' + id + 'p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A4AB8"/><stop offset=".6" stop-color="#5A2482"/><stop offset="1" stop-color="#3A1258"/></linearGradient>' +
    '<linearGradient id="' + id + 'o" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E8C878"/><stop offset=".5" stop-color="#B8903C"/><stop offset="1" stop-color="#6E5018"/></linearGradient>';
}
// gem spots on the band and the arches: [x, y, r, colour]
function edGemSpots() {
  const c = ["#D8263C", "#3E7FE0", "#2FBF7F", "#9B5BD8", "#F2B33A"];
  const g = [[-88, -49, 12, c[0]], [-44, -49, 10, c[1]], [0, -49, 14, c[3]], [44, -49, 10, c[2]], [88, -49, 12, c[0]]];
  [[-1, 0], [1, 1]].forEach(([s, o]) => { for (let k = 1; k <= 3; k++) { const u = k / 4, x0 = s * 104, cx = s * 128, ex = s * 8; const x = (1 - u) * (1 - u) * x0 + 2 * (1 - u) * u * cx + u * u * ex, y = (1 - u) * (1 - u) * -78 + 2 * (1 - u) * u * -278 + u * u * -226; g.push([x, y, 8, c[(k + o) % 5]]); } });
  return g;
}
function edGem(x, y, r, col, dia) {
  if (dia) return '<path d="M' + x + ' ' + (y - r) + ' L' + (x + r) + ' ' + y + ' L' + x + ' ' + (y + r) + ' L' + (x - r) + ' ' + y + 'Z" fill="#F4FAFF" stroke="#7A8FA8" stroke-width="2.5"/><path d="M' + (x - r * .4) + ' ' + (y - r * .2) + ' L' + x + ' ' + (y - r * .6) + '" stroke="#FFFFFF" stroke-width="2"/>';
  return '<ellipse cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" rx="' + r + '" ry="' + (r * 1.15).toFixed(1) + '" fill="' + col + '" stroke="#4A2E08" stroke-width="3"/><ellipse cx="' + (x - r * .3).toFixed(1) + '" cy="' + (y - r * .4).toFixed(1) + '" rx="' + (r * .3).toFixed(1) + '" ry="' + (r * .22).toFixed(1) + '" fill="#FFFFFF" opacity=".7"/>';
}
function edGemsSvg(dia) { return edGemSpots().map(([x, y, r, c]) => edGem(x, y, r, c, dia)).join(""); }
function edCross(id, x, y, s) { return '<path d="M' + x + ' ' + (y - s) + ' L' + (x + s * .3) + ' ' + (y - s * .3) + ' L' + (x + s) + ' ' + y + ' L' + (x + s * .3) + ' ' + (y + s * .3) + ' L' + x + ' ' + (y + s) + ' L' + (x - s * .3) + ' ' + (y + s * .3) + ' L' + (x - s) + ' ' + y + ' L' + (x - s * .3) + ' ' + (y - s * .3) + 'Z" fill="url(#' + id + ')" stroke="#7A5210" stroke-width="3"/>'; }
function edFleur(id, x, y, s) { return '<path d="M' + x + ' ' + (y + s) + ' Q' + (x - s * .2) + ' ' + y + ' ' + x + ' ' + (y - s) + ' Q' + (x + s * .2) + ' ' + y + ' ' + x + ' ' + (y + s) + 'Z M' + x + ' ' + (y + s) + ' Q' + (x - s * 1.1) + ' ' + (y + s * .1) + ' ' + (x - s * .8) + ' ' + (y - s * .5) + ' Q' + (x - s * .3) + ' ' + y + ' ' + x + ' ' + (y + s) + 'Z M' + x + ' ' + (y + s) + ' Q' + (x + s * 1.1) + ' ' + (y + s * .1) + ' ' + (x + s * .8) + ' ' + (y - s * .5) + ' Q' + (x + s * .3) + ' ' + y + ' ' + x + ' ' + (y + s) + 'Z" fill="url(#' + id + ')" stroke="#7A5210" stroke-width="3"/>'; }
// the crown without stones (stones are added by edGemsSvg so scenes can move them)
function edCrownBodySvg(id) {
  const arch = (s) => { const d = 'M' + (s * 104) + ' -78 Q' + (s * 128) + ' -278 ' + (s * 8) + ' -226'; return '<path d="' + d + '" stroke="#7A5210" stroke-width="26" fill="none" stroke-linecap="round"/><path d="' + d + '" stroke="url(#' + id + ')" stroke-width="18" fill="none" stroke-linecap="round"/><path d="' + d + '" stroke="#FFF6D2" stroke-width="4" fill="none" opacity=".55"/>'; };
  let b = '<path d="M-110 -70 Q-120 -246 0 -232 Q120 -246 110 -70Z" fill="url(#' + id + 'p)" stroke="#2A0A40" stroke-width="5"/>' +
    '<path d="M-70 -110 Q-80 -190 -20 -206" stroke="#B88AE0" stroke-width="10" fill="none" opacity=".45" stroke-linecap="round"/>' +
    arch(-1) + arch(1) +
    '<circle cx="0" cy="-252" r="24" fill="url(#' + id + ')" stroke="#7A5210" stroke-width="5"/><path d="M-24 -252 L24 -252 M0 -276 L0 -228" stroke="#7A5210" stroke-width="4"/>' + edCross(id, 0, -300, 26) +
    edCross(id, -96, -94, 20) + edFleur(id, -48, -92, 18) + edCross(id, 0, -96, 22) + edFleur(id, 48, -92, 18) + edCross(id, 96, -94, 20) +
    '<rect x="-122" y="-72" width="244" height="46" rx="8" fill="url(#' + id + ')" stroke="#7A5210" stroke-width="5"/><path d="M-114 -64 L114 -64" stroke="#FFF6D2" stroke-width="4" opacity=".6"/>' +
    [-66, -22, 22, 66].map(x => '<circle cx="' + x + '" cy="-49" r="5" fill="#FFF8E8" stroke="#8A7A5A" stroke-width="2"/>').join("") +
    '<rect x="-128" y="-30" width="256" height="40" rx="18" fill="#FBF8F0" stroke="#B8AE98" stroke-width="4"/>';
  for (let k = 0; k < 10; k++) { const x = -108 + k * 24; b += '<path d="M' + x + ' ' + (-18 + (k % 2) * 10) + ' q4 6 0 12 q-4 -6 0 -12Z" fill="#1B120C"/>'; }
  return b;
}
// the Cellini Salt Cellar (Saliera, finished 1543), simplified for the series (116.json): an ebony base with gold bands and medallions, a gold top with blue sea and green land enamel, Neptune (left, bearded, with his trident) and Tellus (right) reclining face to face, a little gold ship (the salt) and a little temple (the pepper). Base bottom centre at 0,0, about 350 wide, the trident tip about 270 up
function slGrads(id) {
  return `<linearGradient id="${id}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="${id}e" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A3428"/><stop offset="1" stop-color="#170E0A"/></linearGradient>`;
}
function slFigure(id, man) {
  const G = `url(#${id}g)`, S = "#7A5210", L = "#E3B54A";
  return `<path d="M-6 -96 Q30 -104 58 -86 L66 -78" stroke="${S}" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M-6 -96 Q30 -104 58 -86 L66 -78" stroke="${L}" stroke-width="17" fill="none" stroke-linecap="round"/>` +
    `<path d="M2 -110 Q16 -82 40 -84" stroke="${S}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M2 -110 Q16 -82 40 -84" stroke="${L}" stroke-width="15" fill="none" stroke-linecap="round"/>` +
    `<ellipse cx="-16" cy="-132" rx="25" ry="46" transform="rotate(-24 -16 -132)" fill="${G}" stroke="${S}" stroke-width="4"/>` +
    `<path d="M-30 -160 Q-62 -136 -66 -100" stroke="${S}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M-30 -160 Q-62 -136 -66 -100" stroke="${L}" stroke-width="10" fill="none" stroke-linecap="round"/>` +
    `<circle cx="-34" cy="-192" r="21" fill="${G}" stroke="${S}" stroke-width="4"/>` +
    (man ? `<path d="M-50 -186 Q-46 -160 -30 -164 Q-18 -170 -16 -186 Q-30 -176 -50 -186Z" fill="#C9962E" stroke="${S}" stroke-width="2.5"/><path d="M-54 -200 Q-34 -222 -14 -200" stroke="#C9962E" stroke-width="7" fill="none" stroke-linecap="round"/>` +
      `<path d="M-14 -150 Q4 -168 10 -170" stroke="${S}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M-14 -150 Q4 -168 10 -170" stroke="${L}" stroke-width="8" fill="none" stroke-linecap="round"/>` +
      `<path d="M0 -70 L22 -270" stroke="${S}" stroke-width="8" stroke-linecap="round"/><path d="M0 -70 L22 -270" stroke="${L}" stroke-width="4" stroke-linecap="round"/><path d="M4 -262 Q22 -246 40 -258 M22 -270 L24 -244 M4 -262 L2 -284 M40 -258 L44 -280 M22 -270 L23 -294" stroke="${S}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M4 -262 Q22 -246 40 -258 M4 -262 L2 -284 M40 -258 L44 -280 M22 -270 L23 -294" stroke="${L}" stroke-width="3.5" fill="none" stroke-linecap="round"/>`
      : `<path d="M-56 -200 Q-36 -226 -14 -202 Q-6 -186 -12 -176" stroke="#C9962E" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="-44" cy="-214" r="9" fill="#C9962E" stroke="${S}" stroke-width="2"/>`);
}
function slSaliera(id) {
  const G = `url(#${id}g)`, S = "#7A5210";
  return `<path d="M-176 0 L-168 -58 Q0 -74 168 -58 L176 0 Q0 14 -176 0Z" fill="url(#${id}e)" stroke="#0E0806" stroke-width="5"/>` +
    `<path d="M-171 -42 Q0 -58 171 -42" stroke="#E3B54A" stroke-width="6" fill="none"/><path d="M-174 -10 Q0 4 174 -10" stroke="#B07D22" stroke-width="4" fill="none"/>` +
    [-126, -63, 0, 63, 126].map(x => `<ellipse cx="${x}" cy="-25" rx="15" ry="10" fill="${G}" stroke="${S}" stroke-width="2.5"/>`).join("") +
    `<ellipse cx="0" cy="-66" rx="166" ry="24" fill="${G}" stroke="${S}" stroke-width="4"/>` +
    `<path d="M-150 -70 Q-120 -80 -90 -70 Q-60 -60 -30 -70 Q-12 -76 0 -72 L0 -58 Q-80 -50 -150 -62Z" fill="#2E6FB8" opacity=".92"/><path d="M-140 -68 Q-120 -74 -100 -68 M-80 -64 Q-60 -70 -40 -64" stroke="#BFE0FF" stroke-width="3" fill="none"/>` +
    `<path d="M0 -72 Q40 -80 80 -72 Q120 -64 150 -70 L150 -62 Q80 -50 0 -58Z" fill="#3E8A4A" opacity=".92"/>` +
    `<g transform="translate(-60 0)">${slFigure(id, true)}</g><g transform="translate(60 0) scale(-1 1)">${slFigure(id, false)}</g>` +
    `<g transform="translate(-108 -78)"><path d="M-44 -6 Q0 22 44 -6 L34 -22 L-34 -22Z" fill="${G}" stroke="${S}" stroke-width="4"/><ellipse class="slsalt" cx="0" cy="-22" rx="30" ry="8" fill="#FFFFFF" stroke="#C9CFD8" stroke-width="2"/><path d="M40 -10 Q58 -30 50 -44" stroke="#E3B54A" stroke-width="6" fill="none" stroke-linecap="round"/></g>` +
    `<g transform="translate(108 -80)"><rect x="-26" y="-34" width="52" height="34" fill="${G}" stroke="${S}" stroke-width="4"/><path d="M-14 -34 L-14 0 M0 -34 L0 0 M14 -34 L14 0" stroke="${S}" stroke-width="3"/><path d="M-34 -34 L0 -56 L34 -34Z" fill="${G}" stroke="${S}" stroke-width="4"/></g>`;
}
/* ---------- the Golden Owl (117.json): an original cartoon owl, not the real sculpture. Feet at 0,0, about 300 tall, 260 wide.
   kind "gold": gold body, silver wings, diamond chips round the eyes (the prize); "copy": a plain dull owl with no shine (the buried replica, material never shown) ---------- */
function goOwlGrads(id) {
  const lg = (k, a, b, c) => `<linearGradient id="${id}${k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${a}"/><stop offset=".55" stop-color="${b}"/><stop offset="1" stop-color="${c}"/></linearGradient>`;
  return lg("g", "#FFF0B8", "#F0C75A", "#B07D22") + lg("s", "#FFFFFF", "#C9D0DA", "#7E8794") + lg("c", "#A39A88", "#857C6A", "#5E5748");
}
function goOwl(id, kind) {
  const cp = kind === "copy", B = cp ? `url(#${id}c)` : `url(#${id}g)`, Wg = cp ? `url(#${id}c)` : `url(#${id}s)`, S = cp ? "#3E3A30" : "#7A5210";
  return `<path d="M-30 -6 L-44 6 M-30 -6 L-30 8 M-30 -6 L-16 6 M30 -6 L16 6 M30 -6 L30 8 M30 -6 L44 6" stroke="${S}" stroke-width="8" stroke-linecap="round"/>` +
    `<path d="M-116 -250 L-96 -306 L-60 -262 Q0 -286 60 -262 L96 -306 L116 -250 Q134 -150 104 -60 Q70 -6 0 -4 Q-70 -6 -104 -60 Q-134 -150 -116 -250Z" fill="${B}" stroke="${S}" stroke-width="7" stroke-linejoin="round"/>` +
    `<path d="M-112 -200 Q-150 -120 -92 -40 Q-70 -110 -88 -190Z" fill="${Wg}" stroke="${cp ? S : "#5E6672"}" stroke-width="6"/><path d="M112 -200 Q150 -120 92 -40 Q70 -110 88 -190Z" fill="${Wg}" stroke="${cp ? S : "#5E6672"}" stroke-width="6"/>` +
    (cp ? "" : `<path d="M-104 -170 Q-118 -120 -96 -70 M104 -170 Q118 -120 96 -70" stroke="#FFFFFF" stroke-width="5" fill="none" opacity=".7"/>`) +
    [[-40, -120], [0, -100], [40, -120], [-20, -70], [20, -70]].map(([x, y]) => `<path d="M${x - 16} ${y} Q${x} ${y + 18} ${x + 16} ${y}" stroke="${S}" stroke-width="5" fill="none" opacity=".55"/>`).join("") +
    `<circle cx="-46" cy="-200" r="44" fill="${cp ? "#6E6656" : Wg}" stroke="${S}" stroke-width="6"/><circle cx="46" cy="-200" r="44" fill="${cp ? "#6E6656" : Wg}" stroke="${S}" stroke-width="6"/>` +
    `<circle cx="-46" cy="-200" r="24" fill="${cp ? "#3E3A30" : "#1B120C"}"/><circle cx="46" cy="-200" r="24" fill="${cp ? "#3E3A30" : "#1B120C"}"/>` +
    (cp ? "" : `<circle cx="-54" cy="-208" r="8" fill="#FFFFFF"/><circle cx="38" cy="-208" r="8" fill="#FFFFFF"/>` +
      Array.from({ length: 16 }, (_, k) => { const a = k / 8 * Math.PI, side = k < 8 ? -46 : 46; return `<path class="godia" d="M0 -6 L5 0 L0 6 L-5 0Z" fill="#E8F6FF" stroke="#7FB8E0" stroke-width="1.5" transform="translate(${(side + Math.cos(a) * 44).toFixed(1)} ${(-200 + Math.sin(a) * 44).toFixed(1)})"/>`; }).join("")) +
    `<path d="M-16 -168 L16 -168 L0 -136Z" fill="${cp ? "#4E483C" : "#C9962E"}" stroke="${S}" stroke-width="5" stroke-linejoin="round"/>`;
}
/* ---------- golden hare (119.json, the Masquerade hunt): an original cartoon hare, NOT Kit Williams' jewel. Sitting, facing right, feet at 0,0, about 400 tall with the ears, about 360 wide.
   kind "gold": gold body, red ruby eye (class ghruby), small turquoise cabochons (class ghturq); kind "clay": the same shape as a plain terracotta casket with a lid line, no gems ---------- */
function ghHareGrads(id) {
  const lg = (k, a, b, c) => `<linearGradient id="${id}${k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${a}"/><stop offset=".55" stop-color="${b}"/><stop offset="1" stop-color="${c}"/></linearGradient>`;
  return lg("g", "#FFF0B8", "#F0C75A", "#B07D22") + lg("c", "#E09A6A", "#B8643A", "#7E3E1E");
}
function ghHare(id, kind) {
  const cl = kind === "clay", B = `url(#${id}${cl ? "c" : "g"})`, S = cl ? "#5A2A12" : "#7A5210";
  return `<path d="M70 -232 Q34 -350 58 -404 Q100 -366 106 -246Z" fill="${B}" stroke="${S}" stroke-width="7" stroke-linejoin="round"/>` +
    `<path d="M104 -240 Q112 -372 150 -398 Q166 -330 134 -236Z" fill="${B}" stroke="${S}" stroke-width="7" stroke-linejoin="round"/>` +
    (cl ? "" : `<path d="M66 -260 Q54 -330 64 -372 M114 -258 Q124 -330 144 -370" stroke="#FFF6D2" stroke-width="7" fill="none" opacity=".6" stroke-linecap="round"/>`) +
    `<circle cx="-170" cy="-104" r="30" fill="${B}" stroke="${S}" stroke-width="6"/>` +
    `<path d="M-164 -6 Q-190 -120 -108 -170 Q-24 -218 70 -190 Q130 -166 128 -100 L120 -6Z" fill="${B}" stroke="${S}" stroke-width="7" stroke-linejoin="round"/>` +
    `<path d="M-150 -24 Q-152 -136 -44 -126 Q24 -110 8 -10" stroke="${S}" stroke-width="6" fill="none" opacity=".7"/>` +
    `<path d="M72 -110 L80 -6 M106 -110 L112 -6" stroke="${S}" stroke-width="6" fill="none" opacity=".7"/>` +
    `<ellipse cx="124" cy="-206" rx="66" ry="48" fill="${B}" stroke="${S}" stroke-width="7"/>` +
    `<ellipse cx="-30" cy="-2" rx="150" ry="10" fill="${S}" opacity=".25"/>` +
    (cl ? `<path d="M-150 -132 Q0 -150 126 -132" stroke="${S}" stroke-width="5" fill="none" stroke-dasharray="14 8"/><circle cx="146" cy="-214" r="9" fill="${S}" opacity=".6"/>` :
      `<path d="M-120 -150 Q-60 -196 20 -194" stroke="#FFF6D2" stroke-width="9" fill="none" opacity=".55" stroke-linecap="round"/>` +
      [[-70, -150], [0, -168], [-120, -86], [40, -120]].map(([x, y]) => `<g class="ghturq" transform="translate(${x} ${y})">${[0, 1, 2, 3, 4].map(k => `<circle cx="${(Math.cos(k * 1.2566) * 13).toFixed(1)}" cy="${(Math.sin(k * 1.2566) * 13).toFixed(1)}" r="7" fill="#F0C75A" stroke="${S}" stroke-width="2"/>`).join("")}<circle r="10" fill="#3FC1C0" stroke="#1E7A78" stroke-width="3"/><circle cx="-3" cy="-3" r="3" fill="#E8FFFF"/></g>`).join("") +
      `<g class="ghruby"><circle cx="146" cy="-216" r="14" fill="#C8102E" stroke="#5A0A14" stroke-width="4"/><circle cx="141" cy="-221" r="4.5" fill="#FFD0D8"/></g>`) +
    `<path d="M182 -200 Q192 -196 186 -188" stroke="${S}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M160 -184 Q170 -176 180 -184" stroke="${S}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>`;
}
function edCrownSvg(id, dia) { return edCrownBodySvg(id) + edGemsSvg(dia); }
// an older, simpler open crown (the medieval one), base centre 0,0
function edOldCrownSvg(id) {
  return '<path d="M-118 0 L-118 -70 L-96 -70 L-84 -128 L-60 -70 L-24 -70 L0 -146 L24 -70 L60 -70 L84 -128 L96 -70 L118 -70 L118 0Z" fill="url(#' + id + 'o)" stroke="#5A3A0A" stroke-width="6" stroke-linejoin="round"/>' +
    '<rect x="-124" y="-44" width="248" height="44" rx="6" fill="url(#' + id + 'o)" stroke="#5A3A0A" stroke-width="5"/>' +
    [[-80, "#A81E2E"], [-26, "#2E5EA8"], [26, "#1E8A5A"], [80, "#A81E2E"]].map(([x, c]) => '<rect x="' + (x - 9) + '" y="-32" width="18" height="20" rx="4" fill="' + c + '" stroke="#3A2408" stroke-width="3"/>').join("") +
    [[-84, -132], [0, -150], [84, -132]].map(([x, y]) => '<circle cx="' + x + '" cy="' + y + '" r="9" fill="#F2E2B0" stroke="#5A3A0A" stroke-width="3"/>').join("");
}

/* Golden Rock, Kyaiktiyo (55.json): a gilded granite boulder on a tiny contact point, a small pagoda on top.
   Contact point at 0,0; the boulder rises to about y -280 (about 340 wide), the pagoda to about y -525. */
function goldRockGrads(id) {
  return '<linearGradient id="' + id + 'r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".4" stop-color="#F0C75A"/><stop offset="1" stop-color="#A8701A"/></linearGradient>' +
    '<linearGradient id="' + id + 'p" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#B07D22"/><stop offset=".45" stop-color="#FFE9A0"/><stop offset="1" stop-color="#B07D22"/></linearGradient>' +
    '<radialGradient id="' + id + 'g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient>';
}
const GOLDROCK_PATH = "M-6 0 C-96 -6 -168 -60 -170 -140 C-172 -226 -100 -284 4 -284 C110 -284 172 -222 170 -138 C168 -58 98 -8 -6 0Z";
// leaf squares on the face, in the order pilgrims press them on
function goldRockLeafSpots() {
  const out = [];
  for (let k = 0; k < 34; k++) { const a = k * 2.39996, r = 18 + 128 * Math.sqrt((k + .5) / 34); const x = Math.cos(a) * r * 1.05, y = -142 + Math.sin(a) * r * .86; out.push([x, y, (k * 37) % 40 - 20]); }
  return out;
}
function goldRockBodySvg(id) {
  return '<path d="' + GOLDROCK_PATH + '" fill="url(#' + id + 'r)" stroke="#6E4A10" stroke-width="7" stroke-linejoin="round"/>' +
    goldRockLeafSpots().map(([x, y, r], k) => '<rect x="' + (x - 13).toFixed(1) + '" y="' + (y - 13).toFixed(1) + '" width="26" height="26" rx="3" transform="rotate(' + r + ' ' + x.toFixed(1) + ' ' + y.toFixed(1) + ')" fill="' + (k % 3 ? "#FFE9A0" : "#D9A63A") + '" opacity=".38"/>').join("") +
    '<path d="M-120 -200 Q-60 -262 30 -262" stroke="#FFF7D6" stroke-width="16" fill="none" stroke-linecap="round" opacity=".6"/>' +
    '<path d="M120 -60 Q60 -20 -10 -14" stroke="#7A5010" stroke-width="8" fill="none" stroke-linecap="round" opacity=".45"/>';
}
function goldRockPagodaSvg(id) {
  return '<g transform="translate(-6 -280)"><rect x="-70" y="-16" width="140" height="18" rx="4" fill="url(#' + id + 'p)" stroke="#6E4A10" stroke-width="4"/>' +
    '<rect x="-54" y="-34" width="108" height="20" rx="4" fill="url(#' + id + 'p)" stroke="#6E4A10" stroke-width="4"/>' +
    '<rect x="-40" y="-50" width="80" height="18" rx="4" fill="url(#' + id + 'p)" stroke="#6E4A10" stroke-width="4"/>' +
    '<path d="M-38 -50 Q-44 -120 0 -150 Q44 -120 38 -50Z" fill="url(#' + id + 'p)" stroke="#6E4A10" stroke-width="5"/>' +
    [0, 1, 2, 3].map(k => '<rect x="' + (-16 + k * 3) + '" y="' + (-162 - k * 14) + '" width="' + (32 - k * 6) + '" height="12" rx="4" fill="url(#' + id + 'p)" stroke="#6E4A10" stroke-width="3"/>').join("") +
    '<path d="M-8 -206 Q0 -236 0 -246 Q0 -236 8 -206Z" fill="url(#' + id + 'p)" stroke="#6E4A10" stroke-width="3"/>' +
    '<path d="M-14 -238 L0 -252 L14 -238Z" fill="#FFE9A0" stroke="#6E4A10" stroke-width="3"/><circle cx="0" cy="-256" r="5" fill="#FFFFFF"/></g>';
}
function goldRockSvg(id) { return goldRockBodySvg(id) + goldRockPagodaSvg(id); }
// Chuk Kam (145.json): the two Chinese characters drawn as outline paths (Noto Sans CJK HK Black, SIL OFL), so they never depend on a CJK font being installed where the reel renders. Each glyph sits in a 1000 x 1000 box, y down, baseline at 880.
const CK_GLYPH = { qian: "M762 29C595 79 336 114 97 131C113 163 132 223 136 260C227 254 323 246 418 235V414H42V556H418V974H575V556H961V414H575V214C680 198 782 177 872 152Z", wan: "M57 90V232H270C263 466 258 710 11 852C50 881 94 932 116 972C297 858 369 692 400 512H711C701 698 686 791 662 813C648 825 635 827 614 827C583 827 517 827 450 821C478 861 499 923 502 964C567 966 635 967 677 961C726 955 762 943 795 904C835 857 852 735 866 434C868 416 869 372 869 372H417C420 325 423 279 424 232H944V90Z", zu: "M296 203H717V306H296ZM186 495C172 629 130 789 29 872C59 894 108 941 132 970C187 924 228 860 260 788C368 933 525 968 721 968H930C937 927 959 860 979 827C916 829 780 830 730 829C680 829 631 826 585 819V683H906V549H585V444H872V64H151V444H435V769C384 739 342 695 313 631C323 591 331 552 338 513Z", jin: "M479 13C384 162 205 254 15 305C52 342 92 398 112 440C150 427 188 412 224 396V442H420V528H115V658H230L170 683C199 726 229 782 245 825H64V957H938V825H745C773 787 806 736 838 686L759 658H881V528H577V442H769V384C809 403 850 419 891 433C913 396 958 337 991 306C842 268 686 195 589 115L617 74ZM635 309H383C426 280 467 248 504 212C544 246 588 279 635 309ZM420 658V825H305L378 793C365 755 335 702 304 658ZM577 658H691C672 706 643 764 618 803L672 825H577Z" };
function ckGlyph(which, cx, cy, h, fill, extra) { const k = h / 1000; return '<g transform="translate(' + (cx - h / 2).toFixed(1) + ' ' + (cy - h / 2).toFixed(1) + ') scale(' + k.toFixed(4) + ')" fill="' + fill + '"' + (extra ? ' ' + extra : '') + '><path d="' + CK_GLYPH[which] + '"/></g>'; }
function ckChars(cx, cy, h, fill, extra) { return '<g' + (extra ? ' ' + extra : '') + '>' + ckGlyph("zu", cx - h / 2, cy, h, fill) + ckGlyph("jin", cx + h / 2, cy, h, fill) + '</g>'; }
function propEsc(v) { return String(v).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]); }
/* ---------- Peacock Throne (58.json): Shah Jahan's jewelled gold throne with a peacock on the canopy and a fanned tail behind the back.
   Base centre 0,0, about 380 wide and 440 tall. ptThroneDefs(id) once per svg; ptThroneParts(id) returns the parts so scenes can build or break it piece by piece. ---------- */
function ptThroneDefs(id) {
  const lg = (k, a, b, c) => '<linearGradient id="' + id + k + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + a + '"/>' + (c ? '<stop offset=".55" stop-color="' + b + '"/><stop offset="1" stop-color="' + c + '"/>' : '<stop offset="1" stop-color="' + b + '"/>') + '</linearGradient>';
  return lg("g", "#FFF0B8", "#F0C75A", "#B07D22") + lg("d", "#E8B848", "#B07D22", "#7A5210") + lg("r", "#D8424E", "#9A1E2A") + lg("f", "#2FA59A", "#1E6E7A", "#16485E") + lg("b", "#3E7FD0", "#1E4A9A");
}
function ptGem(x, y, r, kind) {
  if (kind === "ruby") return '<path d="M' + x + ' ' + (y - r) + ' L' + (x + r) + ' ' + y + ' L' + x + ' ' + (y + r) + ' L' + (x - r) + ' ' + y + 'Z" fill="#E0384A" stroke="#6A0E18" stroke-width="3"/><path d="M' + (x - r * .4) + ' ' + (y - r * .2) + ' L' + x + ' ' + (y - r * .7) + '" stroke="#FFC4CA" stroke-width="3" stroke-linecap="round"/>';
  if (kind === "emerald") return '<rect x="' + (x - r * .75) + '" y="' + (y - r) + '" width="' + (r * 1.5) + '" height="' + (r * 2) + '" rx="' + (r * .3) + '" fill="#2FBF7A" stroke="#0E5A34" stroke-width="3"/><rect x="' + (x - r * .35) + '" y="' + (y - r * .6) + '" width="' + (r * .7) + '" height="' + (r * 1.2) + '" fill="#8FF0C0" opacity=".55"/>';
  if (kind === "pearl") return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="#FFFDF4" stroke="#B8AE98" stroke-width="2"/><circle cx="' + (x - r * .35) + '" cy="' + (y - r * .35) + '" r="' + (r * .3) + '" fill="#FFFFFF"/>';
  // diamond
  return '<path d="M' + (x - r) + ' ' + (y - r * .3) + ' L' + (x - r * .5) + ' ' + (y - r) + ' L' + (x + r * .5) + ' ' + (y - r) + ' L' + (x + r) + ' ' + (y - r * .3) + ' L' + x + ' ' + (y + r) + 'Z" fill="#E6F6FF" stroke="#5A7A9A" stroke-width="3"/><path d="M' + (x - r) + ' ' + (y - r * .3) + ' L' + (x + r) + ' ' + (y - r * .3) + ' M' + (x - r * .5) + ' ' + (y - r) + ' L' + x + ' ' + (y + r) + ' L' + (x + r * .5) + ' ' + (y - r) + '" stroke="#8AB4D4" stroke-width="2" fill="none"/>';
}
function ptThroneParts(id) {
  const G = 'url(#' + id + 'g)', D = 'url(#' + id + 'd)', E = '#7A5210';
  const P = {};
  // the fanned peacock tail behind the back: 13 feathers on a half circle around 0,-230
  P.fan = Array.from({ length: 13 }, (_, k) => { const a = (-90 + (k - 6) * 14) * Math.PI / 180, L = 190, x = Math.cos(a) * L, y = -230 + Math.sin(a) * L;
    return '<path d="M0 -230 L' + x.toFixed(1) + ' ' + y.toFixed(1) + '" stroke="#C9A24B" stroke-width="5"/><ellipse cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" rx="30" ry="42" transform="rotate(' + ((k - 6) * 14) + ' ' + x.toFixed(1) + ' ' + y.toFixed(1) + ')" fill="url(#' + id + 'f)" stroke="#0E3A3A" stroke-width="3"/>' +
      '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="16" fill="' + G + '" stroke="' + E + '" stroke-width="2"/><circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="9" fill="url(#' + id + 'b)"/>'; }).join("");
  // two slim pillars holding the canopy
  P.pillars = [-160, 160].map(x => '<rect x="' + (x - 14) + '" y="-372" width="28" height="302" rx="8" fill="' + G + '" stroke="' + E + '" stroke-width="4"/>' + [-330, -270, -210, -150].map(y => '<rect x="' + (x - 18) + '" y="' + y + '" width="36" height="10" rx="4" fill="' + D + '"/>').join("")).join("");
  // the throne back: a cusped Mughal arch panel
  P.back = '<path d="M-104 -150 L-104 -290 Q-104 -330 -60 -340 Q-30 -346 0 -372 Q30 -346 60 -340 Q104 -330 104 -290 L104 -150Z" fill="' + G + '" stroke="' + E + '" stroke-width="6"/>' +
    '<path d="M-74 -160 L-74 -280 Q-74 -306 -44 -312 Q-20 -318 0 -340 Q20 -318 44 -312 Q74 -306 74 -280 L74 -160Z" fill="' + D + '" opacity=".55"/>';
  // stepped base
  P.base = '<rect x="-190" y="-34" width="380" height="34" rx="6" fill="' + D + '" stroke="' + E + '" stroke-width="5"/><rect x="-166" y="-66" width="332" height="34" rx="6" fill="' + G + '" stroke="' + E + '" stroke-width="5"/>' +
    [-120, -40, 40, 120].map(x => '<rect x="' + (x - 18) + '" y="-26" width="36" height="16" rx="4" fill="#FFF0B8" opacity=".5"/>').join("");
  // seat box with legs and the red cushion
  P.seat = [-120, 120].map(x => '<path d="M' + (x - 18) + ' -66 L' + (x - 12) + ' -100 L' + (x + 12) + ' -100 L' + (x + 18) + ' -66Z" fill="' + D + '" stroke="' + E + '" stroke-width="4"/>').join("") +
    '<rect x="-136" y="-160" width="272" height="64" rx="10" fill="' + G + '" stroke="' + E + '" stroke-width="6"/><rect x="-120" y="-188" width="240" height="34" rx="16" fill="url(#' + id + 'r)" stroke="#5A0E16" stroke-width="5"/>' +
    '<path d="M-150 -150 Q-170 -190 -146 -214 L-130 -206 Q-146 -184 -132 -160Z M150 -150 Q170 -190 146 -214 L130 -206 Q146 -184 132 -160Z" fill="' + G + '" stroke="' + E + '" stroke-width="4"/>';
  // the canopy: a cusped roof on the pillars
  P.canopy = '<path d="M-196 -366 L196 -366 L180 -392 Q120 -404 60 -420 Q30 -436 0 -440 Q-30 -436 -60 -420 Q-120 -404 -180 -392Z" fill="' + G + '" stroke="' + E + '" stroke-width="6" stroke-linejoin="round"/>' +
    '<rect x="-200" y="-376" width="400" height="18" rx="6" fill="' + D + '" stroke="' + E + '" stroke-width="4"/>' + Array.from({ length: 9 }, (_, k) => '<path d="M' + (-180 + k * 45) + ' -358 q22 26 45 0" fill="none" stroke="' + E + '" stroke-width="4"/>').join("");
  // the peacock on top of the canopy, facing right, tail sweeping left
  P.bird = '<g transform="translate(0 -436) scale(.72)"><path d="M-10 -20 Q-90 -6 -130 26 Q-80 20 -20 6Z" fill="url(#' + id + 'f)" stroke="#0E3A3A" stroke-width="3"/>' + [-110, -80, -50].map((x, k) => '<circle cx="' + x + '" cy="' + (18 - k * 5) + '" r="7" fill="' + G + '"/>').join("") +
    '<ellipse cx="0" cy="-26" rx="34" ry="24" fill="url(#' + id + 'b)" stroke="#0E2A5A" stroke-width="4"/><path d="M18 -40 Q30 -70 26 -88" stroke="#1E4A9A" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="28" cy="-92" r="13" fill="url(#' + id + 'b)" stroke="#0E2A5A" stroke-width="3"/>' +
    '<path d="M40 -92 L54 -88 L40 -84Z" fill="#E8B848"/><circle cx="31" cy="-95" r="3" fill="#111"/>' + [[-6, -120], [0, -122], [6, -120]].map(([dx, dy]) => '<path d="M28 -104 L' + (28 + dx) + ' ' + (dy + 4) + '" stroke="#1E4A9A" stroke-width="2"/><circle cx="' + (28 + dx) + '" cy="' + dy + '" r="4" fill="' + G + '"/>').join("") +
    '<path d="M-8 -4 L-8 6 M8 -4 L8 6" stroke="' + E + '" stroke-width="4"/></g>';
  // jewels, each group its own part
  P.rubies = [[-90, -128], [-30, -128], [30, -128], [90, -128], [-160, -110], [160, -110]].map(([x, y]) => ptGem(x, y, 14, "ruby")).join("");
  P.emeralds = [[-160, -300], [-160, -240], [-160, -180], [160, -300], [160, -240], [160, -180], [-60, -48], [60, -48]].map(([x, y]) => ptGem(x, y, 12, "emerald")).join("");
  P.pearls = Array.from({ length: 15 }, (_, k) => ptGem(-182 + k * 26, -352, 7, "pearl")).join("") + Array.from({ length: 9 }, (_, k) => ptGem(-88 + k * 22, -170, 6, "pearl")).join("");
  P.diamonds = [[-60, -290], [60, -290], [-60, -210], [60, -210], [0, -180]].map(([x, y]) => ptGem(x, y, 13, "diamond")).join("");
  P.koh = ptGem(0, -262, 30, "diamond") + '<circle cx="0" cy="-262" r="46" fill="none" stroke="#FFF6D2" stroke-width="4" opacity=".6"/>';
  return P;
}
const PT_ORDER = ["fan", "pillars", "back", "base", "seat", "canopy", "bird", "rubies", "emeralds", "pearls", "diamonds", "koh"];
function ptThroneSvg(id) { const P = ptThroneParts(id); return '<defs>' + ptThroneDefs(id) + '</defs>' + PT_ORDER.map(k => P[k]).join(""); }
/* ---------- the Agusan gold figure (71.json): a small seated cross-legged goddess with a tall crown, generic and simplified. Local box 400x400, base at y 372 ---------- */
function taraSvg(id) {
  const G = "url(#" + id + "g)", L = "url(#" + id + "l)", O = "#7A5210";
  return '<defs><linearGradient id="' + id + 'g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>' +
    '<linearGradient id="' + id + 'l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7D774"/><stop offset="1" stop-color="#A8761C"/></linearGradient></defs>' +
    // pedestal
    '<path d="M96 352 Q200 330 304 352 L296 372 Q200 388 104 372Z" fill="' + L + '" stroke="' + O + '" stroke-width="5" stroke-linejoin="round"/>' +
    // crossed legs (lap) with two feet
    '<path d="M84 340 Q90 286 150 278 L250 278 Q310 286 316 340 Q200 362 84 340Z" fill="' + G + '" stroke="' + O + '" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="M130 318 Q200 300 270 318" stroke="' + O + '" stroke-width="4" fill="none" opacity=".7"/>' +
    '<ellipse cx="150" cy="316" rx="26" ry="11" fill="' + G + '" stroke="' + O + '" stroke-width="4"/><ellipse cx="250" cy="316" rx="26" ry="11" fill="' + G + '" stroke="' + O + '" stroke-width="4"/>' +
    // torso
    '<path d="M150 178 Q200 168 250 178 Q244 226 232 250 Q238 268 246 282 L154 282 Q162 268 168 250 Q156 226 150 178Z" fill="' + G + '" stroke="' + O + '" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="M168 250 Q200 262 232 250" stroke="' + O + '" stroke-width="4" fill="none"/><path d="M162 266 L238 266" stroke="#FFF2C4" stroke-width="5" opacity=".6"/>' +
    // necklace
    '<path d="M164 184 Q200 222 236 184" stroke="' + O + '" stroke-width="7" fill="none"/><path d="M164 184 Q200 222 236 184" stroke="#FFE27A" stroke-width="3" fill="none" stroke-dasharray="3 9"/><circle cx="200" cy="206" r="7" fill="#FFE27A" stroke="' + O + '" stroke-width="3"/>' +
    // left arm resting on the knee, right arm raised to the chest
    '<path d="M154 186 Q122 214 118 252 Q116 284 134 300" stroke="' + O + '" stroke-width="23" fill="none" stroke-linecap="round"/><path d="M154 186 Q122 214 118 252 Q116 284 134 300" stroke="' + G + '" stroke-width="15" fill="none" stroke-linecap="round"/>' +
    '<path d="M246 186 Q282 214 270 246 Q260 260 236 236" stroke="' + O + '" stroke-width="23" fill="none" stroke-linecap="round"/><path d="M246 186 Q282 214 270 246 Q260 260 236 236" stroke="' + G + '" stroke-width="15" fill="none" stroke-linecap="round"/>' +
    '<rect x="112" y="226" width="22" height="9" rx="4" fill="#FFE27A" stroke="' + O + '" stroke-width="3" transform="rotate(-8 123 230)"/><rect x="264" y="212" width="22" height="9" rx="4" fill="#FFE27A" stroke="' + O + '" stroke-width="3" transform="rotate(30 275 216)"/>' +
    // neck and head
    '<rect x="188" y="158" width="24" height="24" fill="' + G + '" stroke="' + O + '" stroke-width="4"/>' +
    '<ellipse cx="200" cy="134" rx="32" ry="36" fill="' + G + '" stroke="' + O + '" stroke-width="5"/>' +
    '<path d="M184 134 Q190 139 196 134 M204 134 Q210 139 216 134" stroke="' + O + '" stroke-width="3.5" fill="none" stroke-linecap="round"/><path d="M192 152 Q200 157 208 152" stroke="' + O + '" stroke-width="3.5" fill="none" stroke-linecap="round"/>' +
    '<circle cx="166" cy="146" r="7" fill="#FFE27A" stroke="' + O + '" stroke-width="3"/><circle cx="234" cy="146" r="7" fill="#FFE27A" stroke="' + O + '" stroke-width="3"/>' +
    // tall tiered crown
    '<path d="M168 112 L232 112 L222 84 L178 84Z" fill="' + G + '" stroke="' + O + '" stroke-width="4" stroke-linejoin="round"/><path d="M178 84 L222 84 L214 60 L186 60Z" fill="' + G + '" stroke="' + O + '" stroke-width="4" stroke-linejoin="round"/><path d="M186 60 L214 60 L200 30Z" fill="' + G + '" stroke="' + O + '" stroke-width="4" stroke-linejoin="round"/>' +
    '<circle cx="200" cy="98" r="6" fill="#FFF6D2"/><circle cx="200" cy="72" r="4.5" fill="#FFF6D2"/>' +
    // shine
    '<path d="M176 114 Q170 128 174 144" stroke="#FFFBE6" stroke-width="6" fill="none" stroke-linecap="round" opacity=".65"/><path d="M160 196 Q158 226 166 246" stroke="#FFFBE6" stroke-width="6" fill="none" stroke-linecap="round" opacity=".5"/>';
}
/* A generic gold basketball trophy (74.json): a ball resting on a rim and net, a short stem and two stacked discs. Not the real design, no league marks.
   Base centre at 0,0, top of the ball near -500. metal: "gold" (gold over silver, the ball seams and net lines left silver) | "silver". */
function hoopTrophyMarkup(n, metal) {
  const gold = metal !== "silver";
  const F = gold ? "url(#htg" + n + ")" : "url(#hts" + n + ")", INK = gold ? "#7A5210" : "#5E6672", LINE = gold ? "#E4E8EE" : "#9AA3AE", BALL = gold ? "url(#htb" + n + ")" : "url(#htbs" + n + ")";
  const defs = '<defs><linearGradient id="htg' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>' +
    '<linearGradient id="hts' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#C9D0DA"/><stop offset="1" stop-color="#7E8794"/></linearGradient>' +
    '<radialGradient id="htb' + n + '" cx=".36" cy=".32" r=".75"><stop offset="0" stop-color="#FFF6D2"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#9A6A1A"/></radialGradient>' +
    '<radialGradient id="htbs' + n + '" cx=".36" cy=".32" r=".75"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#C9D0DA"/><stop offset="1" stop-color="#6E7784"/></radialGradient></defs>';
  // net: a tapering cone of diamond mesh under the rim
  let mesh = '';
  for (let k = -4; k <= 4; k++) { const x0 = k * 26, x1 = k * 10; mesh += '<path d="M' + x0 + ' -318 L' + (x1 + 12) + ' -206 M' + x0 + ' -318 L' + (x1 - 12) + ' -206" stroke="' + LINE + '" stroke-width="4" opacity=".9"/>'; }
  return defs +
    // two stacked discs
    '<path d="M-150 -30 L-150 0 A150 22 0 0 0 150 0 L150 -30Z" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/><ellipse cx="0" cy="-30" rx="150" ry="22" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/>' +
    '<path d="M-118 -72 L-118 -40 A118 18 0 0 0 118 -40 L118 -72Z" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/><ellipse cx="0" cy="-72" rx="118" ry="18" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/>' +
    // stem
    '<path d="M-40 -76 L-22 -200 L22 -200 L40 -76Z" fill="' + F + '" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/><path d="M-26 -90 L-14 -190" stroke="#FFFBE6" stroke-width="6" opacity=".5" stroke-linecap="round"/>' +
    // net body and mesh
    '<path d="M-112 -322 L-44 -204 L44 -204 L112 -322Z" fill="' + F + '" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/>' + mesh +
    '<path d="M-86 -280 L86 -280 M-64 -242 L64 -242" stroke="' + LINE + '" stroke-width="4"/>' +
    // ball resting in the rim
    '<circle cx="14" cy="-404" r="92" fill="' + BALL + '" stroke="' + INK + '" stroke-width="5"/>' +
    '<path d="M14 -496 Q-26 -404 14 -312 M-78 -404 L106 -404 M-48 -474 Q2 -404 -48 -334 M76 -474 Q26 -404 76 -334" stroke="' + LINE + '" stroke-width="6" fill="none" stroke-linecap="round"/>' +
    '<ellipse cx="-24" cy="-452" rx="24" ry="13" fill="#FFFFFF" opacity=".55" transform="rotate(-30 -24 -452)"/>' +
    // rim in front of the ball
    '<ellipse cx="0" cy="-322" rx="116" ry="22" fill="none" stroke="' + INK + '" stroke-width="16"/><ellipse cx="0" cy="-322" rx="116" ry="22" fill="none" stroke="' + F + '" stroke-width="10"/>';
}
/* A generic golden palm trophy (75.json): a gold palm branch of 19 leaves on an emerald-cut rock crystal block. Not the real design, no festival marks.
   Base centre 0,0, crystal top at -150, palm tip near -520. opts.veins: a seed that varies the crystal's inner lines (no two crystals alike). opts.noLeaves: draw the stem only.
   Leaves carry class "pml" (bottom to top, alternating sides) so scenes can grow them one by one. */
function palmeMarkup(n, opts) {
  opts = opts || {};
  const defs = '<defs><linearGradient id="pmg' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>' +
    '<linearGradient id="pmc' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".95"/><stop offset=".45" stop-color="#CFE6F7" stop-opacity=".85"/><stop offset="1" stop-color="#7FA9CC" stop-opacity=".9"/></linearGradient>' +
    '<linearGradient id="pmt' + n + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".95"/><stop offset="1" stop-color="#BFDDF2" stop-opacity=".8"/></linearGradient></defs>';
  // emerald-cut crystal: chamfered octagon front, a step facet and a table
  const oct = (w, h, c, y0) => 'M' + (-w + c) + ' ' + (y0 - h) + ' L' + (w - c) + ' ' + (y0 - h) + ' L' + w + ' ' + (y0 - h + c) + ' L' + w + ' ' + (y0 - c) + ' L' + (w - c) + ' ' + y0 + ' L' + (-w + c) + ' ' + y0 + ' L' + (-w) + ' ' + (y0 - c) + ' L' + (-w) + ' ' + (y0 - h + c) + 'Z';
  let veins = '';
  if (opts.veins != null) { let r = (+opts.veins * 9301 + 49297) % 233280; const rnd = () => (r = (r * 9301 + 49297) % 233280) / 233280; for (let k = 0; k < 4; k++) { const x = -100 + rnd() * 200, y = -130 + rnd() * 110; veins += '<path d="M' + x.toFixed(0) + ' ' + y.toFixed(0) + ' l' + (rnd() * 70 - 35).toFixed(0) + ' ' + (rnd() * 40 - 20).toFixed(0) + ' l' + (rnd() * 50 - 25).toFixed(0) + ' ' + (rnd() * 30 - 15).toFixed(0) + '" stroke="#FFFFFF" stroke-width="' + (2 + rnd() * 3).toFixed(1) + '" fill="none" opacity=".75" stroke-linecap="round"/>'; } }
  const crystal = '<g class="pmcry"><path d="' + oct(140, 150, 34, 0) + '" fill="url(#pmc' + n + ')" stroke="#6E93B4" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="' + oct(112, 122, 26, -14) + '" fill="none" stroke="#FFFFFF" stroke-width="3" opacity=".7"/><path d="' + oct(84, 94, 18, -28) + '" fill="url(#pmt' + n + ')" stroke="#9CC0DC" stroke-width="3"/>' +
    '<path d="M-140 -116 L-112 -108 M140 -116 L112 -108 M-140 -34 L-112 -40 M140 -34 L112 -40 M-106 -150 L-86 -122 M106 -150 L86 -122 M-106 0 L-86 -28 M106 0 L86 -28" stroke="#FFFFFF" stroke-width="3" opacity=".6"/>' + veins +
    '<path d="M-96 -136 L-40 -136" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" opacity=".8"/></g>';
  // stem: a quadratic curve from the crystal top to the tip
  const P0 = [6, -146], P1 = [-46, -330], P2 = [26, -520];
  const at = t => [(1 - t) * (1 - t) * P0[0] + 2 * (1 - t) * t * P1[0] + t * t * P2[0], (1 - t) * (1 - t) * P0[1] + 2 * (1 - t) * t * P1[1] + t * t * P2[1]];
  const tan = t => Math.atan2(2 * (1 - t) * (P1[1] - P0[1]) + 2 * t * (P2[1] - P1[1]), 2 * (1 - t) * (P1[0] - P0[0]) + 2 * t * (P2[0] - P1[0])) * 180 / Math.PI;
  const F = 'url(#pmg' + n + ')', INK = '#7A5210';
  let leaves = '';
  if (!opts.noLeaves) for (let k = 0; k < 19; k++) {
    const tip = k === 18, t = tip ? 1 : .2 + (k >> 1) * .088 + (k % 2) * .035, [x, y] = at(t), side = k % 2 ? 1 : -1;
    const L = tip ? 70 : 150 - (k >> 1) * 11, w = tip ? 14 : 20 - (k >> 1) * .9;
    const a = tip ? tan(1) : tan(t) + side * (58 - (k >> 1) * 3);
    leaves += '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + a.toFixed(1) + ')"><g class="pml"><path d="M0 0 Q' + (L * .45).toFixed(1) + ' ' + (-w * side).toFixed(1) + ' ' + L + ' ' + (-6 * side) + ' Q' + (L * .5).toFixed(1) + ' ' + (w * .55 * side).toFixed(1) + ' 0 0Z" fill="' + F + '" stroke="' + INK + '" stroke-width="3.5" stroke-linejoin="round"/><path d="M6 0 Q' + (L * .5).toFixed(1) + ' ' + (-2 * side) + ' ' + (L - 10) + ' ' + (-6 * side) + '" stroke="#FFF6D2" stroke-width="2.5" fill="none" opacity=".7"/></g></g>';
  }
  const stem = '<path class="pmstem" d="M' + P0.join(' ') + ' Q' + P1.join(' ') + ' ' + P2.join(' ') + '" stroke="' + INK + '" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M' + P0.join(' ') + ' Q' + P1.join(' ') + ' ' + P2.join(' ') + '" stroke="#F0C75A" stroke-width="9" fill="none" stroke-linecap="round"/>' +
    '<path d="M-14 -150 Q6 -176 26 -150Z" fill="' + F + '" stroke="' + INK + '" stroke-width="4"/>';
  return defs + crystal + stem + leaves;
}
/* Generic Egyptian funerary mask and mummy-shaped coffin (76.json, Tutankhamun's mask vs his innermost coffin). Simplified shapes, not copies of the real objects.
   tutMaskMarkup: base centre 0,0, top about -300, about 240 wide. tutCoffinMarkup: upright, foot 0,0, head top -560, about 190 wide.
   Coffin opts: fill (a fill string, default gold), ink, chip (show bare wood under a chipped gold skin), lid (draw only the outline, no details). */
function tutGrads(n) {
  return '<defs><linearGradient id="tug' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>' +
    '<linearGradient id="tuf' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF6D6"/><stop offset=".6" stop-color="#F6D57A"/><stop offset="1" stop-color="#C99A3A"/></linearGradient>' +
    '<linearGradient id="tuw' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9A6A3C"/><stop offset="1" stop-color="#5A3A1E"/></linearGradient></defs>';
}
function tutCoffinPath() { return 'M0 -560 C58 -560 80 -522 82 -470 L94 -408 C104 -330 98 -200 86 -120 L72 -32 Q66 0 38 0 L-38 0 Q-66 0 -72 -32 L-86 -120 C-98 -200 -104 -330 -94 -408 L-82 -470 C-80 -522 -58 -560 0 -560Z'; }
function tutMaskMarkup(n) {
  const G = 'url(#tug' + n + ')', F = 'url(#tuf' + n + ')', INK = '#7A5210', LAP = '#24408E';
  let stripes = '';
  for (let k = 0; k < 7; k++) { const y = -150 + k * 16; stripes += '<path d="M' + (-118 + k * .6) + ' ' + y + ' L-66 ' + (y + 2) + ' M66 ' + (y + 2) + ' L' + (118 - k * .6) + ' ' + y + '" stroke="' + LAP + '" stroke-width="8"/>'; }
  for (let k = 0; k < 5; k++) { const r = 70 + k * 9; stripes += '<path d="M' + (-r) + ' -205 Q0 ' + (-300 - k * 3) + ' ' + r + ' -205" stroke="' + LAP + '" stroke-width="7" fill="none" opacity=".9"/>'; }
  return tutGrads(n) +
    '<path d="M0 -300 C74 -300 104 -258 108 -200 L124 -40 L66 -40 L62 -150 L-62 -150 L-66 -40 L-124 -40 L-108 -200 C-104 -258 -74 -300 0 -300Z" fill="' + G + '" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/>' + stripes +
    '<path d="M-124 -40 Q0 40 124 -40 L124 0 L-124 0Z" fill="' + G + '" stroke="' + INK + '" stroke-width="5"/>' +
    [0, 1, 2, 3].map(k => '<path d="M' + (-110 + k * 4) + ' ' + (-60 + k * 13) + ' Q0 ' + (10 + k * 13) + ' ' + (110 - k * 4) + ' ' + (-60 + k * 13) + '" stroke="' + ['#F0C75A', LAP, '#D9603A', '#3FA9A0'][k] + '" stroke-width="11" fill="none"/>').join('') +
    '<ellipse cx="0" cy="-188" rx="56" ry="68" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/>' +
    '<rect x="-12" y="-128" width="24" height="56" rx="10" fill="' + LAP + '" stroke="' + INK + '" stroke-width="4"/><path d="M-12 -112 L12 -112 M-12 -98 L12 -98 M-12 -84 L12 -84" stroke="#F0C75A" stroke-width="4"/>' +
    '<path d="M-44 -214 Q-26 -226 -8 -214 M8 -214 Q26 -226 44 -214" stroke="' + LAP + '" stroke-width="7" fill="none" stroke-linecap="round"/>' +
    '<path d="M-44 -196 Q-26 -210 -8 -196 Q-26 -186 -44 -196Z M8 -196 Q26 -210 44 -196 Q26 -186 8 -196Z" fill="#FFFFFF" stroke="#1B120C" stroke-width="4"/><circle cx="-26" cy="-197" r="6" fill="#1B120C"/><circle cx="26" cy="-197" r="6" fill="#1B120C"/>' +
    '<path d="M-8 -196 L-14 -192 M44 -196 L58 -190 M-44 -196 L-58 -190" stroke="#1B120C" stroke-width="4" stroke-linecap="round"/>' +
    '<path d="M0 -190 L-7 -158 L7 -158" stroke="' + INK + '" stroke-width="4" fill="none"/><path d="M-16 -142 Q0 -134 16 -142" stroke="#B0582A" stroke-width="5" fill="none" stroke-linecap="round"/>' +
    '<path d="M0 -296 L-8 -262 L0 -250 L8 -262Z" fill="' + LAP + '" stroke="' + INK + '" stroke-width="3"/><path d="M-60 -270 Q-40 -290 -10 -292" stroke="#FFF6D2" stroke-width="7" fill="none" opacity=".7" stroke-linecap="round"/>';
}
/* ---------- finial (110.json): a Mughal dome finial, base centre 0,0, rising to about y -236 (stacked bulbs on a pole, a crescent moon with its horns pointing up). kind: gold (original gold), copy (gilded bronze: a warmer, slightly duller gold), cut (copy with its right half cut away to show a thin gold skin over bronze). fnDefs(id) gives the gradients; fnDome draws a white onion dome (Taj-like) with its tip at 0,-340 and drum below 0,0; fnHumDome a rounder white dome with tip at 0,-215 ---------- */
function fnDefs(id) {
  const g = (k, a, b, c) => '<linearGradient id="' + id + k + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="' + a + '"/><stop offset=".45" stop-color="' + b + '"/><stop offset="1" stop-color="' + c + '"/></linearGradient>';
  return g("g", "#FFF0B8", "#F0C75A", "#A8741C") + g("c", "#F6D98A", "#D9A441", "#8E5E1A") + g("w", "#FFFFFF", "#F1EEE6", "#C9C3B6") + g("b", "#B07A48", "#8C5A2B", "#5E3A18");
}
function fnShape() { // the finial silhouette as a list of [svg tag string] with {F} for fill
  return [
    '<path d="M-36 0 L36 0 L27 -16 L-27 -16Z" fill="{F}" stroke="{E}" stroke-width="4" stroke-linejoin="round"/>',
    '<ellipse cx="0" cy="-44" rx="37" ry="29" fill="{F}" stroke="{E}" stroke-width="4"/>',
    '<rect x="-11" y="-80" width="22" height="10" rx="3" fill="{F}" stroke="{E}" stroke-width="4"/>',
    '<ellipse cx="0" cy="-100" rx="29" ry="23" fill="{F}" stroke="{E}" stroke-width="4"/>',
    '<rect x="-17" y="-129" width="34" height="8" rx="3" fill="{F}" stroke="{E}" stroke-width="4"/>',
    '<ellipse cx="0" cy="-148" rx="20" ry="18" fill="{F}" stroke="{E}" stroke-width="4"/>',
    '<rect x="-5" y="-206" width="10" height="44" rx="3" fill="{F}" stroke="{E}" stroke-width="3"/>',
    '<circle cx="0" cy="-180" r="10" fill="{F}" stroke="{E}" stroke-width="3"/>',
    '<path d="M-26 -236 A26 26 0 0 0 26 -236 A34 34 0 0 1 -26 -236Z" fill="{F}" stroke="{E}" stroke-width="4" stroke-linejoin="round"/>'
  ];
}
function fnFinial(id, kind) {
  const F = kind === "gold" ? "url(#" + id + "g)" : "url(#" + id + "c)", E = kind === "gold" ? "#7A5210" : "#6B4310";
  let s = fnShape().map(t => t.replace("{F}", F).replace("{E}", E)).join("");
  s += '<path d="M-24 -52 Q-22 -66 -10 -70 M-18 -104 Q-16 -114 -8 -118 M-12 -152 Q-10 -160 -4 -162" stroke="#FFFFFF" stroke-width="5" fill="none" stroke-linecap="round" opacity="' + (kind === "gold" ? .85 : .45) + '"/>';
  if (kind === "cut") {
    const inner = fnShape().map(t => t.replace("{F}", "url(#" + id + "b)").replace("{E}", "none")).join("");
    s += '<g transform="translate(0 -2) scale(.9)"><clipPath id="' + id + 'k"><rect x="0" y="-260" width="60" height="270"/></clipPath><g clip-path="url(#' + id + 'k)">' + inner + '</g></g>';
  }
  return s;
}
function fnDome(id) {
  return '<rect x="-170" y="0" width="340" height="70" fill="url(#' + id + 'w)" stroke="#9A9384" stroke-width="5"/><path d="M-150 70 L-150 30 M-90 70 L-90 30 M-30 70 L-30 30 M30 70 L30 30 M90 70 L90 30 M150 70 L150 30" stroke="#C9C3B6" stroke-width="4"/>' +
    '<path d="M-150 0 C-215 -110 -200 -235 -62 -292 Q-12 -312 0 -340 Q12 -312 62 -292 C200 -235 215 -110 150 0Z" fill="url(#' + id + 'w)" stroke="#9A9384" stroke-width="6"/>' +
    '<path d="M-96 -40 C-130 -120 -110 -210 -40 -262" stroke="#FFFFFF" stroke-width="16" fill="none" stroke-linecap="round" opacity=".8"/>' +
    '<path d="M-40 -318 Q0 -300 40 -318 L28 -330 Q0 -318 -28 -330Z" fill="#E6E1D6" stroke="#9A9384" stroke-width="3"/>';
}
function fnHumDome(id) {
  return '<path d="M-140 0 C-150 -150 -62 -210 0 -215 C62 -210 150 -150 140 0Z" fill="url(#' + id + 'w)" stroke="#9A9384" stroke-width="6"/>' +
    '<path d="M-92 -30 C-104 -110 -60 -168 -14 -186" stroke="#FFFFFF" stroke-width="14" fill="none" stroke-linecap="round" opacity=".8"/>' +
    '<rect x="-160" y="0" width="320" height="56" fill="#E9E4DA" stroke="#9A9384" stroke-width="5"/>';
}
/* ---------- tutbeard (108.json): Tutankhamun's mask without its beard, and the beard on its own, in tutMaskMarkup coordinates (base centre 0,0). The beard hangs from 0,-132 (its pivot) to about y -46 ---------- */
function tbMaskNoBeard(n) {
  return tutMaskMarkup(n).replace(/<rect x="-12" y="-128"[^>]*\/>/, '').replace(/<path d="M-12 -112 L12 -112[^>]*\/>/, '');
}
function tbBeard(opts) {
  opts = opts || {};
  const LAP = '#24408E', INK = '#7A5210';
  let st = '';
  for (let k = 0; k < 6; k++) { const y = -120 + k * 12; st += '<path d="M-14 ' + y + ' Q0 ' + (y + 5) + ' 14 ' + y + '" stroke="#F0C75A" stroke-width="4.5" fill="none"/>'; }
  return '<path d="M-15 -132 L15 -132 L14 -62 Q14 -46 0 -44 Q-14 -46 -14 -62Z" fill="' + LAP + '" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' + st +
    '<path d="M-12 -58 Q0 -40 14 -52 Q20 -40 6 -34 Q-8 -34 -12 -58Z" fill="#F0C75A" stroke="' + INK + '" stroke-width="3.5"/>' +
    '<path d="M-9 -128 L-9 -70" stroke="#FFFFFF" stroke-width="3" opacity=".35" stroke-linecap="round"/>' + (opts.tube ? '<rect x="-5" y="-150" width="10" height="92" rx="5" fill="#FFD54A" stroke="#FFF6C0" stroke-width="3"/>' : '');
}
function tutCoffinMarkup(n, opts) {
  opts = opts || {};
  const G = opts.fill || 'url(#tug' + n + ')', INK = opts.ink || '#7A5210', LAP = '#24408E', F = opts.face || 'url(#tuf' + n + ')';
  const out = '<path d="' + tutCoffinPath() + '" fill="' + G + '" stroke="' + INK + '" stroke-width="6" stroke-linejoin="round"/>';
  if (opts.lid) return tutGrads(n) + out;
  let feathers = '';
  for (let r = 0; r < 9; r++) { const y = -268 + r * 26, hw = 84 - r * 2; for (let c = -3; c <= 3; c++) { const x = c * hw / 3.4; feathers += '<path d="M' + (x - 11).toFixed(1) + ' ' + y + ' Q' + x.toFixed(1) + ' ' + (y + 22) + ' ' + (x + 11).toFixed(1) + ' ' + y + '" stroke="' + (r % 2 ? LAP : INK) + '" stroke-width="4" fill="none" opacity=".75"/>'; } }
  let nem = '';
  for (let k = 0; k < 6; k++) { const y = -456 + k * 12; nem += '<path d="M-90 ' + y + ' L-56 ' + (y + 2) + ' M56 ' + (y + 2) + ' L90 ' + y + '" stroke="' + LAP + '" stroke-width="6"/>'; }
  const chip = opts.chip ? '<path d="M44 -150 L80 -160 L84 -112 L60 -96 L40 -118Z" fill="url(#tuw' + n + ')" stroke="#3A2410" stroke-width="4"/><path d="M50 -140 L74 -146 M48 -124 L70 -128 M58 -108 L76 -114" stroke="#3A2410" stroke-width="3" opacity=".7"/><path d="M44 -150 L80 -160" stroke="#FFF0B8" stroke-width="4"/>' : '';
  return tutGrads(n) + out + feathers + nem +
    '<ellipse cx="0" cy="-476" rx="44" ry="54" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/>' +
    '<path d="M-34 -490 Q-20 -500 -6 -490 Q-20 -482 -34 -490Z M6 -490 Q20 -500 34 -490 Q20 -482 6 -490Z" fill="#FFFFFF" stroke="#1B120C" stroke-width="3"/><circle cx="-20" cy="-490" r="5" fill="#1B120C"/><circle cx="20" cy="-490" r="5" fill="#1B120C"/>' +
    '<path d="M-36 -504 Q-20 -514 -4 -504 M4 -504 Q20 -514 36 -504" stroke="' + LAP + '" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-12 -448 Q0 -442 12 -448" stroke="#B0582A" stroke-width="4" fill="none" stroke-linecap="round"/>' +
    '<rect x="-9" y="-428" width="18" height="40" rx="8" fill="' + LAP + '" stroke="' + INK + '" stroke-width="3"/>' +
    [0, 1, 2].map(k => '<path d="M' + (-90 + k * 3) + ' ' + (-396 + k * 13) + ' Q0 ' + (-326 + k * 13) + ' ' + (90 - k * 3) + ' ' + (-396 + k * 13) + '" stroke="' + ['#F0C75A', LAP, '#3FA9A0'][k] + '" stroke-width="11" fill="none"/>').join('') +
    '<path d="M-74 -318 L52 -290 M74 -318 L-52 -290" stroke="' + INK + '" stroke-width="20" stroke-linecap="round"/><path d="M-74 -318 L52 -290 M74 -318 L-52 -290" stroke="' + G + '" stroke-width="13" stroke-linecap="round"/>' +
    '<circle cx="-46" cy="-300" r="13" fill="' + F + '" stroke="' + INK + '" stroke-width="4"/><circle cx="46" cy="-300" r="13" fill="' + F + '" stroke="' + INK + '" stroke-width="4"/>' +
    '<path d="M-46 -300 L-46 -360 Q-46 -384 -24 -380" stroke="' + LAP + '" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M46 -300 L46 -364 M46 -364 L62 -332 M46 -364 L54 -326 M46 -364 L38 -330" stroke="' + LAP + '" stroke-width="7" fill="none" stroke-linecap="round"/>' +
    '<path d="M-60 -60 L60 -60" stroke="' + INK + '" stroke-width="5"/><path d="M-30 -520 Q-10 -552 30 -540" stroke="#FFF6D2" stroke-width="6" fill="none" opacity=".7" stroke-linecap="round"/>' + chip;
}
/* ---------- youphone (84.json): a generic x-ray human figure (no face, no gender detail) and a generic smartphone (no brand). Feet / bottom centre at 0,0 ---------- */
const YP_SPK_B = [[-62, -334], [-96, -246], [70, -336], [98, -236], [-14, -312], [-26, -230], [-46, -112], [46, -104], [-48, -36], [48, -48], [-4, -392]];
const YP_SPK_K = [[0, -296], [0, -236], [-42, -352], [44, -330], [-38, -142], [38, -70], [-90, -290], [90, -282], [22, -186], [12, -462], [-40, -40]];
function ypHumanMarkup(k, o) {
  o = o || {};
  const body = "M-20 -394 L20 -394 L22 -380 Q86 -376 98 -336 L120 -190 Q122 -172 108 -170 Q98 -170 96 -184 L78 -300 L72 -300 L70 -180 L64 0 L14 0 L8 -160 L-8 -160 L-14 0 L-64 0 L-70 -180 L-72 -300 L-78 -300 L-96 -184 Q-98 -170 -108 -170 Q-122 -172 -120 -190 L-98 -336 Q-86 -376 -22 -380 Z";
  let ribs = ""; for (let i = 0; i < 5; i++) { const y = -362 + i * 24; ribs += `<path d="M0 ${y} Q-48 ${y - 8} -54 ${y + 16} M0 ${y} Q48 ${y - 8} 54 ${y + 16}"/>`; }
  const spk = (L, cls) => L.map(([x, y]) => `<g class="${cls}" transform="translate(${x} ${y})"><circle r="15" fill="#FFD54A" opacity=".35"/><circle r="8" fill="#FFD54A" stroke="#FFF6C0" stroke-width="3"/></g>`).join("");
  return `<defs><linearGradient id="${k}hb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9BD8FF" stop-opacity=".55"/><stop offset="1" stop-color="#3A7ACC" stop-opacity=".35"/></linearGradient></defs>` +
    `<g class="yphbody"><circle cx="0" cy="-440" r="48" fill="url(#${k}hb)" stroke="#BFE6FF" stroke-width="6"/><path d="${body}" fill="url(#${k}hb)" stroke="#BFE6FF" stroke-width="6" stroke-linejoin="round"/></g>` +
    `<g class="ypbone" fill="none" stroke="#EAF6FF" stroke-width="7" stroke-linecap="round" opacity=".75"><circle cx="0" cy="-444" r="32"/><path d="M-18 -412 Q0 -398 18 -412"/><path d="M0 -396 L0 -200 M-80 -358 L80 -358 M-80 -352 L-92 -262 L-104 -188 M80 -352 L92 -262 L104 -188 M-36 -184 L-40 -92 L-40 -10 M36 -184 L40 -92 L40 -10"/>${ribs}<path d="M-46 -204 Q0 -184 46 -204 Q40 -172 0 -170 Q-40 -172 -46 -204Z"/></g>` +
    `<g class="ypvein" fill="none" stroke="#FF6E7E" stroke-width="4" stroke-linecap="round" opacity=".6"><path d="M-14 -312 L-62 -336 L-96 -250 L-104 -190 M-14 -312 L70 -338 L98 -240 L104 -190 M-14 -312 L-26 -230 L-10 -200 L-44 -172 L-48 0 M-10 -200 L44 -172 L48 0 M-8 -330 L-4 -404"/><path d="M-14 -300 C-34 -316 -30 -336 -14 -326 C2 -336 6 -316 -14 -300Z" fill="#FF6E7E" stroke="none"/></g>` +
    (o.specks === false ? "" : `<g class="ypspks">${spk(YP_SPK_B, "ypspkB")}${spk(YP_SPK_K, "ypspkK")}</g>`);
}
function ypPhoneMarkup(k, o) {
  o = o || {};
  if (!o.xray) return `<rect x="-100" y="-400" width="200" height="400" rx="34" fill="#1B1E24" stroke="#5A606C" stroke-width="7"/><rect x="-86" y="-384" width="172" height="368" rx="22" fill="#0E1626"/><rect x="-24" y="-376" width="48" height="12" rx="6" fill="#2A2E36"/>` +
    [0, 1, 2, 3, 4].map(r => [0, 1, 2].map(c => `<rect x="${-66 + c * 48}" y="${-340 + r * 56}" width="36" height="36" rx="10" fill="${["#E5533B", "#3E8FE0", "#3FBF7F", "#F0C75A", "#9A6AE0", "#E58A3B"][(r * 3 + c) % 6]}" opacity=".9"/>`).join("")).join("") + `<rect x="-40" y="-40" width="80" height="8" rx="4" fill="#5A606C"/>`;
  const pins = Array.from({ length: 8 }, (_, i) => `<rect x="${-36 + i * 9.5}" y="-20" width="5" height="14" rx="1.5"/>`).join("");
  const cpin = (x, y, w, h) => Array.from({ length: 5 }, (_, i) => `<rect x="${x - 6}" y="${y + 6 + i * (h - 12) / 5}" width="6" height="4"/><rect x="${x + w}" y="${y + 6 + i * (h - 12) / 5}" width="6" height="4"/>`).join("");
  return `<rect x="-100" y="-400" width="200" height="400" rx="34" fill="#142238" fill-opacity=".85" stroke="#8FD3FF" stroke-width="7"/>` +
    `<rect x="-80" y="-372" width="160" height="230" rx="14" fill="#0F3A2A" stroke="#2E7A56" stroke-width="4"/><rect x="-78" y="-126" width="156" height="96" rx="12" fill="#2A3442" stroke="#5A6A80" stroke-width="4"/><path d="M-60 -78 L60 -78" stroke="#5A6A80" stroke-width="4"/>` +
    `<g class="ypgold" fill="#FFD54A" stroke="#FFD54A">` +
    `<g fill="none" stroke-width="4" stroke-linecap="round"><path d="M-60 -330 L-60 -290 L-20 -290 M20 -330 L20 -300 L60 -300 L60 -250 M-60 -250 L-30 -250 L-30 -200 L10 -200 M40 -220 L40 -170 L-50 -170 L-50 -150 M0 -350 L0 -310"/></g>` +
    `<rect x="-6" y="-142" width="12" height="20" rx="2"/>${pins}<g stroke="none">${cpin(-50, -340, 40, 40)}${cpin(10, -280, 48, 48)}${cpin(-46, -240, 36, 36)}</g>` +
    `<rect x="54" y="-360" width="20" height="26" rx="3" fill="none" stroke-width="3"/><rect x="58" y="-356" width="5" height="5"/><rect x="65" y="-356" width="5" height="5"/><rect x="58" y="-347" width="5" height="5"/><rect x="65" y="-347" width="5" height="5"/></g>` +
    `<rect x="-50" y="-340" width="40" height="40" rx="4" fill="#1A1E26" stroke="#4A5468" stroke-width="3"/><rect x="10" y="-280" width="48" height="48" rx="4" fill="#1A1E26" stroke="#4A5468" stroke-width="3"/><rect x="-46" y="-240" width="36" height="36" rx="4" fill="#1A1E26" stroke="#4A5468" stroke-width="3"/>` +
    `<rect x="-40" y="-24" width="80" height="20" rx="8" fill="none" stroke="#8FD3FF" stroke-width="4"/>`;
}
// generic award gramophone (85.json): base centre at 0,0, about 440 tall. opts.metal "gold" | "grey" (the cast metal inside), opts.noHorn, opts.cracks.
// The horn sits in g.grhorn > g so the outer group can be animated; the turntable, arm and cabinet are generic, no award marks.
function gramMarkup(n, opts) {
  opts = opts || {};
  const grey = opts.metal === "grey";
  const defs = '<defs><linearGradient id="grg' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>' +
    '<linearGradient id="grs' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4F6F8"/><stop offset=".5" stop-color="#B8C0CA"/><stop offset="1" stop-color="#6E7784"/></linearGradient>' +
    '<linearGradient id="grh' + n + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#B07D22"/><stop offset=".35" stop-color="#FFF0B8"/><stop offset=".7" stop-color="#F0C75A"/><stop offset="1" stop-color="#9A6A1A"/></linearGradient></defs>';
  const F = grey ? 'url(#grs' + n + ')' : 'url(#grg' + n + ')', INK = grey ? '#4A525E' : '#7A5210';
  const base = '<path d="M-120 0 L120 0 L108 -60 L-108 -60Z" fill="#20222A" stroke="#0A0B10" stroke-width="5"/><path d="M-96 -12 L96 -12" stroke="#3A3E4A" stroke-width="4"/>' +
    '<rect x="-112" y="-74" width="224" height="16" rx="5" fill="#33363F" stroke="#0A0B10" stroke-width="4"/>';
  const body = '<path d="M-92 -74 L92 -74 L84 -150 L-84 -150Z" fill="' + F + '" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="M-70 -90 L70 -90 L64 -136 L-64 -136Z" fill="none" stroke="' + INK + '" stroke-width="3" opacity=".55"/>' +
    '<path d="M86 -114 L116 -114 L116 -98" stroke="' + INK + '" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="116" cy="-94" r="8" fill="' + F + '" stroke="' + INK + '" stroke-width="3"/>' +
    '<path d="M-72 -96 L-60 -142" stroke="#FFFFFF" stroke-width="7" opacity=".35" stroke-linecap="round"/>' +
    '<ellipse cx="0" cy="-156" rx="96" ry="18" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/><ellipse cx="0" cy="-159" rx="76" ry="12" fill="#2A2014" opacity=".55"/><ellipse cx="0" cy="-159" rx="50" ry="8" fill="none" stroke="#5A4A30" stroke-width="2" opacity=".6"/><circle cx="0" cy="-159" r="5" fill="' + INK + '"/>' +
    '<path d="M66 -160 L66 -204 Q66 -228 40 -238" stroke="' + INK + '" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M66 -160 L66 -204 Q66 -228 40 -238" stroke="' + F + '" stroke-width="13" fill="none" stroke-linecap="round"/>' +
    '<rect x="54" y="-170" width="24" height="16" rx="4" fill="' + F + '" stroke="' + INK + '" stroke-width="3"/>';
  const cracks = opts.cracks ? '<g class="grcrack"><path d="M-30 -150 L-18 -128 L-34 -110 L-20 -86 L-30 -74" stroke="#1A1208" stroke-width="5" fill="none" stroke-linejoin="round"/><path d="M40 -150 L30 -132 L46 -116" stroke="#1A1208" stroke-width="4" fill="none"/><path d="M50 -232 L58 -222 L52 -212" stroke="#1A1208" stroke-width="4" fill="none"/></g>' : '';
  const HF = grey && !opts.goldHorn ? F : 'url(#grh' + n + ')', HI = grey && !opts.goldHorn ? INK : '#7A5210';
  const horn = opts.noHorn ? '' : '<g class="grhorn"><g transform="translate(40 -238) rotate(-38)">' +
    '<path d="M-9 4 C-12 -80 -40 -140 -100 -172 L100 -172 C40 -140 12 -80 9 4Z" fill="' + HF + '" stroke="' + HI + '" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="M-4 -20 C-8 -80 -30 -128 -70 -156" stroke="#FFFFFF" stroke-width="7" fill="none" opacity=".45" stroke-linecap="round"/>' +
    '<ellipse cx="0" cy="-172" rx="100" ry="30" fill="' + HF + '" stroke="' + HI + '" stroke-width="5"/><ellipse cx="0" cy="-170" rx="82" ry="21" fill="#3A2A10" opacity=".55"/><ellipse cx="0" cy="-168" rx="44" ry="11" fill="#1A1208" opacity=".5"/>' +
    '<rect x="-12" y="-6" width="24" height="16" rx="4" fill="' + HF + '" stroke="' + HI + '" stroke-width="3"/></g></g>';
  return defs + base + '<g class="grbody">' + body + cracks + '</g>' + horn;
}
/* A generic two-handled gilt cup on a dark plinth (87.json, two Rugby World Cup trophies). Not a copy of the real trophy: no marks, no names.
   Base centre at 0,0, rim near -400, handles reach about +-200. metal: "gold" (gilded) | "silver" (the silver body under the gilding). */
function webbCupMarkup(n, metal) {
  const gold = metal !== "silver";
  const F = gold ? "url(#wbg" + n + ")" : "url(#wbs" + n + ")", INK = gold ? "#7A5210" : "#5E6672", HI = gold ? "#FFF6D2" : "#FFFFFF", RIM = gold ? "#FFF0B8" : "#EEF1F5";
  const defs = '<defs><linearGradient id="wbg' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>' +
    '<linearGradient id="wbs' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#C9D0DA"/><stop offset="1" stop-color="#7E8794"/></linearGradient></defs>';
  return defs +
    '<rect x="-112" y="-54" width="224" height="54" rx="8" fill="#1E2436" stroke="#0E1222" stroke-width="5"/><rect x="-112" y="-40" width="224" height="8" fill="#C9A24B" opacity=".8"/>' +
    '<path d="M-84 -54 L84 -54 Q66 -86 30 -96 L-30 -96 Q-66 -86 -84 -54Z" fill="' + F + '" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/>' +
    '<rect x="-17" y="-160" width="34" height="66" rx="6" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/>' +
    '<ellipse cx="0" cy="-132" rx="36" ry="15" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/>' +
    '<path d="M-114 -360 C-200 -372 -214 -262 -124 -236" stroke="' + INK + '" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M-114 -360 C-200 -372 -214 -262 -124 -236" stroke="' + F + '" stroke-width="16" fill="none" stroke-linecap="round"/>' +
    '<path d="M114 -360 C200 -372 214 -262 124 -236" stroke="' + INK + '" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M114 -360 C200 -372 214 -262 124 -236" stroke="' + F + '" stroke-width="16" fill="none" stroke-linecap="round"/>' +
    '<circle cx="-176" cy="-300" r="14" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/><circle cx="176" cy="-300" r="14" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/>' +
    '<path d="M-124 -400 C-124 -268 -84 -176 0 -164 C84 -176 124 -268 124 -400Z" fill="' + F + '" stroke="' + INK + '" stroke-width="6" stroke-linejoin="round"/>' +
    '<path d="M-118 -318 Q0 -296 118 -318" stroke="' + INK + '" stroke-width="5" fill="none" opacity=".7"/><path d="M-104 -250 Q0 -232 104 -250" stroke="' + INK + '" stroke-width="5" fill="none" opacity=".6"/>' +
    [-80, -40, 0, 40, 80].map(x => '<path d="M' + x + ' -312 Q' + (x + 10) + ' -284 ' + x + ' -258" stroke="' + INK + '" stroke-width="4" fill="none" opacity=".5"/>').join("") +
    '<ellipse cx="0" cy="-400" rx="126" ry="20" fill="' + RIM + '" stroke="' + INK + '" stroke-width="6"/><ellipse cx="0" cy="-398" rx="104" ry="12" fill="' + INK + '" opacity=".35"/>' +
    '<path d="M-84 -370 Q-90 -270 -44 -200" stroke="' + HI + '" stroke-width="12" fill="none" opacity=".55" stroke-linecap="round"/>';
}

// wimbledon (91.json): a generic lidded tennis cup (base centre 0,0, finial top about -505) and a generic round dish (centre 0,0, r 200). No lettering, no club marks.
function wimCupMarkup(n, metal) {
  const gold = metal !== "silver";
  const F = gold ? "url(#wcg" + n + ")" : "url(#wcs" + n + ")", INK = gold ? "#7A5210" : "#5E6672", HI = gold ? "#FFF6D2" : "#FFFFFF", RIM = gold ? "#FFF0B8" : "#EEF1F5";
  const defs = '<defs><linearGradient id="wcg' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>' +
    '<linearGradient id="wcs' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#C9D0DA"/><stop offset="1" stop-color="#7E8794"/></linearGradient></defs>';
  let m = defs +
    '<rect x="-104" y="-50" width="208" height="50" rx="8" fill="#14301F" stroke="#0A1A10" stroke-width="5"/><rect x="-104" y="-36" width="208" height="7" fill="#C9A24B" opacity=".8"/>' +
    '<path d="M-76 -50 L76 -50 Q60 -80 24 -90 L-24 -90 Q-60 -80 -76 -50Z" fill="' + F + '" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/>' +
    '<rect x="-15" y="-156" width="30" height="68" rx="6" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/>' +
    '<ellipse cx="0" cy="-124" rx="32" ry="13" fill="' + F + '" stroke="' + INK + '" stroke-width="5"/>';
  // two tall handles running from the lip down to the waist
  [-1, 1].forEach(sx => {
    const d = "M" + (98 * sx) + " -352 C" + (190 * sx) + " -380 " + (196 * sx) + " -250 " + (86 * sx) + " -196";
    m += '<path d="' + d + '" stroke="' + INK + '" stroke-width="24" fill="none" stroke-linecap="round"/><path d="' + d + '" stroke="' + F + '" stroke-width="14" fill="none" stroke-linecap="round"/>';
  });
  m += '<path d="M-104 -368 C-112 -280 -80 -186 0 -160 C80 -186 112 -280 104 -368Z" fill="' + F + '" stroke="' + INK + '" stroke-width="6" stroke-linejoin="round"/>' +
    '<path d="M-106 -330 Q0 -312 106 -330" stroke="' + INK + '" stroke-width="5" fill="none" opacity=".7"/><path d="M-84 -226 Q0 -210 84 -226" stroke="' + INK + '" stroke-width="5" fill="none" opacity=".6"/>' +
    [-64, -32, 0, 32, 64].map(x => '<path d="M' + x + ' -318 Q' + (x + 8) + ' -276 ' + x + ' -236" stroke="' + INK + '" stroke-width="4" fill="none" opacity=".45"/>').join("") +
    // lid: a low dome, a short neck and a pineapple finial with crossed lines and a crown of leaves
    '<ellipse cx="0" cy="-368" rx="110" ry="17" fill="' + RIM + '" stroke="' + INK + '" stroke-width="6"/>' +
    '<path d="M-98 -372 Q-90 -432 0 -440 Q90 -432 98 -372Z" fill="' + F + '" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/>' +
    '<rect x="-11" y="-458" width="22" height="22" rx="5" fill="' + F + '" stroke="' + INK + '" stroke-width="4"/>' +
    '<path d="M-6 -486 Q-24 -520 -4 -530 Q-2 -510 0 -486 Q4 -514 14 -528 Q26 -514 6 -486Z" fill="' + F + '" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' +
    '<ellipse cx="0" cy="-472" rx="19" ry="23" fill="' + F + '" stroke="' + INK + '" stroke-width="4"/>' +
    '<path d="M-14 -486 L12 -458 M-6 -494 L18 -468 M-18 -472 L2 -452 M14 -486 L-12 -458 M6 -494 L-18 -468 M18 -472 L-2 -452" stroke="' + INK + '" stroke-width="2.5" opacity=".6"/>' +
    '<path d="M-78 -350 Q-86 -266 -42 -200" stroke="' + HI + '" stroke-width="12" fill="none" opacity=".55" stroke-linecap="round"/>' +
    '<path d="M-60 -400 Q-30 -424 10 -428" stroke="' + HI + '" stroke-width="8" fill="none" opacity=".5" stroke-linecap="round"/>';
  return m;
}
// tone: silver (silver with gilded parts in a .wdgilt group, opacity set by the scene) | pewter (dull grey, no gilt) | gold (all gold look, for the hook)
function wimDishMarkup(n, tone) {
  const P = { silver: ["#FFFFFF", "#C9D0DA", "#7E8794", "#5E6672"], pewter: ["#B9BCB8", "#8E928D", "#5F635E", "#3E423D"], gold: ["#FFF0B8", "#F0C75A", "#B07D22", "#7A5210"] }[tone] || ["#FFFFFF", "#C9D0DA", "#7E8794", "#5E6672"];
  const INK = P[3];
  let m = '<defs><radialGradient id="wdm' + n + '" cx=".38" cy=".32" r=".85"><stop offset="0" stop-color="' + P[0] + '"/><stop offset=".55" stop-color="' + P[1] + '"/><stop offset="1" stop-color="' + P[2] + '"/></radialGradient>' +
    '<radialGradient id="wdg' + n + '" cx=".38" cy=".32" r=".85"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".55" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></radialGradient></defs>';
  m += '<circle r="206" fill="' + INK + '"/><circle r="200" fill="url(#wdm' + n + ')" stroke="' + INK + '" stroke-width="5"/>';
  m += '<circle r="150" fill="none" stroke="' + INK + '" stroke-width="5" opacity=".8"/><circle r="146" fill="' + P[2] + '" opacity=".18"/>';
  const ovals = [], rounds = [];
  for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4 - Math.PI / 2, x = (Math.cos(a) * 175).toFixed(1), y = (Math.sin(a) * 175).toFixed(1); ovals.push([x, y, (a * 180 / Math.PI + 90).toFixed(1)]); }
  for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2 - Math.PI / 4, x = (Math.cos(a) * 100).toFixed(1), y = (Math.sin(a) * 100).toFixed(1); rounds.push([x, y]); }
  ovals.forEach(([x, y, r]) => { m += '<ellipse cx="' + x + '" cy="' + y + '" rx="30" ry="17" transform="rotate(' + r + ' ' + x + ' ' + y + ')" fill="' + P[2] + '" stroke="' + INK + '" stroke-width="3.5" opacity=".9"/>'; });
  for (let k = 0; k < 40; k++) { const a = k * Math.PI / 20; m += '<circle cx="' + (Math.cos(a) * 138).toFixed(1) + '" cy="' + (Math.sin(a) * 138).toFixed(1) + '" r="3" fill="' + INK + '" opacity=".6"/>'; }
  rounds.forEach(([x, y]) => { m += '<circle cx="' + x + '" cy="' + y + '" r="28" fill="' + P[2] + '" stroke="' + INK + '" stroke-width="3.5" opacity=".9"/>'; });
  m += '<circle r="58" fill="' + P[1] + '" stroke="' + INK + '" stroke-width="5"/>';
  // a simple rosette in the central boss (no figure)
  for (let k = 0; k < 8; k++) { const a = k * 45; m += '<ellipse cx="0" cy="-30" rx="10" ry="22" transform="rotate(' + a + ')" fill="' + P[0] + '" stroke="' + INK + '" stroke-width="2.5" opacity=".85"/>'; }
  m += '<circle r="12" fill="' + P[2] + '" stroke="' + INK + '" stroke-width="3"/>';
  if (tone === "silver") {
    // the gilded parts: rim ovals, the four round reserves and the central boss
    m += '<g class="wdgilt" opacity="0">';
    ovals.forEach(([x, y, r]) => { m += '<ellipse cx="' + x + '" cy="' + y + '" rx="30" ry="17" transform="rotate(' + r + ' ' + x + ' ' + y + ')" fill="url(#wdg' + n + ')" stroke="#7A5210" stroke-width="3.5"/>'; });
    rounds.forEach(([x, y]) => { m += '<circle cx="' + x + '" cy="' + y + '" r="28" fill="url(#wdg' + n + ')" stroke="#7A5210" stroke-width="3.5"/>'; });
    m += '<circle r="58" fill="url(#wdg' + n + ')" stroke="#7A5210" stroke-width="5"/>';
    for (let k = 0; k < 8; k++) m += '<ellipse cx="0" cy="-30" rx="10" ry="22" transform="rotate(' + k * 45 + ')" fill="#FFF0B8" stroke="#7A5210" stroke-width="2.5"/>';
    m += '<circle r="12" fill="#B07D22" stroke="#7A5210" stroke-width="3"/></g>';
  }
  if (tone !== "pewter") m += '<path d="M-150 -96 A178 178 0 0 1 -60 -168" stroke="#FFFFFF" stroke-width="12" fill="none" stroke-linecap="round" opacity=".55"/>';
  return m;
}

function nobelMedalMarkup(id, r, tone) { // a generic prize medal centred on 0,0: dark rim, gold face, beaded border, an engraved generic profile facing left (no lettering)
  const pal = tone === "pale" ? ["#FFF3C8", "#E9C766", "#A98230"] : ["#FFF0B8", "#F0C75A", "#B07D22"];
  const k = r / 100;
  let m = `<defs><radialGradient id="nmf${id}" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="${pal[0]}"/><stop offset=".5" stop-color="${pal[1]}"/><stop offset="1" stop-color="${pal[2]}"/></radialGradient></defs>`;
  m += `<circle r="${r + 6 * k}" fill="#5E3F0A"/><circle r="${r}" fill="url(#nmf${id})" stroke="#8A5E12" stroke-width="${4 * k}"/>`;
  m += `<circle r="${r * .84}" fill="none" stroke="#8A5E12" stroke-width="${2.5 * k}" opacity=".7"/>`;
  for (let j = 0; j < 36; j++) { const a = j * Math.PI / 18; m += `<circle cx="${(Math.cos(a) * r * .92).toFixed(1)}" cy="${(Math.sin(a) * r * .92).toFixed(1)}" r="${(2.6 * k).toFixed(1)}" fill="#8A5E12" opacity=".75"/>`; }
  m += `<g transform="scale(${k})"><path d="M22 -62 Q-14 -68 -30 -40 Q-36 -28 -44 -14 L-34 -8 Q-38 2 -32 8 Q-36 16 -28 22 Q-26 36 -8 40 Q-10 52 -4 62 L44 62 Q34 44 40 22 Q56 -8 48 -38 Q40 -60 22 -62Z" fill="#C9962E" stroke="#7A5210" stroke-width="4" stroke-linejoin="round"/>`;
  m += `<path d="M-28 22 Q-12 46 14 36 Q30 30 38 10" fill="none" stroke="#7A5210" stroke-width="3.5" opacity=".7"/><path d="M8 -50 Q30 -46 38 -24" fill="none" stroke="#FFF6D2" stroke-width="4" stroke-linecap="round" opacity=".55"/></g>`;
  m += `<path d="M${-r * .62} ${-r * .5} A${r * .8} ${r * .8} 0 0 1 ${-r * .05} ${-r * .8}" fill="none" stroke="#FFFFFF" stroke-width="${5 * k}" stroke-linecap="round" opacity=".6"/>`;
  return m;
}
// ballon (93.json): a generic golden football trophy ball (centre 0,0, radius R) with engraved panel seams, and a generic pyrite block (base centre 0,0, top about -110). No lettering, no logos.
const BL_PAL = { gold: ["#FFF3C4", "#F0C75A", "#B07D22", "#7A5210"], brass: ["#F1DE9A", "#CDAE55", "#8E7528", "#5C4A16"], pyrite: ["#F2E6A8", "#C9B866", "#857636", "#4E4520"] };
function blSeamPaths(R) {
  const P = (a, r) => [Math.cos(a * Math.PI / 180) * r, Math.sin(a * Math.PI / 180) * r];
  const f = (p) => p[0].toFixed(1) + " " + p[1].toFixed(1);
  const out = [];
  const c = [0, 1, 2, 3, 4].map(k => P(-90 + 72 * k, R * .3));
  out.push("M" + c.map(f).join(" L") + "Z");
  const sp = [0, 1, 2, 3, 4].map(k => P(-90 + 72 * k, R * .56));
  c.forEach((v, k) => out.push("M" + f(v) + " L" + f(sp[k])));
  [0, 1, 2, 3, 4].forEach(k => {
    const a = -54 + 72 * k, oc = P(a, R * .8);
    const pts = [0, 1, 2, 3, 4].map(j => { const b = a + 180 + 72 * j; return [oc[0] + Math.cos(b * Math.PI / 180) * R * .22 * (j === 0 ? 1 : 1), oc[1] + Math.sin(b * Math.PI / 180) * R * .22]; });
    out.push("M" + pts.map(f).join(" L") + "Z");
    out.push("M" + f(sp[k]) + " L" + f(pts[0]) + " M" + f(sp[(k + 1) % 5]) + " L" + f(pts[0]));
    const nx = P(a + 36, R * 1.02); out.push("M" + f(sp[(k + 1) % 5]) + " L" + f(nx));
  });
  return out;
}
function ballonBallMarkup(n, metal, R, seamCls) {
  const p = BL_PAL[metal] || BL_PAL.gold; R = R || 100;
  let m = '<defs><radialGradient id="blb' + n + '" cx=".36" cy=".3" r=".85"><stop offset="0" stop-color="' + p[0] + '"/><stop offset=".5" stop-color="' + p[1] + '"/><stop offset="1" stop-color="' + p[2] + '"/></radialGradient>' +
    '<clipPath id="blc' + n + '"><circle r="' + R + '"/></clipPath></defs>';
  m += '<circle r="' + (R + 5) + '" fill="' + p[3] + '"/><circle r="' + R + '" fill="url(#blb' + n + ')"/>';
  if (seamCls !== "none") m += '<g clip-path="url(#blc' + n + ')" fill="none" stroke="' + p[3] + '" stroke-width="' + (R * .045).toFixed(1) + '" stroke-linejoin="round" stroke-linecap="round" opacity=".8">' +
    blSeamPaths(R).map(d => '<path' + (seamCls ? ' class="' + seamCls + '" pathLength="100"' : '') + ' d="' + d + '"/>').join("") + '</g>';
  m += '<path d="M' + (-R * .62) + ' ' + (-R * .42) + ' A' + (R * .78) + ' ' + (R * .78) + ' 0 0 1 ' + (-R * .1) + ' ' + (-R * .76) + '" fill="none" stroke="#FFFFFF" stroke-width="' + (R * .09).toFixed(1) + '" stroke-linecap="round" opacity=".55"/>';
  return m;
}
function pyriteBlockMarkup(n, w) {
  w = w || 220; const k = w / 220;
  // a rough grey rock with pale brassy pyrite cubes growing out of it at different angles (base centre 0,0, top about -110)
  const cubes = [[-72, -52, 50, -14], [-8, -78, 66, 8], [64, -54, 52, 18], [-48, -18, 40, 24], [30, -20, 44, -10], [96, -22, 30, -22], [-100, -16, 28, 12]];
  let m = '<defs><linearGradient id="pyt' + n + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4EDC0"/><stop offset="1" stop-color="#C8BC78"/></linearGradient>' +
    '<linearGradient id="pys' + n + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BDB070"/><stop offset="1" stop-color="#8C8048"/></linearGradient>' +
    '<linearGradient id="pyk' + n + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5C5850"/><stop offset="1" stop-color="#2C2A26"/></linearGradient></defs><g transform="scale(' + k.toFixed(3) + ')">';
  m += '<path d="M-124 0 L-120 -30 L-96 -46 L-70 -40 L-40 -60 L10 -54 L50 -70 L92 -48 L118 -36 L124 0Z" fill="url(#pyk' + n + ')" stroke="#1C1A16" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M-100 -20 L-70 -26 M-20 -30 L20 -24 M60 -40 L96 -30" stroke="#7A766C" stroke-width="3" opacity=".6"/>';
  cubes.forEach(([x, y, s, r]) => {
    const h = s / 2, d = s * .3;
    m += '<g transform="translate(' + x + ' ' + y + ') rotate(' + r + ')">' +
      '<path d="M' + (-h) + ' ' + (-h + d) + ' L' + (-h + d) + ' ' + (-h) + ' L' + (h + d) + ' ' + (-h) + ' L' + h + ' ' + (-h + d) + 'Z" fill="url(#pyt' + n + ')" stroke="#4E4520" stroke-width="2.5" stroke-linejoin="round"/>' +
      '<path d="M' + h + ' ' + (-h + d) + ' L' + (h + d) + ' ' + (-h) + ' L' + (h + d) + ' ' + (h - d) + ' L' + h + ' ' + h + 'Z" fill="#6E6436" stroke="#4E4520" stroke-width="2.5" stroke-linejoin="round"/>' +
      '<rect x="' + (-h) + '" y="' + (-h + d) + '" width="' + s + '" height="' + (s - d) + '" fill="url(#pys' + n + ')" stroke="#4E4520" stroke-width="2.5"/>' +
      [.25, .45, .65, .85].map(f => '<path d="M' + (-h + 3) + ' ' + (-h + d + (s - d) * f).toFixed(1) + ' L' + (h - 3) + ' ' + (-h + d + (s - d) * f).toFixed(1) + '" stroke="#5E5528" stroke-width="1.4" opacity=".45"/>').join("") +
      '<path d="M' + (-h + 4) + ' ' + (-h + d + 4) + ' L' + (-h + 4) + ' ' + (h - 6) + '" stroke="#FFFFF0" stroke-width="2.5" opacity=".7" stroke-linecap="round"/></g>';
  });
  m += '</g>';
  return m;
}
function ballonPropMarkup() {
  const tag = (cls, x, y, w, fill, ink, txt, tcls) => '<g class="' + cls + '" opacity="0"><rect x="' + (x - w / 2) + '" y="' + (y - 24) + '" width="' + w + '" height="48" rx="24" fill="' + fill + '" stroke="#1B120C" stroke-width="3"/><text class="' + tcls + '" x="' + x + '" y="' + (y + 11) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="' + ink + '">' + '</text></g>';
  return '<defs><radialGradient id="pblg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient>' +
    '<clipPath id="pblL"><rect x="-130" y="-130" width="130" height="260"/></clipPath><clipPath id="pblR"><rect x="0" y="-130" width="130" height="260"/></clipPath></defs>' +
    '<ellipse class="blglow" cx="200" cy="190" rx="190" ry="180" fill="url(#pblg)" opacity=".4"/>' +
    '<g transform="translate(200 352)">' + pyriteBlockMarkup("pbp", 230) + '</g>' +
    '<g class="blcore" opacity="0"><ellipse cx="200" cy="186" rx="4" ry="104" fill="#CDAE55" stroke="#5C4A16" stroke-width="3"/></g>' +
    '<g class="blhalfL"><g transform="translate(200 186)"><g clip-path="url(#pblL)">' + ballonBallMarkup("pbl", "gold", 104) + '</g><ellipse class="blfaceL" cx="0" cy="0" rx="0" ry="104" fill="#B8963E" stroke="#4A3A10" stroke-width="3"/></g></g>' +
    '<g class="blhalfR"><g transform="translate(200 186)"><g clip-path="url(#pblR)">' + ballonBallMarkup("pbr", "gold", 104) + '</g><ellipse class="blfaceR" cx="0" cy="0" rx="0" ry="104" fill="#B8963E" stroke="#4A3A10" stroke-width="3"/></g></g>' +
    tag("bltagA", 92, 40, 170, "#F0C75A", "#1B120C", "", "bltxtA") + tag("bltagB", 308, 40, 170, "#CDAE55", "#1B120C", "", "bltxtB") +
    tag("bltagC", 200, 382, 260, "#1F3A68", "#FFE7A0", "", "bltxtC") +
    '<g class="blq" opacity="0"><circle cx="200" cy="40" r="30" fill="#E5534B" stroke="#FFFFFF" stroke-width="4"/><text x="200" y="53" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#FFFFFF">?</text></g>';
}

// Tutankhamun's iron dagger, generic drawing (95.json): horizontal, guard centre at 0,0, blade pointing right (tip at x=330), crystal knob at x=-270.
// Classes: dgblade (iron blade), dgglow (blade glow, opacity 0), dgsheath (gold sheath over the blade; slide it along +x to draw the blade). No photographs, no museum marks.
function daggerMarkup(n, opts) {
  const o = opts || {};
  const defs = '<defs><linearGradient id="dgir' + n + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2F5F8"/><stop offset=".45" stop-color="#B9C2CC"/><stop offset=".55" stop-color="#8A949F"/><stop offset="1" stop-color="#5E6773"/></linearGradient>' +
    '<linearGradient id="dggo' + n + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#A8761C"/></linearGradient>' +
    '<radialGradient id="dgcr' + n + '" cx=".38" cy=".34" r=".75"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#D6ECF6"/><stop offset="1" stop-color="#86A8BC"/></radialGradient>' +
    '<radialGradient id="dggl' + n + '" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#CFEFFF" stop-opacity=".9"/><stop offset="1" stop-color="#7FC8FF" stop-opacity="0"/></radialGradient></defs>';
  const go = "url(#dggo" + n + ")", ink = "#6A4A10";
  let bands = "";
  for (let k = 0; k < 7; k++) { const x = -224 + k * 27; bands += '<rect x="' + x + '" y="-26" width="13" height="52" rx="3" fill="' + (k % 2 ? "#2A4A9A" : "#B0302A") + '" opacity=".9"/>'; }
  let dots = "";
  for (let k = 0; k < 13; k++) dots += '<circle cx="' + (-228 + k * 15) + '" cy="-24" r="3.2" fill="#FFF3C4"/><circle cx="' + (-228 + k * 15) + '" cy="24" r="3.2" fill="#FFF3C4"/>';
  let chev = "";
  for (let k = 0; k < 9; k++) { const x = 10 + k * 28; chev += '<path d="M' + x + ' -20 L' + (x + 14) + ' 0 L' + x + ' 20" stroke="' + ink + '" stroke-width="3.5" fill="none" opacity=".55"/>'; }
  return defs +
    '<ellipse class="dgglow" cx="150" cy="0" rx="230" ry="70" fill="url(#dggl' + n + ')" opacity="0"/>' +
    '<g class="dgblade"><path d="M-20 -24 L250 -17 L332 0 L250 17 L-20 24Z" fill="url(#dgir' + n + ')" stroke="#3A424C" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="M-10 0 L300 0" stroke="#E8EDF2" stroke-width="3" opacity=".8"/><path d="M0 -12 L240 -9" stroke="#FFFFFF" stroke-width="4" opacity=".35" stroke-linecap="round"/></g>' +
    // grip
    '<rect x="-240" y="-31" width="208" height="62" rx="12" fill="' + go + '" stroke="' + ink + '" stroke-width="5"/>' + bands + dots +
    // guard
    '<path d="M-40 -48 Q-28 -30 -24 0 Q-28 30 -40 48 L-14 48 Q-6 24 -6 0 Q-6 -24 -14 -48Z" fill="' + go + '" stroke="' + ink + '" stroke-width="5" stroke-linejoin="round"/>' +
    // collar and crystal knob
    '<rect x="-256" y="-24" width="20" height="48" rx="5" fill="' + go + '" stroke="' + ink + '" stroke-width="4"/>' +
    '<circle cx="-284" cy="0" r="34" fill="url(#dgcr' + n + ')" stroke="#4E6A7C" stroke-width="5"/>' +
    '<path d="M-300 -18 L-284 -6 L-266 -18 M-284 -6 L-284 18" stroke="#FFFFFF" stroke-width="2.5" opacity=".7" fill="none"/><ellipse cx="-294" cy="-14" rx="9" ry="5" fill="#FFFFFF" opacity=".85"/>' +
    (o.sheath === false ? '' : '<g class="dgsheath"><path d="M-16 -33 L250 -25 Q352 -6 352 0 Q352 6 250 25 L-16 33Z" fill="' + go + '" stroke="' + ink + '" stroke-width="5" stroke-linejoin="round"/>' +
      '<rect x="-16" y="-33" width="22" height="66" fill="#2A4A9A" opacity=".85"/>' + chev +
      '<circle cx="346" cy="0" r="12" fill="' + go + '" stroke="' + ink + '" stroke-width="4"/><path d="M20 -18 L230 -12" stroke="#FFF6D2" stroke-width="5" opacity=".5" stroke-linecap="round"/></g>');
}
// hook and payoff prop (95.json): the dagger on a diagonal in a night sky; the sheath slides off on slide_cue, a meteor streaks into the blade on meteor_cue and the blade glows; an optional tag pops on tag_cue (tag_text)
function skydaggerPropMarkup() {
  let stars = "";
  for (let k = 0; k < 22; k++) { const x = (k * 97 + 31) % 390 + 5, y = (k * 53 + 17) % 230 + 8; stars += '<circle class="sdstar" cx="' + x + '" cy="' + y + '" r="' + (1.6 + (k % 3)) + '" fill="#FFF6D2"/>'; }
  return '<defs><radialGradient id="psdg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".6"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient>' +
    '<linearGradient id="psdt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset=".75" stop-color="#FFD27A" stop-opacity=".7"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient></defs>' +
    '<g opacity=".8">' + stars + '</g>' +
    '<circle cx="200" cy="215" r="175" fill="url(#psdg)" opacity=".55"/>' +
    '<g class="sddagger"><g transform="translate(196 214) rotate(-32) scale(.5)">' + daggerMarkup("psd", {}) + '</g></g>' +
    '<g class="sdmeteor" opacity="0"><path d="M-150 -90 L-6 -7 L0 0 L-12 6Z" fill="url(#psdt)"/><circle r="15" fill="#FFFFFF"/><circle r="26" fill="#FFD27A" opacity=".45"/></g>' +
    '<g class="sdflash" opacity="0"><circle cx="0" cy="0" r="60" fill="#FFFFFF" opacity=".55"/>' + [0, 1, 2, 3, 4, 5, 6, 7].map(k => '<path d="M0 0 L' + (Math.cos(k * .785) * 120).toFixed(0) + ' ' + (Math.sin(k * .785) * 120).toFixed(0) + '" stroke="#FFF6D2" stroke-width="6" stroke-linecap="round"/>').join("") + '</g>' +
    '<g class="sdtag" opacity="0"><rect x="36" y="338" width="328" height="50" rx="25" fill="#1F3A68" stroke="#F0C75A" stroke-width="3"/><text class="sdtagtxt" x="200" y="371" text-anchor="middle" font-family="Inter" font-weight="900" font-size="27" fill="#FFE7A0">FROM SPACE</text></g>';
}
// Holy Crown of Hungary (98.json): a generic drawing of the jewelled band, enamel plaques, hanging chains, crossing arches and the leaning cross. Base centre at 0,0, about 270 wide and 280 tall. id makes the gradient ids unique
function hcCrownSvg(id) {
  const g = "hcg" + id, e = "hce" + id;
  const pend = (x) => `<path d="M${x} -40 L${x} 30" stroke="#C9A24B" stroke-width="3"/><circle cx="${x}" cy="36" r="7" fill="#C0392B" stroke="#7A5514" stroke-width="2"/><circle cx="${x - 7}" cy="46" r="5" fill="url(#${g})"/><circle cx="${x + 7}" cy="46" r="5" fill="url(#${g})"/><circle cx="${x}" cy="52" r="5" fill="url(#${g})"/>`;
  const plaque = (x) => `<rect x="${x - 17}" y="-60" width="34" height="40" rx="5" fill="url(#${e})" stroke="#7A5514" stroke-width="3"/><circle cx="${x}" cy="-46" r="7" fill="#F0C75A" opacity=".85"/><path d="M${x - 8} -28 Q${x} -40 ${x + 8} -28" stroke="#F0C75A" stroke-width="3" fill="none" opacity=".85"/>`;
  const gem = (x, c) => `<rect x="${x - 9}" y="-50" width="18" height="22" rx="4" fill="${c}" stroke="#7A5514" stroke-width="3"/><rect x="${x - 5}" y="-47" width="5" height="7" rx="2" fill="#FFFFFF" opacity=".6"/>`;
  return `<defs><linearGradient id="${g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="${e}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A86D0"/><stop offset="1" stop-color="#1F4C8E"/></linearGradient></defs>` +
    // pendants on both sides
    [-128, -116, 116, 128].map(pend).join("") +
    // the arches, back then front
    `<path d="M-112 -66 Q-104 -196 0 -204 Q104 -196 112 -66" fill="none" stroke="#7A5514" stroke-width="28" stroke-linecap="round"/><path d="M-112 -66 Q-104 -196 0 -204 Q104 -196 112 -66" fill="none" stroke="url(#${g})" stroke-width="20" stroke-linecap="round"/>` +
    [[-92, -150], [-52, -188], [52, -188], [92, -150]].map(([x, y]) => `<rect x="${x - 9}" y="${y - 11}" width="18" height="22" rx="3" fill="url(#${e})" stroke="#7A5514" stroke-width="2"/>`).join("") +
    `<path d="M0 -204 L0 -110" stroke="#7A5514" stroke-width="26" stroke-linecap="round"/><path d="M0 -204 L0 -110" stroke="url(#${g})" stroke-width="18" stroke-linecap="round"/><rect x="-9" y="-178" width="18" height="24" rx="3" fill="url(#${e})" stroke="#7A5514" stroke-width="2"/>` +
    // the leaning cross on top
    `<circle cx="0" cy="-208" r="12" fill="url(#${g})" stroke="#7A5514" stroke-width="3"/><g transform="translate(0 -214) rotate(14)"><rect x="-7" y="-62" width="14" height="62" rx="3" fill="url(#${g})" stroke="#7A5514" stroke-width="3"/><rect x="-24" y="-46" width="48" height="13" rx="3" fill="url(#${g})" stroke="#7A5514" stroke-width="3"/></g>` +
    // gables above the band: big arched front plate and small side gables
    [-74, 74].map(x => `<path d="M${x - 18} -66 L${x} -98 L${x + 18} -66Z" fill="url(#${g})" stroke="#7A5514" stroke-width="3" stroke-linejoin="round"/><circle cx="${x}" cy="-78" r="5" fill="#2FA36A"/>`).join("") +
    [-40, 40].map(x => `<path d="M${x - 14} -66 Q${x} -96 ${x + 14} -66Z" fill="url(#${g})" stroke="#7A5514" stroke-width="3"/><circle cx="${x}" cy="-76" r="4" fill="#C0392B"/>`).join("") +
    `<path d="M-30 -66 L-30 -108 Q0 -150 30 -108 L30 -66Z" fill="url(#${g})" stroke="#7A5514" stroke-width="4"/><path d="M-20 -70 L-20 -106 Q0 -134 20 -106 L20 -70Z" fill="url(#${e})"/><circle cx="0" cy="-104" r="8" fill="#F0C75A"/><circle cx="0" cy="-104" r="12" fill="none" stroke="#F0C75A" stroke-width="2"/><path d="M-10 -72 Q0 -94 10 -72" fill="#F0C75A" opacity=".9"/>` +
    // the band
    `<path d="M-124 -4 Q0 14 124 -4 L124 -70 Q0 -54 -124 -70Z" fill="url(#${g})" stroke="#7A5514" stroke-width="5" stroke-linejoin="round"/>` +
    [-96, -32, 32, 96].map(plaque).join("") + [[-64, "#C0392B"], [0, "#2FA36A"], [64, "#C0392B"], [-120, "#2FA36A"], [120, "#2FA36A"]].map(([x, c]) => gem(x, c)).join("") +
    Array.from({ length: 17 }, (_, k) => { const x = -120 + k * 15; return `<circle cx="${x}" cy="${(-68 + 16 * (1 - Math.pow(x / 124, 2))).toFixed(1)}" r="4" fill="#FFFDF4" stroke="#B8A880" stroke-width="1.5"/><circle cx="${x}" cy="${(-4 + 14 * (1 - Math.pow(x / 124, 2))).toFixed(1)}" r="4" fill="#FFFDF4" stroke="#B8A880" stroke-width="1.5"/>`; }).join("") +
    `<path d="M-110 -16 Q0 2 110 -16" stroke="#FFFFFF" stroke-width="5" fill="none" opacity=".25"/>`;
}
// Empress Eugenie's crown (134.json): a generic drawing of a gold crown with eight eagles around the band, arches set with diamonds, emeralds on the band and an orb and cross on top. Not a likeness of the real piece's details.
// Base centre at 0,0, about 270 wide and 300 tall. bend (0 to 1) crushes it: the arches lean and flatten, the band dents. id makes the gradient ids unique
// ---------- strangnas (146.json): generic drawings for the 2018 theft of the Swedish royal funeral regalia from Strängnäs Cathedral. No real likenesses: a closed gold crown with arches and a cross (a king's), an open gold crown with pointed fleurons (a queen's), a gold orb with a cross, red cushions, a green wheelie bin, a small white motorboat, faceless silhouettes only.
function swGrad(id) { return '<defs><linearGradient id="' + id + 'g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient></defs>'; }
function swCrownSvg(id, queen) { // base centre at 0,0, about 200 wide; king about 210 tall, queen about 120 tall. Uses gradient id+"g" (call swGrad(id) once first)
  const G = 'url(#' + id + 'g)';
  let s = '';
  if (!queen) {
    [-70, 70].forEach(x => { s += '<path d="M' + x + ' -50 Q' + (x * .85) + ' -160 0 -160" fill="none" stroke="#8A5E12" stroke-width="12" opacity=".7"/>'; });
    [-96, 0, 96].forEach(x => { const p = 'M' + x + ' -50 Q' + (x * .9) + ' -170 0 -164'; s += '<path d="' + p + '" fill="none" stroke="#7A5514" stroke-width="22" stroke-linecap="round"/><path d="' + p + '" fill="none" stroke="' + G + '" stroke-width="14" stroke-linecap="round"/>'; });
    [-58, 58].forEach(x => { s += '<circle cx="' + x + '" cy="-128" r="5" fill="#FFFDF4" stroke="#B8A880" stroke-width="1.5"/><circle cx="' + (x * .6) + '" cy="-152" r="5" fill="#FFFDF4" stroke="#B8A880" stroke-width="1.5"/>'; });
    s += '<circle cy="-180" r="20" fill="' + G + '" stroke="#7A5514" stroke-width="4"/><path d="M-20 -180 L20 -180" stroke="#7A5514" stroke-width="4"/><rect x="-5" y="-230" width="10" height="36" rx="3" fill="' + G + '" stroke="#7A5514" stroke-width="3"/><rect x="-16" y="-220" width="32" height="10" rx="3" fill="' + G + '" stroke="#7A5514" stroke-width="3"/>';
  } else {
    for (let k = 0; k < 5; k++) { const x = -88 + k * 44; s += '<path d="M' + (x - 22) + ' -48 L' + x + ' -112 L' + (x + 22) + ' -48 Z" fill="' + G + '" stroke="#7A5514" stroke-width="4" stroke-linejoin="round"/><circle cx="' + x + '" cy="-118" r="8" fill="#FFFDF4" stroke="#B8A880" stroke-width="2"/><circle cx="' + x + '" cy="-70" r="7" fill="' + (k % 2 ? "#2F6FD0" : "#C8102E") + '" stroke="#5A3A08" stroke-width="2"/>'; }
  }
  s += '<path d="M-104 -54 Q0 -38 104 -54 L104 -6 Q0 10 -104 -6 Z" fill="' + G + '" stroke="#7A5514" stroke-width="5" stroke-linejoin="round"/>';
  for (let x = -92; x <= 92; x += 16) s += '<circle cx="' + x + '" cy="' + (-44 + 8 * (1 - Math.pow(x / 104, 2))).toFixed(1) + '" r="4.5" fill="#FFFDF4" stroke="#B8A880" stroke-width="1.5"/>';
  [-66, -22, 22, 66].forEach((x, k) => { s += '<ellipse cx="' + x + '" cy="' + (-20 + 7 * (1 - Math.pow(x / 104, 2))).toFixed(1) + '" rx="11" ry="9" fill="' + (k % 2 ? "#2F6FD0" : "#C8102E") + '" stroke="#5A3A08" stroke-width="2.5"/>'; });
  return s + '<path d="M-90 -12 Q0 2 90 -12" stroke="#FFFFFF" stroke-width="4" fill="none" opacity=".3"/>';
}
function swOrbSvg(id) { // gold orb with a band and a cross, base centre 0,0, about 110 tall
  const G = 'url(#' + id + 'g)';
  return '<circle cy="-44" r="40" fill="' + G + '" stroke="#7A5514" stroke-width="5"/><path d="M-40 -44 Q0 -30 40 -44 M0 -84 L0 -4" stroke="#B07D22" stroke-width="7" fill="none"/><circle cx="0" cy="-37" r="7" fill="#C8102E" stroke="#5A3A08" stroke-width="2"/><circle cx="-14" cy="-60" r="8" fill="#FFFFFF" opacity=".5"/>' +
    '<rect x="-5" y="-118" width="10" height="38" rx="3" fill="' + G + '" stroke="#7A5514" stroke-width="3"/><rect x="-15" y="-108" width="30" height="9" rx="3" fill="' + G + '" stroke="#7A5514" stroke-width="3"/>';
}
function swCushion(w) { const h = w * .28; return '<path d="M' + (-w / 2) + ' 0 Q' + (-w / 2 - 8) + ' ' + (-h) + ' ' + (-w / 2 + 10) + ' ' + (-h) + ' L' + (w / 2 - 10) + ' ' + (-h) + ' Q' + (w / 2 + 8) + ' ' + (-h) + ' ' + (w / 2) + ' 0 Z" fill="#A61E2A" stroke="#5A0E16" stroke-width="4"/><path d="M' + (-w / 2 + 14) + ' ' + (-h + 8) + ' L' + (w / 2 - 14) + ' ' + (-h + 8) + '" stroke="#E0525E" stroke-width="4" opacity=".6"/>'; }
function swRegalia(id, k) { // the set: king's crown on a cushion (left), orb (middle), queen's crown on a cushion (right); base centre 0,0, about 520 wide at k = 1
  return '<g transform="scale(' + (k || 1) + ')">' + swGrad(id) +
    '<g class="swk"><g transform="translate(-180 0)">' + swCushion(230) + '<g transform="translate(0 -56) scale(.9)">' + swCrownSvg(id, false) + '</g></g></g>' +
    '<g class="swo"><g transform="translate(0 0)">' + swCushion(120) + '<g transform="translate(0 -30)">' + swOrbSvg(id) + '</g></g></g>' +
    '<g class="swq"><g transform="translate(180 0)">' + swCushion(230) + '<g transform="translate(0 -56) scale(.9)">' + swCrownSvg(id, true) + '</g></g></g></g>';
}
function swBinSvg() { // green wheelie bin, bottom centre 0,0, about 150 wide, 230 tall; the lid top is at y -232
  return '<circle cx="-48" cy="-12" r="16" fill="#1B1E24"/><circle cx="-48" cy="-12" r="6" fill="#5A606C"/>' +
    '<path d="M-66 -200 L66 -200 L56 -22 L-56 -22 Z" fill="#2E7D4A" stroke="#123A22" stroke-width="6" stroke-linejoin="round"/><path d="M-40 -180 L-34 -40 M0 -180 L0 -40 M40 -180 L34 -40" stroke="#1F5A34" stroke-width="6" opacity=".6"/>' +
    '<rect x="-78" y="-232" width="156" height="34" rx="8" fill="#38935A" stroke="#123A22" stroke-width="6"/><rect x="-40" y="-246" width="80" height="16" rx="6" fill="#123A22"/>';
}
function swBoatSvg(id, cargo) { // small white motorboat, waterline centre 0,0, facing right, about 300 long; cargo puts tiny crowns in the back
  return '<path d="M-150 -40 L120 -40 Q160 -40 160 -20 L130 0 L-140 0 Z" fill="#F4F6FA" stroke="#2A2E36" stroke-width="6" stroke-linejoin="round"/><path d="M-148 -22 L150 -22" stroke="#1F3A68" stroke-width="8"/>' +
    '<path d="M-10 -40 L10 -80 L70 -80 L90 -40" fill="#9CC4E8" stroke="#2A2E36" stroke-width="5" stroke-linejoin="round" opacity=".9"/>' +
    '<rect x="-170" y="-60" width="22" height="50" rx="4" fill="#2A2E36"/>' +
    (cargo ? '<g transform="translate(-90 -40) scale(.22)">' + swGrad(id) + swCrownSvg(id, false) + '</g><g transform="translate(-40 -40) scale(.2)">' + swCrownSvg(id, true) + '</g>' : '');
}
function swBikeSvg(col) { // a faceless rider on a bicycle, wheels on y 0, about 150 wide, facing right
  const c = col || "#1B1E24";
  return '<circle cx="-50" cy="-30" r="30" fill="none" stroke="#2A2E36" stroke-width="7"/><circle cx="50" cy="-30" r="30" fill="none" stroke="#2A2E36" stroke-width="7"/><path d="M-50 -30 L-10 -30 L20 -76 L-24 -76 Z M20 -76 L50 -30 M14 -90 L30 -90" stroke="#C9CED6" stroke-width="6" fill="none" stroke-linejoin="round"/>' +
    '<path d="M-26 -84 L-4 -150 Q6 -160 18 -150 L30 -96 L16 -90 L4 -128 L-10 -84 Z" fill="' + c + '"/><circle cx="10" cy="-172" r="18" fill="' + c + '"/><path d="M-10 -84 L-12 -40 M-6 -84 L14 -50" stroke="' + c + '" stroke-width="12" stroke-linecap="round"/>';
}
function swPerson(col, hood) { // faceless standing silhouette, feet at 0,0, about 200 tall
  const c = col || "#2A3040";
  return '<path d="M-34 -150 Q0 -166 34 -150 L42 -40 L-42 -40 Z" fill="' + c + '"/><circle cx="0" cy="-178" r="26" fill="' + c + '"/>' + (hood ? '<path d="M-30 -176 Q-30 -212 0 -212 Q30 -212 30 -176 L22 -160 L-22 -160 Z" fill="' + c + '" stroke="#0E1018" stroke-width="3"/>' : '') + '<path d="M-30 -40 L-26 0 L-6 0 L-4 -40 M4 -40 L6 0 L26 0 L30 -40" fill="' + c + '"/>';
}
function swChurchSvg() { // generic red brick church with a tall tower and a green copper spire, base centre 0,0, about 440 wide, 560 tall
  let b = '';
  for (let y = -20; y > -300; y -= 22) b += '<path d="M-210 ' + y + ' L120 ' + y + '" stroke="#7A2A1E" stroke-width="2" opacity=".45"/>';
  return '<path d="M-210 0 L-210 -260 L-140 -340 L-70 -260 L-70 -300 L50 -300 L50 0 Z" fill="#A8432E" stroke="#5A1E14" stroke-width="6" stroke-linejoin="round"/>' + b +
    [-170, -120, -30, 10].map(x => '<path d="M' + x + ' -60 L' + x + ' -170 Q' + (x + 15) + ' -196 ' + (x + 30) + ' -170 L' + (x + 30) + ' -60 Z" fill="#3A4A6A" stroke="#5A1E14" stroke-width="4"/>').join('') +
    '<rect x="50" y="-380" width="120" height="380" fill="#B04A32" stroke="#5A1E14" stroke-width="6"/><path d="M50 -380 L110 -560 L170 -380 Z" fill="#4E9A7E" stroke="#1E4A3A" stroke-width="6" stroke-linejoin="round"/><path d="M110 -560 L110 -600 M98 -586 L122 -586" stroke="#F0C75A" stroke-width="6"/>' +
    '<circle cx="110" cy="-300" r="26" fill="#F3E6C4" stroke="#5A1E14" stroke-width="4"/><path d="M110 -300 L110 -318 M110 -300 L122 -296" stroke="#1B120C" stroke-width="4"/><path d="M90 0 L90 -70 Q110 -96 130 -70 L130 0 Z" fill="#4A2A1A" stroke="#2A140A" stroke-width="4"/>';
}
// ---------- dublin (139.json): generic drawings for the Irish Crown Jewels theft, 1907. No real likenesses: an eight-point star of diamonds with an emerald shamrock on a ruby cross (National Archives of Ireland description), a generic Victorian safe, a key ring, a faceless keeper silhouette.
function dbStarSvg(id) { // eight-point star, greater and lesser points, radius about 100, centred at 0,0
  const g = "dbsg" + id, r = "dbsr" + id;
  let pts = [];
  for (let k = 0; k < 16; k++) { const a = k * Math.PI / 8 - Math.PI / 2, R = k % 2 ? 34 : (k % 4 === 0 ? 102 : 74); pts.push((R * Math.cos(a)).toFixed(1) + " " + (R * Math.sin(a)).toFixed(1)); }
  let dots = "";
  for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4 - Math.PI / 2, L = k % 2 ? 60 : 82; for (let j = 1; j <= 3; j++) { const d = 30 + (L - 30) * j / 3.3; dots += '<circle cx="' + (d * Math.cos(a)).toFixed(1) + '" cy="' + (d * Math.sin(a)).toFixed(1) + '" r="' + (6 - j).toFixed(1) + '" fill="#FFFFFF" stroke="#8FA3B8" stroke-width="1.5"/>'; } }
  return '<defs><linearGradient id="' + g + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#DDE7F0"/><stop offset="1" stop-color="#A9BACB"/></linearGradient><radialGradient id="' + r + '" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".6" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></radialGradient></defs>' +
    '<path class="dbrays" d="M' + pts.join(" L") + ' Z" fill="url(#' + g + ')" stroke="#5E6E80" stroke-width="4" stroke-linejoin="round"/>' + dots +
    '<circle r="44" fill="url(#' + r + ')" stroke="#7A5514" stroke-width="4"/><circle r="34" fill="#FFFFFF" stroke="#C9A24A" stroke-width="2"/>' +
    '<g class="dbruby"><path d="M-24 -24 L24 24 M24 -24 L-24 24" stroke="#C8102E" stroke-width="12" stroke-linecap="round"/><path d="M-24 -24 L24 24 M24 -24 L-24 24" stroke="#FF6E7E" stroke-width="3" stroke-linecap="round" opacity=".7"/></g>' +
    '<g class="dbem"><path d="M0 4 Q3 18 9 26" stroke="#1E7A44" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="0" cy="-11" r="10" fill="#1FA35E" stroke="#0E5A30" stroke-width="2.5"/><circle cx="-10" cy="3" r="10" fill="#1FA35E" stroke="#0E5A30" stroke-width="2.5"/><circle cx="10" cy="3" r="10" fill="#1FA35E" stroke="#0E5A30" stroke-width="2.5"/><circle cx="-3" cy="-14" r="3" fill="#B8FFD6" opacity=".8"/></g>';
}
function dbCollarSvg() { // a gold knight's collar: a U of gold links with a small badge, about 120 wide, centred at 0,0
  let l = "";
  for (let k = 0; k <= 10; k++) { const a = Math.PI * k / 10, x = -52 * Math.cos(a), y = -40 + 62 * Math.sin(a); l += '<ellipse cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" rx="9" ry="7" fill="#F0C75A" stroke="#7A5514" stroke-width="3"/>'; }
  return l + '<circle cx="0" cy="36" r="14" fill="#F0C75A" stroke="#7A5514" stroke-width="3"/><circle cx="0" cy="36" r="6" fill="#1FA35E"/>';
}
function phBandSvg(id) { // pharaoh's bracelet (141.json): a plain gold band seen at an angle with one round blue lapis lazuli bead in front (Smithsonian: a simple gold band with one spherical lapis lazuli bead), centre 0,0, about 230 wide. Generic drawing, not a copy of the real piece
  return '<defs><linearGradient id="' + id + 'g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="' + id + 'b" cx=".35" cy=".32" r=".75"><stop offset="0" stop-color="#6E95EC"/><stop offset=".55" stop-color="#2346A8"/><stop offset="1" stop-color="#0E2160"/></radialGradient></defs>' +
    '<ellipse rx="100" ry="40" fill="none" stroke="#7A5210" stroke-width="34"/><ellipse rx="100" ry="40" fill="none" stroke="#A8761C" stroke-width="26"/>' +
    '<path d="M-100 0 A100 40 0 0 0 100 0" fill="none" stroke="#5E3F0A" stroke-width="34"/><path d="M-100 0 A100 40 0 0 0 100 0" fill="none" stroke="url(#' + id + 'g)" stroke-width="28"/>' +
    '<path d="M-90 10 A92 34 0 0 0 90 10" fill="none" stroke="#FFF6D0" stroke-width="5" opacity=".75"/>' +
    '<rect x="-40" y="25" width="14" height="32" rx="4" fill="#F0C75A" stroke="#7A5210" stroke-width="3"/><rect x="26" y="25" width="14" height="32" rx="4" fill="#F0C75A" stroke="#7A5210" stroke-width="3"/>' +
    '<circle cx="0" cy="41" r="27" fill="url(#' + id + 'b)" stroke="#0A1A4A" stroke-width="3"/><circle cx="-8" cy="50" r="2.5" fill="#F0C75A"/><circle cx="9" cy="36" r="2" fill="#F0C75A"/><circle cx="12" cy="54" r="2" fill="#F0C75A"/><ellipse cx="-9" cy="30" rx="9" ry="5" fill="#FFFFFF" opacity=".6"/>';
}
function phPotSvg(id) { // a gold smelter's crucible over flames, base centre at 0,0, about 260 wide, 300 tall. class phmolten is the glowing top, class phflame the flames
  return '<defs><radialGradient id="' + id + 'm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF4C0"/><stop offset=".5" stop-color="#FFB02E"/><stop offset="1" stop-color="#E8590C"/></radialGradient></defs>' +
    '<rect x="-150" y="-70" width="300" height="70" rx="10" fill="#3A3F47" stroke="#1B1E24" stroke-width="6"/><rect x="-120" y="-60" width="240" height="40" rx="6" fill="#1B1E24"/>' +
    '<g class="phflame">' + [-80, -40, 0, 40, 80].map((x, k) => '<path d="M' + (x - 18) + ' -24 Q' + (x - 22) + ' -60 ' + x + ' ' + (-96 - (k % 2) * 18) + ' Q' + (x + 22) + ' -60 ' + (x + 18) + ' -24 Z" fill="' + (k % 2 ? "#FFB02E" : "#FF6A2E") + '"/>').join("") + '</g>' +
    '<path d="M-96 -270 L96 -270 L72 -96 Q0 -78 -72 -96 Z" fill="#6E6A66" stroke="#2E2C2A" stroke-width="7" stroke-linejoin="round"/><path d="M-80 -250 L-64 -110" stroke="#9C9690" stroke-width="8" opacity=".5"/>' +
    '<ellipse cx="0" cy="-270" rx="96" ry="22" fill="#2E2C2A"/><ellipse class="phmolten" cx="0" cy="-268" rx="86" ry="17" fill="url(#' + id + 'm)"/>';
}
function dbSafeSvg(id, inner) { // generic Victorian safe, 240 wide, 280 tall, bottom centre at 0,0. Door is class dbdoor (hinge at x -112), interior is class dbinside
  return '<rect x="-120" y="-292" width="240" height="282" rx="12" fill="#2F4A3C" stroke="#122019" stroke-width="7"/>' +
    '<rect x="-100" y="-10" width="30" height="12" rx="3" fill="#122019"/><rect x="70" y="-10" width="30" height="12" rx="3" fill="#122019"/>' +
    '<g class="dbinside"><rect x="-104" y="-276" width="208" height="250" rx="6" fill="#5A101C" stroke="#122019" stroke-width="4"/><path d="M-104 -150 L104 -150" stroke="#3A0A12" stroke-width="8"/>' + (inner || "") + '</g>' +
    '<g class="dbdoor"><rect x="-112" y="-284" width="224" height="266" rx="8" fill="#355543" stroke="#122019" stroke-width="5"/>' +
    '<rect x="-94" y="-266" width="188" height="230" rx="6" fill="none" stroke="#F0C75A" stroke-width="3" opacity=".85"/><rect x="-84" y="-256" width="168" height="210" rx="4" fill="none" stroke="#F0C75A" stroke-width="1.5" opacity=".6"/>' +
    '<circle cx="0" cy="-170" r="34" fill="#C9CED6" stroke="#3A3F47" stroke-width="5"/><circle cx="0" cy="-170" r="12" fill="#3A3F47"/>' + Array.from({ length: 12 }, (_, k) => { const a = k * Math.PI / 6; return '<path d="M' + (24 * Math.sin(a)).toFixed(1) + ' ' + (-170 - 24 * Math.cos(a)).toFixed(1) + ' L' + (30 * Math.sin(a)).toFixed(1) + ' ' + (-170 - 30 * Math.cos(a)).toFixed(1) + '" stroke="#3A3F47" stroke-width="3"/>'; }).join("") +
    '<path d="M-10 -100 L-10 -76 M10 -100 L10 -76" stroke="#F0C75A" stroke-width="7" stroke-linecap="round"/><rect x="-24" y="-82" width="48" height="12" rx="6" fill="#F0C75A" stroke="#7A5514" stroke-width="2"/>' +
    '<path d="M-14 -126 L14 -126 L8 -114 L-8 -114 Z" fill="#1B120C"/><circle cx="0" cy="-130" r="7" fill="#1B120C"/></g>';
}
function dbBoxSvg(open) { // small velvet jewel case, 90 wide, bottom centre at 0,0
  return '<rect x="-45" y="-34" width="90" height="34" rx="5" fill="#1F3A68" stroke="#0E1E3A" stroke-width="3"/><rect x="-37" y="-28" width="74" height="22" rx="4" fill="#E8D9B8"/>' +
    (open ? '<path d="M-45 -34 L-40 -78 L40 -78 L45 -34 Z" fill="#1F3A68" stroke="#0E1E3A" stroke-width="3"/><path d="M-36 -40 L-32 -70 L32 -70 L36 -40 Z" fill="#E8D9B8" opacity=".7"/>' : '<rect x="-45" y="-48" width="90" height="16" rx="5" fill="#1F3A68" stroke="#0E1E3A" stroke-width="3"/>');
}
function dbKeysSvg() { // a ring with two old keys hanging, ring centre at 0,0
  const key = (r) => '<g transform="rotate(' + r + ')"><circle cx="0" cy="48" r="14" fill="none" stroke="#F0C75A" stroke-width="7"/><path d="M0 62 L0 140" stroke="#F0C75A" stroke-width="9" stroke-linecap="round"/><path d="M0 120 L18 120 L18 130 M0 136 L14 136" stroke="#F0C75A" stroke-width="8" stroke-linecap="square"/><path d="M0 62 L0 140" stroke="#7A5514" stroke-width="2" opacity=".5"/></g>';
  return '<circle r="30" fill="none" stroke="#C9CED6" stroke-width="7"/>' + key(18) + key(-18);
}
function dbKeeperSvg() { // faceless navy silhouette with a top hat, feet at 0,0, about 300 tall
  return '<rect x="-30" y="-312" width="60" height="58" rx="6" fill="#1B2A44"/><rect x="-46" y="-258" width="92" height="10" rx="5" fill="#1B2A44"/>' +
    '<circle cx="0" cy="-222" r="32" fill="#2A3E62"/><path d="M-56 -180 Q0 -198 56 -180 L66 -40 L-66 -40 Z" fill="#2A3E62"/><path d="M-12 -186 L0 -150 L12 -186 Z" fill="#FFFFFF" opacity=".85"/>' +
    '<path d="M-40 -40 L-36 0 L-10 0 L-6 -40 M6 -40 L10 0 L36 0 L40 -40" fill="#1B2A44"/>';
}
function egCrownSvg(id, bend) {
  const b = bend || 0, g = "egg" + id, d = "egd" + id;
  const topX = 46 * b, topY = -206 + 74 * b;
  const bandY = x => (-62 + 14 * (1 - Math.pow(x / 124, 2)) + (b ? 16 * b * Math.exp(-Math.pow((x - 40) / 50, 2)) : 0));
  const bandB = x => (-4 + 14 * (1 - Math.pow(x / 124, 2)) + (b ? 10 * b * Math.exp(-Math.pow((x - 40) / 50, 2)) : 0));
  const xs = [-112, -56, 0, 56, 112];
  const arch = x => { const y0 = bandY(x), cx = x * (0.95 - .25 * b) + 30 * b, cy = -184 + 60 * b + (x > 0 ? 30 * b : 0); return [x, y0, cx, cy]; };
  const pt = (a, t) => { const [x0, y0, cx, cy] = a, u = 1 - t; return [u * u * x0 + 2 * u * t * cx + t * t * topX, u * u * y0 + 2 * u * t * cy + t * t * topY]; };
  let s = `<defs><linearGradient id="${g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="${d}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3FCB86"/><stop offset="1" stop-color="#14794A"/></linearGradient></defs>`;
  // back arches (thin, darker), then front arches
  [-84, -28, 28, 84].forEach(x => { const a = arch(x); s += `<path d="M${a[0]} ${a[1].toFixed(1)} Q${a[2].toFixed(1)} ${(a[3] + 12).toFixed(1)} ${topX.toFixed(1)} ${topY.toFixed(1)}" fill="none" stroke="#8A5E12" stroke-width="12" stroke-linecap="round" opacity=".7"/>`; });
  xs.forEach(x => { const a = arch(x), p = `M${a[0]} ${a[1].toFixed(1)} Q${a[2].toFixed(1)} ${a[3].toFixed(1)} ${topX.toFixed(1)} ${topY.toFixed(1)}`;
    s += `<path d="${p}" fill="none" stroke="#7A5514" stroke-width="24" stroke-linecap="round"/><path d="${p}" fill="none" stroke="url(#${g})" stroke-width="16" stroke-linecap="round"/>`;
    for (let k = 1; k < 6; k++) { const q = pt(a, k / 6.4); s += `<circle class="egdia" cx="${q[0].toFixed(1)}" cy="${q[1].toFixed(1)}" r="4.6" fill="#FFFFFF" stroke="#B8C4D0" stroke-width="1.5"/>`; } });
  // orb and cross on top
  s += `<g transform="translate(${topX.toFixed(1)} ${(topY - 14).toFixed(1)}) rotate(${(22 * b).toFixed(1)})"><circle r="22" fill="url(#${g})" stroke="#7A5514" stroke-width="4"/><path d="M-22 0 Q0 8 22 0" stroke="url(#${d})" stroke-width="7" fill="none"/><circle cx="-8" cy="-8" r="6" fill="#FFFFFF" opacity=".55"/>` +
    `<rect x="-6" y="-60" width="12" height="40" rx="3" fill="url(#${g})" stroke="#7A5514" stroke-width="3"/><rect x="-19" y="-50" width="38" height="11" rx="3" fill="url(#${g})" stroke="#7A5514" stroke-width="3"/><circle cy="-44" r="4" fill="#FFFFFF"/></g>`;
  // the band
  let top = "", bot = ""; for (let x = -124; x <= 124; x += 8) { top += (x === -124 ? "M" : " L") + x + " " + bandY(x).toFixed(1); bot = " L" + x + " " + bandB(x).toFixed(1) + bot; }
  s += `<path d="${top}${bot.replace(/^ L/, " L")} Z" fill="url(#${g})" stroke="#7A5514" stroke-width="5" stroke-linejoin="round"/>`;
  for (let x = -116; x <= 116; x += 14) { s += `<circle class="egdia" cx="${x}" cy="${(bandY(x) + 7).toFixed(1)}" r="4" fill="#FFFFFF" stroke="#B8C4D0" stroke-width="1.5"/><circle class="egdia" cx="${x}" cy="${(bandB(x) - 7).toFixed(1)}" r="4" fill="#FFFFFF" stroke="#B8C4D0" stroke-width="1.5"/>`; }
  [-90, -30, 30, 90].forEach(x => { const y = (bandY(x) + bandB(x)) / 2; s += `<ellipse class="egem" cx="${x}" cy="${y.toFixed(1)}" rx="13" ry="10" fill="url(#${d})" stroke="#0E5A36" stroke-width="3"/><ellipse cx="${x - 4}" cy="${(y - 3).toFixed(1)}" rx="4" ry="3" fill="#FFFFFF" opacity=".6"/>`; });
  [-120, -60, 0, 60, 120].forEach(x => { const y = (bandY(x) + bandB(x)) / 2; s += `<circle cx="${x}" cy="${y.toFixed(1)}" r="9" fill="#FFFFFF" stroke="#B8C4D0" stroke-width="2"/>`; });
  // eagles at the foot of the arches (five of the eight show from the front)
  xs.forEach(x => { const y = bandY(x) - 20, r = (b ? 20 * b * (x > 0 ? 1 : -.4) : 0);
    s += `<g class="egeagle" transform="translate(${x} ${y.toFixed(1)}) rotate(${r.toFixed(1)})"><path d="M0 -12 L7 -3 L26 -12 L20 2 L8 2 L5 16 L-5 16 L-8 2 L-20 2 L-26 -12 L-7 -3 Z" fill="url(#${g})" stroke="#7A5514" stroke-width="3" stroke-linejoin="round"/><circle cy="-14" r="6" fill="url(#${g})" stroke="#7A5514" stroke-width="3"/></g>`; });
  s += `<path d="M-110 ${(bandB(-110) - 12).toFixed(1)} Q0 ${(bandB(0) - 10).toFixed(1)} 110 ${(bandB(110) - 12).toFixed(1)}" stroke="#FFFFFF" stroke-width="4" fill="none" opacity=".25"/>`;
  return s;
}
function icCrownSvg(id, band) {
  // the Iron Crown (99.json): a low circlet of hinged gold panels with gems and enamel rosettes, seen slightly from above; the thin inner band (class icband) shows along the back rim.
  // Base centre at 0,0, about 300 wide and 140 tall. band: colour of the inner band ("#4E545E" reads as iron, "#E4E9F0" as silver)
  const g = "icg" + id, e = "ice" + id, ry = 30, R = 150, H = 110;
  const top = x => (-H + ry * Math.sqrt(Math.max(0, 1 - (x / R) * (x / R)))).toFixed(1), bot = x => (ry * Math.sqrt(Math.max(0, 1 - (x / R) * (x / R)))).toFixed(1);
  const bc = band || "#4E545E";
  let o = `<defs><linearGradient id="${g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="${e}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A5E12"/><stop offset=".25" stop-color="#F0C75A"/><stop offset=".55" stop-color="#FFF0B8"/><stop offset=".8" stop-color="#E0B24A"/><stop offset="1" stop-color="#7A5514"/></linearGradient></defs>`;
  // inside of the circlet and the back rim
  o += `<ellipse cx="0" cy="${-H}" rx="${R}" ry="${ry}" fill="#3A2810" stroke="#7A5514" stroke-width="4"/><path d="M${-R + 6} ${-H + 8} A${R - 6} ${ry - 4} 0 0 1 ${R - 6} ${-H + 8} L${R - 6} ${-H + 40} A${R - 6} ${ry - 4} 0 0 0 ${-R + 6} ${-H + 40}Z" fill="#6A4A18" opacity=".7"/>`;
  // the thin inner band along the back
  o += `<path class="icband" d="M${-R + 12} ${-H + 12} A${R - 12} ${ry - 6} 0 0 1 ${R - 12} ${-H + 12}" fill="none" stroke="${bc}" stroke-width="13" stroke-linecap="round"/><path class="icbandhi" d="M${-R + 40} ${-H - 4} A${R - 30} ${ry - 10} 0 0 1 ${R - 60} ${-H - 6}" fill="none" stroke="#FFFFFF" stroke-width="3" opacity=".35"/>`;
  // front face
  o += `<path d="M${-R} ${-H} A${R} ${ry} 0 0 0 ${R} ${-H} L${R} 0 A${R} ${ry} 0 0 1 ${-R} 0Z" fill="url(#${e})" stroke="#7A5514" stroke-width="5" stroke-linejoin="round"/>`;
  // hinges between the panels (six panels round the circlet, three on show)
  [-75, 75].forEach(x => { o += `<path d="M${x} ${top(x)} L${x} ${bot(x)}" stroke="#7A5514" stroke-width="5"/>` + [0, 1, 2, 3].map(k => `<circle cx="${x}" cy="${(+top(x) + 14 + k * 30).toFixed(1)}" r="4.5" fill="#FFF0B8" stroke="#7A5514" stroke-width="2"/>`).join(""); });
  // panel decoration: a big gem in the middle, four enamel rosettes round it, small gems at the corners
  const gems = ["#B3262E", "#2F5FB3", "#7A3FA0"];
  [[-118, .62, 0], [0, 1, 1], [118, .62, 2]].forEach(([cx, sx, gi]) => {
    const mid = (+top(cx) + +bot(cx)) / 2;
    o += `<g transform="translate(${cx} ${mid.toFixed(1)}) scale(${sx} 1)">` +
      `<rect x="-20" y="-25" width="40" height="50" rx="10" fill="${gems[gi]}" stroke="#7A5514" stroke-width="4"/><rect x="-12" y="-19" width="9" height="14" rx="4" fill="#FFFFFF" opacity=".55"/>` +
      [[-40, -26], [40, -26], [-40, 26], [40, 26]].map(([x, y], k) => `<g transform="translate(${x} ${y})">` + [0, 72, 144, 216, 288].map(a => `<ellipse cx="0" cy="-8" rx="5" ry="8" fill="${k % 2 ? "#2FA36A" : "#3A7AD0"}" transform="rotate(${a})"/>`).join("") + `<circle r="4" fill="#FFE7A0"/></g>`).join("") +
      [[0, -38], [0, 38]].map(([x, y], k) => `<circle cx="${x}" cy="${y}" r="7" fill="${gems[(gi + k + 1) % 3]}" stroke="#7A5514" stroke-width="2.5"/>`).join("") +
      `</g>`;
  });
  // gold lips on the top and bottom edges, and a shine
  o += `<path d="M${-R} ${-H} A${R} ${ry} 0 0 0 ${R} ${-H}" fill="none" stroke="#FFF0B8" stroke-width="5"/><path d="M${-R} 0 A${R} ${ry} 0 0 0 ${R} 0" fill="none" stroke="#7A5514" stroke-width="6"/>` +
    `<path d="M${-R + 20} ${-H + 30} L${-R + 20} ${-14}" stroke="#FFFFFF" stroke-width="6" opacity=".22" stroke-linecap="round"/>`;
  return o;
}
function kissPaintSvg(id, opts) {
  // a simplified golden square painting (101.json, after Klimt's The Kiss, a public-domain work, drawn generically): centre 0,0, 300 x 300 inside a gold frame.
  // Dark gold-speckled ground, a flower meadow, two embracing robed figures (one robe with dark and light rectangles, one with coloured rounds), faceless heads. opts.bare hides the gold (grey sketch), opts.unfinished leaves the lower-right corner as a grey sketch.
  opts = opts || {};
  const g = "url(#kpg" + id + ")", sp = [];
  for (let k = 0; k < 70; k++) { const x = -140 + ((k * 73) % 280), y = -140 + ((k * 151) % 230); sp.push(`<circle cx="${x}" cy="${y}" r="${1.5 + (k % 3)}" fill="#F0C75A" opacity="${.35 + (k % 4) * .15}"/>`); }
  const rects = [[-58, -40], [-40, 0], [-62, 34], [-36, 70], [-56, 104], [-30, -70]].map(([x, y], k) => `<rect x="${x}" y="${y}" width="${14 + (k % 2) * 6}" height="${26 + (k % 3) * 8}" fill="${k % 2 ? "#F4F1E6" : "#1B120C"}" stroke="#7A5210" stroke-width="1.5"/>`).join("");
  const rounds = [[18, 10, "#C23A5A"], [36, 46, "#3A7AC2"], [14, 80, "#E07A2E"], [40, 110, "#7A3AA2"], [24, 132, "#3AA27A"], [48, 18, "#E0C030"]].map(([x, y, c]) => `<circle cx="${x}" cy="${y}" r="9" fill="${c}" stroke="#7A5210" stroke-width="2"/><circle cx="${x}" cy="${y}" r="4" fill="#FFF0B8"/>`).join("");
  const flowers = Array.from({ length: 22 }, (_, k) => { const x = -140 + k * 13.5, y = 122 + (k % 3) * 8; return `<circle cx="${x}" cy="${y}" r="5" fill="${["#E0525A", "#4A8AD8", "#F4E04A", "#E89AD0"][k % 4]}"/>`; }).join("");
  const art = `<rect x="-150" y="-150" width="300" height="300" fill="#2A2416"/><g class="kpspeck">${sp.join("")}</g>` +
    `<path d="M-150 112 Q-40 96 60 108 Q120 112 150 120 L150 150 L-150 150Z" fill="#3E6A2E"/>${flowers}` +
    `<path d="M-78 150 Q-96 40 -62 -40 Q-40 -110 -4 -112 Q30 -96 24 -40 Q12 40 30 150Z" fill="${g}" stroke="#7A5210" stroke-width="3"/>${rects}` +
    `<path d="M4 150 Q-6 70 10 0 Q22 -40 54 -30 Q74 -10 70 50 Q64 110 78 150Z" fill="${g}" stroke="#7A5210" stroke-width="3"/>${rounds}` +
    `<circle cx="-18" cy="-112" r="22" fill="#1B120C"/><path d="M-36 -126 Q-18 -146 2 -128" stroke="#3E6A2E" stroke-width="6" fill="none"/>` +
    `<circle cx="40" cy="-58" r="20" fill="#F2D2B6" stroke="#7A5210" stroke-width="2"/><path d="M24 -70 Q40 -86 58 -68 Q62 -48 56 -40" fill="#C86A2A"/><circle cx="34" cy="-74" r="3" fill="#F0C75A"/><circle cx="50" cy="-78" r="3" fill="#F0C75A"/>` +
    `<path d="M28 -40 Q10 -50 -2 -78" stroke="#F2D2B6" stroke-width="9" fill="none" stroke-linecap="round"/>`;
  const sketch = `<rect x="-150" y="-150" width="300" height="300" fill="#E8E2D2"/><g stroke="#8A8478" stroke-width="3" fill="none"><path d="M-78 150 Q-96 40 -62 -40 Q-40 -110 -4 -112 Q30 -96 24 -40 Q12 40 30 150"/><path d="M4 150 Q-6 70 10 0 Q22 -40 54 -30 Q74 -10 70 50 Q64 110 78 150"/><circle cx="-18" cy="-112" r="22"/><circle cx="40" cy="-58" r="20"/></g>` +
    Array.from({ length: 14 }, (_, k) => `<path d="M${-150 + k * 22} 150 L${-150 + k * 22 + 40} 110" stroke="#B8B2A4" stroke-width="2"/>`).join("");
  const unf = opts.unfinished ? `<g class="kpunf"><path d="M40 150 L150 40 L150 150Z" fill="#D8D2C2"/>` + Array.from({ length: 8 }, (_, k) => `<path d="M${54 + k * 14} 150 L150 ${54 + k * 14}" stroke="#A8A294" stroke-width="2"/>`).join("") + `<path d="M40 150 L150 40" stroke="#8A8478" stroke-width="3" stroke-dasharray="8 6"/></g>` : "";
  return `<defs><linearGradient id="kpg${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><clipPath id="kpc${id}"><rect x="-150" y="-150" width="300" height="300"/></clipPath><linearGradient id="kpsh${id}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity=".75"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>` +
    `<rect x="-172" y="-172" width="344" height="344" rx="6" fill="#B07D22" stroke="#5E3F0A" stroke-width="5"/><rect x="-162" y="-162" width="324" height="324" fill="#F0C75A" stroke="#8A5E12" stroke-width="3"/>` +
    `<g clip-path="url(#kpc${id})">${opts.bare ? sketch : art + unf}<rect class="kpshine" x="-260" y="-160" width="90" height="320" fill="url(#kpsh${id})" transform="rotate(18)" opacity="0"/></g>`;
}
// a generic toilet in front three-quarter view, feet centre at 0,0, about 314 tall and 236 wide (toilet scene type and goldtoilet prop, 120.json). gold: fill is a gradient id; otherwise white porcelain. Original drawing, not the artwork's design details
function tlToiletSvg(gid, gold) {
  const F = gold ? `url(#${gid})` : "#F4F6F8", E = gold ? "#7A5514" : "#7A8692", D = gold ? "#6A4410" : "#AEBBC6";
  return `<ellipse cx="0" cy="4" rx="${gold ? 120 : 100}" ry="16" fill="#000000" opacity=".3"/>` +
    `<rect x="-78" y="-300" width="156" height="120" rx="16" fill="${F}" stroke="${E}" stroke-width="6"/><rect x="-90" y="-316" width="180" height="26" rx="11" fill="${F}" stroke="${E}" stroke-width="6"/>` +
    `<path d="M48 -276 L74 -276" stroke="${E}" stroke-width="9" stroke-linecap="round"/><rect x="-32" y="-186" width="64" height="34" fill="${F}" stroke="${E}" stroke-width="6"/>` +
    `<path d="M-114 -150 Q-112 -62 -46 -38 L-58 0 L58 0 L46 -38 Q112 -62 114 -150Z" fill="${F}" stroke="${E}" stroke-width="6" stroke-linejoin="round"/>` +
    `<ellipse cx="0" cy="-152" rx="120" ry="36" fill="${F}" stroke="${E}" stroke-width="6"/><ellipse class="tlbowl" cx="0" cy="-150" rx="80" ry="21" fill="${D}"/>` +
    `<path d="M-92 -134 Q-90 -78 -54 -54" stroke="#FFFFFF" stroke-width="11" fill="none" stroke-linecap="round" opacity="${gold ? .45 : .7}"/><rect x="-62" y="-290" width="18" height="96" rx="9" fill="#FFFFFF" opacity="${gold ? .38 : .6}"/>`;
}
/* Italian maker's identification mark (132.json; Legislative Decree 251/1999 Art. 8; Ferrara chamber: star in a flattened hexagon, then a number and the province letters). Generic: 00 CE is the Caserta chamber's own example, never a real firm. Centred on 0,0, about 520 x 200. o: { fill, edge, ink, num, prov, star (false hides), hex (false hides) } */
function itStarPath(cx, cy, R, r) { let d = ""; for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, q = k % 2 ? r : R; d += (k ? "L" : "M") + (cx + q * Math.cos(a)).toFixed(1) + " " + (cy + q * Math.sin(a)).toFixed(1) + " "; } return d + "Z"; }
const IT_HEX = "M-250 0 L-192 -96 L192 -96 L250 0 L192 96 L-192 96 Z";
function itMarkSvg(o) {
  o = o || {}; const ink = o.ink || "#5A3A0A";
  return (o.fill ? '<path d="' + IT_HEX + '" fill="' + o.fill + '" stroke="' + (o.edge || "#7A5512") + '" stroke-width="8" stroke-linejoin="round"/>' : '') +
    (o.hex === false ? '' : '<path d="M-226 0 L-178 -78 L178 -78 L226 0 L178 78 L-178 78 Z" fill="none" stroke="' + ink + '" stroke-width="11" stroke-linejoin="round"/>') +
    (o.star === false ? '' : '<path d="' + itStarPath(-122, 4, 54, 22) + '" fill="' + ink + '"/>') +
    (o.num ? '<text x="8" y="32" text-anchor="middle" font-family="Inter" font-weight="900" font-size="86" fill="' + ink + '">' + o.num + '</text>' : '') +
    (o.prov ? '<text x="146" y="32" text-anchor="middle" font-family="Inter" font-weight="900" font-size="86" fill="' + ink + '">' + o.prov + '</text>' : '');
}
/* ---------- domus helpers (137.json, Nero's Golden House): a generic Roman palace, a faceless figure and a painted underground room. Shared by the domushole hook prop and the domus scene type in template.html ---------- */
function dmPalaceSvg(n, w) { // golden palace centred on x 0, sitting on y 0, about w wide (default 360)
  const k = (w || 360) / 360;
  let cols = "";
  for (let i = 0; i < 6; i++) { const x = -135 + i * 54; cols += `<rect x="${x - 11}" y="-150" width="22" height="118" fill="url(#dmg${n})" stroke="#7A5512" stroke-width="3"/><rect x="${x - 15}" y="-158" width="30" height="10" fill="#FFE9A8" stroke="#7A5512" stroke-width="2"/>`; }
  return `<g transform="scale(${k})"><defs><linearGradient id="dmg${n}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient></defs>` +
    `<rect x="-176" y="-16" width="352" height="16" fill="#C99A3A" stroke="#7A5512" stroke-width="3"/><rect x="-164" y="-32" width="328" height="16" fill="#E2B550" stroke="#7A5512" stroke-width="3"/>` +
    `<rect x="-150" y="-160" width="300" height="128" fill="#8A5E12" opacity=".55"/>` + cols +
    `<path d="M-168 -160 L0 -228 L168 -160 Z" fill="url(#dmg${n})" stroke="#7A5512" stroke-width="4"/><path d="M-120 -170 L0 -214 L120 -170 Z" fill="none" stroke="#FFF0B8" stroke-width="4" opacity=".6"/>` +
    `<path d="M-60 -228 A60 46 0 0 1 60 -228 Z" fill="url(#dmg${n})" stroke="#7A5512" stroke-width="4"/><circle cx="0" cy="-280" r="7" fill="#FFF0B8" stroke="#7A5512" stroke-width="2"/></g>`;
}
function dmFigureSvg(fill, stroke) { // a faceless little figure, feet on 0,0, about 120 tall
  const f = fill || "#E9E2D0", s = stroke || "#3A2A1A";
  return `<circle cx="0" cy="-100" r="18" fill="${f}" stroke="${s}" stroke-width="4"/><path d="M-22 -78 Q0 -86 22 -78 L26 -30 L-26 -30 Z" fill="${f}" stroke="${s}" stroke-width="4" stroke-linejoin="round"/>` +
    `<path d="M-12 -30 L-14 0 M12 -30 L14 0" stroke="${s}" stroke-width="9" stroke-linecap="round"/><path d="M-22 -72 L-34 -40 M22 -72 L34 -40" stroke="${s}" stroke-width="8" stroke-linecap="round"/>`;
}
function dmRoomSvg(n, w, h) { // a painted vaulted room, top-left at 0,0, w by h: red and ochre panels, white vine scrolls, gold trim
  const pw = (w - 40) / 3, py = h * .42, ph = h * .5;
  let panels = "";
  for (let i = 0; i < 3; i++) {
    const x = 20 + i * pw + 8, cx = x + (pw - 16) / 2;
    panels += `<rect x="${x}" y="${py}" width="${pw - 16}" height="${ph}" fill="${i === 1 ? "#B5482F" : "#C9893A"}" stroke="#F0C75A" stroke-width="5"/>` +
      `<path d="M${cx} ${py + ph - 14} C${cx - 30} ${py + ph * .7} ${cx + 30} ${py + ph * .5} ${cx} ${py + ph * .3} C${cx - 24} ${py + ph * .2} ${cx - 10} ${py + 14} ${cx + 12} ${py + 20}" stroke="#FFF6E0" stroke-width="4" fill="none" stroke-linecap="round"/>` +
      `<circle cx="${cx - 18}" cy="${py + ph * .62}" r="7" fill="none" stroke="#FFF6E0" stroke-width="3"/><circle cx="${cx + 18}" cy="${py + ph * .42}" r="7" fill="none" stroke="#FFF6E0" stroke-width="3"/>`;
  }
  return `<path d="M0 ${h} L0 ${h * .32} Q${w / 2} ${-h * .18} ${w} ${h * .32} L${w} ${h} Z" fill="#E9D9B8" stroke="#F0C75A" stroke-width="8"/>` +
    `<path d="M14 ${h * .34} Q${w / 2} ${-h * .1} ${w - 14} ${h * .34}" fill="none" stroke="#C9893A" stroke-width="10" opacity=".7"/>` +
    `<path d="M20 ${py - 10} L${w - 20} ${py - 10}" stroke="#F0C75A" stroke-width="8"/>` + panels +
    `<rect x="0" y="${h - 14}" width="${w}" height="14" fill="#8A6A40"/>`;
}
/* tola (154.json): shared drawings. tlBar: a gold bar centred at (0 0), w wide, with a stamped label. tlCoin: a generic silver coin (no real design), r radius, two short lines of text. tlSeed: a small red seed with a black cap (generic ratti-style seed). */
/* baht (172.json): shared drawings. bhChain: a generic gold chain of oval links hanging in a U from (-span/2 0) to (span/2 0), sagging by sag, with a small clasp at the bottom; G is the gold fill; k scales the links. bhWeight: a generic brass weight block with a knob and a stamped label. */
function bhChain(span, sag, G, k) { k = k || 1; const n = Math.max(10, Math.round(span / (16 * k))); let out = "";
  for (let j = 0; j <= n; j++) { const t = j / n, x = -span / 2 + span * t, y = 4 * t * (1 - t) * sag, a = Math.atan2(4 * sag * (1 - 2 * t), span) * 180 / Math.PI, ry = (j % 2 ? 4.5 : 7) * k;
    out += '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + a.toFixed(1) + ')"><ellipse rx="' + (11 * k).toFixed(1) + '" ry="' + ry.toFixed(1) + '" fill="none" stroke="#7A5210" stroke-width="' + (6.5 * k).toFixed(1) + '"/><ellipse rx="' + (11 * k).toFixed(1) + '" ry="' + ry.toFixed(1) + '" fill="none" stroke="' + G + '" stroke-width="' + (3.8 * k).toFixed(1) + '"/></g>'; }
  out += '<g transform="translate(0 ' + sag.toFixed(1) + ')"><rect x="' + (-10 * k) + '" y="' + (-7 * k) + '" width="' + (20 * k) + '" height="' + (14 * k) + '" rx="' + (4 * k) + '" fill="' + G + '" stroke="#7A5210" stroke-width="' + (3 * k) + '"/></g>';
  return out; }
function bhWeight(w, txt) { const h = w * .62; return '<path d="M' + (-w / 2) + ' ' + (h / 2) + ' L' + (w / 2) + ' ' + (h / 2) + ' L' + (w * .36) + ' ' + (-h / 2) + ' L' + (-w * .36) + ' ' + (-h / 2) + ' Z" fill="#9A7A4A" stroke="#4A3210" stroke-width="' + Math.max(3, w * .03).toFixed(1) + '" stroke-linejoin="round"/><rect x="' + (-w * .12) + '" y="' + (-h / 2 - w * .16) + '" width="' + (w * .24) + '" height="' + (w * .16) + '" rx="' + (w * .06) + '" fill="#9A7A4A" stroke="#4A3210" stroke-width="' + Math.max(3, w * .03).toFixed(1) + '"/><path d="M' + (-w * .3) + ' ' + (-h * .3) + ' L' + (w * .1) + ' ' + (-h * .3) + '" stroke="#D8BE8A" stroke-width="' + (w * .03).toFixed(1) + '" stroke-linecap="round"/>' + (txt ? '<text x="0" y="' + (h * .22).toFixed(1) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + (w * .2).toFixed(1) + '" fill="#2A1C0A">' + propEsc(txt) + '</text>' : ''); }
function bhCoil(rx, ry, G, k) { k = k || 1; const n = Math.max(14, Math.round(2 * Math.PI * Math.sqrt((rx * rx + ry * ry) / 2) / (15 * k))); let back = "", front = "";
  for (let j = 0; j < n; j++) { const t = j / n * 2 * Math.PI, x = rx * Math.cos(t), y = ry * Math.sin(t), a = Math.atan2(ry * Math.cos(t), -rx * Math.sin(t)) * 180 / Math.PI, r2 = (j % 2 ? 4.5 : 7) * k;
    const e = '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + a.toFixed(1) + ')"><ellipse rx="' + (11 * k).toFixed(1) + '" ry="' + r2.toFixed(1) + '" fill="none" stroke="#7A5210" stroke-width="' + (6.5 * k).toFixed(1) + '"/><ellipse rx="' + (11 * k).toFixed(1) + '" ry="' + r2.toFixed(1) + '" fill="none" stroke="' + G + '" stroke-width="' + (3.8 * k).toFixed(1) + '"/></g>';
    if (y < 0) back += e; else front += e; }
  return back + front + '<g transform="translate(' + (rx * .9).toFixed(1) + ' ' + (ry * .4).toFixed(1) + ')"><rect x="' + (-10 * k) + '" y="' + (-7 * k) + '" width="' + (20 * k) + '" height="' + (14 * k) + '" rx="' + (4 * k) + '" fill="' + G + '" stroke="#7A5210" stroke-width="' + (3 * k) + '"/></g>'; }
function tlBar(w, txt, G) { const h = w * .42, i = w * .13; return '<path d="M' + (-w / 2) + ' ' + (h / 2) + ' L' + (w / 2) + ' ' + (h / 2) + ' L' + (w / 2 - i) + ' ' + (-h / 2) + ' L' + (-w / 2 + i) + ' ' + (-h / 2) + ' Z" fill="' + G + '" stroke="#5E3F0A" stroke-width="' + Math.max(3, w * .03).toFixed(1) + '" stroke-linejoin="round"/><path d="M' + (-w / 2 + i + 6) + ' ' + (-h / 2 + w * .05) + ' L' + (w / 2 - i - 6) + ' ' + (-h / 2 + w * .05) + '" stroke="#FFFFFF" stroke-width="' + Math.max(2, w * .025).toFixed(1) + '" opacity=".6" stroke-linecap="round"/>' + (txt ? '<text x="0" y="' + (h * .3).toFixed(1) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + (w * .16).toFixed(1) + '" fill="#6A4A0E">' + propEsc(txt) + '</text>' : ''); }
function tlCoin(r, S, top, bot) { return '<circle r="' + r + '" fill="#5E6672"/><circle cx="' + (-r * .05) + '" cy="' + (-r * .05) + '" r="' + (r * .95) + '" fill="' + S + '"/><circle r="' + (r * .74) + '" fill="none" stroke="#7E8896" stroke-width="' + (r * .05) + '"/>' + (top ? '<text x="0" y="' + (bot ? -r * .02 : r * .12) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + (r * .34) + '" fill="#3A404A">' + propEsc(top) + '</text>' : '') + (bot ? '<text x="0" y="' + (r * .36) + '" text-anchor="middle" font-family="Inter" font-weight="800" font-size="' + (r * .19) + '" fill="#3A404A">' + propEsc(bot) + '</text>' : '') + '<path d="M' + (-r * .62) + ' ' + (-r * .52) + ' A' + (r * .82) + ' ' + (r * .82) + ' 0 0 1 ' + (r * .1) + ' ' + (-r * .82) + '" stroke="#FFFFFF" stroke-width="' + (r * .08) + '" fill="none" stroke-linecap="round" opacity=".7"/>'; }
function tlSeed(x, y, a, k) { return '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + a.toFixed(0) + ') scale(' + k + ')"><ellipse rx="7" ry="5.4" fill="#D2232A" stroke="#5A0E10" stroke-width="1.4"/><path d="M3.5 -4.6 A7 5.4 0 0 1 3.5 4.6 Q1.5 0 3.5 -4.6 Z" fill="#141010"/><circle cx="-2.5" cy="-1.8" r="1.4" fill="#FFFFFF" opacity=".6"/></g>'; }
function tlSeedPile(n, half, k) { // n seeds in a mound on a pan whose rim is y = 0, from x = -half to half; returns [x, y, angle] list
  const out = []; let row = 0; const step = 11 * k;
  while (out.length < n) { const m = Math.max(3, Math.floor((2 * half) / step) - row); for (let j = 0; j < m && out.length < n; j++) { const x = (j - (m - 1) / 2) * step, y = -5 * k - row * 8 * k; out.push([x, y, (j * 47 + row * 31) % 180]); } row++; }
  return out;
}
/* swissdog (147.json): Swiss official hallmark drawings. Generic cartoon marks only, not copies of the real punches. Each centred at (0 0), about 200 across, single ink colour. */
function sdDogSvg(ink, letter, light) { // St Bernard dog's head in profile facing left; a small generic letter (the assay office's symbol) on the cheek
  ink = ink || "#5A3A0A"; light = light || "#F0C75A";
  return `<g transform="translate(16 10)"><path d="M70 -62 Q30 -96 -26 -82 Q-50 -76 -58 -52 L-92 -46 Q-114 -42 -114 -20 Q-114 0 -96 6 Q-84 30 -54 32 Q-30 58 8 66 L84 74 Q100 4 70 -62 Z" fill="${ink}"/>` +
    `<path d="M4 -66 Q52 -70 56 -22 Q58 22 30 40 Q8 18 2 -20 Z" fill="${light}" opacity=".35"/><path d="M4 -66 Q52 -70 56 -22 Q58 22 30 40 Q8 18 2 -20 Z" fill="none" stroke="${light}" stroke-width="5" opacity=".9"/>` +
    `<path d="M-66 -62 Q-48 -70 -34 -62" stroke="${light}" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="-46" cy="-46" r="8" fill="${light}"/>` +
    `<ellipse cx="-108" cy="-26" rx="12" ry="9" fill="${light}"/><path d="M-110 -6 Q-86 10 -58 4" stroke="${light}" stroke-width="5" fill="none" stroke-linecap="round"/>` +
    `<path d="M-60 -48 Q-70 -20 -58 4" stroke="${light}" stroke-width="4" fill="none" opacity=".7"/>` +
    (letter ? `<text class="sdlet" x="-24" y="38" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="${light}">${letter}</text>` : "") + `</g>`;
}
function sdSquirrelSvg(ink) {
  ink = ink || "#5A3A0A";
  return `<path d="M30 70 Q110 60 104 -10 Q100 -80 40 -86 Q0 -88 10 -50 Q60 -60 62 -10 Q64 30 26 40 Z" fill="${ink}"/>` +
    `<ellipse cx="-10" cy="30" rx="44" ry="48" fill="${ink}"/><circle cx="-40" cy="-30" r="30" fill="${ink}"/><path d="M-52 -56 L-46 -82 L-32 -58 Z" fill="${ink}"/>` +
    `<path d="M-70 -24 L-82 -18 L-68 -12 Z" fill="${ink}"/><path d="M-40 70 L20 74 L22 82 L-44 80 Z" fill="${ink}"/><path d="M-40 20 Q-64 20 -66 2" stroke="${ink}" stroke-width="12" fill="none" stroke-linecap="round"/>`;
}
function sdBearSvg(ink) { // rampant bear, standing up, facing left
  ink = ink || "#5A3A0A";
  return `<ellipse cx="6" cy="10" rx="46" ry="62" fill="${ink}" transform="rotate(-12 6 10)"/><circle cx="-22" cy="-56" r="30" fill="${ink}"/><circle cx="-6" cy="-84" r="11" fill="${ink}"/>` +
    `<path d="M-46 -60 L-74 -48 L-48 -38 Z" fill="${ink}"/><path d="M-20 -20 Q-60 -40 -78 -76" stroke="${ink}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M-6 10 Q-50 6 -72 -18" stroke="${ink}" stroke-width="20" fill="none" stroke-linecap="round"/>` +
    `<path d="M-6 56 L-24 92 M28 56 L30 94" stroke="${ink}" stroke-width="24" stroke-linecap="round"/><path d="M48 40 Q62 44 64 30" stroke="${ink}" stroke-width="12" fill="none" stroke-linecap="round"/>`;
}
function sdGrouseSvg(ink) { // a plump game bird facing left with a fanned tail
  ink = ink || "#5A3A0A";
  return `<path d="M40 0 L104 -60 L112 -30 L114 4 L104 36 L44 30 Z" fill="${ink}"/><ellipse cx="0" cy="14" rx="66" ry="46" fill="${ink}"/><circle cx="-56" cy="-34" r="26" fill="${ink}"/>` +
    `<path d="M-46 -20 Q-34 0 -38 20" stroke="${ink}" stroke-width="22" fill="none"/><path d="M-80 -38 L-102 -30 L-80 -24 Z" fill="${ink}"/>` +
    `<path d="M-16 56 L-22 90 L-34 92 M16 56 L14 90 L2 92" stroke="${ink}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
}
function sdChamoisSvg(ink, light) { // chamois head facing left with two hooked horns
  ink = ink || "#5A3A0A"; light = light || "#F0C75A";
  return `<path d="M-14 -60 Q-16 -104 12 -104 Q34 -102 28 -78" stroke="${ink}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M6 -56 Q8 -96 34 -94 Q54 -90 46 -68" stroke="${ink}" stroke-width="14" fill="none" stroke-linecap="round"/>` +
    `<path d="M40 -50 Q30 -70 -10 -64 Q-40 -60 -60 -30 L-100 20 Q-108 36 -92 42 L-60 40 Q-30 46 -6 56 L50 96 Q78 20 40 -50 Z" fill="${ink}"/>` +
    `<path d="M30 -48 L74 -64 L50 -30 Z" fill="${ink}"/><circle cx="-36" cy="-26" r="7" fill="${light}"/><path d="M-50 -34 Q-70 0 -92 30" stroke="${light}" stroke-width="5" fill="none" opacity=".7"/>`;
}
function sdStampSvg(inner, w, ink, plate) { // an engraved mark: a rounded shield outline around a drawing
  w = w || 220; ink = ink || "#5A3A0A"; const h = w * 1.05, k = w / 260;
  return `<path d="M${-w / 2} ${-h / 2 + 30} Q${-w / 2} ${-h / 2} ${-w / 2 + 30} ${-h / 2} L${w / 2 - 30} ${-h / 2} Q${w / 2} ${-h / 2} ${w / 2} ${-h / 2 + 30} L${w / 2} ${h / 6} Q${w / 2} ${h / 2} 0 ${h / 2} Q${-w / 2} ${h / 2} ${-w / 2} ${h / 6} Z" fill="${plate || "none"}" stroke="${ink}" stroke-width="${Math.max(5, 10 * k)}"/>` +
    `<g transform="scale(${(k * .86).toFixed(3)})">${inner}</g>`;
}
function sdStrap(G) { return `<path d="M-62 -110 L-56 -230 L56 -230 L62 -110 Z M-62 110 L-56 230 L56 230 L62 110 Z" fill="#6B4424" stroke="#2E1C0E" stroke-width="6" stroke-linejoin="round"/><path d="M-50 -200 L50 -200 M-50 200 L50 200 M-50 170 L50 170" stroke="#4A2E16" stroke-width="4"/>`; }
function sdWatchFront(G) { // a plain gold wristwatch, no brand: round case, white dial, simple hands, crown on the right
  let ticks = ""; for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6, r1 = k % 3 ? 82 : 74; ticks += `<path d="M${(r1 * Math.sin(a)).toFixed(1)} ${(-r1 * Math.cos(a)).toFixed(1)} L${(90 * Math.sin(a)).toFixed(1)} ${(-90 * Math.cos(a)).toFixed(1)}" stroke="#2A2118" stroke-width="${k % 3 ? 4 : 8}" stroke-linecap="round"/>`; }
  return sdStrap(G) + `<rect x="118" y="-16" width="26" height="32" rx="6" fill="${G}" stroke="#5E3F0A" stroke-width="5"/><circle r="124" fill="${G}" stroke="#5E3F0A" stroke-width="8"/><circle r="104" fill="#FFFDF6" stroke="#8A5E12" stroke-width="6"/>` + ticks +
    `<path class="sdhh" d="M0 0 L0 -48" transform="rotate(-60)" stroke="#2A2118" stroke-width="10" stroke-linecap="round"/><path class="sdmh" d="M0 0 L0 -76" transform="rotate(60)" stroke="#2A2118" stroke-width="6" stroke-linecap="round"/><circle r="9" fill="#B07D22" stroke="#2A2118" stroke-width="3"/><path d="M-96 -50 A110 110 0 0 1 -40 -100" stroke="#FFFFFF" stroke-width="8" fill="none" stroke-linecap="round" opacity=".55"/>`;
}
function sdWatchBack(G, ink) { // the plain gold case back with engraved rings and a tiny dog's head hallmark in the middle
  return sdStrap(G) + `<rect x="-144" y="-16" width="26" height="32" rx="6" fill="${G}" stroke="#5E3F0A" stroke-width="5"/><circle r="124" fill="${G}" stroke="#5E3F0A" stroke-width="8"/><circle r="100" fill="none" stroke="#8A5E12" stroke-width="4"/><circle r="92" fill="none" stroke="#FFF0B8" stroke-width="3" opacity=".7"/>` +
    `<g class="sdmini">${sdStampSvg(sdDogSvg(ink || "#5A3A0A", "", "#F0C75A"), 54, ink || "#5A3A0A")}</g><path d="M-96 -50 A110 110 0 0 1 -40 -100" stroke="#FFFFFF" stroke-width="8" fill="none" stroke-linecap="round" opacity=".55"/>`;
}
function sdRing(G) { return `<ellipse rx="110" ry="48" fill="none" stroke="#5E3F0A" stroke-width="38"/><ellipse rx="110" ry="48" fill="none" stroke="${G}" stroke-width="28"/><path d="M-96 -20 Q-44 -46 32 -44" stroke="#FFFFFF" stroke-width="7" fill="none" stroke-linecap="round" opacity=".6"/>`; }
function sdLens(r, inner, clipId) { // a magnifier: dark glass, clipped content, silver rim and wooden handle down-right
  return `<circle r="${r}" fill="#2A2116"/><g clip-path="url(#${clipId})">${inner}</g><circle r="${r}" fill="none" stroke="#1B120C" stroke-width="${r * .16}"/><circle r="${r}" fill="none" stroke="#DDE3EA" stroke-width="${r * .065}"/>` +
    `<path d="M${-r * .66} ${-r * .44} A${r * .8} ${r * .8} 0 0 1 ${-r * .12} ${-r * .82}" fill="none" stroke="#FFFFFF" stroke-width="${r * .07}" stroke-linecap="round" opacity=".7"/>` +
    `<path d="M${r * .72} ${r * .72} L${r * 1.28} ${r * 1.28}" stroke="#1B120C" stroke-width="${r * .3}" stroke-linecap="round"/><path d="M${r * .72} ${r * .72} L${r * 1.28} ${r * 1.28}" stroke="#6E4A22" stroke-width="${r * .19}" stroke-linecap="round"/>`;
}
function sdFlag(s) { s = s || 60; return `<rect x="${-s / 2}" y="${-s / 2}" width="${s}" height="${s}" rx="${s * .08}" fill="#D52B1E"/><path d="M${-s * .1} ${-s * .31} h${s * .2} v${s * .21} h${s * .21} v${s * .2} h${-s * .21} v${s * .21} h${-s * .2} v${-s * .21} h${-s * .21} v${-s * .2} h${s * .21} Z" fill="#FFFFFF"/>`; }
function sdGlobe(s) { s = s || 60; const r = s / 2; return `<circle r="${r}" fill="#3E8FE0" stroke="#FFFFFF" stroke-width="${s * .06}"/><ellipse rx="${r * .45}" ry="${r}" fill="none" stroke="#FFFFFF" stroke-width="${s * .05}"/><path d="M${-r} 0 L${r} 0 M${-r * .86} ${-r * .5} L${r * .86} ${-r * .5} M${-r * .86} ${r * .5} L${r * .86} ${r * .5}" stroke="#FFFFFF" stroke-width="${s * .05}"/>`; }
// ---------- ukoffice helpers (163.json): a British hallmark's three compulsory marks and the four assay office symbols set by the Hallmarking Act 1973, Sch. 2 Pt I (leopard's head London, anchor Birmingham, rose Sheffield, castle Edinburgh). Generic cartoon marks, not copies of the real punches; sponsor initials are a generic AB.
function uoAnchor(ink) { ink = ink || "#5A3A0A";
  return `<circle cx="0" cy="-74" r="18" fill="none" stroke="${ink}" stroke-width="12"/><path d="M0 -56 L0 76" stroke="${ink}" stroke-width="16" stroke-linecap="round"/><path d="M-44 -30 L44 -30" stroke="${ink}" stroke-width="14" stroke-linecap="round"/>` +
    `<path d="M-74 22 Q-66 82 0 84 Q66 82 74 22" fill="none" stroke="${ink}" stroke-width="14" stroke-linecap="round"/><path d="M-90 34 L-74 8 L-56 34 Z M90 34 L74 8 L56 34 Z" fill="${ink}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/>`; }
function uoLeopard(ink, light) { ink = ink || "#5A3A0A"; light = light || "#F0C75A";
  return `<path d="M-60 -52 L-74 -92 L-34 -70 Z M60 -52 L74 -92 L34 -70 Z" fill="${ink}" stroke="${ink}" stroke-width="6" stroke-linejoin="round"/><path d="M0 -76 Q66 -76 74 -10 Q76 54 30 76 L0 86 L-30 76 Q-76 54 -74 -10 Q-66 -76 0 -76 Z" fill="${ink}"/>` +
    `<ellipse cx="-28" cy="-14" rx="13" ry="9" fill="${light}"/><ellipse cx="28" cy="-14" rx="13" ry="9" fill="${light}"/><path d="M-12 22 L12 22 L0 36 Z" fill="${light}"/><path d="M0 36 Q-14 52 -28 46 M0 36 Q14 52 28 46" stroke="${light}" stroke-width="5" fill="none" stroke-linecap="round"/>` +
    `<path d="M-40 30 L-80 22 M-40 38 L-78 44 M40 30 L80 22 M40 38 L78 44" stroke="${light}" stroke-width="4" stroke-linecap="round" opacity=".8"/>`; }
function uoRose(ink, light) { ink = ink || "#5A3A0A"; light = light || "#F0C75A"; let p = "";
  for (let k = 0; k < 5; k++) { const a = k * 72 - 90; p += `<g transform="rotate(${a + 90})"><circle cx="0" cy="-48" r="38" fill="${ink}"/></g>`; }
  for (let k = 0; k < 5; k++) { const a = k * 72 - 54; p += `<g transform="rotate(${a + 90})"><path d="M0 -64 L-10 -86 L10 -86 Z" fill="${ink}"/></g>`; }
  return p + `<circle r="30" fill="${light}"/><circle r="18" fill="${ink}"/><circle r="8" fill="${light}"/>`; }
function uoCastle(ink, light) { ink = ink || "#5A3A0A"; light = light || "#F0C75A";
  const tower = (x, w, top) => `<rect x="${x - w / 2}" y="${top}" width="${w}" height="${84 - top}" fill="${ink}"/>` + [0, 1, 2].map(k => `<rect x="${x - w / 2 + k * (w / 2.5)}" y="${top - 16}" width="${w / 5}" height="18" fill="${ink}"/>`).join("");
  return tower(-56, 44, -40) + tower(56, 44, -40) + tower(0, 52, -78) + `<rect x="-78" y="-10" width="156" height="94" fill="${ink}"/>` +
    `<path d="M-18 84 L-18 44 Q0 22 18 44 L18 84 Z" fill="${light}"/><rect x="-6" y="-56" width="12" height="22" rx="6" fill="${light}"/><rect x="-62" y="-20" width="10" height="18" rx="5" fill="${light}"/><rect x="52" y="-20" width="10" height="18" rx="5" fill="${light}"/>`; }
function uoShieldMark(w, ink, plate, letters) { // sponsor's mark: initials inside a shield (generic AB)
  return sdStampSvg(`<text x="0" y="34" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-weight="900" font-size="120" fill="${ink || "#5A3A0A"}">${letters || "AB"}</text>`, w, ink, plate); }
function uoFineMark(w, ink, plate, num) { // millesimal fineness mark: the figures in a cut-corner cartouche
  ink = ink || "#5A3A0A"; const h = w * .5, c = h * .3;
  return `<path d="M${-w / 2 + c} ${-h / 2} L${w / 2 - c} ${-h / 2} L${w / 2} ${-h / 2 + c} L${w / 2} ${h / 2 - c} L${w / 2 - c} ${h / 2} L${-w / 2 + c} ${h / 2} L${-w / 2} ${h / 2 - c} L${-w / 2} ${-h / 2 + c} Z" fill="${plate || "none"}" stroke="${ink}" stroke-width="${Math.max(5, w * .035)}"/>` +
    `<text x="0" y="${h * .25}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="${h * .68}" fill="${ink}">${num || "375"}</text>`; }
function uoOfficeMark(kind, w, ink, plate, light) { // an assay office mark: the symbol inside a shield
  const f = { anchor: uoAnchor, leopard: uoLeopard, rose: uoRose, castle: uoCastle }[kind] || uoAnchor;
  return sdStampSvg(`<g transform="translate(0 6) scale(1.08)">${f(ink, light || "#F0C75A")}</g>`, w, ink, plate); }
function uoDateMark(w, ink, plate, letter) { // the optional date letter: a letter inside a shield
  return sdStampSvg(`<text x="0" y="44" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-weight="900" font-style="italic" font-size="150" fill="${ink || "#5A3A0A"}">${letter || "a"}</text>`, w, ink, plate); }
// ---------- mexheist helpers (148.json): Mexico's National Museum of Anthropology theft, Christmas 1985. Generic drawings only: no real likeness of any piece, thieves, guards and police are faceless silhouettes, no names.
function mxGrad(id) { return '<linearGradient id="mxg' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#A8741C"/></linearGradient><linearGradient id="mxj' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7AD8A0"/><stop offset="1" stop-color="#1E7A4A"/></linearGradient>'; }
function mxDisc(id, r) { // generic gold disc pendant with a spiral, centre 0,0
  const R = r || 40;
  return '<circle r="' + R + '" fill="url(#mxg' + id + ')" stroke="#7A5210" stroke-width="' + (R * .09).toFixed(1) + '"/><circle r="' + (R * .66).toFixed(1) + '" fill="none" stroke="#9A6A18" stroke-width="' + (R * .07).toFixed(1) + '"/><path d="M0 0 m-' + (R * .1).toFixed(1) + ' 0 a' + (R * .1).toFixed(1) + ' ' + (R * .1).toFixed(1) + ' 0 1 1 ' + (R * .2).toFixed(1) + ' 0 a' + (R * .25).toFixed(1) + ' ' + (R * .25).toFixed(1) + ' 0 1 1 -' + (R * .45).toFixed(1) + ' 0" fill="none" stroke="#9A6A18" stroke-width="' + (R * .07).toFixed(1) + '"/><circle cx="0" cy="-' + (R * 1.06).toFixed(1) + '" r="' + (R * .14).toFixed(1) + '" fill="none" stroke="#7A5210" stroke-width="' + (R * .07).toFixed(1) + '"/>';
}
function mxFrog(id, k) { // generic little gold frog pendant, centre 0,0, about 80 wide
  return '<g transform="scale(' + (k || 1) + ')"><path d="M-30 18 Q-44 30 -36 36 L-20 28 M30 18 Q44 30 36 36 L20 28" stroke="#9A6A18" stroke-width="8" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="6" rx="30" ry="24" fill="url(#mxg' + id + ')" stroke="#7A5210" stroke-width="4"/><circle cx="-13" cy="-16" r="10" fill="url(#mxg' + id + ')" stroke="#7A5210" stroke-width="4"/><circle cx="13" cy="-16" r="10" fill="url(#mxg' + id + ')" stroke="#7A5210" stroke-width="4"/><circle cx="-13" cy="-16" r="3.5" fill="#5A3A0A"/><circle cx="13" cy="-16" r="3.5" fill="#5A3A0A"/><path d="M-10 10 Q0 16 10 10" stroke="#9A6A18" stroke-width="4" fill="none"/></g>';
}
function mxBell(id, k) { // generic small gold bell, centre 0,0
  return '<g transform="scale(' + (k || 1) + ')"><path d="M-22 18 Q-24 -20 0 -24 Q24 -20 22 18 Z" fill="url(#mxg' + id + ')" stroke="#7A5210" stroke-width="4"/><path d="M-26 18 L26 18" stroke="#7A5210" stroke-width="6" stroke-linecap="round"/><circle cx="0" cy="-30" r="6" fill="none" stroke="#7A5210" stroke-width="4"/><path d="M-8 4 L8 4" stroke="#5A3A0A" stroke-width="5" stroke-linecap="round"/></g>';
}
function mxMask(id, k) { // generic green jade mosaic mask, centre 0,0, about 120 wide and 150 tall
  let t = '';
  for (let y = -66; y < 70; y += 16) for (let x = -56; x < 58; x += 16) t += '<rect x="' + (x + ((y / 16) % 2 ? 4 : 0)) + '" y="' + y + '" width="13" height="13" rx="2" fill="#2E9A62" opacity="' + (.55 + ((x * 7 + y * 3) % 5) * .09).toFixed(2) + '"/>';
  return '<g transform="scale(' + (k || 1) + ')"><defs><clipPath id="mxmc' + id + '"><path d="M0 -74 Q58 -74 58 -10 Q58 52 0 76 Q-58 52 -58 -10 Q-58 -74 0 -74 Z"/></clipPath></defs><path d="M0 -74 Q58 -74 58 -10 Q58 52 0 76 Q-58 52 -58 -10 Q-58 -74 0 -74 Z" fill="url(#mxj' + id + ')" stroke="#0E4A2A" stroke-width="5"/><g clip-path="url(#mxmc' + id + ')">' + t + '</g>' +
    '<path d="M-40 -14 Q-24 -26 -8 -14 Q-24 -6 -40 -14 Z M40 -14 Q24 -26 8 -14 Q24 -6 40 -14 Z" fill="#F4F4EC" stroke="#0E4A2A" stroke-width="3"/><circle cx="-24" cy="-15" r="5" fill="#14202A"/><circle cx="24" cy="-15" r="5" fill="#14202A"/><path d="M-4 -6 L-8 22 L8 22 L4 -6" fill="#228052" stroke="#0E4A2A" stroke-width="3"/><path d="M-20 42 Q0 50 20 42 Q0 36 -20 42 Z" fill="#B8423A" stroke="#0E4A2A" stroke-width="3"/></g>';
}
function mxSet(id, k) { // the stolen treasures together: jade mask centre, gold disc, frog and bell around it, centre bottom 0,0, about 300 wide
  return '<g transform="scale(' + (k || 1) + ')">' + mxGrad(id) + '<g transform="translate(-112 -60)">' + mxDisc(id, 42) + '</g><g transform="translate(0 -88)">' + mxMask(id, .8) + '</g><g transform="translate(110 -48)">' + mxFrog(id, 1.05) + '</g><g transform="translate(-60 -14)">' + mxBell(id, .8) + '</g><g transform="translate(60 -10)">' + mxBell(id, .7) + '</g></g>';
}
function mxDots(k) { // dotted outlines where the treasures were
  return '<g transform="scale(' + (k || 1) + ')"><circle cx="-112" cy="-60" r="42" fill="none" stroke="#F0C75A" stroke-width="6" stroke-dasharray="13 10"/><path d="M0 -150 Q46 -150 46 -100 Q46 -50 0 -28 Q-46 -50 -46 -100 Q-46 -150 0 -150 Z" fill="none" stroke="#7AD8A0" stroke-width="6" stroke-dasharray="13 10"/><circle cx="110" cy="-48" r="34" fill="none" stroke="#F0C75A" stroke-width="6" stroke-dasharray="13 10"/></g>';
}
function mxCaseSvg(w, h) { // glass display case on a dark plinth, bottom centre 0,0
  return '<rect x="' + (-w / 2) + '" y="' + (-h) + '" width="' + w + '" height="' + h + '" rx="10" fill="#9CC4E8" fill-opacity=".12" stroke="#CFE3F4" stroke-width="6"/><path d="M' + (-w / 2 + 26) + ' ' + (-h + 22) + ' L' + (-w / 2 + 80) + ' -22" stroke="#FFFFFF" stroke-width="6" opacity=".22"/><rect x="' + (-w / 2 - 12) + '" y="0" width="' + (w + 24) + '" height="26" rx="5" fill="#3A3026"/>';
}
function mxGuard(col) { // faceless guard silhouette with a peaked cap, feet at 0,0, about 210 tall
  const c = col || "#24324E";
  return swPerson(c) + '<path d="M-30 -196 Q0 -214 30 -196 L32 -186 L-32 -186 Z" fill="' + c + '" stroke="#0E1424" stroke-width="3"/><path d="M-34 -186 L40 -186" stroke="#0E1424" stroke-width="7" stroke-linecap="round"/><circle cx="0" cy="-200" r="4" fill="#F0C75A"/>';
}
function mxTree() { // small Christmas tree with lights, base centre 0,0, about 150 tall
  const lights = [[-24, -40, "#E5534B"], [18, -52, "#FFE27A"], [-10, -76, "#5AA8E8"], [14, -96, "#E5534B"], [-6, -118, "#FFE27A"], [28, -30, "#5AA8E8"]];
  return '<rect x="-10" y="-22" width="20" height="22" fill="#6A4422"/><path d="M0 -150 L44 -84 L26 -84 L56 -22 L-56 -22 L-26 -84 L-44 -84 Z" fill="#2E8A4A" stroke="#14502A" stroke-width="4" stroke-linejoin="round"/>' +
    lights.map((l, k) => '<circle class="mxl" data-k="' + k + '" cx="' + l[0] + '" cy="' + l[1] + '" r="7" fill="' + l[2] + '"/>').join('') + '<path d="M0 -166 L5 -156 L16 -155 L8 -148 L10 -137 L0 -143 L-10 -137 L-8 -148 L-16 -155 L-5 -156 Z" fill="#FFE27A"/>';
}
function mxBag(id, open) { // dark duffel bag, bottom centre 0,0, about 340 wide; open: zip parted, treasures wrapped in toilet paper peek out
  return '<path d="M-170 -20 Q-176 -130 -120 -140 L120 -140 Q176 -130 170 -20 Q170 0 140 0 L-140 0 Q-170 0 -170 -20 Z" fill="#2E4A3A" stroke="#14241C" stroke-width="6"/><path d="M-100 -140 Q-90 -200 0 -204 Q90 -200 100 -140" stroke="#14241C" stroke-width="12" fill="none"/><path d="M-170 -60 L170 -60" stroke="#24382C" stroke-width="5"/>' +
    (open ? '<path d="M-130 -140 Q0 -188 130 -140 Q0 -120 -130 -140 Z" fill="#0E1812"/>' + mxGrad(id) + mxGrad(id + "b") +
      '<g transform="translate(-70 -150)"><circle r="34" fill="url(#mxg' + id + ')" stroke="#7A5210" stroke-width="4"/><path d="M-34 -6 Q0 -30 34 -6 L34 14 Q0 -8 -34 14 Z" fill="#FAFAF4" stroke="#C9CCC4" stroke-width="2"/><path d="M-20 -14 L-20 6 M0 -20 L0 0 M20 -14 L20 6" stroke="#D8DAD2" stroke-width="2" stroke-dasharray="3 3"/></g>' +
      '<g transform="translate(10 -172)"><g transform="scale(.5)">' + mxMask(id + "b") + '</g><path d="M-30 6 Q0 -10 30 6 L30 26 Q0 10 -30 26 Z" fill="#FAFAF4" stroke="#C9CCC4" stroke-width="2"/></g>' +
      '<g transform="translate(86 -146)">' + mxBell(id, .9) + '<path d="M-26 -2 L26 -10 L26 10 L-26 18 Z" fill="#FAFAF4" stroke="#C9CCC4" stroke-width="2"/></g>' +
      '<path d="M-120 -140 Q-150 -170 -128 -196 Q-110 -214 -96 -190" stroke="#FAFAF4" stroke-width="16" fill="none" stroke-linecap="round"/>' : '<path d="M-110 -140 L110 -140" stroke="#C9CED6" stroke-width="5" stroke-dasharray="6 5"/><rect x="96" y="-150" width="14" height="22" rx="3" fill="#C9CED6"/>');
}
function mxRoll() { // toilet paper roll, centre 0,0, about 90 wide
  return '<rect x="-40" y="-36" width="70" height="72" rx="8" fill="#FAFAF4" stroke="#B8BCB4" stroke-width="4"/><ellipse cx="30" cy="0" rx="14" ry="36" fill="#F0F0E8" stroke="#B8BCB4" stroke-width="4"/><ellipse cx="30" cy="0" rx="6" ry="14" fill="#C8B89A"/><path d="M-40 36 Q-46 60 -30 74 L0 66" fill="#FAFAF4" stroke="#B8BCB4" stroke-width="3"/>';
}
function mxCloset() { // plain wooden wardrobe with a bag on top, bottom centre 0,0, about 300 wide, 460 tall
  return '<rect x="-150" y="-420" width="300" height="420" rx="8" fill="#8A5A34" stroke="#4A2E18" stroke-width="6"/><path d="M0 -410 L0 -10" stroke="#4A2E18" stroke-width="5"/><rect x="-136" y="-404" width="126" height="384" rx="5" fill="none" stroke="#6A4224" stroke-width="4"/><rect x="10" y="-404" width="126" height="384" rx="5" fill="none" stroke="#6A4224" stroke-width="4"/><circle cx="-16" cy="-210" r="8" fill="#F0C75A"/><circle cx="16" cy="-210" r="8" fill="#F0C75A"/>';
}
// ---------- tombrob (152.json): generic drawings for the tomb robbers of King Sobekemsaf's pyramid and their papyrus confession (Wikipedia Papyrus Leopold II, Lapham's Quarterly, Polis 2020, World History Encyclopedia). No real likeness: a papyrus sheet with made-up glyph-like marks (not real hieroglyphs or the real text), a wrapped mummy with plain gold pieces, a plain wooden figurine, faceless silhouettes only.
function trGlyphs(w, rows, seed, col) { // rows of made-up marks inside a w-wide box centred on 0, first row at y=0, row gap 46
  let h = "";
  for (let r = 0; r < rows; r++) {
    let x = -w / 2 + 14;
    for (let k = 0; x < w / 2 - 30; k++) {
      const u = Math.abs(Math.sin((r * 31 + k * 7 + seed) * 12.9898) * 43758.5453) % 1, y = r * 46, c = col || "#5A3A1A";
      if (u < .22) h += '<circle cx="' + (x + 10).toFixed(1) + '" cy="' + (y - 8) + '" r="9" fill="none" stroke="' + c + '" stroke-width="4"/>';
      else if (u < .42) h += '<path d="M' + x.toFixed(1) + ' ' + (y - 2) + ' l6 -10 l6 10 l6 -10 l6 10" fill="none" stroke="' + c + '" stroke-width="4" stroke-linejoin="round"/>';
      else if (u < .6) h += '<path d="M' + (x + 10).toFixed(1) + ' ' + (y - 22) + ' l0 22" stroke="' + c + '" stroke-width="5" stroke-linecap="round"/>';
      else if (u < .78) h += '<path d="M' + x.toFixed(1) + ' ' + (y - 2) + ' q10 -24 22 -8 l-6 -10" fill="none" stroke="' + c + '" stroke-width="4" stroke-linecap="round"/>';
      else h += '<rect x="' + x.toFixed(1) + '" y="' + (y - 16) + '" width="20" height="12" rx="3" fill="none" stroke="' + c + '" stroke-width="4"/>';
      x += 30;
    }
  }
  return h;
}
function trSheet(w, h, seed, opts) { // papyrus sheet centred at 0,0 with rolled ends left and right and glyph rows; opts.glow adds class trink to the ink group
  const o = opts || {}, rows = Math.max(1, Math.floor((h - 50) / 46));
  return '<rect x="' + (-w / 2) + '" y="' + (-h / 2) + '" width="' + w + '" height="' + h + '" rx="6" fill="#E9D3A0" stroke="#9A7440" stroke-width="5"/>' +
    Array.from({ length: 6 }, (_, k) => '<path d="M' + (-w / 2 + 10) + ' ' + (-h / 2 + 14 + k * (h - 28) / 5).toFixed(1) + ' L' + (w / 2 - 10) + ' ' + (-h / 2 + 14 + k * (h - 28) / 5).toFixed(1) + '" stroke="#D2B67E" stroke-width="2"/>').join("") +
    '<g class="trink" transform="translate(0 ' + (-h / 2 + 50) + ')">' + trGlyphs(w - 30, rows, seed || 1, o.col) + '</g>' +
    (o.ends === false ? '' : '<rect x="' + (-w / 2 - 16) + '" y="' + (-h / 2 - 8) + '" width="28" height="' + (h + 16) + '" rx="14" fill="#D8BC82" stroke="#9A7440" stroke-width="5"/><rect x="' + (w / 2 - 12) + '" y="' + (-h / 2 - 8) + '" width="28" height="' + (h + 16) + '" rx="14" fill="#D8BC82" stroke="#9A7440" stroke-width="5"/>');
}
function trMummy(id) { // wrapped mummy lying down, head to the left, centre 0,0, about 380 wide. Gold pieces are class trgold (a gold face cover, a gold collar, gold bands)
  return '<defs><linearGradient id="' + id + 'g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient></defs>' +
    '<path d="M-190 0 Q-190 -52 -140 -56 L120 -44 Q190 -36 190 0 Q190 36 120 44 L-140 56 Q-190 52 -190 0 Z" fill="#D9CCAA" stroke="#7A6A4A" stroke-width="6"/>' +
    Array.from({ length: 9 }, (_, k) => '<path d="M' + (-110 + k * 30) + ' -50 L' + (-96 + k * 30) + ' 50" stroke="#B8A880" stroke-width="4"/>').join("") +
    '<g class="trgold"><ellipse cx="-150" cy="0" rx="40" ry="46" fill="url(#' + id + 'g)" stroke="#7A5210" stroke-width="5"/><path d="M-164 -12 L-150 -12 M-140 -12 L-126 -12" stroke="#5A3A0A" stroke-width="5" stroke-linecap="round"/></g>' +
    '<g class="trgold"><path d="M-110 -46 Q-80 0 -110 46 L-90 48 Q-60 0 -90 -48 Z" fill="url(#' + id + 'g)" stroke="#7A5210" stroke-width="4"/></g>' +
    [0, 1, 2].map(k => '<g class="trgold"><rect x="' + (-20 + k * 70) + '" y="-44" width="18" height="88" rx="6" fill="url(#' + id + 'g)" stroke="#7A5210" stroke-width="4"/></g>').join("");
}
function trCoffin() { // open wooden coffin box seen from the side, top centre 0,0, about 440 wide
  return '<path d="M-220 0 L220 0 L200 90 L-200 90 Z" fill="#7A4E26" stroke="#3E2610" stroke-width="7" stroke-linejoin="round"/><path d="M-200 30 L200 30" stroke="#5E3A18" stroke-width="4"/>';
}
function trFigurine() { // plain wooden figurine standing on a base, base centre 0,0, about 110 wide, 300 tall; class trhole is a dark slot in its body
  return '<rect x="-60" y="-26" width="120" height="26" rx="6" fill="#6A4220" stroke="#3E2610" stroke-width="5"/>' +
    '<path d="M-34 -26 Q-44 -150 -36 -210 Q-30 -250 0 -256 Q30 -250 36 -210 Q44 -150 34 -26 Z" fill="#A8743E" stroke="#3E2610" stroke-width="6"/>' +
    '<path d="M0 -256 Q-18 -290 0 -310 Q18 -290 0 -256 Z" fill="#A8743E" stroke="#3E2610" stroke-width="5"/>' +
    '<path d="M-30 -190 Q0 -176 30 -190 M-32 -120 Q0 -108 32 -120 M-30 -60 Q0 -50 30 -60" stroke="#7A4E26" stroke-width="4" fill="none"/>' +
    '<rect class="trhole" x="-14" y="-170" width="28" height="90" rx="6" fill="#2A1808"/>';
}
// ---------- tutrings (155.json): generic drawings for the robbers of Tutankhamun's tomb and the knotted linen scarf of gold rings they left behind (National Geographic 2022: two break-ins soon after Tut was laid to rest, "smaller, portable items", "more than half the royal jewelry"; History.com 2022/2026: "a knotted up linen scarf", "several gold rings inside", "hastily packed into a box when the tomb was resealed", thieves "may have even been caught in the act or scared off by guards"; Popular Archaeology: "a handful of solid gold rings"). No real likeness: plain gold bands, a plain linen bundle, a plain dark wooden box, faceless silhouettes; no real objects from the tomb are drawn.
function ttRing(r, id) { // a plain gold band seen at an angle, centre 0,0, outer radius r
  const G = id ? "url(#" + id + ")" : "#F0C75A";
  return '<ellipse rx="' + r + '" ry="' + (r * .62).toFixed(1) + '" fill="none" stroke="#7A5210" stroke-width="' + (r * .46).toFixed(1) + '"/>' +
    '<ellipse rx="' + r + '" ry="' + (r * .62).toFixed(1) + '" fill="none" stroke="' + G + '" stroke-width="' + (r * .32).toFixed(1) + '"/>' +
    '<path d="M' + (-r * .75).toFixed(1) + ' ' + (-r * .4).toFixed(1) + ' Q0 ' + (-r * .78).toFixed(1) + ' ' + (r * .75).toFixed(1) + ' ' + (-r * .4).toFixed(1) + '" fill="none" stroke="#FFF6D0" stroke-width="' + (r * .1).toFixed(1) + '" stroke-linecap="round" opacity=".85"/>';
}
function ttGrad(id) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>'; }
function ttBundle(id) { // knotted linen bundle, base centre 0,0, about 230 wide, 200 tall; gold rings peek out of the gathered neck (class ttpeek); the knot ears are class ttknot
  return '<path d="M-112 -8 Q-128 -80 -70 -118 Q-30 -132 -22 -140 L22 -140 Q30 -132 70 -118 Q128 -80 112 -8 Q0 14 -112 -8 Z" fill="#EDE3C8" stroke="#8A7A58" stroke-width="7" stroke-linejoin="round"/>' +
    '<path d="M-80 -30 Q-60 -80 -30 -116 M80 -30 Q60 -80 30 -116 M-20 -10 Q-10 -60 -8 -120 M24 -12 Q14 -60 10 -120" stroke="#C9BC98" stroke-width="5" fill="none"/>' +
    '<g class="ttpeek">' + [[-30, -150, 18], [4, -158, 20], [34, -148, 17]].map(p => '<g transform="translate(' + p[0] + ' ' + p[1] + ') rotate(' + (p[0] / 2) + ')">' + ttRing(p[2], id) + '</g>').join("") + '</g>' +
    '<path d="M-30 -136 Q0 -122 30 -136 L26 -150 Q0 -140 -26 -150 Z" fill="#E2D6B4" stroke="#8A7A58" stroke-width="6" stroke-linejoin="round"/>' +
    '<g class="ttknot"><path d="M-6 -150 Q-60 -200 -84 -168 Q-70 -140 -6 -146 Z" fill="#EDE3C8" stroke="#8A7A58" stroke-width="6" stroke-linejoin="round"/><path d="M6 -150 Q60 -200 84 -168 Q70 -140 6 -146 Z" fill="#EDE3C8" stroke="#8A7A58" stroke-width="6" stroke-linejoin="round"/><circle cy="-148" r="16" fill="#E2D6B4" stroke="#8A7A58" stroke-width="6"/></g>';
}
function ttCloth() { // a linen scarf laid flat, centre 0,0, about 360 wide
  return '<path d="M-180 -10 Q-170 -70 -100 -76 L110 -80 Q176 -70 184 -8 Q176 60 104 70 L-100 74 Q-172 64 -180 -10 Z" fill="#EDE3C8" stroke="#8A7A58" stroke-width="7" stroke-linejoin="round"/>' +
    '<path d="M-150 -40 L150 -44 M-156 30 L156 26" stroke="#D6CAA6" stroke-width="4"/><path d="M-180 -10 l-22 -8 M-180 -10 l-24 8 M184 -8 l22 -10 M184 -8 l24 6" stroke="#8A7A58" stroke-width="5" stroke-linecap="round"/>';
}
function ttBox(open) { // plain dark wooden box, base centre 0,0, about 300 wide, 170 tall; the lid is class ttlid (hinged at its back, open = tipped back)
  return '<rect x="-150" y="-150" width="300" height="150" rx="10" fill="#3A2416" stroke="#1A0E06" stroke-width="7"/>' +
    '<rect x="-132" y="-132" width="264" height="114" rx="6" fill="none" stroke="#6A4A2E" stroke-width="5"/><path d="M-150 -10 L150 -10" stroke="#1A0E06" stroke-width="5"/>' +
    '<rect x="-160" y="-10" width="20" height="16" rx="3" fill="#2A1A0C"/><rect x="140" y="-10" width="20" height="16" rx="3" fill="#2A1A0C"/>' +
    '<g class="ttlid"' + (open ? ' transform="translate(0 -150) rotate(-62 -150 0) translate(0 150)"' : '') + '><rect x="-158" y="-180" width="316" height="34" rx="8" fill="#4A3020" stroke="#1A0E06" stroke-width="7"/><rect x="-14" y="-160" width="28" height="22" rx="4" fill="#C9A24B" stroke="#6A4A14" stroke-width="4"/></g>';
}
function ttTorch() { // hand-held oil lamp with a flame (class ttflame), centre of the bowl at 0,0
  return '<path d="M-46 0 Q-40 30 0 32 Q40 30 52 4 L66 -4 L50 -6 Q20 -14 -46 0 Z" fill="#9A6A3A" stroke="#4A2E14" stroke-width="5" stroke-linejoin="round"/>' +
    '<g class="ttflame"><path d="M58 -6 Q46 -40 64 -70 Q82 -40 70 -6 Z" fill="#FFC93C"/><path d="M62 -10 Q56 -32 64 -48 Q74 -30 68 -10 Z" fill="#FFF3B0"/></g>';
}
// ---------- teabowl (158.json): generic drawings for the pure gold tea bowl taken from a Tokyo department store's gold exhibition on 11 April 2024 (The Japan Times 12, 13 and 16 Apr and 15 Nov 2024; Tokyo Weekender; The Star). No real likeness: a plain gold chawan, a clear hexagonal box with no lock, faceless silhouettes, no store names or logos, no names of anyone.
function cwGrad(id) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>'; }
function cwBowl(id, w) { // gold tea bowl (chawan), foot at 0,0, w wide (default 200), about .6w tall
  const W = w || 200, h = W * .56, r = W / 2, f = W * .19, ry = W * .1;
  return '<path d="M' + (-r) + ' ' + (-h) + ' Q' + (-r) + ' ' + (-h * .2) + ' ' + (-W * .27) + ' ' + (-h * .13) + ' L' + (-f) + ' ' + (-h * .13) + ' L' + (-f) + ' 0 L' + f + ' 0 L' + f + ' ' + (-h * .13) + ' L' + (W * .27) + ' ' + (-h * .13) + ' Q' + r + ' ' + (-h * .2) + ' ' + r + ' ' + (-h) + ' Z" fill="url(#' + id + ')" stroke="#7A5210" stroke-width="' + (W * .025).toFixed(1) + '" stroke-linejoin="round"/>' +
    '<rect x="' + (-f) + '" y="' + (-h * .13) + '" width="' + (2 * f) + '" height="' + (h * .13) + '" fill="#B07D22" stroke="#7A5210" stroke-width="' + (W * .02).toFixed(1) + '"/>' +
    '<ellipse cx="0" cy="' + (-h) + '" rx="' + r + '" ry="' + ry + '" fill="#E0B24A" stroke="#7A5210" stroke-width="' + (W * .025).toFixed(1) + '"/><ellipse cx="0" cy="' + (-h + ry * .15) + '" rx="' + (r * .86) + '" ry="' + (ry * .7) + '" fill="#A8741C"/>' +
    '<path class="cwShine" d="M' + (-r * .7) + ' ' + (-h * .78) + ' Q' + (-r * .66) + ' ' + (-h * .38) + ' ' + (-r * .42) + ' ' + (-h * .24) + '" stroke="#FFFBE6" stroke-width="' + (W * .05).toFixed(1) + '" stroke-linecap="round" fill="none" opacity=".75"/>';
}
function cwBowlDots(w) { // dashed outline where the bowl was, foot at 0,0
  const W = w || 200, h = W * .56, r = W / 2, f = W * .19;
  return '<path d="M' + (-r) + ' ' + (-h) + ' Q' + (-r) + ' ' + (-h * .2) + ' ' + (-W * .27) + ' ' + (-h * .13) + ' L' + (-f) + ' 0 L' + f + ' 0 L' + (W * .27) + ' ' + (-h * .13) + ' Q' + r + ' ' + (-h * .2) + ' ' + r + ' ' + (-h) + '" fill="none" stroke="#F0C75A" stroke-width="' + (W * .03).toFixed(1) + '" stroke-dasharray="' + (W * .065).toFixed(1) + ' ' + (W * .05).toFixed(1) + '"/><ellipse cx="0" cy="' + (-h) + '" rx="' + r + '" ry="' + (W * .1) + '" fill="none" stroke="#F0C75A" stroke-width="' + (W * .03).toFixed(1) + '" stroke-dasharray="' + (W * .065).toFixed(1) + ' ' + (W * .05).toFixed(1) + '"/>';
}
function cwHexBox(w, h) { // clear hexagonal acrylic box with no lock, bottom centre 0,0 (sits on a plinth top)
  const r = w / 2, q = w / 4, d = w * .11, top = -h;
  const hex = (y) => (-r) + ',' + y + ' ' + (-q) + ',' + (y - d) + ' ' + q + ',' + (y - d) + ' ' + r + ',' + y + ' ' + q + ',' + (y + d) + ' ' + (-q) + ',' + (y + d);
  return '<polygon points="' + (-r) + ',' + top + ' ' + (-q) + ',' + (top + d) + ' ' + q + ',' + (top + d) + ' ' + r + ',' + top + ' ' + r + ',0 ' + q + ',' + d + ' ' + (-q) + ',' + d + ' ' + (-r) + ',0" fill="#BFE0F6" fill-opacity=".16"/>' +
    '<polygon points="' + hex(top) + '" fill="#DDF0FC" fill-opacity=".22" stroke="#E4F2FC" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="M' + (-r) + ' ' + top + ' L' + (-r) + ' 0 L' + (-q) + ' ' + d + ' L' + q + ' ' + d + ' L' + r + ' 0 L' + r + ' ' + top + ' M' + (-q) + ' ' + (top + d) + ' L' + (-q) + ' ' + d + ' M' + q + ' ' + (top + d) + ' L' + q + ' ' + d + '" stroke="#E4F2FC" stroke-width="5" fill="none" stroke-linejoin="round" opacity=".9"/>' +
    '<path d="M' + (-r + w * .08) + ' ' + (top + h * .15) + ' L' + (-r + w * .08) + ' ' + (-h * .2) + '" stroke="#FFFFFF" stroke-width="' + (w * .03).toFixed(1) + '" stroke-linecap="round" opacity=".35"/>';
}
function cwPlinth(w, h) { // white display plinth, top centre 0,0
  return '<rect x="' + (-w / 2 - 10) + '" y="0" width="' + (w + 20) + '" height="18" rx="4" fill="#F4EEE2" stroke="#8E8472" stroke-width="4"/><rect x="' + (-w / 2) + '" y="18" width="' + w + '" height="' + (h || 160) + '" fill="#E8E0D0" stroke="#8E8472" stroke-width="4"/><rect x="' + (w / 2 - 40) + '" y="18" width="40" height="' + (h || 160) + '" fill="#D4CAB6"/>';
}
function cwPack(open) { // dark backpack, bottom centre 0,0, about 170 wide and 210 tall; open: dark mouth on top
  return '<path d="M-60 -190 Q-60 -224 0 -224 Q60 -224 60 -190" stroke="#14202E" stroke-width="12" fill="none"/>' +
    '<path d="M-84 -10 Q-88 -170 -60 -190 L60 -190 Q88 -170 84 -10 Q84 0 70 0 L-70 0 Q-84 0 -84 -10 Z" fill="#2E4A6A" stroke="#14202E" stroke-width="6" stroke-linejoin="round"/>' +
    '<rect x="-56" y="-96" width="112" height="76" rx="18" fill="#243C58" stroke="#14202E" stroke-width="5"/><path d="M-40 -82 L40 -82" stroke="#9AB0C8" stroke-width="4" stroke-linecap="round"/><circle cx="44" cy="-82" r="6" fill="#C9D4E0"/>' +
    (open ? '<ellipse cx="0" cy="-188" rx="58" ry="14" fill="#0A1018"/>' : '<path d="M-60 -186 Q0 -196 60 -186" stroke="#9AB0C8" stroke-width="4" fill="none"/>');
}
function cwCam() { // security camera on a wall bracket, mount at 0,0, lens pointing down-left; class cwRec is the red light
  return '<rect x="-14" y="-10" width="28" height="44" rx="5" fill="#6E7682" stroke="#2A3038" stroke-width="4"/><g transform="translate(0 30) rotate(24)"><rect x="-96" y="-26" width="110" height="52" rx="12" fill="#E8ECF0" stroke="#2A3038" stroke-width="5"/><rect x="-118" y="-20" width="26" height="40" rx="8" fill="#2A3038"/><circle cx="-112" cy="0" r="9" fill="#5AA8E8"/><circle class="cwRec" cx="-4" cy="-10" r="7" fill="#E5534B"/></g>';
}
function cwLockX(k) { // padlock with a red no sign, centre 0,0
  return '<g transform="scale(' + (k || 1) + ')"><circle r="70" fill="#FFFFFF" stroke="#E5534B" stroke-width="10"/><path d="M-22 -8 L-22 -26 Q-22 -48 0 -48 Q22 -48 22 -26 L22 -8" stroke="#6E7682" stroke-width="10" fill="none"/><rect x="-32" y="-10" width="64" height="52" rx="8" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><circle cx="0" cy="12" r="7" fill="#7A5210"/><path d="M-50 -50 L50 50" stroke="#E5534B" stroke-width="12" stroke-linecap="round"/></g>';
}
function cwBellX(k) { // alarm bell with a red no sign, centre 0,0
  return '<g transform="scale(' + (k || 1) + ')"><circle r="70" fill="#FFFFFF" stroke="#E5534B" stroke-width="10"/><path d="M-34 24 Q-36 -30 0 -36 Q36 -30 34 24 Z" fill="#E5534B" stroke="#8A2A24" stroke-width="5"/><rect x="-42" y="22" width="84" height="12" rx="6" fill="#8A2A24"/><circle cx="0" cy="40" r="8" fill="#8A2A24"/><path d="M-50 -50 L50 50" stroke="#E5534B" stroke-width="12" stroke-linecap="round"/></g>';
}
function cwBadge() { // generic police badge (no real insignia), centre 0,0, about 150 wide
  let p = ''; for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, R = k % 2 ? 34 : 72; p += (k ? 'L' : 'M') + (Math.cos(a) * R).toFixed(1) + ' ' + (Math.sin(a) * R).toFixed(1) + ' '; }
  return '<path d="' + p + 'Z" fill="#F0C75A" stroke="#7A5210" stroke-width="6" stroke-linejoin="round"/><circle r="26" fill="#1F3A68" stroke="#7A5210" stroke-width="4"/><path d="M-12 0 L-3 9 L13 -9" stroke="#FFE7A0" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>';
}
function cwShopFront(w) { // small generic shop front with a striped awning and a window, bottom centre 0,0, w wide (no name, no logo)
  const W = w || 520, h = W * .8, r = W / 2;
  let st = ''; for (let k = 0; k < 8; k++) st += '<path d="M' + (-r + k * W / 8) + ' ' + (-h) + ' L' + (-r + (k + 1) * W / 8) + ' ' + (-h) + ' L' + (-r + (k + 1) * W / 8 + 6) + ' ' + (-h + 70) + ' L' + (-r + k * W / 8 + 6) + ' ' + (-h + 70) + ' Z" fill="' + (k % 2 ? '#FFFFFF' : '#2F8A6A') + '"/>';
  return '<rect x="' + (-r) + '" y="' + (-h) + '" width="' + W + '" height="' + h + '" fill="#D8C6A4" stroke="#5E4A2E" stroke-width="6"/>' + st + '<path d="M' + (-r) + ' ' + (-h + 70) + ' Q' + (-r + W / 16) + ' ' + (-h + 92) + ' ' + (-r + W / 8) + ' ' + (-h + 70) + '" fill="none"/>' +
    '<rect x="' + (-r + 30) + '" y="' + (-h + 100) + '" width="' + (W - 60) + '" height="' + (h - 180) + '" rx="8" fill="#22303E" stroke="#5E4A2E" stroke-width="6"/><rect x="' + (-r + 30) + '" y="-80" width="' + (W - 60) + '" height="80" fill="#8A6A44" stroke="#5E4A2E" stroke-width="6"/><path d="M' + (-r + 60) + ' ' + (-h + 120) + ' L' + (-r + 120) + ' -100" stroke="#FFFFFF" stroke-width="8" opacity=".16"/>';
}
function cwGavel() { // judge's gavel, head centre 0,0; class cwBlock is the sound block (draw it separately)
  return '<rect x="-70" y="-30" width="140" height="60" rx="14" fill="#7A4A26" stroke="#2A1608" stroke-width="6"/><rect x="-80" y="-34" width="20" height="68" rx="6" fill="#C9A060" stroke="#2A1608" stroke-width="4"/><rect x="60" y="-34" width="20" height="68" rx="6" fill="#C9A060" stroke="#2A1608" stroke-width="4"/><rect x="-10" y="28" width="20" height="170" rx="8" fill="#8A5A30" stroke="#2A1608" stroke-width="5"/>';
}
// ---------- guarrazar (157.json): generic drawings for the Treasure of Guarrazar, the 7th-century Visigoth votive crowns found near Toledo in 1858, and King Suintila's crown stolen in 1921 (Wikipedia, History Blog, Google Arts and Culture / Museo Arqueologico Nacional, LBMA Alchemist 111, The Vintage News). No real likeness: an open gold band with a row of blue and pearl stones, three chains to a ring above and short pendants below (a votive crown); a plain gold cross; no religious figures. Distinct from egCrownSvg, hcCrownSvg and edCrownSvg (closed crowns with arches).
function gzGrad(id) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>'; }
function gzCrown(id, w, o) { // votive crown, band centre 0,0, band w wide (default 300), 64 tall; chains rise to a ring at y -(w*.62); o.noPend drops the pendants, o.noChains drops the chains. Stones are class gzStone (blue ones also gzSap)
  w = w || 300; o = o || {}; const G = id ? "url(#" + id + ")" : "#F0C75A", h = 64, hw = w / 2, top = -w * .62;
  let s = '';
  if (!o.noChains) s += [[-hw + 18, -h / 2 + 4], [0, -h / 2 - 4], [hw - 18, -h / 2 + 4]].map(p => '<path d="M' + p[0] + ' ' + p[1] + ' L0 ' + (top + 14) + '" stroke="#8A5E12" stroke-width="9" stroke-dasharray="10 6" stroke-linecap="round"/><path d="M' + p[0] + ' ' + p[1] + ' L0 ' + (top + 14) + '" stroke="#F0C75A" stroke-width="4" stroke-dasharray="10 6" stroke-linecap="round"/>').join("") +
    '<circle cx="0" cy="' + top + '" r="15" fill="none" stroke="#8A5E12" stroke-width="10"/><circle cx="0" cy="' + top + '" r="15" fill="none" stroke="#F0C75A" stroke-width="5"/>';
  if (!o.noPend) { const n = Math.max(5, Math.round(w / 36)); for (let k = 0; k < n; k++) { const x = -hw + 20 + k * (w - 40) / (n - 1), y = h / 2 - 2; s += '<path d="M' + x.toFixed(1) + ' ' + y + ' l0 26" stroke="#B07D22" stroke-width="4"/><path d="M' + x.toFixed(1) + ' ' + (y + 24) + ' q-11 14 0 28 q11 -14 0 -28 Z" fill="' + (k % 2 ? "#3D6FD6" : G) + '" stroke="#5E3F0A" stroke-width="3" class="gzStone' + (k % 2 ? " gzSap" : "") + '"/>'; } }
  s += '<path d="M' + (-hw) + ' ' + (-h / 2) + ' Q0 ' + (-h / 2 + 14) + ' ' + hw + ' ' + (-h / 2) + ' L' + hw + ' ' + (h / 2) + ' Q0 ' + (h / 2 + 14) + ' ' + (-hw) + ' ' + (h / 2) + ' Z" fill="' + G + '" stroke="#7A5210" stroke-width="6" stroke-linejoin="round"/>' +
    '<path d="M' + (-hw + 8) + ' ' + (-h / 2 + 12) + ' Q0 ' + (-h / 2 + 26) + ' ' + (hw - 8) + ' ' + (-h / 2 + 12) + '" stroke="#FFF6D0" stroke-width="4" fill="none" opacity=".8"/>' +
    '<path d="M' + (-hw + 8) + ' ' + (h / 2 - 10) + ' Q0 ' + (h / 2 + 4) + ' ' + (hw - 8) + ' ' + (h / 2 - 10) + '" stroke="#B07D22" stroke-width="4" fill="none"/>';
  const m = Math.max(5, Math.round(w / 44)); for (let k = 0; k < m; k++) { const x = -hw + 26 + k * (w - 52) / (m - 1), y = 4 + 5 * (1 - Math.pow(x / hw, 2)), blue = k % 2 === 0; s += blue ? '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + (h * .2).toFixed(1) + '" fill="#2E5FC9" stroke="#14306E" stroke-width="3" class="gzStone gzSap"/><circle cx="' + (x - 3).toFixed(1) + '" cy="' + (y - 4).toFixed(1) + '" r="3.5" fill="#CFE0FF"/>' : '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + (h * .13).toFixed(1) + '" fill="#F4EEE2" stroke="#9A8E78" stroke-width="3" class="gzStone"/>'; }
  return s;
}
function gzDots(w, col) { // the same crown as a dashed gold outline (missing), band centre 0,0
  w = w || 300; const h = 64, hw = w / 2, top = -w * .62, c = col || "#F0C75A", st = 'fill="none" stroke="' + c + '" stroke-width="6" stroke-dasharray="12 9" stroke-linecap="round"';
  return '<path d="M' + (-hw) + ' ' + (-h / 2) + ' Q0 ' + (-h / 2 + 14) + ' ' + hw + ' ' + (-h / 2) + ' L' + hw + ' ' + (h / 2) + ' Q0 ' + (h / 2 + 14) + ' ' + (-hw) + ' ' + (h / 2) + ' Z" ' + st + '/>' +
    [[-hw + 18, -h / 2 + 4], [0, -h / 2 - 4], [hw - 18, -h / 2 + 4]].map(p => '<path d="M' + p[0] + ' ' + p[1] + ' L0 ' + (top + 14) + '" ' + st + '/>').join("") + '<circle cx="0" cy="' + top + '" r="15" ' + st + '/>' +
    Array.from({ length: 7 }, (_, k) => { const x = -hw + 20 + k * (w - 40) / 6; return '<path d="M' + x.toFixed(1) + ' ' + (h / 2 + 4) + ' l0 34" ' + st + '/>'; }).join("");
}
function gzCross(id, z) { // plain gold cross with stones, centre 0,0, about 120*z tall
  z = z || 1; const G = id ? "url(#" + id + ")" : "#F0C75A";
  return '<g transform="scale(' + z + ')"><path d="M-14 -62 L14 -62 L14 -26 L46 -26 L46 2 L14 2 L14 62 L-14 62 L-14 2 L-46 2 L-46 -26 L-14 -26 Z" fill="' + G + '" stroke="#7A5210" stroke-width="6" stroke-linejoin="round"/><circle cx="0" cy="-12" r="9" fill="#2E5FC9" stroke="#14306E" stroke-width="3"/><circle cx="0" cy="30" r="6" fill="#F4EEE2" stroke="#9A8E78" stroke-width="2"/><circle cx="-30" cy="-12" r="5" fill="#F4EEE2" stroke="#9A8E78" stroke-width="2"/><circle cx="30" cy="-12" r="5" fill="#F4EEE2" stroke="#9A8E78" stroke-width="2"/></g>';
}
function gzIcon(id) { // tiny crown icon for the split map, band centre 0,0, about 90 wide
  return '<g transform="scale(.3)">' + gzCrown(id, 300, {}) + '</g>';
}
// ---------- goldhelm (149.json): generic drawings for the January 2025 theft of a Dacian gold helmet and three gold armbands from the Drents Museum in Assen (PBS/AP, Smithsonian, DutchNews, OM, CBS). No real likeness: a rounded gold helmet with two big eyes under curved brows above a face opening, rows of studs and zigzag cheek bands; spiral-ended gold armbands; a museum door; faceless silhouettes only, no names.
function ghGrad(id) { return '<defs><linearGradient id="' + id + 'g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient></defs>'; }
function ghHelmet(id, dent) { // bottom centre 0,0, about 250 wide, 290 tall. Includes its own gradient. Eyes are class ghEye (for blinking); dent adds a small dent mark (class ghDent)
  const G = 'url(#' + id + 'g)';
  let s = ghGrad(id);
  s += '<path d="M-124 0 L-124 -150 Q-124 -292 0 -292 Q124 -292 124 -150 L124 0 Z" fill="' + G + '" stroke="#7A5514" stroke-width="6" stroke-linejoin="round"/>';
  s += '<path d="M-70 0 L-70 -92 Q-70 -128 0 -128 Q70 -128 70 -92 L70 0 Z" fill="#241A12" stroke="#7A5514" stroke-width="6"/>';
  [-1, 1].forEach(d => {
    s += '<path d="M' + (d * 120) + ' -30 l' + (-d * 13) + ' -16 l' + (-d * 13) + ' 16 l' + (-d * 13) + ' -16 l' + (-d * 10) + ' 12" stroke="#8A5E12" stroke-width="5" fill="none" stroke-linejoin="round"/>';
    s += '<path d="M' + (d * 120) + ' -74 l' + (-d * 13) + ' -16 l' + (-d * 13) + ' 16 l' + (-d * 13) + ' -16" stroke="#8A5E12" stroke-width="5" fill="none" stroke-linejoin="round"/>';
    for (let y = -14; y > -120; y -= 22) s += '<circle cx="' + (d * 76) + '" cy="' + y + '" r="5" fill="#FFF0B8" stroke="#8A5E12" stroke-width="2"/>';
    s += '<path d="M' + (d * 12) + ' -198 Q' + (d * 52) + ' -232 ' + (d * 98) + ' -196" stroke="#7A5514" stroke-width="9" fill="none" stroke-linecap="round"/>';
    s += '<g class="ghEye"><ellipse cx="' + (d * 54) + '" cy="-166" rx="36" ry="22" fill="#FFF6D8" stroke="#7A5514" stroke-width="5"/><circle cx="' + (d * 54) + '" cy="-166" r="12" fill="#8A5E12"/><circle cx="' + (d * 54 - 4) + '" cy="-170" r="4" fill="#FFFFFF"/></g>';
  });
  for (let k = -5; k <= 5; k++) { const a = k * .26; s += '<circle cx="' + (112 * Math.sin(a)).toFixed(1) + '" cy="' + (-150 - 128 * Math.cos(a)).toFixed(1) + '" r="5.5" fill="#FFF0B8" stroke="#8A5E12" stroke-width="2"/>'; }
  s += '<path d="M-124 -138 Q0 -112 124 -138" stroke="#8A5E12" stroke-width="5" fill="none"/>';
  s += '<path d="M-96 -232 Q-70 -272 -20 -280" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" opacity=".35"/>';
  if (dent) s += '<g class="ghDent"><path d="M60 -258 Q76 -246 92 -256" stroke="#7A5514" stroke-width="5" fill="none"/><path d="M62 -252 Q76 -242 90 -250" stroke="#5E3F0A" stroke-width="3" fill="none" opacity=".7"/></g>';
  return s;
}
function ghBand(id) { // gold armband with spiral ends, centre 0,0, about 150 wide. Uses gradient id+"g" (call ghGrad(id) first or draw after ghHelmet(id))
  const G = 'url(#' + id + 'g)';
  return '<ellipse cx="0" cy="0" rx="62" ry="26" fill="none" stroke="#7A5514" stroke-width="20"/><ellipse cx="0" cy="0" rx="62" ry="26" fill="none" stroke="' + G + '" stroke-width="13"/>' +
    [-1, 1].map(d => '<circle cx="' + (d * 70) + '" cy="-4" r="16" fill="' + G + '" stroke="#7A5514" stroke-width="5"/><path d="M' + (d * 70) + ' -4 m-7 0 a7 7 0 1 1 7 7 a4 4 0 1 1 -4 -4" stroke="#7A5514" stroke-width="3" fill="none"/>').join('') +
    '<path d="M-40 -20 Q0 -30 40 -20" stroke="#FFFFFF" stroke-width="4" fill="none" opacity=".4"/>';
}
function ghDots(withBands) { // dotted outline of the helmet (and three bands), bottom centre 0,0
  let s = '<path d="M-124 0 L-124 -150 Q-124 -292 0 -292 Q124 -292 124 -150 L124 0" fill="none" stroke="#F0C75A" stroke-width="7" stroke-dasharray="16 12"/>';
  if (withBands) [-200, 200, 0].forEach((x, k) => { s += '<ellipse cx="' + x + '" cy="' + (k === 2 ? 50 : -20) + '" rx="62" ry="26" fill="none" stroke="#F0C75A" stroke-width="6" stroke-dasharray="12 10"/>'; });
  return s;
}
function ghDoor() { // museum entrance: stone frame and double door, bottom centre 0,0, about 300 wide, 380 tall; leaves are class ghL and ghR
  return '<rect x="-160" y="-390" width="320" height="390" rx="6" fill="#C9C1B0" stroke="#6A6254" stroke-width="6"/><rect x="-120" y="-340" width="240" height="340" fill="#140E0A"/>' +
    '<g class="ghL"><rect x="-120" y="-340" width="120" height="340" fill="#5A3A22" stroke="#2A1A0E" stroke-width="5"/><rect x="-104" y="-320" width="88" height="130" rx="4" fill="none" stroke="#3A2414" stroke-width="5"/><circle cx="-16" cy="-160" r="7" fill="#C9A24B"/></g>' +
    '<g class="ghR"><rect x="0" y="-340" width="120" height="340" fill="#5A3A22" stroke="#2A1A0E" stroke-width="5"/><rect x="16" y="-320" width="88" height="130" rx="4" fill="none" stroke="#3A2414" stroke-width="5"/><circle cx="16" cy="-160" r="7" fill="#C9A24B"/></g>';
}
function ghFlag(nl) { // small flag on a pin, pin foot at 0,0, about 110 tall
  const f = nl ? '<rect x="0" y="-100" width="72" height="16" fill="#AE1C28"/><rect x="0" y="-84" width="72" height="16" fill="#FFFFFF"/><rect x="0" y="-68" width="72" height="16" fill="#21468B"/>'
    : '<rect x="0" y="-100" width="24" height="48" fill="#002B7F"/><rect x="24" y="-100" width="24" height="48" fill="#FCD116"/><rect x="48" y="-100" width="24" height="48" fill="#CE1126"/>';
  return '<path d="M0 0 L0 -104" stroke="#3A3026" stroke-width="6" stroke-linecap="round"/>' + f + '<rect x="0" y="-100" width="72" height="48" fill="none" stroke="#1B120C" stroke-width="3"/><circle r="9" fill="#E5534B" stroke="#7A1A14" stroke-width="3"/>';
}
// ---------- goldcare (156.json): generic drawings for cleaning gold the gentle way (GIA 4Cs 2015: "Gold is a soft metal", abrasives "like those found in some metal polishes or toothpaste" "can erode the metal", "warm water with a few drops of mild dish soap"; GIA 2015: "Chlorine bleach ... can pit or damage gold alloys"; Jewelers Mutual: gold "very soft, making it vulnerable to scratches", "Baking soda is also slightly abrasive", "Old toothbrushes will have toothpaste residue, which will scratch the jewelry", "warm, not hot, water", "a new, baby-size, soft toothbrush", "Pat dry gently with a soft, lint-free cloth"). No brands: plain toothbrush, plain tube, unbranded box and bottle.
function gkBrush(worn, paste, col) { // toothbrush lying flat, bristle head on the right, centre 0,0, about 300 wide; worn: splayed, flattened bristles; paste: a white blob on top (class gcpaste)
  const c = col || "#4FA3D9", br = Array.from({ length: 9 }, (_, k) => { const x = 62 + k * 9, sp = worn ? (k - 4) * 3.2 : 0, h = worn ? 30 : 40; return '<path d="M' + x + ' -14 L' + (x + sp).toFixed(1) + ' ' + (-14 - h) + '" stroke="#F4F8FB" stroke-width="7" stroke-linecap="round"/>'; }).join("");
  return '<path d="M-150 -6 Q-150 -16 -140 -16 L40 -14 Q56 -14 60 -20 L150 -20 Q160 -20 160 -10 L160 4 Q160 12 150 12 L60 12 Q50 6 40 6 L-140 8 Q-150 8 -150 -2 Z" fill="' + c + '" stroke="#1F3A68" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="M-130 -8 L30 -7" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".5"/>' + br +
    (worn ? '<g fill="#FFFFFF" stroke="#C9D3DA" stroke-width="1.5">' + [[70, -30], [88, -40], [104, -26], [120, -36], [140, -30], [96, -50]].map(p => '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="4.5"/>').join("") + '</g>' : "") +
    (paste ? '<g class="gcpaste"><path d="M58 -56 Q60 -74 84 -72 Q96 -92 118 -78 Q144 -82 146 -60 Q150 -48 136 -46 L66 -46 Q52 -46 58 -56 Z" fill="#FFFFFF" stroke="#B9C7D2" stroke-width="4"/><path d="M76 -62 Q100 -70 128 -60" stroke="#7FD0E8" stroke-width="6" fill="none" stroke-linecap="round"/></g>' : "");
}
function gkTooth() { // a cartoon tooth, centre 0,0, about 150 wide
  return '<path d="M-70 -50 Q-78 -96 -36 -98 Q-14 -98 0 -86 Q14 -98 36 -98 Q78 -96 70 -50 Q66 -10 54 30 Q44 80 28 84 Q14 86 10 40 Q4 20 0 20 Q-4 20 -10 40 Q-14 86 -28 84 Q-44 80 -54 30 Q-66 -10 -70 -50 Z" fill="#FFFFFF" stroke="#8FA3B5" stroke-width="7" stroke-linejoin="round"/><path d="M-48 -70 Q-36 -84 -20 -80" stroke="#DDE8F0" stroke-width="9" fill="none" stroke-linecap="round"/>';
}
function gkTube() { // a plain toothpaste tube, cap on the left, centre 0,0, about 240 wide
  return '<path d="M-90 -40 L100 -54 L100 54 L-90 40 Z" fill="#FFFFFF" stroke="#8FA3B5" stroke-width="6" stroke-linejoin="round"/><path d="M-40 -36 L60 -44 L60 44 L-40 36 Z" fill="#4FA3D9"/><rect x="100" y="-58" width="16" height="116" rx="4" fill="#C9D3DA" stroke="#8FA3B5" stroke-width="5"/><rect x="-126" y="-24" width="36" height="48" rx="8" fill="#E5534B" stroke="#8A2A24" stroke-width="5"/>';
}
function gkSodaBox(txt) { // a plain unbranded box, centre 0,0, 150 x 200
  return '<rect x="-75" y="-100" width="150" height="200" rx="10" fill="#F6C84C" stroke="#7A5210" stroke-width="6"/><rect x="-75" y="-100" width="150" height="40" rx="10" fill="#E8A830" stroke="#7A5210" stroke-width="6"/><rect x="-60" y="-20" width="120" height="74" rx="10" fill="#FFFFFF"/><text y="10" text-anchor="middle" font-family="Inter" font-weight="900" font-size="24" fill="#1B120C">BAKING</text><text y="40" text-anchor="middle" font-family="Inter" font-weight="900" font-size="24" fill="#1B120C">' + (txt || "SODA") + '</text>';
}
function gkBottle() { // a plain bleach jug with a red X badge, base centre 0,0, about 170 wide and 300 tall
  return '<rect x="-24" y="-300" width="48" height="36" rx="8" fill="#E5534B" stroke="#8A2A24" stroke-width="5"/><path d="M-30 -266 L30 -266 L30 -240 Q86 -226 86 -170 L86 -12 Q86 0 74 0 L-74 0 Q-86 0 -86 -12 L-86 -170 Q-86 -226 -30 -240 Z" fill="#F4F8FB" stroke="#8FA3B5" stroke-width="6" stroke-linejoin="round"/><rect x="-66" y="-150" width="132" height="76" rx="10" fill="#4FA3D9"/><text y="-102" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#FFFFFF">BLEACH</text><g transform="translate(54 -52)"><circle r="26" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><path d="M-11 -11 L11 11 M11 -11 L-11 11" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/></g>';
}
function gkTiles(w, h, fill, line) { // bathroom tiles
  let t = '<rect x="0" y="0" width="' + w + '" height="' + h + '" fill="' + (fill || "#CFE6EA") + '"/>';
  for (let x = 0; x <= w; x += 78) t += '<path d="M' + x + ' 0 L' + x + ' ' + h + '" stroke="' + (line || "#B3D2D8") + '" stroke-width="4"/>';
  for (let y = 0; y <= h; y += 78) t += '<path d="M0 ' + y + ' L' + w + ' ' + y + '" stroke="' + (line || "#B3D2D8") + '" stroke-width="4"/>';
  return t;
}
// ---------- parisgold helpers (167.json): the gold nuggets taken from a Paris natural history museum, 16 September 2025. Generic drawings only: plain doors, a plain glass case, rough nuggets, dull melted lumps, a generic suitcase and plane; no museum name or logo, no likeness of anyone, nobody named
function pgNugget(g, k, seed) { // rough natural nugget, centre 0,0, about 80k wide; g = gold gradient id
  const v = [[-38, 6], [-44, -14], [-26, -26], [-14, -40], [4, -34], [22, -42], [34, -26], [46, -10], [38, 10], [32, 30], [10, 32], [-8, 40], [-24, 30], [-40, 24]];
  const r = (i) => 1 + .14 * Math.sin((seed || 1) * 3.7 + i * 1.9);
  let d = ''; v.forEach((p, i) => { const x = p[0] * r(i), y = p[1] * r(i + 5); d += (i ? (i % 2 ? ' Q' : ' ') : 'M') + x.toFixed(1) + ' ' + y.toFixed(1); }); d += 'Z';
  return '<g transform="scale(' + (k || 1) + ')"><path d="' + d + '" fill="url(#' + g + ')" stroke="#7A5210" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M-20 -14 Q-10 -22 2 -18 M10 -4 Q20 -10 26 0 M-14 14 Q-4 20 8 16" stroke="#B07D22" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="-12" cy="-16" rx="10" ry="6" fill="#FFFBE6" opacity=".8"/></g>';
}
function pgDots(k) { // dashed outline where a nugget was, centre 0,0
  return '<g transform="scale(' + (k || 1) + ')"><path d="M-38 6 Q-44 -14 -26 -26 Q-14 -40 4 -34 Q22 -42 34 -26 Q46 -10 38 10 Q32 30 10 32 Q-8 40 -24 30 Q-40 24 -38 6Z" fill="none" stroke="#FFE7A0" stroke-width="5" stroke-dasharray="10 8"/></g>';
}
function pgLump(k) { // dull melted lump of gold, centre 0,0, about 90k wide
  return '<g transform="scale(' + (k || 1) + ')"><path d="M-46 16 Q-50 -6 -30 -12 Q-20 -24 0 -20 Q24 -26 38 -12 Q52 -2 46 16 Q30 26 0 24 Q-30 28 -46 16Z" fill="#B8923E" stroke="#5E4410" stroke-width="4" stroke-linejoin="round"/><path d="M-28 -4 Q-6 -12 14 -6" stroke="#8A6A24" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="-16" cy="-8" rx="8" ry="4" fill="#E8D08A" opacity=".55"/></g>';
}
function pgDoor(w, h) { // plain metal security door, bottom centre 0,0; class pgslit is the cut line (stroke-dasharray 400), class pgleaf is the door leaf
  return '<rect x="' + (-w / 2 - 12) + '" y="' + (-h - 12) + '" width="' + (w + 24) + '" height="' + (h + 12) + '" fill="#1A1A24"/>' +
    '<g class="pgleaf"><rect x="' + (-w / 2) + '" y="' + (-h) + '" width="' + w + '" height="' + h + '" rx="4" fill="#6E7688" stroke="#2A2E3A" stroke-width="5"/>' +
    '<rect x="' + (-w / 2 + 16) + '" y="' + (-h + 20) + '" width="' + (w - 32) + '" height="' + (h * .38) + '" rx="3" fill="none" stroke="#545C6E" stroke-width="4"/>' +
    '<rect x="' + (-w / 2 + 16) + '" y="' + (-h * .5) + '" width="' + (w - 32) + '" height="' + (h * .38) + '" rx="3" fill="none" stroke="#545C6E" stroke-width="4"/>' +
    '<rect x="' + (w / 2 - 30) + '" y="' + (-h * .55) + '" width="14" height="40" rx="5" fill="#C9D0DA"/>' +
    '<path class="pgslit" d="M' + (w / 2 - 44) + ' ' + (-h * .78) + ' L' + (w / 2 - 44) + ' ' + (-h * .2) + '" stroke="#FFB23C" stroke-width="7" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/></g>';
}
function pgSparks() { // spray of grinder sparks from 0,0 toward the left and down
  let p = ''; for (let k = 0; k < 14; k++) { const a = Math.PI * (.55 + k * .06), L = 40 + (k * 37) % 60; p += '<path d="M' + (8 * Math.cos(a)).toFixed(1) + ' ' + (8 * Math.sin(a)).toFixed(1) + ' L' + (L * Math.cos(a)).toFixed(1) + ' ' + (L * Math.sin(a)).toFixed(1) + '" stroke="' + (k % 3 ? '#FFD24A' : '#FFFFFF') + '" stroke-width="' + (k % 2 ? 4 : 6) + '" stroke-linecap="round"/>'; }
  return p + '<circle r="12" fill="#FFF3C4"/>';
}
function pgTorch() { // blowtorch, nozzle at 0,0 pointing right; class pgflame is the flame
  return '<g class="pgflame"><path d="M0 0 Q30 -18 70 0 Q30 18 0 0Z" fill="#3A8CFF" opacity=".85"/><path d="M0 0 Q20 -9 44 0 Q20 9 0 0Z" fill="#CFE8FF"/></g>' +
    '<rect x="-60" y="-8" width="60" height="16" rx="4" fill="#9AA4AE" stroke="#3A3E48" stroke-width="3"/><rect x="-110" y="-24" width="54" height="80" rx="14" fill="#C8402E" stroke="#5A1A10" stroke-width="4"/>';
}
function pgCase(w, h, broken) { // plain glass display case, bottom centre 0,0
  return '<rect x="' + (-w / 2 - 14) + '" y="-6" width="' + (w + 28) + '" height="70" rx="6" fill="#3E3650" stroke="#1A1424" stroke-width="4"/>' +
    '<rect x="' + (-w / 2) + '" y="' + (-h) + '" width="' + w + '" height="' + (h - 6) + '" rx="6" fill="#9CC4E8" fill-opacity=".14" stroke="#CFE3F4" stroke-width="5"/>' +
    (broken ? '<path class="pgcrack" d="M' + (-w * .1) + ' ' + (-h * .62) + ' L' + (-w * .26) + ' ' + (-h * .9) + ' M' + (-w * .1) + ' ' + (-h * .62) + ' L' + (w * .12) + ' ' + (-h * .84) + ' M' + (-w * .1) + ' ' + (-h * .62) + ' L' + (-w * .3) + ' ' + (-h * .4) + ' M' + (-w * .1) + ' ' + (-h * .62) + ' L' + (w * .2) + ' ' + (-h * .5) + '" stroke="#FFFFFF" stroke-width="4" fill="none" stroke-linecap="round"/>' :
      '<path d="M' + (-w / 2 + 20) + ' ' + (-h + 20) + ' L' + (-w / 2 + 60) + ' -30" stroke="#FFFFFF" stroke-width="6" opacity=".22"/>');
}
function pgSuitcase(open) { // generic suitcase, bottom centre 0,0, about 200 wide; open: lid tipped back and a dark inside
  const body = '<rect x="-100" y="-130" width="200" height="130" rx="16" fill="#5A3E8A" stroke="#241838" stroke-width="6"/><path d="M-60 -130 L-60 0 M60 -130 L60 0" stroke="#3E2A62" stroke-width="6"/><circle cx="-76" cy="6" r="10" fill="#241838"/><circle cx="76" cy="6" r="10" fill="#241838"/>';
  return open ? '<path d="M-100 -130 L-130 -250 L70 -250 L100 -130 Z" fill="#6A4E9A" stroke="#241838" stroke-width="6" stroke-linejoin="round"/>' + body + '<rect x="-86" y="-122" width="172" height="30" rx="8" fill="#1A1228"/>'
    : body + '<path d="M-30 -130 L-30 -158 L30 -158 L30 -130" stroke="#241838" stroke-width="10" fill="none"/>';
}
function pgPlane() { // generic plane silhouette pointing right, centre 0,0, about 300 wide (no airline marks)
  return '<path d="M-150 0 Q-150 -18 -120 -20 L120 -20 Q160 -16 160 0 Q160 16 120 20 L-120 20 Q-150 18 -150 0Z" fill="#E8EEF6" stroke="#5A6A80" stroke-width="4"/><path d="M-20 -14 L-70 -90 L-40 -90 L40 -14 Z M-20 14 L-60 80 L-34 80 L36 14 Z M-130 -16 L-150 -70 L-126 -70 L-96 -18 Z" fill="#C9D4E0" stroke="#5A6A80" stroke-width="4" stroke-linejoin="round"/>' +
    [-80, -50, -20, 10, 40, 70, 100].map(x => '<circle cx="' + x + '" cy="-4" r="5" fill="#5A6A80"/>').join("");
}
function pgMuseum(w) { // generic columned museum front, bottom centre 0,0, w wide (no name, no logo)
  const h = w * .5; let c = ''; for (let k = 0; k < 6; k++) { const x = -w / 2 + w * .1 + k * w * .16; c += '<rect x="' + (x - 12).toFixed(1) + '" y="' + (-h * .78).toFixed(1) + '" width="24" height="' + (h * .7).toFixed(1) + '" fill="#D8CDB8" stroke="#6A5E4A" stroke-width="3"/>'; }
  let win = ''; for (let k = 0; k < 5; k++) { const x = -w / 2 + w * .18 + k * w * .16; win += '<rect x="' + (x - 18).toFixed(1) + '" y="' + (-h * .62).toFixed(1) + '" width="36" height="' + (h * .4).toFixed(1) + '" rx="16" fill="#FFD98A" opacity=".75"/>'; }
  return '<rect x="' + (-w / 2) + '" y="' + (-h * .82) + '" width="' + w + '" height="' + (h * .82) + '" fill="#B8AC96" stroke="#5A4E3A" stroke-width="4"/>' + win + c +
    '<path d="M' + (-w / 2 - 20) + ' ' + (-h * .82) + ' L0 ' + (-h * 1.12) + ' L' + (w / 2 + 20) + ' ' + (-h * .82) + ' Z" fill="#C8BCA6" stroke="#5A4E3A" stroke-width="4" stroke-linejoin="round"/>' +
    '<rect x="' + (-w / 2 - 20) + '" y="-14" width="' + (w + 40) + '" height="14" fill="#8A7E6A"/>';
}
// ---------- alpgold helpers (177.json): the Reichsbank gold hidden in Bavaria in April 1945 (Bank of England, The Old Lady, Sept 1997). Generic drawings only: a green tiled stove (rgStove), a pack mule (rgMule), a canvas bag (rgBag), a covered army truck (rgTruck). No swastikas, eagles, flags, uniforms insignia or real likenesses.
function rgStove(G, opt) { // green tiled stove with a stove pipe, base centre 0,0, about 200 wide and 400 tall (pipe top at -400). opt.empty = no bars in the door; door classes: rgfire (flames), rgbars (two bars)
  opt = opt || {};
  let t = '';
  for (let r = 0; r < 5; r++) for (let c = 0; c < 3; c++) t += '<rect x="' + (-84 + c * 56) + '" y="' + (-262 + r * 46) + '" width="52" height="42" rx="6" fill="#4F8A70" stroke="#2C5444" stroke-width="3"/><path d="M' + (-78 + c * 56) + ' ' + (-254 + r * 46) + ' L' + (-50 + c * 56) + ' ' + (-254 + r * 46) + '" stroke="#9CD0B6" stroke-width="3" opacity=".6" stroke-linecap="round"/>';
  return '<path d="M-24 -400 L24 -400 L24 -296 L-24 -296Z" fill="#33333C" stroke="#16161C" stroke-width="5"/><path d="M-30 -350 L30 -350" stroke="#16161C" stroke-width="5"/>' +
    '<rect x="-102" y="-298" width="204" height="34" rx="8" fill="#3B6B56" stroke="#1E3A2E" stroke-width="5"/>' +
    '<rect x="-92" y="-268" width="184" height="244" rx="10" fill="#3B6B56" stroke="#1E3A2E" stroke-width="5"/>' + t +
    '<rect x="-102" y="-30" width="204" height="22" rx="6" fill="#2C5444" stroke="#1E3A2E" stroke-width="5"/><rect x="-86" y="-10" width="26" height="12" fill="#1E3A2E"/><rect x="60" y="-10" width="26" height="12" fill="#1E3A2E"/>' +
    '<rect x="-56" y="-136" width="112" height="84" rx="8" fill="#1B120C" stroke="#6A6A72" stroke-width="7"/>' +
    '<g class="rgfire" opacity="0"><path d="M-40 -58 Q-34 -100 -18 -84 Q-10 -122 6 -92 Q20 -116 26 -82 Q40 -96 40 -58Z" fill="#FF8A2A"/><path d="M-24 -58 Q-16 -86 -4 -74 Q6 -98 14 -74 Q24 -84 26 -58Z" fill="#FFD24A"/></g>' +
    (opt.empty ? '' : '<g class="rgbars"><g transform="translate(-12 -66) rotate(-6)">' + tlBar(74, "", G) + '</g><g transform="translate(18 -80) rotate(8)">' + tlBar(74, "", G) + '</g></g>');
}
function rgMule(col, load) { // side-view pack mule facing right, hooves at 0,0, about 230 wide and 190 tall; load = svg drawn on its back (centre 0,-150)
  const c = col || "#5A4632";
  return '<path d="M-80 -6 L-74 -86 M-52 -6 L-50 -86 M48 -6 L46 -86 M74 -6 L72 -86" stroke="' + c + '" stroke-width="16" stroke-linecap="round"/>' +
    '<path d="M-96 -88 Q-100 -144 -40 -146 L56 -146 Q92 -144 96 -104 L92 -82 Q40 -70 -60 -74 Q-92 -76 -96 -88Z" fill="' + c + '"/>' +
    '<path d="M-96 -112 Q-122 -100 -116 -64" stroke="' + c + '" stroke-width="8" fill="none" stroke-linecap="round"/>' +
    '<path d="M70 -136 L104 -196 Q118 -212 134 -196 L150 -150 Q152 -134 136 -134 Q120 -136 112 -150 L92 -110Z" fill="' + c + '"/>' +
    '<path d="M104 -200 L92 -246 L116 -210Z M118 -204 L118 -250 L130 -206Z" fill="' + c + '"/><circle cx="124" cy="-184" r="5" fill="#0E0A06"/>' +
    (load ? '<g transform="translate(0 -150)">' + load + '</g>' : '');
}
function rgBag(G, w, txt) { // canvas bag, base centre 0,0, about w wide; two gold bar ends peek out of the top
  w = w || 90; const h = w * 1.05;
  return '<g transform="translate(-' + (w * .16).toFixed(1) + ' ' + (-h + 6).toFixed(1) + ') rotate(-10)">' + tlBar(w * .62, "", G) + '</g><g transform="translate(' + (w * .18).toFixed(1) + ' ' + (-h + 2).toFixed(1) + ') rotate(9)">' + tlBar(w * .62, "", G) + '</g>' +
    '<path d="M' + (-w / 2) + ' 0 Q' + (-w * .56) + ' ' + (-h * .6) + ' ' + (-w * .4) + ' ' + (-h * .92) + ' L' + (w * .4) + ' ' + (-h * .92) + ' Q' + (w * .56) + ' ' + (-h * .6) + ' ' + (w / 2) + ' 0Z" fill="#CDB98A" stroke="#6A5630" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="M' + (-w * .42) + ' ' + (-h * .8) + ' Q0 ' + (-h * .7) + ' ' + (w * .42) + ' ' + (-h * .8) + '" stroke="#6A5630" stroke-width="4" fill="none"/>' +
    (txt ? '<text y="' + (-h * .36).toFixed(1) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + (w * .15).toFixed(1) + '" fill="#4A3A1C">' + txt + '</text>' : '');
}
function rgTruck(G) { // covered army truck facing right, wheels on 0, about 420 wide and 220 tall; cargo bars class rgcargo stacked in the open back
  let bars = '';
  for (let r = 0; r < 3; r++) for (let c = 0; c < 4 - (r % 2); c++) bars += '<g transform="translate(' + (-176 + c * 58 + (r % 2) * 29) + ' ' + (-84 - r * 26) + ')">' + tlBar(56, "", G) + '</g>';
  return '<g class="rgcargo">' + bars + '</g>' +
    '<path d="M-210 -70 L40 -70 L40 -170 Q-85 -230 -210 -170Z" fill="#4E5A3A" stroke="#262C1A" stroke-width="6" opacity=".92"/><path d="M-210 -170 L-210 -70" stroke="#262C1A" stroke-width="6"/>' +
    '<rect x="-216" y="-72" width="264" height="36" rx="4" fill="#3A4430" stroke="#262C1A" stroke-width="5"/>' +
    '<path d="M48 -36 L48 -150 L150 -150 L196 -96 L208 -96 L208 -36Z" fill="#56643E" stroke="#262C1A" stroke-width="6" stroke-linejoin="round"/><path d="M68 -136 L140 -136 L176 -98 L68 -98Z" fill="#A8C4D8" stroke="#262C1A" stroke-width="4"/>' +
    '<rect x="196" y="-70" width="20" height="16" rx="3" fill="#FFE7A0"/>' +
    [-150, -50, 150].map(x => '<circle cx="' + x + '" cy="-26" r="30" fill="#1B1B1E" stroke="#3A3A40" stroke-width="6"/><circle cx="' + x + '" cy="-26" r="10" fill="#6A6A72"/>').join('');
}
// ---------- nedjem helpers (176.json): a generic gilded anthropoid coffin (no real likeness: gold face, dark striped wig, collar bands, a pair of wings and a column of simple marks). Base centre 0,0, about 190 wide and 560 tall (outline tutCoffinPath). g = id of a gold gradient. opt.dash = dashed outline only; opt.fill / opt.ink override colours
function ndCoffin(g, opt) {
  opt = opt || {};
  const P = tutCoffinPath();
  if (opt.dash) return '<path d="' + P + '" fill="none" stroke="' + (opt.ink || "#F0C75A") + '" stroke-width="7" stroke-dasharray="20 14" stroke-linejoin="round"/>';
  const F = opt.fill || "url(#" + g + ")", INK = opt.ink || "#7A5210", W = "#1E2A55", T = "#3FA9A0", R = "#C8502E", B = "#2A4A9A";
  let wig = "";
  for (let k = 0; k < 7; k++) { const y = -456 + k * 12; wig += '<path d="M-86 ' + y + ' L-50 ' + (y + 2) + ' M50 ' + (y + 2) + ' L86 ' + y + '" stroke="#F0C75A" stroke-width="4" opacity=".75"/>'; }
  let col = "";
  for (let k = 0; k < 6; k++) { const y = -246 + k * 30; col += ['<circle cx="0" cy="' + (y + 10) + '" r="7" fill="none" stroke="' + INK + '" stroke-width="3"/>', '<path d="M-8 ' + (y + 4) + ' L8 ' + (y + 4) + ' M-8 ' + (y + 14) + ' L8 ' + (y + 14) + '" stroke="' + INK + '" stroke-width="3"/>', '<path d="M-8 ' + (y + 16) + ' Q0 ' + y + ' 8 ' + (y + 16) + '" stroke="' + INK + '" stroke-width="3" fill="none"/>'][k % 3]; }
  let wing = "";
  for (let k = 0; k < 4; k++) wing += '<path d="M' + (-10 - k * 18) + ' ' + (-292 + k * 2) + ' L' + (-16 - k * 18) + ' ' + (-270 + k * 3) + ' M' + (10 + k * 18) + ' ' + (-292 + k * 2) + ' L' + (16 + k * 18) + ' ' + (-270 + k * 3) + '" stroke="' + (k % 2 ? T : B) + '" stroke-width="6"/>';
  return '<path d="' + P + '" fill="' + F + '" stroke="' + INK + '" stroke-width="6" stroke-linejoin="round"/>' +
    '<path d="M-82 -470 Q-88 -548 0 -552 Q88 -548 82 -470 L90 -384 L54 -384 L50 -440 L-50 -440 L-54 -384 L-90 -384Z" fill="' + W + '" stroke="' + INK + '" stroke-width="5" stroke-linejoin="round"/>' + wig +
    '<ellipse cx="0" cy="-468" rx="44" ry="54" fill="#FFE7A0" stroke="' + INK + '" stroke-width="5"/>' +
    '<path d="M-34 -482 Q-20 -492 -6 -482 Q-20 -474 -34 -482Z M6 -482 Q20 -492 34 -482 Q20 -474 6 -482Z" fill="#FFFFFF" stroke="#1B120C" stroke-width="3"/><circle cx="-20" cy="-482" r="5" fill="#1B120C"/><circle cx="20" cy="-482" r="5" fill="#1B120C"/>' +
    '<path d="M-36 -498 Q-20 -506 -4 -498 M4 -498 Q20 -506 36 -498" stroke="#1B120C" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M0 -476 L-5 -456 L5 -456" stroke="' + INK + '" stroke-width="3" fill="none"/><path d="M-12 -440 Q0 -434 12 -440" stroke="#B0582A" stroke-width="4" fill="none" stroke-linecap="round"/>' +
    [0, 1, 2].map(k => '<path d="M' + (-88 + k * 3) + ' ' + (-378 + k * 13) + ' Q0 ' + (-316 + k * 13) + ' ' + (88 - k * 3) + ' ' + (-378 + k * 13) + '" stroke="' + [T, R, B][k] + '" stroke-width="11" fill="none"/>').join("") +
    '<path d="M0 -296 Q-50 -320 -90 -290 L-86 -262 Q-46 -284 0 -270 Q46 -284 86 -262 L90 -290 Q50 -320 0 -296Z" fill="' + F + '" stroke="' + INK + '" stroke-width="4" stroke-linejoin="round"/>' + wing +
    '<rect x="-16" y="-252" width="32" height="186" rx="4" fill="#FFF0B8" stroke="' + INK + '" stroke-width="4"/>' + col +
    '<path d="M-90 -200 L-22 -200 M22 -200 L90 -200 M-88 -140 L-22 -140 M22 -140 L88 -140" stroke="' + INK + '" stroke-width="4" opacity=".8"/>' +
    '<path d="M-70 -60 L70 -60" stroke="' + INK + '" stroke-width="5"/><path d="M-30 -536 Q-10 -556 30 -546 M-70 -250 Q-80 -170 -70 -90" stroke="#FFF6D2" stroke-width="6" fill="none" opacity=".6" stroke-linecap="round"/>';
}
// wooden shipping crate, bottom centre 0,0, w wide, h tall, with a dashed coffin outline stencilled on the front
function ndCrate(w, h) {
  return '<rect x="' + (-w / 2) + '" y="' + (-h) + '" width="' + w + '" height="' + h + '" rx="6" fill="#B07A44" stroke="#4A2A12" stroke-width="6"/>' +
    '<path d="M' + (-w / 2) + ' ' + (-h) + ' L' + (w / 2) + ' 0 M' + (w / 2) + ' ' + (-h) + ' L' + (-w / 2) + ' 0" stroke="#7A4E24" stroke-width="8" opacity=".7"/>' +
    '<rect x="' + (-w / 2) + '" y="' + (-h) + '" width="' + w + '" height="' + h + '" rx="6" fill="none" stroke="#4A2A12" stroke-width="6"/>' +
    '<path d="M' + (-w / 2 + 6) + ' ' + (-h / 2) + ' L' + (w / 2 - 6) + ' ' + (-h / 2) + '" stroke="#4A2A12" stroke-width="5"/>';
}
// ---------- goldsquad helpers (166.json): a generic gold squad badge (no crown, no state emblem, no real insignia), a gold nugget, a bicycle and a mine headframe
// gold nugget, centre 0,0, about 80 wide; g = id of a gold gradient
function gsNugget(g) {
  return '<path d="M-38 6 Q-44 -14 -26 -26 Q-14 -40 4 -34 Q22 -42 34 -26 Q46 -10 38 10 Q32 30 10 32 Q-8 40 -24 30 Q-40 24 -38 6Z" fill="url(#' + g + ')" stroke="#7A5210" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M-20 -14 Q-10 -22 2 -18 M10 -4 Q20 -10 26 0 M-14 14 Q-4 20 8 16" stroke="#B07D22" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="-12" cy="-16" rx="10" ry="6" fill="#FFFBE6" opacity=".8"/>';
}
// round navy badge with a gold rim, GOLD SQUAD across the top, an empty centre socket (nugget in class gsnug) and a 1907 ribbon (year text in class gsyr); centre 0,0, radius 150; g = gold gradient id
function gsBadge(g, nugget) {
  let dots = ""; for (let k = 0; k < 28; k++) { const a = k / 28 * Math.PI * 2; dots += '<circle cx="' + (122 * Math.cos(a)).toFixed(1) + '" cy="' + (122 * Math.sin(a)).toFixed(1) + '" r="4" fill="#F0C75A" opacity=".8"/>'; }
  return '<circle r="150" fill="url(#' + g + ')" stroke="#6A4A0E" stroke-width="6"/><circle r="134" fill="#1F3A68" stroke="#0E1A30" stroke-width="5"/>' + dots +
    '<text y="-72" text-anchor="middle" font-family="Inter" font-weight="900" font-size="25" letter-spacing="1" fill="#FFE7A0">GOLD SQUAD</text>' +
    '<circle class="gssock" cy="4" r="54" fill="#0E1A30" stroke="#F0C75A" stroke-width="6"/>' +
    '<g class="gsnug"' + (nugget === false ? ' opacity="0"' : '') + '><g transform="translate(0 4) scale(1.05)">' + gsNugget(g) + '</g></g>' +
    '<path d="M-128 70 L128 70 L112 92 L128 114 L-128 114 L-112 92Z" fill="#F0C75A" stroke="#6A4A0E" stroke-width="5" stroke-linejoin="round"/>' +
    '<text class="gsyr" y="106" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#1F3A68">1907</text>';
}
// a bicycle seen from the side, wheels on y 0, about 190 wide; spin = wheel angle (degrees)
function gsBike(spin, col) {
  const c = col || "#2A2A34", w = (x) => '<g transform="translate(' + x + ' -34) rotate(' + (spin || 0).toFixed(1) + ')"><circle r="34" fill="none" stroke="' + c + '" stroke-width="7"/><path d="M-34 0 L34 0 M0 -34 L0 34 M-24 -24 L24 24 M24 -24 L-24 24" stroke="' + c + '" stroke-width="2.5" opacity=".7"/></g>';
  return w(-62) + w(62) + '<path d="M-62 -34 L-20 -34 L22 -86 L-30 -86 Z M-20 -34 L-40 -100 M62 -34 L40 -104 L22 -86 M40 -104 L54 -112" stroke="' + c + '" stroke-width="7" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M-54 -102 L-26 -102" stroke="' + c + '" stroke-width="9" stroke-linecap="round"/>';
}
// a faceless rider on a bicycle, seen from the side, facing right; wheels on y 0; t = pedal phase
function gsRider(t, col) {
  const c = col || "#1E1A24", a = Math.sin(t || 0) * 14;
  return gsBike((t || 0) * 60, "#2A2630") +
    '<path d="M-36 -104 L-6 -170" stroke="' + c + '" stroke-width="22" stroke-linecap="round"/><path d="M-12 -158 L36 -108" stroke="' + c + '" stroke-width="10" stroke-linecap="round"/>' +
    '<path d="M-36 -104 L' + (-2 + a).toFixed(1) + ' -70 L' + (-10 + a).toFixed(1) + ' -40" stroke="' + c + '" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M-36 -104 L' + (-2 - a).toFixed(1) + ' -66 L' + (-6 - a).toFixed(1) + ' -36" stroke="' + c + '" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>' +
    '<circle cx="0" cy="-190" r="18" fill="' + c + '"/><path d="M-30 -200 Q0 -194 30 -200 Q22 -206 16 -206 Q14 -224 0 -224 Q-14 -224 -16 -206 Q-22 -206 -30 -200Z" fill="#3A3028"/>';
}
// a mine headframe (poppet head) with its wheel, base centre 0,0, about 150 tall
function gsHeadframe() {
  return '<path d="M-44 0 L-14 -140 M44 0 L14 -140 M-34 -46 L34 -46 M-24 -92 L24 -92 M-40 -20 L28 -80 M40 -20 L-28 -80" stroke="#4A3A2A" stroke-width="8" stroke-linecap="round"/>' +
    '<circle cy="-146" r="20" fill="none" stroke="#2A2018" stroke-width="7"/><circle cy="-146" r="5" fill="#2A2018"/><path d="M-60 0 L60 0" stroke="#3A2A1A" stroke-width="8" stroke-linecap="round"/>';
}
// a clump of thick bush, base centre 0,0, about 200 wide
function gsBush(k) {
  const c = ["#4A6A2A", "#56782E", "#3E5A24"];
  return '<ellipse cx="-60" cy="-40" rx="64" ry="46" fill="' + c[k % 3] + '"/><ellipse cx="10" cy="-70" rx="74" ry="56" fill="' + c[(k + 1) % 3] + '"/><ellipse cx="70" cy="-36" rx="60" ry="42" fill="' + c[(k + 2) % 3] + '"/>' +
    '<path d="M-90 -40 l10 -12 M-20 -90 l8 -14 M40 -80 l10 -12 M80 -40 l12 -10" stroke="#2E4418" stroke-width="5" stroke-linecap="round"/>';
}


function rdDull(id) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D9CDA6"/><stop offset=".5" stop-color="#A8956A"/><stop offset="1" stop-color="#6A5C3E"/></linearGradient>'; }
function rdRock(gold, dull, k, seed) { // reeddoor (169.json): the Reed rock, centre 0,0, about 80k wide; class rdd is the dull crust (fade it to show the gold)
  return '<g class="rdgold">' + pgNugget(gold, k, seed || 2) + '</g><g class="rdd">' + pgNugget(dull, k, seed || 2) + '</g>';
}
function rdDoor(w, h, open) { // farmhouse doorway, base centre 0,0, w wide, h tall; the plank leaf swings out to the right when open
  const x0 = -w / 2, x1 = w / 2, y0 = -h;
  let s = '<rect x="' + x0 + '" y="' + y0 + '" width="' + w + '" height="' + h + '" fill="#9CC8EC"/><path d="M' + x0 + ' ' + (-h * .3) + ' Q0 ' + (-h * .36) + ' ' + x1 + ' ' + (-h * .28) + ' L' + x1 + ' 0 L' + x0 + ' 0Z" fill="#7BAE5A"/>' +
    '<rect x="' + x0 + '" y="' + y0 + '" width="' + w + '" height="' + h + '" fill="none" stroke="#6A4424" stroke-width="' + (w * .08).toFixed(1) + '"/>';
  if (open) { const lw = w * .42; s += '<path d="M' + x1 + ' ' + y0 + ' L' + (x1 + lw) + ' ' + (y0 - h * .06) + ' L' + (x1 + lw) + ' ' + (h * .1) + ' L' + x1 + ' 0Z" fill="#9A6A3C" stroke="#4A2E16" stroke-width="5" stroke-linejoin="round"/>' + [1, 2, 3].map(k => '<path d="M' + (x1 + lw * k / 4) + ' ' + (y0 - h * .015 * k) + ' L' + (x1 + lw * k / 4) + ' ' + (h * .025 * k) + '" stroke="#6E4622" stroke-width="4"/>').join("") + '<circle cx="' + (x1 + lw * .86) + '" cy="' + (-h * .48) + '" r="' + (w * .035).toFixed(1) + '" fill="#2A1A0C"/>'; }
  return s;
}
function rdStar(x, y, r) { return '<path transform="translate(' + x + ' ' + y + ')" d="M0 -' + r + ' L' + r * .25 + ' -' + r * .25 + ' L' + r + ' 0 L' + r * .25 + ' ' + r * .25 + ' L0 ' + r + ' L-' + r * .25 + ' ' + r * .25 + ' L-' + r + ' 0 L-' + r * .25 + ' -' + r * .25 + 'Z" fill="#FFF6C8"/>'; }

function kgBar(G, C, k, cls) { // generic gold bar in 3/4 view, centre 0,0, about 200 wide, 76 tall; cls: a hidden copper layer (class cls) the scene fades in to show gilded copper under a torn gold skin (187.json)
  k = k || 1;
  const top = 'M-64 -34 L64 -34 L80 -10 L-80 -10 Z', front = 'M-80 -10 L80 -10 L100 40 L-100 40 Z';
  return '<g transform="scale(' + k + ')"><ellipse cx="0" cy="44" rx="104" ry="10" fill="#000000" opacity=".28"/>' +
    '<path d="' + top + '" fill="#FFF0B8" stroke="#8A5E12" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="' + front + '" fill="url(#' + G + ')" stroke="#8A5E12" stroke-width="4" stroke-linejoin="round"/>' +
    '<path d="M-58 -22 L-6 -22" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".6"/>' +
    '<text x="0" y="24" text-anchor="middle" font-family="Inter" font-weight="900" font-size="24" fill="#8A5E12" opacity=".75">999.9</text>' +
    (cls ? '<g class="' + cls + '" opacity="0"><path d="' + front + '" fill="url(#' + C + ')" stroke="#6A2E14" stroke-width="4" stroke-linejoin="round"/><path d="' + top + '" fill="#F2A072" stroke="#6A2E14" stroke-width="4" stroke-linejoin="round"/>' +
      '<path d="M-80 -10 L-40 -10 L-52 4 L-34 14 L-60 22 L-90 16 Z" fill="url(#' + G + ')" stroke="#8A5E12" stroke-width="3" stroke-linejoin="round"/>' +
      '<path d="M80 -10 L34 -10 L46 6 L28 18 L56 30 L96 30 Z" fill="url(#' + G + ')" stroke="#8A5E12" stroke-width="3" stroke-linejoin="round"/>' +
      '<path d="M-64 -34 L-20 -34 L-34 -22 L-72 -20 Z" fill="#FFF0B8" stroke="#8A5E12" stroke-width="3" stroke-linejoin="round"/>' +
      '<path d="M-30 6 L30 6" stroke="#FFD2A8" stroke-width="5" stroke-linecap="round" opacity=".7"/>' +
      '<text x="0" y="30" text-anchor="middle" font-family="Inter" font-weight="900" font-size="20" fill="#5A2410" opacity=".8">Cu</text></g>' : '') + '</g>';
}
function kgCopperGrad(id) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F7B27A"/><stop offset=".5" stop-color="#C8693A"/><stop offset="1" stop-color="#7A3A1C"/></linearGradient>'; }
function prop(type, label) {
  const lab = label ? `<text x="200" y="380" text-anchor="middle" font-family="Inter" font-weight="800" font-size="40" fill="#F7F1E3">${label}</text>` : "";
  const P = {
    necklace: `<path d="M60 60 Q200 330 340 60" stroke="#F0C75A" stroke-width="16" fill="none"/><path d="M60 60 Q200 330 340 60" stroke="#FFF2C4" stroke-width="4" fill="none" stroke-dasharray="2 22"/><path d="M200 230 l40 50 l-40 50 l-40 -50z" fill="#F0C75A" stroke="#A8761C" stroke-width="5"/><circle cx="200" cy="280" r="16" fill="#D94A5A"/>`,
    phone: `<rect x="110" y="10" width="180" height="340" rx="28" fill="#1B1E24" stroke="#5A606C" stroke-width="6"/><rect x="124" y="30" width="152" height="300" rx="14" fill="#0E1626"/><rect x="176" y="40" width="48" height="10" rx="5" fill="#2A2E36"/>` + [0, 1, 2, 3].map(r => [0, 1, 2].map(c => `<rect x="${140 + c * 42}" y="${80 + r * 54}" width="30" height="30" rx="8" fill="${["#E5533B", "#3E8FE0", "#3FBF7F", "#F0C75A", "#9A6AE0", "#E58A3B"][(r * 3 + c) % 6]}" opacity=".9"/>`).join("")).join("") + `<text x="200" y="312" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="#F0D48A">${label || ""}</text>`,
    scale: `<path d="M200 40 L200 300 M120 330 L280 330" stroke="#C9A24B" stroke-width="14" stroke-linecap="round"/><path d="M60 110 L340 90" stroke="#C9A24B" stroke-width="10"/><path d="M60 110 L20 220 L100 220Z M340 90 L300 200 L380 200Z" fill="none" stroke="#C9A24B" stroke-width="6"/><ellipse cx="60" cy="222" rx="54" ry="12" fill="#C9A24B"/><ellipse cx="340" cy="202" rx="54" ry="12" fill="#C9A24B"/>`,
    receipt: `<path d="M90 20 L310 20 L310 340 L285 320 L260 340 L235 320 L210 340 L185 320 L160 340 L135 320 L110 340 L90 320Z" fill="#F7F1E3"/>` + [70, 110, 150, 190, 230].map((y, i) => `<rect x="120" y="${y}" width="${[150, 110, 130, 90, 160][i]}" height="14" rx="7" fill="#B7AD98"/>`).join("") + `<rect x="120" y="270" width="160" height="22" rx="8" fill="#C9A24B"/>`,
    coins: Array.from({ length: 7 }, (_, i) => `<ellipse cx="200" cy="${300 - i * 30}" rx="110" ry="30" fill="#B07D22"/><ellipse cx="200" cy="${292 - i * 30}" rx="110" ry="30" fill="#F0C75A" stroke="#A8761C" stroke-width="4"/>`).join(""),
    magnifier: (() => {
      const t = String(label || "").trim(), fit = t && t.length <= 8;
      const fs = fit ? Math.min(64, Math.round(176 / (0.64 * t.length))) : 0;
      return `<defs><radialGradient id="lens" cx=".38" cy=".34" r=".7"><stop offset="0" stop-color="#FFF7D6" stop-opacity=".22"/><stop offset=".6" stop-color="#FFFFFF" stop-opacity=".06"/><stop offset="1" stop-color="#F0D48A" stop-opacity=".16"/></radialGradient></defs>` +
        `<path d="M250 230 L340 330" stroke="#7A5514" stroke-width="40" stroke-linecap="round"/><path d="M250 230 L340 330" stroke="#C9A24B" stroke-width="30" stroke-linecap="round"/>` +
        `<circle cx="170" cy="150" r="110" fill="url(#lens)" stroke="#C9A24B" stroke-width="20"/><circle cx="170" cy="150" r="100" fill="none" stroke="#FFF2C4" stroke-width="3" opacity=".5"/>` +
        (fit ? `<text x="170" y="${150 + fs * .36}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="${fs}" fill="#F0D48A" stroke="#3A2A0C" stroke-width="3" paint-order="stroke">${propEsc(t)}</text>` : "") +
        `<path d="M104 112 Q122 74 166 66" stroke="#FFF7D6" stroke-width="10" fill="none" stroke-linecap="round" opacity=".55"/>`;
    })(),
    pyrite: `<defs><linearGradient id="ppt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6EDB4"/><stop offset="1" stop-color="#D9C46A"/></linearGradient><linearGradient id="ppl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D8C268"/><stop offset="1" stop-color="#9C8838"/></linearGradient><linearGradient id="ppr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B8A24C"/><stop offset="1" stop-color="#6E5E22"/></linearGradient><radialGradient id="ppg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".5"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="220" r="190" fill="url(#ppg)"/><g transform="translate(110 230)"><path d="M0 -31.0 L62 0 L0 31.0 L-62 0Z" fill="url(#ppt)" stroke="#4A3C10" stroke-width="7" stroke-linejoin="round"/><path d="M-62 0 L0 31.0 L0 93.0 L-62 62Z" fill="url(#ppl)" stroke="#4A3C10" stroke-width="7" stroke-linejoin="round"/><path d="M62 0 L0 31.0 L0 93.0 L62 62Z" fill="url(#ppr)" stroke="#4A3C10" stroke-width="7" stroke-linejoin="round"/><path d="M-62 12.4 L0 43.4 L62 12.4" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-62 24.8 L0 55.8 L62 24.8" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-62 37.2 L0 68.2 L62 37.2" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-62 49.6 L0 80.6 L62 49.6" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-34.1 -3.1 L-6.2 -17.4" stroke="#FFFFFF" stroke-opacity=".75" stroke-width="9" stroke-linecap="round"/></g><g transform="translate(292 240)"><path d="M0 -28.0 L56 0 L0 28.0 L-56 0Z" fill="url(#ppt)" stroke="#4A3C10" stroke-width="7" stroke-linejoin="round"/><path d="M-56 0 L0 28.0 L0 84.0 L-56 56Z" fill="url(#ppl)" stroke="#4A3C10" stroke-width="7" stroke-linejoin="round"/><path d="M56 0 L0 28.0 L0 84.0 L56 56Z" fill="url(#ppr)" stroke="#4A3C10" stroke-width="7" stroke-linejoin="round"/><path d="M-56 11.2 L0 39.2 L56 11.2" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-56 22.4 L0 50.4 L56 22.4" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-56 33.6 L0 61.6 L56 33.6" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-56 44.8 L0 72.8 L56 44.8" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-30.8 -2.8 L-5.6 -15.7" stroke="#FFFFFF" stroke-opacity=".75" stroke-width="9" stroke-linecap="round"/></g><g transform="translate(200 140)"><path d="M0 -48.0 L96 0 L0 48.0 L-96 0Z" fill="url(#ppt)" stroke="#4A3C10" stroke-width="7" stroke-linejoin="round"/><path d="M-96 0 L0 48.0 L0 144.0 L-96 96Z" fill="url(#ppl)" stroke="#4A3C10" stroke-width="7" stroke-linejoin="round"/><path d="M96 0 L0 48.0 L0 144.0 L96 96Z" fill="url(#ppr)" stroke="#4A3C10" stroke-width="7" stroke-linejoin="round"/><path d="M-96 19.2 L0 67.2 L96 19.2" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-96 38.4 L0 86.4 L96 38.4" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-96 57.6 L0 105.6 L96 57.6" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-96 76.8 L0 124.8 L96 76.8" fill="none" stroke="#4A3C10" stroke-opacity=".3" stroke-width="3"/><path d="M-52.8 -4.8 L-9.6 -26.9" stroke="#FFFFFF" stroke-opacity=".75" stroke-width="9" stroke-linecap="round"/></g>`,
    cake: `<defs><linearGradient id="pck" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4E2A17"/><stop offset=".45" stop-color="#7A4325"/><stop offset="1" stop-color="#4A2614"/></linearGradient><linearGradient id="pcl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF6C8"/><stop offset=".45" stop-color="#F7CF55"/><stop offset=".7" stop-color="#FFE9A0"/><stop offset="1" stop-color="#C08A22"/></linearGradient><radialGradient id="pcg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".55"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="200" r="190" fill="url(#pcg)"/><ellipse cx="200" cy="338" rx="180" ry="32" fill="#E9E4DA"/><ellipse cx="200" cy="330" rx="156" ry="24" fill="#FFFFFF"/><path d="M75 180 L75 300 A125 28 0 0 0 325 300 L325 180Z" fill="url(#pck)"/><path d="M75 238 A125 28 0 0 0 325 238 L325 252 A125 28 0 0 1 75 252Z" fill="#F3D9B4"/><ellipse cx="200" cy="180" rx="125" ry="28" fill="#8A4E2E"/><path d="M75 180 Q84 220 96 196 Q110 236 126 204 Q142 228 158 206 Q182 240 198 206 Q222 232 238 206 Q262 236 278 204 Q298 228 310 198 Q320 220 325 180" fill="#5A2E18"/><path d="M140 140 L186 132 L206 142 L250 134 L256 168 L246 196 L254 218 L212 214 L184 222 L150 212 L158 180 L136 162Z" fill="url(#pcl)" stroke="#A8761C" stroke-width="4" stroke-linejoin="round"/><path d="M160 152 L200 170 L228 198" stroke="#FFFBE6" stroke-width="6" fill="none" opacity=".7" stroke-linecap="round"/><path d="M300 90 l6 18 l18 6 l-18 6 l-6 18 l-6 -18 l-18 -6 l18 -6z" fill="#FFF2C4"/><path d="M96 110 l4 12 l12 4 l-12 4 l-4 12 l-4 -12 l-12 -4 l12 -4z" fill="#FFF2C4"/>`,
    whitering: `<ellipse cx="200" cy="220" rx="120" ry="110" fill="none" stroke="#3A3F47" stroke-width="38"/><ellipse cx="200" cy="220" rx="120" ry="110" fill="none" stroke="#E4E8EE" stroke-width="30"/><ellipse cx="200" cy="220" rx="120" ry="110" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-dasharray="4 30"/><path d="M200 70 l40 40 l-40 40 l-40 -40z" fill="#E8F4FF" stroke="#9BB8D6" stroke-width="5"/>`,
    softring: `<defs><linearGradient id="psrg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient></defs><g class="srband"><ellipse cx="200" cy="220" rx="120" ry="110" fill="none" stroke="#5E3F0A" stroke-width="40"/><ellipse cx="200" cy="220" rx="120" ry="110" fill="none" stroke="url(#psrg)" stroke-width="30"/><path d="M110 150 A120 110 0 0 1 230 112" fill="none" stroke="#FFF6D6" stroke-width="7" stroke-linecap="round" opacity=".85"/></g><g class="srtag" opacity="0"><rect x="135" y="16" width="130" height="70" rx="18" fill="#1B120C" stroke="#F0C75A" stroke-width="5"/><text x="200" y="66" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#FFE7A0">24K</text></g>`,
    itchring: `<defs><linearGradient id="picw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#D5DBE4"/><stop offset="1" stop-color="#8E98A6"/></linearGradient><linearGradient id="pics" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#D99A6C"/><stop offset=".5" stop-color="#F3C9A0"/><stop offset="1" stop-color="#D99A6C"/></linearGradient><radialGradient id="pich" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#EAF4FF" stop-opacity=".85"/><stop offset="1" stop-color="#9CC4FF" stop-opacity="0"/></radialGradient><radialGradient id="picr" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#E5534B" stop-opacity=".8"/><stop offset="1" stop-color="#E5534B" stop-opacity="0"/></radialGradient></defs>` +
      `<ellipse class="icglow" cx="200" cy="230" rx="190" ry="180" fill="url(#pich)" opacity=".5"/>` +
      `<g class="icfinger"><rect x="138" y="40" width="124" height="400" rx="62" fill="url(#pics)" stroke="#8A5A3C" stroke-width="6"/><ellipse cx="200" cy="96" rx="40" ry="46" fill="#F8DCC6" stroke="#8A5A3C" stroke-width="4"/><path d="M170 170 Q200 180 230 170 M172 196 Q200 204 228 196" stroke="#B8794E" stroke-width="4" fill="none" stroke-linecap="round"/>` +
      `<ellipse class="icrash" cx="200" cy="252" rx="110" ry="80" fill="url(#picr)" opacity="0"/>` +
      `<path d="M124 226 Q200 246 276 226 L276 276 Q200 296 124 276Z" fill="url(#picw)" stroke="#3A3F47" stroke-width="6" stroke-linejoin="round"/><path d="M140 240 Q200 256 260 240" stroke="#FFFFFF" stroke-width="7" fill="none" stroke-linecap="round" opacity=".85"/>` +
      `<path d="M200 196 l26 26 l-26 26 l-26 -26z" fill="#E8F4FF" stroke="#9BB8D6" stroke-width="5"/></g>` +
      `<g class="icmarks" opacity="0">` + [[92, 210, -30], [308, 210, 30], [86, 296, 20], [314, 296, -20], [120, 340, 0], [280, 340, 0]].map(([x, y, r]) => `<path transform="translate(${x} ${y}) rotate(${r})" d="M-22 6 L-11 -7 L0 6 L11 -7 L22 6" stroke="#E5534B" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`).join("") + `</g>` +
      `<g class="icau" opacity="0"><circle cx="70" cy="70" r="52" fill="#F0C75A" stroke="#7A5210" stroke-width="6"/><text x="70" y="86" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#5A3A06">Au</text><circle cx="110" cy="108" r="24" fill="#3FA86A" stroke="#FFFFFF" stroke-width="4"/><path d="M99 108 L107 117 L122 100" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>` +
      `<g class="icni" opacity="0"><rect x="270" y="40" width="120" height="80" rx="18" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="330" y="96" text-anchor="middle" font-family="Inter" font-weight="900" font-size="48" fill="#FFFFFF">Ni?</text></g>`,
    smudgering: `<defs><linearGradient id="psmg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="psms" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#D99A6C"/><stop offset=".5" stop-color="#F3C9A0"/><stop offset="1" stop-color="#D99A6C"/></linearGradient><radialGradient id="psmh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient><radialGradient id="psmk" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#1A1A1E" stop-opacity=".9"/><stop offset=".65" stop-color="#2A2A30" stop-opacity=".6"/><stop offset="1" stop-color="#2A2A30" stop-opacity="0"/></radialGradient><clipPath id="psmc"><circle cx="300" cy="316" r="72"/></clipPath></defs>` +
      `<ellipse class="smglow" cx="200" cy="230" rx="190" ry="180" fill="url(#psmh)" opacity=".5"/>` +
      `<g class="smfinger"><rect x="138" y="40" width="124" height="400" rx="62" fill="url(#psms)" stroke="#8A5A3C" stroke-width="6"/><ellipse cx="200" cy="96" rx="40" ry="46" fill="#F8DCC6" stroke="#8A5A3C" stroke-width="4"/><path d="M170 170 Q200 180 230 170 M172 196 Q200 204 228 196" stroke="#B8794E" stroke-width="4" fill="none" stroke-linecap="round"/>` +
      `<ellipse class="smsmudge" cx="200" cy="254" rx="70" ry="34" fill="url(#psmk)" opacity="0"/>` +
      `<g class="smband"><path d="M124 226 Q200 246 276 226 L276 276 Q200 296 124 276Z" fill="url(#psmg)" stroke="#7A5512" stroke-width="6" stroke-linejoin="round"/><path d="M140 240 Q200 256 260 240" stroke="#FFF6D6" stroke-width="7" fill="none" stroke-linecap="round" opacity=".85"/></g></g>` +
      `<g class="smdirt" opacity="0"><rect x="276" y="110" width="124" height="76" rx="18" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="338" y="162" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#1B120C">Dirt?</text><path class="smx" d="M292 122 L384 174 M384 122 L292 174" stroke="#E5534B" stroke-width="12" stroke-linecap="round" opacity="0"/></g>` +
      `<g class="smlens" opacity="0"><path d="M352 368 L392 408" stroke="#7A5512" stroke-width="22" stroke-linecap="round"/><circle cx="300" cy="316" r="76" fill="#F3C9A0"/><g clip-path="url(#psmc)">` + [[262, 290, 9], [296, 276, 7], [330, 300, 10], [280, 330, 8], [318, 340, 9], [250, 318, 6], [344, 334, 6], [300, 306, 11], [272, 358, 7], [322, 368, 6], [292, 246, 6], [356, 280, 7]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#1A1A1E"/><circle cx="${x - r * .35}" cy="${y - r * .35}" r="${(r * .28).toFixed(1)}" fill="#F0C75A"/>`).join("") + `</g><circle cx="300" cy="316" r="76" fill="none" stroke="#C9A24B" stroke-width="14"/><path d="M252 282 Q266 256 296 250" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round" opacity=".6"/></g>`,
    tinydot: `<defs><linearGradient id="ptdg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="ptds" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#D99A6C"/><stop offset=".5" stop-color="#F3C9A0"/><stop offset="1" stop-color="#D99A6C"/></linearGradient><radialGradient id="ptdh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><radialGradient id="ptdl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".3"/><stop offset="1" stop-color="#CFE4FF" stop-opacity=".08"/></radialGradient><clipPath id="ptdc"><circle cx="200" cy="170" r="92"/></clipPath></defs>` +
      `<g class="tdfinger"><rect x="120" y="190" width="160" height="300" rx="80" fill="url(#ptds)" stroke="#8A5A3C" stroke-width="6"/><path d="M150 262 Q200 236 250 262 M158 292 Q200 268 242 292 M166 322 Q200 302 234 322" stroke="#C88A60" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/></g>` +
      `<circle class="tdglow" cx="200" cy="232" r="40" fill="url(#ptdh)" opacity=".6"/>` +
      `<g class="tddot"><circle cx="200" cy="232" r="8" fill="#8A5E12"/><circle cx="200" cy="232" r="7" fill="url(#ptdg)"/><circle cx="198" cy="230" r="2" fill="#FFFFFF"/></g>` +
      `<g class="tdpep" opacity="0"><circle cx="246" cy="236" r="11" fill="#2A1E16" stroke="#120C08" stroke-width="2"/><path d="M239 231 Q246 226 252 233 M240 240 Q247 236 253 242" stroke="#4A3A2A" stroke-width="2" fill="none"/></g>` +
      `<g class="tdcall" opacity="0"><circle cx="200" cy="232" r="24" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="8 6"/><path d="M182 214 L120 120" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/><rect x="10" y="56" width="220" height="72" rx="36" fill="#F0C75A" stroke="#1B120C" stroke-width="5"/><text class="tdcalltxt" x="120" y="105" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#1B120C">2.96 mm</text></g>` +
      `<g class="tdpeptag" opacity="0"><rect x="8" y="300" width="166" height="54" rx="27" fill="#FFFFFF" stroke="#1B120C" stroke-width="4"/><text x="91" y="336" text-anchor="middle" font-family="Inter" font-weight="900" font-size="26" fill="#1B120C">peppercorn</text></g>` +
      `<g class="tdlens" opacity="0"><g clip-path="url(#ptdc)"><g class="tdzoom"><circle cx="200" cy="170" r="92" fill="url(#ptdg)"/><circle cx="200" cy="170" r="82" fill="none" stroke="#B07D22" stroke-width="5"/>` +
      `<path d="M150 150 Q140 110 160 100 M162 128 Q160 92 186 88 M196 122 Q204 84 226 96 M226 132 Q252 104 252 130 M240 152 Q264 140 256 170 M152 170 Q132 160 140 184" stroke="#8A5E12" stroke-width="7" fill="none" stroke-linecap="round"/>` +
      `<ellipse cx="200" cy="178" rx="46" ry="54" fill="#F6D57A" stroke="#8A5E12" stroke-width="5"/><ellipse cx="183" cy="168" rx="6" ry="8" fill="#5E3F0A"/><ellipse cx="217" cy="168" rx="6" ry="8" fill="#5E3F0A"/>` +
      `<path d="M176 156 Q184 150 192 156 M208 156 Q216 150 224 156" stroke="#8A5E12" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="200" cy="206" rx="20" ry="10" fill="#5E3F0A"/><path d="M188 206 Q186 232 200 234 Q214 232 212 206Z" fill="#E86A7A" stroke="#8A2A3A" stroke-width="3"/></g></g>` +
      `<circle cx="200" cy="170" r="92" fill="url(#ptdl)"/><circle cx="200" cy="170" r="98" fill="none" stroke="#2A2E36" stroke-width="14"/><circle cx="200" cy="170" r="98" fill="none" stroke="#8E98A6" stroke-width="6"/><rect x="262" y="246" width="110" height="34" rx="15" transform="rotate(45 262 246)" fill="#5A3A1C" stroke="#2A1A0C" stroke-width="5"/><path d="M140 120 A80 80 0 0 1 196 86" stroke="#FFFFFF" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/></g>`,
    springbangle: (() => {
      const cx = 200, cy = 215, rx = 150, ry = 96, w = 40; let d = "";
      for (let k = 0; k <= 720; k++) { const t = k / 720 * Math.PI * 2, x = cx + rx * Math.cos(t), y = cy + ry * Math.sin(t), nx = Math.cos(t) / rx, ny = Math.sin(t) / ry, L = Math.hypot(nx, ny) || 1, o = w * .27 * Math.sin(56 * t); d += (k ? "L" : "M") + (x + nx / L * o).toFixed(1) + " " + (y + ny / L * o).toFixed(1); }
      const E = (st, sw, op) => `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="none" stroke="${st}" stroke-width="${sw}"${op ? ` opacity="${op}"` : ""}/>`;
      return `<defs><linearGradient id="psbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="psbh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><radialGradient id="psbb" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#6FC3FF" stop-opacity=".85"/><stop offset="1" stop-color="#3E8FD8" stop-opacity="0"/></radialGradient><clipPath id="psbclip"><rect class="sbscan" x="150" y="0" width="100" height="400"/></clipPath></defs>` +
        `<ellipse class="sbglow" cx="200" cy="215" rx="198" ry="160" fill="url(#psbh)" opacity=".5"/><ellipse class="sbblue" cx="200" cy="215" rx="198" ry="160" fill="url(#psbb)" opacity="0"/>` +
        `<g class="sbband"><g class="sbgold">${E("#5E3F0A", w + 10)}${E("url(#psbg)", w)}<ellipse cx="${cx}" cy="${cy + 7}" rx="${rx - 13}" ry="${ry - 13}" fill="none" stroke="#8A5E12" stroke-width="6" opacity=".55"/><path d="M${cx - rx * .78} ${cy - ry * .62} A${rx} ${ry} 0 0 1 ${cx + rx * .2} ${cy - ry * .98}" fill="none" stroke="#FFF6D6" stroke-width="8" stroke-linecap="round" opacity=".85"/></g>` +
        `<g clip-path="url(#psbclip)"><g class="sbx">${E("#0B2340", w + 10)}${E("#3E8FD8", w, ".85")}${E("#9FD4FF", w * .62, ".35")}<path d="${d}Z" fill="none" stroke="#2A3340" stroke-width="8" stroke-linejoin="round"/><path d="${d}Z" fill="none" stroke="#E4EBF2" stroke-width="4" stroke-linejoin="round"/></g></g></g>` +
        `<rect class="sbline" x="246" y="70" width="8" height="300" rx="4" fill="#BFE6FF" opacity=".9"/>` +
        `<g class="sbsteel" opacity="0"><rect x="226" y="18" width="168" height="66" rx="33" fill="#9AA3B0" stroke="#FFFFFF" stroke-width="5"/><text x="310" y="63" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#1B120C">STEEL</text></g>` +
        `<g class="sblegal" opacity="0"><rect x="10" y="330" width="176" height="64" rx="32" fill="#3FA86A" stroke="#FFFFFF" stroke-width="5"/><text x="98" y="374" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#FFFFFF">LEGAL</text></g>`;
    })(),
    krugerscale: (() => {
      // hook prop (123.json): a digital kitchen scale and a generic gold coin marked 1 OZ (no springbok, no portrait), visible from frame 1; the coin drops onto the platform on drop_cue and the LCD (.kplcd) rolls up to 33.93 g, landing on more_cue; a red "MORE THAN 1 OZ" tag pops on more_cue; a green "BY DESIGN" tag on ok_cue
      let dots = ""; for (let k = 0; k < 30; k++) { const a = k / 30 * Math.PI * 2; dots += `<circle cx="${(Math.cos(a) * 78).toFixed(1)}" cy="${(Math.sin(a) * 78).toFixed(1)}" r="2.6" fill="#B07D22"/>`; }
      return `<defs><linearGradient id="pkrg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pkrt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9EEF4"/><stop offset=".55" stop-color="#B9C3CF"/><stop offset="1" stop-color="#7C8794"/></linearGradient><radialGradient id="pkrh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="kpglow" cx="200" cy="170" rx="190" ry="170" fill="url(#pkrh)" opacity=".5"/>` +
        `<rect x="38" y="270" width="340" height="110" rx="26" fill="#000000" opacity=".4"/><rect x="28" y="258" width="344" height="110" rx="26" fill="#2A2E36" stroke="#4A5260" stroke-width="5"/>` +
        `<rect x="44" y="238" width="312" height="24" rx="12" fill="url(#pkrt)" stroke="#5A6472" stroke-width="4"/>` +
        `<rect x="84" y="284" width="232" height="62" rx="12" fill="#12261B" stroke="#0A140E" stroke-width="5"/><text class="kplcd" x="200" y="330" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#8CFFB0">0.00 g</text>` +
        `<g class="kpcoin"><circle cx="5" cy="6" r="92" fill="#3E2A08"/><circle r="92" fill="#8A5E12"/><circle r="85" fill="url(#pkrg)"/><circle r="68" fill="none" stroke="#B07D22" stroke-width="3.5"/>${dots}<text y="14" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#7A5514">1 OZ</text><path d="M-55 -40 A68 68 0 0 1 4 -68" fill="none" stroke="#FFF6D6" stroke-width="7" stroke-linecap="round" opacity=".8"/></g>` +
        `<g class="kpmore" opacity="0"><rect x="40" y="6" width="320" height="58" rx="29" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="46" text-anchor="middle" font-family="Inter" font-weight="900" font-size="29" fill="#FFFFFF">MORE THAN 1 OZ</text></g>` +
        `<g class="kpok" opacity="0"><rect x="70" y="6" width="260" height="58" rx="29" fill="#3FA86A" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="46" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#FFFFFF">BY DESIGN</text></g>`;
    })(),
    touchprop: `<defs><linearGradient id="ptpg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="ptps" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#34363D"/><stop offset=".5" stop-color="#18191D"/><stop offset="1" stop-color="#0A0A0D"/></linearGradient><radialGradient id="ptph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
      // hook prop (122.json): a black touchstone on a dark bench from frame 1; on swipe_cue a gold ring slides across it and leaves a bright streak; on stone_cue the streak glints and a KARAT? tag pops
      `<rect x="12" y="206" width="330" height="150" rx="26" fill="#000000" opacity=".45"/><rect x="2" y="190" width="330" height="150" rx="26" fill="url(#ptps)" stroke="#4A4D57" stroke-width="5"/>` +
      `<path d="M26 204 L156 204" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".15"/><circle cx="90" cy="300" r="3" fill="#3A3C44"/><circle cx="300" cy="230" r="4" fill="#3A3C44"/><circle cx="220" cy="318" r="3" fill="#3A3C44"/><circle cx="290" cy="296" r="2" fill="#3A3C44"/>` +
      `<ellipse class="tpglow" cx="167" cy="265" rx="180" ry="90" fill="url(#ptph)" opacity="0"/>` +
      `<path class="tpstreak" d="M50 268 L100 262 L160 270 L220 262 L280 266" stroke="#F7CF55" stroke-width="26" stroke-linecap="round" stroke-linejoin="round" fill="none" stroke-dasharray="250 250" stroke-dashoffset="250"/>` +
      `<path class="tpshine" d="M60 260 L270 256" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="0"/>` +
      `<g class="tpring"><ellipse cx="0" cy="0" rx="62" ry="26" fill="none" stroke="#5E3F0A" stroke-width="30"/><ellipse cx="0" cy="0" rx="62" ry="26" fill="none" stroke="url(#ptpg)" stroke-width="20"/><path d="M-50 -16 A62 26 0 0 1 16 -26" fill="none" stroke="#FFF6D6" stroke-width="6" stroke-linecap="round" opacity=".85"/></g>` +
      `<g class="tpkarat" opacity="0"><rect x="87" y="60" width="160" height="66" rx="33" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="167" y="105" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">KARAT?</text></g>`,
    crowntooth: `<defs><linearGradient id="pctg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pctw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#F3EEDF"/><stop offset="1" stop-color="#D8CCAE"/></linearGradient><linearGradient id="pctm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C2475E"/><stop offset="1" stop-color="#F08AA0"/></linearGradient><radialGradient id="pcth" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="pctc"><path d="M100 146 Q94 82 140 72 Q170 66 186 86 Q200 100 214 86 Q230 66 260 72 Q306 82 300 146 L296 214 Q200 232 104 214Z"/></clipPath></defs>` +
      // hook prop (130.json): a cartoon back tooth wearing a gold crown on a strip of gum, from frame 1 (no mouth, no lips); the cap glints on crown_cue; a "40% GOLD" badge drops onto the cap on pct_cue
      `<ellipse class="ctglow" cx="200" cy="170" rx="200" ry="180" fill="url(#pcth)" opacity=".5"/>` +
      `<g class="ctall"><path d="M108 206 Q200 226 292 206 L284 306 L116 306Z" fill="url(#pctw)" stroke="#8C7A5A" stroke-width="6"/><path d="M134 236 Q136 270 132 300" stroke="#FFFFFF" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/>` +
      `<path d="M56 292 Q200 266 344 292 L344 352 Q200 378 56 352Z" fill="url(#pctm)" stroke="#8A2E40" stroke-width="6"/><path d="M90 300 Q200 284 310 300" stroke="#FFD0DA" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>` +
      `<path d="M100 146 Q94 82 140 72 Q170 66 186 86 Q200 100 214 86 Q230 66 260 72 Q306 82 300 146 L296 214 Q200 232 104 214Z" fill="#8A5E12"/><path d="M106 146 Q102 90 142 80 Q170 74 186 94 Q200 106 214 94 Q230 74 258 80 Q298 90 294 146 L290 206 Q200 222 110 206Z" fill="url(#pctg)"/>` +
      `<path d="M150 98 Q160 140 154 196 M248 98 Q240 140 246 196" stroke="#B07D22" stroke-width="5" fill="none" stroke-linecap="round" opacity=".5"/>` +
      `<g clip-path="url(#pctc)"><rect class="ctshine" x="-60" y="40" width="46" height="220" fill="#FFFFFF" opacity=".75" transform="skewX(-20)"/></g>` +
      `<path d="M124 128 Q128 98 150 92" stroke="#FFF6D6" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/></g>` +
      `<g class="ctbadge" opacity="0"><rect x="96" y="4" width="208" height="70" rx="35" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#FFFFFF">40% GOLD</text></g>`,
    platedpendant: `<defs><linearGradient id="pppg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pppp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4F1E4"/><stop offset=".5" stop-color="#D2CAA8"/><stop offset="1" stop-color="#8F866A"/></linearGradient><radialGradient id="ppph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="pppc"><ellipse cx="200" cy="222" rx="104" ry="134"/></clipPath></defs>` +
      // hook prop (121.json): a gold pendant on a lab tray from frame 1; an "18K SOLID" tag pops on solid_cue; on cut_cue a knife flash sweeps and the inside shows a pale 10K core under a thin bright skin; a red 10K tag pops on ten_cue
      `<ellipse class="ppglow" cx="200" cy="215" rx="200" ry="190" fill="url(#ppph)" opacity=".6"/>` +
      `<rect x="40" y="350" width="320" height="34" rx="12" fill="#9AA3B0" stroke="#4A5260" stroke-width="5"/>` +
      `<g class="ppall"><rect x="176" y="40" width="48" height="46" rx="16" fill="none" stroke="#5E3F0A" stroke-width="18"/><rect x="176" y="40" width="48" height="46" rx="16" fill="none" stroke="url(#pppg)" stroke-width="9"/>` +
      `<ellipse cx="200" cy="222" rx="112" ry="142" fill="#5E3F0A"/><ellipse cx="200" cy="219" rx="104" ry="134" fill="url(#pppg)"/>` +
      `<g clip-path="url(#pppc)"><g class="ppcore" opacity="0"><ellipse cx="200" cy="222" rx="91" ry="121" fill="url(#pppp)" stroke="#8A7A4A" stroke-width="3"/><text x="200" y="250" text-anchor="middle" font-family="Inter" font-weight="900" font-size="74" fill="#6E5E34" opacity=".55">10K</text></g><rect class="ppknife" x="-400" y="210" width="400" height="18" fill="#FFFFFF" opacity="0"/></g>` +
      `<ellipse class="ppskin" cx="200" cy="221" rx="98" ry="128" fill="none" stroke="#FFF6C8" stroke-width="9" opacity="0"/>` +
      `<path class="ppshine" d="M126 150 Q150 100 204 92" stroke="#FFFFFF" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/></g>` +
      `<g class="ppsolid" opacity="0"><rect x="10" y="8" width="214" height="66" rx="33" fill="#F0C75A" stroke="#FFFFFF" stroke-width="5"/><text x="117" y="53" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1B120C">18K SOLID</text></g>` +
      `<g class="ppten" opacity="0"><rect x="262" y="290" width="128" height="70" rx="35" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="326" y="338" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#FFFFFF">10K</text></g>`,
    tag925: (() => {
      // hook and loop prop (118.json): a gold chain ending in a clasp tag; a magnifier over the tag shows a big stamped 925; the silver layer fades in on silver_cue
      let links = "";
      for (let k = 0; k < 7; k++) { const u = k / 6, x = -6 + 150 * u, y = 40 + 150 * u * u, r = (Math.atan2(300 * u + 1e-3, 150) * 180 / Math.PI).toFixed(1); links += `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${r})"><ellipse rx="22" ry="12" fill="none" stroke="#5E3F0A" stroke-width="11"/><ellipse rx="22" ry="12" fill="none" stroke="url(#pt9g)" stroke-width="6"/></g>`; }
      const metal = (fill, edge, ink, cls, op) => `<g class="${cls}"${op != null ? ` opacity="${op}"` : ""}><rect x="78" y="112" width="244" height="190" rx="26" fill="${fill}" stroke="${edge}" stroke-width="8"/><path d="M98 136 Q200 118 302 136" stroke="#FFFFFF" stroke-width="8" fill="none" stroke-linecap="round" opacity=".55"/><rect x="104" y="160" width="192" height="104" rx="14" fill="none" stroke="${ink}" stroke-width="7"/><text class="t9n" x="200" y="244" text-anchor="middle" font-family="Inter" font-weight="900" font-size="92" fill="${ink}" letter-spacing="2">925</text></g>`;
      return `<defs><linearGradient id="pt9g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pt9s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#C9D0DA"/><stop offset="1" stop-color="#7E8794"/></linearGradient><radialGradient id="pt9h" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><radialGradient id="pt9c" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#E8F2FF" stop-opacity=".9"/><stop offset="1" stop-color="#B8C8DC" stop-opacity="0"/></radialGradient><clipPath id="pt9clip"><circle cx="200" cy="207" r="134"/></clipPath></defs>` +
        `<ellipse class="t9glow" cx="200" cy="210" rx="200" ry="190" fill="url(#pt9h)" opacity=".6"/><ellipse class="t9cool" cx="200" cy="210" rx="200" ry="190" fill="url(#pt9c)" opacity="0"/>` +
        `<g class="t9all">${links}<circle cx="160" cy="196" r="16" fill="none" stroke="#5E3F0A" stroke-width="12"/><circle cx="160" cy="196" r="16" fill="none" stroke="url(#pt9g)" stroke-width="7"/>` +
        `<circle cx="200" cy="207" r="134" fill="#2A2116"/><g clip-path="url(#pt9clip)">${metal("url(#pt9g)", "#7A5512", "#6A4A0E", "t9gold")}${metal("url(#pt9s)", "#5A6270", "#3A4250", "t9silv", 0)}<rect class="t9flash" x="60" y="70" width="280" height="280" fill="#FFFFFF" opacity="0"/></g>` +
        `<circle cx="200" cy="207" r="134" fill="none" stroke="#1B120C" stroke-width="22"/><circle cx="200" cy="207" r="134" fill="none" stroke="#DDE3EA" stroke-width="9"/><path d="M110 140 A110 110 0 0 1 180 86" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" opacity=".7"/>` +
        `<path d="M298 305 L372 379" stroke="#1B120C" stroke-width="40" stroke-linecap="round"/><path d="M298 305 L372 379" stroke="#6E4A22" stroke-width="26" stroke-linecap="round"/></g>` +
        `<g class="t9pill" opacity="0"><rect x="206" y="6" width="190" height="66" rx="33" fill="#C9D0DA" stroke="#FFFFFF" stroke-width="5"/><text x="301" y="51" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">SILVER</text></g>` +
        `<g class="t9not" opacity="0"><rect x="6" y="336" width="196" height="60" rx="30" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="104" y="377" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFFFFF">NOT GOLD</text></g>`;
    })(),
    goldroom: (() => { // hook prop (133.json): see the chashitsu block in template.html. Hideyoshi's gold tea room (front cutaway: gold leaf walls, silk side doors, crimson mats, gold bowl and kettle) glows on a plain wall; on fold_cue it folds flat into a crate and a PACKS AWAY tag pops
      const n = "pgr";
      return `<defs>${csDefs(n)}<clipPath id="grclip"><path d="M-240 -210 L240 -210 L200 120 L-200 120 Z"/></clipPath></defs>` +
        `<ellipse class="grglow" cx="200" cy="230" rx="200" ry="170" fill="url(#csh${n})" opacity=".6"/>` +
        `<g class="grroom"><g transform="translate(200 238) scale(.74)">${csRoomSvg(n, { gold: true, red: true })}<g clip-path="url(#grclip)"><rect class="grshine" x="-80" y="-220" width="50" height="360" fill="#FFFFFF" opacity=".3" transform="skewX(-18)"/></g></g></g>` +
        `<g class="grcrate" opacity="0"><g transform="translate(200 250)">${csCrate(190)}</g></g>` +
        `<g class="grtag" opacity="0"><rect x="80" y="330" width="240" height="60" rx="30" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="200" y="371" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#1B120C">PACKS AWAY</text></g>`;
    })(),
    mxcase: (() => { // hook prop (148.json): see the mexheist block in template.html. A museum glass case glows from frame 1 with a generic jade mosaic mask and gold pieces; a CHRISTMAS 1985 tag with a tiny tree on xmas_cue; on rob_cue the glass lid lifts, the treasures lift away to dotted outlines with a red ?; on gold_cue a 94 GOLD PIECES tag replaces the date
      return `<defs><radialGradient id="mxpgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="mxglow" cx="200" cy="250" rx="200" ry="150" fill="url(#mxpgl)" opacity=".6"/>` +
        `<rect x="18" y="130" width="364" height="196" rx="10" fill="#9CC4E8" fill-opacity=".1" stroke="#CFE3F4" stroke-width="5"/>` +
        `<g class="mxset"><g transform="translate(200 312) scale(.95)">${mxSet("pmx", 1)}</g></g>` +
        `<g class="mxdots" opacity="0"><g transform="translate(200 312) scale(.95)">${mxDots(1)}</g><text x="200" y="250" text-anchor="middle" font-family="Inter" font-weight="900" font-size="72" fill="#E5534B" stroke="#FFFFFF" stroke-width="3">?</text></g>` +
        `<g class="mxlid"><rect x="12" y="116" width="376" height="18" rx="5" fill="#CFE3F4" fill-opacity=".55" stroke="#FFFFFF" stroke-width="3"/></g>` +
        `<path d="M40 150 L84 300" stroke="#FFFFFF" stroke-width="6" opacity=".22"/>` +
        `<rect x="10" y="326" width="380" height="16" rx="4" fill="#3A3026"/>` +
        `<g class="mxtag1" opacity="0"><rect x="28" y="20" width="344" height="62" rx="31" fill="#1F7A4A" stroke="#FFFFFF" stroke-width="5"/><text x="226" y="62" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#FFFFFF">CHRISTMAS 1985</text><g transform="translate(62 76) scale(.32)">${mxTree()}</g></g>` +
        `<g class="mxtag2" opacity="0"><rect x="60" y="20" width="280" height="62" rx="31" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="200" y="63" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#1B120C">94 GOLD PIECES</text></g>`;
    })(),
    helmbomb: (() => { // hook prop (149.json): see the goldhelm block in template.html. A gold helmet with two big eyes glows on a plinth in a glass case from frame 1 with a 2,500 YEARS OLD tag; on bomb_cue a flash and smoke puffs burst, the glass cracks and the case shakes; on grab_cue the helmet lifts away to a dotted outline with a red ? and STOLEN! replaces the tag
      return `<defs><radialGradient id="ghgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><radialGradient id="ghfl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFFFFF" stop-opacity="1"/><stop offset=".4" stop-color="#FFD24A" stop-opacity=".85"/><stop offset="1" stop-color="#FF7A2A" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="ghglow" cx="200" cy="230" rx="200" ry="160" fill="url(#ghgl)" opacity=".6"/>` +
        `<g class="ghcase"><rect x="50" y="100" width="300" height="236" rx="10" fill="#9CC4E8" fill-opacity=".12" stroke="#CFE3F4" stroke-width="5"/><path d="M70 120 L110 310" stroke="#FFFFFF" stroke-width="6" opacity=".25"/>` +
        `<g class="ghhelm"><g transform="translate(200 318) scale(.66)">${ghHelmet("pgh")}</g></g>` +
        `<g class="ghdots" opacity="0"><g transform="translate(200 318) scale(.66)">${ghDots(false)}</g><text x="200" y="250" text-anchor="middle" font-family="Inter" font-weight="900" font-size="72" fill="#E5534B" stroke="#FFFFFF" stroke-width="3">?</text></g>` +
        `<g class="ghcrack" opacity="0"><path d="M150 150 L176 186 L160 214 L196 240 M176 186 L214 172 L240 196 M160 214 L120 226 M196 240 L230 268 L262 254" stroke="#FFFFFF" stroke-width="5" fill="none" stroke-linejoin="round"/><circle cx="176" cy="186" r="10" fill="#FFFFFF" opacity=".8"/></g>` +
        `<rect x="40" y="326" width="320" height="16" rx="4" fill="#5A4A3A"/></g>` +
        `<ellipse class="ghflash" cx="200" cy="230" rx="220" ry="200" fill="url(#ghfl)" opacity="0"/>` +
        [0, 1, 2, 3, 4, 5].map(k => `<circle class="ghsmoke" data-k="${k}" r="${34 + (k % 3) * 10}" fill="#8A8F98" opacity="0"/>`).join("") +
        `<g class="ghtag1" opacity="0"><rect x="50" y="20" width="300" height="62" rx="31" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="200" y="63" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#1B120C">2,500 YEARS OLD</text></g>` +
        `<g class="ghtag2" opacity="0"><rect x="90" y="20" width="220" height="62" rx="31" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="63" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFFFFF">STOLEN!</text></g>`;
    })(),
    swedecrowns: (() => { // hook prop (146.json): see the strangnas block in template.html. Two gold crowns and an orb glow on red cushions in a glass case from frame 1 with a ROYAL GOLD tag; on grab_cue the glass cracks, the case shakes and the regalia lift away to dotted outlines; on boat_cue water slides in and a white motorboat carrying the two crowns races in with spray, BY SPEEDBOAT! replaces the tag
      const dots = `<g class="swdots" opacity="0"><circle cx="88" cy="250" r="44" fill="none" stroke="#F0C75A" stroke-width="5" stroke-dasharray="11 9"/><circle cx="200" cy="270" r="30" fill="none" stroke="#F0C75A" stroke-width="5" stroke-dasharray="11 9"/><circle cx="312" cy="262" r="40" fill="none" stroke="#F0C75A" stroke-width="5" stroke-dasharray="11 9"/><text x="200" y="215" text-anchor="middle" font-family="Inter" font-weight="900" font-size="64" fill="#E5534B" stroke="#FFFFFF" stroke-width="3">?</text></g>`;
      return `<defs><radialGradient id="swgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="swpc"><rect x="0" y="0" width="400" height="400" rx="30"/></clipPath></defs>` +
        `<ellipse class="swglow" cx="200" cy="250" rx="200" ry="150" fill="url(#swgl)" opacity=".6"/>` +
        `<g class="swcase"><rect x="18" y="110" width="364" height="216" rx="10" fill="#9CC4E8" fill-opacity=".12" stroke="#CFE3F4" stroke-width="5"/><path d="M40 130 L90 300" stroke="#FFFFFF" stroke-width="6" opacity=".25"/>` +
        `<g class="swset"><g transform="translate(200 318) scale(.62)">${swRegalia("psw", 1)}</g></g>` + dots +
        `<g class="swcrack" opacity="0"><path d="M150 150 L176 186 L160 214 L196 240 M176 186 L214 172 L240 196 M160 214 L120 226 M196 240 L230 268 L262 254" stroke="#FFFFFF" stroke-width="5" fill="none" stroke-linejoin="round"/><circle cx="176" cy="186" r="10" fill="#FFFFFF" opacity=".8"/></g>` +
        `<rect x="12" y="326" width="376" height="14" rx="4" fill="#5A4A3A"/></g>` +
        `<g clip-path="url(#swpc)"><g class="swwater" opacity="0"><rect x="0" y="330" width="400" height="70" fill="#2A6AA8"/><path d="M0 336 Q50 326 100 336 T200 336 T300 336 T400 336" stroke="#9CD0F4" stroke-width="5" fill="none"/></g>` +
        `<g class="swboat" opacity="0"><g class="swspray">${[0, 1, 2, 3, 4].map(k => `<circle cx="${-60 - k * 26}" cy="${-6 - (k % 2) * 10}" r="${12 - k * 1.6}" fill="#FFFFFF" opacity="${.9 - k * .15}"/>`).join("")}</g><g transform="scale(.9)">${swBoatSvg("pswb", true)}</g></g></g>` +
        `<g class="swtag1" opacity="0"><rect x="90" y="20" width="220" height="62" rx="31" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="200" y="63" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#1B120C">ROYAL GOLD</text></g>` +
        `<g class="swtag2" opacity="0"><rect x="60" y="20" width="280" height="62" rx="31" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="63" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFFFFF">BY SPEEDBOAT!</text></g>`;
    })(),
    dublinsafe: (() => { // hook prop (139.json): see the dublin block in template.html. A generic Victorian safe stands open from frame 1, an eight-point diamond star (dbStarSvg) glowing on its red velvet; a 4 DAYS TO GO tag on four_cue; on gone_cue the star blinks out to a dotted outline with a ?, the glow dies and a VANISHED! tag replaces the countdown
      const st = `<g class="dsstar"><g transform="translate(0 -214) scale(.56)">${dbStarSvg("pds")}</g></g>` +
        `<g class="dsdot" opacity="0"><circle cx="0" cy="-214" r="56" fill="none" stroke="#F0C75A" stroke-width="5" stroke-dasharray="11 9"/><text x="0" y="-196" text-anchor="middle" font-family="Inter" font-weight="900" font-size="54" fill="#F0C75A">?</text></g>` +
        `<g transform="translate(-50 -30)">${dbBoxSvg(false)}</g><g transform="translate(50 -30)">${dbBoxSvg(false)}</g>`;
      return `<defs><radialGradient id="dsgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="dsglow" cx="200" cy="200" rx="200" ry="180" fill="url(#dsgl)" opacity=".6"/>` +
        `<path d="M10 392 L390 392" stroke="#5A4A3A" stroke-width="6" stroke-linecap="round" opacity=".7"/>` +
        `<g class="dssafe" transform="translate(200 392) scale(1.02)">${dbSafeSvg("pds", st)}</g>` +
        `<g class="dscal" opacity="0"><rect x="70" y="8" width="260" height="62" rx="31" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="51" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#1B120C">4 DAYS TO GO</text></g>` +
        `<g class="dstag" opacity="0"><rect x="80" y="8" width="240" height="62" rx="31" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="51" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFFFFF">VANISHED!</text></g>`;
    })(),
    lsreef: (() => { // hook prop (144.json): see the lasseter block in template.html. Dusk desert panel: a red rock ridge with a glowing gold vein, a lone slouch hat and a canteen on the sand, boot prints walking off; a £50,000 tag on fifty_cue; a red STARVED stamp on kills_cue as the vein goes cold
      const ok = typeof lsRidge === "function";
      return `<defs>${ok ? lsDefs("plr") : ""}<clipPath id="plrc"><rect x="10" y="80" width="380" height="310" rx="36"/></clipPath></defs>` +
        `<g clip-path="url(#plrc)"><rect x="10" y="80" width="380" height="310" fill="url(#lsskyplr)"/><circle cx="320" cy="190" r="34" fill="#FFE0A0" opacity=".85"/><path d="M10 250 L60 250 L80 226 L170 224 L190 250 L390 250 L390 400 L10 400Z" fill="#6A3040" opacity=".8"/><path d="M10 262 Q200 246 390 264 L390 400 L10 400Z" fill="url(#lssandplr)"/>` +
        `<ellipse class="lrglow" cx="200" cy="270" rx="190" ry="70" fill="url(#lshplr)" opacity=".7"/>` +
        (ok ? `<g transform="translate(200 300) scale(.68)">${lsRidge("plr")}</g>` : "") +
        [0, 1, 2, 3, 4].map(i => `<ellipse cx="${250 + i * 30}" cy="${352 + (i % 2) * 12}" rx="7" ry="4" fill="#6A2410" opacity="${.8 - i * .14}"/>`).join("") +
        `<g class="lrhat"><path d="M86 356 Q130 346 174 356 Q164 364 150 360 Q148 328 130 326 Q112 328 110 360 Q96 364 86 356Z" fill="#6A5030" stroke="#3A2A16" stroke-width="3"/><ellipse cx="200" cy="364" rx="18" ry="11" fill="#8A8F96" stroke="#3A3F47" stroke-width="3"/><path d="M190 356 L184 346" stroke="#3A3F47" stroke-width="4"/></g></g>` +
        `<rect x="10" y="80" width="380" height="310" rx="36" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/>` +
        `<g class="lr50" opacity="0"><rect x="80" y="8" width="240" height="64" rx="32" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#1B120C">£50,000</text></g>` +
        `<g class="lrst" opacity="0"><rect x="70" y="296" width="260" height="68" rx="12" fill="#FFFFFF" fill-opacity=".9" stroke="#E5534B" stroke-width="9"/><text x="200" y="345" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#E5534B">STARVED</text></g>`;
    })(),
    nghook: (() => { // hook prop (197.json): see the norgold block in template.html. From frame 1: a snowy mountain road at night in 1940; a man in a fedora and spectacles (Haslund, faceless, no likeness) stands by a lorry piled with crates, one open crate glowing with gold bars; far behind, searchlights and a line of grey helmets; 1940 tag from frame 1; on gold_cue the bars flare; on hitler_cue the searchlights sweep past the lorry and a red HIDDEN stamp lands
      const ok = typeof ngDefs === "function" && typeof dcMan === "function";
      const fig = (who, arms, x, y, k, flip) => ok ? `<g transform="translate(${x} ${y}) scale(${flip ? -k : k} ${k})">${dcMan({ who, arms })}</g>` : "";
      const bars = ok ? [[-30, 0], [0, 0], [30, 0], [-15, -12], [15, -12]].map(([x, y]) => `<g transform="translate(${x} ${y})">${dcBar(30)}</g>`).join("") : "";
      return `<defs>${ok ? ngDefs("ngh") : ""}<clipPath id="nghc"><rect x="10" y="80" width="380" height="310" rx="36"/></clipPath></defs>` +
        `<g clip-path="url(#nghc)"><rect x="10" y="80" width="380" height="310" fill="url(#ngnightngh)"/>` +
        `<path d="M10 260 L70 170 L120 220 L190 140 L260 215 L320 160 L390 210 L390 300 L10 300Z" fill="#3A4660"/><path d="M60 185 L70 170 L82 186Z M178 158 L190 140 L204 160Z M308 176 L320 160 L334 178Z" fill="#E8EEF4"/>` +
        `<g class="nghsl"><path d="M40 300 L120 110 L150 112Z" fill="#FFF6C8" opacity=".22"/><path d="M60 300 L10 120 L40 116Z" fill="#FFF6C8" opacity=".18"/></g>` +
        `<g opacity=".9">${[30, 50, 70, 90, 110].map(x => `<g transform="translate(${x} 300)"><path d="M-7 0 L-6 -22 L6 -22 L7 0Z" fill="#2A2E36"/><path d="M-8 -22 Q0 -34 8 -22Z" fill="#4A4E54"/></g>`).join("")}</g>` +
        `<rect x="10" y="300" width="380" height="100" fill="#DCE4EA"/><path d="M10 330 Q200 310 390 336" stroke="#A8B4C0" stroke-width="6" fill="none"/>` +
        `<g transform="translate(270 362) scale(.5)">${ok ? ngTruck(5, 0) : ""}</g>` +
        `<g class="nghg" transform="translate(230 300)"><circle r="46" fill="url(#dchngh)" class="nghglow"/><g transform="translate(0 10)">${ok ? ngCrate(80, 30) : ""}</g><g transform="translate(0 -26)">${bars}</g></g>` +
        fig("hasl", "point", 150, 384, .78) +
        `<rect x="10" y="80" width="380" height="310" rx="36" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/></g>` +
        `<g class="nghtag" opacity="0"><rect x="110" y="8" width="180" height="64" rx="32" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">1940</text></g>` +
        `<g class="nghst" opacity="0"><rect x="90" y="104" width="220" height="74" rx="12" fill="#FFFFFF" fill-opacity=".92" stroke="#E5534B" stroke-width="9"/><text x="200" y="156" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#E5534B">HIDDEN</text></g>`;
    })(),
    ophook: (() => { // hook prop (188.json): see the ophir block in template.html. From frame 1: a bush creek in 1851; a man in a top hat (Hargraves, faceless, no likeness) holds a glowing gold nugget high in a spotlight, while two young diggers stand in shadow with empty hands; 1851 tag from frame 1; on gold_cue the nugget flares; on taught_cue the shadow lifts off the two diggers, a gold arrow points to them and a red THEY FOUND IT stamp lands
      const ok = typeof opDefs === "function" && typeof dcMan === "function";
      const fig = (who, arms, x, y, k, flip) => ok ? `<g transform="translate(${x} ${y}) scale(${flip ? -k : k} ${k})">${dcMan({ who, arms })}</g>` : "";
      return `<defs>${ok ? opDefs("poh") : ""}<clipPath id="pohc"><rect x="10" y="80" width="380" height="310" rx="36"/></clipPath></defs>` +
        `<g clip-path="url(#pohc)"><rect x="10" y="80" width="380" height="310" fill="url(#opeve${"poh"})"/><path d="M10 250 L90 220 L170 244 L260 210 L390 236 L390 300 L10 300Z" fill="#4A4060" opacity=".8"/>` +
        `<rect x="10" y="300" width="380" height="100" fill="#5A6A3A"/><path d="M10 360 Q120 344 220 362 Q320 378 390 352 L390 400 L10 400Z" fill="#3A6A8A"/>` +
        `<ellipse class="ohspot" cx="120" cy="250" rx="120" ry="170" fill="url(#opspotpoh)" opacity=".9"/>` +
        fig("harg", "up", 120, 384, .84) +
        `<g class="ohnug" transform="translate(76 208)"><circle r="34" fill="url(#dchpoh)" class="ohglow"/>${ok ? opNug(17) : ""}</g>` +
        `<g class="ohlads">${fig("lister", "pockets", 262, 388, .72, true)}${fig("wtom", "pockets", 345, 392, .72, true)}</g>` +
        `<rect class="ohshade" x="215" y="80" width="175" height="320" fill="#0A0818" opacity=".62"/>` +
        `<g class="oharrow" opacity="0"><path d="M300 186 L300 208" stroke="#FFE27A" stroke-width="10" stroke-linecap="round"/><path d="M284 204 L300 226 L316 204Z" fill="#FFE27A"/></g></g>` +
        `<rect x="10" y="80" width="380" height="310" rx="36" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/>` +
        `<g class="ohtag" opacity="0"><rect x="110" y="8" width="180" height="64" rx="32" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">1851</text></g>` +
        `<g class="ohst" opacity="0"><rect x="50" y="108" width="300" height="74" rx="12" fill="#FFFFFF" fill-opacity=".92" stroke="#E5534B" stroke-width="9"/><text x="200" y="160" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#E5534B">THEY FOUND IT</text></g>`;
    })(),
    dchook: (() => { // hook prop (180.json): see the darcy block in template.html. From frame 1: a hot desert valley with a lone wooden derrick, and at its foot a pile of gold bars glowing and half sunk in the sand; 7 YEARS tag from frame 1; on sand_cue the bars sink with a puff of sand; on nothing_cue the bars are gone and a red NOTHING stamp lands
      const ok = typeof dcDefs === "function" && typeof dcDerrick === "function";
      const bars = ok ? [[118, 332], [176, 336], [234, 332], [147, 314], [205, 314], [176, 296]].map(([x, y]) => `<g transform="translate(${x} ${y})">${dcBar(58)}</g>`).join("") : "";
      return `<defs>${ok ? dcDefs("pdc") : ""}<clipPath id="pdcc"><rect x="10" y="80" width="380" height="310" rx="36"/></clipPath><clipPath id="pdcs"><rect x="0" y="0" width="400" height="342"/></clipPath></defs>` +
        `<g clip-path="url(#pdcc)"><rect x="10" y="80" width="380" height="310" fill="url(#dchotpdc)"/><circle cx="90" cy="140" r="30" fill="#FFF6D0"/><circle cx="90" cy="140" r="54" fill="#FFF6D0" opacity=".3"/>` +
        `<path d="M10 270 L80 230 L150 258 L230 214 L310 250 L390 226 L390 300 L10 300Z" fill="#D8A870" opacity=".85"/>` +
        `<g transform="translate(300 330) scale(.62)">${ok ? dcDerrick(300, 70) : ""}</g>` +
        `<ellipse class="dchglow" cx="176" cy="320" rx="120" ry="50" fill="url(#dchpdc)" opacity=".8"/>` +
        `<g clip-path="url(#pdcs)"><g class="dchbars">${bars}</g></g>` +
        `<path d="M10 340 Q110 328 200 342 Q300 354 390 336 L390 400 L10 400Z" fill="url(#dcsandpdc)"/>` +
        `<g class="dchpuff" opacity="0">${[0, 1, 2, 3, 4].map(k => `<circle cx="${130 + k * 24}" cy="${336 - (k % 2) * 10}" r="${16 + (k % 3) * 6}" fill="#F0D8A8"/>`).join("")}</g></g>` +
        `<rect x="10" y="80" width="380" height="310" rx="36" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/>` +
        `<g class="dchtag" opacity="0"><rect x="90" y="8" width="220" height="64" rx="32" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">7 YEARS</text></g>` +
        `<g class="dchno" opacity="0"><rect x="70" y="236" width="260" height="74" rx="12" fill="#FFFFFF" fill-opacity=".92" stroke="#E5534B" stroke-width="9"/><text x="200" y="288" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#E5534B">NOTHING</text></g>`;
    })(),
    afhook: (() => { // hook prop (171.json): see the atocha block in template.html. From frame 1: dusk over the Florida Keys, a small salvage boat alone on the surface, and below it gold bars and coins glowing on the white sand; 16 YEARS tag from frame 1; on son_cue the boat's light goes out, it rolls, and a red HIS SON stamp lands
      const ok = typeof afDefs === "function" && typeof afBoat === "function";
      const bars = ok ? [[150, 352], [200, 360], [250, 350], [176, 336], [226, 336]].map(([x, y]) => `<g transform="translate(${x} ${y})">${afBar("gold", 46)}</g>`).join("") + [[110, 362], [292, 364], [310, 350]].map(([x, y]) => `<g transform="translate(${x} ${y})">${afDisc(12)}</g>`).join("") : "";
      return `<defs>${ok ? afDefs("paf") : ""}<linearGradient id="afgc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="afhullaf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C8D2DC"/></linearGradient><clipPath id="pafc"><rect x="10" y="80" width="380" height="310" rx="36"/></clipPath></defs>` +
        `<g clip-path="url(#pafc)"><rect x="10" y="80" width="380" height="110" fill="url(#afduskpaf)"/><circle cx="320" cy="170" r="30" fill="#FFC46A" opacity=".9"/>` +
        `<rect x="10" y="180" width="380" height="220" fill="url(#afdeeppaf)"/><path d="M10 380 Q120 360 220 372 Q320 384 390 366 L390 400 L10 400Z" fill="url(#afsandpaf)"/>` +
        `<path d="M110 190 L90 390 L150 390Z M250 190 L240 390 L300 390Z" fill="#FFFFFF" opacity=".07"/>` +
        `<ellipse class="afhglow" cx="210" cy="352" rx="150" ry="50" fill="url(#afhpaf)" opacity=".8"/>${bars}` +
        `<g class="afhboat"><g transform="scale(.36)">${ok ? afBoat("", "") : ""}</g><circle class="afhlamp" cx="4" cy="-70" r="18" fill="url(#afhpaf)"/></g>` +
        `<path class="afhwave" d="M10 186 Q60 178 110 186 T210 186 T310 186 T410 186 L410 196 L10 196Z" fill="#2AA8C8" opacity=".85"/></g>` +
        `<rect x="10" y="80" width="380" height="310" rx="36" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/>` +
        `<g class="afhtag" opacity="0"><rect x="90" y="8" width="220" height="64" rx="32" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">16 YEARS</text></g>` +
        `<g class="afhson" opacity="0"><rect x="80" y="236" width="240" height="74" rx="12" fill="#FFFFFF" fill-opacity=".92" stroke="#E5534B" stroke-width="9"/><text x="200" y="288" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#E5534B">HIS SON</text></g>`;
    })(),
    kdhook: (() => { // hook prop (162.json): see the klondike block in template.html. A Yukon creek at dusk from frame 1: a bearded prospector (Henderson) stands with his back turned and arms crossed while two men walk off to the right carrying a glowing pan whose gold sparks stream away up the valley; YUKON 1896 tag from frame 1; on insult_cue a red speech bubble "Not them." pops over him; on miss_cue a red MISSED IT stamp lands
      const ok = typeof kdMan === "function" && typeof kdDefs === "function";
      const man = (o, x, y, k, f) => ok ? `<g transform="translate(${x} ${y}) scale(${k})${f ? " scale(-1 1)" : ""}">${kdMan(o)}</g>` : "";
      return `<defs>${ok ? kdDefs("pkd") : ""}<linearGradient id="kdgc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset="1" stop-color="#B07D22"/></linearGradient><clipPath id="pkdc"><rect x="10" y="80" width="380" height="310" rx="36"/></clipPath></defs>` +
        `<g clip-path="url(#pkdc)"><rect x="10" y="80" width="380" height="310" fill="url(#kdduskpkd)"/>` +
        `<path d="M10 260 L80 170 L140 220 L210 150 L280 215 L340 165 L390 200 L390 300 L10 300Z" fill="#6A7090" opacity=".9"/><path d="M80 170 L66 192 L80 186 L94 194Z M210 150 L194 176 L210 170 L226 178Z" fill="#F4F8FC"/>` +
        `<path d="M10 290 Q120 262 220 286 Q320 270 390 284 L390 320 L10 320Z" fill="#26402E"/>` +
        [0, 1, 2, 3, 4, 5, 6, 7].map(k => `<g transform="translate(${24 + k * 50} ${296 - (k % 2) * 8}) scale(.32)">${ok ? kdTree(120, "#16301F") : ""}</g>`).join("") +
        `<rect x="10" y="312" width="380" height="90" fill="#5A4A30"/><path d="M10 340 Q140 326 220 346 Q320 364 390 340 L390 362 Q320 386 220 368 Q140 350 10 362Z" fill="#4A88B0"/>` +
        `<ellipse class="kdhglow" cx="300" cy="300" rx="120" ry="80" fill="url(#kdhpkd)" opacity=".8"/>` +
        `<g class="kdhspark">${Array.from({ length: 9 }, (_, k) => `<path class="kds" d="M0 -8 L2 -2 L8 0 L2 2 L0 8 L-2 2 L-8 0 L-2 -2Z" fill="#FFE27A"/>`).join("")}</g>` +
        `<g class="kdhmen">${man({ who: "jim", arms: "pan", pack: true }, 270, 360, .5)}${man({ who: "charlie", pack: true }, 336, 362, .48)}</g>` +
        `<g class="kdhhend">${man({ who: "henderson", arms: "cross" }, 110, 366, .62, true)}</g></g>` +
        `<rect x="10" y="80" width="380" height="310" rx="36" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/>` +
        `<g class="kdhtag" opacity="0"><rect x="80" y="8" width="240" height="64" rx="32" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1B120C">YUKON, 1896</text></g>` +
        `<g class="kdhbub" opacity="0"><path d="M96 196 L112 172 L130 176Z" fill="#FFFFFF" stroke="#E5534B" stroke-width="4"/><rect x="40" y="120" width="170" height="58" rx="29" fill="#FFFFFF" stroke="#E5534B" stroke-width="5"/><path d="M106 176 L128 177" stroke="#FFFFFF" stroke-width="6"/><text x="125" y="160" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#E5534B">Not them.</text></g>` +
        `<g class="kdhmiss" opacity="0"><rect x="70" y="300" width="260" height="70" rx="12" fill="#FFFFFF" fill-opacity=".92" stroke="#E5534B" stroke-width="9"/><text x="200" y="350" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#E5534B">MISSED IT</text></g>`;
    })(),
    pmbars: (() => { // hook prop (153.json): see the perthmint block in template.html. A mint counter with 49 gold bars stacked in a pyramid and a 49 GOLD BARS tag, all from frame 1; on walk_cue the stack slides toward the door; on prison_cue cell bars slam down over the panel and a red 3 JAILED stamp lands
      const ok = typeof pmBar === "function" && typeof pmPyrPos === "function";
      const bars = ok ? pmPyrPos(30, 14).map(p => `<g transform="translate(${p[0].toFixed(1)} ${p[1].toFixed(1)})">${pmBar("ppm", 30, 14)}</g>`).join("") : "";
      let cell = ""; for (let k = 0; k < 7; k++) cell += `<rect x="${30 + k * 54}" y="80" width="14" height="310" rx="6" fill="#4A4E56" stroke="#22252A" stroke-width="3"/>`;
      return `<defs>${ok ? pmDefs("ppm") : ""}<clipPath id="ppmc"><rect x="10" y="80" width="380" height="310" rx="36"/></clipPath></defs>` +
        `<g clip-path="url(#ppmc)"><rect x="10" y="80" width="380" height="310" fill="#2A3550"/>` +
        [0, 1, 2].map(k => `<rect x="${40 + k * 120}" y="110" width="80" height="150" rx="38" fill="#36456A" stroke="#4A5A86" stroke-width="4"/>`).join("") +
        `<rect x="10" y="318" width="380" height="80" fill="#5A3418"/><rect x="10" y="308" width="380" height="14" fill="#8A5A2A"/>` +
        `<ellipse class="pmglow" cx="200" cy="270" rx="190" ry="90" fill="url(#pmhppm)" opacity=".7"/>` +
        `<g class="pmstack"><g transform="translate(200 310)">${bars}</g></g>` +
        `<g class="pmcellbars" opacity="0">${cell}<rect x="10" y="80" width="380" height="16" fill="#3A3E46"/><rect x="10" y="230" width="380" height="12" fill="#3A3E46"/></g></g>` +
        `<rect x="10" y="80" width="380" height="310" rx="36" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/>` +
        `<g class="pmtag" opacity="0"><rect x="60" y="8" width="280" height="64" rx="32" fill="#F0C75A" stroke="#1B120C" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1B120C">49 GOLD BARS</text></g>` +
        `<g class="pmjail" opacity="0"><rect x="70" y="300" width="260" height="70" rx="12" fill="#FFFFFF" fill-opacity=".92" stroke="#E5534B" stroke-width="9"/><text x="200" y="350" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#E5534B">3 JAILED</text></g>`;
    })(),
    confessscroll: (() => { // hook prop (152.json): see the tombrob block in template.html. A papyrus sheet with made-up marks and a small heap of gold glows in a dark tomb from frame 1 with an OVER 3,000 YEARS OLD tag; on conf_cue a red CONFESSION stamp slams onto the sheet and it shakes; on words_cue the marks glow gold one row at a time
      const ok = typeof trSheet === "function" && typeof mcPile === "function";
      return `<defs><radialGradient id="cfgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".7"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="cfglow" cx="200" cy="240" rx="200" ry="170" fill="url(#cfgl)" opacity=".6"/>` +
        `<g class="cfsheet"><g transform="translate(200 220)">${ok ? trSheet(300, 200, 3) : '<rect x="-150" y="-100" width="300" height="200" fill="#E9D3A0"/>'}</g></g>` +
        (ok ? `<g class="cfgold"><g transform="translate(320 372)">${mcPile(14, 110, 40, 12, 5)}</g></g>` : "") +
        `<g class="cfstamp" opacity="0"><rect x="70" y="190" width="260" height="70" rx="10" fill="#FFFFFF" fill-opacity=".85" stroke="#E5534B" stroke-width="8"/><text x="200" y="240" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#E5534B">CONFESSION</text></g>` +
        `<g class="cftag" opacity="0"><rect x="30" y="8" width="340" height="64" rx="32" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="25" fill="#1B120C">OVER 3,000 YEARS OLD</text></g>`;
    })(),
    eagle20: (() => { // hook prop (151.json): see the eagle33 block in template.html. A generic gold coin marked $20 and 1933 (never the real Saint-Gaudens design) glowing on dark velvet under a price tag, all from frame 1
      const ok = typeof e3Coin === "function";
      return `<defs><linearGradient id="e2g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="e2h" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse cx="200" cy="350" rx="190" ry="46" fill="#5A0E1E" stroke="#2A0610" stroke-width="5"/><ellipse cx="200" cy="342" rx="170" ry="34" fill="#7A1A2E"/>` +
        `<ellipse class="e2glow" cx="200" cy="215" rx="180" ry="170" fill="url(#e2h)" opacity=".7"/>` +
        `<circle class="e2ring" cx="200" cy="215" r="120" fill="none" stroke="#FFE27A" stroke-width="10" opacity="0"/>` +
        `<g class="e2coin" transform="translate(200 215)">${ok ? e3Coin(120, "e2g") : '<circle r="120" fill="#F0C75A"/>'}</g>` +
        `<g class="e2tag"><rect x="30" y="6" width="340" height="80" rx="40" fill="#F0C75A" stroke="#1B120C" stroke-width="6"/><text class="e2num" x="200" y="64" text-anchor="middle" font-family="Inter" font-weight="900" font-size="50" fill="#1B120C">$20</text></g>` +
        `<g class="e2lock" opacity="0"><rect x="40" y="326" width="320" height="68" rx="34" fill="#1F3A68" stroke="#FFE7A0" stroke-width="5"/><text x="200" y="372" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFE7A0">10 LOCKED AWAY</text></g>` +
        `<g class="e2q" opacity="0"><text x="330" y="190" text-anchor="middle" font-family="Inter" font-weight="900" font-size="130" fill="#E5534B" stroke="#FFFFFF" stroke-width="5">?</text></g>`;
    })(),
    nuggetcase: (() => { // hook prop (167.json): see the parisgold block in template.html. Two plain metal doors and a glass case of four glowing gold nuggets from frame 1; on cut_cue grinder sparks fly and a glowing cut runs down the first door, then the second; on gold_cue the nuggets vanish to dashed outlines, the case shakes and a red STOLEN tag pops
      const ok = typeof pgNugget === "function";
      return `<defs>${ok ? cwGrad("pgpg") : ""}<radialGradient id="pgph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<g class="pgd1"><g transform="translate(52 330)">${ok ? pgDoor(76, 230) : ""}</g></g><g class="pgd2"><g transform="translate(140 330)">${ok ? pgDoor(76, 230) : ""}</g></g>` +
        `<g class="pgsp" opacity="0">${ok ? pgSparks() : ""}</g>` +
        `<g class="pgcs"><ellipse class="pgglow" cx="292" cy="250" rx="130" ry="110" fill="url(#pgph)" opacity=".5"/>` +
        `<g transform="translate(292 330)">${ok ? pgCase(200, 190) : ""}</g>` +
        `<g class="pgdots" opacity="0"><g transform="translate(246 236)">${ok ? pgDots(.55) : ""}</g><g transform="translate(330 224)">${ok ? pgDots(.5) : ""}</g><g transform="translate(290 292)">${ok ? pgDots(.95) : ""}</g></g>` +
        `<g class="pgnugs"><g transform="translate(246 236)">${ok ? pgNugget("pgpg", .55, 2) : ""}</g><g transform="translate(330 224)">${ok ? pgNugget("pgpg", .5, 3) : ""}</g><g transform="translate(290 292)">${ok ? pgNugget("pgpg", .95, 1) : ""}</g></g></g>` +
        `<g class="pgtag" opacity="0"><rect x="170" y="40" width="236" height="76" rx="14" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="288" y="94" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#FFFFFF">STOLEN</text></g>`;
    })(),
    doorrock: (() => { // hook and loop prop (169.json): see the reeddoor block in template.html. A farmhouse doorway, the plank door swung open and held by a big lumpy gold rock on the floor, glowing from frame 1; on nugget_cue the rock flashes and sparkles; on sold_cue a red SOLD tag slams on; loop:true shows the same door with no tag
      const ok = typeof pgNugget === "function";
      return `<defs>${ok ? cwGrad("drpg") : ""}<radialGradient id="drph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<rect x="6" y="6" width="388" height="388" rx="22" fill="#D9C7A4" stroke="#5A3A1E" stroke-width="6"/>` + [60, 120, 180, 240, 300].map(y => `<path d="M10 ${y} L390 ${y}" stroke="#C9B48E" stroke-width="3"/>`).join("") +
        `<g transform="translate(160 330)">${ok ? rdDoor(190, 300, true) : ""}</g>` +
        `<rect x="8" y="330" width="384" height="62" fill="#8A5E34"/><path d="M8 330 L392 330" stroke="#5A3A1E" stroke-width="5"/>` + [80, 170, 260, 350].map(x => `<path d="M${x} 334 L${x - 10} 392" stroke="#6E4826" stroke-width="3"/>`).join("") +
        `<ellipse class="drglow" cx="300" cy="320" rx="120" ry="90" fill="url(#drph)" opacity=".6"/>` +
        `<g class="drrock"><g transform="translate(300 318)">${ok ? pgNugget("drpg", 1.6, 2) : ""}</g></g>` +
        `<g class="drsp" opacity="0">${ok ? rdStar(250, 262, 16) + rdStar(352, 280, 12) + rdStar(318, 240, 10) + rdStar(262, 352, 9) : ""}</g>` +
        `<g class="drtag" opacity="0"><rect x="40" y="226" width="200" height="84" rx="14" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="140" y="286" text-anchor="middle" font-family="Inter" font-weight="900" font-size="56" fill="#FFFFFF">SOLD</text></g>`;
    })(),
    bmlisting: (() => { // hook prop (168.json): see the bmgold block in template.html. A museum storeroom tray of ancient gold jewellery (ring, crescent earring, gem) glowing from frame 1, beside a generic phone; on online_cue the ring flies into the phone and a FOR SALE listing lights up; on price_cue a red £40 tag slams onto the phone. No site name or logo.
      const ok = typeof bmRing === "function";
      return `<defs>${ok ? cwGrad("bmpg") : ""}<radialGradient id="bmph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="bmglow" cx="120" cy="270" rx="120" ry="90" fill="url(#bmph)" opacity=".55"/>` +
        `<g transform="translate(120 280)">${ok ? bmTray(210, 130) : ""}</g>` +
        `<g transform="translate(70 258)">${ok ? bmEarring("bmpg", .62) : ""}</g><g transform="translate(170 300)">${ok ? bmGem("bmpg", "#C8402E", .7) : ""}</g>` +
        `<g class="bmslot" opacity="0"><g transform="translate(168 246)">${ok ? bmDots(64, 48) : ""}</g></g>` +
        `<g class="bmring"><g transform="translate(168 250)">${ok ? bmRing("bmpg", .7) : ""}</g></g>` +
        `<g transform="translate(318 200)">${ok ? bmPhone(150, 290) : ""}</g>` +
        `<g class="bmlist" opacity="0"><rect x="257" y="98" width="122" height="30" rx="8" fill="#1F3A68"/><text x="318" y="120" text-anchor="middle" font-family="Inter" font-weight="900" font-size="20" fill="#FFE7A0">FOR SALE</text><rect x="262" y="138" width="112" height="100" rx="10" fill="#E6E9F0"/><g transform="translate(318 194)">${ok ? bmRing("bmpg", .85) : ""}</g><rect x="262" y="250" width="80" height="12" rx="6" fill="#B7BECC"/><rect x="262" y="270" width="60" height="12" rx="6" fill="#B7BECC"/></g>` +
        `<g class="bmtag" opacity="0"><rect x="226" y="276" width="150" height="78" rx="14" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="301" y="333" text-anchor="middle" font-family="Inter" font-weight="900" font-size="52" fill="#FFFFFF">£40</text></g>`;
    })(),
    squadbadge: (() => { // hook prop (166.json): see the goldsquad block in template.html. A big generic GOLD SQUAD badge (navy, gold rim, 1907 ribbon, a gold nugget in its centre) from frame 1; it settles up into place on police_cue; on stolen_cue the nugget streaks off to the left with a dark blur and the socket is left empty; on year_cue the 1907 ribbon flashes and the empty socket shines
      return `<defs><linearGradient id="gspg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="gsph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse cx="200" cy="380" rx="150" ry="16" fill="#3A1A08" opacity=".35"/>` +
        `<g class="sbmove"><ellipse class="sbglow" cx="200" cy="200" rx="190" ry="190" fill="url(#gsph)" opacity=".35"/><g transform="translate(200 200) scale(.95)">${typeof gsBadge === "function" ? gsBadge("gspg") : ""}</g>` +
        `<ellipse class="sbshine" cx="200" cy="204" rx="60" ry="60" fill="url(#gsph)" opacity="0"/></g>` +
        `<path class="sbstreak" d="M200 204 L-60 204" stroke="#1B120C" stroke-width="40" stroke-linecap="round" opacity="0"/>`;
    })(),
    escortrock: (() => { // hook prop (150.json): see the eugowra block in template.html. A red coach with its horses and a glowing treasure box on a dusk road, beside a huge boulder, all from frame 1; eight slouch hats rise behind the rock and an 8 BUSHRANGERS tag pops on eight_cue; muzzle flashes burst from the rock on rob_cue; a THE GOLD ESCORT tag replaces the first on gold_cue
      const ok = typeof bbCoach === "function" && typeof egRock === "function";
      return `<defs>${ok ? bbDefs("per") : ""}<linearGradient id="egrockper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#A8988A"/><stop offset=".55" stop-color="#7A6A5C"/><stop offset="1" stop-color="#4E4238"/></linearGradient></defs>` +
        `<ellipse cx="200" cy="260" rx="200" ry="160" fill="#120C06" opacity=".3"/><path d="M0 330 Q200 316 400 330" stroke="#8A6640" stroke-width="10" stroke-linecap="round" opacity=".8"/>` +
        `<ellipse class="erglow" cx="85" cy="236" rx="80" ry="56" fill="url(#bbhper)" opacity=".7"/>` +
        (ok ? `<g transform="translate(-10 330) scale(.5)">${bbHorses(0)}</g><g transform="translate(115 330) scale(.5)">${bbCoach("per", 0)}</g>` : "") +
        Array.from({ length: 8 }, (_, k) => `<g class="erhat" data-k="${k}" opacity="0"><g transform="translate(${228 + k * 22} ${(174 + Math.pow((228 + k * 22 - 306) / 115, 2) * 70).toFixed(1)}) scale(.62)">${ok ? egHat() : ""}</g></g>`).join("") +
        (ok ? `<g class="errock"><g transform="translate(306 340) scale(.62)">${egRock("per")}</g></g>` : "") +
        [0, 1, 2].map(k => `<circle class="erfl" cx="${250 + k * 50}" cy="${210 + (k % 2) * 14}" r="22" fill="url(#bbflper)" opacity="0"/>`).join("") +
        `<g class="er8" opacity="0"><rect x="50" y="8" width="300" height="64" rx="32" fill="#2A2018" stroke="#FFE7A0" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFE7A0">8 BUSHRANGERS</text></g>` +
        `<g class="ergold" opacity="0"><rect x="25" y="8" width="350" height="64" rx="32" fill="#F0C75A" stroke="#1B120C" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#1B120C">THE GOLD ESCORT</text></g>`;
    })(),
    bartcoach: (() => { // hook prop (143.json): see the bart block in template.html. A red stagecoach with its horses on a dusk road, the treasure box glowing under the driver's seat, and the faceless flour-sack robber with a shotgun in front, all from frame 1; a 28 ROBBERIES tag on rob_cue; a green 0 SHOTS FIRED tag on shot_cue; a red ? pops over the robber on catch_cue
      const ok = typeof bbCoach === "function";
      return `<defs>${ok ? bbDefs("pbc") : ""}</defs>` +
        `<ellipse cx="190" cy="250" rx="200" ry="170" fill="#120C06" opacity=".3"/><ellipse class="bcglow" cx="208" cy="214" rx="110" ry="80" fill="url(#bbhpbc)" opacity=".7"/>` +
        `<path d="M20 300 Q160 290 300 300" stroke="#8A6640" stroke-width="8" stroke-linecap="round" opacity=".7"/><path d="M0 392 L340 392" stroke="#8A6640" stroke-width="10" stroke-linecap="round" opacity=".8"/>` +
        (ok ? `<g transform="translate(122 300) scale(.45)">${bbHorses(0)}</g><g transform="translate(235 300) scale(.45)">${bbCoach("pbc", 0)}</g><g class="bcrob"><g transform="translate(96 398) scale(1.15)">${bbBandit()}</g></g>` : "") +
        `<g class="bcq" opacity="0"><text x="96" y="140" text-anchor="middle" font-family="Inter" font-weight="900" font-size="120" fill="#E5534B" stroke="#FFFFFF" stroke-width="5">?</text></g>` +
        `<g class="bc28" opacity="0"><rect x="60" y="8" width="280" height="64" rx="32" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1B120C">28 ROBBERIES</text></g>` +
        `<g class="bc0" opacity="0"><rect x="50" y="8" width="300" height="64" rx="32" fill="#2E9E5B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFFFFF">0 SHOTS FIRED</text></g>`;
    })(),
    pharaohband: (() => { // hook prop (141.json): see the pharaoh block in template.html. A gold band with a blue lapis bead (phBandSvg) glowing on a stone museum plinth from frame 1; a 3,000 YEARS tag on surv_cue; on melt_cue the band glows red hot, slumps and turns into a puddle of gold, heat shimmers rise and a MELTED! tag replaces the years tag
      return `<defs><radialGradient id="pbgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><radialGradient id="pbhot" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFB02E" stop-opacity=".85"/><stop offset="1" stop-color="#E8590C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="pbglow" cx="200" cy="230" rx="200" ry="170" fill="url(#pbgl)" opacity=".6"/><ellipse class="pbhot" cx="200" cy="260" rx="190" ry="130" fill="url(#pbhot)" opacity="0"/>` +
        `<rect x="90" y="300" width="220" height="92" rx="6" fill="#C9BFA8" stroke="#6E6450" stroke-width="6"/><rect x="76" y="290" width="248" height="22" rx="6" fill="#D9CFB8" stroke="#6E6450" stroke-width="6"/>` +
        `<g class="pbband"><g transform="translate(200 220) scale(1.2)">${phBandSvg("pbb")}</g></g>` +
        `<g class="pblump" opacity="0"><path d="M90 290 Q100 262 150 258 Q200 246 252 258 Q304 264 310 290 Z" fill="#E3B54A" stroke="#7A5210" stroke-width="5"/><ellipse cx="170" cy="268" rx="34" ry="7" fill="#FFF0B8" opacity=".8"/><path d="M150 290 Q170 300 190 290" fill="#FF8A3D" opacity=".7"/></g>` +
        `<g class="pbheat" opacity="0">${[130, 200, 270].map(x => `<path d="M${x} 250 Q${x - 14} 220 ${x} 190 Q${x + 14} 160 ${x} 130" stroke="#FF8A3D" stroke-width="8" fill="none" stroke-linecap="round"/>`).join("")}</g>` +
        `<g class="pbyrs" opacity="0"><rect x="70" y="8" width="260" height="64" rx="32" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1B120C">3,000 YEARS</text></g>` +
        `<g class="pbtag" opacity="0"><rect x="80" y="8" width="240" height="64" rx="32" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#FFFFFF">MELTED!</text></g>`;
    })(),
    celticcase: (() => { // hook prop (140.json): see the manching block in template.html. A glass display case on a plinth with a heap of plain cup-shaped gold coins (mcPile) glowing from frame 1; on stole_cue the coins blink out to a dotted outline with ?; on nine_cue a GONE IN 9 MIN tag pops; on alarm_cue a grey silent bell with a red slash pops
      return `<defs><radialGradient id="ccgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="ccglow" cx="200" cy="240" rx="200" ry="170" fill="url(#ccgl)" opacity=".6"/>` +
        `<rect x="70" y="300" width="260" height="86" rx="8" fill="#2A2F3A" stroke="#151820" stroke-width="6"/><rect x="82" y="310" width="236" height="8" fill="#F0C75A" opacity=".7"/>` +
        `<g class="cccoins"><g transform="translate(200 300)">${typeof mcPile === "function" ? mcPile(40, 210, 90, 17, 11) : ""}</g></g>` +
        `<g class="ccpuff" opacity="0">${[[-80, -40], [80, -40], [0, -90], [-40, -10], [40, -10]].map(q => `<circle cx="${200 + q[0]}" cy="${290 + q[1]}" r="22" fill="#D8CFC0"/>`).join("")}</g>` +
        `<g class="ccdot" opacity="0"><ellipse cx="200" cy="250" rx="110" ry="50" fill="none" stroke="#F0C75A" stroke-width="6" stroke-dasharray="14 12"/><text x="200" y="232" text-anchor="middle" font-family="Inter" font-weight="900" font-size="90" fill="#F0C75A">?</text></g>` +
        `<rect x="82" y="130" width="236" height="170" fill="#BFE0FF" fill-opacity=".16" stroke="#DDEEFF" stroke-width="6"/><path d="M100 150 L140 150 M100 166 L120 166" stroke="#FFFFFF" stroke-width="5" opacity=".6"/>` +
        `<g class="ccbell" opacity="0"><g transform="translate(352 230) scale(.48)">${typeof mcBell === "function" ? mcBell(false) : ""}<path d="M-100 -200 L100 0" stroke="#E5534B" stroke-width="22" stroke-linecap="round" transform="translate(0 0)"/></g></g>` +
        `<g class="cctag" opacity="0"><rect x="50" y="8" width="300" height="64" rx="32" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFFFFF">GONE IN 9 MIN</text></g>`;
    })(),
    louvrecrown: (() => { // hook prop (134.json): see the louvre block in template.html. A gold crown (egCrownSvg) on a red cushion in a glass case from frame 1; on stole_cue a hole cracks in the glass and the crown lifts out through it; on drop_cue it falls to the floor, lands bent (egCrownSvg bend 1), dust puffs and a DROPPED! tag pops
      const n = "plc";
      return `<defs><radialGradient id="lcgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".7"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><linearGradient id="lcgs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E8F4FF" stop-opacity=".34"/><stop offset="1" stop-color="#9CC4E8" stop-opacity=".14"/></linearGradient></defs>` +
        `<ellipse class="lcglow" cx="200" cy="230" rx="190" ry="170" fill="url(#lcgl)" opacity=".6"/>` +
        `<path d="M10 386 L390 386" stroke="#5A4A3A" stroke-width="6" stroke-linecap="round" opacity=".7"/>` +
        `<g class="lccase"><rect x="96" y="300" width="208" height="62" rx="6" fill="#2A2F3A" stroke="#151820" stroke-width="5"/><rect x="104" y="308" width="192" height="8" fill="#F0C75A" opacity=".7"/>` +
        `<ellipse cx="200" cy="300" rx="92" ry="14" fill="#A61E2A" stroke="#5E0E16" stroke-width="4"/>` +
        `<rect x="106" y="96" width="188" height="204" fill="url(#lcgs)" stroke="#E6F3FF" stroke-width="5"/><path d="M126 116 L176 116 M126 128 L150 128" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".6"/></g>` +
        `<g class="lchole" opacity="0"><circle cx="200" cy="150" r="30" fill="#0E1626" opacity=".55" stroke="#FFFFFF" stroke-width="4"/><path d="M200 150 L150 106 M200 150 L262 112 M200 150 L282 182 M200 150 L124 196 M200 150 L214 238" stroke="#FFFFFF" stroke-width="3" opacity=".85"/></g>` +
        `<g class="lccrown"><g transform="translate(200 292) scale(.56)">${egCrownSvg(n + "a", 0)}</g></g>` +
        `<g class="lcbent" opacity="0"><g transform="translate(200 386) scale(.56)">${egCrownSvg(n + "b", 1)}</g></g>` +
        `<g class="lcdust" opacity="0">${[-1, 1].map(s => `<circle cx="${200 + s * 90}" cy="376" r="18" fill="#D8CFC0"/><circle cx="${200 + s * 120}" cy="370" r="12" fill="#D8CFC0"/>`).join("")}</g>` +
        `<g class="lctag" opacity="0"><rect x="90" y="8" width="220" height="64" rx="32" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#FFFFFF">DROPPED!</text></g>`;
    })(),
    fieldsbag: (() => { // hook prop (135.json): see the fields block in template.html. A gold prize medal (nobelMedalMarkup mirrored, no lettering) standing on a closed brown briefcase from frame 1; on gone_cue both blink out to dotted outlines with a ? and a GONE! tag pops
      return `<defs><radialGradient id="fbgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="fbclip"><circle cx="200" cy="150" r="92"/></clipPath></defs>` +
        `<ellipse class="fbglow" cx="200" cy="220" rx="200" ry="180" fill="url(#fbgl)" opacity=".6"/>` +
        `<path d="M10 386 L390 386" stroke="#5A4A3A" stroke-width="6" stroke-linecap="round" opacity=".7"/>` +
        `<g class="fball"><path d="M160 270 L160 250 Q160 240 170 240 L230 240 Q240 240 240 250 L240 270" fill="none" stroke="#3E220C" stroke-width="12"/>` +
        `<rect x="70" y="270" width="260" height="116" rx="16" fill="#7A4A22" stroke="#3E220C" stroke-width="7"/><path d="M70 310 L330 310" stroke="#3E220C" stroke-width="5" opacity=".6"/><rect x="100" y="300" width="30" height="20" rx="4" fill="#F0C75A" stroke="#7A5210" stroke-width="3"/><rect x="270" y="300" width="30" height="20" rx="4" fill="#F0C75A" stroke="#7A5210" stroke-width="3"/>` +
        `<g transform="translate(200 150) scale(-1 1)">${nobelMedalMarkup("fbm", 88)}</g><g clip-path="url(#fbclip)"><rect class="fbshine" x="-80" y="40" width="40" height="240" fill="#FFFFFF" opacity=".45" transform="skewX(-18)"/></g></g>` +
        `<g class="fbpuff" opacity="0">${[[-120, 0], [120, 0], [-60, -110], [60, -120], [0, 90]].map(q => `<circle cx="${200 + q[0]}" cy="${250 + q[1]}" r="26" fill="#D8CFC0"/>`).join("")}</g>` +
        `<g class="fbdot" opacity="0"><circle cx="200" cy="150" r="92" fill="none" stroke="#F0C75A" stroke-width="6" stroke-dasharray="14 12"/><rect x="70" y="270" width="260" height="116" rx="16" fill="none" stroke="#F0C75A" stroke-width="6" stroke-dasharray="14 12"/><text x="200" y="185" text-anchor="middle" font-family="Inter" font-weight="900" font-size="100" fill="#F0C75A">?</text></g>` +
        `<g class="fbtag" opacity="0"><rect x="100" y="296" width="200" height="64" rx="32" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="340" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#FFFFFF">GONE!</text></g>`;
    })(),
    domushole: (() => { // hook prop (137.json): see the domus block in template.html. A hillside cut open: grass on top, a little faceless figure standing on it, and under the earth a buried golden painted room that glows from frame 1; shine on gold_cue; LOST FOR CENTURIES tag on lost_cue; on fall_cue a crack opens and the figure drops into the room, dust puffs and the room lights up
      return `<defs><radialGradient id="dhgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><linearGradient id="dhe" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A5636"/><stop offset="1" stop-color="#3E2A18"/></linearGradient><clipPath id="dhclip"><rect x="10" y="150" width="380" height="244" rx="26"/></clipPath></defs>` +
        `<rect x="10" y="150" width="380" height="244" rx="26" fill="url(#dhe)" stroke="#2A1C10" stroke-width="5"/>` +
        `<g clip-path="url(#dhclip)">${[[60, 200], [330, 210], [110, 370], [300, 372], [40, 300], [360, 300]].map(q => `<ellipse cx="${q[0]}" cy="${q[1]}" rx="16" ry="9" fill="#5E4026"/>`).join("")}` +
        `<ellipse class="dhglow" cx="200" cy="300" rx="190" ry="110" fill="url(#dhgl)" opacity=".55"/>` +
        `<g class="dhroom" transform="translate(80 236)">${dmRoomSvg("dh", 240, 140)}</g><rect class="dhdim" x="80" y="236" width="240" height="140" fill="#140E06" opacity=".35"/>` +
        `<rect class="dhshine" x="-60" y="220" width="34" height="180" fill="#FFFFFF" opacity="0" transform="skewX(-18)"/>` +
        `<path class="dhcrack" d="M200 150 L190 170 L208 186 L194 206 L204 226 L200 240" stroke="#140E06" stroke-width="10" fill="none" stroke-linejoin="round" opacity="0"/>` +
        `<g class="dhpuff" opacity="0">${[[-30, 0], [30, 0], [0, -16], [-14, 14], [16, 14]].map(q => `<circle cx="${200 + q[0]}" cy="${360 + q[1]}" r="16" fill="#D8CFC0"/>`).join("")}</g></g>` +
        `<path d="M10 154 Q100 136 200 146 Q300 156 390 140 L390 172 L10 172 Z" fill="#4E8A3A" stroke="#2E5A22" stroke-width="5"/>` +
        `${[40, 90, 150, 250, 310, 360].map(x => `<path d="M${x} 150 l-6 -16 M${x} 150 l2 -18 M${x} 150 l8 -14" stroke="#6FB04E" stroke-width="4" stroke-linecap="round"/>`).join("")}` +
        `<g class="dhboy"><g transform="scale(.62)">${dmFigureSvg()}</g></g>` +
        `<g class="dhtag" opacity="0"><rect x="16" y="18" width="368" height="64" rx="32" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="61" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#FFFFFF">LOST FOR CENTURIES</text></g>`;
    })(),
    starclasp: (() => {
      // hook and loop prop (132.json): a gold chain ending in a clasp tag stamped with a tiny star mark and 750; a magnifier over the tag shows the star in a flattened hexagon with 00 CE; on star_cue the star flashes and the lens punches in; a WHO MADE IT? pill on made_cue
      let links = "";
      for (let k = 0; k < 7; k++) { const u = k / 6, x = -6 + 150 * u, y = 40 + 150 * u * u, r = (Math.atan2(300 * u + 1e-3, 150) * 180 / Math.PI).toFixed(1); links += `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${r})"><ellipse rx="22" ry="12" fill="none" stroke="#5E3F0A" stroke-width="11"/><ellipse rx="22" ry="12" fill="none" stroke="url(#pscg)" stroke-width="6"/></g>`; }
      return `<defs><linearGradient id="pscg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="psch" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="pscclip"><circle cx="200" cy="207" r="134"/></clipPath></defs>` +
        `<ellipse class="scglow" cx="200" cy="210" rx="200" ry="190" fill="url(#psch)" opacity=".6"/>` +
        `<g class="scall">${links}<circle cx="160" cy="196" r="16" fill="none" stroke="#5E3F0A" stroke-width="12"/><circle cx="160" cy="196" r="16" fill="none" stroke="url(#pscg)" stroke-width="7"/>` +
        `<circle cx="200" cy="207" r="134" fill="#2A2116"/><g clip-path="url(#pscclip)"><rect x="60" y="100" width="280" height="214" rx="26" fill="url(#pscg)" stroke="#7A5512" stroke-width="8"/><path d="M80 124 Q200 106 320 124" stroke="#FFFFFF" stroke-width="8" fill="none" stroke-linecap="round" opacity=".55"/>` +
        `<g class="scmark"><g transform="translate(200 180) scale(.47)">${itMarkSvg({ num: "00", prov: "CE", ink: "#5A3A0A" })}</g></g>` +
        `<rect x="140" y="232" width="120" height="58" rx="10" fill="none" stroke="#6A4A0E" stroke-width="6"/><text x="200" y="279" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#6A4A0E">750</text>` +
        `<path class="scstar" d="${itStarPath(142.7, 181.9, 38, 15)}" fill="#FFFFFF" opacity="0"/><rect class="scshine" x="-60" y="90" width="40" height="240" fill="#FFFFFF" opacity=".35" transform="skewX(-18)"/></g>` +
        `<circle cx="200" cy="207" r="134" fill="none" stroke="#1B120C" stroke-width="22"/><circle cx="200" cy="207" r="134" fill="none" stroke="#DDE3EA" stroke-width="9"/><path d="M110 140 A110 110 0 0 1 180 86" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" opacity=".7"/>` +
        `<path d="M298 305 L372 379" stroke="#1B120C" stroke-width="40" stroke-linecap="round"/><path d="M298 305 L372 379" stroke="#6E4A22" stroke-width="26" stroke-linecap="round"/></g>` +
        `<g class="scmade" opacity="0"><rect x="146" y="6" width="250" height="66" rx="33" fill="#F0C75A" stroke="#FFFFFF" stroke-width="5"/><text x="271" y="50" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#1B120C">WHO MADE IT?</text></g>`;
    })(),
    zujin2: (() => {
      // hook prop (165.json): see the zujin block in template.html. Split backdrop, HONG KONG left and MAINLAND CHINA right; two identical gold bangles, each with a white tag reading 足金 (drawn as paths) and "zu jin" over an empty dashed number box, from frame 1. Both tags pulse on flip_cue; on hk_cue a green 999 stamp thumps into the left box; on cn_cue a red 990 stamp thumps into the right box with a flash and a shake
      const tg = (cx, cls, num, col) => `<g class="${cls}"><path d="M${cx + 46} 292 Q${cx + 60} 266 ${cx + 44} 236" stroke="#8A6A40" stroke-width="4" fill="none"/><g transform="rotate(${cls === "zjtl" ? -4 : 4} ${cx} 160)"><rect x="${cx - 74}" y="70" width="148" height="176" rx="16" fill="#FFFDF6" stroke="#2A2118" stroke-width="6"/><circle cx="${cx - 54}" cy="88" r="7" fill="none" stroke="#2A2118" stroke-width="4"/>` +
        ckChars(cx, 124, 58, "#B3261E") +
        `<text x="${cx}" y="180" text-anchor="middle" font-family="Inter" font-weight="900" font-size="22" fill="#2A2118">zu jin</text>` +
        `<rect x="${cx - 50}" y="190" width="100" height="46" rx="8" fill="none" stroke="#7A6E5A" stroke-width="4" stroke-dasharray="9 7"/>` +
        `<g class="${cls}s" opacity="0"><rect x="${cx - 54}" y="188" width="108" height="50" rx="10" fill="#FFFFFF" stroke="${col}" stroke-width="6"/><text x="${cx}" y="226" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="${col}">${num}</text></g>` +
        `<rect class="${cls}f" x="${cx - 74}" y="70" width="148" height="176" rx="16" fill="#FFFFFF" opacity="0"/></g></g>`;
      const bang = (cx) => `<g transform="translate(${cx} 318)"><ellipse rx="70" ry="30" fill="none" stroke="#5E3F0A" stroke-width="26"/><ellipse rx="70" ry="30" fill="none" stroke="url(#pzjg)" stroke-width="18"/><path d="M-60 -12 Q-28 -30 22 -29" stroke="#FFFFFF" stroke-width="5" fill="none" stroke-linecap="round" opacity=".6"/></g>`;
      return `<defs><linearGradient id="pzjg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pzjh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="pzjc"><rect x="4" y="4" width="392" height="392" rx="26"/></clipPath></defs>` +
        `<g clip-path="url(#pzjc)"><rect x="0" y="0" width="200" height="400" fill="#22304A"/><rect x="200" y="0" width="200" height="400" fill="#3A2230"/></g>` +
        `<rect x="4" y="4" width="392" height="392" rx="26" fill="none" stroke="#F0C75A" stroke-width="4" opacity=".6"/><path d="M200 14 L200 390" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="12 9" opacity=".6"/>` +
        `<rect x="22" y="16" width="156" height="40" rx="20" fill="#FFFFFF"/><text x="100" y="44" text-anchor="middle" font-family="Inter" font-weight="900" font-size="20" fill="#1B120C">HONG KONG</text>` +
        `<rect x="214" y="16" width="172" height="40" rx="20" fill="#FFFFFF"/><text x="300" y="44" text-anchor="middle" font-family="Inter" font-weight="900" font-size="18" fill="#1B120C">MAINLAND CHINA</text>` +
        `<ellipse class="zjgl" cx="100" cy="250" rx="110" ry="110" fill="url(#pzjh)" opacity=".5"/><ellipse class="zjgr" cx="300" cy="250" rx="110" ry="110" fill="url(#pzjh)" opacity=".5"/>` +
        `<g class="zjall">${bang(100)}${bang(300)}${tg(100, "zjtl", "999", "#2FA36B")}${tg(300, "zjtr", "990", "#E5534B")}</g>`;
    })(),
    chukkam: (() => {
      // hook prop (145.json): a gold bangle lying flat with a white tag on a string; the tag reads the characters 足金 (drawn as paths) with "Chuk Kam" under them and an empty dashed box where a number would be. Tag pulses on flip_cue; the box blinks with a red ? on num_cue; on stamp_cue a red 999 stamp thumps into the box with a flash and a BY LAW pill
      return `<defs><linearGradient id="pckg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pckh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse cx="150" cy="350" rx="150" ry="40" fill="#120C06" opacity=".35"/><ellipse class="ckglow" cx="140" cy="300" rx="160" ry="120" fill="url(#pckh)" opacity=".6"/>` +
        `<g class="ckall"><g transform="translate(118 318)"><ellipse rx="104" ry="44" fill="none" stroke="#5E3F0A" stroke-width="36"/><ellipse rx="104" ry="44" fill="none" stroke="url(#pckg)" stroke-width="26"/><path d="M-90 -18 Q-40 -42 30 -40" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round" opacity=".6"/></g>` +
        `<path d="M178 300 Q200 250 182 200" stroke="#8A6A40" stroke-width="5" fill="none"/>` +
        `<g class="cktag"><g transform="rotate(-5 262 160)"><rect x="152" y="34" width="220" height="252" rx="22" fill="#FFFDF6" stroke="#2A2118" stroke-width="7"/><circle cx="178" cy="60" r="10" fill="none" stroke="#2A2118" stroke-width="5"/>` +
        ckChars(262, 116, 92, "#B3261E") +
        `<text x="262" y="192" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#2A2118">Chuk Kam</text>` +
        `<rect class="ckbox" x="196" y="208" width="132" height="62" rx="10" fill="none" stroke="#7A6E5A" stroke-width="5" stroke-dasharray="12 9"/>` +
        `<text class="ckq" x="262" y="254" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#E5534B" opacity="0">?</text>` +
        `<g class="ckstamp" opacity="0"><rect x="194" y="206" width="136" height="66" rx="12" fill="#FFFFFF" stroke="#E5534B" stroke-width="7"/><text x="262" y="256" text-anchor="middle" font-family="Inter" font-weight="900" font-size="50" fill="#E5534B">999</text></g>` +
        `<rect class="ckflash" x="152" y="34" width="220" height="252" rx="22" fill="#FFFFFF" opacity="0"/></g></g></g>` +
        `<g class="cklaw" opacity="0"><rect x="6" y="10" width="146" height="62" rx="31" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="79" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#FFFFFF">BY LAW</text></g>`;
    })(),
    tutbundle: (() => { // hook prop (155.json): see the tutrings block in template.html. A knotted linen bundle of plain gold rings glows in a dark tomb corner with two rings spilled in front, from frame 1, under a KING TUT'S TOMB tag; on broke_cue the stones shake and dust falls; on left_cue a red LEFT BEHIND stamp slams and the rings flash
      const ok = typeof ttBundle === "function";
      return `<defs>${ok ? ttGrad("tbpg") : ""}<radialGradient id="tbph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<rect x="10" y="80" width="380" height="310" rx="30" fill="#2A2016"/>` + [0, 1, 2].map(k => `<path d="M10 ${150 + k * 70} L390 ${150 + k * 70}" stroke="#3A2C1E" stroke-width="4"/>`).join("") +
        `<rect x="10" y="330" width="380" height="60" fill="#1A140E"/>` +
        `<ellipse class="tbglow" cx="200" cy="270" rx="190" ry="120" fill="url(#tbph)" opacity=".65"/>` +
        `<g class="tbdust" opacity="0">` + [60, 120, 190, 260, 330].map((x, k) => `<circle cx="${x}" cy="${100 + k * 12}" r="${4 + k % 3}" fill="#C9B48A"/>`).join("") + `</g>` +
        `<g class="tbbundle"><g transform="translate(200 340) scale(.95)">${ok ? ttBundle("tbpg") : ""}</g></g>` +
        (ok ? `<g class="tbrings"><g transform="translate(92 352) rotate(-14)">${ttRing(24, "tbpg")}</g><g transform="translate(312 356) rotate(10)">${ttRing(22, "tbpg")}</g></g>` : "") +
        `<rect x="10" y="80" width="380" height="310" rx="30" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/>` +
        `<g class="tbtag"><rect x="50" y="8" width="300" height="64" rx="32" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#1B120C">KING TUT'S TOMB</text></g>` +
        `<g class="tbstamp" opacity="0"><rect x="60" y="176" width="280" height="70" rx="12" fill="#FFFFFF" fill-opacity=".9" stroke="#E5534B" stroke-width="8"/><text x="200" y="226" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#E5534B">LEFT BEHIND</text></g>`;
    })(),
    toothring: (() => { // hook prop (156.json): see the goldcare block in template.html. A plain gold ring lies on a white sink edge against bathroom tiles, with a toothbrush carrying a blob of paste beside it, from frame 1, under a CLEANING HACK tag; on scrub_cue the brush scrubs the band and three fine scratch lines glint; on hack_cue the tag shakes and a red ? pops
      const ok = typeof ttRing === "function" && typeof gkBrush === "function";
      return `<defs>${ok ? ttGrad("gcpg") : ""}<clipPath id="gcpclip"><rect x="10" y="80" width="380" height="310" rx="30"/></clipPath></defs>` +
        `<g clip-path="url(#gcpclip)">${ok ? gkTiles(400, 400) : ""}<rect x="0" y="300" width="400" height="100" fill="#F4F1EA"/><rect x="0" y="296" width="400" height="10" fill="#FFFFFF"/></g>` +
        `<g class="gcpring"><g transform="translate(150 318)">${ok ? ttRing(78, "gcpg") : ""}</g>` +
        `<g class="gcpscr" opacity="0"><path d="M98 300 L150 290" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/><path d="M112 352 L178 340" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/><path d="M190 300 L224 318" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/><path d="M80 330 L96 322" stroke="#7A5210" stroke-width="3" stroke-linecap="round"/></g>` +
        `<g class="gcpglint" opacity="0"><path d="M150 268 l6 18 l18 6 l-18 6 l-6 18 l-6 -18 l-18 -6 l18 -6 z" fill="#FFFFFF"/></g></g>` +
        `<g class="gcpbrush"><g transform="translate(280 250) rotate(-18) scale(.72)">${ok ? gkBrush(false, true) : ""}</g></g>` +
        `<rect x="10" y="80" width="380" height="310" rx="30" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/>` +
        `<g class="gcptag"><rect x="60" y="8" width="280" height="64" rx="32" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#1B120C">CLEANING HACK</text></g>` +
        `<g class="gcpq" opacity="0"><text x="352" y="140" text-anchor="middle" font-family="Inter" font-weight="900" font-size="120" fill="#E5534B" stroke="#FFFFFF" stroke-width="7" paint-order="stroke">?</text></g>`;
    })(),
    stovebars: (() => {
      // hook and loop prop (177.json): see the alpgold block in template.html. A generic green tiled stove (rgStove) with two gold bars in its open door, from frame 1, in a warm glow; on stove_cue the fire flares, smoke puffs out of the door and the bars jump forward with a shine. ghost: true shows the stove with an empty door and a red ? pops on q_cue
      const ok = typeof rgStove === "function";
      return `<defs>${typeof cwGrad === "function" ? cwGrad("prgg") : ""}<radialGradient id="prgh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="rgglow" cx="200" cy="300" rx="190" ry="150" fill="url(#prgh)" opacity=".55"/>` +
        `<g class="rgall"><g transform="translate(200 392) scale(.92)">${ok ? rgStove("url(#prgg)") : ""}</g></g>` +
        `<g class="rgsm">${[[150, 250], [250, 240], [200, 210], [130, 200], [270, 190]].map(p => `<circle cx="${p[0]}" cy="${p[1]}" r="30" fill="#C8CCD4" opacity="0"/>`).join("")}</g>` +
        `<g class="rgq" opacity="0"><text x="200" y="250" text-anchor="middle" font-family="Inter" font-weight="900" font-size="150" fill="#E5534B" stroke="#FFFFFF" stroke-width="7" paint-order="stroke">?</text></g>`;
    })(),
    cellarhoard: (() => {
      // hook and loop prop (179.json): see the cheapside block in template.html. A cut-away London cellar: a cracked stone floor with gold jewellery glowing under it and a pickaxe raised, from frame 1; on hit_cue the pickaxe strikes and the floor shakes; on burst_cue the slab splits and the jewels (chJewels) burst up in a glow with sparkles. ghost: true shows the broken floor over an empty dark hole, and a red ? pops on q_cue
      const ok = typeof chJewels === "function";
      return `<defs>${typeof cwGrad === "function" ? cwGrad("pchg") : ""}<radialGradient id="pchh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<rect x="10" y="40" width="380" height="350" rx="24" fill="#3A2A20"/>` + [0, 1, 2, 3].map(r => [0, 1, 2, 3].map(c => `<rect x="${20 + c * 92 - (r % 2) * 46}" y="${50 + r * 50}" width="86" height="44" rx="4" fill="#5A3A2A" opacity=".55"/>`).join("")).join("") +
        `<rect x="10" y="250" width="380" height="140" fill="#1A120A"/>` +
        `<ellipse class="chpglow" cx="200" cy="290" rx="190" ry="110" fill="url(#pchh)" opacity=".5"/>` +
        `<g class="chpjw"><g transform="translate(200 300) scale(.62)">${ok ? chJewels("pchg") : ""}</g></g>` +
        `<g class="chpslabL"><path d="M10 240 L196 240 L180 270 L204 300 L10 300 Z" fill="#6E5A48" stroke="#2A1E14" stroke-width="5" stroke-linejoin="round"/></g>` +
        `<g class="chpslabR"><path d="M390 240 L196 240 L180 270 L204 300 L390 300 Z" fill="#6E5A48" stroke="#2A1E14" stroke-width="5" stroke-linejoin="round"/></g>` +
        `<path class="chpcrack" d="M196 240 L180 270 L204 300" stroke="#FFD24A" stroke-width="5" fill="none" opacity=".8"/>` +
        `<g class="chppick" transform="translate(320 330) rotate(-50) scale(.6)"><g>${typeof chPick === "function" ? chPick() : ""}</g></g>` +
        `<g class="chpsp">${[[90, 150], [310, 140], [200, 90], [60, 220], [340, 220]].map(p => `<path transform="translate(${p[0]} ${p[1]})" d="M0 -18 L4 -4 L18 0 L4 4 L0 18 L-4 4 L-18 0 L-4 -4Z" fill="#FFF6C8" opacity="0"/>`).join("")}</g>` +
        `<g class="chpq" opacity="0"><text x="200" y="230" text-anchor="middle" font-family="Inter" font-weight="900" font-size="150" fill="#E5534B" stroke="#FFFFFF" stroke-width="7" paint-order="stroke">?</text></g>` +
        `<rect x="10" y="40" width="380" height="350" rx="24" fill="none" stroke="#F0C75A" stroke-width="4" opacity=".6"/>`;
    })(),
    tutking: (() => {
      // hook prop (183.json): see the cairo2011 block in template.html. A generic gilded young king on a papyrus skiff (ckKing) on a sandstone plinth in a warm glow, from frame 1; it shines on shine_cue; on gone_cue it flickers out and leaves a dashed gold outline; on museum_cue a stone pill EGYPTIAN MUSEUM, CAIRO thuds in at the top
      const ok = typeof ckKing === "function";
      return `<defs>${ok ? cwGrad("ptkg") : ""}<radialGradient id="ptkh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="tkglow" cx="200" cy="230" rx="190" ry="190" fill="url(#ptkh)" opacity=".55"/>` +
        `<rect x="70" y="360" width="260" height="38" rx="4" fill="#B98A52" stroke="#5A3E22" stroke-width="5"/><rect x="58" y="348" width="284" height="16" rx="3" fill="#D2A86A" stroke="#5A3E22" stroke-width="4"/>` +
        `<g class="tkall"><g class="tksolid"><g transform="translate(200 348) scale(.84)">${ok ? ckKing("ptkg") : ""}</g></g>` +
        `<g class="tkghost" opacity="0"><g transform="translate(200 348) scale(.84)">${ok ? ckKing("", { dash: true }) : ""}</g></g></g>` +
        `<g class="tksp">${[[90, 120], [320, 110], [300, 260], [80, 250]].map(p => `<path transform="translate(${p[0]} ${p[1]})" d="M0 -16 L4 -4 L16 0 L4 4 L0 16 L-4 4 L-16 0 L-4 -4Z" fill="#FFF6C8" opacity="0"/>`).join("")}</g>` +
        `<g class="tkpill" opacity="0"><rect x="34" y="354" width="332" height="44" rx="22" fill="#E9D3A6" stroke="#5A3E22" stroke-width="4"/><text x="200" y="384" text-anchor="middle" font-family="Inter" font-weight="900" font-size="22" fill="#3A2614">EGYPTIAN MUSEUM, CAIRO</text></g>`;
    })(),
    nedcoffin: (() => {
      // hook and loop prop (176.json): see the nedjem block in template.html. A generic gilded coffin (ndCoffin) standing in a lit glass museum case, from frame 1; it shines on coffin_cue; on stole_cue the case flashes red and a red STOLEN stamp slams across. ghost: true shows a dashed outline instead, and a red ? pops on q_cue
      const ok = typeof ndCoffin === "function";
      return `<defs>${ok ? cwGrad("pndg") : ""}<radialGradient id="pndh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="ndglow" cx="200" cy="210" rx="190" ry="200" fill="url(#pndh)" opacity=".55"/>` +
        `<rect x="96" y="376" width="208" height="20" rx="4" fill="#2A2E3E" stroke="#5A6078" stroke-width="4"/>` +
        `<g class="ndall"><g class="ndsolid"><g transform="translate(200 376) scale(.6)">${ok ? ndCoffin("pndg") : ""}</g></g>` +
        `<g class="ndghost" opacity="0"><g transform="translate(200 376) scale(.6)">${ok ? ndCoffin("", { dash: true }) : ""}</g></g></g>` +
        `<rect class="ndcase" x="112" y="24" width="176" height="352" fill="#CFE8F8" fill-opacity=".12" stroke="#E4F4FF" stroke-width="7"/><path d="M130 50 L180 140 M250 40 L276 90" stroke="#FFFFFF" stroke-width="6" opacity=".4" stroke-linecap="round"/>` +
        `<g class="ndstamp" opacity="0"><g transform="translate(200 230) rotate(-10)"><rect x="-150" y="-44" width="300" height="88" rx="12" fill="#FFFFFF" fill-opacity=".9" stroke="#E5534B" stroke-width="10"/><text y="20" text-anchor="middle" font-family="Inter" font-weight="900" font-size="58" fill="#E5534B">STOLEN</text></g></g>` +
        `<g class="ndq" opacity="0"><text x="200" y="250" text-anchor="middle" font-family="Inter" font-weight="900" font-size="150" fill="#E5534B" stroke="#FFFFFF" stroke-width="7" paint-order="stroke">?</text></g>`;
    })(),
    rimetcup: (() => {
      // hook and loop prop (175.json): see the rimet block in template.html. A generic gold cup (jrCup) on a square green plinth with three stars, from frame 1, in a warm glow; on keep_cue a gold KEPT FOR GOOD ribbon wraps the plinth; on stole_cue the cup flickers out and leaves a dashed gold outline with a red ?. ghost: true starts as the outline (no ribbon); the ? bobs and pops on q_cue
      const ok = typeof jrCup === "function";
      return `<defs>${ok ? cwGrad("prcg") : ""}<radialGradient id="prch" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="rcglow" cx="200" cy="220" rx="200" ry="190" fill="url(#prch)" opacity=".55"/>` +
        `<g class="rcall"><g class="rcsolid"><g transform="translate(200 392) scale(1.08)">${ok ? jrCup("url(#prcg)", "#7A5210", 6) : ""}</g></g>` +
        `<g class="rcghost" opacity="0"><g transform="translate(200 392) scale(1.08)">${ok ? jrCup("", "#F0C75A", 7, { dash: true }) : ""}</g></g>` +
        `<g class="rcrib" opacity="0"><path d="M38 300 L362 300 L350 330 L362 360 L38 360 L50 330Z" fill="#F0C75A" stroke="#7A5210" stroke-width="5" stroke-linejoin="round"/><text x="200" y="342" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#1B120C">KEPT FOR GOOD</text></g>` +
        `<g class="rcq" opacity="0"><text x="200" y="210" text-anchor="middle" font-family="Inter" font-weight="900" font-size="150" fill="#E5534B" stroke="#FFFFFF" stroke-width="7" paint-order="stroke">?</text></g></g>`;
    })(),
    headstone: (() => {
      // hook and loop prop (173.json): see the hatton block in template.html. A blank grey headstone on a night cemetery mound, gold jewellery glinting out from under its base, from frame 1, under a STOLEN JEWELS tag; on gold_cue the jewellery flashes and sparkles; on grave_cue a torch beam lands, the stone shakes and tips back to show more gold
      const ok = typeof htLoot === "function";
      return `<defs>${ok ? cwGrad("phsg") : ""}<radialGradient id="phsh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><linearGradient id="phsb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF6C8" stop-opacity=".7"/><stop offset="1" stop-color="#FFF6C8" stop-opacity="0"/></linearGradient><clipPath id="phsclip"><rect x="10" y="80" width="380" height="310" rx="30"/></clipPath></defs>` +
        `<g clip-path="url(#phsclip)"><rect x="0" y="80" width="400" height="320" fill="#1A1D3A"/><circle cx="330" cy="130" r="26" fill="#F3EBC8"/><path d="M0 330 Q200 300 400 326 L400 400 L0 400Z" fill="#26362A"/>` +
        `<g transform="translate(60 335)">${ok ? htStone(50, 80, false) : ""}</g><g transform="translate(345 330)">${ok ? htStone(44, 70, false) : ""}</g>` +
        `<path class="hsbeam" d="M10 90 L240 330 L150 370Z" fill="url(#phsb)" opacity="0"/>` +
        `<ellipse class="hsglow" cx="200" cy="350" rx="130" ry="55" fill="url(#phsh)" opacity=".6"/>` +
        `<g class="hsloot"><g transform="translate(200 352) scale(1.05)">${ok ? htLoot("phsg") : ""}</g></g>` +
        `<g class="hsstone"><g transform="translate(200 350)">${ok ? htStone(130, 200, true) : ""}</g></g>` +
        `<g class="hsspark" opacity="0">` + [[120, 330], [280, 340], [200, 372], [150, 376]].map(p => `<path transform="translate(${p[0]} ${p[1]})" d="M0 -14 l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4z" fill="#FFFFFF"/>`).join("") + `</g></g>` +
        `<rect x="10" y="80" width="380" height="310" rx="30" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/>` +
        `<g class="hstag"><rect x="70" y="8" width="260" height="64" rx="32" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#1B120C">STOLEN JEWELS</text></g>`;
    })(),
    bahtchain: (() => {
      // hook and loop prop (172.json): a generic gold chain hanging in a U with a white tag reading 1 BAHT, from frame 1; on price_cue a red PRICE? tag pops beside it and a red cross strikes it; on weight_cue the chain bounces, a brass weight icon pops and a green IT'S A WEIGHT pill lands
      return `<defs><linearGradient id="pbcg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pbch" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="bcglow" cx="200" cy="200" rx="200" ry="180" fill="url(#pbch)" opacity=".55"/>` +
        `<g class="bcall"><circle cx="200" cy="40" r="10" fill="#4A3210"/><g class="bcchain"><g transform="translate(200 50)"><path d="M0 0 L-120 40 M0 0 L120 40" stroke="#4A3210" stroke-width="3" opacity=".0"/><g transform="translate(0 0)">${typeof bhChain === "function" ? bhChain(300, 190, "url(#pbcg)", 1.25) : ""}</g></g>` +
        `<g transform="translate(200 250)"><path d="M0 -10 L0 22" stroke="#E8DCC0" stroke-width="4"/><g class="bctag"><rect x="-82" y="20" width="164" height="70" rx="14" fill="#FFFDF6" stroke="#2A2118" stroke-width="5"/><circle cx="-60" cy="40" r="6" fill="none" stroke="#2A2118" stroke-width="3"/><text x="8" y="70" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#2A2118">1 BAHT</text></g></g></g></g>` +
        `<g class="bcprice" opacity="0"><rect x="125" y="344" width="150" height="62" rx="14" fill="#FFFFFF" stroke="#B3261E" stroke-width="5"/><text x="200" y="387" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#B3261E">PRICE?</text><path class="bccross" d="M131 350 L269 400 M269 350 L131 400" stroke="#E5534B" stroke-width="10" stroke-linecap="round" opacity="0"/></g>` +
        `<g class="bcwt" opacity="0">${typeof bhWeight === "function" ? bhWeight(90, "") : ""}</g>` +
        `<g class="bcpill" opacity="0"><rect x="70" y="350" width="260" height="62" rx="31" fill="#2FA36B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="392" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFFFFF">IT'S A WEIGHT</text></g>`;
    })(),
    tolabal: (() => {
      // hook and loop prop (154.json): a brass balance; a gold bar stamped 1 TOLA sits on the left pan from frame 1 and the beam leans to it; on silver_cue a generic silver coin (RUPEE, 180 grains) drops onto the right pan; the beam swings and settles dead level; SAME WEIGHT pill on coin_cue
      const B = "url(#ptbb)", L = 132, py = 150;
      const pan = (cls) => `<g class="${cls}"><path d="M0 0 L${-L * .42} ${L * .62} M0 0 L${L * .42} ${L * .62}" stroke="#4A3210" stroke-width="4"/><circle r="7" fill="#4A3210"/><path d="M${-L * .5} ${L * .62} Q0 ${L * .84} ${L * .5} ${L * .62} Z" fill="${B}" stroke="#4A3210" stroke-width="5" stroke-linejoin="round"/>${cls === "tbpl" ? `<g transform="translate(0 ${(L * .62 - 23).toFixed(1)})">${tlBar(108, "1 TOLA", "url(#ptbg)")}</g>` : ""}</g>`;
      return `<defs><linearGradient id="ptbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="ptbs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#C9D0DA"/><stop offset="1" stop-color="#7E8896"/></linearGradient><linearGradient id="ptbb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8C46A"/><stop offset="1" stop-color="#8A6420"/></linearGradient><radialGradient id="ptbh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="tbglow" cx="200" cy="230" rx="200" ry="170" fill="url(#ptbh)" opacity=".55"/>` +
        `<g class="tball"><rect x="191" y="${py}" width="18" height="190" rx="8" fill="${B}" stroke="#4A3210" stroke-width="5"/><path d="M110 364 Q200 326 290 364 Z" fill="${B}" stroke="#4A3210" stroke-width="5" stroke-linejoin="round"/>` +
        `<g class="tbbeam"><rect x="${-L - 12}" y="-8" width="${2 * L + 24}" height="16" rx="8" fill="${B}" stroke="#4A3210" stroke-width="5"/><path d="M0 -36 L-11 -6 L11 -6 Z" fill="#4A3210"/><circle r="12" fill="#4A3210"/><circle r="5" fill="#E8C46A"/></g>` +
        pan("tbpl") + pan("tbpr") +
        `<g class="tbcoin" opacity="0">${tlCoin(46, "url(#ptbs)", "RUPEE", "180 grains")}</g></g>` +
        `<g class="tbsame" opacity="0"><rect x="70" y="4" width="260" height="62" rx="31" fill="#2FA36B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="46" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFFFFF">SAME WEIGHT</text></g>`;
    })(),
    anchorring: (() => {
      // hook and loop prop (163.json): a plain gold ring, no brand, from frame 1, with three tiny hallmark stamps on its band (AB shield, 375, anchor); the ring spins on turn_cue; a magnifier lands on the anchor on anchor_cue (or hops shield, number, anchor on s_cue, n_cue, a_cue); BIRMINGHAM ASSAY OFFICE pill on office_cue
      const ok = typeof uoAnchor === "function", I = "#5A3A0A";
      const mini = (k) => !ok ? "" : k === 0 ? uoShieldMark(40, I, "#F7D77A") : k === 1 ? uoFineMark(46, I, "#F7D77A") : uoOfficeMark("anchor", 40, I, "#F7D77A", "#F7D77A");
      const big = (k) => !ok ? "" : k === 0 ? uoShieldMark(120, I) : k === 1 ? uoFineMark(140, I) : uoOfficeMark("anchor", 120, I);
      return `<defs><linearGradient id="parg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="parh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="parclip"><circle r="80"/></clipPath></defs>` +
        `<ellipse class="arglow" cx="200" cy="220" rx="200" ry="180" fill="url(#parh)" opacity=".6"/>` +
        `<g class="arall"><g class="arring" transform="translate(200 196)"><ellipse rx="150" ry="104" fill="none" stroke="#5E3F0A" stroke-width="62"/><ellipse rx="150" ry="104" fill="none" stroke="url(#parg)" stroke-width="50"/>` +
        `<path d="M-128 -44 Q-60 -100 40 -100" stroke="#FFFFFF" stroke-width="9" fill="none" stroke-linecap="round" opacity=".6"/>` +
        `<g class="armk"><g transform="translate(-62 96)">${mini(0)}</g><g transform="translate(0 104)">${mini(1)}</g><g transform="translate(62 96)">${mini(2)}</g></g></g>` +
        `<g class="arlens" opacity="0">${ok ? sdLens(80, `<rect x="-90" y="-90" width="180" height="180" fill="url(#parg)"/><path d="M-90 -40 L90 -40" stroke="#FFFFFF" stroke-width="6" opacity=".35"/>` + [0, 1, 2].map(k => `<g class="arbig${k}" opacity="0">${big(k)}</g>`).join(""), "parclip") : ""}</g></g>` +
        `<g class="aroff" opacity="0"><rect x="50" y="0" width="300" height="104" rx="26" fill="#1F3A68" stroke="#F0C75A" stroke-width="6"/><text x="200" y="44" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFFFFF">BIRMINGHAM</text><text x="200" y="86" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#F0C75A">ASSAY OFFICE</text></g>`;
    })(),
    dogwatch: (() => {
      // hook and loop prop (147.json): a plain gold wristwatch, no brand, face up from frame 1; on flip_cue it flips to its case back, which carries a tiny St Bernard dog's head hallmark; on dog_cue a magnifier pops over the case back and shows the dog's head with a generic office letter; on tick_cue a green tick and an OFFICIAL MARK pill
      return `<defs><linearGradient id="pdwg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pdwh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="pdwclip"><circle r="112"/></clipPath></defs>` +
        `<ellipse class="dwglow" cx="200" cy="210" rx="200" ry="190" fill="url(#pdwh)" opacity=".6"/>` +
        `<g class="dwall"><g class="dwwatch" transform="translate(200 214) scale(.74)"><g class="dwfront">${sdWatchFront("url(#pdwg)")}</g><g class="dwback" opacity="0">${sdWatchBack("url(#pdwg)")}</g></g>` +
        `<g class="dwlens" opacity="0">${sdLens(112, `<rect x="-120" y="-120" width="240" height="240" fill="url(#pdwg)"/><circle r="150" fill="none" stroke="#8A5E12" stroke-width="5"/><g class="dwstamp">${sdStampSvg(sdDogSvg("#5A3A0A", "A"), 160, "#5A3A0A")}</g>`, "pdwclip")}</g></g>` +
        `<g class="dwtick" opacity="0"><circle r="40" fill="#2FA36B" stroke="#FFFFFF" stroke-width="6"/><path d="M-18 0 L-4 14 L20 -14" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>` +
        `<g class="dwoff" opacity="0"><rect x="10" y="6" width="270" height="62" rx="31" fill="#2FA36B" stroke="#FFFFFF" stroke-width="5"/><text x="145" y="48" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFFFFF">OFFICIAL MARK</text></g>`;
    })(),
    re916: (() => {
      // hook and loop prop (142.json): a gold bangle lying flat; a magnifier over its hallmark plate reads 916 and 22K from frame 1; the stamp pulses on stamp_cue; on crack_cue a red crack splits the 22K, grey specks show inside the metal, flash and shake, a red ABOUT 20K pill; on paper_cue (loop) an ON PAPER pill
      let specks = "";
      [[96, 150], [132, 236], [170, 128], [214, 262], [258, 140], [292, 230], [120, 196], [236, 208], [310, 170], [190, 286], [150, 270], [276, 280]].forEach((q, k) => { specks += `<circle cx="${q[0]}" cy="${q[1]}" r="${7 + (k % 3) * 3}" fill="#6E7682" stroke="#3A404A" stroke-width="2"/>`; });
      return `<defs><linearGradient id="prg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="prb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B07D22"/><stop offset=".22" stop-color="#FFE9A8"/><stop offset=".55" stop-color="#F0C75A"/><stop offset="1" stop-color="#8A5E12"/></linearGradient><radialGradient id="prh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="prclip"><circle cx="200" cy="190" r="128"/></clipPath></defs>` +
        `<ellipse cx="200" cy="230" rx="205" ry="185" fill="#120C06" opacity=".38"/><ellipse class="reglow" cx="200" cy="200" rx="200" ry="190" fill="url(#prh)" opacity=".6"/>` +
        `<g class="reall"><g transform="translate(112 322)"><ellipse rx="104" ry="44" fill="none" stroke="#5E3F0A" stroke-width="36"/><ellipse rx="104" ry="44" fill="none" stroke="url(#prg)" stroke-width="26"/><path d="M-90 -18 Q-40 -42 30 -40" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round" opacity=".6"/></g>` +
        `<circle cx="200" cy="190" r="134" fill="#2A2116"/><g clip-path="url(#prclip)"><rect x="40" y="40" width="320" height="300" fill="url(#prb)"/><path d="M40 92 L360 92" stroke="#FFFFFF" stroke-width="6" opacity=".4"/>` +
        `<g class="respk" opacity="0">${specks}</g>` +
        `<text class="re916" x="200" y="186" text-anchor="middle" font-family="Inter" font-weight="900" font-size="96" fill="#6A4A0E" stroke="#3E2A06" stroke-width="2">916</text>` +
        `<text class="re22" x="200" y="272" text-anchor="middle" font-family="Inter" font-weight="900" font-size="70" fill="#6A4A0E" stroke="#3E2A06" stroke-width="2">22K</text>` +
        `<path class="recrack" d="M70 196 L130 224 L150 204 L196 246 L222 220 L262 258 L290 236 L340 262" fill="none" stroke="#E5534B" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="420" stroke-dashoffset="420"/>` +
        `<rect class="reflash" x="40" y="40" width="320" height="300" fill="#FFFFFF" opacity="0"/></g>` +
        `<circle cx="200" cy="190" r="134" fill="none" stroke="#1B120C" stroke-width="22"/><circle cx="200" cy="190" r="134" fill="none" stroke="#DDE3EA" stroke-width="9"/><path d="M110 123 A110 110 0 0 1 180 69" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" opacity=".7"/>` +
        `<path d="M298 288 L372 362" stroke="#1B120C" stroke-width="40" stroke-linecap="round"/><path d="M298 288 L372 362" stroke="#6E4A22" stroke-width="26" stroke-linecap="round"/></g>` +
        `<g class="re20" opacity="0"><rect x="96" y="2" width="290" height="70" rx="35" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="241" y="51" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#FFFFFF">ABOUT 20K</text></g>` +
        `<g class="repaper" opacity="0"><rect x="110" y="2" width="270" height="70" rx="35" fill="#F0C75A" stroke="#FFFFFF" stroke-width="5"/><text x="245" y="51" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#1B120C">ON PAPER</text></g>`;
    })(),
    gpring: (() => {
      // hook and loop prop (136.json): a plain gold ring lying flat; a magnifier over the inside of the band shows a stamped 18K with two more letters (GP) hidden in shadow; the 18K pulses on stamp_cue; a red NOT 18K GOLD pill on not_cue; on gp_cue the shadow slides off and GP glows
      return `<defs><linearGradient id="pgpg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pgpb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B07D22"/><stop offset=".22" stop-color="#FFE9A8"/><stop offset=".55" stop-color="#F0C75A"/><stop offset="1" stop-color="#8A5E12"/></linearGradient><linearGradient id="pgps" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#140E06" stop-opacity="0"/><stop offset=".08" stop-color="#140E06" stop-opacity=".95"/><stop offset="1" stop-color="#140E06" stop-opacity=".97"/></linearGradient><radialGradient id="pgph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="pgpclip"><circle cx="200" cy="190" r="134"/></clipPath></defs>` +
        `<ellipse class="gpglow" cx="200" cy="210" rx="200" ry="190" fill="url(#pgph)" opacity=".6"/>` +
        `<g class="gpall"><g transform="translate(118 318)"><ellipse rx="104" ry="46" fill="none" stroke="#5E3F0A" stroke-width="34"/><ellipse rx="104" ry="46" fill="none" stroke="url(#pgpg)" stroke-width="24"/><path d="M-92 -18 Q-40 -44 30 -42" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round" opacity=".6"/></g>` +
        `<circle cx="200" cy="190" r="134" fill="#2A2116"/><g clip-path="url(#pgpclip)"><rect x="40" y="100" width="320" height="180" fill="url(#pgpb)"/><path d="M40 128 L360 128" stroke="#FFFFFF" stroke-width="6" opacity=".4"/>` +
        `<text class="gp18" x="146" y="220" text-anchor="middle" font-family="Inter" font-weight="900" font-size="74" fill="#6A4A0E" stroke="#3E2A06" stroke-width="2" letter-spacing="1">18K</text>` +
        `<text class="gpgp" x="282" y="220" text-anchor="middle" font-family="Inter" font-weight="900" font-size="74" fill="#6A4A0E" stroke="#3E2A06" stroke-width="2">GP</text>` +
        `<rect class="gpshade" x="230" y="90" width="200" height="200" fill="url(#pgps)"/><rect class="gpflash" x="40" y="60" width="320" height="260" fill="#FFFFFF" opacity="0"/></g>` +
        `<circle cx="200" cy="190" r="134" fill="none" stroke="#1B120C" stroke-width="22"/><circle cx="200" cy="190" r="134" fill="none" stroke="#DDE3EA" stroke-width="9"/><path d="M110 123 A110 110 0 0 1 180 69" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" opacity=".7"/>` +
        `<path d="M298 288 L372 362" stroke="#1B120C" stroke-width="40" stroke-linecap="round"/><path d="M298 288 L372 362" stroke="#6E4A22" stroke-width="26" stroke-linecap="round"/></g>` +
        `<g class="gpnot" opacity="0"><rect x="96" y="6" width="290" height="66" rx="33" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="241" y="51" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFFFFF">NOT 18K GOLD</text></g>` +
        `<g class="gpread" opacity="0"><rect x="120" y="6" width="250" height="66" rx="33" fill="#F0C75A" stroke="#FFFFFF" stroke-width="5"/><text x="245" y="51" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1B120C">KEEP READING</text></g>`;
    })(),
    kpring: (() => {
      // hook and loop prop (178.json): a plain gold ring lying flat; a magnifier over the inside of the band shows 14KP stamped big; a red PLATED? tag swings at the P on plated_cue and is knocked away on plumb_cue, when the P glows green, a flash and a PLUMB pill; with lit the P glows green from the first frame (the loop)
      return `<defs><linearGradient id="pkpg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pkpb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B07D22"/><stop offset=".22" stop-color="#FFE9A8"/><stop offset=".55" stop-color="#F0C75A"/><stop offset="1" stop-color="#8A5E12"/></linearGradient><radialGradient id="pkph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><radialGradient id="pkpv" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#5CFF8F" stop-opacity=".95"/><stop offset="1" stop-color="#2EAD5B" stop-opacity="0"/></radialGradient><clipPath id="pkpclip"><circle cx="200" cy="190" r="134"/></clipPath></defs>` +
        `<ellipse class="kpglow" cx="200" cy="210" rx="200" ry="190" fill="url(#pkph)" opacity=".6"/>` +
        `<g class="kpall"><g transform="translate(118 318)"><ellipse rx="104" ry="46" fill="none" stroke="#5E3F0A" stroke-width="34"/><ellipse rx="104" ry="46" fill="none" stroke="url(#pkpg)" stroke-width="24"/><path d="M-92 -18 Q-40 -44 30 -42" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round" opacity=".6"/></g>` +
        `<circle cx="200" cy="190" r="134" fill="#2A2116"/><g clip-path="url(#pkpclip)"><rect x="40" y="100" width="320" height="180" fill="url(#pkpb)"/><path d="M40 128 L360 128" stroke="#FFFFFF" stroke-width="6" opacity=".4"/>` +
        `<circle class="kpvglow" cx="262" cy="196" r="62" fill="url(#pkpv)" opacity="0"/>` +
        `<text class="kp14" x="160" y="222" text-anchor="middle" font-family="Inter" font-weight="900" font-size="80" fill="#6A4A0E" stroke="#3E2A06" stroke-width="2">14K</text>` +
        `<text class="kpP" x="262" y="222" text-anchor="middle" font-family="Inter" font-weight="900" font-size="80" fill="#6A4A0E" stroke="#3E2A06" stroke-width="2">P</text>` +
        `<rect class="kpflash" x="40" y="60" width="320" height="260" fill="#FFFFFF" opacity="0"/></g>` +
        `<circle cx="200" cy="190" r="134" fill="none" stroke="#1B120C" stroke-width="22"/><circle cx="200" cy="190" r="134" fill="none" stroke="#DDE3EA" stroke-width="9"/><path d="M110 123 A110 110 0 0 1 180 69" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" opacity=".7"/>` +
        `<path d="M298 288 L372 362" stroke="#1B120C" stroke-width="40" stroke-linecap="round"/><path d="M298 288 L372 362" stroke="#6E4A22" stroke-width="26" stroke-linecap="round"/></g>` +
        `<g class="kpplated" opacity="0"><path d="M0 0 L0 -40" stroke="#FFFFFF" stroke-width="4"/><rect x="-92" y="-2" width="184" height="62" rx="14" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="0" y="42" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFFFFF">PLATED?</text></g>` +
        `<g class="kpplumb" opacity="0"><rect x="126" y="6" width="230" height="66" rx="33" fill="#2EAD5B" stroke="#FFFFFF" stroke-width="5"/><text x="241" y="51" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#FFFFFF">PLUMB</text></g>`;
    })(),
    tag916: (() => {
      // hook and loop prop (195.json): a gold chain with its clasp and a flat tag hanging from frame 1, 916 stamped huge on the tag; 916 thumps on k_cue; on not_cue a flash, a shake and a red NOT THE HALLMARK tag slams on; lit: no red tag, 916 pulses on look_cue and a LOOK FOR 3 MARKS pill pops (the loop)
      const links = Array.from({ length: 9 }, (_, k) => { const t = k / 8, x = 20 + t * 360, y = 40 + 70 * Math.sin(Math.PI * t) ; return `<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="20" ry="11" transform="rotate(${(k % 2 ? 60 : -20) + (t - .5) * 40} ${x.toFixed(1)} ${y.toFixed(1)})" fill="none" stroke="#5E3F0A" stroke-width="11"/><ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="20" ry="11" transform="rotate(${(k % 2 ? 60 : -20) + (t - .5) * 40} ${x.toFixed(1)} ${y.toFixed(1)})" fill="none" stroke="url(#t9g)" stroke-width="6"/>`; }).join("");
      return `<defs><linearGradient id="t9g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="t9b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9A8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="t9h" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="t9glow" cx="200" cy="220" rx="205" ry="190" fill="url(#t9h)" opacity=".6"/>` +
        `<g class="t9all">${links}` +
        `<path d="M200 110 L200 132" stroke="#5E3F0A" stroke-width="12"/><circle cx="200" cy="104" r="16" fill="none" stroke="#5E3F0A" stroke-width="12"/><circle cx="200" cy="104" r="16" fill="none" stroke="url(#t9g)" stroke-width="6"/>` +
        `<rect x="52" y="128" width="296" height="176" rx="26" fill="#5E3F0A"/><rect x="58" y="130" width="284" height="164" rx="22" fill="url(#t9b)"/><circle cx="200" cy="148" r="9" fill="#5E3F0A"/><path d="M80 160 Q140 146 200 148" stroke="#FFFFFF" stroke-width="7" fill="none" stroke-linecap="round" opacity=".55"/>` +
        `<text class="t9k" x="200" y="268" text-anchor="middle" font-family="Inter" font-weight="900" font-size="120" fill="#6A4A0E" stroke="#3E2A06" stroke-width="3" stroke-linejoin="round" letter-spacing="4">916</text>` +
        `<rect class="t9flash" x="58" y="130" width="284" height="164" rx="22" fill="#FFFFFF" opacity="0"/></g>` +
        `<g class="t9not" opacity="0"><rect x="22" y="312" width="356" height="76" rx="18" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="364" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#FFFFFF" textLength="316" lengthAdjust="spacingAndGlyphs">NOT THE HALLMARK</text></g>` +
        `<g class="t9look" opacity="0"><rect x="32" y="312" width="336" height="76" rx="38" fill="#F0C75A" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="364" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C" textLength="290" lengthAdjust="spacingAndGlyphs">LOOK FOR 3 MARKS</text></g>`;
    })(),
    watchlid: (() => {
      // hook and loop prop (186.json): an old pocket watch with its case back swung open on the hinge; the inside of the lid shows 14K over a big 20 YR, engraved, from frame 1; 20 YR glows red and thumps on yr_cue; on not_cue a flash, a shake and a red NOT SOLID GOLD tag slams on; lit: 20 YR glows from frame 1 and pulses on look_cue, no tag (the loop)
      const ring = (r, o) => `<circle cx="200" cy="200" r="${r}" fill="none" stroke="#8A5E12" stroke-width="2" opacity="${o}"/>`;
      return `<defs><linearGradient id="wlg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="wli" cx=".45" cy=".4" r=".65"><stop offset="0" stop-color="#FFF4C8"/><stop offset=".6" stop-color="#F3D27A"/><stop offset="1" stop-color="#C9962E"/></radialGradient><radialGradient id="wlh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><radialGradient id="wlr" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FF6A5E" stop-opacity=".85"/><stop offset="1" stop-color="#E5534B" stop-opacity="0"/></radialGradient><clipPath id="wlclip"><circle cx="200" cy="200" r="146"/></clipPath></defs>` +
        `<ellipse class="wlglow" cx="200" cy="210" rx="205" ry="195" fill="url(#wlh)" opacity=".6"/>` +
        `<g class="wlall">` +
        `<g transform="translate(360 250)"><circle r="92" fill="#5E3F0A"/><circle r="84" fill="url(#wlg)"/><circle r="66" fill="#E6EAF0" stroke="#8A919C" stroke-width="4"/>` + [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map(k => `<path d="M0 -58 L0 -50" stroke="#2A2F3A" stroke-width="4" transform="rotate(${k * 30})"/>`).join("") + `<path d="M0 0 L0 -40 M0 0 L26 10" stroke="#1B120C" stroke-width="6" stroke-linecap="round"/><circle r="6" fill="#1B120C"/></g>` +
        `<rect x="322" y="150" width="30" height="26" rx="6" fill="#8A5E12" stroke="#5E3F0A" stroke-width="4" transform="rotate(30 337 163)"/>` +
        `<path d="M200 30 m-34 0 a34 30 0 1 1 68 0" fill="none" stroke="#5E3F0A" stroke-width="18"/><path d="M200 30 m-34 0 a34 30 0 1 1 68 0" fill="none" stroke="url(#wlg)" stroke-width="10"/><rect x="186" y="26" width="28" height="26" rx="6" fill="url(#wlg)" stroke="#5E3F0A" stroke-width="4"/>` +
        `<circle cx="200" cy="200" r="160" fill="#5E3F0A"/><circle cx="200" cy="200" r="152" fill="url(#wlg)"/><circle cx="200" cy="200" r="146" fill="url(#wli)"/>` +
        `<g clip-path="url(#wlclip)">${ring(128, .35)}${ring(110, .25)}<path d="M70 120 Q120 70 190 62" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" opacity=".55"/>` +
        `<circle class="wlred" cx="200" cy="246" r="120" fill="url(#wlr)" opacity="0"/>` +
        `<text x="200" y="150" text-anchor="middle" font-family="Inter" font-weight="900" font-size="60" fill="#7A5210" stroke="#3E2A06" stroke-width="2" stroke-linejoin="round" letter-spacing="4">14K</text>` +
        `<text class="wlyr" x="200" y="262" text-anchor="middle" font-family="Inter" font-weight="900" font-size="90" fill="#6A4A0E" stroke="#3E2A06" stroke-width="2" stroke-linejoin="round">20 YR</text>` +
        `<rect class="wlflash" x="40" y="40" width="320" height="320" fill="#FFFFFF" opacity="0"/></g>` +
        `<path d="M44 200 m0 -26 l-14 0 l0 52 l14 0" fill="#8A5E12" stroke="#5E3F0A" stroke-width="4"/></g>` +
        `<g class="wlnot" opacity="0"><rect x="46" y="304" width="308" height="76" rx="18" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="356" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#FFFFFF" textLength="270" lengthAdjust="spacingAndGlyphs">NOT SOLID GOLD</text></g>`;
    })(),
    sipanpit: (() => { // hook prop (164.json): see the sipan block in template.html. Night over a worn, stepped mud-brick pyramid cut away to show a chamber deep inside, where a generic gold mask, two ear discs and gold and silver peanuts glow from frame 1; on dig_cue a looter's tunnel snakes in from the left with a shovel at its tip; on found_cue the gold flashes and a A LORD'S GOLD tag swings on
      const pn = (x, y, r, f, e) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(.42)"><ellipse cx="0" cy="-16" rx="18" ry="20" fill="${e}" stroke="${e}" stroke-width="6"/><ellipse cx="0" cy="16" rx="20" ry="21" fill="${e}" stroke="${e}" stroke-width="6"/><ellipse cx="0" cy="-16" rx="18" ry="20" fill="${f}"/><ellipse cx="0" cy="16" rx="20" ry="21" fill="${f}"/></g>`;
      return `<defs><linearGradient id="snpg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="snph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<path d="M0 380 L30 330 L62 326 L86 272 L124 266 L150 212 L196 202 L216 164 L262 166 L284 208 L326 216 L350 268 L380 276 L400 330 L400 380 Z" fill="#8A6440" stroke="#4E3420" stroke-width="5" stroke-linejoin="round"/>` +
        `<path d="M60 380 L92 300 L140 292 L168 236 L240 232 L268 296 L320 304 L346 380 Z" fill="#5E4028"/>` + Array.from({ length: 14 }, (_, k) => `<rect x="${80 + (k * 53) % 250}" y="${250 + (k * 37) % 120}" width="22" height="10" rx="2" fill="#4E3420" opacity=".7"/>`).join("") +
        `<rect x="0" y="376" width="400" height="24" fill="#3A2A1C"/>` +
        `<ellipse class="snpglow" cx="210" cy="330" rx="120" ry="70" fill="url(#snph)" opacity=".6"/>` +
        `<ellipse cx="210" cy="340" rx="92" ry="38" fill="#2A1A10"/>` +
        `<g class="snpgold"><g transform="translate(210 326)"><path d="M-30 -32 Q0 -44 30 -32 L27 16 Q16 40 0 42 Q-16 40 -27 16 Z" fill="url(#snpg)" stroke="#7A5210" stroke-width="3"/><path d="M-19 -8 Q-11 -13 -4 -8 Q-11 -4 -19 -8 Z M4 -8 Q11 -13 19 -8 Q11 -4 4 -8 Z" fill="#7A5210"/><path d="M0 -4 L-4 12 L4 12 Z" fill="#E8B84A"/><path d="M-10 24 Q0 28 10 24" stroke="#7A5210" stroke-width="3" fill="none"/>` +
        `<g transform="translate(-52 6)"><circle r="17" fill="url(#snpg)" stroke="#7A5210" stroke-width="3"/><circle r="11" fill="none" stroke="#3FB8A8" stroke-width="4"/></g><g transform="translate(52 6)"><circle r="17" fill="url(#snpg)" stroke="#7A5210" stroke-width="3"/><circle r="11" fill="none" stroke="#3FB8A8" stroke-width="4"/></g></g>` +
        pn(130, 346, -30, "#F0C75A", "#8A5E12") + pn(150, 356, -10, "#DDE3EA", "#6E7884") + pn(270, 356, 10, "#F0C75A", "#8A5E12") + pn(290, 346, 30, "#DDE3EA", "#6E7884") + `</g>` +
        `<path class="snptun" d="M-10 300 C 40 300 70 340 110 340" stroke="#1C120A" stroke-width="26" fill="none" stroke-linecap="round" stroke-dasharray="140 2000" stroke-dashoffset="140"/>` +
        `<g class="snpshovel" opacity="0"><path d="M0 0 L-46 -40" stroke="#6A4A26" stroke-width="8" stroke-linecap="round"/><path d="M-6 -6 L14 -22 L26 -2 L8 12 Z" fill="#9AA4AE" stroke="#3E464E" stroke-width="3"/></g>` +
        `<g class="snptag" opacity="0"><path d="M200 60 L200 100" stroke="#FFFFFF" stroke-width="4"/><rect x="40" y="98" width="320" height="74" rx="14" fill="#F0C75A" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="148" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">A LORD'S GOLD</text></g>`;
    })(),
    ropegold: (() => { // hook prop (161.json): see the pietroasa block in template.html. A museum glass case with generic Gothic gold (dish, jug, neck ring, cup) glowing from frame 1, a dark ceiling strip above with a 1875 plaque below; on rope_cue a jagged hole opens in the ceiling and a rope with a gloved hand on it drops into the case; on steal_cue the gold flicks to dashed outlines, the case shakes and a red STOLEN tag swings on
      const ok = typeof psTreasure === "function";
      return `<defs>${ok ? psGrad("psPg") : ""}<radialGradient id="psph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<rect x="0" y="0" width="400" height="34" fill="#2A2238"/><path d="M0 34 L400 34" stroke="#C9B48A" stroke-width="4"/>` +
        `<g class="pshole" opacity="0"><path d="M150 0 L250 0 L262 18 L244 36 L218 30 L196 40 L172 30 L150 38 L138 18 Z" fill="#05040A" stroke="#C9B48A" stroke-width="3"/></g>` +
        `<ellipse class="psglow" cx="200" cy="250" rx="190" ry="140" fill="url(#psph)" opacity=".5"/>` +
        `<g class="pscase"><rect x="40" y="110" width="320" height="230" rx="10" fill="#9CC4E8" fill-opacity=".10" stroke="#CFE3F4" stroke-width="5"/><path d="M62 130 L100 320" stroke="#FFFFFF" stroke-width="6" opacity=".22"/>` +
        `<g class="psgold"><g transform="translate(205 322)">${ok ? psTreasure("psPg", .7) : ""}</g></g>` +
        `<g class="psdots" opacity="0"><g transform="translate(205 322)">${ok ? psTreasureDots(.7) : ""}</g></g>` +
        `<rect x="24" y="336" width="352" height="20" rx="5" fill="#6A5A48" stroke="#2A2016" stroke-width="4"/><rect x="140" y="358" width="120" height="38" rx="6" fill="#F0C75A" stroke="#7A5210" stroke-width="3"/><text x="200" y="387" text-anchor="middle" font-family="Inter" font-weight="900" font-size="26" fill="#1B120C">1875</text></g>` +
        `<g class="psrope" opacity="0"><path d="M200 -400 L200 110" stroke="#6A4A26" stroke-width="16" stroke-linecap="round"/><path d="M200 -400 L200 110" stroke="#C9A060" stroke-width="8" stroke-dasharray="10 8"/><g transform="translate(200 120) scale(1.6)"><ellipse cx="0" cy="0" rx="22" ry="18" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><path d="M-20 -4 Q0 6 20 -4" stroke="#1B120C" stroke-width="3" fill="none"/><path d="M-6 -16 L-6 -60 M6 -16 L6 -60" stroke="#2A3040" stroke-width="10"/></g></g>` +
        `<g class="pstag" opacity="0"><path d="M200 34 L200 70" stroke="#FFFFFF" stroke-width="4"/><rect x="80" y="66" width="240" height="76" rx="14" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="119" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#FFFFFF">STOLEN</text></g>`;
    })(),
    ring333: (() => {
      // hook and loop prop (160.json): a plain gold ring lying flat; a magnifier over the inside of the band shows a big stamped 333 from frame 1; the 333 glows on stamp_cue; on pie_cue a flash, a shake, two thirds of the lens go grey and an ONLY 1/3 GOLD pill with a one third pie pops; on read_cue a READ YOURS pill (loop)
      return `<defs><linearGradient id="p33g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="p33b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B07D22"/><stop offset=".22" stop-color="#FFE9A8"/><stop offset=".55" stop-color="#F0C75A"/><stop offset="1" stop-color="#8A5E12"/></linearGradient><linearGradient id="p33x" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E646E"/><stop offset=".3" stop-color="#B8BEC8"/><stop offset="1" stop-color="#4A4F58"/></linearGradient><radialGradient id="p33h" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="p33clip"><circle cx="200" cy="190" r="134"/></clipPath></defs>` +
        `<ellipse class="r3glow" cx="200" cy="210" rx="200" ry="190" fill="url(#p33h)" opacity=".6"/>` +
        `<g class="r3all"><g transform="translate(118 318)"><ellipse rx="104" ry="46" fill="none" stroke="#5E3F0A" stroke-width="34"/><ellipse rx="104" ry="46" fill="none" stroke="url(#p33g)" stroke-width="24"/><path d="M-92 -18 Q-40 -44 30 -42" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round" opacity=".6"/></g>` +
        `<circle cx="200" cy="190" r="134" fill="#2A2116"/><g clip-path="url(#p33clip)"><rect x="40" y="100" width="320" height="180" fill="url(#p33b)"/><path d="M40 128 L360 128" stroke="#FFFFFF" stroke-width="6" opacity=".4"/>` +
        `<rect class="r3grey" x="155" y="90" width="200" height="200" fill="url(#p33x)" opacity="0"/>` +
        `<text class="r3num" x="200" y="226" text-anchor="middle" font-family="Inter" font-weight="900" font-size="104" fill="#6A4A0E" stroke="#3E2A06" stroke-width="2" letter-spacing="2">333</text>` +
        `<rect class="r3flash" x="40" y="40" width="320" height="300" fill="#FFFFFF" opacity="0"/></g>` +
        `<circle cx="200" cy="190" r="134" fill="none" stroke="#1B120C" stroke-width="22"/><circle cx="200" cy="190" r="134" fill="none" stroke="#DDE3EA" stroke-width="9"/><path d="M110 123 A110 110 0 0 1 180 69" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" opacity=".7"/>` +
        `<path d="M298 288 L372 362" stroke="#1B120C" stroke-width="40" stroke-linecap="round"/><path d="M298 288 L372 362" stroke="#6E4A22" stroke-width="26" stroke-linecap="round"/></g>` +
        `<g class="r3pie" opacity="0"><rect x="26" y="0" width="360" height="74" rx="37" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><circle cx="70" cy="37" r="26" fill="#B8BEC8" stroke="#FFFFFF" stroke-width="3"/><path d="M70 37 L70 11 A26 26 0 0 1 92.5 50 Z" fill="#F0C75A" stroke="#7A5210" stroke-width="2"/><text x="236" y="50" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFFFFF">ONLY 1/3 GOLD</text></g>` +
        `<g class="r3read" opacity="0"><rect x="96" y="0" width="230" height="74" rx="37" fill="#F0C75A" stroke="#FFFFFF" stroke-width="5"/><text x="211" y="50" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1B120C">READ YOURS</text></g>`;
    })(),
    magnetchain: (() => {
      // hook and loop prop (127.json): a horseshoe magnet hovers over a gold chain that does not move; a green PASSED stamp thumps onto the chain on pass_cue; a gold bar slams down with an "almost $18,000" tag on bar_cue; the stamp cracks red on crack_cue
      let links = "";
      for (let k = 0; k < 9; k++) { const u = k / 8, x = 30 + 220 * u, y = 262 + 176 * u * (1 - u), r = (Math.atan2(176 * (1 - 2 * u), 220) * 180 / Math.PI).toFixed(1); links += `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${r})"><ellipse rx="17" ry="10" fill="none" stroke="#5E3F0A" stroke-width="10"/><ellipse rx="17" ry="10" fill="none" stroke="url(#pmcg)" stroke-width="5.5"/></g>`; }
      const leg = "M-52 70 L-52 0 A52 52 0 0 1 52 0 L52 70";
      const mag = `<path d="${leg}" fill="none" stroke="#6E1A16" stroke-width="46"/><path d="${leg}" fill="none" stroke="#E5534B" stroke-width="34"/><path d="M-40 -16 A44 44 0 0 1 10 -42" stroke="#FFB3A8" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/><rect x="-76" y="58" width="48" height="34" rx="5" fill="#DDE3EA" stroke="#3A424E" stroke-width="5"/><rect x="28" y="58" width="48" height="34" rx="5" fill="#DDE3EA" stroke="#3A424E" stroke-width="5"/>`;
      return `<defs><linearGradient id="pmcg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pmch" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse cx="200" cy="230" rx="205" ry="185" fill="#120C06" opacity=".38"/>` + `<ellipse class="mcglow" cx="180" cy="260" rx="200" ry="150" fill="url(#pmch)" opacity=".6"/>` +
        `<g class="mcall">${links}<circle cx="250" cy="262" r="10" fill="none" stroke="#5E3F0A" stroke-width="9"/><circle cx="250" cy="262" r="10" fill="none" stroke="url(#pmcg)" stroke-width="5"/>` +
        `<g class="mcbar" opacity="0"><path d="M246 356 L394 356 L376 302 L264 302 Z" fill="url(#pmcg)" stroke="#5E3F0A" stroke-width="6" stroke-linejoin="round"/><path d="M276 314 L364 314" stroke="#FFF6D6" stroke-width="5" opacity=".7" stroke-linecap="round"/></g>` +
        `<g class="mcmag" transform="translate(140 92)">${mag}<g class="mcfld" opacity=".5" stroke="#9FD4FF" stroke-width="5" fill="none" stroke-dasharray="10 10"><path d="M-52 98 Q0 150 52 98"/><path d="M-52 98 Q0 190 52 98"/></g></g>` +
        `<g class="mcpass" opacity="0"><rect x="-100" y="-36" width="200" height="72" rx="14" fill="#3FA86A" stroke="#FFFFFF" stroke-width="6"/><text y="15" text-anchor="middle" font-family="Inter" font-weight="900" font-size="42" fill="#FFFFFF">PASSED</text><g class="mccrack" opacity="0"><rect x="-100" y="-36" width="200" height="72" rx="14" fill="#E5534B" opacity=".6"/><path d="M-26 -40 L-8 -10 L-28 6 L-4 22 L-16 42" stroke="#1B120C" stroke-width="7" fill="none" stroke-linejoin="round"/><path d="M-8 -10 L26 -22" stroke="#1B120C" stroke-width="5"/></g></g>` +
        `<g class="mctag" opacity="0"><path d="M318 266 L318 302" stroke="#F7F1E3" stroke-width="4"/><rect x="232" y="192" width="166" height="76" rx="14" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="315" y="216" text-anchor="middle" font-family="Inter" font-weight="800" font-size="20" fill="#1B120C">almost</text><text x="315" y="256" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#1B120C">$18,000</text></g></g>` +
        `<ellipse class="mcflash" cx="200" cy="240" rx="200" ry="170" fill="#FFFFFF" opacity="0"/>`;
    })(),
    markring: `<defs><linearGradient id="pmkg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pmkh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
      `<ellipse class="mkglow" cx="200" cy="215" rx="195" ry="185" fill="url(#pmkh)" opacity=".5"/>` +
      `<g class="mkband"><ellipse cx="200" cy="210" rx="128" ry="118" fill="none" stroke="#5E3F0A" stroke-width="46"/><ellipse cx="200" cy="210" rx="128" ry="118" fill="none" stroke="url(#pmkg)" stroke-width="36"/><path d="M98 140 A128 118 0 0 1 226 93" fill="none" stroke="#FFF6D6" stroke-width="8" stroke-linecap="round" opacity=".85"/>` +
      `<rect x="138" y="300" width="124" height="60" rx="16" fill="#1B120C" stroke="#FFE7A0" stroke-width="5"/><text x="200" y="345" text-anchor="middle" font-family="Inter" font-weight="900" font-size="42" fill="#FFE7A0">14K</text></g>` +
      `<g class="mkarrow" opacity="0"><circle cx="336" cy="300" r="54" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><path d="M336 270 L336 326 M312 304 L336 328 L360 304" stroke="#FFFFFF" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>` +
      `<g class="mktick" opacity="0"><rect x="16" y="22" width="178" height="62" rx="31" fill="#3FA86A" stroke="#FFFFFF" stroke-width="5"/><text x="105" y="65" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFFFFF">legal</text></g>`,
    rosering: `<defs><linearGradient id="prrg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE0D2"/><stop offset=".5" stop-color="#E8A07E"/><stop offset="1" stop-color="#A85A3E"/></linearGradient><radialGradient id="prrh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FF9DB0" stop-opacity=".95"/><stop offset="1" stop-color="#FF9DB0" stop-opacity="0"/></radialGradient></defs><ellipse class="rrglow" cx="200" cy="220" rx="200" ry="190" fill="url(#prrh)" opacity="0"/><ellipse cx="200" cy="220" rx="120" ry="110" fill="none" stroke="#6E3424" stroke-width="38"/><ellipse cx="200" cy="220" rx="120" ry="110" fill="none" stroke="url(#prrg)" stroke-width="30"/><ellipse cx="200" cy="220" rx="120" ry="110" fill="none" stroke="#FFEDE4" stroke-width="6" stroke-dasharray="4 30"/><path d="M200 70 l40 40 l-40 40 l-40 -40z" fill="#E8F4FF" stroke="#9BB8D6" stroke-width="5"/><g class="rrtag" opacity="0"><rect x="250" y="250" width="130" height="80" rx="18" fill="#B87333" stroke="#5A2E12" stroke-width="5"/><text x="315" y="306" text-anchor="middle" font-family="Inter" font-weight="900" font-size="48" fill="#FFF3E6">Cu</text></g>`,
    goldvial: `<defs><linearGradient id="pgvl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE27A"/><stop offset=".6" stop-color="#E8A93A"/><stop offset="1" stop-color="#B8761C"/></linearGradient><radialGradient id="pgvg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs>` +
      `<ellipse class="gvglow" cx="170" cy="230" rx="190" ry="170" fill="url(#pgvg)" opacity="0"/>` +
      `<rect x="96" y="96" width="76" height="36" rx="6" fill="#7A5210" stroke="#1B120C" stroke-width="5"/><rect x="70" y="130" width="128" height="220" rx="26" fill="#DCEEFA" fill-opacity=".35" stroke="#F4FAFF" stroke-width="7"/><rect x="80" y="200" width="108" height="142" rx="20" fill="url(#pgvl)"/>` +
      `<rect x="86" y="226" width="96" height="62" rx="8" fill="#FFF8E8" stroke="#1B120C" stroke-width="3"/><text x="134" y="270" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">GOLD</text><path d="M88 146 L88 190" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" opacity=".6"/>` +
      `<g transform="rotate(-45 290 230)"><rect x="220" y="208" width="150" height="44" rx="10" fill="#DCEEFA" fill-opacity=".3" stroke="#F4FAFF" stroke-width="5"/><rect x="226" y="214" width="100" height="32" rx="6" fill="url(#pgvl)"/><rect x="370" y="225" width="60" height="8" rx="3" fill="#C9D2DC" stroke="#4A5260" stroke-width="2"/></g>` +
      `<g class="gvplunge"><g transform="rotate(-45 290 230)"><rect x="160" y="222" width="64" height="14" fill="#B9C2D0" stroke="#4A5260" stroke-width="3"/><rect x="150" y="204" width="14" height="50" rx="5" fill="#9AA4B2" stroke="#4A5260" stroke-width="3"/></g></g>` +
      `<g class="gvtag" opacity="0"><circle cx="300" cy="80" r="46" fill="#F0C75A" stroke="#7A5210" stroke-width="6"/><text x="300" y="96" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#5A3A06">Au</text></g>`,
    goldsheet: `<defs><radialGradient id="pgsa" cx=".35" cy=".32" r=".72"><stop offset="0" stop-color="#FFF6C8"/><stop offset=".5" stop-color="#F7CF55"/><stop offset="1" stop-color="#A8761C"/></radialGradient><radialGradient id="pgsg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><ellipse class="gsglow" cx="200" cy="210" rx="200" ry="90" fill="url(#pgsg)" opacity="0"/><g class="gsheet" transform="translate(200 210)">` + Array.from({ length: 35 }, (_, k) => { const i = k % 7, j = Math.floor(k / 7); const x = (i - 3 + (j % 2) * .5) * 46, y = (j - 2) * 40; return `<circle cx="${x}" cy="${y}" r="21" fill="url(#pgsa)" stroke="#7A5310" stroke-width="3"/><circle cx="${x - 7}" cy="${y - 7}" r="6" fill="#FFFBE6" opacity=".85"/>`; }).join("") + `</g><g class="gstag" opacity="0"><rect x="90" y="296" width="220" height="68" rx="34" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="342" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#1B120C">1 atom</text></g>`,
    ring: `<ellipse cx="200" cy="220" rx="120" ry="110" fill="none" stroke="#F0C75A" stroke-width="30"/><ellipse cx="200" cy="220" rx="120" ry="110" fill="none" stroke="#FFF2C4" stroke-width="6" stroke-dasharray="4 30"/><path d="M200 70 l40 40 l-40 40 l-40 -40z" fill="#E8F4FF" stroke="#9BB8D6" stroke-width="5"/>`,
    wreath: `<defs><linearGradient id="wrg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#9A6A1A"/></linearGradient></defs><path d="M120 320 A130 120 0 1 1 280 320" fill="none" stroke="#7A5514" stroke-width="16" stroke-linecap="round"/><path d="M120 320 A130 120 0 1 1 280 320" fill="none" stroke="url(#wrg)" stroke-width="9" stroke-linecap="round"/><ellipse cx="177.4" cy="328.2" rx="20" ry="40" transform="rotate(215 177.4 328.2)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="137.0" cy="315.0" rx="20" ry="40" transform="rotate(234 137.0 315.0)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="103.4" cy="290.3" rx="20" ry="40" transform="rotate(253 103.4 290.3)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="80.3" cy="256.9" rx="20" ry="40" transform="rotate(272 80.3 256.9)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="70.3" cy="218.4" rx="20" ry="40" transform="rotate(291 70.3 218.4)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="74.4" cy="178.9" rx="20" ry="40" transform="rotate(310 74.4 178.9)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="92.2" cy="142.9" rx="20" ry="40" transform="rotate(329 92.2 142.9)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="121.8" cy="114.2" rx="20" ry="40" transform="rotate(348 121.8 114.2)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="159.8" cy="95.9" rx="20" ry="40" transform="rotate(367 159.8 95.9)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="222.6" cy="328.2" rx="20" ry="40" transform="rotate(-35 222.6 328.2)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="263.0" cy="315.0" rx="20" ry="40" transform="rotate(-54 263.0 315.0)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="296.6" cy="290.3" rx="20" ry="40" transform="rotate(-73 296.6 290.3)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="319.7" cy="256.9" rx="20" ry="40" transform="rotate(-92 319.7 256.9)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="329.7" cy="218.4" rx="20" ry="40" transform="rotate(-111 329.7 218.4)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="325.6" cy="178.9" rx="20" ry="40" transform="rotate(-130 325.6 178.9)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="307.8" cy="142.9" rx="20" ry="40" transform="rotate(-149 307.8 142.9)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="278.2" cy="114.2" rx="20" ry="40" transform="rotate(-168 278.2 114.2)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/><ellipse cx="240.2" cy="95.9" rx="20" ry="40" transform="rotate(-187 240.2 95.9)" fill="url(#wrg)" stroke="#7A5514" stroke-width="5"/>`,
    leaf: `<defs><linearGradient id="lf3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9AC070"/><stop offset="1" stop-color="#4E7A3A"/></linearGradient></defs><path d="M60 340 Q80 160 330 40 Q320 260 60 340Z" fill="url(#lf3)"/><path d="M60 340 Q190 200 330 40" stroke="#3E6A2E" stroke-width="7" fill="none"/>` + [[150, 230], [220, 170], [250, 230], [180, 280], [270, 130]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="9" fill="#FFE08A" stroke="#B07D22" stroke-width="3"/><circle cx="${x}" cy="${y}" r="20" fill="#F0C75A" opacity=".3"/>`).join(""),
    nugget: `<defs><radialGradient id="nug" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".55" stop-color="#F0C75A"/><stop offset="1" stop-color="#A8761C"/></radialGradient></defs><path d="M60 170 Q90 90 180 100 Q250 60 320 120 Q370 170 330 250 Q290 320 190 310 Q90 320 60 250 Q40 210 60 170Z" fill="url(#nug)" stroke="#8A5E12" stroke-width="7"/><path d="M110 150 Q150 120 200 130" stroke="#FFF7D6" stroke-width="14" fill="none" stroke-linecap="round" opacity=".7"/><circle cx="240" cy="220" r="14" fill="#C99A3A" opacity=".6"/><circle cx="140" cy="250" r="10" fill="#C99A3A" opacity=".6"/>`,
    mask: `<defs><linearGradient id="mk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#A8761C"/></linearGradient></defs><path d="M200 40 Q320 40 340 150 L380 330 Q300 370 200 370 Q100 370 20 330 L60 150 Q80 40 200 40Z" fill="url(#mk)"/>` + Array.from({ length: 7 }, (_, k) => `<path d="M${52 + k * 6} ${150 + k * 26} L${348 - k * 6} ${150 + k * 26}" stroke="#2B4C9A" stroke-width="10" opacity=".9"/>`).join("") + `<path d="M120 120 Q200 100 280 120 L290 270 Q200 320 110 270Z" fill="url(#mk)" stroke="#A8761C" stroke-width="4"/><path d="M140 180 Q165 166 188 180 Q165 192 140 180Z M212 180 Q235 166 260 180 Q235 192 212 180Z" fill="#1B1B2A"/><path d="M136 176 L120 186 M264 176 L280 186" stroke="#1B1B2A" stroke-width="6" stroke-linecap="round"/><path d="M200 196 L192 236 L208 236Z" fill="#C99A3A"/><path d="M180 256 Q200 266 220 256" stroke="#8A5E12" stroke-width="6" fill="none" stroke-linecap="round"/><rect x="188" y="290" width="24" height="70" rx="8" fill="#2B4C9A" stroke="#F0C75A" stroke-width="4"/><path d="M188 70 Q200 50 212 70 L206 110 L194 110Z" fill="#F0C75A" stroke="#A8761C" stroke-width="3"/>`,
    jar: `<rect x="120" y="60" width="160" height="30" rx="8" fill="#9AA3AE"/><path d="M110 90 L290 90 L290 330 Q290 360 260 360 L140 360 Q110 360 110 330Z" fill="rgba(200,230,255,.12)" stroke="#CFE6FF" stroke-width="6"/><path d="M114 170 L286 170 L286 330 Q286 356 260 356 L140 356 Q114 356 114 330Z" fill="#E8862E" opacity=".8"/><circle cx="170" cy="230" r="10" fill="#FFE7A0" opacity=".8"/><circle cx="230" cy="280" r="7" fill="#FFE7A0" opacity=".7"/><circle cx="200" cy="320" r="12" fill="#FFE7A0" opacity=".6"/><path d="M130 120 L130 330" stroke="#FFFFFF" stroke-width="8" opacity=".25" stroke-linecap="round"/>`,
    helmet: `<defs><linearGradient id="hv" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#8A5E12"/></linearGradient></defs><path d="M60 250 Q60 60 200 60 Q340 60 340 250 L340 300 Q340 340 300 340 L100 340 Q60 340 60 300Z" fill="#F4F4F2" stroke="#C9C9C4" stroke-width="6"/><path d="M95 230 Q95 110 200 110 Q305 110 305 230 Q305 290 200 296 Q95 290 95 230Z" fill="url(#hv)" stroke="#6E4A0C" stroke-width="6"/><path d="M130 160 Q170 128 222 130" stroke="#FFF7D6" stroke-width="16" fill="none" stroke-linecap="round" opacity=".8"/><rect x="80" y="330" width="240" height="40" rx="14" fill="#C9C9C4"/><circle cx="76" cy="230" r="18" fill="#C9C9C4"/><circle cx="324" cy="230" r="18" fill="#C9C9C4"/>`,
    medal: `<path d="M150 0 L200 150 L250 0" stroke="#2B5CB8" stroke-width="40" fill="none"/><path d="M175 0 L200 90 L225 0" stroke="#E5443B" stroke-width="14" fill="none"/><circle cx="200" cy="250" r="118" fill="#9C6E1C"/><circle cx="200" cy="244" r="116" fill="#F0C75A" stroke="#A8761C" stroke-width="8"/><circle cx="200" cy="244" r="86" fill="none" stroke="#FFF2C4" stroke-width="6" opacity=".6"/><path d="M200 190 L214 228 L254 228 L222 252 L234 292 L200 268 L166 292 L178 252 L146 228 L186 228Z" fill="#FFF2C4" opacity=".85"/>`,
    cup: `<ellipse cx="200" cy="170" rx="175" ry="165" fill="#3FD69A" opacity=".18"/><path d="M90 50 C90 220 120 300 200 300 C280 300 310 220 310 50Z" fill="#8DBB8A" stroke="#3E6B48" stroke-width="5"/><path d="M110 140 Q160 100 200 150 T290 140 M115 230 Q160 190 200 235 T285 230" fill="none" stroke="rgba(20,30,20,.4)" stroke-width="10" stroke-linecap="round"/><ellipse cx="150" cy="190" rx="18" ry="24" fill="none" stroke="rgba(20,30,20,.35)" stroke-width="7"/><ellipse cx="255" cy="185" rx="18" ry="24" fill="none" stroke="rgba(20,30,20,.35)" stroke-width="7"/><rect x="80" y="36" width="240" height="28" rx="10" fill="#F0C75A" stroke="#7A5514" stroke-width="3"/><path d="M170 298 L230 298 L262 345 L138 345Z" fill="#F0C75A" stroke="#7A5514" stroke-width="3"/><path d="M120 70 L130 160" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" opacity=".45"/>`,
    telescope: (() => {
      const hx = (cx, cy, r) => Array.from({ length: 6 }, (_, k) => { const a = Math.PI / 180 * (60 * k - 90); return (cx + r * Math.cos(a)).toFixed(1) + "," + (cy + r * Math.sin(a)).toFixed(1); }).join(" ");
      let h = ""; for (let q = -2; q <= 2; q++) for (let r = -2; r <= 2; r++) { const d = Math.max(Math.abs(q), Math.abs(r), Math.abs(q + r)); if (d < 1 || d > 2) continue; const x = 200 + 27 * Math.sqrt(3) * (q + r / 2), y = 160 + 27 * 1.5 * r; h += `<polygon points="${hx(x, y, 25)}" fill="url(#tgd)" stroke="#7A5514" stroke-width="2"/>`; }
      return `<defs><linearGradient id="tgd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient></defs>` +
        `<path d="M10 330 L200 285 L390 330 L200 380Z" fill="#5B4A86"/><path d="M30 330 L200 292 L370 330 L200 370Z" fill="#8C7BB8"/><path d="M52 330 L200 300 L348 330 L200 360Z" fill="#C7B9E6"/>` +
        `<path d="M200 250 L200 300" stroke="#8A96A3" stroke-width="12"/>` + h +
        [-90, 30, 150].map(a => { const r = a * Math.PI / 180; return `<line x1="200" y1="160" x2="${200 + Math.cos(r) * 120}" y2="${160 + Math.sin(r) * 120}" stroke="#D8DCE3" stroke-width="4"/>`; }).join("") +
        `<circle cx="200" cy="160" r="13" fill="#2A2E36" stroke="#D8DCE3" stroke-width="3"/>`;
    })(),
    statue: `<defs>${statueGrad("pst", false)}<radialGradient id="pstg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs>${statueSvg(200, 390, .62, "url(#pst)", "#6E675B")}<ellipse cx="215" cy="240" rx="60" ry="70" fill="url(#pstg)"/><path d="M188 196 L214 232 L196 258 L230 296" stroke="#FFD24A" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M214 232 L244 226" stroke="#FFD24A" stroke-width="6" fill="none" stroke-linecap="round"/>`,
    egg: `<defs>${eggGrad("peg")}<radialGradient id="pegg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".6"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="250" r="150" fill="url(#pegg)"/>${eggSvg(200, 240, .9, "peg")}`,
    foil: `<defs><linearGradient id="pfl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pflg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".55"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="200" r="180" fill="url(#pflg)"/><path d="M110 90 Q200 70 300 100 L290 320 Q200 300 100 320Z" fill="url(#pfl)" stroke="#7A5514" stroke-width="6"/><path d="M140 120 Q170 112 200 116 L196 190 Q168 188 136 192Z" fill="#FFFFFF" opacity=".35"/><circle cx="200" cy="210" r="9" fill="#FFFFFF"/><circle cx="200" cy="210" r="22" fill="none" stroke="#FFF6DC" stroke-width="4" opacity=".7"/>` + [[40, 200], [70, 160], [60, 250]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="10" fill="#8FE0A8"/>`).join("") + `<path d="M330 200 L380 200 M330 170 L370 150 M330 235 L375 255" stroke="#8FE0A8" stroke-width="7" stroke-linecap="round"/>`,
    gstatue: `<defs>${statueGrad("gst", true)}<radialGradient id="gstg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".55"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="230" r="190" fill="url(#gstg)"/>${statueSvg(200, 390, .62, "url(#gst)", "#7A5514")}`,
    goldhat: `<defs>${hatGrad("phg")}<radialGradient id="phgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".55"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="210" r="190" fill="url(#phgl)"/><g transform="translate(200 362) scale(.7)">${goldHatSvg("phg")}</g>`,
    stool: `<defs>${hatGrad("pstl")}<radialGradient id="pstlg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".55"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="230" r="190" fill="url(#pstlg)"/><g transform="translate(200 330) scale(.82)">${stoolCloth(230)}${goldenStoolSvg("pstl")}</g>`,
    fleece: `<defs><linearGradient id="pfle" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pfleg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".55"/><stop offset="1" stop-color="#FFE27A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="200" r="190" fill="url(#pfleg)"/><path d="M200 40 L200 70" stroke="#4A3220" stroke-width="10"/><path d="M90 60 L310 60" stroke="#4A3220" stroke-width="14" stroke-linecap="round"/><g transform="translate(200 210) rotate(90) scale(.62)"><path d="M-170 -70 C-196 -110 -150 -130 -118 -104 C-70 -124 -30 -132 0 -126 C30 -132 70 -124 118 -104 C150 -130 196 -110 170 -70 C196 -30 196 30 170 70 C196 110 150 130 118 104 C70 124 30 132 0 126 C-30 132 -70 124 -118 104 C-150 130 -196 110 -170 70 C-196 30 -196 -30 -170 -70Z" fill="url(#pfle)" stroke="#8A5E12" stroke-width="8"/>${[-2,-1,0,1,2].map(r=>[-3,-2,-1,0,1,2,3].map(c=>`<path d="M${c*40+(r%2?20:0)-12} ${r*40} a12 12 0 1 1 12 12" fill="none" stroke="#FFF6CF" stroke-width="6" stroke-linecap="round" opacity=".85"/>`).join("")).join("")}</g><path d="M130 110 l6 -18 l6 18 l18 6 l-18 6 l-6 18 l-6 -18 l-18 -6Z M280 300 l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5Z" fill="#FFFBE6"/>`,
    detector: `<path d="M330 30 L170 300" stroke="#2E2E32" stroke-width="16" stroke-linecap="round"/><path d="M330 30 L360 -10" stroke="#1A1A1E" stroke-width="26" stroke-linecap="round"/><rect x="262" y="80" width="56" height="36" rx="8" fill="#E07A2E" stroke="#8A3E10" stroke-width="5" transform="rotate(-60 290 98)"/><circle cx="292" cy="96" r="7" fill="#FF3B3B"/><ellipse cx="150" cy="318" rx="96" ry="30" fill="#2E2E32" stroke="#151518" stroke-width="7"/><ellipse cx="150" cy="315" rx="62" ry="16" fill="none" stroke="#5A5A62" stroke-width="6"/><path d="M40 270 Q20 240 40 210 M18 286 Q-12 240 18 194" stroke="#FFE27A" stroke-width="8" fill="none" stroke-linecap="round"/>`,
    crystal: `<defs><radialGradient id="pcrg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".6"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="200" r="190" fill="url(#pcrg)"/><g transform="translate(200 200)">${goldCrystalSvg(1.15)}</g>`,
    spike: `<defs><radialGradient id="pspkg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".6"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="200" r="190" fill="url(#pspkg)"/><g transform="translate(200 196) rotate(18) scale(.98)">${goldSpikeSvg("pspk")}</g>`,
    denture: `<defs><linearGradient id="pdg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pdt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFBEE"/><stop offset="1" stop-color="#E2CF9C"/></linearGradient></defs><path d="M80 130 L180 130 L176 270 Q170 320 130 324 Q90 320 84 270Z" fill="url(#pdt)" stroke="#8C7A5A" stroke-width="8"/><path d="M220 130 L320 130 L316 270 Q310 320 270 324 Q230 320 224 270Z" fill="url(#pdt)" stroke="#8C7A5A" stroke-width="8"/><path d="M104 150 Q98 220 110 280 M244 150 Q238 220 250 280" stroke="#FFFFFF" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/><rect x="40" y="150" width="320" height="56" rx="22" fill="url(#pdg)" stroke="#8A5E12" stroke-width="9"/><path d="M64 170 L336 170" stroke="#FFF7D6" stroke-width="8" stroke-linecap="round" opacity=".7"/><circle cx="130" cy="178" r="12" fill="#FFF0B8" stroke="#8A5E12" stroke-width="5"/><circle cx="270" cy="178" r="12" fill="#FFF0B8" stroke="#8A5E12" stroke-width="5"/>`,
    pommel: `<defs><linearGradient id="ppm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="ppg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF6A6A"/><stop offset=".5" stop-color="#C21E2E"/><stop offset="1" stop-color="#6E0E18"/></linearGradient></defs><path d="M60 290 Q70 110 200 80 Q330 110 340 290Z" fill="url(#ppm)" stroke="#8A5E12" stroke-width="9"/><path d="M110 270 L150 150 L200 270Z M200 270 L250 150 L290 270Z" fill="url(#ppg)" stroke="#8A5E12" stroke-width="5"/><circle cx="200" cy="130" r="20" fill="url(#ppg)" stroke="#8A5E12" stroke-width="4"/><rect x="50" y="288" width="300" height="34" rx="14" fill="url(#ppm)" stroke="#8A5E12" stroke-width="7"/><path d="M120 110 Q160 90 190 92" stroke="#FFF7D6" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>`,
    foldcrown: `<defs>${hatGrad("pbc")}<radialGradient id="pbcg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".55"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="220" r="190" fill="url(#pbcg)"/><g transform="translate(200 280) scale(.66)">${bactCrownSvg("pbc")}</g>`,
    edwardcrown: `<defs>${edGrads("pec")}<radialGradient id="pecg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".5"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="200" r="190" fill="url(#pecg)"/><g transform="translate(200 330) scale(.92)">${edCrownSvg("pec")}</g>`,
    andescrown: `<defs>${andesGrads("pac")}<radialGradient id="pacg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7FF0B0" stop-opacity=".45"/><stop offset=".6" stop-color="#FFE27A" stop-opacity=".25"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="210" r="190" fill="url(#pacg)"/><g transform="translate(200 262) scale(.66)">${andesCrownSvg("pac")}</g>`,
    probe: `<g transform="translate(200 205) scale(.78)">${probeSvg("ppb")}</g>`,
    torch: `<defs><linearGradient id="ptg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="ptgr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2F7A68"/><stop offset=".45" stop-color="#6CC2A6"/><stop offset="1" stop-color="#245E50"/></linearGradient><radialGradient id="ptgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".7"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="120" r="150" fill="url(#ptgl)"/>` +
      `<path d="M182 250 L218 250 L212 380 L188 380Z" fill="url(#ptgr)" stroke="#1C4A3E" stroke-width="4"/><path d="M120 214 Q200 244 280 214 L262 262 Q200 280 138 262Z" fill="url(#ptgr)" stroke="#1C4A3E" stroke-width="4"/><rect x="112" y="190" width="176" height="18" rx="7" fill="url(#ptgr)" stroke="#1C4A3E" stroke-width="4"/>` +
      `<path d="M200 10 C222 46 268 72 265 126 C263 158 242 180 200 186 C158 180 137 158 135 126 C132 72 178 46 200 10Z" fill="url(#ptg)" stroke="#8A5E12" stroke-width="5"/><path d="M200 34 C214 70 242 90 238 126 C236 148 222 160 200 164 C184 158 172 144 174 122 C178 86 192 62 200 34Z" fill="#FFF6D2" opacity=".5"/>`,
    brasselephant: `<defs>${akGrads("bp")}</defs><ellipse class="beglow" cx="190" cy="230" rx="200" ry="190" fill="url(#akglowbp)" opacity=".5"/><g class="beele" transform="translate(170 330) scale(.92)">${akElephant("bp")}</g><g class="betag" opacity="0"><rect x="130" y="34" width="240" height="72" rx="18" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><text x="250" y="84" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#FFE7A0">Weighs gold</text></g>`,
    hcrown: `<defs><radialGradient id="phcw" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE9B0" stop-opacity=".9"/><stop offset="1" stop-color="#FFC24A" stop-opacity="0"/></radialGradient><linearGradient id="phcg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient></defs><ellipse class="hcglow" cx="200" cy="230" rx="200" ry="175" fill="url(#phcw)" opacity="0"/>` +
      `<path d="M70 390 Q70 336 200 332 Q330 336 330 390 Q200 410 70 390Z" fill="#B3262E" stroke="#6E0E18" stroke-width="5"/><path d="M96 372 Q200 360 304 372" stroke="#E0525A" stroke-width="6" fill="none" opacity=".6"/><g class="hccrown"><g transform="translate(200 346) scale(.92)">${hcCrownSvg("p")}</g></g>` +
      `<g class="hctag" opacity="0"><rect x="96" y="2" width="208" height="58" rx="16" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><text x="200" y="46" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFE7A0">FORT KNOX</text></g>`,
    ironcrown: `<defs><radialGradient id="picw" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE9B0" stop-opacity=".9"/><stop offset="1" stop-color="#FFC24A" stop-opacity="0"/></radialGradient></defs><ellipse class="icglow" cx="200" cy="260" rx="200" ry="170" fill="url(#picw)" opacity="0"/>` +
      `<path d="M60 392 Q60 334 200 330 Q340 334 340 392 Q200 412 60 392Z" fill="#1F3A68" stroke="#0E1E3A" stroke-width="5"/><path d="M86 372 Q200 358 314 372" stroke="#F0C75A" stroke-width="5" fill="none" opacity=".6"/><g class="iccrown"><g transform="translate(200 352) scale(.95)">${icCrownSvg("p")}</g></g>` +
      `<g class="ictag" opacity="0"><rect x="112" y="4" width="176" height="80" rx="18" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="62" text-anchor="middle" font-family="Inter" font-weight="900" font-size="48" fill="#1B120C">Fe</text><path class="icx" d="M130 18 L270 70" stroke="#E5534B" stroke-width="10" stroke-linecap="round" stroke-dasharray="150" stroke-dashoffset="150"/></g>`,
    fennpoem: `<defs><linearGradient id="pfpw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1020"/><stop offset="1" stop-color="#1E1A2A"/></linearGradient><linearGradient id="pfpb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C89A5A"/><stop offset="1" stop-color="#8A5A2A"/></linearGradient><radialGradient id="pfpl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient><clipPath id="pfpc"><rect x="20" y="20" width="360" height="360" rx="40"/></clipPath></defs>` +
      `<g clip-path="url(#pfpc)"><rect x="20" y="20" width="360" height="360" fill="url(#pfpw)"/><path d="M20 20 L20 380 L120 380 L150 300 L110 240 L160 170 L130 20Z" fill="#2A2234"/><path d="M380 20 L380 250 L300 260 L250 300 L240 380 L380 380Z" fill="#251E2E"/><path d="M150 380 L230 300 L380 300 L380 380Z" fill="#1A1420"/>` +
      `<path class="fptrail" d="M130 210 Q200 220 190 270 T300 280" stroke="#F0C75A" stroke-width="7" fill="none" stroke-dasharray="14 10" stroke-linecap="round"/>` +
      `<ellipse class="fpglow" cx="315" cy="262" rx="80" ry="55" fill="url(#pfpl)" opacity=".8"/><g transform="translate(315 290) scale(.55)"><rect x="-70" y="-70" width="140" height="70" rx="6" fill="url(#pfpb)" stroke="#3A2410" stroke-width="6"/><path d="M-74 -70 Q0 -112 74 -70Z" fill="url(#pfpb)" stroke="#3A2410" stroke-width="6"/><rect x="-12" y="-58" width="24" height="26" rx="4" fill="#5A3A18"/></g>` +
      `<g class="fppage"><g transform="translate(110 130) rotate(-8)"><path d="M-70 -90 L66 -90 L72 -60 L64 -30 L74 0 L66 40 L72 90 L-70 90 L-64 50 L-72 10 L-66 -40Z" fill="#FBF4E0" stroke="#5A4A30" stroke-width="4"/>` + Array.from({ length: 7 }, (_, k) => `<rect class="fpline" x="-50" y="${-66 + k * 21}" width="${90 - (k % 3) * 18}" height="8" rx="4" fill="#E0A82A"/>`).join("") + `</g></g></g>` +
      `<g class="fptag" opacity="0"><rect x="196" y="36" width="188" height="68" rx="14" fill="#FFFFFF" fill-opacity=".9" stroke="#E5534B" stroke-width="7"/><text x="290" y="84" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#E5534B">5 DIED</text></g>`,
    fishgold: `<defs><linearGradient id="pfgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pfgw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A2130"/><stop offset="1" stop-color="#0A0E16"/></linearGradient><radialGradient id="pfgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient><clipPath id="pfgc"><rect x="20" y="20" width="360" height="360" rx="40"/></clipPath></defs>` +
      `<g clip-path="url(#pfgc)"><rect x="20" y="20" width="360" height="360" fill="url(#pfgw)"/><path d="M170 20 L270 20 L370 330 L80 330Z" fill="#FFF6D0" opacity=".1"/><rect x="20" y="318" width="360" height="62" fill="#2A303C"/>` +
      `<ellipse class="fgglow" cx="240" cy="240" rx="170" ry="140" fill="url(#pfgl)" opacity=".8"/>` +
      `<g class="fgbars">` + [5, 4, 3, 2, 1].map((c, r) => Array.from({ length: c }, (_, k) => `<path transform="translate(${240 - (c - 1) * 27 + k * 54} ${322 - r * 26})" d="M-26 0 L-20 -22 L20 -22 L26 0Z" fill="url(#pfgg)" stroke="#7A5514" stroke-width="3" stroke-linejoin="round"/>`).join("")).join("") + `</g>` +
      Array.from({ length: 6 }, (_, k) => `<path class="fgspk" d="M0 -12 L3.5 -3.5 L12 0 L3.5 3.5 L0 12 L-3.5 3.5 L-12 0 L-3.5 -3.5Z" fill="#FFFFFF" opacity="0" transform="translate(${[150, 330, 200, 290, 250, 345][k]} ${[230, 250, 290, 200, 170, 300][k]})"/>`).join("") +
      `<path class="fgarrow" d="M138 250 Q170 170 212 190" stroke="#E5534B" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="140" stroke-dashoffset="140"/>` +
      `<g class="fgbill"><g transform="translate(95 290) rotate(-12)"><path d="M-58 -90 L58 -90 L58 80 L44 90 L30 80 L16 90 L2 80 L-12 90 L-26 80 L-40 90 L-58 80Z" fill="#FBF7EC" stroke="#5A5040" stroke-width="4"/><text x="0" y="-60" text-anchor="middle" font-family="Inter" font-weight="900" font-size="17" fill="#1B2A3A">RECEIPT</text><path d="M-30 -20 Q-10 -40 16 -28 L30 -40 L27 -20 L30 0 L16 -12 Q-10 0 -30 -20Z" fill="#3A7AB8" stroke="#1B2A3A" stroke-width="3"/><circle cx="-17" cy="-22" r="3" fill="#1B2A3A"/><text x="0" y="26" text-anchor="middle" font-family="Inter" font-weight="900" font-size="20" fill="#1B2A3A">SEAFOOD</text><rect x="-40" y="40" width="80" height="7" rx="3" fill="#CFC6B0"/><rect x="-40" y="56" width="60" height="7" rx="3" fill="#CFC6B0"/></g></g></g>` +
      `<g class="fgtag" opacity="0"><rect x="150" y="34" width="216" height="62" rx="18" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><text x="258" y="76" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#FFE7A0">C$20 MILLION</text></g>`,
    goldtoilet: `<defs><linearGradient id="pgtg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pgtw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A2A22"/><stop offset="1" stop-color="#2E1410"/></linearGradient><radialGradient id="pgtl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient><clipPath id="pgtc"><rect x="20" y="20" width="360" height="360" rx="40"/></clipPath></defs>` +
      `<g clip-path="url(#pgtc)"><rect x="20" y="20" width="360" height="360" fill="url(#pgtw)"/>` + [0, 1, 2, 3].map(k => `<rect x="${34 + k * 86}" y="190" width="74" height="120" rx="6" fill="none" stroke="#7A4A34" stroke-width="5"/>`).join("") +
      `<path d="M150 20 L250 20 L340 330 L60 330Z" fill="#FFF6D0" opacity=".12"/><rect x="20" y="320" width="360" height="60" fill="#3A1E14"/>` + Array.from({ length: 8 }, (_, k) => `<rect x="${20 + k * 45}" y="${k % 2 ? 320 : 350}" width="45" height="30" fill="#4E2A1C"/>`).join("") +
      `<ellipse class="gtglow" cx="200" cy="250" rx="170" ry="150" fill="url(#pgtl)" opacity=".8"/>` +
      `<g class="gtghost" opacity="0"><g transform="translate(200 344) scale(.82)"><path d="M-78 -300 L78 -300 L78 -186 M-78 -300 L-78 -186 M-114 -150 Q-112 -62 -46 -38 L-58 0 L58 0 L46 -38 Q112 -62 114 -150 M-120 -152 A120 36 0 0 1 120 -152" fill="none" stroke="#F0C75A" stroke-width="7" stroke-dasharray="16 12" stroke-linecap="round"/></g></g>` +
      `<g class="gtwater" opacity="0"><path d="M196 344 Q170 250 120 230 M204 344 Q230 240 290 226 M200 344 Q200 230 200 200" stroke="#9ED8F4" stroke-width="10" fill="none" stroke-linecap="round"/><ellipse cx="200" cy="356" rx="150" ry="16" fill="#7EC4EA" opacity=".7"/></g>` +
      `<g class="gtgold"><g transform="translate(200 344) scale(.82)">${tlToiletSvg("pgtg", true)}</g></g>` +
      Array.from({ length: 6 }, (_, k) => `<path class="gtspk" d="M0 -14 L4 -4 L14 0 L4 4 L0 14 L-4 4 L-14 0 L-4 -4Z" fill="#FFFFFF" opacity="0" transform="translate(${[110, 290, 150, 270, 200, 320][k]} ${[110, 140, 200, 230, 80, 290][k]})"/>`).join("") +
      `<g class="gtporc" opacity="0"><g transform="translate(70 352) scale(.3)">${tlToiletSvg("", false)}</g><rect x="28" y="236" width="84" height="34" rx="17" fill="#FFFFFF" stroke="#1B120C" stroke-width="3"/><text x="70" y="260" text-anchor="middle" font-family="Inter" font-weight="900" font-size="20" fill="#1B120C">YOURS</text></g>` +
      `<rect class="gtflash" x="20" y="20" width="360" height="360" fill="#FFFFFF" opacity="0"/></g><rect x="20" y="20" width="360" height="360" rx="40" fill="none" stroke="#C9CFD8" stroke-width="8"/>` +
      `<g class="gt2d" opacity="0"><rect x="226" y="4" width="170" height="64" rx="32" fill="#B3262E" stroke="#FFFFFF" stroke-width="5"/><text x="311" y="48" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFFFFF">2 DAYS</text></g>` +
      `<g class="gtgone" opacity="0"><rect x="100" y="150" width="200" height="80" rx="16" fill="#FFFFFF" fill-opacity=".9" stroke="#B3262E" stroke-width="9"/><text x="200" y="207" text-anchor="middle" font-family="Inter" font-weight="900" font-size="50" fill="#B3262E">GONE</text></g>`,
    dustmine: `<defs><linearGradient id="pdmsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4B877"/><stop offset=".6" stop-color="#F7DDA4"/><stop offset="1" stop-color="#BFD7A6"/></linearGradient><linearGradient id="pdmb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pdmg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient><clipPath id="pdmc"><rect x="20" y="20" width="360" height="360" rx="40"/></clipPath></defs>` +
      `<g clip-path="url(#pdmc)"><rect x="20" y="20" width="360" height="360" fill="url(#pdmsky)"/><circle cx="300" cy="90" r="70" fill="#FFF6D0" opacity=".7"/>` +
      `<path d="M0 200 Q30 160 60 196 Q90 150 120 192 Q150 160 180 196 Q215 150 250 194 Q280 160 310 196 Q345 150 400 190 L400 400 L0 400Z" fill="#6E946E"/><path d="M0 250 Q35 210 70 246 Q110 200 150 244 Q190 206 230 246 Q270 200 310 244 Q350 210 400 240 L400 400 L0 400Z" fill="#3E6A48"/><path d="M0 330 L400 330 L400 400 L0 400Z" fill="#5A4428"/>` +
      `<ellipse class="dmglow" cx="200" cy="290" rx="170" ry="110" fill="url(#pdmg)" opacity=".8"/>` +
      `<g class="dmbars">` + [[4, 200, 340]].map(([rows, cx, by]) => { let o = ""; for (let r = 0; r < rows; r++) { const k = rows - r; for (let c = 0; c < k; c++) { const x = cx + (c - (k - 1) / 2) * 72, y = by - r * 36; o += `<path d="M${x - 33} ${y} L${x - 24} ${y - 32} L${x + 24} ${y - 32} L${x + 33} ${y}Z" fill="url(#pdmb)" stroke="#7A5514" stroke-width="4" stroke-linejoin="round"/><path d="M${x - 20} ${y - 27} L${x - 4} ${y - 27} L${x - 9} ${y - 6} L${x - 25} ${y - 6}Z" fill="#FFFFFF" opacity=".35"/>`; } } return o; }).join("") + `</g>` +
      `<g class="dmdust">` + Array.from({ length: 44 }, (_, k) => `<circle class="dmp" cx="${110 + (k * 37) % 180}" cy="${220 + (k * 23) % 120}" r="${3 + k % 4 * 2}" fill="#F0C75A" opacity="0"/>`).join("") + `</g>` +
      `<g class="dmman" opacity="0"><g transform="translate(200 345) scale(.95)"><path d="M-27 0 L-22 -72 Q-25 -102 0 -104 Q25 -102 22 -72 L27 0Z" fill="#1A2034" stroke="#F0C75A" stroke-width="5" stroke-linejoin="round"/><circle cx="0" cy="-123" r="20" fill="#1A2034" stroke="#F0C75A" stroke-width="5"/><path d="M-36 -134 L36 -134 L30 -128 L-30 -128Z M-18 -134 Q-17 -160 0 -161 Q17 -160 18 -134Z" fill="#5A4A2E" stroke="#F0C75A" stroke-width="4" stroke-linejoin="round"/></g></g>` +
      `<rect class="dmflash" x="20" y="20" width="360" height="360" fill="#FFFFFF" opacity="0"/></g><rect x="20" y="20" width="360" height="360" rx="40" fill="none" stroke="#C9CFD8" stroke-width="8"/>`,
    goldcell: `<defs><radialGradient id="pgcw" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient><linearGradient id="pgcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pgcs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0C2A44"/><stop offset="1" stop-color="#030A14"/></linearGradient><linearGradient id="pgci" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5A6272"/><stop offset=".45" stop-color="#C9CFD8"/><stop offset="1" stop-color="#4A5262"/></linearGradient><clipPath id="pgcc"><rect x="20" y="20" width="360" height="360" rx="40"/></clipPath></defs>` +
      `<g clip-path="url(#pgcc)"><rect x="20" y="20" width="360" height="360" fill="url(#pgcs)"/><path d="M40 20 L120 20 L330 380 L120 380Z" fill="#FFF6D0" opacity=".14"/><ellipse class="gcglow" cx="200" cy="300" rx="190" ry="120" fill="url(#pgcw)" opacity=".45"/>` +
      [[3, 200, 340]].map(([rows, cx, by]) => { let o = ""; for (let r = 0; r < rows; r++) { const k = rows - r + 1; for (let c = 0; c < k; c++) { const x = cx + (c - (k - 1) / 2) * 78, y = by - r * 40; o += `<path d="M${x - 36} ${y} L${x - 26} ${y - 36} L${x + 26} ${y - 36} L${x + 36} ${y}Z" fill="url(#pgcb)" stroke="#7A5514" stroke-width="4" stroke-linejoin="round"/><path d="M${x - 22} ${y - 30} L${x - 4} ${y - 30} L${x - 10} ${y - 6} L${x - 28} ${y - 6}Z" fill="#FFFFFF" opacity=".35"/>`; } } return o; }).join("") +
      `<g class="gcspark" opacity="0"><path d="M150 230 l6 -18 l6 18 l18 6 l-18 6 l-6 18 l-6 -18 l-18 -6z M260 270 l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5z" fill="#FFFFFF"/></g>` +
      `<g class="gcbars">` + [0, 1, 2, 3, 4, 5].map(k => `<rect x="${44 + k * 62}" y="10" width="18" height="380" fill="url(#pgci)" stroke="#1E2228" stroke-width="3"/>`).join("") + `<rect x="20" y="96" width="360" height="18" fill="url(#pgci)" stroke="#1E2228" stroke-width="3"/></g>` +
      `<rect class="gcflash" x="20" y="20" width="360" height="360" fill="#FFFFFF" opacity="0"/></g><rect x="20" y="20" width="360" height="360" rx="40" fill="none" stroke="#C9CFD8" stroke-width="8"/>` +
      `<g class="gclock" opacity="0"><path d="M176 196 L176 170 Q176 140 200 140 Q224 140 224 170 L224 196" class="gcshackle" stroke="#2A2E36" stroke-width="12" fill="none"/><rect x="160" y="192" width="80" height="66" rx="12" fill="#3A3E48" stroke="#14161C" stroke-width="5"/><circle cx="200" cy="220" r="9" fill="#14161C"/><rect x="196" y="224" width="8" height="18" fill="#14161C"/></g>`,
    kisspaint: `<defs><radialGradient id="pkpw" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE9B0" stop-opacity=".9"/><stop offset="1" stop-color="#FFC24A" stop-opacity="0"/></radialGradient></defs><ellipse class="kpglow" cx="200" cy="220" rx="200" ry="190" fill="url(#pkpw)" opacity="0"/>` +
      `<g class="kppaint"><g transform="translate(200 236) scale(.86)">${kissPaintSvg("p")}</g></g>` +
      `<g class="kptag" opacity="0"><rect x="86" y="2" width="228" height="64" rx="16" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><text x="200" y="48" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFE7A0">REAL GOLD</text></g>`,
    knoxdoc: `<defs><linearGradient id="pkxg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pkxp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBF1D6"/><stop offset="1" stop-color="#E2CE9E"/></linearGradient><radialGradient id="pkxw" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE9B0" stop-opacity=".85"/><stop offset="1" stop-color="#FFC24A" stop-opacity="0"/></radialGradient></defs><ellipse class="kxglow" cx="200" cy="210" rx="200" ry="170" fill="url(#pkxw)" opacity="0"/>` +
      [[100, 3], [300, 3]].map(([cx, rows]) => { let o = ""; for (let r = 0; r < rows; r++) { const k = rows - r; for (let c = 0; c < k; c++) { const x = cx + (c - (k - 1) / 2) * 62, y = 384 - r * 34; o += `<path d="M${x - 30} ${y} L${x - 22} ${y - 30} L${x + 22} ${y - 30} L${x + 30} ${y}Z" fill="url(#pkxg)" stroke="#8A5E12" stroke-width="4" stroke-linejoin="round"/><path d="M${x - 22} ${y - 30} L${x + 22} ${y - 30} L${x + 19} ${y - 23} L${x - 19} ${y - 23}Z" fill="#FFF6D2" opacity=".6"/>`; } } return o; }).join("") +
      `<g class="kxdoc"><rect x="118" y="96" width="164" height="230" rx="6" fill="url(#pkxp)" stroke="#8A6A3A" stroke-width="5"/>` + [0, 1].map(k => `<rect x="104" y="${k ? 312 : 82}" width="192" height="28" rx="14" fill="#E8D4A2" stroke="#8A6A3A" stroke-width="5"/>`).join("") +
      `<text x="200" y="150" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-weight="700" font-size="25" fill="#3A2A14">We the People</text>` + [176, 198, 220, 242, 264, 286].map((y, k) => `<rect x="${136 + (k % 2) * 6}" y="${y}" width="${[128, 116, 124, 104, 126, 84][k]}" height="7" rx="3.5" fill="#8A7650" opacity=".7"/>`).join("") + `</g>` +
      `<g class="kxtag" opacity="0"><rect x="76" y="2" width="248" height="58" rx="16" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><text x="200" y="42" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#FFE7A0">NOT JUST GOLD</text></g>`,
    leadgold: `<defs><radialGradient id="plgpb" cx=".36" cy=".32" r=".75"><stop offset="0" stop-color="#E2E6EE"/><stop offset=".55" stop-color="#8A909C"/><stop offset="1" stop-color="#3E424C"/></radialGradient><radialGradient id="plgau" cx=".36" cy=".32" r=".75"><stop offset="0" stop-color="#FFF6D2"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#9A6A1A"/></radialGradient><radialGradient id="plgw" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF2C4" stop-opacity=".95"/><stop offset=".5" stop-color="#FFD27A" stop-opacity=".6"/><stop offset="1" stop-color="#FFB040" stop-opacity="0"/></radialGradient></defs><ellipse class="lgglow" cx="200" cy="225" rx="195" ry="185" fill="url(#plgw)" opacity="0"/><g class="lgpb"><circle cx="200" cy="225" r="118" fill="url(#plgpb)" stroke="#2A2C34" stroke-width="7"/><text x="200" y="250" text-anchor="middle" font-family="Inter" font-weight="900" font-size="96" fill="#1E2028">Pb</text><text x="200" y="308" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#2A2C34">82</text></g><g class="lgau" opacity="0"><circle cx="200" cy="225" r="118" fill="url(#plgau)" stroke="#8A5E12" stroke-width="7"/><path d="M128 170 Q160 128 214 122" stroke="#FFFFFF" stroke-width="12" fill="none" stroke-linecap="round" opacity=".55"/><text x="200" y="250" text-anchor="middle" font-family="Inter" font-weight="900" font-size="96" fill="#6A4410">Au</text><text x="200" y="308" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#6A4410">79</text></g>` + [0, 1, 2].map(k => `<g class="lgp" opacity="0"><circle r="24" fill="#E5534B" stroke="#7A1E1A" stroke-width="4"/><path d="M-10 0 L10 0 M0 -10 L0 10" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/></g>`).join("") + `<g class="lgflash" opacity="0"><circle cx="200" cy="225" r="150" fill="#FFFFFF"/></g><g class="lgtag" opacity="0"><rect x="60" y="8" width="280" height="64" rx="32" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFE7A0">SPLIT SECOND</text></g>`,
    goldlead: `<defs><linearGradient id="pglg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pglw" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFD27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFB040" stop-opacity="0"/></radialGradient><radialGradient id="pgls" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#C8CCD4"/><stop offset=".6" stop-color="#7A808C"/><stop offset="1" stop-color="#3E424C"/></radialGradient></defs><ellipse class="glglow" cx="200" cy="240" rx="200" ry="150" fill="url(#pglw)" opacity=".6"/><g class="glbar"><path d="M60 300 L100 200 L300 200 L340 300Z" fill="url(#pglg)" stroke="#8A5E12" stroke-width="7" stroke-linejoin="round"/><path d="M100 200 L300 200 L286 230 L114 230Z" fill="#FFF6D2" opacity=".55"/><text x="200" y="278" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#8A5E12">GOLD</text></g><g class="gllead" opacity="0">` + Array.from({ length: 46 }, (_, k) => { const row = Math.floor(Math.sqrt(k * 2)), x = 200 + ((k * 37) % 13 - 6) * (20 - row * 1.2), y = 300 - row * 13 - (k % 3) * 3; return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="13" fill="url(#pgls)" stroke="#2A2C34" stroke-width="2.5"/>`; }).join("") + `</g><g class="gllock" transform="translate(200 160)"><path class="glshackle" d="M-30 0 L-30 -36 Q-30 -66 0 -66 Q30 -66 30 -36 L30 0" fill="none" stroke="#9AA2AE" stroke-width="12" stroke-linecap="round"/><rect x="-46" y="-4" width="92" height="74" rx="12" fill="#5A606C" stroke="#2A2E36" stroke-width="6"/><circle cx="0" cy="26" r="9" fill="#1A1C22"/><path d="M0 30 L0 50" stroke="#1A1C22" stroke-width="8"/></g><g class="gltag" opacity="0"><rect x="110" y="40" width="180" height="76" rx="18" fill="#3E424C" stroke="#C8CCD4" stroke-width="5"/><text x="200" y="92" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#F2F4F8">LEAD</text></g>`,
    goldrhino: `<defs>${rhGrads("gp")}</defs><ellipse class="grglow" cx="200" cy="210" rx="200" ry="170" fill="url(#rhglowgp)" opacity=".5"/><g class="grrh" transform="translate(186 300) scale(.95)">${rhRhino("gp")}</g><rect x="40" y="298" width="320" height="22" rx="9" fill="#C9CFD8" stroke="#4A515C" stroke-width="5"/><rect x="70" y="320" width="260" height="68" rx="14" fill="#2A3040" stroke="#4A515C" stroke-width="5"/><rect x="110" y="332" width="180" height="46" rx="8" fill="#0E1A12"/><text class="grnum" x="200" y="368" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#7CFFA8">37.4 g</text><g class="grtag" opacity="0"><rect x="100" y="172" width="200" height="76" rx="18" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><text x="200" y="224" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#FFE7A0">Hollow</text></g>`,
    gramxray: `<defs><radialGradient id="pgrw" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="pgrx"><rect class="grxr" x="0" y="0" width="0" height="400"/></clipPath></defs><ellipse class="grglow" cx="190" cy="220" rx="190" ry="190" fill="url(#pgrw)" opacity=".5"/><g transform="translate(210 392) scale(.72)">${gramMarkup("pg", {})}</g><g clip-path="url(#pgrx)"><g transform="translate(210 392) scale(.72)">${gramMarkup("ps", { metal: "grey", noHorn: true })}</g></g><rect class="grxl" x="0" y="60" width="10" height="340" rx="5" fill="#7CF0FF" opacity="0"/><g class="grxtag" opacity="0"><rect x="222" y="26" width="172" height="72" rx="18" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><text x="308" y="76" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#FFE7A0">Zn + Al</text></g>`,
    gramgold: `<defs><radialGradient id="pgrg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs><ellipse class="grgglow" cx="190" cy="220" rx="190" ry="190" fill="url(#pgrg)" opacity=".5"/><g transform="translate(210 392) scale(.72)">${gramMarkup("pq", {})}</g><g class="grgtag" opacity="0"><rect x="206" y="26" width="188" height="72" rx="18" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><text x="300" y="74" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#FFE7A0">Grammium</text></g>`,
    palme: `<defs><radialGradient id="ppmg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs><ellipse class="pmglow" cx="190" cy="200" rx="180" ry="200" fill="url(#ppmg)" opacity=".5"/><g transform="translate(190 388) scale(.66)">${palmeMarkup("p", {})}</g><g class="pmtag" opacity="0"><rect x="236" y="40" width="158" height="74" rx="18" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><text x="315" y="92" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#FFE7A0">118 g</text></g>`,
    hooptrophy: `<defs><radialGradient id="phtg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".75"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs><ellipse class="htglow" cx="200" cy="230" rx="190" ry="200" fill="url(#phtg)" opacity=".5"/><g transform="translate(200 392) scale(.7)">${hoopTrophyMarkup("p", "gold")}</g><g class="httag" opacity="0"><rect x="236" y="36" width="150" height="74" rx="18" fill="#E5534B" stroke="#7A1E18" stroke-width="5"/><text x="311" y="88" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#FFFFFF">NEW</text></g>`,
    trophy: `<defs><linearGradient id="ptp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="ptpm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0E5A3A"/><stop offset=".4" stop-color="#2FA36A"/><stop offset="1" stop-color="#0C4A30"/></linearGradient><radialGradient id="ptpg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".7"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs><circle cx="200" cy="170" r="170" fill="url(#ptpg)"/>` +
      `<path d="M130 380 L270 380 L262 356 L138 356Z" fill="url(#ptp)" stroke="#8A5E12" stroke-width="4"/><rect x="140" y="336" width="120" height="20" rx="4" fill="url(#ptpm)" stroke="#0A3A26" stroke-width="3"/><path d="M142 336 L258 336 L250 322 L150 322Z" fill="url(#ptp)" stroke="#8A5E12" stroke-width="3"/><rect x="150" y="304" width="100" height="18" rx="4" fill="url(#ptpm)" stroke="#0A3A26" stroke-width="3"/><path d="M152 304 L248 304 L234 290 L166 290Z" fill="url(#ptp)" stroke="#8A5E12" stroke-width="4"/>` +
      `<path d="M168 290 C148 248 226 232 214 196 C206 172 156 172 146 142 L168 140 C174 160 214 166 228 192 C244 226 180 250 194 290Z" fill="url(#ptp)" stroke="#8A5E12" stroke-width="4"/><path d="M232 290 C252 248 174 232 186 196 C194 172 244 172 254 142 L232 140 C226 160 186 166 172 192 C156 226 220 250 206 290Z" fill="url(#ptp)" stroke="#8A5E12" stroke-width="4"/><circle cx="200" cy="96" r="54" fill="url(#ptp)" stroke="#8A5E12" stroke-width="4"/><path d="M164 76 Q186 82 180 98 Q172 114 192 122 M214 58 Q232 72 226 90 Q222 104 240 110" stroke="#8A5E12" stroke-width="4" fill="none" opacity=".55"/><ellipse cx="182" cy="72" rx="14" ry="8" fill="#FFFFFF" opacity=".6" transform="rotate(-30 182 72)"/>`,
    goldrock: `<defs>${goldRockGrads("pgr")}</defs><ellipse cx="200" cy="230" rx="200" ry="200" fill="url(#pgrg)"/><path d="M60 400 L110 352 L178 344 L230 352 L320 400Z" fill="#4A4258" stroke="#2A2436" stroke-width="5"/><g transform="translate(196 350) scale(.62)">${goldRockSvg("pgr")}</g>`,
    chest: `<defs><linearGradient id="pchw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A5A30"/><stop offset="1" stop-color="#4E3018"/></linearGradient><linearGradient id="pchg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pchl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".65"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><ellipse cx="200" cy="200" rx="200" ry="170" fill="url(#pchl)"/>` +
      `<path d="M70 150 Q70 70 200 66 Q330 70 330 150Z" fill="url(#pchw)" stroke="#2A1A0C" stroke-width="6" transform="rotate(-24 70 150) translate(-6 -20)"/>` +
      `<path d="M78 190 Q120 120 200 116 Q280 120 322 190Z" fill="url(#pchg)" stroke="#7A5210" stroke-width="5"/>` + [[120, 170], [160, 150], [205, 140], [250, 152], [288, 172], [180, 176], [235, 178]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="22" ry="9" fill="url(#pchg)" stroke="#7A5210" stroke-width="3"/>`).join("") +
      `<g transform="translate(150 96)"><path d="M-40 30 L-40 -14 L-22 6 L0 -26 L22 6 L40 -14 L40 30Z" fill="url(#pchg)" stroke="#7A5210" stroke-width="5" stroke-linejoin="round"/><circle cx="0" cy="12" r="8" fill="#D94A5A"/><circle cx="-26" cy="16" r="5" fill="#3E8FE0"/><circle cx="26" cy="16" r="5" fill="#3FBF7F"/></g>` +
      `<g transform="translate(262 104)"><path d="M-26 -30 Q-26 6 0 10 Q26 6 26 -30Z" fill="url(#pchg)" stroke="#7A5210" stroke-width="4"/><path d="M0 10 L0 30 M-16 32 L16 32" stroke="#B07D22" stroke-width="7" stroke-linecap="round"/></g>` +
      `<rect x="70" y="186" width="260" height="170" rx="10" fill="url(#pchw)" stroke="#2A1A0C" stroke-width="6"/>` + [110, 290].map(x => `<rect x="${x - 12}" y="186" width="24" height="170" fill="#3A3A40" stroke="#1A1A1E" stroke-width="3"/>`).join("") + `<rect x="70" y="210" width="260" height="16" fill="#3A3A40"/><rect x="182" y="238" width="36" height="44" rx="6" fill="url(#pchg)" stroke="#7A5210" stroke-width="4"/><circle cx="200" cy="256" r="6" fill="#2A1A0C"/>` +
      `<path d="M330 60 l7 -20 l7 20 l20 7 l-20 7 l-7 20 l-7 -20 l-20 -7Z" fill="#FFF6D2"/><path d="M52 110 l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5Z" fill="#FFF6D2"/>`,
    fungus: `<defs><radialGradient id="pfgp" cx=".45" cy=".4" r=".6"><stop offset="0" stop-color="#FFE4F0"/><stop offset=".55" stop-color="#F4A6C8"/><stop offset="1" stop-color="#D86A9C"/></radialGradient><linearGradient id="pfgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A65A30"/><stop offset="1" stop-color="#5A2A12"/></linearGradient><radialGradient id="pfgg" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#FFF6C8"/><stop offset=".5" stop-color="#F7CF55"/><stop offset="1" stop-color="#B07D22"/></radialGradient></defs>` +
      `<path d="M30 330 Q40 270 120 262 Q200 250 280 262 Q366 270 372 330 Q360 384 200 388 Q40 384 30 330Z" fill="url(#pfgs)" stroke="#3A1808" stroke-width="6"/>` + [[90, 320], [150, 350], [250, 340], [320, 318], [200, 310]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="14" ry="9" fill="#C07040" opacity=".6"/>`).join("") +
      [[-1.2, 130], [-.8, 150], [-.4, 160], [0, 150], [.4, 160], [.8, 150], [1.2, 130]].map(([a, r]) => `<path d="M200 250 Q${(200 + Math.sin(a) * r * .6).toFixed(1)} ${(250 - Math.cos(a) * r * .5).toFixed(1)} ${(200 + Math.sin(a) * r).toFixed(1)} ${(250 - Math.cos(a) * r * .8).toFixed(1)}" stroke="#F4A6C8" stroke-width="7" fill="none" stroke-linecap="round"/>`).join("") +
      Array.from({ length: 13 }, (_, k) => { const a = k * 2.4, d = 20 + (k % 4) * 22; return `<circle cx="${(200 + Math.cos(a) * d * 1.4).toFixed(1)}" cy="${(200 + Math.sin(a) * d * .7).toFixed(1)}" r="${52 - (k % 3) * 8}" fill="url(#pfgp)" stroke="#B04A7E" stroke-width="4"/>`; }).join("") +
      `<ellipse cx="160" cy="156" rx="52" ry="18" fill="#FFFFFF" opacity=".45"/>` +
      [[120, 190], [170, 230], [236, 176], [280, 214], [200, 150], [140, 240], [258, 250], [310, 180], [96, 222], [222, 214]].map(([x, y], k) => `<circle cx="${x}" cy="${y}" r="${5 + (k % 3) * 2}" fill="url(#pfgg)" stroke="#8A5E12" stroke-width="2"/>`).join("") +
      `<path d="M330 90 l7 -20 l7 20 l20 7 l-20 7 l-7 20 l-7 -20 l-20 -7Z" fill="#FFF6D2"/><path d="M70 120 l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5Z" fill="#FFF6D2"/><path d="M250 120 l4 -11 l4 11 l11 4 l-11 4 l-4 11 l-4 -11 l-11 -4Z" fill="#FFF6D2"/>`,
    greenfinger: `<defs><linearGradient id="pgfs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#D99A6C"/><stop offset=".45" stop-color="#F3C9A0"/><stop offset="1" stop-color="#C98A5C"/></linearGradient><linearGradient id="pgfg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient></defs>` +
      `<rect x="130" y="20" width="140" height="420" rx="70" fill="url(#pgfs)" stroke="#8A5A3C" stroke-width="6"/><rect x="160" y="40" width="80" height="84" rx="36" fill="#F8DCCF" stroke="#C99484" stroke-width="4"/><path d="M166 178 Q200 190 234 178 M170 196 Q200 204 230 196" stroke="#B07A54" stroke-width="4" fill="none" stroke-linecap="round"/>` +
      `<g class="gfband" opacity="0"><rect x="134" y="262" width="132" height="56" fill="#3FA86A" opacity=".85"/><path d="M140 276 L260 276 M140 300 L260 300" stroke="#2A7A4A" stroke-width="4" opacity=".6"/></g>` +
      `<g class="gfring"><rect x="114" y="254" width="172" height="72" rx="24" fill="url(#pgfg)" stroke="#7A5512" stroke-width="6"/><rect x="128" y="264" width="144" height="14" rx="7" fill="#FFF6D2" opacity=".6"/></g>` +
      `<g class="gftag" opacity="0"><path d="M268 290 L290 290" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/><circle cx="330" cy="290" r="44" fill="#B87333" stroke="#5A3010" stroke-width="5"/><text x="330" y="304" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#FFFFFF">Cu</text></g>`,
    goldvinyl: `<defs><linearGradient id="pgv" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pgvg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".55"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs>` +
      `<circle cx="200" cy="190" r="190" fill="url(#pgvg)"/><rect x="40" y="30" width="320" height="320" rx="10" fill="#2A1A10" stroke="#120A06" stroke-width="6"/><rect x="56" y="46" width="288" height="288" rx="6" fill="#1F3A68" stroke="#F0C75A" stroke-width="6"/>` +
      `<circle cx="200" cy="190" r="118" fill="url(#pgv)" stroke="#8A5E12" stroke-width="4"/>` + [0, 1, 2, 3, 4, 5, 6].map(k => `<circle cx="200" cy="190" r="${50 + k * 9}" fill="none" stroke="#B07D22" stroke-width="2" opacity=".8"/>`).join("") +
      `<circle cx="200" cy="190" r="34" fill="url(#pgv)" stroke="#8A5E12" stroke-width="3"/><circle cx="200" cy="190" r="5" fill="#1B120C"/><path d="M118 150 Q200 90 282 150" stroke="#FFFFFF" stroke-width="7" fill="none" opacity=".45" stroke-linecap="round"/>` +
      `<path d="M330 70 l7 -20 l7 20 l20 7 l-20 7 l-7 20 l-7 -20 l-20 -7Z" fill="#FFF6D2"/><path d="M60 300 l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5Z" fill="#FFF6D2"/>`,
    goldpile: `<defs><linearGradient id="pgp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".55" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pgpg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".6"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><ellipse cx="200" cy="250" rx="210" ry="160" fill="url(#pgpg)"/>` +
      [4, 3, 2, 1].map((cnt, row) => Array.from({ length: cnt }, (_, c) => { const x = 200 + (c - (cnt - 1) / 2) * 92, y = 340 - row * 48; return `<path d="M${x - 40} ${y - 20} L${x + 40} ${y - 20} L${x + 48} ${y + 20} L${x - 48} ${y + 20}Z" fill="url(#pgp)" stroke="#7A5210" stroke-width="5" stroke-linejoin="round"/><path d="M${x - 32} ${y - 12} L${x + 32} ${y - 12}" stroke="#FFF6D2" stroke-width="4" opacity=".8"/>`; }).join("")).join("") +
      `<ellipse cx="66" cy="352" rx="44" ry="16" fill="url(#pgp)" stroke="#7A5210" stroke-width="4"/><ellipse cx="338" cy="356" rx="40" ry="14" fill="url(#pgp)" stroke="#7A5210" stroke-width="4"/><path d="M200 110 l8 -26 l8 26 l26 8 l-26 8 l-8 26 l-8 -26 l-26 -8Z" fill="#FFF6D2" opacity=".9"/>`,
    throne: '<g transform="translate(200 392) scale(.72)">' + ptThroneSvg("pthr") + '</g>',
    goddess: `<defs><radialGradient id="pgdh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs><ellipse class="gdglow" cx="200" cy="210" rx="200" ry="200" fill="url(#pgdh)"/>` + taraSvg("pgd") + `<path d="M330 70 l7 -20 l7 20 l20 7 l-20 7 l-7 20 l-7 -20 l-20 -7Z" fill="#FFF6D2"/><path d="M62 120 l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5Z" fill="#FFF6D2"/>`,
    testkit: `<defs><radialGradient id="ptkg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FF5A6A" stop-opacity=".55"/><stop offset="1" stop-color="#FF2A3A" stop-opacity="0"/></radialGradient></defs>` +
      `<g transform="rotate(-16 200 200)"><rect x="40" y="140" width="320" height="120" rx="48" fill="#F4F6F9" stroke="#8A94A3" stroke-width="7"/><circle cx="104" cy="200" r="30" fill="#DDE2E9" stroke="#8A94A3" stroke-width="6"/><circle cx="104" cy="200" r="16" fill="#EEF1F5"/>` +
      `<rect x="160" y="178" width="170" height="44" rx="10" fill="#FFFFFF" stroke="#8A94A3" stroke-width="6"/><ellipse cx="236" cy="200" rx="70" ry="40" fill="url(#ptkg)"/><rect x="222" y="181" width="14" height="38" rx="3" fill="#C8203A"/><rect x="286" y="181" width="14" height="38" rx="3" fill="#C8203A"/>` +
      `<text x="229" y="170" text-anchor="middle" font-family="Inter" font-weight="900" font-size="26" fill="#5A606C">T</text><text x="293" y="170" text-anchor="middle" font-family="Inter" font-weight="900" font-size="26" fill="#5A606C">C</text></g>` +
      `<path d="M330 70 l7 -20 l7 20 l20 7 l-20 7 l-7 20 l-7 -20 l-20 -7Z" fill="#FFF6D2"/><path d="M66 300 l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5Z" fill="#FFF6D2"/>`,
    youphone: `<defs><radialGradient id="pypg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><radialGradient id="pypb" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#8FD3FF" stop-opacity=".6"/><stop offset="1" stop-color="#5AB8FF" stop-opacity="0"/></radialGradient></defs>` +
      `<path d="M8 0 L-30 400 L150 400Z" fill="#FFF6D0" opacity=".07"/><path d="M392 0 L250 400 L430 400Z" fill="#FFF6D0" opacity=".07"/>` +
      `<ellipse class="ypglowL" cx="76" cy="180" rx="80" ry="130" fill="url(#pypb)" opacity=".4"/><ellipse class="ypglowR" cx="330" cy="180" rx="80" ry="130" fill="url(#pypg)" opacity=".35"/>` +
      `<g><rect x="24" y="292" width="104" height="72" rx="4" fill="#2A2E3E" stroke="#5A6078" stroke-width="3"/><rect x="18" y="286" width="116" height="12" rx="3" fill="#454B62"/></g>` +
      `<g><rect x="278" y="292" width="104" height="72" rx="4" fill="#2A2E3E" stroke="#5A6078" stroke-width="3"/><rect x="272" y="286" width="116" height="12" rx="3" fill="#454B62"/></g>` +
      `<g class="yphum"><g transform="translate(76 287) scale(.5)">${ypHumanMarkup("pyh")}</g></g>` +
      `<g class="ypph"><g transform="translate(330 287) scale(.52)">${ypPhoneMarkup("pyp", { xray: true })}</g></g>` +
      `<text class="ypq" x="203" y="120" text-anchor="middle" font-family="Inter" font-weight="900" font-size="80" fill="#F0C75A" stroke="#3A2A0C" stroke-width="4" paint-order="stroke" opacity="0">?</text>` +
      `<g class="yptagL" opacity="0"><rect x="28" y="12" width="96" height="28" rx="14" fill="#1F3A68" stroke="#F0C75A" stroke-width="2.5"/><text x="76" y="32" text-anchor="middle" font-family="Inter" font-weight="900" font-size="18" fill="#FFE7A0">YOU</text></g>` +
      `<g class="yptagR" opacity="0"><rect x="276" y="44" width="108" height="28" rx="14" fill="#1F3A68" stroke="#F0C75A" stroke-width="2.5"/><text x="330" y="64" text-anchor="middle" font-family="Inter" font-weight="900" font-size="18" fill="#FFE7A0">PHONE</text></g>`,
    geigerring: (typeof lrHand === "function" && typeof hrGeiger === "function") ? `<defs><radialGradient id="pgrbg" cx=".5" cy=".45" r=".55"><stop offset="0" stop-color="#2A4566" stop-opacity=".95"/><stop offset="1" stop-color="#0B1422" stop-opacity="0"/></radialGradient><linearGradient id="hrbP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4C8"/><stop offset=".45" stop-color="#E8B84A"/><stop offset=".55" stop-color="#B8862A"/><stop offset="1" stop-color="#F6D477"/></linearGradient></defs>` +
      `<ellipse cx="200" cy="200" rx="210" ry="200" fill="url(#pgrbg)"/>` +
      `<g class="grwave">` + [0, 1, 2].map(() => `<ellipse cx="255" cy="150" rx="30" ry="40" fill="none" stroke="#FF4A3A" stroke-width="5" opacity="0"/>`).join("") + `</g>` +
      `<g transform="translate(305 150) scale(.72)">` + lrHand("#E9C39A", "#5A3A22", "#2B3A55", "#E8E2D6", false) + `<g transform="translate(-70 0)">` + hrRing("P", 15, 26, 11) + `</g></g>` +
      `<g class="grprobe"><path d="M170 300 Q230 300 270 228" stroke="#1B1B1B" stroke-width="5" fill="none"/><rect x="248" y="200" width="62" height="24" rx="10" fill="#3A3A42" stroke="#1B1B1B" stroke-width="3" transform="rotate(-24 279 212)"/><rect x="240" y="204" width="12" height="16" rx="4" fill="#8A9099" transform="rotate(-24 279 212)"/></g>` +
      `<g class="grgm" transform="translate(115 330) scale(.6)">` + hrGeiger() + `</g>` +
      `<g class="grtag" opacity="0"><rect x="30" y="8" width="340" height="62" rx="31" fill="#E5453B" stroke="#FFFFFF" stroke-width="4"/><g transform="translate(68 39)">` + hrTrefoil(18) + `</g><text x="222" y="50" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#FFFFFF">RADIOACTIVE</text></g>` : "",
    mudring: `<defs><linearGradient id="pmrs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2F5F9"/><stop offset=".45" stop-color="#C9D0DA"/><stop offset=".55" stop-color="#AEB7C3"/><stop offset="1" stop-color="#E9EDF2"/></linearGradient><linearGradient id="pmrm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6A4626"/><stop offset="1" stop-color="#2A180A"/></linearGradient><radialGradient id="pmrg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#EAF4FF" stop-opacity=".9"/><stop offset="1" stop-color="#9CC4FF" stop-opacity="0"/></radialGradient></defs>` +
      `<ellipse class="mrglow" cx="170" cy="170" rx="190" ry="150" fill="url(#pmrg)" opacity=".5"/>` +
      `<ellipse cx="170" cy="282" rx="180" ry="78" fill="url(#pmrm)"/>` +
      `<g class="mrring"><ellipse cx="170" cy="190" rx="136" ry="80" fill="none" stroke="#3A414C" stroke-width="40"/><ellipse cx="170" cy="190" rx="136" ry="80" fill="none" stroke="url(#pmrs)" stroke-width="32"/><path d="M58 150 Q170 92 282 150" stroke="#FFFFFF" stroke-width="9" fill="none" stroke-linecap="round" opacity=".85"/>` +
      `<path class="mreng" d="M96 222 q8 -12 14 0 q6 10 12 -2 q8 -12 12 2 q6 8 14 -4 q6 -8 12 2 q8 10 14 -2 q6 -10 12 2 q8 8 14 -4 q6 -8 12 2" stroke="#FFE7A0" stroke-width="5" fill="none" stroke-linecap="round" opacity="0"/>` +
      `<ellipse cx="62" cy="160" rx="16" ry="10" fill="#5E3E22"/><ellipse cx="286" cy="206" rx="14" ry="9" fill="#4A2E16"/><ellipse cx="226" cy="118" rx="11" ry="7" fill="#5E3E22"/></g>` +
      `<path d="M-6 270 Q170 236 346 270 Q346 340 170 360 Q-6 340 -6 270Z" fill="url(#pmrm)"/>` +
      Array.from({ length: 24 }, (_, k) => { const x = 4 + k * 14.5, h = 22 + (k * 37) % 26, y = 266 - 26 * Math.sin(Math.PI * (x + 6) / 352); return `<path d="M${x.toFixed(1)} ${(y + 6).toFixed(1)} q${k % 2 ? 6 : -4} ${-h * .55} ${k % 2 ? 4 : -6} ${-h} q4 ${h * .5} 9 ${h}Z" fill="${k % 3 ? "#3E7A3A" : "#2E6230"}"/>`; }).join("") +
      `<ellipse cx="90" cy="310" rx="16" ry="7" fill="#8A6040" opacity=".6"/><ellipse cx="250" cy="320" rx="20" ry="8" fill="#8A6040" opacity=".6"/>` +
      `<path class="mrstar" d="M0 -22 L5 -5 L22 0 L5 5 L0 22 L-5 5 L-22 0 L-5 -5Z" fill="#FFFFFF" opacity=".8"/>` +
      `<g class="mrtag" opacity="0"><circle cx="330" cy="70" r="30" fill="#E5534B" stroke="#FFFFFF" stroke-width="4"/><text x="330" y="83" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#FFFFFF">?</text></g>`,
    ballonsplit: ballonPropMarkup(),
    skydagger: skydaggerPropMarkup(),
    tennispair: `<defs><radialGradient id="ptpg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
      `<path d="M8 0 L-30 400 L140 400Z" fill="#FFF6D0" opacity=".07"/><path d="M392 0 L260 400 L430 400Z" fill="#FFF6D0" opacity=".07"/>` +
      `<ellipse class="tpglowL" cx="72" cy="270" rx="80" ry="100" fill="url(#ptpg)" opacity=".35"/><ellipse class="tpglowR" cx="334" cy="262" rx="78" ry="78" fill="url(#ptpg)" opacity=".35"/>` +
      `<g class="tpcup"><g transform="translate(72 372) scale(.36)">${wimCupMarkup("ptpc", "gold")}</g></g>` +
      `<g class="tpdish"><path d="M334 300 L310 372 M334 300 L358 372" stroke="#3A2A18" stroke-width="7" stroke-linecap="round"/><g transform="translate(334 262) scale(.32)">${wimDishMarkup("ptpd", "gold")}</g></g>` +
      `<g class="tptagL" opacity="0"><rect x="8" y="132" width="128" height="30" rx="15" fill="#F0C75A" stroke="#7A5210" stroke-width="2.5"/><text class="tptxtL" x="72" y="153" text-anchor="middle" font-family="Inter" font-weight="900" font-size="17" fill="#1B120C">GOLD?</text></g>` +
      `<g class="tptagR" opacity="0"><rect x="270" y="150" width="128" height="30" rx="15" fill="#E4E8EE" stroke="#5E6672" stroke-width="2.5"/><text class="tptxtR" x="334" y="171" text-anchor="middle" font-family="Inter" font-weight="900" font-size="17" fill="#1B120C">SILVER?</text></g>` +
      `<g class="tpq" opacity="0"><circle cx="200" cy="120" r="30" fill="#E5534B" stroke="#FFFFFF" stroke-width="4"/><text x="200" y="133" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#FFFFFF">?</text></g>`,
    nobelpair: `<defs><radialGradient id="pnbg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
      `<path d="M8 0 L-30 400 L140 400Z" fill="#FFF6D0" opacity=".07"/><path d="M392 0 L260 400 L430 400Z" fill="#FFF6D0" opacity=".07"/>` +
      `<ellipse class="nbglowL" cx="76" cy="220" rx="80" ry="80" fill="url(#pnbg)" opacity=".35"/><ellipse class="nbglowR" cx="324" cy="220" rx="80" ry="80" fill="url(#pnbg)" opacity=".35"/>` +
      `<g><rect x="24" y="292" width="104" height="72" rx="4" fill="#2A2E3E" stroke="#5A6078" stroke-width="3"/><rect x="18" y="286" width="116" height="12" rx="3" fill="#454B62"/></g>` +
      `<g><rect x="272" y="292" width="104" height="72" rx="4" fill="#2A2E3E" stroke="#5A6078" stroke-width="3"/><rect x="266" y="286" width="116" height="12" rx="3" fill="#454B62"/></g>` +
      `<g class="nbmedL"><g transform="translate(76 226)">${nobelMedalMarkup("pL", 54)}</g></g>` +
      `<g class="nbmedR"><g transform="translate(324 226)">${nobelMedalMarkup("pR", 54)}</g></g>` +
      `<g class="nbtagL" opacity="0"><rect x="14" y="128" width="124" height="28" rx="14" fill="#1F3A68" stroke="#F0C75A" stroke-width="2.5"/><text x="76" y="148" text-anchor="middle" font-family="Inter" font-weight="900" font-size="16" fill="#FFE7A0">BEFORE 1980</text></g>` +
      `<g class="nbtagR" opacity="0"><rect x="274" y="128" width="100" height="28" rx="14" fill="#1F3A68" stroke="#F0C75A" stroke-width="2.5"/><text x="324" y="148" text-anchor="middle" font-family="Inter" font-weight="900" font-size="17" fill="#FFE7A0">TODAY</text></g>` +
      `<g class="nbq" opacity="0"><circle cx="200" cy="120" r="30" fill="#E5534B" stroke="#FFFFFF" stroke-width="4"/><text x="200" y="133" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#FFFFFF">?</text></g>`,
    tutpair: `<defs><radialGradient id="ptug" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
      `<path d="M8 0 L-30 400 L140 400Z" fill="#FFF6D0" opacity=".07"/><path d="M392 0 L260 400 L430 400Z" fill="#FFF6D0" opacity=".07"/>` +
      `<ellipse class="tuglowL" cx="72" cy="235" rx="70" ry="90" fill="url(#ptug)" opacity=".35"/><ellipse class="tuglowR" cx="344" cy="190" rx="70" ry="140" fill="url(#ptug)" opacity=".35"/>` +
      `<g><rect x="6" y="292" width="104" height="72" rx="4" fill="#2A2E3E" stroke="#5A6078" stroke-width="3"/><rect x="0" y="286" width="116" height="12" rx="3" fill="#454B62"/></g>` +
      `<g><rect x="292" y="292" width="104" height="72" rx="4" fill="#2A2E3E" stroke="#5A6078" stroke-width="3"/><rect x="286" y="286" width="116" height="12" rx="3" fill="#454B62"/></g>` +
      `<g class="tumask"><g transform="translate(72 287) scale(.42)">${tutMaskMarkup("pa")}</g></g>` +
      `<g class="tucof"><g transform="translate(344 287) scale(.37)">${tutCoffinMarkup("pb", {})}</g></g>` +
      `<g class="tutagL" opacity="0"><rect x="24" y="150" width="96" height="26" rx="13" fill="#1F3A68" stroke="#F0C75A" stroke-width="2.5"/><text x="72" y="169" text-anchor="middle" font-family="Inter" font-weight="900" font-size="17" fill="#FFE7A0">MASK</text></g>` +
      `<g class="tutagR" opacity="0"><rect x="276" y="50" width="108" height="26" rx="13" fill="#1F3A68" stroke="#F0C75A" stroke-width="2.5"/><text x="330" y="69" text-anchor="middle" font-family="Inter" font-weight="900" font-size="17" fill="#FFE7A0">COFFIN</text></g>`,
    studmark: `<defs><radialGradient id="psmg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".7"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><radialGradient id="psmf" cx=".38" cy=".34" r=".75"><stop offset="0" stop-color="#FFF6D2"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#9A6A1A"/></radialGradient></defs>` +
      `<ellipse class="smglow" cx="200" cy="200" rx="190" ry="190" fill="url(#psmg)" opacity=".55"/>` +
      `<g class="smstud"><rect x="186" y="200" width="28" height="150" rx="10" fill="#B07D22" stroke="#5E3F0A" stroke-width="5"/><ellipse cx="200" cy="320" rx="54" ry="20" fill="#E3B54A" stroke="#5E3F0A" stroke-width="5"/>` +
      [0, 1, 2, 3, 4, 5].map(k => { const a = k * Math.PI / 3 - Math.PI / 2, x = 200 + Math.cos(a) * 70, y = 190 + Math.sin(a) * 70; return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="54" fill="url(#psmf)" stroke="#5E3F0A" stroke-width="6"/>`; }).join("") +
      `<circle cx="200" cy="190" r="62" fill="url(#psmf)" stroke="#5E3F0A" stroke-width="6"/><circle cx="200" cy="190" r="26" fill="#FFF0B8" stroke="#B07D22" stroke-width="5"/><path d="M150 120 Q170 100 196 100" stroke="#FFFFFF" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/></g>` +
      `<g class="smbox" opacity="0"><rect x="105" y="216" width="190" height="64" rx="12" fill="#1B120C" fill-opacity=".8" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="12 9"/><text x="200" y="260" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#FFFFFF">no mark</text></g>` +
      `<g class="smlens" opacity="0"><path d="M60 60 L110 112" stroke="#7A5514" stroke-width="22" stroke-linecap="round"/><path d="M60 60 L110 112" stroke="#C9A24B" stroke-width="15" stroke-linecap="round"/><circle cx="0" cy="0" r="72" fill="#FFFFFF" fill-opacity=".14" stroke="#C9A24B" stroke-width="14"/><path d="M-40 -26 Q-28 -50 0 -54" stroke="#FFFFFF" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/></g>` +
      `<g class="smtick" opacity="0"><circle cx="330" cy="70" r="52" fill="#3FA86A" stroke="#FFFFFF" stroke-width="6"/><path d="M306 70 L324 90 L356 52" stroke="#FFFFFF" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`,
    twincups: `<defs><radialGradient id="ptcg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".7"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
      `<ellipse class="tcglow" cx="200" cy="230" rx="195" ry="190" fill="url(#ptcg)" opacity=".5"/>` +
      `<g class="tc2" opacity="0"><g transform="scale(.5)">${webbCupMarkup("ptc2", "gold")}</g></g><g class="tc1"><g transform="scale(.5)">${webbCupMarkup("ptc1", "gold")}</g></g>` +
      `<g class="tctag" opacity="0"><rect x="268" y="18" width="120" height="78" rx="20" fill="#E5534B" stroke="#7A1E18" stroke-width="5"/><text x="328" y="74" text-anchor="middle" font-family="Inter" font-weight="900" font-size="52" fill="#FFFFFF">x2</text></g>`,
    beardmask: (() => { // hook and payoff prop (108.json): see the beardmask block in template.html. Mask on a plinth; the beard drops off on drop_cue and is glued back crooked with epoxy on glue_cue; fixed: true shows it whole, with a BEESWAX label on wax_cue
      return `<defs><radialGradient id="pbmh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<path d="M200 0 L80 400 L320 400Z" fill="#FFF6D0" opacity=".07"/>` +
        `<ellipse class="bmglow" cx="200" cy="200" rx="195" ry="195" fill="url(#pbmh)" opacity=".5"/>` +
        `<g><rect x="60" y="372" width="280" height="40" rx="6" fill="#2A2E3E" stroke="#5A6078" stroke-width="4"/><rect x="46" y="364" width="308" height="14" rx="4" fill="#454B62"/></g>` +
        `<g class="bmmask"><g transform="translate(200 368) scale(1.2)">${tbMaskNoBeard("pbm")}</g></g>` +
        `<g class="bmbeard"><g transform="translate(200 368) scale(1.2)">${tbBeard()}</g></g>` +
        `<g class="bmooze" opacity="0"><path d="M178 206 Q200 198 222 206 L220 218 Q212 232 207 218 Q200 230 193 218 Q186 228 182 216Z" fill="#F2D23C" stroke="#8A7A10" stroke-width="3"/></g>` +
        `<g class="bmsnap" opacity="0"><path d="M0 -56 L15 -17 L56 -20 L22 7 L37 49 L0 22 L-37 49 L-22 7 L-56 -20 L-15 -17Z" fill="#FFFFFF" stroke="#E5534B" stroke-width="6"/><text y="12" text-anchor="middle" font-family="Inter" font-weight="900" font-size="26" fill="#E5534B">SNAP</text></g>` +
        `<g class="bmtube" opacity="0"><g transform="rotate(-30)"><rect x="-30" y="-70" width="60" height="120" rx="10" fill="#DDE3EA" stroke="#3A4250" stroke-width="5"/><rect x="-30" y="-30" width="60" height="38" fill="#E5534B"/><path d="M-10 -70 L-6 -100 L6 -100 L10 -70Z" fill="#9AA3B0" stroke="#3A4250" stroke-width="4"/></g></g>` +
        `<g class="bmtag" opacity="0"><rect x="100" y="352" width="200" height="56" rx="28" fill="#F2D23C" stroke="#1B120C" stroke-width="5"/><text x="200" y="392" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1B120C">EPOXY</text></g>` +
        `<g class="bmwax" opacity="0"><rect x="84" y="352" width="232" height="56" rx="28" fill="#F7D774" stroke="#7A5210" stroke-width="5"/><text x="200" y="392" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#5A3A0A">BEESWAX</text></g>`;
    })(),
    silvermedal: (() => { // hook and payoff prop (107.json): see the silvermedal block in template.html
      const g = (id, a, b, d) => `<linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${a}"/><stop offset=".5" stop-color="${b}"/><stop offset="1" stop-color="${d}"/></linearGradient>`;
      const face = (f, edge, line) => `<circle cx="200" cy="250" r="118" fill="${edge}"/><circle cx="200" cy="250" r="110" fill="url(#${f})"/><circle cx="200" cy="250" r="84" fill="none" stroke="${line}" stroke-width="6" opacity=".85"/><path d="M168 278 Q200 200 232 278" stroke="${line}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M140 214 A80 80 0 0 1 212 172" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" opacity=".75"/>`;
      let lv = `<path d="M30 372 Q110 352 190 372" stroke="#6B4A22" stroke-width="6" fill="none" stroke-linecap="round"/>`;
      for (let k = 0; k < 6; k++) { const x = 46 + k * 26, sg = k % 2 ? 1 : -1; lv += `<ellipse cx="${x}" cy="${366 + sg * 12}" rx="17" ry="7" transform="rotate(${sg * 30} ${x} ${366 + sg * 12})" fill="#8FA65A" stroke="#55682F" stroke-width="2.5"/>`; }
      lv += [80, 130].map(x => `<circle cx="${x}" cy="384" r="6" fill="#3C3F2A"/>`).join("");
      return `<defs>${g("polmg", "#FFF0B8", "#F0C75A", "#B07D22")}${g("polms", "#FFFFFF", "#C9CFD8", "#7E8794")}<radialGradient id="polmh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient><clipPath id="polmc"><circle cx="200" cy="250" r="118"/></clipPath></defs>` +
        `<circle class="olmglow" cx="200" cy="250" r="190" fill="url(#polmh)" opacity=".5"/>` +
        `<g class="olmmedal"><path d="M160 150 L118 8 L178 8 L208 140Z" fill="#1F3A68" stroke="#0E1830" stroke-width="5"/><path d="M240 150 L282 8 L222 8 L192 140Z" fill="#2E4C86" stroke="#0E1830" stroke-width="5"/>` +
        face("polms", "#5D6572", "#8E97A4") + `<g class="olmgold">${face("polmg", "#8A5E12", "#B07D22")}</g>` +
        `<g clip-path="url(#polmc)"><rect class="olmshine" x="150" y="100" width="70" height="320" transform="translate(-220 0)" fill="#FFFFFF" opacity="0" style="transform-box:view-box"/></g></g>` +
        `<g class="olmtag" opacity="0"><rect x="250" y="34" width="136" height="60" rx="30" fill="#FFFFFF" stroke="#1B120C" stroke-width="4"/><text x="318" y="76" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">1896</text></g>` +
        `<g class="olmolive" opacity="0">${lv}</g>`;
    })(),
    troycase: (() => { // hook prop (105.json): a gold diadem of dangling chains in a glass case; it fades to a dotted outline on vanish_cue; a red ? pops in the empty case on q_cue
      const ch = (x, len) => `<path d="M${x} 150 L${x} ${150 + len}" stroke="#B07D22" stroke-width="3"/>` + Array.from({ length: Math.floor(len / 16) }, (_, k) => `<ellipse cx="${x}" cy="${160 + k * 16}" rx="5" ry="7" fill="url(#ptyg)" stroke="#8A5E12" stroke-width="1.5"/>`).join("");
      const xs = [120, 136, 152, 168, 184, 200, 216, 232, 248, 264, 280], lens = [130, 110, 60, 52, 48, 46, 48, 52, 60, 110, 130];
      const dia = `<path d="M112 148 Q200 132 288 148" stroke="url(#ptyg)" stroke-width="12" fill="none" stroke-linecap="round"/>` + xs.map((x, i) => ch(x, lens[i])).join("");
      const out = `<path d="M112 148 Q200 132 288 148" stroke="#FFE7A0" stroke-width="4" fill="none" stroke-dasharray="6 8"/>` + xs.map((x, i) => `<path d="M${x} 150 L${x} ${150 + lens[i]}" stroke="#FFE7A0" stroke-width="3" stroke-dasharray="5 8"/>`).join("");
      return `<defs><linearGradient id="ptyg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="ptyh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<rect x="70" y="330" width="260" height="60" rx="8" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/>` +
        `<ellipse class="tyglow" cx="200" cy="200" rx="150" ry="140" fill="url(#ptyh)" opacity=".6"/>` +
        `<g class="tyout" opacity="0">${out}</g><g class="tydia">${dia}</g>` +
        `<rect x="80" y="70" width="240" height="262" rx="6" fill="#CFE4FF" fill-opacity=".10" stroke="#DDEBFF" stroke-width="5"/><path d="M100 90 L150 90 L100 160Z" fill="#FFFFFF" opacity=".22"/>` +
        `<g class="tyq" opacity="0"><circle cx="200" cy="230" r="58" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="258" text-anchor="middle" font-family="Inter" font-weight="900" font-size="80" fill="#FFFFFF">?</text></g>`;
    })(),
    jewelcrown: (() => { // hook prop (114.json): see the jewelcrown block in template.html. St Edward's Crown (edCrownSvg) glows on a red cushion; on grab_cue a dark-sleeved gloved hand swoops down, grabs it and lifts it away; on seal_cue a red wax royal seal thumps down
      return `<defs>${edGrads("pjc")}<radialGradient id="pjch" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient><linearGradient id="pjcv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C0384A"/><stop offset="1" stop-color="#6E1424"/></linearGradient></defs>` +
        `<ellipse class="jcglow" cx="200" cy="210" rx="190" ry="170" fill="url(#pjch)" opacity=".6"/>` +
        `<rect x="40" y="300" width="320" height="60" rx="26" fill="url(#pjcv)" stroke="#3A0A14" stroke-width="5"/><circle cx="48" cy="330" r="12" fill="#F0C75A" stroke="#7A5210" stroke-width="3"/><circle cx="352" cy="330" r="12" fill="#F0C75A" stroke="#7A5210" stroke-width="3"/>` +
        `<g class="jccrown"><g transform="translate(200 306) scale(.6)">${edCrownSvg("pjc")}</g></g>` +
        `<g class="jchand" opacity="0"><path d="M200 -400 L200 60" stroke="#1B1B24" stroke-width="56" stroke-linecap="round"/><rect x="170" y="40" width="60" height="22" rx="8" fill="#F3EBDC" stroke="#9A8F7A" stroke-width="3"/><path d="M160 66 Q150 110 166 122 M184 70 Q178 120 192 130 M208 70 Q210 122 222 128 M234 66 Q246 108 236 120" stroke="#2A2A34" stroke-width="22" fill="none" stroke-linecap="round"/><ellipse cx="200" cy="80" rx="46" ry="30" fill="#2A2A34"/></g>` +
        `<g class="jcseal" opacity="0"><circle cx="300" cy="320" r="70" fill="#B3262E" stroke="#6E0A14" stroke-width="7"/><circle cx="300" cy="320" r="52" fill="none" stroke="#E5534B" stroke-width="5"/><path d="M262 326 L262 296 L280 312 L300 286 L320 312 L338 296 L338 326Z" fill="#F7C9C9" stroke="#6E0A14" stroke-width="3"/><text x="300" y="362" text-anchor="middle" font-family="Georgia, serif" font-weight="700" font-size="30" fill="#F7C9C9">CR</text></g>` +
        `<g class="jcq" opacity="0"><circle cx="200" cy="150" r="80" fill="#E5534B" stroke="#FFFFFF" stroke-width="9"/><text x="200" y="190" text-anchor="middle" font-family="Inter" font-weight="900" font-size="118" fill="#FFFFFF">?</text></g>`;
    })(),
    rubyflask: (() => { // hook and payoff prop (113.json): see the rubyflask block in template.html. A round-bottom flask of glowing ruby red liquid; Au badge on gold_cue; cork with a red wax seal and an 1856 tag on seal_cue; split: true shows a zoom lens of tiny gold specks and a TINY GOLD tag on split_cue
      const F = "M-30 -200 L-30 -100 A130 130 0 1 0 30 -100 L30 -200Z";
      return `<defs><radialGradient id="prfr" cx=".45" cy=".35" r=".75"><stop offset="0" stop-color="#F2546E"/><stop offset=".55" stop-color="#B8183A"/><stop offset="1" stop-color="#6E0A20"/></radialGradient><radialGradient id="prfh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FF4A6A" stop-opacity=".75"/><stop offset="1" stop-color="#FF4A6A" stop-opacity="0"/></radialGradient><clipPath id="prfc"><circle cx="0" cy="27" r="121"/></clipPath><clipPath id="prfl"><circle cx="310" cy="110" r="80"/></clipPath></defs>` +
        `<ellipse class="rfglow" cx="200" cy="270" rx="190" ry="180" fill="url(#prfh)" opacity=".6"/>` +
        `<g class="rfflask"><g transform="translate(200 240) scale(.85)"><path d="${F}" fill="#DDEBFF" fill-opacity=".14"/><g clip-path="url(#prfc)"><rect x="-140" y="-40" width="280" height="220" fill="url(#prfr)"/><ellipse cx="0" cy="-40" rx="116" ry="12" fill="#FFFFFF" opacity=".22"/></g><path d="${F}" fill="none" stroke="#E8F2FF" stroke-width="8" stroke-linejoin="round"/><path d="M-84 -10 Q-108 40 -74 100" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" opacity=".45"/><rect x="-42" y="-212" width="84" height="20" rx="8" fill="#E8F2FF"/>` +
        `<g class="rfcork" opacity="0"><path d="M-34 -250 L34 -250 L28 -196 L-28 -196Z" fill="#B98A5A" stroke="#6E4A28" stroke-width="5"/><path d="M-40 -232 Q-44 -262 0 -266 Q44 -262 40 -232 Q30 -214 0 -218 Q-30 -214 -40 -232Z" fill="#8E1B24" stroke="#4E0A10" stroke-width="5"/></g></g></g>` +
        `<g class="rfau" opacity="0"><circle cx="70" cy="110" r="54" fill="#F0C75A" stroke="#7A5210" stroke-width="6"/><text x="70" y="128" text-anchor="middle" font-family="Inter" font-weight="900" font-size="50" fill="#3A2606">Au</text></g>` +
        `<g class="rftag" opacity="0"><rect x="250" y="76" width="160" height="70" rx="35" fill="#FFFFFF" stroke="#8E1B24" stroke-width="6"/><text x="330" y="125" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#8E1B24">1856</text></g>` +
        `<g class="rflens" opacity="0"><path d="M262 160 L230 205" stroke="#E8F2FF" stroke-width="5" stroke-dasharray="8 7"/><g clip-path="url(#prfl)"><rect x="220" y="20" width="180" height="180" fill="#9A1230"/><circle class="sp" cx="270" cy="80" r="7" fill="#F0C75A" stroke="#FFF0B8" stroke-width="2"/><circle class="sp" cx="300" cy="60" r="5" fill="#F0C75A" stroke="#FFF0B8" stroke-width="2"/><circle class="sp" cx="340" cy="75" r="8" fill="#F0C75A" stroke="#FFF0B8" stroke-width="2"/><circle class="sp" cx="355" cy="115" r="5" fill="#F0C75A" stroke="#FFF0B8" stroke-width="2"/><circle class="sp" cx="325" cy="130" r="7" fill="#F0C75A" stroke="#FFF0B8" stroke-width="2"/><circle class="sp" cx="285" cy="120" r="6" fill="#F0C75A" stroke="#FFF0B8" stroke-width="2"/><circle class="sp" cx="260" cy="135" r="5" fill="#F0C75A" stroke="#FFF0B8" stroke-width="2"/><circle class="sp" cx="310" cy="160" r="6" fill="#F0C75A" stroke="#FFF0B8" stroke-width="2"/><circle class="sp" cx="345" cy="155" r="5" fill="#F0C75A" stroke="#FFF0B8" stroke-width="2"/><circle class="sp" cx="295" cy="100" r="4" fill="#F0C75A" stroke="#FFF0B8" stroke-width="2"/></g><circle cx="310" cy="110" r="80" fill="none" stroke="#FFFFFF" stroke-width="9"/></g>` +
        `<g class="rftiny" opacity="0"><rect x="70" y="326" width="260" height="68" rx="34" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="372" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#8E1B24">TINY GOLD</text></g>`;
    })(),
    tajtip: (() => { // hook and payoff prop (110.json): see the tajtip block in template.html. A white onion dome with a big gold finial; GOLD tag on gold_cue; on copy_cue the finial flashes and turns to a gilded copy with a red COPY stamp; cut: true starts as the copy and on cut_cue its right half opens to show bronze under a thin gold skin, with a THIN GOLD SKIN tag
      return `<defs>${fnDefs("ptj")}<radialGradient id="ptjh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="tjglow" cx="200" cy="140" rx="170" ry="170" fill="url(#ptjh)" opacity=".6"/>` +
        `<g transform="translate(200 392) scale(.44)">${fnDome("ptj")}</g>` +
        `<g class="tjfin"><g transform="translate(200 244) scale(1.02)"><g class="tjgold">${fnFinial("ptj", "gold")}</g><g class="tjcopy" opacity="0">${fnFinial("ptj", "copy")}</g><g class="tjcut" opacity="0">${fnFinial("ptjx", "cut")}</g></g></g>` +
        `<defs>${fnDefs("ptjx")}</defs>` +
        `<ellipse class="tjflash" cx="200" cy="130" rx="110" ry="140" fill="#FFFFFF" opacity="0"/>` +
        `<g class="tjtag" opacity="0"><rect x="-6" y="62" width="160" height="74" rx="37" fill="#F0C75A" stroke="#7A5210" stroke-width="6"/><text x="74" y="113" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#3A2606">GOLD</text></g>` +
        `<g class="tjstamp" opacity="0"><g transform="translate(316 92) rotate(12)"><rect x="-90" y="-40" width="180" height="80" rx="12" fill="#FFFFFF" fill-opacity=".85" stroke="#E5534B" stroke-width="9"/><text y="19" text-anchor="middle" font-family="Inter" font-weight="900" font-size="54" fill="#E5534B">COPY</text></g></g>` +
        `<g class="tjskin" opacity="0"><rect x="10" y="262" width="380" height="68" rx="34" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="308" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#1B120C">THIN GOLD SKIN</text></g>`;
    })(),
    goldhare: (() => { // hook prop (119.json): see the hare block in template.html. The golden hare (ghHare) glows on a grassy mound at night; on bury_cue it sinks into the mound; on name_cue a KEN THOMAS name tag pops and a red FALSE NAME stamp slams across it
      return `<defs>${ghHareGrads("pgh")}<radialGradient id="pghh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient><clipPath id="pghclip"><path d="M-100 -400 L500 -400 L500 318 Q200 290 -100 318Z"/></clipPath></defs>` +
        `<ellipse class="ghglow" cx="200" cy="200" rx="190" ry="180" fill="url(#pghh)" opacity=".6"/>` +
        `<g clip-path="url(#pghclip)"><g class="ghobj"><g transform="translate(190 322) scale(.72)">${ghHare("pgh", "gold")}</g></g></g>` +
        `<path d="M20 330 Q200 290 380 330 Q400 370 380 392 L20 392 Q0 370 20 330Z" fill="#6A4A2E" stroke="#3A2414" stroke-width="6"/><path d="M28 328 Q200 286 372 328" stroke="#4E8A3A" stroke-width="16" fill="none" stroke-linecap="round"/>` + Array.from({ length: 10 }, (_, k) => `<circle cx="${50 + (k * 61) % 300}" cy="${348 + (k * 37) % 36}" r="${4 + k % 3 * 2}" fill="#8A6440"/>`).join("") +
        `<g class="ghdirt" opacity="0"><path d="M110 318 Q200 266 290 318Z" fill="#7A5634" stroke="#3A2414" stroke-width="5"/></g>` +
        `<g class="ghname" opacity="0"><rect x="60" y="20" width="280" height="96" rx="20" fill="#FFFFFF" stroke="#1B120C" stroke-width="6"/><text x="200" y="52" text-anchor="middle" font-family="Inter" font-weight="700" font-size="24" fill="#8A5E12">THE FINDER</text><text x="200" y="96" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#1B120C">Ken Thomas</text></g>` +
        `<g class="ghfalse" opacity="0"><g transform="translate(200 68) rotate(-10)"><rect x="-150" y="-38" width="300" height="76" rx="12" fill="#FFFFFF" fill-opacity=".85" stroke="#E5534B" stroke-width="9"/><text y="17" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#E5534B">FALSE NAME</text></g></g>`;
    })(),
    holtspec: (() => { // hook prop (125.json): see the holter block in template.html. The Holtermann specimen (hoSpec) glows; BIGGEST EVER tag on big_cue; breaks into four falling bands on gone_cue leaving a dashed outline; gone: true starts as the outline with a red ? on q_cue; replica: true puts it on a museum plinth with a PAINTED COPY tag on rep_cue
      const n = "phs", cuts = [[30, 128], [128, 206], [206, 284], [284, 372]];
      const spec = `<g transform="translate(200 360) scale(.7)">${hoSpec(n)}</g>`;
      return `${hoDefs(n).replace('<clipPath id="hobox' + n + '"><rect x="0" y="0" width="936" height="700" rx="36"/></clipPath>', cuts.map((c, k) => `<clipPath id="phsb${k}"><rect x="-100" y="${c[0]}" width="600" height="${c[1] - c[0]}"/></clipPath>`).join(""))}` +
        `<ellipse class="hsglow" cx="200" cy="210" rx="170" ry="190" fill="url(#hoglow${n})" opacity=".6"/>` +
        `<g class="hsground"><path d="M10 360 Q200 340 390 360 L390 400 L10 400Z" fill="#8A6440" stroke="#4A2E16" stroke-width="5"/></g>` +
        `<g class="hsplinth" style="display:none"><rect x="70" y="358" width="260" height="42" rx="6" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/></g>` +
        `<path class="hsout" opacity="0" d="M135.6 360 L125.8 277.4 L138.4 197.6 L130 129 L156.6 67.4 L191.6 52 L229.4 70.2 L260.2 120.6 L271.4 204.6 L263 283 L270 360Z" fill="none" stroke="#FFF0B8" stroke-width="6" stroke-dasharray="14 10"/>` +
        cuts.map((c, k) => `<g clip-path="url(#phsb${k})"><g class="hsb">${spec}</g></g>`).join("") +
        `<g class="hsq" opacity="0"><text x="200" y="270" text-anchor="middle" font-family="Inter" font-weight="900" font-size="170" fill="#E5534B" stroke="#FFFFFF" stroke-width="7" paint-order="stroke">?</text></g>` +
        `<g class="hstag" opacity="0"><rect x="125" y="6" width="260" height="68" rx="34" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="255" y="53" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">BIGGEST EVER</text></g>` +
        `<g class="hsrep" opacity="0"><rect x="130" y="6" width="260" height="68" rx="34" fill="#FFFFFF" stroke="#1F3A68" stroke-width="5"/><text x="260" y="53" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1F3A68">PAINTED COPY</text></g>`;
    })(),
    radartrain: (() => { // hook prop (124.json): see the riese block in template.html. A ground-radar monitor: a railway on the surface (km 65 sign), green soil layers, a sweeping scan line and a glowing train outline buried below (shown from frame 1); on train_cue the outline flares; a gold 99% tag pops on pct_cue; a red ? pops on q_cue (question scene)
      const W = (x) => `<rect x="${x}" y="-46" width="74" height="46" rx="4" fill="#0E3A26" stroke="#9BFF9B" stroke-width="4"/><path d="M${x + 12} -46 L${x + 20} -58 L${x + 54} -58 L${x + 62} -46Z" fill="#F0C75A" stroke="#B07D22" stroke-width="2" class="rtbar"/><circle cx="${x + 16}" cy="6" r="7" fill="none" stroke="#9BFF9B" stroke-width="3"/><circle cx="${x + 58}" cy="6" r="7" fill="none" stroke="#9BFF9B" stroke-width="3"/>`;
      return `<defs><radialGradient id="prth" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7CFF9A" stop-opacity=".55"/><stop offset="1" stop-color="#7CFF9A" stop-opacity="0"/></radialGradient><clipPath id="prtclip"><rect x="40" y="62" width="320" height="250" rx="16"/></clipPath></defs>` +
        `<rect x="150" y="330" width="100" height="34" fill="#2A3242" stroke="#0E1218" stroke-width="5"/><rect x="100" y="360" width="200" height="22" rx="10" fill="#2A3242" stroke="#0E1218" stroke-width="5"/>` +
        `<rect x="22" y="44" width="356" height="286" rx="28" fill="#1E2634" stroke="#0E1218" stroke-width="7"/>` +
        `<g clip-path="url(#prtclip)"><rect x="40" y="62" width="320" height="250" fill="#06140E"/><rect x="40" y="122" width="320" height="190" fill="#0B2418"/>` +
        [150, 190, 232, 276].map((y, k) => `<path d="M40 ${y} Q120 ${y - 8 + k * 3} 200 ${y + 4} T360 ${y - 2}" stroke="#2F7A4A" stroke-width="3" fill="none" opacity=".7" stroke-dasharray="${6 + k * 3} 8"/>`).join("") +
        `<path d="M40 122 L360 122" stroke="#9BFF9B" stroke-width="4"/>` + Array.from({ length: 11 }, (_, k) => `<rect x="${46 + k * 30}" y="112" width="8" height="10" fill="#9BFF9B" opacity=".8"/>`).join("") + `<path d="M40 110 L360 110" stroke="#9BFF9B" stroke-width="3"/>` +
        `<text x="56" y="92" font-family="Inter" font-weight="900" font-size="22" fill="#9BFF9B" opacity=".85">km 65</text><text x="344" y="92" text-anchor="end" font-family="Inter" font-weight="900" font-size="22" fill="#9BFF9B" opacity=".85">RADAR</text>` +
        `<ellipse class="rtglow" cx="200" cy="232" rx="170" ry="70" fill="url(#prth)" opacity=".6"/>` +
        `<g class="rttrain"><g transform="translate(48 250)">${W(0)}${W(80)}${W(160)}<rect x="240" y="-58" width="54" height="58" rx="4" fill="#0E3A26" stroke="#9BFF9B" stroke-width="4"/><rect x="290" y="-38" width="16" height="38" rx="5" fill="#0E3A26" stroke="#9BFF9B" stroke-width="4"/><rect x="270" y="-72" width="14" height="16" fill="#0E3A26" stroke="#9BFF9B" stroke-width="3"/><circle cx="256" cy="6" r="8" fill="none" stroke="#9BFF9B" stroke-width="3"/><circle cx="286" cy="6" r="8" fill="none" stroke="#9BFF9B" stroke-width="3"/></g></g>` +
        `<rect class="rtscan" x="-6" y="62" width="10" height="250" fill="#9BFF9B" opacity=".55"/></g>` +
        `<rect x="40" y="62" width="320" height="250" rx="16" fill="none" stroke="#3A4456" stroke-width="4"/>` +
        `<g class="rtq" opacity="0"><text x="200" y="240" text-anchor="middle" font-family="Inter" font-weight="900" font-size="170" fill="#E5534B" stroke="#FFFFFF" stroke-width="7" paint-order="stroke">?</text></g>` +
        `<g class="rtpct" opacity="0"><rect x="236" y="0" width="160" height="78" rx="39" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="316" y="54" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#1B120C">99%</text></g>`;
    })(),
    goldowl: (() => { // hook prop (117.json): see the owl block in template.html. The gold owl glows on a grassy mound; on hide_cue it sinks into the mound and a red ? pops; on years_cue a 31 YEARS tag pops and a spade digs beside the mound
      return `<defs>${goOwlGrads("pgo")}<radialGradient id="pgoh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient><clipPath id="pgoclip"><path d="M-100 -400 L500 -400 L500 318 Q200 290 -100 318Z"/></clipPath></defs>` +
        `<ellipse class="goglow" cx="200" cy="200" rx="190" ry="180" fill="url(#pgoh)" opacity=".6"/>` +
        `<g clip-path="url(#pgoclip)"><g class="goobj"><g transform="translate(200 322) scale(.9)">${goOwl("pgo", "gold")}</g></g></g>` +
        `<path d="M20 330 Q200 290 380 330 Q400 370 380 392 L20 392 Q0 370 20 330Z" fill="#6A4A2E" stroke="#3A2414" stroke-width="6"/><path d="M28 328 Q200 286 372 328" stroke="#4E8A3A" stroke-width="16" fill="none" stroke-linecap="round"/>` + Array.from({ length: 10 }, (_, k) => `<circle cx="${50 + (k * 61) % 300}" cy="${348 + (k * 37) % 36}" r="${4 + k % 3 * 2}" fill="#8A6440"/>`).join("") +
        `<g class="godirt" opacity="0"><path d="M120 316 Q200 270 280 316Z" fill="#7A5634" stroke="#3A2414" stroke-width="5"/></g>` +
        `<g class="gospade" opacity="0"><g transform="rotate(24)"><rect x="-7" y="-150" width="14" height="150" rx="5" fill="#9A6A3A" stroke="#4A2A10" stroke-width="3"/><rect x="-24" y="-166" width="48" height="18" rx="8" fill="#9A6A3A" stroke="#4A2A10" stroke-width="3"/><path d="M-32 0 L32 0 L26 60 Q0 82 -26 60Z" fill="#AEB6C2" stroke="#4A5260" stroke-width="4"/></g></g>` +
        `<g class="goq" opacity="0"><text x="200" y="250" text-anchor="middle" font-family="Inter" font-weight="900" font-size="170" fill="#E5534B" stroke="#FFFFFF" stroke-width="7" paint-order="stroke">?</text></g>` +
        `<g class="gotag" opacity="0"><rect x="120" y="14" width="250" height="72" rx="36" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="245" y="63" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#1B120C">31 YEARS</text></g>`;
    })(),
    saliera: (() => { // hook prop (116.json): see the saliera block in template.html. The Cellini Salt Cellar (slSaliera) glows on a navy museum plinth; on grab_cue a dark gloved hand swoops down and lifts it; a $60 MILLION tag pops on value_cue; on bury_cue the hand pushes it down into a mound of earth that rises in front, with a spade, and leaves only the trident tip showing
      return `<defs>${slGrads("psl")}<radialGradient id="pslh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93A" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="slglow" cx="200" cy="200" rx="195" ry="170" fill="url(#pslh)" opacity=".6"/>` +
        `<g class="slplinth"><rect x="54" y="304" width="292" height="96" rx="8" fill="#1F3A68" stroke="#F0C75A" stroke-width="5"/><rect x="40" y="292" width="320" height="18" rx="6" fill="#F0C75A" stroke="#7A5210" stroke-width="3"/></g>` +
        `<g class="slobj"><g transform="translate(200 296) scale(.95)">${slSaliera("psl")}</g></g>` +
        `<g class="sldirt" opacity="0"><path d="M-20 410 Q30 262 200 252 Q370 262 420 410Z" fill="#6A4A2E" stroke="#3A2414" stroke-width="6"/>` + Array.from({ length: 14 }, (_, k) => `<circle cx="${40 + (k * 61) % 320}" cy="${300 + (k * 37) % 90}" r="${4 + k % 3 * 2}" fill="#8A6440"/>`).join("") +
        `<g transform="translate(330 250) rotate(28)"><rect x="-7" y="-150" width="14" height="150" rx="5" fill="#9A6A3A" stroke="#4A2A10" stroke-width="3"/><rect x="-24" y="-166" width="48" height="18" rx="8" fill="#9A6A3A" stroke="#4A2A10" stroke-width="3"/><path d="M-32 0 L32 0 L26 60 Q0 82 -26 60Z" fill="#AEB6C2" stroke="#4A5260" stroke-width="4"/></g></g>` +
        `<g class="slhand" opacity="0"><path d="M200 -420 L200 60" stroke="#1B1B24" stroke-width="56" stroke-linecap="round"/><rect x="170" y="40" width="60" height="22" rx="8" fill="#3A3A48" stroke="#14141C" stroke-width="3"/><path d="M160 66 Q150 110 166 122 M184 70 Q178 120 192 130 M208 70 Q210 122 222 128 M234 66 Q246 108 236 120" stroke="#2A2A34" stroke-width="22" fill="none" stroke-linecap="round"/><ellipse cx="200" cy="80" rx="46" ry="30" fill="#2A2A34"/></g>` +
        `<g class="sltag" opacity="0"><rect x="150" y="14" width="250" height="68" rx="34" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="275" y="61" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C">$60 MILLION</text></g>`;
    })(),
    czvault: (() => { // hook prop (126.json): see the czgold block in template.html. A pyramid of gold bars glows on a London vault shelf with a luggage tag CZECHOSLOVAKIA; LONDON pill on london_cue; on ger_cue the tag flips to a red GERMANY and a red arrow shoots out; flipped: true starts flipped, red ? on q_cue; book: true shows an open ledger (No. 2 to No. 17) instead of the bars, with a KEPT UNPUBLISHED UNTIL 2013 tag on pub_cue
      const n = "pcz", bar = (x, y) => `<g transform="translate(${x} ${y})">${czBar(n, 92)}</g>`;
      return `${czDefs(n).replace(/<clipPath[\s\S]*?<\/clipPath>/, "")}` +
        `<g class="czvbars"><ellipse class="czvglow" cx="200" cy="250" rx="185" ry="150" fill="url(#czglow${n})" opacity=".6"/>` +
        `<rect x="20" y="346" width="360" height="22" rx="6" fill="#5A606A" stroke="#1A1C22" stroke-width="5"/><rect x="40" y="366" width="18" height="34" fill="#3A3F48"/><rect x="342" y="366" width="18" height="34" fill="#3A3F48"/>` +
        bar(110, 322) + bar(200, 322) + bar(290, 322) + bar(155, 288) + bar(245, 288) + bar(200, 254) +
        `<path d="M200 236 L200 150" stroke="#1B120C" stroke-width="4"/>` +
        `<g class="czvtag"><g transform="translate(200 116)"><rect x="-180" y="-36" width="360" height="72" rx="14" fill="#FFFFFF" stroke="#1B120C" stroke-width="6"/><circle cx="-160" cy="0" r="7" fill="none" stroke="#1B120C" stroke-width="4"/><text class="czvt1" x="8" y="11" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#1F3A68">CZECHOSLOVAKIA</text><text class="czvt2" x="8" y="14" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#E5534B" opacity="0">GERMANY</text></g></g>` +
        `<g class="czvarrow" opacity="0"><path d="M300 210 L380 210" stroke="#E5534B" stroke-width="14" stroke-linecap="round"/><path d="M360 186 L392 210 L360 234" stroke="#E5534B" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>` +
        `<g class="czvbook" style="display:none"><ellipse cx="200" cy="250" rx="190" ry="140" fill="url(#czglow${n})" opacity=".35"/><path d="M10 170 Q105 156 200 170 Q295 156 390 170 L390 380 Q295 366 200 380 Q105 366 10 380Z" fill="url(#czpaper${n})" stroke="#1B120C" stroke-width="6"/><path d="M200 170 L200 380" stroke="#B8A888" stroke-width="4"/>` +
        [210, 240, 270, 300, 330].map(y => `<path d="M30 ${y} L370 ${y}" stroke="#9CC0E0" stroke-width="2"/>`).join("") +
        `<text x="105" y="232" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#1B120C">No. 2</text><path d="M50 222 L160 222" stroke="#E5534B" stroke-width="6" stroke-linecap="round"/><text x="295" y="292" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#1B120C">No. 17</text><g transform="translate(295 330)">${czBar(n, 70)}</g><path d="M150 250 Q220 250 250 280" stroke="#1B120C" stroke-width="5" fill="none" stroke-dasharray="10 8"/></g>` +
        `<g class="czvpub" opacity="0"><rect x="20" y="40" width="360" height="96" rx="20" fill="#FFFFFF" stroke="#1F3A68" stroke-width="6"/><text x="200" y="78" text-anchor="middle" font-family="Inter" font-weight="700" font-size="24" fill="#8A5E12">KEPT UNPUBLISHED UNTIL</text><text x="200" y="122" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#1F3A68">2013</text></g>` +
        `<g class="czvq" opacity="0"><text x="70" y="310" text-anchor="middle" font-family="Inter" font-weight="900" font-size="150" fill="#E5534B" stroke="#FFFFFF" stroke-width="7" paint-order="stroke">?</text></g>` +
        `<g class="czvlon" opacity="0"><rect x="10" y="4" width="190" height="64" rx="32" fill="#1F3A68" stroke="#F0C75A" stroke-width="4"/><text x="105" y="48" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFFFFF">LONDON</text></g>`;
    })(),
    goldcup: (() => { // hook prop (131.json): see the rillaton block in template.html. The Rillaton gold cup (ridged, ribbon handle) glows on dark wood; three collar studs drop into its mouth on studs_cue; BRONZE AGE tag on age_cue; case: true puts it on a plinth in a glass case with a RILLATON CUP plaque and a tick on case_cue
      const n = "pgc";
      return `${rlDefs(n).replace(/__N__/g, n).replace(/<clipPath id="rlbox[\s\S]*?<\/clipPath>/, "")}` +
        `<ellipse class="gcglow" cx="200" cy="220" rx="185" ry="160" fill="url(#rlglow${n})" opacity=".6"/>` +
        `<g class="gccase" style="display:none"><rect x="70" y="330" width="260" height="56" rx="8" fill="#3A3448" stroke="#1A1424" stroke-width="5"/><rect x="50" y="322" width="300" height="16" rx="6" fill="#5A5468" stroke="#1A1424" stroke-width="5"/><rect x="96" y="344" width="208" height="34" rx="8" fill="#F0C75A" stroke="#7A5210" stroke-width="4"/><text x="200" y="369" text-anchor="middle" font-family="Inter" font-weight="900" font-size="22" fill="#1B120C">RILLATON CUP</text></g>` +
        `<g class="gccup"><g transform="translate(200 320)">${rlCup(n, 1.18)}</g></g>` +
        [0, 1, 2].map(k => `<g class="gcs${k}" opacity="0">${rlStud(14)}</g>`).join("") +
        `<g class="gccase" style="display:none"><rect x="50" y="60" width="300" height="264" rx="10" fill="#DDEBF2" fill-opacity=".12" stroke="#DDEBF2" stroke-width="5" stroke-opacity=".85"/><path d="M76 86 L124 86 M76 102 L100 102" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".7"/></g>` +
        `<g class="gctag" opacity="0"><rect x="160" y="6" width="220" height="60" rx="30" fill="#F0C75A" stroke="#7A5210" stroke-width="5"/><text x="270" y="47" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#1B120C">BRONZE AGE</text></g>` +
        `<g class="gctick" opacity="0"><circle cx="340" cy="70" r="40" fill="#2FA36B" stroke="#FFFFFF" stroke-width="6"/><path d="M322 70 L336 86 L360 56" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`;
    })(),
    goldboat: (() => { // hook prop (128.json): see the broighter block in template.html. The Broighter gold boat glows on a plinth in a glass museum case; on paid_cue a BOUGHT, LONDON tag swings in; on court_cue a gavel slams and a red TAKEN stamp lands; red ? on q_cue; dublin: true shows a DUBLIN plaque that pops with a tick on dublin_cue
      const n = "pgb";
      return `${brDefs(n).replace(/<clipPath[\s\S]*?<\/clipPath>/, "")}` +
        `<ellipse class="gbglow" cx="200" cy="230" rx="185" ry="140" fill="url(#brglow${n})" opacity=".6"/>` +
        `<rect x="60" y="300" width="280" height="80" rx="8" fill="#3A3448" stroke="#1A1424" stroke-width="5"/><rect x="40" y="290" width="320" height="18" rx="6" fill="#5A5468" stroke="#1A1424" stroke-width="5"/>` +
        `<g class="gbboat"><g transform="translate(200 240)">${brBoat(n, 280)}</g></g>` +
        `<rect x="40" y="96" width="320" height="196" rx="10" fill="#DDEBF2" fill-opacity=".12" stroke="#DDEBF2" stroke-width="5" stroke-opacity=".8"/><path d="M70 120 L120 120 M70 136 L96 136" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".7"/>` +
        `<g class="gbtag" opacity="0"><path d="M200 96 L200 60" stroke="#1B120C" stroke-width="4"/><rect x="40" y="8" width="320" height="58" rx="14" fill="#FFFFFF" stroke="#1B120C" stroke-width="5"/><text x="200" y="47" text-anchor="middle" font-family="Inter" font-weight="900" font-size="27" fill="#1F3A68">BOUGHT, LONDON</text></g>` +
        `<g class="gbgavel" opacity="0"><g transform="translate(330 150) rotate(-30)"><rect x="-50" y="-20" width="100" height="40" rx="10" fill="#7A4A26" stroke="#2A1608" stroke-width="5"/><rect x="-7" y="18" width="14" height="110" rx="6" fill="#8A5A30" stroke="#2A1608" stroke-width="4"/></g></g>` +
        `<g class="gbstamp" opacity="0"><g transform="translate(200 200) rotate(-10)"><rect x="-130" y="-44" width="260" height="88" rx="14" fill="#FFFFFF" fill-opacity=".92" stroke="#E5534B" stroke-width="9"/><text y="20" text-anchor="middle" font-family="Inter" font-weight="900" font-size="58" fill="#E5534B">TAKEN</text></g></g>` +
        `<g class="gbdub" style="display:none"><rect x="70" y="326" width="260" height="46" rx="10" fill="#F0C75A" stroke="#7A5210" stroke-width="4"/><text x="200" y="358" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#1B120C">DUBLIN</text></g>` +
        `<g class="gbtick" opacity="0"><circle cx="340" cy="70" r="40" fill="#2FA36B" stroke="#FFFFFF" stroke-width="6"/><path d="M322 70 L336 86 L360 56" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>` +
        `<g class="gbq" opacity="0"><text x="70" y="300" text-anchor="middle" font-family="Inter" font-weight="900" font-size="150" fill="#E5534B" stroke="#FFFFFF" stroke-width="7" paint-order="stroke">?</text></g>`;
    })(),
    everyposter: (() => { // hook prop (190.json): see the every block in template.html. A WANTED poster (faceless hat silhouette, REWARD) in front of a slowly turning globe from frame 1; on hunt_cue four small copies fly out; on caught_cue a red NEVER CAUGHT stamp thumps down
      const ok = typeof evPoster === "function";
      return `<defs><radialGradient id="evpg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="evpc"><circle cx="200" cy="190" r="170"/></clipPath></defs>` +
        `<ellipse class="evpglow" cx="200" cy="200" rx="200" ry="200" fill="url(#evpg)" opacity=".45"/>` +
        `<circle cx="200" cy="190" r="170" fill="#1E4A72" stroke="#F0C75A" stroke-width="6"/><g clip-path="url(#evpc)"><g class="evpglobe"><g transform="translate(-80 -40) scale(.6)">${ok ? evMap("#3E7A52") : ""}</g><g transform="translate(200 -40) scale(.6)">${ok ? evMap("#3E7A52") : ""}</g></g></g>` +
        [0, 1, 2, 3].map(() => `<g class="evpmini" opacity="0">${ok ? evPoster("", 1) : ""}</g>`).join("") +
        `<g class="evpmain" transform="translate(200 220)">${ok ? evPoster("REWARD", .66) : ""}</g>` +
        `<rect class="evpflash" x="0" y="0" width="400" height="400" fill="#FFFFFF" opacity="0"/>` +
        `<g class="evpstamp" opacity="0"><rect x="-175" y="-46" width="350" height="92" rx="14" fill="#FBF7EE" opacity=".92"/><rect x="-167" y="-38" width="334" height="76" rx="10" fill="none" stroke="#D63A32" stroke-width="8"/><text y="18" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#D63A32">NEVER CAUGHT</text></g>`;
    })(),
    spitfire: (() => { // hook prop (159.json): see the drake block in template.html. A big generic galleon on a dusk sea from frame 1, CACAFUEGO painted on its side; on prize_cue a gold glow swells behind it; on fire_cue a cannon puff and flash burst from its bow and a red SPITS FIRE! tag pops
      const ok = typeof dkShip === "function";
      return `<defs>${ok ? dkGrad("dkpg") : ""}<radialGradient id="dkph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="dkglow" cx="200" cy="200" rx="200" ry="150" fill="url(#dkph)" opacity=".3"/>` +
        `<g class="dkship"><g transform="translate(180 312) scale(.8)">${ok ? dkShip({}) + '<g transform="translate(-10 -2)">' + dkPlate("CACAFUEGO", 230) + '</g>' : ""}</g></g>` +
        `<rect x="0" y="316" width="400" height="84" fill="#1A2A4A" opacity=".55"/><g class="dkwav">${ok ? dkWaves(400, 330) + dkWaves(400, 362, "#8FB8D8") : ""}</g>` +
        `<g class="dkpuff" opacity="0"><circle cx="322" cy="292" r="20" fill="#FFB040"/><circle cx="338" cy="288" r="24" fill="#E8EEF4"/><circle cx="362" cy="278" r="28" fill="#D8E0E8"/><circle cx="386" cy="290" r="22" fill="#C8D0DA"/><circle cx="354" cy="304" r="18" fill="#E8EEF4"/></g>` +
        `<g class="dktag" opacity="0"><rect x="60" y="340" width="280" height="56" rx="14" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="380" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#FFFFFF">SPITS FIRE!</text></g>`;
    })(),
    spitsilver: (() => { // payoff prop (159.json): the same galleon; on flip_cue its painted name flips from CACAFUEGO to CACAPLATA and a stack of silver bars glows beside it; on gold_cue a small gold heap lands on top of the stack and a MOSTLY SILVER tag pops
      const ok = typeof dkShip === "function";
      return `<defs>${ok ? dkGrad("dkqg") + dkSGrad("dkqs") : ""}<radialGradient id="dkqh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".8"/><stop offset="1" stop-color="#C9D2DC" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="dkglow" cx="110" cy="300" rx="120" ry="110" fill="url(#dkqh)" opacity="0"/>` +
        `<g class="dkship"><g transform="translate(240 300) scale(.62)">${ok ? dkShip({}) : ""}<g class="dkpl1"><g transform="translate(-10 -2)">${ok ? dkPlate("CACAFUEGO", 230) : ""}</g></g><g class="dkpl2" opacity="0"><g transform="translate(-10 -2)">${ok ? dkPlate("CACAPLATA", 230) : ""}</g></g></g></g>` +
        `<rect x="0" y="304" width="400" height="96" fill="#1A2A4A" opacity=".55"/><g class="dkwav">${ok ? dkWaves(400, 320) + dkWaves(400, 356, "#8FB8D8") : ""}</g>` +
        `<g class="dksil" opacity="0"><g transform="translate(100 372)">${ok ? dkSilver("dkqs", 4, 48) : ""}</g></g>` +
        `<g class="dkgld" opacity="0"><g transform="translate(100 316)">${ok ? dkGold("dkqg", 46) : ""}</g></g>` +
        `<g class="dktag" opacity="0"><rect x="40" y="20" width="320" height="58" rx="14" fill="#FFFFFF" stroke="#1F3A68" stroke-width="6"/><text x="200" y="60" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#1F3A68">MOSTLY SILVER</text></g>`;
    })(),
    goldchawan: (() => { // hook prop (158.json): see the teabowl block in template.html. A pure gold tea bowl glows from frame 1 inside a clear hexagonal box on a white plinth; on gold_cue a shine sweeps it; on bag_cue a backpack pops up beside the plinth, the bowl lifts out of the open box and arcs into it, a dashed outline stays in the box and a red GONE tag pops
      const ok = typeof cwBowl === "function";
      return `<defs>${ok ? cwGrad("cwpg") : ""}<radialGradient id="cwph" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="cwglow" cx="160" cy="210" rx="170" ry="130" fill="url(#cwph)" opacity=".5"/>` +
        `<g transform="translate(160 262)">${ok ? cwPlinth(230, 140) : ""}</g>` +
        `<g class="cwdots" opacity="0"><g transform="translate(160 250)">${ok ? cwBowlDots(170) : ""}</g></g>` +
        `<g class="cwbowl"><g transform="translate(160 250)">${ok ? cwBowl("cwpg", 170) : ""}</g></g>` +
        `<g transform="translate(160 262)">${ok ? cwHexBox(220, 190) : ""}</g>` +
        `<g class="cwpack" opacity="0"><g transform="translate(330 400) scale(.62)">${ok ? cwPack(true) : ""}</g></g>` +
        `<g class="cwtag" opacity="0"><rect x="40" y="30" width="200" height="72" rx="14" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="140" y="82" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#FFFFFF">GONE!</text></g>`;
    })(),
    emptycrown: (() => { // hook prop (157.json): see the guarrazar block in template.html. An EMPTY glass case on a palace plinth from frame 1, a dashed gold outline of a hanging votive crown inside where the crown should be, a 1921 plaque; on crown_cue the outline glows; on stolen_cue it flickers off and on twice and the case shakes; on miss_cue a red MISSING tag swings onto the case on a string
      const ok = typeof gzDots === "function";
      return `<defs><radialGradient id="gzpg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".7"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="gzglow" cx="200" cy="215" rx="190" ry="150" fill="url(#gzpg)" opacity=".35"/>` +
        `<g class="gzcase"><rect x="56" y="58" width="288" height="268" rx="10" fill="#9CC4E8" fill-opacity=".10" stroke="#CFE3F4" stroke-width="5"/><path d="M78 80 L122 300" stroke="#FFFFFF" stroke-width="6" opacity=".22"/>` +
        `<g class="gzdots"><g transform="translate(200 220) scale(.68)">${ok ? gzDots(300) : ""}</g></g>` +
        `<rect x="40" y="320" width="320" height="20" rx="5" fill="#6A5A48" stroke="#2A2016" stroke-width="4"/><rect x="66" y="338" width="268" height="58" rx="6" fill="#4A3E52" stroke="#1A1424" stroke-width="4"/>` +
        `<rect x="140" y="348" width="120" height="38" rx="6" fill="#F0C75A" stroke="#7A5210" stroke-width="3"/><text x="200" y="377" text-anchor="middle" font-family="Inter" font-weight="900" font-size="26" fill="#1B120C">1921</text></g>` +
        `<g class="gztag" opacity="0"><path d="M200 -6 L200 32" stroke="#FFFFFF" stroke-width="4"/><rect x="70" y="30" width="260" height="76" rx="14" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="83" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#FFFFFF">MISSING</text></g>`;
    })(),
    uskchain: (() => {
      // hook and loop prop (174.json): a generic gold chain hanging in a U with a gold clasp plate engraved 14K and a dashed empty box beside it, from frame 1; on k_cue the 14K glows and thumps; on alone_cue the empty box blinks and a red ? pops inside it; no real maker's mark
      return `<defs><linearGradient id="pukg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pukh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="ukglow" cx="200" cy="230" rx="200" ry="170" fill="url(#pukh)" opacity=".55"/>` +
        `<g class="ukall"><g transform="translate(200 50)">${typeof bhChain === "function" ? bhChain(300, 170, "url(#pukg)", 1.25) : ""}</g>` +
        `<g transform="translate(200 232)"><path d="M0 -12 L0 26" stroke="#7A5210" stroke-width="7"/><g class="ukplate" transform="translate(0 84)">${typeof usPlate === "function" ? usPlate(300, 116, "url(#pukg)", "14K", false, { hole: false }) : ""}</g></g></g>`;
    })(),
    heart800: (() => {
      // hook and loop prop (181.json): a generic openwork gold heart pendant with an oval tag stamped 800 from frame 1; the tag glows and thumps on stamp_cue; on more_cue a flash, a shake and a MORE GOLD THAN 18K pill; lit: the pill from frame 1, pulse on look_cue
      return `<defs><linearGradient id="pt8g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pt8h" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="h8glow" cx="200" cy="220" rx="200" ry="185" fill="url(#pt8h)" opacity=".6"/>` +
        `<g class="h8all"><g transform="translate(200 192)">${typeof ptHeartSvg === "function" ? ptHeartSvg("url(#pt8g)", .86) : ""}</g>` +
        `<path d="M200 292 L200 312" stroke="#7A5210" stroke-width="7"/><circle cx="200" cy="300" r="11" fill="none" stroke="#7A5210" stroke-width="6"/>` +
        `<g class="h8tag" transform="translate(200 350)"><ellipse class="h8tglow" rx="118" ry="62" fill="#FFE27A" opacity="0"/>${typeof ptTag === "function" ? ptTag("url(#pt8g)", "800", 176, 84) : ""}</g>` +
        `<rect class="h8flash" x="0" y="40" width="400" height="360" fill="#FFFFFF" opacity="0"/></g>` +
        `<g class="h8more" opacity="0"><rect x="94" y="4" width="302" height="60" rx="30" fill="#2EAD5B" stroke="#FFFFFF" stroke-width="5"/><text x="245" y="43" text-anchor="middle" font-family="Inter" font-weight="900" font-size="22" fill="#FFFFFF">MORE GOLD THAN 18K</text></g>`;
    })(),
    saitiara: (() => {
      // hook prop (185.json): see the tiara1896 block in template.html. A generic dome-shaped gold tiara (stTiara) on a red velvet stand under a spotlight from frame 1, with an "ANCIENT?" museum label; it shines on gold_cue; the spotlight glow pulses on louvre_cue; on new_cue the label flips to a red BRAND NEW! tag. No logo, no real photo
      return `<defs><linearGradient id="psta" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pstl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<path d="M150 0 L250 0 L360 380 L40 380 Z" fill="#FFF3C4" opacity=".12"/>` +
        `<ellipse class="stglow" cx="200" cy="230" rx="190" ry="170" fill="url(#pstl)" opacity=".5"/>` +
        `<g class="stall"><rect x="110" y="316" width="180" height="60" rx="8" fill="#7A1E24" stroke="#3E0A10" stroke-width="5"/><ellipse cx="200" cy="316" rx="96" ry="16" fill="#A62A32" stroke="#3E0A10" stroke-width="4"/>` +
        `<g class="sttiara"><g transform="translate(200 318)">${stTiara("url(#psta)", .82, "pst")}</g></g></g>` +
        `<g class="stsp">${[[90, 110], [310, 130], [300, 270], [100, 260]].map(p => `<path transform="translate(${p[0]} ${p[1]})" d="M0 -16 L4 -4 L16 0 L4 4 L0 16 L-4 4 L-16 0 L-4 -4Z" fill="#FFF6C8" opacity="0"/>`).join("")}</g>` +
        `<g class="stlab"><rect x="120" y="354" width="160" height="40" rx="6" fill="#F4E9CF" stroke="#3E2A14" stroke-width="4"/><text x="200" y="383" text-anchor="middle" font-family="Inter" font-weight="900" font-size="24" fill="#3E2A14">ANCIENT?</text></g>` +
        `<g class="stnew" opacity="0"><rect x="92" y="340" width="216" height="62" rx="31" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="383" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFFFFF">BRAND NEW!</text></g>` +
        ``;
    })(),
    mintarch: (() => {
      // hook prop (184.json): see the mint2015 block in template.html. A walk-through metal detector arch on a grey floor from frame 1, a gold puck floating in front of it; the puck shines on gold_cue; a MINT pill thuds in at the top on mint_cue; on beep_cue the arch lights red, BEEP! pops and the puck slides on through and out the other side. Generic drawing: no logo, no person
      return `<defs><linearGradient id="pmag" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pmah" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><radialGradient id="pmar" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FF5A4E" stop-opacity=".8"/><stop offset="1" stop-color="#FF5A4E" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse cx="200" cy="372" rx="190" ry="22" fill="#000000" opacity=".35"/>` +
        `<ellipse class="maglow" cx="200" cy="230" rx="190" ry="180" fill="url(#pmah)" opacity=".5"/>` +
        `<ellipse class="mared" cx="200" cy="210" rx="200" ry="200" fill="url(#pmar)" opacity="0"/>` +
        `<g class="maall"><rect x="70" y="40" width="44" height="330" rx="10" fill="#B9C0CA" stroke="#3A404A" stroke-width="6"/><rect x="286" y="40" width="44" height="330" rx="10" fill="#B9C0CA" stroke="#3A404A" stroke-width="6"/>` +
        `<rect x="60" y="22" width="280" height="50" rx="14" fill="#8C949E" stroke="#3A404A" stroke-width="6"/>` +
        `<circle class="malamp" cx="200" cy="47" r="14" fill="#3FBF7F" stroke="#1E2A22" stroke-width="4"/>` +
        [0, 1, 2, 3, 4].map(k => `<rect class="mabar" x="80" y="${96 + k * 52}" width="24" height="30" rx="5" fill="#5A626E"/><rect class="mabar" x="296" y="${96 + k * 52}" width="24" height="30" rx="5" fill="#5A626E"/>`).join("") + `</g>` +
        `<g class="mapuck"><g transform="translate(200 230)"><ellipse cx="0" cy="16" rx="62" ry="22" fill="#8A5E12"/><rect x="-62" y="-2" width="124" height="18" fill="#B07D22"/><ellipse cx="0" cy="-2" rx="62" ry="22" fill="url(#pmag)" stroke="#8A5E12" stroke-width="4"/><ellipse cx="-14" cy="-8" rx="26" ry="7" fill="#FFF6C8" opacity=".7"/></g></g>` +
        `<g class="masp">${[[120, 150], [290, 160], [250, 300], [140, 300]].map(p => `<path transform="translate(${p[0]} ${p[1]})" d="M0 -16 L4 -4 L16 0 L4 4 L0 16 L-4 4 L-16 0 L-4 -4Z" fill="#FFF6C8" opacity="0"/>`).join("")}</g>` +
        `<g class="mabeep" opacity="0"><rect x="120" y="100" width="160" height="64" rx="32" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="145" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#FFFFFF">BEEP!</text></g>` +
        `<g class="mapill" opacity="0"><rect x="120" y="330" width="160" height="52" rx="26" fill="#1F3A68" stroke="#F0C75A" stroke-width="4"/><text x="200" y="366" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#FFE7A0">MINT</text></g>`;
    })(),
    kgbars: (() => {
      // hook prop (187.json): see the kingold block in template.html. A pyramid of six generic gold bars (kgBar) in a warm vault glow from frame 1; an 83 TONNES pill thuds in on tonnes_cue; on copper_cue the front bar's gold skin tears away to show copper (the .kgpcu layer), gold flakes fly and a red COPPER! badge pops. No logo, no company name
      const ok = typeof kgBar === "function";
      const rows = [[-132, 340, 1], [0, 340, 1], [132, 340, 0], [-66, 262, 0], [66, 262, 0], [0, 184, 0]];
      return `<defs>${typeof cwGrad === "function" ? cwGrad("pkgg") : ""}${typeof kgCopperGrad === "function" ? kgCopperGrad("pkgc") : ""}<radialGradient id="pkgh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="kgpglow" cx="200" cy="260" rx="200" ry="170" fill="url(#pkgh)" opacity=".55"/>` +
        `<g class="kgpall">` + rows.map((r, k) => `<g class="kgpb" transform="translate(${r[0] + 200} ${r[1] - 20})">${ok ? kgBar("pkgg", "pkgc", .63, k === 1 ? "kgpcu" : "") : ""}</g>`).join("") + `</g>` +
        `<g class="kgpfl">${[[170, 300], [230, 296], [200, 320], [150, 312], [250, 316]].map(p => `<path transform="translate(${p[0]} ${p[1]})" d="M-10 -6 L8 -8 L12 6 L-6 9 Z" fill="#F0C75A" stroke="#8A5E12" stroke-width="2" opacity="0"/>`).join("")}</g>` +
        `<g class="kgpsp">${[[90, 180], [320, 190], [300, 300], [80, 290]].map(p => `<path transform="translate(${p[0]} ${p[1]})" d="M0 -16 L4 -4 L16 0 L4 4 L0 16 L-4 4 L-16 0 L-4 -4Z" fill="#FFF6C8" opacity="0"/>`).join("")}</g>` +
        `<g class="kgpt" opacity="0"><rect x="90" y="74" width="220" height="60" rx="30" fill="#1F3A68" stroke="#F0C75A" stroke-width="4"/><text x="200" y="116" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFE7A0">83 TONNES</text></g>` +
        `<g class="kgpc" opacity="0"><rect x="100" y="72" width="200" height="64" rx="32" fill="#E5534B" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="116" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#FFFFFF">COPPER!</text></g>`;
    })(),
    dutylocket: (() => {
      // hook and loop prop (182.json): a plain oval gold locket with a row of three tiny generic marks (crown, 18, a head in an oval), and a magnifier whose lens shows the head mark big, from frame 1; the lens glows and thumps on head_cue; on receipt_cue a flash and a RECEIPT slip stamped PAID pops out of the lens; no town mark, no date letter, no likeness of any monarch
      const G = "url(#pdlg)";
      return `<defs><linearGradient id="pdlg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pdlh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="pdll"><circle cx="0" cy="0" r="84"/></clipPath></defs>` +
        `<ellipse class="dlglow" cx="210" cy="210" rx="200" ry="190" fill="url(#pdlh)" opacity=".55"/>` +
        `<g class="dlall"><g transform="translate(140 230)">${typeof dhLocket === "function" ? dhLocket(G, .74) : ""}</g>` +
        `<rect x="88" y="282" width="112" height="40" rx="10" fill="#7A5210" opacity=".45"/>` +
        `<g transform="translate(106 302)">${typeof dhCrownPunch === "function" ? dhCrownPunch(G, .3) : ""}</g><g transform="translate(144 302)">${typeof dhNumPunch === "function" ? dhNumPunch(G, "18", .3) : ""}</g><g transform="translate(182 302)">${typeof dhMark === "function" ? dhMark(G, .3) : ""}</g>` +
        `<path d="M196 288 L236 236" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="8 7" opacity=".85"/>` +
        `<g class="dllens" transform="translate(290 150)"><circle r="104" fill="#1B2A4A" opacity=".35"/><circle r="84" fill="#F7E3A6"/><g clip-path="url(#pdll)"><rect x="-90" y="-90" width="180" height="180" fill="url(#pdlg)" opacity=".55"/><g transform="translate(0 2)">${typeof dhMark === "function" ? dhMark(G, 1.3) : ""}</g></g>` +
        `<circle r="88" fill="none" stroke="#2A2E36" stroke-width="16"/><circle r="88" fill="none" stroke="#8A929C" stroke-width="8"/><path d="M-58 -50 A76 76 0 0 1 -20 -78" stroke="#FFFFFF" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>` +
        `<path d="M62 62 L104 104" stroke="#2A2E36" stroke-width="30" stroke-linecap="round"/><path d="M66 66 L104 104" stroke="#6E4A22" stroke-width="20" stroke-linecap="round"/></g>` +
        `<rect class="dlflash" x="0" y="20" width="400" height="380" fill="#FFFFFF" opacity="0"/></g>` +
        `<g class="dlrcpt" opacity="0">${typeof dhReceipt === "function" ? dhReceipt(.62) : ""}</g>`;
    })(),
    tolosawagon: (() => {
      // hook prop (192.json): an ox cart piled with plain gold bars on a dusty road from frame 1; bars shine on gold_cue; on vanish_cue the rows fade out top first and a cloth cover flaps over the empty cart; on curse_cue a cracked stone tablet (AURUM TOLOSANUM) thuds in top right. Generic drawing, no soldiers, no real insignia
      const G = "url(#ptwg)";
      return `<defs><linearGradient id="ptwg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="ptwh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="twglow" cx="150" cy="230" rx="190" ry="120" fill="url(#ptwh)" opacity=".6"/>` +
        `<path d="M-20 328 Q200 310 420 322" stroke="#E2B978" stroke-width="26" fill="none" stroke-linecap="round" opacity=".85"/>` +
        `<g class="twall"><g transform="translate(158 322) scale(.8)">${typeof tlWagon === "function" ? tlWagon(G, "tw") : ""}</g></g>` +
        `<g class="twdust">` + Array.from({ length: 5 }, (_, j) => `<circle cx="${40 + j * 26}" cy="${318 - (j % 2) * 14}" r="${12 + j * 3}" fill="#E9D3A8" opacity="0"/>`).join("") + `</g>` +
        `<g class="twtab" opacity="0">${typeof tlTablet === "function" ? tlTablet(200, 130, [["AURUM", 30], ["TOLOSANUM", 22]]) : ""}</g>`;
    })(),
    dolhook: (() => {
      // hook prop (198.json): a birthday cake with a numeral 1 candle beside a red cushion holding a plain gold baby ring, from frame 1; on cake_cue the candle flame flares and the cake bounces; on gold_cue the ring flashes, sparkles burst and a 24K PURE GOLD pill lands
      const ok = typeof drRing === "function";
      return `<defs><linearGradient id="pdrg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pdrh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="drglow" cx="250" cy="230" rx="170" ry="150" fill="url(#pdrh)" opacity=".55"/>` +
        `<g class="drcake"><g transform="translate(96 250)">${ok ? drCake(.62) : ""}</g></g>` +
        `<g class="drall"><ellipse cx="262" cy="300" rx="112" ry="30" fill="#7A1A14"/><ellipse cx="262" cy="290" rx="112" ry="34" fill="#B3261E" stroke="#5A1410" stroke-width="5"/>` +
        `<g class="drring"><g transform="translate(262 236)">${ok ? drRing("url(#pdrg)", 70, 24) : ""}</g></g>` +
        `<g class="drspark" opacity="0">` + [[180, 160], [350, 170], [262, 130], [330, 250], [190, 250]].map(p => `<path transform="translate(${p[0]} ${p[1]})" d="M0 -16 l5 11 l11 5 l-11 5 l-5 11 l-5 -11 l-11 -5 l11 -5z" fill="#FFFFFF"/>`).join("") + `</g></g>` +
        `<g class="drpill" opacity="0"><rect x="60" y="334" width="280" height="62" rx="31" fill="#F0C75A" stroke="#FFFFFF" stroke-width="5"/><text x="200" y="376" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#1B120C">24K PURE GOLD</text></g>`;
    })(),
    gbrickhook: (() => {
      // hook and loop prop (196.json): a big gold brick glowing from frame 1 with a $10,000 price tag swinging in on price_cue; on corner_cue the body turns grey (worthless), only the corners stay gold, with a flash, a shake and a red ONLY THE CORNERS stamp; lit: grey body from frame 1, corners pulse on look_cue and a ONE TEST, ONE SPOT pill pops (the loop)
      const ok = typeof gbBrick === "function";
      return `<defs><linearGradient id="pgbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pgbh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".8"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="gbglow" cx="200" cy="230" rx="205" ry="170" fill="url(#pgbh)" opacity=".6"/>` +
        `<g class="gball"><ellipse cx="200" cy="318" rx="170" ry="20" fill="#1B120C" opacity=".35"/><g transform="translate(184 246)">${ok ? gbBrick("url(#pgbg)", 300, "") : ""}</g>` +
        `<g class="gbcg" opacity="0">` + [[34, 178], [334, 178], [34, 314], [334, 314]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="34" fill="none" stroke="#FFF2B0" stroke-width="7"/>`).join("") + `</g>` +
        `<rect class="gbflash" x="30" y="150" width="340" height="170" fill="#FFFFFF" opacity="0"/></g>` +
        `<g class="gbtag" opacity="0"><path d="M0 -70 L0 -8" stroke="#5E3F0A" stroke-width="5"/><rect x="-124" y="-10" width="248" height="70" rx="12" fill="#FBF3DE" stroke="#1B120C" stroke-width="5"/><circle cx="-102" cy="25" r="8" fill="#1B120C"/><text x="14" y="39" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#1B120C" textLength="196" lengthAdjust="spacingAndGlyphs">$10,000</text></g>` +
        `<g class="gbnot" opacity="0"><rect x="22" y="330" width="356" height="70" rx="16" fill="#E5534B" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="378" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#FFFFFF" textLength="310" lengthAdjust="spacingAndGlyphs">ONLY THE CORNERS</text></g>` +
        `<g class="gblook" opacity="0"><rect x="32" y="330" width="336" height="70" rx="35" fill="#F0C75A" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="378" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#1B120C" textLength="280" lengthAdjust="spacingAndGlyphs">ONE TEST, ONE SPOT</text></g>`;
    })(),
    croyhook: (() => {
      // hook and loop prop (199.json): see the croydon block in template.html. From frame 1: an open iron strongroom with three GOLD bullion boxes glowing inside; on gone_cue the boxes whoosh out of the room and leave dashed outlines; on never_cue a flash, a shake and a red NEVER FOUND stamp. lit (the loop): the iron doors shut with a key in the lock; on look_cue a second key (a copy) slides out of it and an EVERY COPY OF THE KEY pill pops. Generic drawing, no airline name or logo
      const ok = typeof cyCrate === "function" && typeof cyKey === "function";
      return `<defs><radialGradient id="pcyh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><linearGradient id="pcyd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5A626E"/><stop offset=".5" stop-color="#8A929E"/><stop offset="1" stop-color="#4A525E"/></linearGradient><clipPath id="pcyc"><rect x="70" y="70" width="300" height="260"/></clipPath></defs>` +
        `<g class="cyhall">` +
        `<rect x="40" y="40" width="360" height="310" rx="10" fill="#3A3E46" stroke="#1B1E24" stroke-width="6"/>` +
        `<rect x="70" y="70" width="300" height="260" fill="#1A1C22"/><path d="M70 300 L370 300" stroke="#2A2E36" stroke-width="4"/>` +
        `<ellipse class="cyhglow" cx="220" cy="230" rx="150" ry="110" fill="url(#pcyh)" opacity=".6"/>` +
        `<g class="cyhdash" opacity="0">` + [[160, 270], [280, 270], [220, 200]].map(([x, y]) => `<rect x="${x - 52}" y="${y - 36}" width="104" height="72" fill="none" stroke="#F0C75A" stroke-width="4" stroke-dasharray="12 9"/>`).join("") + `</g>` +
        `<g clip-path="url(#pcyc)">` + [[160, 270], [280, 270], [220, 200]].map(([x, y], k) => `<g class="cyhc" data-x="${x}" data-y="${y}" transform="translate(${x} ${y})">${ok ? cyCrate(104, "GOLD", k === 2) : ""}</g>`).join("") + `</g>` +
        `<g class="cyhopen"><path d="M70 70 L20 40 L20 380 L70 330 Z" fill="url(#pcyd)" stroke="#1B1E24" stroke-width="6" stroke-linejoin="round"/>` + [110, 200, 290].map(y => `<circle cx="34" cy="${y}" r="6" fill="#2A2E36"/>`).join("") + `</g>` +
        `<g class="cyhclosed" opacity="0"><rect x="70" y="70" width="150" height="260" fill="url(#pcyd)" stroke="#1B1E24" stroke-width="6"/><rect x="220" y="70" width="150" height="260" fill="url(#pcyd)" stroke="#1B1E24" stroke-width="6"/>` + [110, 200, 290].map(y => `<circle cx="90" cy="${y}" r="6" fill="#2A2E36"/><circle cx="350" cy="${y}" r="6" fill="#2A2E36"/>`).join("") +
        `<circle cx="220" cy="200" r="30" fill="#2A2E36" stroke="#F0C75A" stroke-width="4"/><path d="M214 192 a6 6 0 1 1 12 0 l4 22 h-20z" fill="#0E1014"/>` +
        `<g class="cyhkey" transform="translate(300 200)">${ok ? cyKey("#C9CFD8", 170) : ""}</g><g class="cyhcopy" opacity="0">${ok ? cyKey("#F0C75A", 170) : ""}</g></g>` +
        `<rect class="cyhflash" x="20" y="40" width="380" height="340" fill="#FFFFFF" opacity="0"/></g>` +
        `<g class="cyhst" opacity="0"><g transform="rotate(-8)"><rect x="-150" y="-46" width="300" height="92" rx="14" fill="#FBF7EE" opacity=".95"/><rect x="-142" y="-38" width="284" height="76" rx="10" fill="none" stroke="#D63A32" stroke-width="8"/><text y="17" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#D63A32" textLength="250" lengthAdjust="spacingAndGlyphs">NEVER FOUND</text></g></g>` +
        `<g class="cyhpill" opacity="0"><rect x="10" y="240" width="400" height="70" rx="35" fill="#F0C75A" stroke="#FFFFFF" stroke-width="6"/><text x="210" y="288" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1B120C" textLength="350" lengthAdjust="spacingAndGlyphs">EVERY COPY OF THE KEY</text></g>`;
    })(),
    phialehook: (() => {
      // hook and loop prop (201.json): see the phiale block in template.html. From frame 1: the gold phiale glows on a dark museum plinth, a customs form card below it. On word_cue a red ring draws round SWITZERLAND on the form with a flash; on lost_cue the bowl whooshes up and out, leaving a dashed outline, and a red LOST stamp thumps down. lit (the payoff): the bowl back on its plinth with a SICILY plaque; on look_cue a WHERE IT CAME FROM pill pops. Generic drawing, no logo or seal
      const G = "url(#pphg)", ok = typeof phBowl3 === "function" && typeof phForm === "function";
      return `<defs><linearGradient id="pphg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pphh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<g class="phall"><ellipse class="phglow" cx="200" cy="130" rx="200" ry="140" fill="url(#pphh)" opacity=".6"/>` +
        `<path d="M110 196 L290 196 L274 250 L126 250 Z" fill="#2A2230" stroke="#120E16" stroke-width="5" stroke-linejoin="round"/><rect x="96" y="186" width="208" height="16" rx="6" fill="#3A3042" stroke="#120E16" stroke-width="4"/>` +
        `<g class="phdash" opacity="0"><ellipse cx="200" cy="150" rx="140" ry="74" fill="none" stroke="#F0C75A" stroke-width="5" stroke-dasharray="14 10"/></g>` +
        `<g class="phbw" transform="translate(200 146)">${ok ? phBowl3(G, 136) : ""}</g>` +
        `<g class="phplaque" opacity="0"><rect x="130" y="212" width="140" height="34" rx="6" fill="#F0C75A" stroke="#5E3F0A" stroke-width="3"/><text x="200" y="237" text-anchor="middle" font-family="Inter" font-weight="900" font-size="24" fill="#1B120C" letter-spacing="3">SICILY</text></g>` +
        `<g class="phcard" transform="translate(180 305)">${ok ? phForm(250) : ""}</g>` +
        `<ellipse class="phflash" cx="200" cy="200" rx="230" ry="210" fill="#FFFFFF" opacity="0"/></g>` +
        `<g class="phst" opacity="0"><g transform="rotate(-8)"><rect x="-110" y="-46" width="220" height="92" rx="14" fill="#FBF7EE" opacity=".95"/><rect x="-102" y="-38" width="204" height="76" rx="10" fill="none" stroke="#D63A32" stroke-width="8"/><text y="18" text-anchor="middle" font-family="Inter" font-weight="900" font-size="56" fill="#D63A32" letter-spacing="4">LOST</text></g></g>` +
        `<g class="phpill" opacity="0"><rect x="0" y="290" width="400" height="70" rx="35" fill="#F0C75A" stroke="#FFFFFF" stroke-width="6"/><text x="200" y="338" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1B120C" textLength="350" lengthAdjust="spacingAndGlyphs">WHERE IT CAME FROM</text></g>`;
    })(),
    yakhook: (() => {
      // hook and loop prop (194.json): see the yakgold block in template.html. From frame 1: a grey cargo plane lifts off a winter runway with its rear door hanging open and gold bars already tumbling out; on open_cue the door swings wide with a flash; on gold_cue the falling bars flare; on out_cue the bars hit the runway and a red FELL OUT stamp thumps down. lit: the plane is gone and the bars lie on the runway (payoff). Generic drawing, no airline name or logo
      const G = "url(#pykg)", ok = typeof ykPlane === "function" && typeof ykBar === "function";
      return `<defs><linearGradient id="pykg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><linearGradient id="pyks" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A98BC"/><stop offset="1" stop-color="#DCE6F0"/></linearGradient><clipPath id="pykc"><rect x="10" y="60" width="380" height="330" rx="36"/></clipPath></defs>` +
        `<g clip-path="url(#pykc)"><rect x="10" y="60" width="380" height="330" fill="url(#pyks)"/>` +
        `<rect x="10" y="300" width="380" height="90" fill="#EEF3F8"/><path d="M10 318 L390 306 L390 372 L10 390 Z" fill="#6E7682"/>` + [40, 120, 200, 280, 350].map(x => `<rect x="${x}" y="${345 - x * .03}" width="34" height="5" fill="#F4F6F8"/>`).join("") +
        `<g class="ykgnd">` + [[70, 352, -8], [118, 360, 14], [170, 346, -20], [226, 356, 6], [292, 344, 18], [150, 372, 30]].map(([x, y, r]) => `<g class="ykgb" transform="translate(${x} ${y}) rotate(${r})" opacity="0">${ok ? ykBar(G, 30, true) : ""}</g>`).join("") + `</g>` +
        `<ellipse class="ykglow" cx="200" cy="250" rx="160" ry="120" fill="#FFE27A" opacity=".18"/>` +
        `<g class="ykfall">` + Array.from({ length: 7 }, (_, j) => `<g class="ykfb" opacity="0">${ok ? ykBar(G, 28, true) : ""}</g>`).join("") + `</g>` +
        `<g class="ykpl">${ok ? ykPlane(.58) : ""}</g>` +
        `<rect class="ykflash" x="10" y="60" width="380" height="330" fill="#FFFFFF" opacity="0"/></g>` +
        `<rect x="10" y="60" width="380" height="330" rx="36" fill="none" stroke="#F0C75A" stroke-width="5" opacity=".6"/>` +
        `<g class="ykst" opacity="0"><g transform="rotate(-8)"><rect x="-120" y="-42" width="240" height="84" rx="14" fill="#FBF7EE" opacity=".95"/><rect x="-112" y="-34" width="224" height="68" rx="10" fill="none" stroke="#D63A32" stroke-width="8"/><text y="16" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#D63A32" letter-spacing="2">FELL OUT</text></g></g>`;
    })(),
    vikinghole: (() => {
      // hook prop (193.json): a freshly dug hole in a field with the gold ring already rising out of it in frame 1; the ring glows on gold_cue; on hid_cue the ring drops back, soil slides over the hole and a HIDDEN stamp thumps down. Generic drawing
      const G = "url(#pvhg)";
      return `<defs><linearGradient id="pvhg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pvhh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient><clipPath id="pvhc"><rect x="0" y="-200" width="400" height="508"/></clipPath></defs>` +
        `<ellipse class="vhglow" cx="200" cy="200" rx="200" ry="170" fill="url(#pvhh)" opacity=".6"/>` +
        `<path d="M10 320 Q60 250 120 290 L280 290 Q340 250 390 320 Z" fill="#7A5230" stroke="#4A3018" stroke-width="5"/>` +
        `<ellipse cx="200" cy="306" rx="130" ry="34" fill="#2A1A0E"/>` +
        [[150, 306], [190, 314], [236, 304], [262, 312], [172, 298]].map(([x, y]) => `<g transform="translate(${x} ${y}) scale(1 .45)">${typeof vkCoin === "function" ? vkCoin(14, "", true) : ""}</g>`).join("") +
        `<g clip-path="url(#pvhc)"><g class="vhring">${typeof vkRing === "function" ? vkRing(G, 1.05) : ""}</g></g>` +
        `<path d="M70 306 Q200 350 330 306 L340 330 Q200 372 60 330 Z" fill="#7A5230"/>` +
        `<g class="vhsoil" opacity="0"><path d="M40 330 Q90 220 200 230 Q310 220 360 330 Z" fill="#6A4628" stroke="#4A3018" stroke-width="5"/>` + Array.from({ length: 7 }, (_, j) => `<ellipse cx="${90 + j * 36}" cy="${300 - (j % 3) * 18}" rx="${10 + j % 2 * 6}" ry="7" fill="#4A3018"/>`).join("") + `</g>` +
        `<g class="vhstamp" opacity="0"><g transform="rotate(-8)"><rect x="-130" y="-46" width="260" height="92" rx="14" fill="#FBF7EE" opacity=".95"/><rect x="-122" y="-38" width="244" height="76" rx="10" fill="none" stroke="#D63A32" stroke-width="8"/><text y="18" text-anchor="middle" font-family="Inter" font-weight="900" font-size="50" fill="#D63A32" letter-spacing="4">HIDDEN</text></g></g>`;
    })(),
    ring375: (() => {
      // hook and loop prop (200.json): a plain gold band with 375 stamped inside, from frame 1; on mark_cue the stamp glows and a round zoom callout pops out showing 375 big; on tag_cue a white swing tag reading OR drops onto the ring with a 2004 calendar chip and a flash; lit: tag shown from frame 1. No maker's mark, no eagle's head, no shop name, no flag
      const G = "url(#pr3g)";
      return `<defs><linearGradient id="pr3g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pr3h" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="r3glow" cx="200" cy="260" rx="200" ry="170" fill="url(#pr3h)" opacity=".55"/>` +
        `<g class="r3all"><g transform="translate(200 270)">${typeof frRing === "function" ? frRing(G, .95) : ""}</g>` +
        `<ellipse class="r3hot" cx="200" cy="235" rx="52" ry="22" fill="#FFF6C8" opacity="0"/>` +
        `<g class="r3zoom" opacity="0"><path d="M200 232 L120 120" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="8 7" opacity=".85"/><circle cx="110" cy="100" r="92" fill="#1B2A4A" opacity=".35"/><circle cx="110" cy="100" r="80" fill="#A0701C" stroke="#FBF7EE" stroke-width="10"/><path d="M40 86 Q110 66 180 86" stroke="#6E4A0E" stroke-width="3" fill="none" opacity=".5"/><text x="110" y="124" text-anchor="middle" font-family="Inter" font-weight="900" font-size="70" fill="#3E2A06">375</text></g>` +
        `<rect class="r3flash" x="0" y="20" width="400" height="380" fill="#FFFFFF" opacity="0"/></g>` +
        `<g class="r3tag" opacity="0">${typeof frTag === "function" ? frTag("OR", "since 2004") : ""}</g>` +
        ``;
    })(),
    bangle875: (() => {
      // hook and loop prop (191.json): a plain gold bangle with a tiny 875 plate and a magnifier whose lens shows 875 big, from frame 1; the lens glows and thumps on mark_cue; on cancel_cue a flash, a shake and a red NOT ON THE UK LIST stamp thumps down; lit: stamp shown from frame 1. No maker's mark, town mark or shop name
      const G = "url(#pb8g)";
      return `<defs><linearGradient id="pb8g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pb8h" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="b8glow" cx="200" cy="240" rx="200" ry="180" fill="url(#pb8h)" opacity=".55"/>` +
        `<g class="b8all"><g transform="translate(160 250)">${typeof k8Bangle === "function" ? k8Bangle(G, .72) : ""}</g>` +
        `<path d="M186 330 L250 236" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="8 7" opacity=".85"/>` +
        `<g class="b8lens" transform="translate(278 140)"><circle r="104" fill="#1B2A4A" opacity=".35"/><circle r="86" fill="#22170A"/>` +
        `<text y="26" text-anchor="middle" font-family="Inter" font-weight="900" font-size="74" fill="${G}" stroke="#5E3F0A" stroke-width="2">875</text>` +
        `<circle r="88" fill="none" stroke="#2A2E36" stroke-width="16"/><circle r="88" fill="none" stroke="#8A929C" stroke-width="8"/><path d="M-58 -50 A76 76 0 0 1 -20 -78" stroke="#FFFFFF" stroke-width="8" fill="none" stroke-linecap="round" opacity=".6"/>` +
        `<path d="M-64 64 L-104 104" stroke="#2A2E36" stroke-width="30" stroke-linecap="round"/><path d="M-68 68 L-104 104" stroke="#6E4A22" stroke-width="20" stroke-linecap="round"/></g>` +
        `<rect class="b8flash" x="0" y="20" width="400" height="380" fill="#FFFFFF" opacity="0"/></g>` +
        `<g class="b8stamp" opacity="0"><g transform="rotate(-8)"><rect x="-160" y="-54" width="320" height="108" rx="14" fill="#FBF7EE" opacity=".94"/><rect x="-152" y="-46" width="304" height="92" rx="10" fill="none" stroke="#D63A32" stroke-width="8"/>` +
        `<text y="-6" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#D63A32" letter-spacing="1">NOT ON THE</text><text y="34" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#D63A32" letter-spacing="1">UK LIST</text></g></g>`;
    })(),
    brooch15: (() => {
      // hook and loop prop (189.json): a plain gold bar brooch with two tiny marks (15 and .625) and a magnifier whose lens shows them big, from frame 1; the lens glows and thumps on mark_cue; on cancel_cue a flash, a shake and a red CANCELLED 1932 stamp thumps down; lit: stamp shown from frame 1. No town mark, date letter, maker's mark or crown
      const G = "url(#pb15g)";
      return `<defs><linearGradient id="pb15g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient><radialGradient id="pb15h" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC93C" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse class="b15glow" cx="200" cy="230" rx="200" ry="180" fill="url(#pb15h)" opacity=".55"/>` +
        `<g class="b15all"><g transform="translate(170 290)">${typeof u15Brooch === "function" ? u15Brooch(G, .72) : ""}</g>` +
        `<path d="M236 280 L262 236" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="8 7" opacity=".85"/>` +
        `<g class="b15lens" transform="translate(262 140)"><circle r="104" fill="#1B2A4A" opacity=".35"/><circle r="86" fill="#22170A"/>` +
        `<text y="6" text-anchor="middle" font-family="Inter" font-weight="900" font-size="78" fill="${G}" stroke="#5E3F0A" stroke-width="2">15</text><text y="52" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#FFE7A0">.625</text>` +
        `<circle r="88" fill="none" stroke="#2A2E36" stroke-width="16"/><circle r="88" fill="none" stroke="#8A929C" stroke-width="8"/><path d="M-58 -50 A76 76 0 0 1 -20 -78" stroke="#FFFFFF" stroke-width="8" fill="none" stroke-linecap="round" opacity=".6"/>` +
        `<path d="M-64 64 L-104 104" stroke="#2A2E36" stroke-width="30" stroke-linecap="round"/><path d="M-68 68 L-104 104" stroke="#6E4A22" stroke-width="20" stroke-linecap="round"/></g>` +
        `<rect class="b15flash" x="0" y="20" width="400" height="380" fill="#FFFFFF" opacity="0"/></g>` +
        `<g class="b15stamp" opacity="0"><g transform="rotate(-9)"><rect x="-150" y="-52" width="300" height="104" rx="14" fill="#FBF7EE" opacity=".92"/><rect x="-142" y="-44" width="284" height="88" rx="10" fill="none" stroke="#D63A32" stroke-width="8"/>` +
        `<text y="-2" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#D63A32" letter-spacing="2">CANCELLED</text><text y="36" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#D63A32">1932</text></g></g>`;
    })(),
    bar: `<path d="M70 250 L120 120 L300 120 L350 250Z" fill="#E3B54A" stroke="#A8761C" stroke-width="6"/><path d="M120 120 L300 120 L280 150 L140 150Z" fill="#FFF0B8" opacity=".6"/><text x="210" y="215" text-anchor="middle" font-family="Inter" font-weight="800" font-size="34" fill="#7A5514">999.9</text>`
  };
  const own = type === "phone" || (type === "magnifier" && String(label || "").trim().length <= 8);
  return `<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">${P[type] || ""}${own ? "" : lab}</svg>`;
}

/* ---------- emotes ---------- */
function emote(type, q, t) {
  const s = 0.4 + 0.6 * q;
  const e = {
    exclaim: `<g transform="scale(${s})"><rect x="-14" y="-90" width="28" height="70" rx="14" fill="#F0D48A"/><circle cx="0" cy="0" r="16" fill="#F0D48A"/></g>`,
    question: `<g transform="scale(${s})"><text x="0" y="0" text-anchor="middle" font-family="Inter" font-weight="900" font-size="130" fill="#F0D48A">?</text></g>`,
    sweat: `<g transform="translate(0 ${Math.sin(t * 4) * 6}) scale(${s})"><path d="M0 -60 Q34 -10 0 10 Q-34 -10 0 -60Z" fill="#7FC8F0"/></g>`,
    idea: `<g transform="scale(${s})"><circle cx="0" cy="-30" r="44" fill="#FFE27A"/><rect x="-20" y="10" width="40" height="30" rx="6" fill="#B7AD98"/>${[0, 60, 120, 180, 240, 300].map(a => `<line x1="${Math.cos(a * Math.PI / 180) * 60}" y1="${-30 + Math.sin(a * Math.PI / 180) * 60}" x2="${Math.cos(a * Math.PI / 180) * 84}" y2="${-30 + Math.sin(a * Math.PI / 180) * 84}" stroke="#FFE27A" stroke-width="8" stroke-linecap="round"/>`).join("")}</g>`,
    sparkle: `<g transform="scale(${s}) rotate(${t * 40})">${[0, 1, 2, 3].map(i => `<path d="M0 -70 L12 -12 L70 0 L12 12 L0 70 L-12 12 L-70 0 L-12 -12Z" fill="#FFF2C4" transform="rotate(${i * 45}) scale(${i % 2 ? .5 : 1})"/>`).join("")}</g>`,
    heart: `<g transform="scale(${s * (1 + .06 * Math.sin(t * 10))})"><path d="M0 30 C-80 -20 -40 -90 0 -50 C40 -90 80 -20 0 30Z" fill="#E86A7A"/></g>`,
    shock: `<g transform="scale(${s})">${[-50, 0, 50].map((x, i) => `<path d="M${x} -40 l${i - 1 ? (i ? 14 : -14) : 0} -50" stroke="#F0D48A" stroke-width="12" stroke-linecap="round"/>`).join("")}</g>`
  }[type] || "";
  return `<svg viewBox="-120 -140 240 220" xmlns="http://www.w3.org/2000/svg">${e}</svg>`;
}

// ---------- drake (159.json): generic drawings for Francis Drake's capture of the Spanish ship Nuestra Señora de la Concepción, nicknamed Cacafuego and Cacaplata, on 1 March 1579 (Library of Congress, The Famous Voyage; World History Encyclopedia, Francis Drake's Circumnavigation of the Globe; History.com, 10 things you may not know about Francis Drake). No likeness of anyone: faceless silhouettes, a generic galleon and a generic smaller English ship, plain pennants (no national arms), plain chests, a plain gold heap and plain silver bars.
function dkGrad(id) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".45" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>'; }
function dkSGrad(id) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#C9D2DC"/><stop offset="1" stop-color="#7C8896"/></linearGradient>'; }
function dkShip(o) { // a sailing ship facing right, waterline centre 0,0, about 400 wide (galleon) ; o: { small: true for the English ship, hull, sail, pen }
  o = o || {};
  const hull = o.hull || (o.small ? "#5A3A22" : "#7A4A26"), sail = o.sail || "#F4EAD2", pen = o.pen || (o.small ? "#FFFFFF" : "#C0392B"), trim = o.small ? "#C9A24B" : "#F0C75A";
  let h = '';
  h += '<path d="M178 -66 L238 -112" stroke="#3A2414" stroke-width="7" stroke-linecap="round"/>';
  const mast = (x, top, w, n) => { let m = '<path d="M' + x + ' -60 L' + x + ' ' + top + '" stroke="#3A2414" stroke-width="8"/>'; for (let k = 0; k < n; k++) { const y0 = top + 18 + k * ((-60 - top - 30) / n), y1 = y0 + ((-60 - top - 30) / n) - 10, ww = w * (1 - .16 * (n - 1 - k)); m += '<path d="M' + (x - ww / 2) + ' ' + y0 + ' Q' + (x + 8) + ' ' + (y0 + 8) + ' ' + (x + ww / 2) + ' ' + y0 + ' L' + (x + ww / 2 + 6) + ' ' + y1 + ' Q' + (x + 14) + ' ' + (y1 + 16) + ' ' + (x - ww / 2 + 6) + ' ' + y1 + ' Z" fill="' + sail + '" stroke="#8A7A5A" stroke-width="3"/>'; } m += '<path d="M' + x + ' ' + top + ' L' + (x + 40) + ' ' + (top + 8) + ' L' + x + ' ' + (top + 16) + 'Z" fill="' + pen + '"/>'; return m; };
  h += mast(-120, -230, 70, 2) + mast(10, -300, 120, 3) + mast(120, -250, 96, 2);
  h += '<path d="M-130 -160 L-130 -84 L-196 -84Z" fill="' + sail + '" stroke="#8A7A5A" stroke-width="3"/>';
  h += '<path d="M-188 -132 L-104 -132 L-104 -66 L170 -66 L198 -84 L190 -40 Q120 30 0 30 L-150 26 Q-186 -20 -188 -132 Z" fill="' + hull + '" stroke="#2E1A0E" stroke-width="5" stroke-linejoin="round"/>';
  h += '<path d="M-184 -110 L-108 -110 M-176 -40 L178 -40" stroke="' + trim + '" stroke-width="6"/><path d="M-150 -14 Q20 0 168 -16" stroke="#2E1A0E" stroke-width="3" opacity=".5" fill="none"/>';
  h += [-40, 10, 60, 110].map(x => '<rect x="' + (x - 10) + '" y="-30" width="20" height="16" rx="3" fill="#1A0E06"/>').join("");
  h += [-170, -146, -122].map(x => '<rect x="' + x + '" y="-102" width="14" height="22" rx="3" fill="#FFD27A" opacity=".85"/>').join("");
  return h;
}
function dkPlate(txt, w) { // name board, centre 0,0
  const W = w || 230;
  return '<rect x="' + (-W / 2) + '" y="-24" width="' + W + '" height="48" rx="8" fill="#F6E7C4" stroke="#5A3F0E" stroke-width="5"/><text y="12" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-weight="800" font-size="' + Math.round(W / 7.4) + '" fill="#5A2A10" letter-spacing="2">' + txt + '</text>';
}
function dkWaves(w, y, col) { // a band of wave crests across w, at y
  let p = '';
  for (let x = -40; x < w + 40; x += 80) p += '<path d="M' + x + ' ' + y + ' q20 -16 40 0 t40 0" stroke="' + (col || "#BFE0F6") + '" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>';
  return p;
}
function dkChest(id, open) { // treasure chest, base centre 0,0, about 150 wide
  return '<rect x="-75" y="-70" width="150" height="70" rx="8" fill="#7A4A26" stroke="#2E1A0E" stroke-width="5"/><rect x="-75" y="-46" width="150" height="10" fill="#C9A24B"/>' +
    (open ? '<path d="M-75 -70 L-62 -122 L62 -122 L75 -70" fill="#5A3A22" stroke="#2E1A0E" stroke-width="5"/>' + [-40, -12, 16, 44].map((x, k) => '<circle cx="' + x + '" cy="' + (-76 - (k % 2) * 8) + '" r="16" fill="url(#' + id + ')" stroke="#8A5E12" stroke-width="3"/>').join("")
      : '<path d="M-75 -70 Q0 -118 75 -70 Z" fill="#8A5A30" stroke="#2E1A0E" stroke-width="5"/>') +
    '<rect x="-14" y="-62" width="28" height="30" rx="5" fill="#C9A24B" stroke="#5A3F0E" stroke-width="3"/>';
}
function dkGold(id, w) { // a small heap of gold pieces, base centre 0,0
  const W = w || 140, pts = [[-.36, -.06], [-.12, -.1], [.14, -.08], [.36, -.05], [-.24, -.24], [.02, -.27], [.26, -.22], [-.08, -.42], [.12, -.4]];
  return pts.map(([a, b]) => '<ellipse cx="' + (a * W) + '" cy="' + (b * W) + '" rx="' + (W * .14) + '" ry="' + (W * .09) + '" fill="url(#' + id + ')" stroke="#8A5E12" stroke-width="3"/>').join("");
}
function dkBar(id, w) { // one silver bar, base centre 0,0
  const W = w || 90, H = W * .32;
  return '<path d="M' + (-W / 2) + ' 0 L' + (-W / 2 + W * .14) + ' ' + (-H) + ' L' + (W / 2 - W * .14) + ' ' + (-H) + ' L' + (W / 2) + ' 0 Z" fill="url(#' + id + ')" stroke="#4E5864" stroke-width="3" stroke-linejoin="round"/>';
}
function dkSilver(id, rows, w) { // a stepped stack of silver bars, base centre 0,0
  const W = w || 90, H = W * .32; let h = '';
  for (let r = 0; r < rows; r++) { const n = rows - r; for (let k = 0; k < n; k++) h += '<g transform="translate(' + ((k - (n - 1) / 2) * W * .92) + ' ' + (-r * H * .98) + ')">' + dkBar(id, W) + '</g>'; }
  return h;
}
function dkQueen(id) { // faceless crowned figure in a wide gown with a ruff, feet at 0,0, about 300 tall
  return '<path d="M-120 0 Q-100 -120 -40 -170 L40 -170 Q100 -120 120 0 Z" fill="#6A2A5A" stroke="#2A0E24" stroke-width="5"/><path d="M-40 -170 L-30 -220 L30 -220 L40 -170 Z" fill="#7A3A6A" stroke="#2A0E24" stroke-width="5"/>' +
    '<ellipse cx="0" cy="-226" rx="56" ry="16" fill="#FFFFFF" stroke="#B0B0B0" stroke-width="3"/><circle cx="0" cy="-262" r="34" fill="#2A1E2A"/>' +
    '<path d="M-28 -288 L-34 -322 L-14 -304 L0 -330 L14 -304 L34 -322 L28 -288 Z" fill="url(#' + id + ')" stroke="#8A5E12" stroke-width="3"/>' + '<path d="M-60 -90 L60 -90" stroke="#F0C75A" stroke-width="6" opacity=".7"/>';
}
function dkKneel() { // faceless kneeling figure facing left, knee at 0,0, about 200 tall
  return '<path d="M-40 0 L-40 -50 L20 -50 L30 0 Z" fill="#1F3A68" stroke="#0E1A30" stroke-width="4"/><path d="M20 -50 L60 -50 L70 0 L50 0 L46 -26 L24 -26 Z" fill="#1F3A68" stroke="#0E1A30" stroke-width="4"/>' +
    '<path d="M-44 -50 Q-50 -120 -10 -150 Q30 -130 26 -50 Z" fill="#2A3A5A" stroke="#0E1A30" stroke-width="4"/><ellipse cx="-10" cy="-152" rx="34" ry="11" fill="#FFFFFF" stroke="#B0B0B0" stroke-width="3"/><circle cx="-16" cy="-182" r="26" fill="#1A1E2C"/>';
}
function dkSword(id) { // sword pointing down-left, hilt at 0,0
  return '<rect x="-8" y="-10" width="16" height="44" rx="6" fill="#5A3A22"/><rect x="-36" y="30" width="72" height="12" rx="5" fill="url(#' + id + ')" stroke="#8A5E12" stroke-width="2"/><path d="M-9 42 L9 42 L4 260 L0 276 L-4 260 Z" fill="#DDE4EC" stroke="#7C8896" stroke-width="3"/><circle cy="-14" r="10" fill="url(#' + id + ')"/>';
}
function dkChain(x0, y0, x1, y1, sag) { // a sagging chain of links from x0,y0 to x1,y1
  let h = ''; const n = Math.max(4, Math.round(Math.hypot(x1 - x0, y1 - y0) / 26));
  for (let k = 0; k <= n; k++) { const t = k / n, x = x0 + (x1 - x0) * t, y = y0 + (y1 - y0) * t + (sag || 40) * Math.sin(Math.PI * t), a = Math.atan2(y1 - y0 + (sag || 40) * Math.PI * Math.cos(Math.PI * t), x1 - x0) * 180 / Math.PI;
    h += '<ellipse cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" rx="16" ry="' + (k % 2 ? 6 : 10) + '" fill="none" stroke="#5E6670" stroke-width="6" transform="rotate(' + a.toFixed(1) + ' ' + x.toFixed(1) + ' ' + y.toFixed(1) + ')"/>'; }
  return h;
}
// ---------- pietroasa (161.json): generic drawings for the Pietroasele treasure, Gothic gold of the 4th century found by two stone-cutters in Romania in 1837 and stolen from the Museum of Antiquities in Bucharest in November 1875 (Le Petit Journal Bucarest, Gandul, Newsweek Romania, The Vintage News, Wikiwand Ring of Pietroassa). No real likeness of any piece: a round gold dish with rings of dots, an open gold neck ring with rune-like strokes (no real inscription), a plain gold jug and a small cup; faceless silhouettes only; the hen and chicks icon only illustrates the treasure's nickname.
function psGrad(id) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B8"/><stop offset=".5" stop-color="#F0C75A"/><stop offset="1" stop-color="#B07D22"/></linearGradient>'; }
function psTray(id, w) { // round gold dish seen at an angle, centre 0,0, w wide
  w = w || 220; const G = "url(#" + id + ")", rx = w / 2, ry = w * .3;
  let s = '<ellipse cx="0" cy="' + (ry * .18).toFixed(1) + '" rx="' + rx + '" ry="' + ry + '" fill="#8A5E12"/><ellipse cx="0" cy="0" rx="' + rx + '" ry="' + ry + '" fill="' + G + '" stroke="#7A5210" stroke-width="5"/>';
  [.78, .56, .3].forEach((k, j) => { s += '<ellipse cx="0" cy="0" rx="' + (rx * k).toFixed(1) + '" ry="' + (ry * k).toFixed(1) + '" fill="none" stroke="' + (j % 2 ? "#FFF3C4" : "#B07D22") + '" stroke-width="4"/>'; });
  for (let k = 0; k < 16; k++) { const a = k * Math.PI / 8; s += '<circle cx="' + (Math.cos(a) * rx * .67).toFixed(1) + '" cy="' + (Math.sin(a) * ry * .67).toFixed(1) + '" r="' + (w * .018).toFixed(1) + '" fill="#B07D22"/>'; }
  return s + '<ellipse cx="0" cy="0" rx="' + (rx * .14).toFixed(1) + '" ry="' + (ry * .14).toFixed(1) + '" fill="#FFF3C4" stroke="#B07D22" stroke-width="3"/><path d="M' + (-rx * .7).toFixed(1) + ' ' + (-ry * .55).toFixed(1) + ' Q0 ' + (-ry * 1.02).toFixed(1) + ' ' + (rx * .7).toFixed(1) + ' ' + (-ry * .55).toFixed(1) + '" stroke="#FFFFFF" stroke-width="5" fill="none" opacity=".55" stroke-linecap="round"/>';
}
function psRunes(r, n) { // rune-like strokes on an arc of radius r (decoration only, not a real inscription), class psRune each
  let s = ''; const N = n || 9;
  for (let k = 0; k < N; k++) { const a = Math.PI * (.2 + .6 * k / (N - 1)), x = Math.cos(a) * r, y = Math.sin(a) * r, rot = a * 180 / Math.PI - 90, v = k % 3;
    const d = v === 0 ? 'M0 -9 L0 9 M0 -9 L6 -3' : v === 1 ? 'M-5 -9 L-5 9 M-5 0 L5 -8 M-5 0 L5 8' : 'M0 -9 L0 9 M-5 -4 L5 4';
    s += '<path class="psRune" d="' + d + '" transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + rot.toFixed(1) + ')" stroke="#5E3F0A" stroke-width="3" fill="none" stroke-linecap="round"/>'; }
  return s;
}
function psTorc(id, w, cut) { // open gold neck ring, centre 0,0, w wide; cut: draws it in two halves with a gap at the top (class psL and psR)
  w = w || 200; const G = "url(#" + id + ")", r = w / 2 - 10;
  const arc = (a0, a1) => { const p = a => [Math.cos(a) * r, Math.sin(a) * r]; const [x0, y0] = p(a0), [x1, y1] = p(a1); return 'M' + x0.toFixed(1) + ' ' + y0.toFixed(1) + ' A' + r + ' ' + r + ' 0 ' + (a1 - a0 > Math.PI ? 1 : 0) + ' 1 ' + x1.toFixed(1) + ' ' + y1.toFixed(1); };
  const band = (d) => '<path d="' + d + '" stroke="#7A5210" stroke-width="' + (w * .11 + 6).toFixed(1) + '" fill="none" stroke-linecap="round"/><path d="' + d + '" stroke="' + G + '" stroke-width="' + (w * .11).toFixed(1) + '" fill="none" stroke-linecap="round"/><path d="' + d + '" stroke="#FFF3C4" stroke-width="3" fill="none" opacity=".7" stroke-linecap="round" transform="scale(.97)"/>';
  const T = -Math.PI / 2;
  if (!cut) return band(arc(T + .32, T + 2 * Math.PI - .32)) + '<circle cx="' + (Math.cos(T + .32) * r).toFixed(1) + '" cy="' + (Math.sin(T + .32) * r).toFixed(1) + '" r="' + (w * .07).toFixed(1) + '" fill="' + G + '" stroke="#7A5210" stroke-width="4"/><circle cx="' + (Math.cos(T - .32) * r).toFixed(1) + '" cy="' + (Math.sin(T - .32) * r).toFixed(1) + '" r="' + (w * .07).toFixed(1) + '" fill="' + G + '" stroke="#7A5210" stroke-width="4"/>' + '<g class="psRunes">' + psRunes(r, 9) + '</g>';
  return '<g class="psL">' + band(arc(Math.PI / 2 + .05, T + 2 * Math.PI - .32)) + '<g class="psRunes">' + psRunes(r, 9).split('<path').filter((x, k) => k === 0 || k > 5).join('<path') + '</g></g><g class="psR">' + band(arc(T + .32, Math.PI / 2 - .05)) + '<g class="psRunes">' + psRunes(r, 9).split('<path').filter((x, k) => k <= 5).join('<path') + '</g></g>';
}
function psJug(id, h) { // plain gold jug, base centre 0,0, h tall
  h = h || 160; const G = "url(#" + id + ")", k = h / 160;
  return '<g transform="scale(' + k.toFixed(3) + ')"><path d="M42 -120 Q90 -120 84 -80 Q78 -50 44 -48" stroke="#7A5210" stroke-width="14" fill="none"/><path d="M42 -120 Q90 -120 84 -80 Q78 -50 44 -48" stroke="#F0C75A" stroke-width="7" fill="none"/><path d="M-30 -150 L30 -150 L24 -118 Q60 -90 56 -40 Q52 0 24 0 L-24 0 Q-52 0 -56 -40 Q-60 -90 -24 -118 Z" fill="' + G + '" stroke="#7A5210" stroke-width="5" stroke-linejoin="round"/><path d="M-30 -150 L-52 -164 L30 -150 Z" fill="' + G + '" stroke="#7A5210" stroke-width="4" stroke-linejoin="round"/><path d="M-50 -60 L50 -60 M-52 -40 L52 -40" stroke="#B07D22" stroke-width="4"/><path d="M-36 -100 Q-46 -60 -34 -20" stroke="#FFFFFF" stroke-width="6" fill="none" opacity=".5" stroke-linecap="round"/></g>';
}
function psCup(id, w) { // small gold cup, base centre 0,0
  w = w || 90; const G = "url(#" + id + ")", k = w / 90;
  return '<g transform="scale(' + k.toFixed(3) + ')"><path d="M-45 -70 L45 -70 Q40 -20 8 -16 L8 -6 L24 0 L-24 0 L-8 -6 L-8 -16 Q-40 -20 -45 -70 Z" fill="' + G + '" stroke="#7A5210" stroke-width="5" stroke-linejoin="round"/><ellipse cx="0" cy="-70" rx="45" ry="9" fill="#B07D22" stroke="#7A5210" stroke-width="4"/><path d="M-30 -58 Q-28 -36 -12 -28" stroke="#FFFFFF" stroke-width="5" fill="none" opacity=".5" stroke-linecap="round"/></g>';
}
function psTreasure(id, z) { // the group: dish behind, jug left, neck ring right, cup front; base centre 0,0, about 360*z wide
  z = z || 1;
  return '<g transform="scale(' + z + ')"><g transform="translate(10 -150)">' + psTray(id, 240) + '</g><g transform="translate(-120 0)">' + psJug(id, 170) + '</g><g transform="translate(120 -70)">' + psTorc(id, 150) + '</g><g transform="translate(20 0)">' + psCup(id, 84) + '</g></g>';
}
function psTreasureDots(z) { // the same group as dashed outlines (missing)
  z = z || 1; const st = 'fill="none" stroke="#F0C75A" stroke-width="6" stroke-dasharray="12 9" stroke-linecap="round"';
  return '<g transform="scale(' + z + ')"><ellipse cx="10" cy="-150" rx="120" ry="72" ' + st + '/><path d="M-150 -150 L-90 -150 L-96 -118 Q-60 -90 -64 -40 Q-68 0 -96 0 L-144 0 Q-172 0 -176 -40 Q-180 -90 -144 -118 Z" ' + st + '/><circle cx="120" cy="-70" r="65" ' + st + '/><path d="M-25 -70 L65 -70 Q60 -20 28 -16 L28 0 L12 0 L12 -16 Q-20 -20 -25 -70 Z" ' + st + '/></g>';
}
function psHen(id) { // cute gold hen with three chicks, base centre 0,0, about 300 wide (illustrates the nickname only)
  const G = "url(#" + id + ")";
  const chick = (x, s) => '<g transform="translate(' + x + ' 0) scale(' + s + ')"><ellipse cx="0" cy="-26" rx="26" ry="24" fill="' + G + '" stroke="#7A5210" stroke-width="4"/><circle cx="14" cy="-48" r="16" fill="' + G + '" stroke="#7A5210" stroke-width="4"/><circle cx="19" cy="-51" r="3.5" fill="#1B120C"/><path d="M29 -48 L40 -45 L29 -41 Z" fill="#E58A2B"/><path d="M-6 -2 L-6 6 M6 -2 L6 6" stroke="#E58A2B" stroke-width="4" stroke-linecap="round"/></g>';
  return '<g class="psHenBody"><path d="M-40 -120 Q-60 -150 -30 -160 Q-10 -190 10 -158 Q40 -170 32 -128 Z" fill="#E5534B" stroke="#8A2A22" stroke-width="4"/><ellipse cx="-20" cy="-60" rx="95" ry="72" fill="' + G + '" stroke="#7A5210" stroke-width="5"/><path d="M-115 -80 Q-150 -120 -120 -140 Q-110 -110 -95 -100 Z" fill="' + G + '" stroke="#7A5210" stroke-width="5"/><circle cx="40" cy="-118" r="44" fill="' + G + '" stroke="#7A5210" stroke-width="5"/><circle cx="54" cy="-124" r="7" fill="#1B120C"/><circle cx="56" cy="-127" r="2.5" fill="#FFFFFF"/><path d="M80 -122 L104 -114 L80 -104 Z" fill="#E58A2B" stroke="#9A5A14" stroke-width="3"/><path d="M74 -100 Q84 -84 72 -80 Q66 -90 70 -100 Z" fill="#E5534B"/><path d="M-60 -70 Q-20 -30 30 -60" stroke="#B07D22" stroke-width="5" fill="none"/><path d="M-20 10 L-20 -6 M10 10 L10 -6" stroke="#E58A2B" stroke-width="6" stroke-linecap="round"/></g>' +
    '<g class="psChicks">' + chick(-150, .85) + chick(120, .9) + chick(180, .75) + '</g>';
}

/* ---------- bmgold helpers (168.json): generic ancient gold jewellery, a museum storeroom and an online listing. No museum name or logo, no site brand, nobody's likeness. ---------- */
function bmGem(G, col, k) { // oval cameo-style gem in a gold setting, centre 0,0, about 80k wide
  return '<g transform="scale(' + (k || 1) + ')"><ellipse rx="40" ry="30" fill="url(#' + G + ')" stroke="#7A5210" stroke-width="4"/><ellipse rx="29" ry="20" fill="' + (col || "#C8402E") + '" stroke="#1B120C" stroke-opacity=".35" stroke-width="3"/><path d="M-8 10 Q-14 -2 -4 -10 Q8 -14 10 -2 Q6 6 -2 4" fill="none" stroke="#FFFFFF" stroke-opacity=".45" stroke-width="3"/><ellipse cx="-12" cy="-9" rx="8" ry="4" fill="#FFFFFF" opacity=".6"/></g>';
}
function bmRing(G, k, col) { // gold ring with a set stone, centre of the band 0,0, about 90k wide
  return '<g transform="scale(' + (k || 1) + ')"><ellipse cx="0" cy="10" rx="40" ry="26" fill="none" stroke="#7A5210" stroke-width="16"/><ellipse cx="0" cy="10" rx="40" ry="26" fill="none" stroke="url(#' + G + ')" stroke-width="10"/><path d="M-26 -6 Q0 -20 26 -6" stroke="#FFF6D0" stroke-width="3" fill="none" opacity=".8"/><g transform="translate(0 -22)">' + bmGem(G, col || "#2F6FB0", .48) + '</g></g>';
}
function bmEarring(G, k) { // gold crescent earring with a hook and three bead drops, hook top at about 0,-60k
  return '<g transform="scale(' + (k || 1) + ')"><path d="M0 -60 Q14 -60 12 -46 Q10 -36 0 -34" stroke="#7A5210" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-36 -30 Q0 40 36 -30 Q0 10 -36 -30 Z" fill="url(#' + G + ')" stroke="#7A5210" stroke-width="4" stroke-linejoin="round"/>' + [-22, 0, 22].map((x, i) => '<line x1="' + x + '" y1="' + (i === 1 ? 12 : -2) + '" x2="' + x + '" y2="' + (i === 1 ? 30 : 16) + '" stroke="#7A5210" stroke-width="3"/><circle cx="' + x + '" cy="' + (i === 1 ? 36 : 22) + '" r="7" fill="url(#' + G + ')" stroke="#7A5210" stroke-width="3"/>').join("") + '<circle cx="0" cy="-34" r="6" fill="url(#' + G + ')" stroke="#7A5210" stroke-width="3"/></g>';
}
function bmgChain(G, k) { // short gold chain necklace with a pendant, top ends at -90k,-40k and 90k,-40k
  let c = ''; for (let i = 0; i <= 14; i++) { const t = i / 14, x = -90 + 180 * t, y = -40 + 80 * Math.sin(Math.PI * t); c += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="7" fill="url(#' + G + ')" stroke="#7A5210" stroke-width="2.5"/>'; }
  return '<g transform="scale(' + (k || 1) + ')">' + c + '<path d="M-14 46 L14 46 L0 78 Z" fill="url(#' + G + ')" stroke="#7A5210" stroke-width="3" stroke-linejoin="round"/></g>';
}
function bmDots(w, h) { // dashed outline of a missing piece, centre 0,0
  return '<rect x="' + (-w / 2) + '" y="' + (-h / 2) + '" width="' + w + '" height="' + h + '" rx="' + Math.min(w, h) * .45 + '" fill="none" stroke="#FFE7A0" stroke-width="4" stroke-dasharray="9 7"/>';
}
function bmTray(w, h) { // navy velvet storeroom tray, centre 0,0
  return '<rect x="' + (-w / 2 - 10) + '" y="' + (-h / 2 - 10) + '" width="' + (w + 20) + '" height="' + (h + 20) + '" rx="16" fill="#8A6A44" stroke="#3A2A16" stroke-width="5"/><rect x="' + (-w / 2) + '" y="' + (-h / 2) + '" width="' + w + '" height="' + h + '" rx="10" fill="#22305A"/><rect x="' + (-w / 2) + '" y="' + (-h / 2) + '" width="' + w + '" height="' + h * .18 + '" rx="10" fill="#FFFFFF" opacity=".06"/>';
}
function bmPhone(w, h) { // generic smartphone, centre 0,0; class bmScr is the screen
  return '<rect x="' + (-w / 2) + '" y="' + (-h / 2) + '" width="' + w + '" height="' + h + '" rx="' + w * .14 + '" fill="#1B1E24" stroke="#5A606C" stroke-width="6"/><rect class="bmScr" x="' + (-w / 2 + 14) + '" y="' + (-h / 2 + 30) + '" width="' + (w - 28) + '" height="' + (h - 60) + '" rx="12" fill="#F4F6FA"/><rect x="-24" y="' + (-h / 2 + 11) + '" width="48" height="9" rx="4.5" fill="#2A2E36"/>';
}
function bmCabinet(w, rows, cols) { // storeroom cabinet of shallow drawers, bottom centre 0,0
  const dh = 70, h = rows * dh + 30; let d = '';
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const x = -w / 2 + 15 + c * (w - 30) / cols, y = -h + 15 + r * dh, dw = (w - 30) / cols - 10; d += '<rect x="' + x.toFixed(1) + '" y="' + y + '" width="' + dw.toFixed(1) + '" height="' + (dh - 10) + '" rx="6" fill="#A8845A" stroke="#4A3418" stroke-width="4"/><rect x="' + (x + dw / 2 - 22).toFixed(1) + '" y="' + (y + 24) + '" width="44" height="12" rx="6" fill="#4A3418"/>'; }
  return '<rect x="' + (-w / 2) + '" y="' + (-h) + '" width="' + w + '" height="' + h + '" rx="10" fill="#6A4E2E" stroke="#2A1A0A" stroke-width="6"/>' + d;
}
/* hatton helpers (173.json): faceless figure, blank headstone, gold jewellery heap, wheelie bin full of gold */
function htPerson(col, cap) { // faceless figure, feet at 0,0, about 200 tall; cap = flat cap
  return swPerson(col) + (cap ? '<path d="M-30 -186 Q0 -214 30 -186 L40 -182 L-30 -180Z" fill="#10131C"/>' : '');
}
function htStone(w, h, lit) { // blank rounded headstone, base centre 0,0
  return '<path d="M' + (-w / 2) + ' 0 L' + (-w / 2) + ' ' + (-h + w / 2) + ' A' + (w / 2) + ' ' + (w / 2) + ' 0 0 1 ' + (w / 2) + ' ' + (-h + w / 2) + ' L' + (w / 2) + ' 0Z" fill="' + (lit ? "#9AA3AE" : "#5C6470") + '" stroke="#262A32" stroke-width="6"/>' +
    '<path d="M' + (-w / 2 + 16) + ' ' + (-h + w / 2 + 10) + ' A' + (w / 2 - 16) + ' ' + (w / 2 - 16) + ' 0 0 1 ' + (w / 2 - 16) + ' ' + (-h + w / 2 + 10) + '" stroke="' + (lit ? "#C4CBD3" : "#78808C") + '" stroke-width="5" fill="none"/>';
}
function htLoot(g) { // a small heap of gold jewellery (chain, ring, pendant), centre 0,0, about 150 wide
  return '<path d="M-70 10 Q-40 -26 -6 4 Q24 30 60 -4" stroke="#7A5210" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M-70 10 Q-40 -26 -6 4 Q24 30 60 -4" stroke="url(#' + g + ')" stroke-width="7" fill="none" stroke-dasharray="6 5" stroke-linecap="round"/>' +
    '<ellipse cx="-34" cy="18" rx="24" ry="15" fill="none" stroke="#7A5210" stroke-width="12"/><ellipse cx="-34" cy="18" rx="24" ry="15" fill="none" stroke="url(#' + g + ')" stroke-width="7"/>' +
    '<path d="M36 6 l16 20 l-16 20 l-16 -20z" fill="url(#' + g + ')" stroke="#7A5210" stroke-width="4"/><circle cx="36" cy="26" r="5" fill="#E5534B"/>' +
    '<path d="M-6 -18 l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4z" fill="#FFFFFF"/>';
}
function htBin(g) { // wheelie bin stuffed with gold, base centre 0,0, about 150 wide, 210 tall
  return '<path d="M-70 -170 L70 -170 L58 -10 L-58 -10Z" fill="#2E4A3A" stroke="#14201A" stroke-width="6" stroke-linejoin="round"/><path d="M-62 -130 L62 -130 M-60 -90 L60 -90" stroke="#24392D" stroke-width="5"/>' +
    '<circle cx="-46" cy="-6" r="16" fill="#1A1C22" stroke="#4A4E58" stroke-width="5"/><circle cx="46" cy="-6" r="16" fill="#1A1C22" stroke="#4A4E58" stroke-width="5"/>' +
    '<g transform="translate(0 -176)"><ellipse rx="70" ry="22" fill="url(#' + g + ')" stroke="#7A5210" stroke-width="5"/>' + [[-40, -14], [0, -24], [36, -12], [-14, -4], [20, 0]].map(p => '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="13" fill="url(#' + g + ')" stroke="#7A5210" stroke-width="4"/>').join("") + '<rect x="-30" y="-44" width="44" height="22" rx="4" fill="url(#' + g + ')" stroke="#7A5210" stroke-width="4"/></g>' +
    '<path d="M-74 -190 L74 -196 L76 -184 L-72 -178Z" fill="#24392D" stroke="#14201A" stroke-width="5" transform="rotate(-24 -74 -184)"/>';
}

/* usmark helpers (174.json): usLogo is an invented maker's mark (a five-point star in a ring), never a real brand; usPlate is a gold clasp plate, centre 0,0, w by h, with an engraved karat on the left and a dashed empty box on the right (classes usk, usbox, uslogo, usq) */
function usStar(r) { let d = ""; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * .45 : r; d += (i ? "L" : "M") + (rr * Math.cos(a)).toFixed(1) + " " + (rr * Math.sin(a)).toFixed(1) + " "; } return d + "Z"; }
function usLogo(r, ink) { ink = ink || "#5E3F0A"; return '<circle r="' + r + '" fill="none" stroke="' + ink + '" stroke-width="' + (r * .14).toFixed(1) + '"/><path d="' + usStar(r * .66) + '" fill="' + ink + '"/>'; }
function usPlate(w, h, G, karat, logo, opt) { opt = opt || {}; const kh = h * .5, bx = w * .22, bw = w * .34, bh = h * .62;
  return '<rect x="' + (-w / 2 - 6) + '" y="' + (-h / 2 + 8) + '" width="' + (w + 12) + '" height="' + h + '" rx="' + (h * .22) + '" fill="#5E3F0A"/>' +
    '<rect x="' + (-w / 2) + '" y="' + (-h / 2) + '" width="' + w + '" height="' + h + '" rx="' + (h * .22) + '" fill="' + G + '" stroke="#7A5210" stroke-width="' + Math.max(3, h * .04).toFixed(1) + '"/>' +
    '<path d="M' + (-w / 2 + h * .25) + ' ' + (-h / 2 + h * .14) + ' L' + (w / 2 - h * .25) + ' ' + (-h / 2 + h * .14) + '" stroke="#FFFFFF" stroke-width="' + (h * .04).toFixed(1) + '" opacity=".55" stroke-linecap="round"/>' +
    (opt.hole === false ? '' : '<circle cx="' + (-w / 2 + h * .2) + '" cy="0" r="' + (h * .07) + '" fill="#2A1C0A" opacity=".8"/>') +
    '<g class="usk"><text x="' + (-w * .17) + '" y="' + (kh * .36) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + kh.toFixed(1) + '" fill="#5E3F0A" stroke="#FFE7A0" stroke-width="' + (kh * .03).toFixed(1) + '" paint-order="stroke">' + propEsc(karat || "") + '</text></g>' +
    '<g class="usbox"><rect x="' + (bx - bw / 2) + '" y="' + (-bh / 2) + '" width="' + bw + '" height="' + bh + '" rx="' + (h * .1) + '" fill="none" stroke="#7A5210" stroke-width="' + (h * .045).toFixed(1) + '" stroke-dasharray="' + (h * .1).toFixed(1) + ' ' + (h * .07).toFixed(1) + '"/></g>' +
    '<g class="uslogo" transform="translate(' + bx + ' 0)"' + (logo ? '' : ' opacity="0"') + '>' + usLogo(kh * .46) + '</g>' +
    '<g class="usq" transform="translate(' + bx + ' 0)" opacity="0"><text x="0" y="' + (kh * .36) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + kh.toFixed(1) + '" fill="#E5534B" stroke="#FFFFFF" stroke-width="' + (kh * .06).toFixed(1) + '" paint-order="stroke">?</text></g>';
}

/* rimet helpers (175.json): a GENERIC squat, wide two-handled gold cup on a long stem and a square green plinth with three small stars. Not a copy of any real trophy: no figure, no wings, no marks, no lettering.
   jrCup(fill, stroke, sw, opt): base centre 0,0, about 260 wide and 330 tall. opt.dash = dashed outline only; opt.stars = false hides the three stars; opt.plinth = false draws the cup without its plinth. */
function jrCupPath() { // bowl, handles and stem as one outline, base of stem at 0,-110
  return 'M-118 -318 L118 -318 Q116 -246 66 -214 Q34 -196 18 -186 L14 -150 Q34 -142 36 -122 L-36 -122 Q-34 -142 -14 -150 L-18 -186 Q-34 -196 -66 -214 Q-116 -246 -118 -318Z';
}
function jrHandles() { return 'M-112 -296 Q-176 -300 -170 -258 Q-164 -222 -96 -226 M112 -296 Q176 -300 170 -258 Q164 -222 96 -226'; }
function jrCup(fill, stroke, sw, opt) {
  opt = opt || {}; const dash = opt.dash ? ' stroke-dasharray="22 14"' : '', f = opt.dash ? 'none' : fill;
  const pl = opt.plinth === false ? '' : '<rect x="-84" y="-122" width="168" height="122" rx="8" fill="' + (opt.dash ? 'none' : '#1F7A4A') + '" stroke="' + (opt.dash ? stroke : '#0E3A22') + '" stroke-width="' + sw + '"' + dash + '/>' +
    (opt.dash ? '' : '<rect x="-84" y="-122" width="168" height="16" fill="#2E9A5E"/><rect x="-76" y="-18" width="152" height="10" fill="#165A36"/>') +
    (opt.stars === false || opt.dash ? '' : '<g class="jrstars">' + [-46, 0, 46].map((x, k) => '<path class="jrst' + k + '" transform="translate(' + x + ' -62)" d="' + usStar(17) + '" fill="#F0C75A" stroke="#7A5210" stroke-width="3"/>').join('') + '</g>');
  return pl + '<path d="' + jrHandles() + '" stroke="' + stroke + '" stroke-width="' + (opt.dash ? sw : sw + 14) + '" fill="none" stroke-linecap="round"' + dash + '/>' +
    (opt.dash ? '' : '<path d="' + jrHandles() + '" stroke="' + fill + '" stroke-width="14" fill="none" stroke-linecap="round"/>') +
    '<path d="' + jrCupPath() + '" fill="' + f + '" stroke="' + stroke + '" stroke-width="' + sw + '" stroke-linejoin="round"' + dash + '/>' +
    '<ellipse cx="0" cy="-318" rx="118" ry="20" fill="' + (opt.dash ? 'none' : '#7A5210') + '" stroke="' + stroke + '" stroke-width="' + sw + '"' + dash + '/>' +
    (opt.dash ? '' : '<path d="M-86 -292 Q-80 -244 -44 -222" stroke="#FFFBEA" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/><rect x="-22" y="-176" width="44" height="12" rx="6" fill="' + stroke + '" opacity=".5"/>');
}

/* pt800 helpers (181.json): a GENERIC openwork gold heart pendant drawn as a thick gold outline with spiral scrolls inside, and an oval tag stamped with a fineness number. Not a copy of any maker's piece or of any official hallmark: no ram's head, no maker's mark. ptHeartSvg(G, k): heart centred at 0,0, lobes top about -140k, tip +120k. ptTag(G, txt, w, h): oval tag centred at 0,0 */
function ptSpiral(cx, cy, R, turns, dir) { let d = ""; for (let i = 0; i <= 44; i++) { const u = i / 44, a = dir * u * turns * 2 * Math.PI, r = R * (.12 + .88 * u); d += (i ? "L" : "M") + (cx + r * Math.cos(a)).toFixed(1) + " " + (cy + r * Math.sin(a)).toFixed(1) + " "; } return d; }
function ptHeartPath(k) { const p = (x, y) => (x * k).toFixed(1) + " " + (y * k).toFixed(1); return "M" + p(0, 120) + " C" + p(-40, 84) + " " + p(-152, 22) + " " + p(-152, -50) + " C" + p(-152, -112) + " " + p(-102, -142) + " " + p(-62, -142) + " C" + p(-30, -142) + " " + p(-10, -122) + " " + p(0, -96) + " C" + p(10, -122) + " " + p(30, -142) + " " + p(62, -142) + " C" + p(102, -142) + " " + p(152, -112) + " " + p(152, -50) + " C" + p(152, 22) + " " + p(40, 84) + " " + p(0, 120) + " Z"; }
function ptHeartSvg(G, k) {
  k = k || 1;
  const sp = [[-84, -66, 30, 1.6, 1], [84, -66, 30, 1.6, -1], [-48, 4, 26, 1.5, -1], [48, 4, 26, 1.5, 1], [0, 58, 20, 1.4, 1], [-112, -14, 16, 1.2, 1], [112, -14, 16, 1.2, -1], [0, -54, 16, 1.2, -1]];
  const spd = sp.map(a => ptSpiral(a[0] * k, a[1] * k, a[2] * k, a[3], a[4])).join(" ");
  const beads = Array.from({ length: 22 }, (_, i) => { const u = i / 22, a = u * 2 * Math.PI; const x = 16 * Math.pow(Math.sin(a), 3), y = -(13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a)); return '<circle cx="' + (x * 6.1 * k).toFixed(1) + '" cy="' + ((y * 6.1 - 14) * k).toFixed(1) + '" r="' + (4.2 * k).toFixed(1) + '" fill="' + G + '" stroke="#5E3F0A" stroke-width="' + (1.6 * k).toFixed(1) + '"/>'; }).join("");
  return '<path d="' + ptHeartPath(k) + '" fill="#2A1C0A" fill-opacity=".55"/>' +
    '<path d="' + spd + '" fill="none" stroke="#5E3F0A" stroke-width="' + (9 * k).toFixed(1) + '" stroke-linecap="round"/><path d="' + spd + '" fill="none" stroke="' + G + '" stroke-width="' + (5 * k).toFixed(1) + '" stroke-linecap="round"/>' + beads +
    '<path d="' + ptHeartPath(k) + '" fill="none" stroke="#5E3F0A" stroke-width="' + (28 * k).toFixed(1) + '" stroke-linejoin="round"/><path d="' + ptHeartPath(k) + '" fill="none" stroke="' + G + '" stroke-width="' + (18 * k).toFixed(1) + '" stroke-linejoin="round"/>' +
    '<path d="M' + (-128 * k).toFixed(1) + ' ' + (-74 * k).toFixed(1) + ' Q' + (-124 * k).toFixed(1) + ' ' + (-128 * k).toFixed(1) + ' ' + (-66 * k).toFixed(1) + ' ' + (-132 * k).toFixed(1) + '" stroke="#FFFBEA" stroke-width="' + (7 * k).toFixed(1) + '" fill="none" stroke-linecap="round" opacity=".75"/>' +
    '<circle cx="0" cy="' + (-104 * k).toFixed(1) + '" r="' + (13 * k).toFixed(1) + '" fill="none" stroke="#5E3F0A" stroke-width="' + (12 * k).toFixed(1) + '"/><circle cx="0" cy="' + (-104 * k).toFixed(1) + '" r="' + (13 * k).toFixed(1) + '" fill="none" stroke="' + G + '" stroke-width="' + (7 * k).toFixed(1) + '"/>';
}
function ptTag(G, txt, w, h) {
  return '<ellipse cx="0" cy="' + (h * .06).toFixed(1) + '" rx="' + (w / 2 + 4) + '" ry="' + (h / 2 + 2) + '" fill="#5E3F0A"/><ellipse rx="' + (w / 2) + '" ry="' + (h / 2) + '" fill="' + G + '" stroke="#7A5210" stroke-width="' + Math.max(3, h * .05).toFixed(1) + '"/>' +
    '<path d="M' + (-w * .32).toFixed(1) + ' ' + (-h * .3).toFixed(1) + ' Q0 ' + (-h * .44).toFixed(1) + ' ' + (w * .32).toFixed(1) + ' ' + (-h * .3).toFixed(1) + '" stroke="#FFFFFF" stroke-width="' + (h * .05).toFixed(1) + '" fill="none" stroke-linecap="round" opacity=".55"/>' +
    '<text class="pttxt" x="0" y="' + (h * .22).toFixed(1) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + (h * .62).toFixed(1) + '" fill="#5E3F0A" stroke="#FFE7A0" stroke-width="' + (h * .015).toFixed(1) + '" letter-spacing="2">' + txt + '</text>';
}

/* fr375 helpers (200.json): a GENERIC plain gold band ring for the French 375 story (French customs, marking rules, 19 Nov 2024: "un bijou doit titrer 375 millièmes (9 carats) pour l'or"; customs history page, 5 Feb 2021: on 30 Dec 2004 "suppression de la distinction or et alliage d'or", 375 and 585 "peuvent bénéficier de l'appellation «or»"). frRing(G, k, lbl, dim): a flat band seen from above at a tilt, centred on 0,0, about 290 x 160 at k = 1, with its fineness lbl (default 375) stamped on the INSIDE of the back of the band (class frstamp), where real rings carry it; dim greys it out. No maker's mark, no eagle's head, no shop name, no flag. frTag(txt, sub, col): a white swing tag on a string, centred on its hole at 0,0. */
function frRing(G, k, lbl, dim) {
  k = k || 1; lbl = lbl == null ? "375" : lbl;
  const f = dim ? "#8A929C" : G, e = dim ? "#4E555E" : "#6E4A0E", in_ = dim ? "#6B737E" : "#A0701C", hi = dim ? .3 : .8;
  const Ro = 145, ro = 62, Ri = 115, ri = 44, h = 36;
  return '<g transform="scale(' + k + ')"' + (dim ? ' opacity=".6"' : '') + '>' +
    '<ellipse cx="8" cy="' + (h + 24) + '" rx="' + Ro + '" ry="' + (ro * .7) + '" fill="#0F1A30" opacity=".35"/>' +
    '<path d="M' + (-Ri) + ' 0 A' + Ri + ' ' + ri + ' 0 0 1 ' + Ri + ' 0 L' + Ri + ' ' + h + ' A' + Ri + ' ' + ri + ' 0 0 0 ' + (-Ri) + ' ' + h + ' Z" fill="' + in_ + '" stroke="' + e + '" stroke-width="3"/>' +
    '<path d="M' + (-Ri + 20) + ' ' + (-ri * .55 + h * .85) + ' Q0 ' + (-ri + h * .8) + ' ' + (Ri - 20) + ' ' + (-ri * .55 + h * .85) + '" stroke="#5E3F0A" stroke-width="3" fill="none" opacity=".35"/>' +
    (lbl ? '<g class="frstamp"><text y="' + (-ri + h * .78).toFixed(1) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="27" fill="' + (dim ? "#3A3F46" : "#3E2A06") + '" letter-spacing="1">' + lbl + '</text></g>' : '') +
    '<path fill-rule="evenodd" d="M' + (-Ro) + ' 0 A' + Ro + ' ' + ro + ' 0 1 0 ' + Ro + ' 0 A' + Ro + ' ' + ro + ' 0 1 0 ' + (-Ro) + ' 0 Z M' + (-Ri) + ' 0 A' + Ri + ' ' + ri + ' 0 1 0 ' + Ri + ' 0 A' + Ri + ' ' + ri + ' 0 1 0 ' + (-Ri) + ' 0 Z" fill="' + f + '" stroke="' + e + '" stroke-width="4"/>' +
    '<path d="M' + (-Ro) + ' 0 A' + Ro + ' ' + ro + ' 0 0 0 ' + Ro + ' 0 L' + Ro + ' ' + h + ' A' + Ro + ' ' + ro + ' 0 0 1 ' + (-Ro) + ' ' + h + ' Z" fill="' + f + '" stroke="' + e + '" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="M' + (-Ro + 18) + ' ' + (h * .55 + 18) + ' Q0 ' + (ro + h * .55 + 4) + ' ' + (Ro - 30) + ' ' + (h * .55 + 22) + '" stroke="#FFFBEA" stroke-width="7" fill="none" stroke-linecap="round" opacity="' + hi + '"/>' +
    '<path d="M' + (-Ro + 26) + ' -24 Q-60 ' + (-ro - 4) + ' 30 ' + (-ro + 2) + '" stroke="#FFFBEA" stroke-width="6" fill="none" stroke-linecap="round" opacity="' + (hi * .8) + '"/></g>';
}
function frTag(txt, sub, col) {
  col = col || "#1F3A68";
  return '<path d="M0 0 L0 -40" stroke="#F7F1E3" stroke-width="4"/><g transform="translate(0 0)"><path d="M-70 14 L-44 -8 L70 -8 L70 96 L-70 96 Z" fill="#0F1A30" opacity=".35" transform="translate(6 8)"/>' +
    '<path d="M-70 14 L-44 -8 L70 -8 L70 96 L-70 96 Z" fill="#FBF7EE" stroke="#1B120C" stroke-width="5" stroke-linejoin="round"/><circle cx="-44" cy="10" r="8" fill="#1B2A4A" stroke="#1B120C" stroke-width="3"/>' +
    '<text x="6" y="' + (sub ? 56 : 68) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + (String(txt).length > 4 ? 28 : 52) + '" fill="' + col + '">' + txt + '</text>' +
    (sub ? '<text x="6" y="84" text-anchor="middle" font-family="Inter" font-weight="800" font-size="20" fill="#5A6478">' + sub + '</text>' : '') + '</g>';
}
/* k875 helpers (191.json): a GENERIC plain gold bangle for the 875 story (Bullion By Post: "875 gold is a gold alloy of 87.5%, and more commonly referred to as 21 carat gold"; Hallmarking Act 1973 Sch. 2 and the Birmingham Assay Office list UK gold standards 375, 585, 750, 916, 990, 999). k8Bangle(G, k, lbl, dim): a thick round bangle seen at a slight tilt, centred at 0,0, about 300 x 190 at k = 1, with one small dark plate stamped lbl (default 875) at the front (class k8plate); dim greys it out. No maker's mark, no town mark, no shop name. */
function k8Bangle(G, k, lbl, dim) {
  k = k || 1; lbl = lbl == null ? "875" : lbl;
  const f = dim ? "#8A929C" : G, e = dim ? "#4E555E" : "#5E3F0A", r = dim ? "#6B737E" : "#7A5210";
  return '<g transform="scale(' + k + ')"' + (dim ? ' opacity=".55"' : '') + '><ellipse cx="6" cy="16" rx="150" ry="92" fill="none" stroke="#0F1A30" stroke-width="40" opacity=".35"/>' +
    '<ellipse cx="0" cy="0" rx="150" ry="92" fill="none" stroke="' + e + '" stroke-width="46"/><ellipse cx="0" cy="0" rx="150" ry="92" fill="none" stroke="' + f + '" stroke-width="36"/>' +
    '<ellipse cx="0" cy="-6" rx="150" ry="88" fill="none" stroke="' + r + '" stroke-width="3" opacity=".6"/>' +
    '<path d="M-118 -52 Q-60 -92 20 -92" stroke="#FFFBEA" stroke-width="8" fill="none" stroke-linecap="round" opacity="' + (dim ? .3 : .75) + '"/>' +
    (lbl ? '<g class="k8plate" transform="translate(0 92)"><rect x="-34" y="-15" width="68" height="30" rx="6" fill="#22170A" stroke="#FFE7A0" stroke-width="2"/><text y="9" text-anchor="middle" font-family="Inter" font-weight="900" font-size="22" fill="#FFE27A">' + lbl + '</text></g>' : '') + '</g>';
}
/* uk15 helpers (189.json): GENERIC old British gold marks for the 15 and 12 carat story (Assay Office London history of hallmarking: 1854 "9, 12, and 15 carat gold were introduced, indicated by marks denoting their actual fineness"; 1932 "the 15 and 12 carat standards for gold were cancelled, and substitute for one of 14 carats"; vintagewatchstraps: "15/.625, 12/.5 and 9/.375", "14/.585"). u15Tile(G, a, b, w, h): a dark punch with a gold number a and an optional smaller fineness b, centred at 0,0. u15Brooch(G, k): a plain gold bar brooch, centred at 0,0, about 300 x 80 at k = 1, with two tiny punches 15 and .625 at its right end (class u15bm). No town mark, no date letter, no maker's mark, no crown. */
function u15Tile(G, a, b, w, h) {
  w = w || 150; h = h || 120;
  const big = b ? h * .46 : h * .62, y1 = b ? -h * .04 : h * .21;
  return '<rect x="' + (-w / 2 - 5) + '" y="' + (-h / 2 - 5) + '" width="' + (w + 10) + '" height="' + (h + 10) + '" rx="18" fill="#5E3F0A"/>' +
    '<rect x="' + (-w / 2) + '" y="' + (-h / 2) + '" width="' + w + '" height="' + h + '" rx="14" fill="#22170A" stroke="#FFE7A0" stroke-width="3"/>' +
    '<text y="' + y1.toFixed(1) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + big.toFixed(1) + '" fill="' + G + '" stroke="#5E3F0A" stroke-width="2">' + a + '</text>' +
    (b ? '<text y="' + (h * .36).toFixed(1) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + (h * .27).toFixed(1) + '" fill="#FFE7A0">' + b + '</text>' : '');
}
function u15Brooch(G, k) {
  k = k || 1;
  return '<g transform="scale(' + k + ')"><path d="M-150 6 L150 6" stroke="#7A5210" stroke-width="8" stroke-linecap="round" transform="translate(6 10)" opacity=".5"/>' +
    '<rect x="-154" y="-30" width="308" height="60" rx="30" fill="#5E3F0A"/><rect x="-150" y="-26" width="300" height="52" rx="26" fill="' + G + '" stroke="#7A5210" stroke-width="5"/>' +
    '<path d="M-130 -14 Q0 -24 130 -14" stroke="#FFFBEA" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>' +
    '<ellipse cx="-40" cy="0" rx="46" ry="40" fill="#5E3F0A"/><ellipse cx="-40" cy="0" rx="42" ry="36" fill="' + G + '" stroke="#7A5210" stroke-width="4"/>' +
    [0, 72, 144, 216, 288].map(a => '<ellipse cx="' + (-40 + 18 * Math.cos(a * Math.PI / 180)).toFixed(1) + '" cy="' + (18 * Math.sin(a * Math.PI / 180)).toFixed(1) + '" rx="11" ry="11" fill="none" stroke="#B07D22" stroke-width="4"/>').join("") +
    '<circle cx="-40" cy="0" r="7" fill="#B07D22"/>' +
    '<g class="u15bm"><rect x="36" y="-14" width="40" height="28" rx="5" fill="#22170A" stroke="#FFE7A0" stroke-width="2"/><text x="56" y="8" text-anchor="middle" font-family="Inter" font-weight="900" font-size="20" fill="#FFE27A">15</text>' +
    '<rect x="82" y="-14" width="56" height="28" rx="5" fill="#22170A" stroke="#FFE7A0" stroke-width="2"/><text x="110" y="8" text-anchor="middle" font-family="Inter" font-weight="900" font-size="18" fill="#FFE27A">.625</text></g></g>';
}
/* dutyhead helpers (182.json): GENERIC old British gold marks for the duty mark story. dhProfile: a plain head in profile (no crown, no likeness of any monarch), facing left at 0,0, about 64 x 84. dhMark(G, k, fx): that profile raised in gold in a dark oval punch, fx = 1 faces left, -1 faces right. dhCrownPunch(G, k): a plain five-point crown in a dark shaped punch. dhNumPunch(G, num, k): a number in a dark rectangular punch. dhLocket(G, k): a plain oval gold locket on a bail, centred at 0,0, about 240 x 300 at k = 1. dhReceipt(k): a white receipt slip with a red PAID stamp (class dhstamp). No town mark, no date letter, no maker's mark. */
function dhProfile() {
  return "M8 -42 C-8 -44 -22 -32 -23 -17 L-30 -4 L-22 0 L-24 7 L-20 10 L-22 16 C-19 23 -11 23 -6 25 L-9 42 L19 42 C14 31 17 22 23 14 C31 3 31 -22 23 -33 C19 -39 14 -42 8 -42 Z";
}
function dhMark(G, k, fx) {
  k = k || 1; fx = fx == null ? 1 : fx;
  return '<g transform="scale(' + k + ')"><ellipse rx="47" ry="58" fill="#5E3F0A"/><ellipse rx="43" ry="54" fill="#22170A" stroke="#FFE7A0" stroke-width="3"/>' +
    '<g class="dhface" transform="scale(' + fx + ' 1)"><path d="' + dhProfile() + '" fill="' + G + '" stroke="#5E3F0A" stroke-width="3" stroke-linejoin="round"/>' +
    '<path d="M19 -30 C27 -20 27 -2 20 10" stroke="#FFFBEA" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/><circle cx="-12" cy="-16" r="2.6" fill="#5E3F0A"/>' +
    '<path d="M22 6 L34 16 L27 19 Z" fill="' + G + '" stroke="#5E3F0A" stroke-width="2.5" stroke-linejoin="round"/></g></g>';
}
function dhCrownPath() { return "M-30 18 L-34 -16 L-17 0 L0 -24 L17 0 L34 -16 L30 18 Z"; }
function dhCrownPunch(G, k) {
  k = k || 1;
  return '<g transform="scale(' + k + ')"><path d="M-50 -46 L50 -46 L50 30 Q50 52 0 56 Q-50 52 -50 30 Z" fill="#5E3F0A"/><path d="M-45 -41 L45 -41 L45 28 Q45 47 0 51 Q-45 47 -45 28 Z" fill="#22170A" stroke="#FFE7A0" stroke-width="3"/>' +
    '<path d="' + dhCrownPath() + '" fill="' + G + '" stroke="#5E3F0A" stroke-width="3" stroke-linejoin="round"/><rect x="-31" y="16" width="62" height="12" rx="3" fill="' + G + '" stroke="#5E3F0A" stroke-width="3"/>' +
    [-34, 0, 34].map(x => '<circle cx="' + x + '" cy="' + (x ? -20 : -28) + '" r="5" fill="' + G + '" stroke="#5E3F0A" stroke-width="2.5"/>').join("") + '</g>';
}
function dhNumPunch(G, num, k) {
  k = k || 1;
  return '<g transform="scale(' + k + ')"><rect x="-50" y="-46" width="100" height="102" rx="14" fill="#5E3F0A"/><rect x="-45" y="-41" width="90" height="92" rx="11" fill="#22170A" stroke="#FFE7A0" stroke-width="3"/>' +
    '<text y="26" text-anchor="middle" font-family="Inter" font-weight="900" font-size="64" fill="' + G + '" stroke="#5E3F0A" stroke-width="2.5">' + num + '</text></g>';
}
function dhLocket(G, k) {
  k = k || 1;
  return '<g transform="scale(' + k + ')"><circle cx="0" cy="-168" r="20" fill="none" stroke="#5E3F0A" stroke-width="16"/><circle cx="0" cy="-168" r="20" fill="none" stroke="' + G + '" stroke-width="9"/>' +
    '<rect x="-16" y="-156" width="32" height="20" rx="6" fill="' + G + '" stroke="#5E3F0A" stroke-width="5"/>' +
    '<ellipse cx="6" cy="8" rx="122" ry="152" fill="#5E3F0A"/><ellipse rx="120" ry="150" fill="' + G + '" stroke="#7A5210" stroke-width="7"/>' +
    '<ellipse rx="92" ry="120" fill="none" stroke="#B07D22" stroke-width="6"/><ellipse rx="82" ry="110" fill="none" stroke="#FFE9A8" stroke-width="3" opacity=".7"/>' +
    '<path d="M-84 -76 Q-70 -128 -18 -138" stroke="#FFFBEA" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/>' +
    '<path d="M-40 -20 Q0 -60 40 -20 Q0 20 -40 -20 Z" fill="none" stroke="#B07D22" stroke-width="5"/><circle cx="0" cy="-20" r="9" fill="#B07D22"/></g>';
}
function dhReceipt(k) {
  k = k || 1;
  return '<g transform="scale(' + k + ')"><rect x="-84" y="-102" width="180" height="222" rx="6" fill="#0F1A30" opacity=".5"/>' +
    '<rect x="-90" y="-110" width="180" height="222" rx="6" fill="#FBF7EE" stroke="#1B120C" stroke-width="5"/>' +
    '<text y="-66" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#1B120C">RECEIPT</text>' +
    [-36, -12, 12].map(y => '<rect x="-64" y="' + y + '" width="' + (y === 12 ? 80 : 128) + '" height="10" rx="5" fill="#B8BEC8"/>').join("") +
    '<g class="dhstamp"><rect x="-74" y="34" width="148" height="58" rx="8" fill="none" stroke="#D63A32" stroke-width="7" transform="rotate(-10 0 63)"/><text y="82" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" fill="#D63A32" transform="rotate(-10 0 63)" letter-spacing="3">PAID</text></g></g>';
}

/* cairo2011 helpers (183.json): GENERIC drawings for the 2011 Cairo museum story. No real likeness, no inscriptions, no museum numbers, no mask, no coffin, two dot eyes at most.
   ckKingParts(): a plain young king standing on a small papyrus skiff, striped headcloth, plain tall cap, kilt, one arm raised with a short harpoon. Base centre 0,0 (boat bottom), about 330 wide and 400 tall.
   ckKing(G, o): o.dash = dashed outline only; o.top = solid below y -215, dashed above (parts missing; needs o.id for clip ids); o.cut = cut-away: brown wood inside a thick gold skin.
   ckGoddess(G, o): a plain goddess lifting a small king above her head, base 0,0, about 200 wide and 440 tall; o.dash = dashed outline.
   ckStone(): a plain grey limestone standing figure holding an offering table, base 0,0, about 150 x 300. */
function ckKingParts() {
  return {
    boat: "M-165 -62 Q-128 -22 0 -20 Q128 -22 165 -62 Q156 -8 112 0 L-112 0 Q-156 -8 -165 -62 Z",
    legs: "M-28 -36 L-24 -152 L-4 -152 L-8 -36 Z M8 -36 L10 -152 L30 -152 L40 -36 Z",
    kilt: "M-36 -214 L36 -214 L48 -146 L-48 -146 Z",
    body: "M-32 -292 L32 -292 L26 -214 L-26 -214 Z",
    armR: "M24 -288 L60 -352 L74 -344 L40 -280 Z",
    armL: "M-26 -286 L-74 -246 L-64 -234 L-20 -270 Z",
    harpoon: "M128 -390 L-128 -300 L-124 -290 L132 -380 Z M128 -390 L150 -404 L140 -380 Z",
    head: "M-24 -318 A24 26 0 1 0 24 -318 A24 26 0 1 0 -24 -318 Z",
    cloth: "M-32 -322 Q-32 -360 0 -362 Q32 -360 32 -322 L42 -278 L24 -282 L20 -312 L-20 -312 L-24 -282 L-42 -278 Z",
    cap: "M-20 -356 L-15 -400 L15 -400 L20 -356 Z"
  };
}
function ckKing(G, o) {
  o = o || {}; const P = ckKingParts(), order = ["harpoon", "boat", "legs", "kilt", "body", "armR", "armL", "head", "cloth", "cap"];
  const stripes = '<path d="M-30 -340 L30 -340 M-34 -300 L-22 -300 M22 -300 L34 -300 M-38 -288 L-24 -288 M24 -288 L38 -288" stroke="#7A5210" stroke-width="4" fill="none"/>';
  const reeds = '<path d="M-150 -46 L-110 -16 M-130 -54 L-92 -18 M150 -46 L110 -16 M130 -54 L92 -18" stroke="#7A5210" stroke-width="4" fill="none"/>';
  const eyes = '<circle cx="-9" cy="-320" r="4" fill="#3A2408"/><circle cx="9" cy="-320" r="4" fill="#3A2408"/>';
  const solid = () => order.map(k => '<path d="' + P[k] + '" fill="' + (k === "boat" ? "#8A5A2E" : "url(#" + G + ")") + '" stroke="' + (k === "boat" ? "#4A2E14" : "#7A5210") + '" stroke-width="5" stroke-linejoin="round"/>').join("") + reeds + stripes + eyes +
    '<path d="M-150 -52 Q0 -14 150 -52" stroke="#F0C75A" stroke-width="6" fill="none"/>';
  const dash = (col) => order.map(k => '<path d="' + P[k] + '" fill="none" stroke="' + (col || "#F0C75A") + '" stroke-width="6" stroke-dasharray="14 10" stroke-linejoin="round"/>').join("");
  if (o.dash) return dash(o.col);
  if (o.cut) return order.map(k => '<path d="' + P[k] + '" fill="none" stroke="#5E3F0A" stroke-width="34" stroke-linejoin="round"/>').join("") +
    order.map(k => '<path d="' + P[k] + '" fill="none" stroke="#F0C75A" stroke-width="26" stroke-linejoin="round"/>').join("") +
    order.map(k => '<path d="' + P[k] + '" fill="#8A5A32" stroke="none"/>').join("") +
    '<path d="M-20 -280 Q-6 -250 -18 -220 M10 -276 Q22 -246 12 -222 M-14 -200 Q-2 -176 -12 -156 M-90 -44 Q0 -30 90 -44 M-16 -130 Q-12 -90 -18 -50 M20 -130 Q24 -90 30 -50" stroke="#5A3A1E" stroke-width="4" fill="none" opacity=".7"/>';
  if (o.top) { const id = o.id || "ck"; return '<defs><clipPath id="' + id + 'b"><rect x="-300" y="-215" width="600" height="300"/></clipPath><clipPath id="' + id + 't"><rect x="-300" y="-500" width="600" height="285"/></clipPath></defs><g clip-path="url(#' + id + 'b)">' + solid() + '</g><g clip-path="url(#' + id + 't)">' + dash() + '</g>'; }
  return solid();
}
function ckGoddess(G, o) {
  o = o || {};
  const P = ["M-40 -250 L40 -250 L62 0 L-62 0 Z", "M-34 -250 L-58 -340 L-44 -346 L-20 -262 Z M34 -250 L58 -340 L44 -346 L20 -262 Z", "M-22 -276 A22 24 0 1 0 22 -276 A22 24 0 1 0 -22 -276 Z", "M-30 -280 Q-30 -312 0 -314 Q30 -312 30 -280 L34 -236 L-34 -236 Z",
    "M-70 -348 L70 -348 L70 -360 L-70 -360 Z", "M-14 -360 L-12 -404 L12 -404 L14 -360 Z M-20 -404 L20 -404 L16 -440 L-16 -440 Z M-26 -440 A26 22 0 0 1 26 -440 Z"];
  if (o.dash) return P.map(d => '<path d="' + d + '" fill="none" stroke="#F0C75A" stroke-width="6" stroke-dasharray="14 10" stroke-linejoin="round"/>').join("");
  return P.map((d, k) => '<path d="' + d + '" fill="' + (k === 3 ? "#3A2A1A" : "url(#" + G + ")") + '" stroke="#7A5210" stroke-width="5" stroke-linejoin="round"/>').join("") +
    '<circle cx="-8" cy="-276" r="3.5" fill="#3A2408"/><circle cx="8" cy="-276" r="3.5" fill="#3A2408"/><path d="M-40 -200 L40 -200 M-46 -140 L46 -140 M-52 -80 L52 -80" stroke="#7A5210" stroke-width="4" opacity=".6"/>';
}
function ckStone() {
  const f = "#CFC8B8", st = "#6E685C";
  return '<rect x="-70" y="-30" width="140" height="30" rx="4" fill="#B8B0A0" stroke="' + st + '" stroke-width="5"/>' +
    '<path d="M-30 -30 L-26 -150 L26 -150 L30 -30 Z" fill="' + f + '" stroke="' + st + '" stroke-width="5"/><path d="M-30 -150 L30 -150 L24 -220 L-24 -220 Z" fill="' + f + '" stroke="' + st + '" stroke-width="5"/>' +
    '<path d="M-60 -176 L60 -176 L60 -160 L-60 -160 Z" fill="#BDB5A4" stroke="' + st + '" stroke-width="5"/><path d="M-20 -242 A20 22 0 1 0 20 -242 A20 22 0 1 0 -20 -242 Z" fill="' + f + '" stroke="' + st + '" stroke-width="5"/>' +
    '<path d="M-16 -262 L-12 -300 L12 -300 L16 -262 Z" fill="' + f + '" stroke="' + st + '" stroke-width="5"/><circle cx="-7" cy="-244" r="3" fill="' + st + '"/><circle cx="7" cy="-244" r="3" fill="' + st + '"/>';
}
/* tiara1896 helpers (185.json): a GENERIC drawing of a dome-shaped gold tiara like the Tiara of Saitaphernes (Guinness: "a large gold helmet weighing more than 800 g"), bought by the Louvre in 1896 and made in Odessa by Israel Rouchomovsky. No photograph, no copied frieze: plain bands, tiny abstract figures, a bead rim, a row of abstract inscription ticks (class stins), a small knob on top. Base centre at 0,0, about 300 wide and 330 tall at k=1. */
function stTiara(G, k, id) {
  k = k || 1; id = id || "st";
  const dome = "M-150 0 L-150 -50 Q-152 -200 -78 -272 Q0 -336 78 -272 Q152 -200 150 -50 L150 0 Z";
  const fig = (x, y, s) => '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')"><circle cx="0" cy="-34" r="7" fill="#8A5E12"/><path d="M-8 -26 L8 -26 L10 0 L-10 0 Z" fill="#8A5E12"/><path d="M-8 -20 L-18 -6 M8 -20 L18 -8" stroke="#8A5E12" stroke-width="4" stroke-linecap="round"/></g>';
  return '<g transform="scale(' + k + ')"><defs><clipPath id="' + id + 'c"><path d="' + dome + '"/></clipPath></defs>' +
    '<ellipse cx="0" cy="6" rx="168" ry="26" fill="#000000" opacity=".3"/>' +
    '<path d="' + dome + '" fill="' + G + '" stroke="#7A5210" stroke-width="7" stroke-linejoin="round"/>' +
    '<g clip-path="url(#' + id + 'c)">' +
    [-58, -132, -200, -252].map(y => '<rect x="-160" y="' + (y - 7) + '" width="320" height="14" fill="#B07D22" opacity=".85"/><path d="M-160 ' + (y - 7) + ' L160 ' + (y - 7) + '" stroke="#FFF0B8" stroke-width="3" opacity=".7"/>').join("") +
    [-120, -80, -40, 0, 40, 80, 120].map((x, i) => fig(x, -70, .9 + (i % 2) * .08)).join("") +
    [-96, -48, 0, 48, 96].map(x => fig(x, -142, .8)).join("") +
    Array.from({ length: 11 }, (_, i) => '<path d="M' + (-110 + i * 22) + ' -214 Q' + (-99 + i * 22) + ' -232 ' + (-88 + i * 22) + ' -214" fill="none" stroke="#8A5E12" stroke-width="4"/>').join("") +
    '<rect x="-60" y="-340" width="26" height="340" fill="#FFFBEA" opacity=".35" transform="skewX(-14)"/></g>' +
    '<g class="stins">' + Array.from({ length: 16 }, (_, i) => '<path d="M' + (-120 + i * 16) + ' -30 l0 -12 m-4 0 l8 0" stroke="#5E3F0A" stroke-width="3" stroke-linecap="round"/>').join("") + '</g>' +
    Array.from({ length: 19 }, (_, i) => '<circle cx="' + (-144 + i * 16) + '" cy="-6" r="6" fill="#FFE7A0" stroke="#7A5210" stroke-width="2.5"/>').join("") +
    '<path d="M-150 0 Q0 24 150 0" fill="none" stroke="#7A5210" stroke-width="7"/>' +
    '<circle cx="0" cy="-322" r="20" fill="' + G + '" stroke="#7A5210" stroke-width="6"/><path d="M-8 -322 Q0 -336 8 -322 Q0 -312 -4 -322" fill="none" stroke="#7A5210" stroke-width="4"/></g>';
}

/* tolosa helpers (192.json, the Gold of Tolosa, 106 to 105 BC; Wikipedia Gold of Tolosa and Caepio (consul 106 BC), History of War Siege of Tolosa, Classical Wisdom). GENERIC drawings only: an ox cart of plain gold bars, a generic consul (laurel, red cloak, two dot eyes, no real portrait), round shields and plain standards (no legion numbers, no real insignia), a cracked stone tablet, a small sailing boat. No people fighting, no bodies, no blood, no weapons. */
function tlBar(G, x, y, w, h) { // a plain gold bar, bottom centre x,y
  return '<path d="M' + (x - w / 2) + ' ' + y + ' L' + (x - w / 2 + w * .16) + ' ' + (y - h) + ' L' + (x + w / 2 - w * .16) + ' ' + (y - h) + ' L' + (x + w / 2) + ' ' + y + ' Z" fill="' + G + '" stroke="#7A5210" stroke-width="3" stroke-linejoin="round"/>' +
    '<path d="M' + (x - w / 2 + w * .22) + ' ' + (y - h + 4) + ' L' + (x + w / 2 - w * .26) + ' ' + (y - h + 4) + '" stroke="#FFF6D0" stroke-width="3" stroke-linecap="round" opacity=".8"/>';
}
function tlWagon(G, pre, ox) { // ox cart facing right, ground line y 0 under the wheels, about 420 wide; bars in rows with classes pre+"b0".."b2", cloth cover pre+"cov" (hidden)
  pre = pre || "tw";
  const rows = [[-130, -88, -46, -4, 38], [-109, -67, -25, 17], [-88, -46, -4]];
  const bars = rows.map((r, k) => '<g class="' + pre + 'b' + k + '">' + r.map(x => tlBar(G, x, -112 - k * 22, 40, 22)).join("") + '</g>').join("");
  const wheel = (cx) => '<g class="' + pre + 'wh"><circle cx="' + cx + '" cy="-38" r="38" fill="#6A4422" stroke="#2E1A0C" stroke-width="6"/><circle cx="' + cx + '" cy="-38" r="26" fill="none" stroke="#2E1A0C" stroke-width="4"/>' +
    [0, 45, 90, 135].map(a => '<path d="M' + (cx + 26 * Math.cos(a * Math.PI / 180)).toFixed(1) + ' ' + (-38 + 26 * Math.sin(a * Math.PI / 180)).toFixed(1) + ' L' + (cx - 26 * Math.cos(a * Math.PI / 180)).toFixed(1) + ' ' + (-38 - 26 * Math.sin(a * Math.PI / 180)).toFixed(1) + '" stroke="#2E1A0C" stroke-width="5"/>').join("") +
    '<circle cx="' + cx + '" cy="-38" r="8" fill="#C9A24B" stroke="#2E1A0C" stroke-width="3"/></g>';
  const oxSvg = ox === false ? "" : '<g class="' + pre + 'ox">' +
    [[160, 1], [176, -1], [214, 1], [230, -1]].map(([x, s]) => '<path d="M' + x + ' -60 L' + (x + 3 * s) + ' -4" stroke="#4A2E16" stroke-width="12" stroke-linecap="round"/>').join("") +
    '<ellipse cx="196" cy="-80" rx="60" ry="34" fill="#A8764A" stroke="#4A2E16" stroke-width="5"/><ellipse cx="190" cy="-68" rx="36" ry="14" fill="#C9986A" opacity=".7"/>' +
    '<path d="M138 -86 Q124 -70 130 -52" stroke="#4A2E16" stroke-width="6" fill="none" stroke-linecap="round"/>' +
    '<ellipse cx="258" cy="-96" rx="26" ry="22" fill="#A8764A" stroke="#4A2E16" stroke-width="5"/><ellipse cx="272" cy="-86" rx="14" ry="10" fill="#D8AE86" stroke="#4A2E16" stroke-width="3"/>' +
    '<path d="M244 -112 Q232 -132 246 -140 M268 -114 Q282 -134 270 -142" stroke="#F4EAD2" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="262" cy="-100" r="4" fill="#1B120C"/>' +
    '<path d="M222 -112 L222 -62" stroke="#5A3A1C" stroke-width="8" stroke-linecap="round"/></g>';
  return oxSvg +
    '<path d="M60 -88 L222 -92" stroke="#5A3A1C" stroke-width="9" stroke-linecap="round"/>' +
    '<rect x="-166" y="-116" width="232" height="44" rx="6" fill="#8A5A2E" stroke="#3E2410" stroke-width="5"/>' +
    [-130, -80, -30, 20].map(x => '<path d="M' + x + ' -114 L' + x + ' -74" stroke="#5E3A1A" stroke-width="3" opacity=".6"/>').join("") +
    bars + wheel(-112) + wheel(22) +
    '<g class="' + pre + 'cov" opacity="0"><path d="M-170 -114 Q-120 -150 -50 -140 Q10 -152 70 -114 L60 -100 Q0 -118 -60 -108 Q-120 -118 -160 -100 Z" fill="#E8D8B0" stroke="#8A7650" stroke-width="4"/><path d="M-100 -138 Q-90 -124 -96 -110 M-20 -140 Q-10 -126 -18 -112" stroke="#B8A47A" stroke-width="3" fill="none"/></g>';
}
function tlTablet(w, h, lines, pre) { // cracked stone tablet, centre 0,0; lines: [[text, size, fill, cls]]
  pre = pre || "tt";
  let y = -h / 2 + 18;
  const gap = (h - 36) / (lines.length || 1);
  return '<rect x="' + (-w / 2 + 8) + '" y="' + (-h / 2 + 10) + '" width="' + w + '" height="' + h + '" rx="16" fill="#4A4436" opacity=".45"/>' +
    '<rect x="' + (-w / 2) + '" y="' + (-h / 2) + '" width="' + w + '" height="' + h + '" rx="16" fill="#CFC6B0" stroke="#6E6654" stroke-width="6"/>' +
    '<rect x="' + (-w / 2 + 14) + '" y="' + (-h / 2 + 14) + '" width="' + (w - 28) + '" height="' + (h - 28) + '" rx="10" fill="none" stroke="#A89E86" stroke-width="3"/>' +
    '<path d="M' + (w / 2 - 20) + ' ' + (-h / 2) + ' L' + (w / 2 - 32) + ' ' + (-h / 2 + 22) + ' L' + (w / 2 - 22) + ' ' + (-h / 2 + 36) + ' L' + (w / 2 - 36) + ' ' + (-h / 2 + 54) + '" stroke="#6E6654" stroke-width="4" fill="none" stroke-linejoin="round"/>' +
    lines.map(([t, sz, f, cls], k) => '<text class="' + (cls || "") + '" x="0" y="' + (-h / 2 + 18 + gap * (k + .5) + sz * .35).toFixed(1) + '" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-weight="800" font-size="' + sz + '" fill="' + (f || "#4A4030") + '" letter-spacing="3">' + t + '</text>').join("");
}
function tlConsul(s) { // generic Roman consul, feet at 0,0, about 240 tall: laurel ring, red cloak, white tunic, two dot eyes
  s = s || 1;
  return '<g transform="scale(' + s + ')"><path d="M-22 -4 L-20 -70 M22 -4 L20 -70" stroke="#6E4A2A" stroke-width="12" stroke-linecap="round"/>' +
    '<ellipse cx="-24" cy="-2" rx="16" ry="7" fill="#5A3A1C"/><ellipse cx="24" cy="-2" rx="16" ry="7" fill="#5A3A1C"/>' +
    '<path d="M-50 -150 Q-64 -100 -40 -64 L40 -64 Q64 -100 50 -150 Q0 -176 -50 -150 Z" fill="#F4EEE0" stroke="#8A8270" stroke-width="4"/>' +
    '<path d="M-52 -156 Q-78 -100 -56 -56 L-30 -60 Q-44 -110 -20 -156 Z" fill="#B3262A" stroke="#6A1014" stroke-width="4"/>' +
    '<path d="M44 -160 Q60 -120 50 -76" stroke="#B3262A" stroke-width="14" fill="none" stroke-linecap="round"/>' +
    '<circle cx="0" cy="-196" r="36" fill="#E8B48A" stroke="#8A5A3A" stroke-width="4"/>' +
    '<circle cx="-12" cy="-198" r="4.5" fill="#1B120C"/><circle cx="12" cy="-198" r="4.5" fill="#1B120C"/>' +
    '<path d="M-34 -212 Q0 -236 34 -212" stroke="#3E7A34" stroke-width="9" fill="none" stroke-linecap="round"/>' +
    [-28, -16, -4, 8, 20].map((x, k) => '<ellipse cx="' + x + '" cy="' + (-220 - (k === 2 ? 6 : 3)) + '" rx="7" ry="4" fill="#5AA24A" transform="rotate(' + (-30 + k * 15) + ' ' + x + ' -222)"/>').join("") +
    '</g>';
}
function tlShield(r, rot) { // round shield, centre 0,0
  return '<g transform="rotate(' + (rot || 0) + ')"><circle r="' + r + '" fill="#A82A26" stroke="#4A1210" stroke-width="' + (r * .12).toFixed(1) + '"/><circle r="' + (r * .72) + '" fill="none" stroke="#E8C766" stroke-width="' + (r * .07).toFixed(1) + '"/><circle r="' + (r * .22) + '" fill="#E8C766" stroke="#7A5210" stroke-width="3"/></g>';
}
function tlStandard(rot) { // a plain standard (pole, crossbar, cloth, a simple bird-shaped finial), foot at 0,0, about 220 tall; broken at a tilt
  return '<g transform="rotate(' + (rot || 0) + ')"><path d="M0 0 L0 -200" stroke="#5A3A1C" stroke-width="9" stroke-linecap="round"/><path d="M-44 -170 L44 -170" stroke="#5A3A1C" stroke-width="7" stroke-linecap="round"/>' +
    '<path d="M-40 -168 L40 -168 L40 -108 L0 -118 L-40 -108 Z" fill="#B3262A" stroke="#6A1014" stroke-width="4"/>' +
    '<path d="M-22 -214 Q0 -232 22 -214 L10 -208 L0 -220 L-10 -208 Z" fill="#E8C766" stroke="#7A5210" stroke-width="3"/></g>';
}
function tlBoat() { // small sailing boat facing right, waterline centre 0,0, about 200 wide
  return '<path d="M-96 -6 L96 -6 L70 26 L-74 26 Z" fill="#7A4A26" stroke="#2E1A0E" stroke-width="5" stroke-linejoin="round"/><path d="M0 -6 L0 -150" stroke="#3E2410" stroke-width="7"/>' +
    '<path d="M6 -144 Q70 -90 60 -20 L6 -20 Z" fill="#F4EEE0" stroke="#8A8270" stroke-width="4"/><path d="M-6 -130 Q-50 -80 -44 -20 L-6 -20 Z" fill="#E8DCC0" stroke="#8A8270" stroke-width="4"/>';
}

/* ---------- yakgold (194.json): 15 March 2018, a cargo plane's door flew open on take-off from Yakutsk and gold bars fell out. Generic drawings only: a plain grey four-engine cargo plane with no airline name, no logo and no registration; plain gold bars with no refiner's stamp; no police insignia ---------- */
function drRing(G, r, w, op) { // a plain gold baby ring seen at an angle, centred on 0,0, r = outer half width, w = band width (198.json dol ring)
  const ry = r * .62;
  return '<g' + (op != null ? ' opacity="' + op + '"' : '') + '><ellipse rx="' + r + '" ry="' + ry + '" fill="none" stroke="#5E3F0A" stroke-width="' + (w + 10) + '"/><ellipse rx="' + r + '" ry="' + ry + '" fill="none" stroke="' + G + '" stroke-width="' + w + '"/>' +
    '<path d="M' + (-r * .86) + ' ' + (ry * .44) + ' Q0 ' + (ry * 1.18) + ' ' + (r * .86) + ' ' + (ry * .44) + '" fill="none" stroke="#8A5E12" stroke-width="' + (w * .32) + '" opacity=".55" stroke-linecap="round"/>' +
    '<path d="M' + (-r * .82) + ' ' + (-ry * .5) + ' Q' + (-r * .3) + ' ' + (-ry * 1.08) + ' ' + (r * .32) + ' ' + (-ry * 1.02) + '" fill="none" stroke="#FFFFFF" stroke-width="' + (w * .26) + '" opacity=".7" stroke-linecap="round"/></g>';
}
function drCake(k) { // a plain birthday cake with a blue numeral 1 candle; <g class="drflame"> is the flame (198.json)
  return '<g transform="scale(' + (k || 1) + ')"><ellipse cx="0" cy="62" rx="120" ry="16" fill="#1B120C" opacity=".3"/><rect x="-100" y="-36" width="200" height="96" rx="16" fill="#FFF2E0" stroke="#2A2118" stroke-width="6"/>' +
    '<path d="M-100 -12 Q-84 14 -66 -8 Q-50 16 -33 -8 Q-16 16 0 -8 Q16 16 33 -8 Q50 16 66 -8 Q84 14 100 -12 L100 -20 Q100 -36 84 -36 L-84 -36 Q-100 -36 -100 -20 Z" fill="#F4A6B8" stroke="#2A2118" stroke-width="5" stroke-linejoin="round"/>' +
    '<circle cx="-60" cy="26" r="7" fill="#E5534B"/><circle cx="0" cy="34" r="7" fill="#2FA36B"/><circle cx="60" cy="26" r="7" fill="#3A7BD5"/>' +
    '<text x="0" y="-44" text-anchor="middle" font-family="Inter" font-weight="900" font-size="96" fill="#3A7BD5" stroke="#1F3A68" stroke-width="5" paint-order="stroke">1</text>' +
    '<g class="drflame"><path d="M0 -168 Q16 -146 10 -132 Q0 -122 -10 -132 Q-16 -146 0 -168 Z" fill="#FFB020" stroke="#C2410C" stroke-width="3"/><path d="M0 -152 Q6 -142 3 -136 Q0 -132 -3 -136 Q-6 -142 0 -152 Z" fill="#FFF2B0"/></g></g>';
}
function drBox(G, k) { // a small red ring box with a gold ring sitting in it (198.json)
  return '<g transform="scale(' + (k || 1) + ')"><rect x="-56" y="-6" width="112" height="60" rx="10" fill="#B3261E" stroke="#5A1410" stroke-width="5"/><rect x="-44" y="-2" width="88" height="20" rx="8" fill="#7A1A14"/>' +
    '<g transform="translate(0 -12)">' + drRing(G, 30, 11) + '</g></g>';
}
function gbBrick(G, w, txt) { // 3D gold brick, front face centred on 0,0, about w wide; <g class="gblead"> is the grey worthless body that leaves only the corners gold (196.json)
  w = w || 200; const h = w * .45, d = w * .2, e = w * .16, c = w * .17, cy = c * .8, a = -w / 2, b = w / 2, t = -h / 2, u = h / 2, sw = Math.max(2, w * .018).toFixed(1);
  const P = (pts) => pts.map(p => p[0].toFixed(1) + " " + p[1].toFixed(1)).join(" L");
  const L = "#8C9098", LT = "#A8ACB4", LS = "#6E727A";
  return '<g>' +
    '<path d="M' + P([[a, t], [b, t], [b + d, t - e], [a + d, t - e]]) + 'Z" fill="#FFE9A8" stroke="#8A5E12" stroke-width="' + sw + '" stroke-linejoin="round"/>' +
    '<path d="M' + P([[b, t], [b + d, t - e], [b + d, u - e], [b, u]]) + 'Z" fill="#B07D22" stroke="#8A5E12" stroke-width="' + sw + '" stroke-linejoin="round"/>' +
    '<path d="M' + P([[a, t], [b, t], [b, u], [a, u]]) + 'Z" fill="' + G + '" stroke="#8A5E12" stroke-width="' + sw + '" stroke-linejoin="round"/>' +
    '<path d="M' + (a + w * .1).toFixed(1) + ' ' + (t + h * .2).toFixed(1) + ' L' + (b - w * .3).toFixed(1) + ' ' + (t + h * .2).toFixed(1) + '" stroke="#FFF6D0" stroke-width="' + (w * .03).toFixed(1) + '" stroke-linecap="round" opacity=".8"/>' +
    '<g class="gblead" opacity="0">' +
    '<path d="M' + P([[a + c, t], [b - c, t], [b - c + d, t - e], [a + c + d, t - e]]) + 'Z" fill="' + LT + '"/>' +
    '<path d="M' + P([[b, t + cy], [b + d, t - e + cy], [b + d, u - e - cy], [b, u - cy]]) + 'Z" fill="' + LS + '"/>' +
    '<path d="M' + P([[a + c, t], [b - c, t], [b, t + cy], [b, u - cy], [b - c, u], [a + c, u], [a, u - cy], [a, t + cy]]) + 'Z" fill="' + L + '" stroke="#5A5E66" stroke-width="' + sw + '" stroke-linejoin="round"/>' +
    [[-.25, -.1], [.05, .15], [.28, -.18], [-.05, -.22]].map(([x, y]) => '<circle cx="' + (x * w).toFixed(1) + '" cy="' + (y * h * 1.6).toFixed(1) + '" r="' + (w * .018).toFixed(1) + '" fill="#6E727A"/>').join("") + '</g>' +
    (txt ? '<text x="0" y="' + (h * .14).toFixed(1) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + (w * .15).toFixed(1) + '" fill="#6A4A0E" class="gbtxt">' + txt + '</text>' : '') + '</g>';
}
function ykBar(G, w, lit) { // plain gold bar seen from the side, centre 0,0, about w wide
  w = w || 60; const h = w * .42;
  return '<g>' + (lit ? '<ellipse rx="' + (w * .9) + '" ry="' + (w * .6) + '" fill="#FFE27A" opacity=".22"/>' : '') +
    '<path d="M' + (-w / 2) + ' ' + (h / 2) + ' L' + (w / 2) + ' ' + (h / 2) + ' L' + (w * .36) + ' ' + (-h / 2) + ' L' + (-w * .36) + ' ' + (-h / 2) + 'Z" fill="' + G + '" stroke="#8A5E12" stroke-width="' + Math.max(2, w * .05).toFixed(1) + '" stroke-linejoin="round"/>' +
    '<path d="M' + (-w * .3) + ' ' + (-h * .28) + ' L' + (w * .2) + ' ' + (-h * .28) + '" stroke="#FFF6D0" stroke-width="' + Math.max(2, w * .06).toFixed(1) + '" stroke-linecap="round" opacity=".85"/></g>';
}
function ykPlane(s) { // generic high-wing four-engine cargo plane, side view facing right, centre 0,0, about 460 wide at s=1; the rear cargo door is <g class="ykhatch"> hinged at (-96, 34)
  s = s || 1;
  return '<g transform="scale(' + s + ')">' +
    '<path d="M-210 -8 L-250 -120 L-214 -120 L-150 -26 Z" fill="#B8C2CE" stroke="#3A4656" stroke-width="6" stroke-linejoin="round"/>' +
    '<path d="M-236 -40 L-150 -40 L-150 -22 L-226 -26 Z" fill="#A8B2BE" stroke="#3A4656" stroke-width="5" stroke-linejoin="round"/>' +
    '<g class="ykhatch"><path d="M-170 30 L-96 34 L-96 44 L-172 40 Z" fill="#8A96A6" stroke="#3A4656" stroke-width="5" stroke-linejoin="round"/></g>' +
    '<path d="M-220 -14 Q-200 -40 -120 -38 L170 -38 Q222 -36 238 -6 Q246 14 228 30 Q214 40 170 40 L-96 40 L-170 30 Q-214 16 -220 -14 Z" fill="#D8DEE6" stroke="#3A4656" stroke-width="6" stroke-linejoin="round"/>' +
    '<path d="M-190 4 L200 4" stroke="#1F3A68" stroke-width="8" opacity=".85"/>' +
    '<path d="M196 -26 Q222 -24 232 -8 L204 -8 Z" fill="#2A3A52"/>' +
    Array.from({ length: 7 }, (_, k) => '<circle cx="' + (-70 + k * 34) + '" cy="-16" r="5" fill="#4A5A72"/>').join("") +
    '<path d="M-60 -44 L120 -44 L110 -52 L-50 -52 Z" fill="#9AA6B6" stroke="#3A4656" stroke-width="5" stroke-linejoin="round"/>' +
    [-30, 20, 70, 110].map((x, k) => '<g transform="translate(' + x + ' -40)"><rect x="-8" y="-2" width="' + (44 - k * 3) + '" height="20" rx="9" fill="#7A8698" stroke="#3A4656" stroke-width="4"/><path d="M' + (38 - k * 3) + ' -12 L' + (38 - k * 3) + ' 30" stroke="#3A4656" stroke-width="4" opacity=".6"/></g>').join("") +
    '<path d="M40 40 L40 58" stroke="#3A4656" stroke-width="6"/><circle cx="40" cy="62" r="9" fill="#2A2E36"/><path d="M-60 40 L-60 58" stroke="#3A4656" stroke-width="6"/><circle cx="-60" cy="62" r="9" fill="#2A2E36"/>' +
    '</g>';
}
/* ---------- viking (193.json): the Herefordshire Viking-era hoard, found 2 June 2015. Generic drawings only: no real faces, no police insignia, no court crest, no real coin designs copied (the two-kings coin is a simple two-figure drawing) ---------- */
function vkRing(G, s) { // thick gold ring with a dark inlaid band, centre 0,0, about 150 wide at s=1
  s = s || 1;
  return '<g transform="scale(' + s + ')"><ellipse rx="66" ry="58" fill="none" stroke="#6A4410" stroke-width="32"/><ellipse rx="66" ry="58" fill="none" stroke="' + G + '" stroke-width="26"/>' +
    '<ellipse rx="66" ry="58" fill="none" stroke="#2A1C10" stroke-width="7" stroke-dasharray="7 9" opacity=".75"/>' +
    '<path d="M-52 -44 A66 58 0 0 1 10 -66" stroke="#FFF6D0" stroke-width="6" fill="none" stroke-linecap="round" opacity=".85"/></g>';
}
function vkBracelet(G, s) { // open gold arm ring with a dragon's head at each end, centre 0,0, about 170 wide
  s = s || 1;
  const head = (x, f) => '<g transform="translate(' + x + ' 26) scale(' + f + ' 1)"><path d="M-14 -10 L20 6 L6 30 L-16 14 Z" fill="' + G + '" stroke="#6A4410" stroke-width="4" stroke-linejoin="round"/><circle cx="2" cy="8" r="4" fill="#2A1C10"/><path d="M10 22 L22 30" stroke="#6A4410" stroke-width="4" stroke-linecap="round"/></g>';
  return '<g transform="scale(' + s + ')"><path d="M-66 22 A74 62 0 1 1 66 22" stroke="#6A4410" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M-66 22 A74 62 0 1 1 66 22" stroke="' + G + '" stroke-width="18" fill="none" stroke-linecap="round"/>' +
    '<path d="M-66 22 A74 62 0 1 1 66 22" stroke="#8A5E12" stroke-width="3" fill="none" stroke-dasharray="3 12" opacity=".8"/>' + head(-66, -1) + head(66, 1) + '</g>';
}
function vkIngot(s) { // plain silver ingot, centre 0,0, about 150 wide
  s = s || 1;
  return '<g transform="scale(' + s + ')"><path d="M-74 18 L-60 -20 L60 -20 L74 18 Z" fill="#C9D0D8" stroke="#4E5662" stroke-width="5" stroke-linejoin="round"/><path d="M-74 18 L74 18 L70 30 L-70 30 Z" fill="#8E97A4" stroke="#4E5662" stroke-width="5" stroke-linejoin="round"/><path d="M-50 -12 L40 -12" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".8"/></g>';
}
function vkPendant(G, s) { // clear rock crystal ball in a gold mount with a loop, centre 0,0
  s = s || 1;
  return '<g transform="scale(' + s + ')"><circle cy="-58" r="12" fill="none" stroke="' + G + '" stroke-width="7"/><circle r="46" fill="#DDF2FA" opacity=".92" stroke="' + G + '" stroke-width="9"/>' +
    '<path d="M-46 0 L46 0 M0 -46 L0 46" stroke="' + G + '" stroke-width="6"/><ellipse cx="-16" cy="-18" rx="12" ry="8" fill="#FFFFFF" opacity=".9"/></g>';
}
function vkCoin(r, face, lit) { // silver penny, centre 0,0, radius r; face "two" draws two crowned seated figures side by side
  const f = lit ? "#E6EAEE" : "#9AA2AC", e = lit ? "#5E6670" : "#4A5058";
  let h = '<circle r="' + r + '" fill="' + f + '" stroke="' + e + '" stroke-width="' + (r * .09).toFixed(1) + '"/><circle r="' + (r * .8).toFixed(1) + '" fill="none" stroke="' + e + '" stroke-width="' + (r * .035).toFixed(1) + '" stroke-dasharray="' + (r * .06).toFixed(1) + ' ' + (r * .06).toFixed(1) + '" opacity=".8"/>';
  if (face === "two") {
    const k = r / 100, fig = (x, cls) => '<g class="' + cls + '" transform="translate(' + (x * k).toFixed(1) + ' 0) scale(' + k.toFixed(3) + ')"><circle cy="-30" r="15" fill="' + e + '"/><path d="M-14 -46 L-14 -58 L-7 -50 L0 -60 L7 -50 L14 -58 L14 -46 Z" fill="' + e + '"/><path d="M-20 -12 L20 -12 L26 40 L-26 40 Z" fill="' + e + '"/><path d="M-30 40 L30 40" stroke="' + e + '" stroke-width="6"/></g>';
    h += fig(-30, "vkkA") + fig(30, "vkkB") + '<path d="M' + (-58 * k).toFixed(1) + ' ' + (54 * k).toFixed(1) + ' L' + (58 * k).toFixed(1) + ' ' + (54 * k).toFixed(1) + '" stroke="' + e + '" stroke-width="' + (5 * k).toFixed(1) + '"/>';
  } else {
    h += '<path d="M0 ' + (-r * .45).toFixed(1) + ' L0 ' + (r * .45).toFixed(1) + ' M' + (-r * .45).toFixed(1) + ' 0 L' + (r * .45).toFixed(1) + ' 0" stroke="' + e + '" stroke-width="' + (r * .1).toFixed(1) + '" stroke-linecap="round"/>';
  }
  return h + '<path d="M' + (-r * .6).toFixed(1) + ' ' + (-r * .5).toFixed(1) + ' A' + (r * .78).toFixed(1) + ' ' + (r * .78).toFixed(1) + ' 0 0 1 ' + (-r * .05).toFixed(1) + ' ' + (-r * .78).toFixed(1) + '" stroke="#FFFFFF" stroke-width="' + (r * .06).toFixed(1) + '" fill="none" stroke-linecap="round" opacity=".7"/>';
}
function vkDigger(col, hat) { // generic metal detectorist, feet at 0,0, about 250 tall, facing right; detector in a class "vkdet" group pivoting at the hand (26,-120)
  return '<path d="M-14 -6 L-12 -86 M14 -6 L12 -86" stroke="#3A3E48" stroke-width="16" stroke-linecap="round"/><ellipse cx="-16" cy="-2" rx="18" ry="8" fill="#4A3020"/><ellipse cx="18" cy="-2" rx="18" ry="8" fill="#4A3020"/>' +
    '<path d="M-34 -170 Q-40 -120 -28 -82 L28 -82 Q40 -120 34 -170 Q0 -186 -34 -170 Z" fill="' + col + '" stroke="#1E2228" stroke-width="4"/>' +
    '<circle cx="0" cy="-204" r="30" fill="#E8B48A" stroke="#8A5A3A" stroke-width="4"/><circle cx="8" cy="-206" r="4" fill="#1B120C"/><circle cx="20" cy="-206" r="4" fill="#1B120C"/>' +
    '<path d="M-31 -212 Q0 -250 31 -212 Z" fill="' + hat + '" stroke="#1E2228" stroke-width="4"/><circle cy="-240" r="8" fill="' + hat + '"/>' +
    '<g class="vkdet"><path d="M26 -124 L96 -8" stroke="#2A2E36" stroke-width="8" stroke-linecap="round"/><rect x="36" y="-112" width="22" height="14" rx="4" fill="#E5534B" transform="rotate(58 47 -105)"/><ellipse cx="104" cy="0" rx="34" ry="9" fill="#2A2E36"/><ellipse cx="104" cy="-2" rx="24" ry="5" fill="#5A606C"/></g>' +
    '<path d="M24 -160 Q40 -140 26 -124" stroke="' + col + '" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="26" cy="-124" r="9" fill="#E8B48A" stroke="#8A5A3A" stroke-width="3"/>';
}
function vkHoardPic(G, w, h) { // the hoard in a freshly dug hole, as a photo; centre 0,0, size w x h
  const sx = w / 400, sy = h / 300;
  return '<g transform="scale(' + sx.toFixed(3) + ' ' + sy.toFixed(3) + ')"><rect x="-200" y="-150" width="400" height="300" fill="#6E8A46"/><path d="M-200 -150 L200 -150 L200 -90 Q0 -110 -200 -90 Z" fill="#8AA85A"/>' +
    '<ellipse cx="0" cy="30" rx="170" ry="100" fill="#7A5230"/><ellipse cx="0" cy="40" rx="130" ry="70" fill="#3A2414"/>' +
    [[-70, 50], [-30, 70], [20, 64], [60, 44], [-50, 20], [40, 80], [0, 40], [80, 70], [-90, 70]].map(([x, y]) => '<g transform="translate(' + x + ' ' + y + ')">' + vkCoin(14, "", true) + '</g>').join("") +
    '<g transform="translate(-20 10) scale(.45)">' + vkRing(G) + '</g><g transform="translate(60 0) scale(.42)">' + vkBracelet(G) + '</g><g transform="translate(-86 0) scale(.3)">' + vkIngot() + '</g></g>';
}
function cyCrate(w, lab, lit) { // 1930s wooden bullion box, front face centred on 0,0, about w wide; lab: stencil text (GOLD)
  w = w || 120; const h = w * .68, sw = Math.max(2, w * .035).toFixed(1), a = -w / 2, t = -h / 2, d = w * .16;
  return '<g>' + (lit ? '<ellipse rx="' + (w * .85) + '" ry="' + (w * .6) + '" fill="#FFE27A" opacity=".25"/>' : '') +
    '<path d="M' + a + ' ' + t + ' L' + (a + d) + ' ' + (t - d * .7) + ' L' + (-a + d) + ' ' + (t - d * .7) + ' L' + (-a) + ' ' + t + 'Z" fill="#C89A5A" stroke="#4A2E14" stroke-width="' + sw + '" stroke-linejoin="round"/>' +
    '<path d="M' + (-a) + ' ' + t + ' L' + (-a + d) + ' ' + (t - d * .7) + ' L' + (-a + d) + ' ' + (-t - d * .7) + ' L' + (-a) + ' ' + (-t) + 'Z" fill="#7A5230" stroke="#4A2E14" stroke-width="' + sw + '" stroke-linejoin="round"/>' +
    '<rect x="' + a + '" y="' + t + '" width="' + w + '" height="' + h + '" fill="#A8743C" stroke="#4A2E14" stroke-width="' + sw + '"/>' +
    [1, 2].map(k => '<path d="M' + a + ' ' + (t + h * k / 3).toFixed(1) + ' L' + (-a) + ' ' + (t + h * k / 3).toFixed(1) + '" stroke="#6A4420" stroke-width="' + (w * .02).toFixed(1) + '"/>').join("") +
    '<rect x="' + (a + w * .06) + '" y="' + t + '" width="' + (w * .07) + '" height="' + h + '" fill="#3A3E46"/><rect x="' + (-a - w * .13) + '" y="' + t + '" width="' + (w * .07) + '" height="' + h + '" fill="#3A3E46"/>' +
    (lab ? '<text x="0" y="' + (h * .12).toFixed(1) + '" text-anchor="middle" font-family="Inter" font-weight="900" font-size="' + (w * .24).toFixed(1) + '" fill="#2A1A0A" letter-spacing="' + (w * .02).toFixed(1) + '">' + lab + '</text>' : '') + '</g>';
}
function cyKey(col, w) { // old strongroom key, horizontal, bow on the left, centre 0,0, about w wide
  w = w || 200; const c = col || "#9AA2AE", k = w / 200, sw = (4 * k).toFixed(1);
  return '<g transform="scale(' + k.toFixed(3) + ')"><circle cx="-66" cy="0" r="34" fill="none" stroke="' + c + '" stroke-width="18"/><circle cx="-66" cy="0" r="34" fill="none" stroke="#2A2E36" stroke-width="3" opacity=".6"/>' +
    '<rect x="-34" y="-8" width="130" height="16" rx="6" fill="' + c + '" stroke="#2A2E36" stroke-width="' + (4).toFixed(1) + '"/>' +
    '<path d="M60 8 L60 34 L74 34 L74 20 L84 20 L84 38 L98 38 L98 8 Z" fill="' + c + '" stroke="#2A2E36" stroke-width="4" stroke-linejoin="round"/></g>';
}
function cyPlane(s) { // generic 1930s four-engine biplane airliner, side view facing right, centre 0,0, about 440 wide at s=1. No airline name or logo
  s = s || 1;
  return '<g transform="scale(' + s + ')">' +
    '<path d="M-200 -10 L-232 -96 L-200 -96 L-150 -20 Z" fill="#C9CFD8" stroke="#2A3444" stroke-width="6" stroke-linejoin="round"/>' +
    '<path d="M-150 -86 L210 -86 L214 -74 L-150 -74 Z" fill="#B8C0CC" stroke="#2A3444" stroke-width="5" stroke-linejoin="round"/>' +
    [-100, 0, 110].map(x => '<path d="M' + x + ' -74 L' + (x + 10) + ' -20" stroke="#2A3444" stroke-width="5"/>').join("") +
    '<path d="M-214 -10 Q-190 -34 -110 -34 L160 -34 Q214 -32 226 -6 Q232 14 214 24 L-120 24 Q-200 18 -214 -10 Z" fill="#E4E8EE" stroke="#2A3444" stroke-width="6" stroke-linejoin="round"/>' +
    [-60, -20, 20, 60, 100].map(x => '<rect x="' + x + '" y="-24" width="24" height="18" rx="4" fill="#2A3A52"/>').join("") +
    '<path d="M-120 10 L220 10" stroke="#1F3A68" stroke-width="7" opacity=".8"/>' +
    '<path d="M-130 -4 L200 -4 L204 8 L-130 8 Z" fill="#B8C0CC" stroke="#2A3444" stroke-width="5" stroke-linejoin="round"/>' +
    [-40, 140].map(x => '<g transform="translate(' + x + ' -46)"><rect x="-26" y="-12" width="56" height="24" rx="12" fill="#8A94A2" stroke="#2A3444" stroke-width="4"/><ellipse class="cyprop" cx="34" cy="0" rx="4" ry="30" fill="#C9CFD8" opacity=".6"/></g>').join("") +
    '<path d="M-10 24 L-20 60 M40 24 L30 60" stroke="#2A3444" stroke-width="6"/><circle cx="-20" cy="66" r="14" fill="#1B1E24"/><circle cx="30" cy="66" r="14" fill="#1B1E24"/>' +
    '<circle cx="-196" cy="30" r="8" fill="#1B1E24"/></g>';
}
/* ---------- phiale (201.json): the Sicilian gold phiale seized in New York in 1995. Archaeology, 'The Phiale of Achyris' (1998): 'Three rings of 36 acorns and a fourth, inside, of beechnuts. Alternating with the acorns in the outermost ring are bees'; 'Diameter 23 cm, height 4 cm, weight 982 grams'; 'Gold, 99 percent pure'. Generic drawings: no real form layout, no agency seal or logo ---------- */
function phAcorn(a) { // one acorn pointing up (outwards when rotated), base at 0,0, about a tall
  return '<g class="phac"><ellipse cx="0" cy="' + (-a * .42).toFixed(1) + '" rx="' + (a * .3).toFixed(1) + '" ry="' + (a * .4).toFixed(1) + '" fill="#FFE9A8" stroke="#8A5E12" stroke-width="' + (a * .07).toFixed(1) + '"/>' +
    '<path d="M' + (-a * .34).toFixed(1) + ' ' + (-a * .02).toFixed(1) + ' Q0 ' + (a * .24).toFixed(1) + ' ' + (a * .34).toFixed(1) + ' ' + (-a * .02).toFixed(1) + ' Q0 ' + (-a * .2).toFixed(1) + ' ' + (-a * .34).toFixed(1) + ' ' + (-a * .02).toFixed(1) + 'Z" fill="#C8952E" stroke="#8A5E12" stroke-width="' + (a * .06).toFixed(1) + '"/></g>';
}
function phBee(a) { // a small bee, head outwards, centre 0,0, about a long
  return '<g class="phbee"><ellipse cx="' + (-a * .22).toFixed(1) + '" cy="' + (-a * .05).toFixed(1) + '" rx="' + (a * .22).toFixed(1) + '" ry="' + (a * .12).toFixed(1) + '" fill="#FFFFFF" opacity=".75" transform="rotate(-35)"/><ellipse cx="' + (a * .22).toFixed(1) + '" cy="' + (-a * .05).toFixed(1) + '" rx="' + (a * .22).toFixed(1) + '" ry="' + (a * .12).toFixed(1) + '" fill="#FFFFFF" opacity=".75" transform="rotate(35)"/>' +
    '<ellipse cx="0" cy="' + (a * .12).toFixed(1) + '" rx="' + (a * .17).toFixed(1) + '" ry="' + (a * .32).toFixed(1) + '" fill="#E0A83A" stroke="#5E3F0A" stroke-width="' + (a * .06).toFixed(1) + '"/>' +
    [0, 1].map(k => '<path d="M' + (-a * .16).toFixed(1) + ' ' + (a * (.08 + k * .16)).toFixed(1) + ' L' + (a * .16).toFixed(1) + ' ' + (a * (.08 + k * .16)).toFixed(1) + '" stroke="#5E3F0A" stroke-width="' + (a * .07).toFixed(1) + '"/>').join("") +
    '<circle cx="0" cy="' + (-a * .28).toFixed(1) + '" r="' + (a * .12).toFixed(1) + '" fill="#8A5E12"/></g>';
}
function phBowl(G, r) { // the phiale seen from above, centre 0,0, radius r: rim, three rings of acorns (bees between the outer ones), a ring of beechnuts and the central boss
  r = r || 200; const sw = Math.max(2, r * .018).toFixed(1);
  const ring = (rad, n, a, bees, off) => Array.from({ length: n }, (_, k) => { const ang = (k + (off || 0)) * 360 / n; return '<g transform="rotate(' + ang.toFixed(2) + ') translate(0 ' + (-rad).toFixed(1) + ')">' + phAcorn(a) + '</g>' + (bees ? '<g transform="rotate(' + (ang + 180 / n).toFixed(2) + ') translate(0 ' + (-rad + a * .4).toFixed(1) + ')">' + phBee(a * .9) + '</g>' : ''); }).join("");
  return '<g class="phbowl"><circle r="' + r + '" fill="' + G + '" stroke="#8A5E12" stroke-width="' + (r * .03).toFixed(1) + '"/><circle r="' + (r * .94) + '" fill="none" stroke="#FFF2C4" stroke-width="' + sw + '" opacity=".8"/>' +
    '<circle r="' + (r * .9) + '" fill="#E8B84A" opacity=".35"/>' +
    '<g class="phr1">' + ring(r * .8, 18, r * .12, true, 0) + '</g><g class="phr2">' + ring(r * .6, 15, r * .11, false, .5) + '</g><g class="phr3">' + ring(r * .42, 11, r * .1, false, 0) + '</g>' +
    '<g class="phr4">' + Array.from({ length: 9 }, (_, k) => '<g transform="rotate(' + (k * 40) + ') translate(0 ' + (-r * .26).toFixed(1) + ')"><path d="M0 ' + (-r * .06).toFixed(1) + ' L' + (r * .04).toFixed(1) + ' ' + (r * .03).toFixed(1) + ' L' + (-r * .04).toFixed(1) + ' ' + (r * .03).toFixed(1) + 'Z" fill="#FFE9A8" stroke="#8A5E12" stroke-width="' + sw + '" stroke-linejoin="round"/></g>').join("") + '</g>' +
    '<circle r="' + (r * .15) + '" fill="#FFE9A8" stroke="#8A5E12" stroke-width="' + sw + '"/><circle cx="' + (-r * .04) + '" cy="' + (-r * .05) + '" r="' + (r * .06) + '" fill="#FFFFFF" opacity=".7"/>' +
    '<path class="phshine" d="M' + (-r * .7) + ' ' + (-r * .5) + ' Q' + (-r * .2) + ' ' + (-r * .95) + ' ' + (r * .4) + ' ' + (-r * .8) + '" stroke="#FFFFFF" stroke-width="' + (r * .05).toFixed(1) + '" stroke-linecap="round" fill="none" opacity=".45"/></g>';
}
function phBowl3(G, r) { // the phiale at three-quarter view, resting on 0,0 (its centre), radius r
  return '<g><ellipse cx="0" cy="' + (r * .2).toFixed(1) + '" rx="' + (r * 1.02).toFixed(1) + '" ry="' + (r * .5).toFixed(1) + '" fill="#8A5E12"/><ellipse cx="0" cy="' + (r * .14).toFixed(1) + '" rx="' + r + '" ry="' + (r * .5).toFixed(1) + '" fill="#B07D22"/><g transform="scale(1 .5)">' + phBowl(G, r) + '</g></g>';
}
function phForm(w) { // a generic customs declaration card, centre 0,0, about w wide (w*.74 tall). Rows phrow0..2 (item, country of origin, value); red rings phring1/phring2 and strike lines phx1/phx2 start hidden
  w = w || 520; const k = w / 520;
  const row = (i, lab, val, y) => '<g class="phrow' + i + '"><text x="-220" y="' + y + '" font-family="Inter" font-weight="800" font-size="22" fill="#6A6254" letter-spacing="1">' + lab + '</text><text x="-220" y="' + (y + 40) + '" font-family="Inter" font-weight="900" font-size="38" fill="#1B120C">' + val + '</text><path d="M-220 ' + (y + 56) + ' L220 ' + (y + 56) + '" stroke="#B7AD98" stroke-width="3"/></g>';
  return '<g transform="scale(' + k.toFixed(3) + ')"><rect x="-256" y="-186" width="512" height="380" rx="14" fill="#1B120C" opacity=".25" transform="translate(8 10)"/><rect x="-256" y="-190" width="512" height="380" rx="14" fill="#FBF7EE" stroke="#4A3E2A" stroke-width="5"/>' +
    '<rect x="-256" y="-190" width="512" height="62" rx="14" fill="#1F3A68"/><rect x="-256" y="-150" width="512" height="22" fill="#1F3A68"/><text x="0" y="-147" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFFFFF" letter-spacing="5">CUSTOMS FORM</text>' +
    row(0, "ITEM", "ONE GOLD BOWL", -92) + row(1, "COUNTRY OF ORIGIN", "SWITZERLAND", 2) + row(2, "VALUE", "$250,000", 96) +
    '<ellipse class="phring1" cx="-90" cy="33" rx="150" ry="36" fill="none" stroke="#D63A32" stroke-width="8" opacity="0" transform="rotate(-3 -90 33)"/>' +
    '<ellipse class="phring2" cx="-140" cy="127" rx="100" ry="36" fill="none" stroke="#D63A32" stroke-width="8" opacity="0" transform="rotate(-3 -140 127)"/>' +
    '<path class="phx1" d="M-230 30 L60 30" stroke="#D63A32" stroke-width="10" stroke-linecap="round" opacity="0"/><path class="phx2" d="M-230 124 L-40 124" stroke="#D63A32" stroke-width="10" stroke-linecap="round" opacity="0"/></g>';
}
function phJet(s) { // a generic small jet, side view facing right, centre 0,0, about 300 wide at s=1. No airline name or logo
  s = s || 1;
  return '<g transform="scale(' + s + ')"><path d="M-150 -6 Q-140 -26 -90 -28 L110 -28 Q150 -26 160 -6 Q150 14 110 16 L-100 16 Q-140 12 -150 -6Z" fill="#EEF2F6" stroke="#2A3444" stroke-width="5" stroke-linejoin="round"/>' +
    '<path d="M-130 -24 L-160 -74 L-128 -74 L-92 -26Z" fill="#1F3A68" stroke="#2A3444" stroke-width="5" stroke-linejoin="round"/><path d="M-20 0 L-70 56 L-36 56 L40 4Z" fill="#C9CFD8" stroke="#2A3444" stroke-width="5" stroke-linejoin="round"/>' +
    [-60, -30, 0, 30, 60, 90].map(x => '<circle cx="' + x + '" cy="-10" r="6" fill="#2A3A52"/>').join("") + '<path d="M118 -20 Q140 -18 146 -8 L120 -8Z" fill="#2A3A52"/></g>';
}
function phGavel(w) { // a judge's gavel, head up-left, centre of the handle at 0,0, about w long
  w = w || 220; const k = w / 220;
  return '<g transform="scale(' + k.toFixed(3) + ')"><rect x="-10" y="-20" width="130" height="20" rx="8" fill="#8A5A30" stroke="#3A2414" stroke-width="5" transform="rotate(30)"/><g transform="rotate(30) translate(-20 -10)"><rect x="-44" y="-42" width="60" height="84" rx="12" fill="#A8743C" stroke="#3A2414" stroke-width="6"/><rect x="-50" y="-30" width="72" height="12" fill="#6A4420"/><rect x="-50" y="18" width="72" height="12" fill="#6A4420"/></g></g>';
}
