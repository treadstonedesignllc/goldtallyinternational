/* Gold Market Signal: live technical reading, animated gauge, particle field, chart with
 * crosshair, price ladder, meters, radar, countdowns and reveal motion. The market brief
 * (fundamentals and news) is rendered into the page at build time.
 * It reads market conditions. It is not a recommendation to buy or sell. */
(function () {
  "use strict";
  var root = document.getElementById("signal") || document.getElementById("hsig");
  if (!root || !window.GT) return;
  var REDUCED = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (id) { return document.getElementById(id); };
  function set(id, v) { var e = $(id); if (e) e.innerHTML = v; }

  /* ---------- maths ---------- */
  function sma(a, n) { if (a.length < n) return null; var s = 0; for (var i = a.length - n; i < a.length; i++) s += a[i]; return s / n; }
  function smaSeries(a, n) { var out = [], s = 0; for (var i = 0; i < a.length; i++) { s += a[i]; if (i >= n) s -= a[i - n]; out.push(i >= n - 1 ? s / n : null); } return out; }
  function emaSeries(a, n) { var k = 2 / (n + 1), out = [], e = null; for (var i = 0; i < a.length; i++) { e = e === null ? a[i] : a[i] * k + e * (1 - k); out.push(e); } return out; }
  function rsi(a, n) {
    if (a.length <= n) return null; var g = 0, l = 0, i, d;
    for (i = 1; i <= n; i++) { d = a[i] - a[i - 1]; if (d > 0) g += d; else l -= d; }
    g /= n; l /= n;
    for (i = n + 1; i < a.length; i++) { d = a[i] - a[i - 1]; g = (g * (n - 1) + Math.max(d, 0)) / n; l = (l * (n - 1) + Math.max(-d, 0)) / n; }
    return l === 0 ? 100 : 100 - 100 / (1 + g / l);
  }
  function vol(a, n) {
    if (a.length <= n) return null; var r = [], i;
    for (i = a.length - n; i < a.length; i++) r.push(Math.log(a[i] / a[i - 1]));
    var m = r.reduce(function (x, y) { return x + y; }, 0) / r.length;
    return Math.sqrt(r.reduce(function (x, y) { return x + (y - m) * (y - m); }, 0) / (r.length - 1)) * Math.sqrt(252) * 100;
  }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function usd(v, dp) { dp = dp === undefined ? 2 : dp; return "$" + v.toLocaleString("en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp }); }
  function pct(v, dp) { return (v > 0 ? "+" : "") + v.toFixed(dp === undefined ? 1 : dp) + "%"; }

  var LABELS = [[-1.2, "Strong bearish", "sb"], [-0.4, "Bearish", "b"], [0.4, "Neutral", "n"], [1.2, "Bullish", "u"], [99, "Strong bullish", "su"]];
  function label(s) { for (var i = 0; i < LABELS.length; i++) if (s <= LABELS[i][0]) return LABELS[i]; return LABELS[4]; }
  var NAMES = { bullish: "Bullish", bearish: "Bearish", neutral: "Neutral" };

  /* ---------- technical analysis ---------- */
  function analyse(closes) {
    var last = closes[closes.length - 1], prev = closes[closes.length - 2] || last;
    var s50 = sma(closes, 50), s200 = sma(closes, 200);
    var e12 = emaSeries(closes, 12), e26 = emaSeries(closes, 26);
    var macd = e12.map(function (v, i) { return v - e26[i]; });
    var sig = emaSeries(macd.slice(25), 9), m = macd[macd.length - 1], ms = sig[sig.length - 1];
    var r = rsi(closes, 14);
    var mom = closes.length > 21 ? (last / closes[closes.length - 21] - 1) * 100 : 0;
    var yr = closes.slice(-252), hi = Math.max.apply(null, yr), lo = Math.min.apply(null, yr);
    var m20 = closes.slice(-20);
    var rows = [], score = 0;
    function add(short, name, value, dir, strength, note) { rows.push({ s: short, name: name, value: value, dir: dir, k: clamp(strength, -1, 1), note: note }); score += dir === "bullish" ? 1 : dir === "bearish" ? -1 : 0; }
    if (s50) { var d50 = (last / s50 - 1) * 100; add("vs 50D", "Price vs 50-day average", pct(d50), d50 > 0 ? "bullish" : "bearish", d50 / 4, "Price is " + pct(d50) + " from its 50-day average."); }
    if (s200) { var d200 = (last / s200 - 1) * 100; add("vs 200D", "Price vs 200-day average", pct(d200), d200 > 0 ? "bullish" : "bearish", d200 / 8, "Price is " + pct(d200) + " from its 200-day average, the long-term trend line."); }
    if (s50 && s200) { var dx = (s50 / s200 - 1) * 100; add("50/200", "50-day vs 200-day", pct(dx), dx > 0 ? "bullish" : "bearish", dx / 6, dx > 0 ? "The medium-term trend is above the long-term trend." : "The medium-term trend is below the long-term trend."); }
    var mh = (m - ms) / last * 100;
    add("MACD", "MACD momentum", (m - ms > 0 ? "+" : "") + (m - ms).toFixed(1), m > ms ? "bullish" : "bearish", mh / 0.4, m > ms ? "Momentum is improving." : "Momentum is fading.");
    if (r !== null) {
      var rd = r >= 70 ? "neutral" : r >= 55 ? "bullish" : r > 45 ? "neutral" : r > 30 ? "bearish" : "neutral";
      add("RSI", "RSI, 14 days", r.toFixed(0), rd, (r - 50) / 25, r >= 70 ? "Stretched after a strong rise; pullbacks are common from here." : r <= 30 ? "Stretched after a strong fall; rebounds are common from here." : r >= 55 ? "Buyers have had the upper hand." : r <= 45 ? "Sellers have had the upper hand." : "Buyers and sellers are balanced.");
    }
    add("20D MOM", "20-day momentum", pct(mom), Math.abs(mom) < 1 ? "neutral" : mom > 0 ? "bullish" : "bearish", mom / 6, "Change over the last 20 trading days.");
    return { last: last, chg: (last / prev - 1) * 100, tech: rows.length ? score / rows.length * 2 : 0, rows: rows, s50: s50, s200: s200, vol: vol(closes, 20), hi: hi, lo: lo, h20: Math.max.apply(null, m20), l20: Math.min.apply(null, m20) };
  }

  /* ---------- count-up ---------- */
  function countTo(el, to, dp) {
    if (!el) return;
    if (REDUCED) { el.textContent = (to > 0 ? "+" : "") + to.toFixed(dp); return; }
    var t0 = performance.now(), d = 1400;
    (function step(t) { var p = Math.min(1, (t - t0) / d), e = 1 - Math.pow(1 - p, 3), v = to * e; el.textContent = (v > 0 ? "+" : "") + v.toFixed(dp); if (p < 1) requestAnimationFrame(step); })(t0);
  }

  /* ---------- paint the reading ---------- */
  var STATE = { overall: 0 };
  function paint(res, status) {
    var fund = parseFloat(root.getAttribute("data-fund")) || 0;
    var overall = 0.5 * res.tech + 0.5 * fund; STATE.overall = overall;
    var L = label(overall), lt = label(res.tech);
    var agree = (res.tech > 0.4 && fund > 0.4) || (res.tech < -0.4 && fund < -0.4) || (Math.abs(res.tech) <= 0.4 && Math.abs(fund) <= 0.4);
    var opp = (res.tech > 0.4 && fund < -0.4) || (res.tech < -0.4 && fund > 0.4);
    var conf = agree ? "High agreement" : opp ? "Low agreement" : "Medium agreement";
    root.setAttribute("data-reading", L[2]);
    var needle = $("sg-needle");
    if (needle) setTimeout(function () { needle.style.transform = "rotate(" + clamp(overall, -2, 2) * 67.5 + "deg)"; }, 250);
    countTo($("sg-score"), overall, 2);
    set("sg-label", L[1]); set("sg-conf", conf);
    set("sg-price", usd(res.last));
    set("sg-chg", '<span class="' + (res.chg >= 0 ? "up" : "dn") + '">' + (res.chg >= 0 ? "▲ " : "▼ ") + pct(res.chg, 2) + "</span> vs last close");
    var tl = $("sg-tech-l"); if (tl) { tl.textContent = lt[1]; tl.className = "sx-num sx-c-" + lt[2]; } set("sg-tech-s", (res.tech > 0 ? "+" : "") + res.tech.toFixed(2));
    set("sg-status", status === "live" ? '<i class="sx-live"></i>Live data' : "Example data: live feed unavailable");
    var items = res.rows.map(function (r) { return '<span class="sx-t-' + r.dir + '"><b>' + r.s + "</b> " + r.value + " <em>" + NAMES[r.dir] + "</em></span>"; });
    items.push("<span><b>52W HIGH</b> " + usd(res.hi, 0) + "</span>", "<span><b>52W LOW</b> " + usd(res.lo, 0) + "</span>", "<span><b>VOL 20D</b> " + (res.vol ? res.vol.toFixed(1) + "%" : "n/a") + "</span>", '<span><b>OVERALL</b> <em class="sx-c-' + L[2] + '">' + L[1] + "</em></span>");
    var t = items.join('<i class="sx-sep">◆</i>'); set("sx-tape", t + '<i class="sx-sep">◆</i>' + t + '<i class="sx-sep">◆</i>');
    meters(res.rows); radar(res.rows); ladder(res);
    document.querySelectorAll("[data-sig]").forEach(function (el) {
      var k = el.getAttribute("data-sig");
      if (k === "label") { el.textContent = L[1]; el.className = "sx-c-" + L[2]; }
      else if (k === "score") el.textContent = (overall > 0 ? "+" : "") + overall.toFixed(2) + " · " + conf.toLowerCase();
      else if (k === "needle") setTimeout(function () { el.style.transform = "rotate(" + clamp(overall, -2, 2) * 67.5 + "deg)"; }, 600);
    });
    var up = root.getAttribute("data-updated");
    if (up) { set("sg-ago", ago(up)); if ((Date.now() - new Date(up).getTime()) / 36e5 > 36) { var w = $("sg-stale"); if (w) w.hidden = false; } }
  }
  function ago(iso) {
    var h = (Date.now() - new Date(iso).getTime()) / 36e5;
    if (h < 1) return "less than an hour ago"; if (h < 24) { var r = Math.round(h); return r + (r === 1 ? " hour ago" : " hours ago"); }
    var d = Math.round(h / 24); return d + (d === 1 ? " day ago" : " days ago");
  }

  /* ---------- meters, radar, ladder ---------- */
  function meters(rows) {
    set("sx-meters", rows.map(function (r, i) {
      var w = Math.abs(r.k) * 50;
      return '<div class="sx-m" style="--d:' + i * 90 + 'ms"><div class="sx-mh"><b>' + r.name + "</b><span>" + r.value + ' <em class="sx-' + r.dir + '">' + NAMES[r.dir] + '</em></span></div><div class="sx-mbar"><i class="' + (r.k >= 0 ? "up" : "dn") + '" style="--w:' + w.toFixed(1) + "%;" + (r.k >= 0 ? "left:50%" : "right:50%") + '"></i></div><p>' + r.note + "</p></div>";
    }).join(""));
  }
  function radar(rows) {
    var el = $("sx-radar"); if (!el) return;
    var n = rows.length, C = 150, R = 110, i, grid = "", axes = "", pts = [], lbl = "";
    function pt(j, rr) { var a = -Math.PI / 2 + j * 2 * Math.PI / n; return [C + rr * Math.cos(a), C + rr * Math.sin(a)]; }
    [0.25, 0.5, 0.75, 1].forEach(function (f) { var p = []; for (i = 0; i < n; i++) p.push(pt(i, R * f).map(function (v) { return v.toFixed(1); }).join(",")); grid += '<polygon points="' + p.join(" ") + '" class="' + (f === 0.5 ? "sx-rmid" : "sx-rg") + '"/>'; });
    for (i = 0; i < n; i++) {
      var e = pt(i, R); axes += '<line x1="' + C + '" y1="' + C + '" x2="' + e[0].toFixed(1) + '" y2="' + e[1].toFixed(1) + '" class="sx-rg"/>';
      var v = (rows[i].k + 1) / 2, q = pt(i, R * Math.max(0.06, v)); pts.push(q[0].toFixed(1) + "," + q[1].toFixed(1));
      var l = pt(i, R + 24); lbl += '<text x="' + l[0].toFixed(1) + '" y="' + (l[1] + 4).toFixed(1) + '" text-anchor="middle" class="sx-rl">' + rows[i].s + "</text>";
    }
    el.innerHTML = '<svg viewBox="-20 -10 340 320" role="img" aria-label="Radar chart of the six technical indicators">' + grid + axes + '<polygon points="' + pts.join(" ") + '" class="sx-rshape"/>' + pts.map(function (p) { var c = p.split(","); return '<circle cx="' + c[0] + '" cy="' + c[1] + '" r="4" class="sx-rdot"/>'; }).join("") + lbl + '<text x="150" y="154" text-anchor="middle" class="sx-rc">50/50</text></svg>';
  }
  function ladder(res) {
    var el = $("sx-ladder"); if (!el) return;
    var levels = [["52-week high", res.hi, "hi"], ["20-day high", res.h20, "mid"], ["50-day average", res.s50, "ma50"], ["200-day average", res.s200, "ma200"], ["20-day low", res.l20, "mid"], ["52-week low", res.lo, "lo"]].filter(function (x) { return x[1]; });
    levels.sort(function (a, b) { return b[1] - a[1]; });
    var mx = Math.max(levels[0][1], res.last), mn = Math.min(levels[levels.length - 1][1], res.last);
    function y(v) { return 4 + (1 - (v - mn) / (mx - mn || 1)) * 92; }
    // spread labels so they never overlap
    var minGap = 9, ys = levels.map(function (x) { return y(x[1]); });
    for (var i = 1; i < ys.length; i++) if (ys[i] - ys[i - 1] < minGap) ys[i] = ys[i - 1] + minGap;
    var over = ys[ys.length - 1] - 96; if (over > 0) ys = ys.map(function (v) { return v - over; });
    el.innerHTML = '<div class="sx-lrail"><i style="top:' + y(res.last).toFixed(2) + '%"></i></div>' + levels.map(function (x, k) { return '<div class="sx-lv sx-lv-' + x[2] + '" style="top:' + ys[k].toFixed(2) + '%"><span>' + x[0] + "</span><b>" + usd(x[1], 0) + "</b></div>"; }).join("") +
      '<div class="sx-lnow" style="top:' + y(res.last).toFixed(2) + '%"><b>' + usd(res.last, 0) + "</b><span>Now</span></div>";
    set("sx-lfoot", "");
    var foot = document.createElement("p"); foot.className = "sx-lfoot"; foot.textContent = "Now " + usd(res.last, 0) + ", " + pct((res.last / res.hi - 1) * 100) + " from the 52-week high. 20-day volatility " + (res.vol ? res.vol.toFixed(1) + "% a year." : "n/a.");
    el.parentNode.appendChild(foot);
  }

  /* ---------- chart with crosshair ---------- */
  var PTS = [], RANGE = 252;
  function chart() {
    var el = $("sg-chart"); if (!el || !PTS.length) return;
    var closes = PTS.map(function (p) { return p.p; }), s50 = smaSeries(closes, 50), s200 = smaSeries(closes, 200);
    var N = Math.min(RANGE, PTS.length), off = PTS.length - N, view = PTS.slice(off), a50 = s50.slice(off), a200 = s200.slice(off);
    var vals = view.map(function (p) { return p.p; }), all = vals.concat(a50.filter(Boolean), a200.filter(Boolean));
    var mx = Math.max.apply(null, all), mn = Math.min.apply(null, all), pad = (mx - mn) * 0.08; mx += pad; mn -= pad;
    var W = 820, H = 330, L = 6, R = 66, T = 12, B = 28;
    function x(i) { return L + i / (N - 1) * (W - L - R); }
    function y(v) { return T + (1 - (v - mn) / (mx - mn)) * (H - T - B); }
    function line(arr) { var d = "", s = false; arr.forEach(function (v, i) { if (v === null || v === undefined) { s = false; return; } d += (s ? "L" : "M") + x(i).toFixed(1) + " " + y(v).toFixed(1); s = true; }); return d; }
    var grid = "", i;
    for (i = 0; i <= 4; i++) { var v = mn + (mx - mn) * i / 4; grid += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + y(v).toFixed(1) + '" y2="' + y(v).toFixed(1) + '" class="sx-cg"/><text x="' + (W - R + 8) + '" y="' + (y(v) + 4).toFixed(1) + '" class="sx-ca">' + usd(v, 0) + "</text>"; }
    var months = "", lastM = -1, step = N > 400 ? 6 : N > 150 ? 2 : 1;
    view.forEach(function (p, j) { var mm = p.d.getUTCMonth(); if (mm !== lastM && j > 4 && j < N - 4 && mm % step === 0) months += '<text x="' + x(j).toFixed(1) + '" y="' + (H - 8) + '" class="sx-ca" text-anchor="middle">' + p.d.toLocaleString("en", { month: "short", timeZone: "UTC" }) + (mm === 0 ? " " + String(p.d.getUTCFullYear()).slice(2) : "") + "</text>"; lastM = mm; });
    var lp = line(vals), area = lp + "L" + x(N - 1).toFixed(1) + " " + (H - B) + "L" + x(0).toFixed(1) + " " + (H - B) + "Z";
    var lx = x(N - 1).toFixed(1), ly = y(vals[N - 1]).toFixed(1);
    el.innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Gold price with 50-day and 200-day averages"><defs><linearGradient id="sxA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4C77F" stop-opacity=".42"/><stop offset="1" stop-color="#C9A24B" stop-opacity="0"/></linearGradient><filter id="sxG" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>' +
      grid + months + '<path d="' + area + '" fill="url(#sxA)" class="sx-carea"/><path d="' + line(a200) + '" class="sx-c200"/><path d="' + line(a50) + '" class="sx-c50"/><path d="' + lp + '" class="sx-cp" filter="url(#sxG)" pathLength="1"/>' +
      '<circle cx="' + lx + '" cy="' + ly + '" r="5" class="sx-cping"/><circle cx="' + lx + '" cy="' + ly + '" r="5" class="sx-cdot"/>' +
      '<g class="sx-xh" style="opacity:0"><line class="sx-xl" y1="' + T + '" y2="' + (H - B) + '"/><circle r="5" class="sx-xd"/></g><rect x="' + L + '" y="0" width="' + (W - L - R) + '" height="' + H + '" fill="transparent"/></svg><div class="sx-tip" hidden></div>';
    var svg = el.querySelector("svg"), xh = el.querySelector(".sx-xh"), xl = el.querySelector(".sx-xl"), xd = el.querySelector(".sx-xd"), tip = el.querySelector(".sx-tip");
    function move(ev) {
      var r = svg.getBoundingClientRect(), cx = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - r.left) / r.width * W;
      var j = clamp(Math.round((cx - L) / (W - L - R) * (N - 1)), 0, N - 1), px = x(j), py = y(vals[j]);
      xl.setAttribute("x1", px); xl.setAttribute("x2", px); xd.setAttribute("cx", px); xd.setAttribute("cy", py); xh.style.opacity = 1;
      tip.hidden = false; tip.innerHTML = "<span>" + view[j].d.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }) + "</span><b>" + usd(vals[j]) + "</b>" + (a50[j] ? "<em class=g>50D " + usd(a50[j], 0) + "</em>" : "") + (a200[j] ? "<em class=r>200D " + usd(a200[j], 0) + "</em>" : "");
      tip.style.left = clamp(px / W * r.width, 80, r.width - 80) + "px"; tip.style.top = (py / H * r.height) + "px";
    }
    svg.addEventListener("mousemove", move); svg.addEventListener("touchmove", move, { passive: true });
    svg.addEventListener("mouseleave", function () { xh.style.opacity = 0; tip.hidden = true; });
  }
  Array.prototype.forEach.call(root.querySelectorAll(".sx-tabs button"), function (b) {
    b.addEventListener("click", function () { root.querySelectorAll(".sx-tabs button").forEach(function (x) { x.classList.remove("on"); }); b.classList.add("on"); RANGE = +b.getAttribute("data-range"); chart(); });
  });

  /* ---------- countdowns and local times ---------- */
  try {
    var fmt = new Intl.DateTimeFormat(undefined, { weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit", timeZoneName: "short" });
    document.querySelectorAll("time[data-lt]").forEach(function (t) { t.textContent = fmt.format(new Date(t.getAttribute("datetime"))); });
  } catch (err) { /* keep UTC */ }
  var cds = document.querySelectorAll("[data-cd]");
  function tick() {
    var now = Date.now();
    cds.forEach(function (c) {
      var ms = new Date(c.getAttribute("data-cd")).getTime() - now, card = c.parentNode;
      if (ms <= 0) { if (!card.classList.contains("past")) { c.innerHTML = '<span class="sx-done">Released</span>'; card.classList.add("past"); } return; }
      var s = Math.floor(ms / 1000), v = [Math.floor(s / 86400), Math.floor(s % 86400 / 3600), Math.floor(s % 3600 / 60), s % 60];
      c.querySelectorAll("b").forEach(function (b, k) { var t = String(v[k]).padStart(2, "0"); if (b.textContent !== t) b.textContent = t; });
      if (ms < 864e5) card.classList.add("soon");
    });
  }
  if (cds.length) { tick(); setInterval(tick, 1000); }

  /* ---------- reveal on scroll ---------- */
  var rvs = document.querySelectorAll(".rv");
  if ("IntersectionObserver" in window && !REDUCED) {
    document.body.classList.add("sx-anim");
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    rvs.forEach(function (el) { io.observe(el); });
  } else rvs.forEach(function (el) { el.classList.add("in"); });

  /* ---------- typewriter headline ---------- */
  var tw = $("sx-type");
  if (tw && !REDUCED && "IntersectionObserver" in window) {
    var full = tw.textContent; tw.setAttribute("aria-label", full); tw.style.minHeight = tw.offsetHeight + "px";
    var io2 = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return; io2.disconnect(); var k = 0; tw.textContent = ""; tw.classList.add("typing");
      (function type() { k += 2; tw.textContent = full.slice(0, k); if (k < full.length) setTimeout(type, 18); else tw.classList.remove("typing"); })();
    }, { threshold: 0.5 });
    io2.observe(tw);
  }

  /* ---------- home: vault phone rotates through languages ---------- */
  (function () {
    var vm = $("vmock"); if (!vm) return;
    var sl = vm.querySelectorAll(".vm-slide"), dots = vm.querySelectorAll(".vm-dots i"), k = 0;
    if (REDUCED || sl.length < 2) return;
    setInterval(function () {
      if (document.hidden) return;
      sl[k].classList.remove("on"); dots[k].classList.remove("on");
      k = (k + 1) % sl.length; sl[k].classList.add("on"); dots[k].classList.add("on");
    }, 4600);
  })();

  /* ---------- particle field ---------- */
  (function flow() {
    var cv = $("sx-flow"); if (!cv || REDUCED) return;
    var ctx = cv.getContext("2d"), dpr = Math.min(2, window.devicePixelRatio || 1), W, H, P = [], run = true, vis = true;
    function size() { var r = cv.getBoundingClientRect(); W = r.width; H = r.height; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    size(); window.addEventListener("resize", size);
    var count = W < 700 ? 55 : 120;
    for (var i = 0; i < count; i++) P.push({ x: Math.random() * W, y: Math.random() * H, z: 0.3 + Math.random() * 0.9, ph: Math.random() * 6.28 });
    var t = 0;
    function frame() {
      if (!run) return;
      t += 0.006; var o = STATE.overall, vy = -o * 0.28, tint = o > 0.4 ? "126,208,163" : o < -0.4 ? "240,154,132" : "228,199,127";
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < P.length; i++) {
        var p = P[i], ang = Math.sin(p.x * 0.004 + t) + Math.cos(p.y * 0.005 - t * 0.8);
        p.x += (0.35 + Math.cos(ang) * 0.35) * p.z; p.y += (Math.sin(ang) * 0.25 + vy) * p.z;
        if (p.x > W + 10) p.x = -10; if (p.y < -10) p.y = H + 10; if (p.y > H + 10) p.y = -10;
        var a = 0.25 + 0.35 * (0.5 + 0.5 * Math.sin(t * 3 + p.ph));
        ctx.beginPath(); ctx.fillStyle = "rgba(" + (i % 3 ? "228,199,127" : tint) + "," + (a * p.z).toFixed(3) + ")"; ctx.arc(p.x, p.y, 1.1 + p.z * 1.3, 0, 6.283); ctx.fill();
      }
      for (var a1 = 0; a1 < P.length; a1 += 2) for (var b1 = a1 + 1; b1 < Math.min(P.length, a1 + 12); b1++) {
        var dx = P[a1].x - P[b1].x, dy = P[a1].y - P[b1].y, d = dx * dx + dy * dy;
        if (d < 7000) { ctx.strokeStyle = "rgba(201,162,75," + (0.12 * (1 - d / 7000)).toFixed(3) + ")"; ctx.lineWidth = 0.6; ctx.beginPath(); ctx.moveTo(P[a1].x, P[a1].y); ctx.lineTo(P[b1].x, P[b1].y); ctx.stroke(); }
      }
      requestAnimationFrame(frame);
    }
    function upd() { var should = vis && !document.hidden; if (should && !run) { run = true; requestAnimationFrame(frame); } else if (!should) run = false; }
    new IntersectionObserver(function (es) { vis = es[0].isIntersecting; upd(); }).observe(cv);
    document.addEventListener("visibilitychange", upd);
    requestAnimationFrame(frame);
  })();

  /* ---------- load data ---------- */
  var LASTRES = null;
  Promise.all([GT.loadHistory(), GT.loadPrices ? GT.loadPrices().catch(function () { return null; }) : Promise.resolve(null)]).then(function (r) {
    var h = r[0], snap = r[1], pts = h.points.slice();
    if (snap && snap.status === "live" && snap.usdPerOz && pts.length) {
      var lastD = pts[pts.length - 1].d, now = new Date();
      if (now.toISOString().slice(0, 10) !== lastD.toISOString().slice(0, 10)) pts.push({ d: now, p: snap.usdPerOz });
      else pts[pts.length - 1] = { d: lastD, p: snap.usdPerOz };
    }
    PTS = pts; LASTRES = analyse(pts.map(function (p) { return p.p; }));
    paint(LASTRES, h.status === "live" ? "live" : "sample"); chart();
    var cfg = GT.config && GT.config.feed;
    if (h.status === "live" && cfg && cfg.spotUrl && window.fetch) setInterval(function () {
      if (document.hidden) return;
      fetch(cfg.spotUrl, { cache: "no-store" }).then(function (x) { return x.json(); }).then(function (j) {
        var v = +j.spot_usd_oz; if (!v || !LASTRES) return; var old = LASTRES.last;
        PTS[PTS.length - 1].p = v; LASTRES.last = v;
        var el = $("sg-price"); if (!el) return; el.textContent = usd(v);
        if (v !== old) { el.classList.remove("flash-up", "flash-dn"); void el.offsetWidth; el.classList.add(v > old ? "flash-up" : "flash-dn"); }
      }).catch(function () {});
    }, 60000);
  });
})();
