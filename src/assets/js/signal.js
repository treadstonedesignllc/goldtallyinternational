/* Gold Market Signal: live technical reading from daily gold closes, combined with the
 * scheduled AI brief (fundamentals and news) that is rendered into the page at build time.
 * It reads market conditions. It is not a recommendation to buy or sell. */
(function () {
  "use strict";
  var root = document.getElementById("signal");
  if (!root || !window.GT) return;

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
    var v = r.reduce(function (x, y) { return x + (y - m) * (y - m); }, 0) / (r.length - 1);
    return Math.sqrt(v) * Math.sqrt(252) * 100;
  }
  function usd(v, dp) { return "$" + v.toLocaleString("en-US", { minimumFractionDigits: dp === undefined ? 2 : dp, maximumFractionDigits: dp === undefined ? 2 : dp }); }
  function pct(v) { return (v > 0 ? "+" : "") + v.toFixed(1) + "%"; }

  var LABELS = [[-1.2, "Strong bearish", "sb"], [-0.4, "Bearish", "b"], [0.4, "Neutral", "n"], [1.2, "Bullish", "u"], [9, "Strong bullish", "su"]];
  function label(s) { for (var i = 0; i < LABELS.length; i++) if (s <= LABELS[i][0] || i === LABELS.length - 1) return LABELS[i]; }
  function pill(dir) { return '<span class="sg-pill sg-' + dir + '">' + ({ bullish: "Bullish", bearish: "Bearish", neutral: "Neutral" })[dir] + "</span>"; }

  function analyse(closes) {
    var last = closes[closes.length - 1];
    var s50 = sma(closes, 50), s200 = sma(closes, 200);
    var e12 = emaSeries(closes, 12), e26 = emaSeries(closes, 26);
    var macd = e12.map(function (v, i) { return v - e26[i]; });
    var sig = emaSeries(macd.slice(25), 9);
    var m = macd[macd.length - 1], ms = sig[sig.length - 1];
    var r = rsi(closes, 14);
    var mom = closes.length > 21 ? (last / closes[closes.length - 21] - 1) * 100 : 0;
    var yr = closes.slice(-252), hi = Math.max.apply(null, yr), lo = Math.min.apply(null, yr);
    var m20 = closes.slice(-20), r20hi = Math.max.apply(null, m20), r20lo = Math.min.apply(null, m20);
    var v20 = vol(closes, 20);
    var rows = [], score = 0, n = 0;
    function add(name, value, dir, note, w) { rows.push({ name: name, value: value, dir: dir, note: note }); score += (dir === "bullish" ? 1 : dir === "bearish" ? -1 : 0) * (w === undefined ? 1 : w); n++; }
    if (s50) add("Price vs 50-day average", usd(s50, 0), last > s50 ? "bullish" : "bearish", "Price is " + pct((last / s50 - 1) * 100) + " " + (last > s50 ? "above" : "below") + " the 50-day average.");
    if (s200) add("Price vs 200-day average", usd(s200, 0), last > s200 ? "bullish" : "bearish", "Price is " + pct((last / s200 - 1) * 100) + " " + (last > s200 ? "above" : "below") + " the 200-day average, the long-term trend line.");
    if (s50 && s200) add("50-day vs 200-day average", s50 > s200 ? "50 above 200" : "50 below 200", s50 > s200 ? "bullish" : "bearish", s50 > s200 ? "The medium-term trend is above the long-term trend." : "The medium-term trend is below the long-term trend.");
    add("MACD (12, 26, 9)", m.toFixed(1) + " vs " + ms.toFixed(1), m > ms ? "bullish" : "bearish", m > ms ? "Momentum line is above its signal line: momentum is improving." : "Momentum line is below its signal line: momentum is fading.");
    if (r !== null) {
      var rd = r >= 70 ? "neutral" : r >= 55 ? "bullish" : r > 45 ? "neutral" : r > 30 ? "bearish" : "neutral";
      var rn = r >= 70 ? "Above 70: the recent rise is stretched and pullbacks are common." : r <= 30 ? "Below 30: the recent fall is stretched and rebounds are common." : r >= 55 ? "Buyers have had the upper hand over the last 14 days." : r <= 45 ? "Sellers have had the upper hand over the last 14 days." : "Buyers and sellers are roughly balanced.";
      add("RSI (14 days)", r.toFixed(0), rd, rn);
    }
    add("20-day momentum", pct(mom), Math.abs(mom) < 1 ? "neutral" : mom > 0 ? "bullish" : "bearish", "Change over the last 20 trading days.");
    var tech = n ? score / n * 2 : 0;
    return { last: last, tech: tech, rows: rows, s50: s50, s200: s200, rsi: r, vol: v20, hi: hi, lo: lo, r20hi: r20hi, r20lo: r20lo, mom: mom };
  }

  function chart(pts) {
    var el = document.getElementById("sg-chart"); if (!el) return;
    var closes = pts.map(function (p) { return p.p; });
    var s50 = smaSeries(closes, 50), s200 = smaSeries(closes, 200);
    var N = Math.min(250, pts.length), off = pts.length - N;
    var view = pts.slice(off), a50 = s50.slice(off), a200 = s200.slice(off);
    var all = view.map(function (p) { return p.p; }).concat(a50.filter(Boolean), a200.filter(Boolean));
    var mx = Math.max.apply(null, all), mn = Math.min.apply(null, all), pad = (mx - mn) * 0.06; mx += pad; mn -= pad;
    var W = 800, H = 300, L = 8, R = 64, T = 10, B = 26;
    function x(i) { return L + i / (N - 1) * (W - L - R); }
    function y(v) { return T + (1 - (v - mn) / (mx - mn)) * (H - T - B); }
    function line(arr) { var d = "", s = false; arr.forEach(function (v, i) { if (v === null || v === undefined) { s = false; return; } d += (s ? "L" : "M") + x(i).toFixed(1) + " " + y(v).toFixed(1); s = true; }); return d; }
    var price = view.map(function (p) { return p.p; });
    var area = line(price) + "L" + x(N - 1).toFixed(1) + " " + (H - B) + "L" + x(0).toFixed(1) + " " + (H - B) + "Z";
    var grid = "", i;
    for (i = 0; i <= 4; i++) { var v = mn + (mx - mn) * i / 4; grid += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + y(v).toFixed(1) + '" y2="' + y(v).toFixed(1) + '" class="sg-grid"/><text x="' + (W - R + 6) + '" y="' + (y(v) + 4).toFixed(1) + '" class="sg-ax">' + usd(v, 0) + "</text>"; }
    var months = "", lastM = -1;
    view.forEach(function (p, j) { var mm = p.d.getUTCMonth(); if (mm !== lastM && j > 5 && j < N - 5 && mm % 2 === 0) { months += '<text x="' + x(j).toFixed(1) + '" y="' + (H - 6) + '" class="sg-ax" text-anchor="middle">' + p.d.toLocaleString("en", { month: "short", timeZone: "UTC" }) + "</text>"; } lastM = mm; });
    el.innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Gold price over the last year with 50-day and 200-day averages"><defs><linearGradient id="sgA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9A24B" stop-opacity=".35"/><stop offset="1" stop-color="#C9A24B" stop-opacity="0"/></linearGradient></defs>' +
      grid + months + '<path d="' + area + '" fill="url(#sgA)"/><path d="' + line(a200) + '" class="sg-l200"/><path d="' + line(a50) + '" class="sg-l50"/><path d="' + line(price) + '" class="sg-lp"/>' +
      '<circle cx="' + x(N - 1).toFixed(1) + '" cy="' + y(price[N - 1]).toFixed(1) + '" r="4.5" class="sg-dot"/></svg>';
  }

  function ago(iso) {
    var h = (Date.now() - new Date(iso).getTime()) / 36e5;
    if (h < 1) return "less than an hour ago"; if (h < 24) return Math.round(h) + (Math.round(h) === 1 ? " hour ago" : " hours ago");
    var d = Math.round(h / 24); return d + (d === 1 ? " day ago" : " days ago");
  }

  function paint(res, status) {
    var fund = parseFloat(root.getAttribute("data-fund")) || 0;
    var overall = 0.5 * res.tech + 0.5 * fund;
    var L = label(overall), lt = label(res.tech), lf = label(fund);
    var same = (res.tech > 0.4 && fund > 0.4) || (res.tech < -0.4 && fund < -0.4) || (Math.abs(res.tech) <= 0.4 && Math.abs(fund) <= 0.4);
    var opp = (res.tech > 0.4 && fund < -0.4) || (res.tech < -0.4 && fund > 0.4);
    var conf = same ? "High" : opp ? "Low" : "Medium";
    var needle = document.getElementById("sg-needle");
    if (needle) needle.style.transform = "rotate(" + (Math.max(-2, Math.min(2, overall)) * 45) + "deg)";
    function set(id, v) { var e = document.getElementById(id); if (e) e.innerHTML = v; }
    root.setAttribute("data-reading", L[2]);
    set("sg-label", L[1]); set("sg-conf", conf + " agreement");
    set("sg-score", (overall > 0 ? "+" : "") + overall.toFixed(2));
    set("sg-tech", '<b class="sg-c-' + lt[2] + '">' + lt[1] + "</b><span>" + (res.tech > 0 ? "+" : "") + res.tech.toFixed(2) + "</span>");
    set("sg-fundc", '<b class="sg-c-' + lf[2] + '">' + lf[1] + "</b><span>" + (fund > 0 ? "+" : "") + fund.toFixed(2) + "</span>");
    set("sg-overall", '<b class="sg-c-' + L[2] + '">' + L[1] + "</b><span>" + conf + " agreement</span>");
    set("sg-price", usd(res.last));
    set("sg-ind", res.rows.map(function (r) { return "<tr><th scope=row>" + r.name + "</th><td>" + r.value + "</td><td>" + pill(r.dir) + "</td><td>" + r.note + "</td></tr>"; }).join(""));
    set("sg-levels", [
      ["Last price", usd(res.last)], ["20-day high", usd(res.r20hi)], ["20-day low", usd(res.r20lo)],
      ["52-week high", usd(res.hi)], ["52-week low", usd(res.lo)],
      ["From 52-week high", pct((res.last / res.hi - 1) * 100)],
      ["20-day volatility (yearly rate)", res.vol ? res.vol.toFixed(1) + "%" : "n/a"]
    ].map(function (r) { return "<div><span>" + r[0] + "</span><b>" + r[1] + "</b></div>"; }).join(""));
    set("sg-status", status === "live" ? '<i class="sg-live"></i>Live data' : "Example data: live feed unavailable");
    var up = root.getAttribute("data-updated"); if (up) { set("sg-ago", ago(up)); if ((Date.now() - new Date(up).getTime()) / 36e5 > 36) { var w = document.getElementById("sg-stale"); if (w) w.hidden = false; } }
  }

  try {
    var fmt = new Intl.DateTimeFormat(undefined, { weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit", timeZoneName: "short" });
    Array.prototype.forEach.call(root.querySelectorAll("time[data-lt]"), function (t) { t.textContent = fmt.format(new Date(t.getAttribute("datetime"))); });
  } catch (err) { /* keep UTC text */ }

  Promise.all([GT.loadHistory(), GT.loadPrices ? GT.loadPrices().catch(function () { return null; }) : Promise.resolve(null)]).then(function (r) {
    var h = r[0], snap = r[1], pts = h.points.slice();
    if (snap && snap.status === "live" && snap.usdPerOz && pts.length) {
      var lastD = pts[pts.length - 1].d, now = new Date();
      if (now.toISOString().slice(0, 10) !== lastD.toISOString().slice(0, 10)) pts.push({ d: now, p: snap.usdPerOz });
      else pts[pts.length - 1] = { d: lastD, p: snap.usdPerOz };
    }
    var closes = pts.map(function (p) { return p.p; });
    paint(analyse(closes), h.status === "live" ? "live" : "sample");
    chart(pts);
  });
})();
