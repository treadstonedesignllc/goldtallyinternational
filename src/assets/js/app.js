/* Gold Tally International interface. Reads data from GT.loadPrices(), formulas from calc.js. */
(function () {
  var GT = window.GT;
  var C = GT.CONST;
  // web fonts load without blocking the first paint
  Array.prototype.forEach.call(document.querySelectorAll("link[data-font]"), function (l) { l.media = "all"; });
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var SNAP = null;
  var LAKH = { INR: 1, PKR: 1, BDT: 1, NPR: 1 };

  /* ---------- preferences ---------- */
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function validCur(c) { return GT.currencies.some(function (x) { return x[0] === c; }); }
  function getCur() { var c = store("gt-cur"); return validCur(c) ? c : GT.config.defaultCurrency; }
  GT.setCurrency = function (c) { setCur(c); };
  function setCur(c) {
    if (!validCur(c)) return;
    store("gt-cur", c);
    $$("[data-cur-select]").forEach(function (s) { if (!s.hasAttribute("data-fixed")) s.value = c; });
    document.dispatchEvent(new CustomEvent("gt:cur", { detail: c }));
  }

  /* ---------- formatting ---------- */
  function money(n, cur, dp) {
    if (!isFinite(n)) n = 0;
    var o = { style: "currency", currency: cur, currencyDisplay: "narrowSymbol" };
    if (dp === 2) { try { dp = new Intl.NumberFormat("en-US", { style: "currency", currency: cur }).resolvedOptions().maximumFractionDigits; } catch (e) {} }
    if (dp !== undefined) { o.minimumFractionDigits = dp; o.maximumFractionDigits = dp; }
    else if (Math.abs(n) >= 100000) { o.maximumFractionDigits = 0; o.minimumFractionDigits = 0; }
    try { return new Intl.NumberFormat(LAKH[cur] ? "en-IN" : "en-US", o).format(n); }
    catch (e) { return cur + " " + num(n, 2); }
  }
  function num(n, dp) {
    if (!isFinite(n)) n = 0;
    return new Intl.NumberFormat("en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp }).format(n);
  }
  function trim(n, dp) {
    if (!isFinite(n)) return "0";
    return new Intl.NumberFormat("en-US", { maximumFractionDigits: dp === undefined ? 4 : dp }).format(n);
  }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function curName(c) { for (var i = 0; i < GT.currencies.length; i++) if (GT.currencies[i][0] === c) return GT.currencies[i][1]; return c; }
  function val(root, name) { var el = root.querySelector('[name="' + name + '"]'); if (!el) return ""; if (el.type === "radio") { var on = root.querySelector('[name="' + name + '"]:checked'); return on ? on.value : ""; } if (el.type === "checkbox") return el.checked; return el.value; }
  function n(root, name) { var v = parseFloat(String(val(root, name)).replace(/,/g, "")); return isFinite(v) && v >= 0 ? v : 0; }
  function out(root, key, html) { $$('[data-o="' + key + '"]', root).forEach(function (el) { el.innerHTML = html; }); }
  function rootCur(root) { var s = root.querySelector("[data-cur-select]"); return s ? s.value : getCur(); }

  /* ---------- source stamp ---------- */
  function stampHTML(snap) {
    var sp = document.documentElement.getAttribute("data-page-lang") ? '<span dir="ltr">' : "<span>"; /* English stamp text on local pages: keep its punctuation in place in RTL */
    if (snap.status === "live") {
      var t = snap.updated;
      var when = t.toLocaleString("en-GB", { hour: "2-digit", minute: "2-digit", day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }) + " UTC";
      var fxw = snap.fxUpdated ? " (updated " + snap.fxUpdated.toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "UTC" }) + ")" : "";
      var fxs = snap.fxSource === "ExchangeRate-API" ? ' Currency rates: <a href="https://www.exchangerate-api.com" rel="noopener">Rates By Exchange Rate API</a>' + esc(fxw) + "." : "";
      return '<span class="badge badge-live"><i></i>' + (snap.stale ? "Last price" : "Live") + '</span>' + sp + 'Gold and silver: ' + esc(snap.source) + ", " + esc(when) + "." + fxs + "</span>";
    }
    if (snap.status === "reported") {
      var rw = snap.updated.toLocaleString("en-GB", { hour: "2-digit", minute: "2-digit", day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }) + " UTC";
      var rf = snap.fxUpdated ? " (" + snap.fxUpdated.toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "UTC" }) + ")" : "";
      var lb = { bn: "সর্বশেষ জানানো দাম", hi: "अंतिम दर्ज भाव", ur: "آخری رپورٹ شدہ قیمت", ar: "آخر سعر مُعلن" }[document.documentElement.getAttribute("data-page-lang")] || "Last reported price"; /* A29, 27 Dec: local boards, A12 wording */
      return '<span class="badge badge-sample">' + lb + '</span>' + sp + 'Spot gold ' + money(snap.usdPerOz, "USD", 2) + ' an ounce. Source: <a href="/gold-market-signal/">Gold Market Signal brief</a>, ' + esc(rw) +
        '. Currency rates: <a href="https://www.exchangerate-api.com" rel="noopener">Rates By Exchange Rate API</a>' + esc(rf) + ". The live feed is not answering; figures update when it returns.</span>";
    }
    return '<span class="badge badge-sample">Example figures, not live</span><span>Source: Gold Tally International example set. Live market prices will replace these figures; every formula works the same way.</span>';
  }
  function paintStamps() { $$("[data-stamp]").forEach(function (el) { el.innerHTML = stampHTML(SNAP); }); }

  /* ---------- currency selects ---------- */
  function fillCurSelects() {
    var opts = GT.currencies.map(function (c) { return '<option value="' + c[0] + '">' + c[0] + " · " + c[1] + "</option>"; }).join("");
    var short = GT.currencies.map(function (c) { return '<option value="' + c[0] + '" title="' + c[1] + '">' + c[0] + "</option>"; }).join("");
    $$("[data-cur-select]").forEach(function (s) {
      var fixed = s.getAttribute("data-fixed");
      s.innerHTML = s.classList.contains("cur-mini") ? short : opts;
      s.value = fixed || getCur();
      s.addEventListener("change", function () {
        if (s.hasAttribute("data-local")) { s.dispatchEvent(new CustomEvent("gt:local", { bubbles: true })); return; }
        setCur(s.value);
      });
    });
  }

  /* ---------- ticker ---------- */
  function paintTicker() {
    $$("[data-ticker]").forEach(function (el) {
      var cur = getCur();
      var items = [
        ["24K", GT.karatPerGram(SNAP, cur, 24), "/g"], ["22K", GT.karatPerGram(SNAP, cur, 22), "/g"],
        ["21K", GT.karatPerGram(SNAP, cur, 21), "/g"], ["18K", GT.karatPerGram(SNAP, cur, 18), "/g"],
        ["14K", GT.karatPerGram(SNAP, cur, 14), "/g"], ["Gold", GT.spotPerGram(SNAP, cur) * C.OZT, "/oz"],
        ["Silver", SNAP.silverUsdPerOz * (SNAP.fx[cur] || 1), "/oz"]
      ];
      var rep = SNAP.status === "reported";
      if (rep) items.pop(); // no silver figure without a live silver price
      var ch = SNAP.usdPerOz - SNAP.prevUsdPerOz, dir = ch < 0 ? "down" : "up";
      el.innerHTML = '<span class="tk-flag">' + (SNAP.status === "live" ? "Live" : rep ? "Last reported" : "Example figures") + "</span>" + items.map(function (i) {
        return '<span class="tk"><b>' + i[0] + "</b> " + money(i[1], cur) + "<small>" + i[2] + "</small></span>";
      }).join("") + (rep ? "" : '<span class="tk tk-' + dir + '">' + (ch < 0 ? "▼ " : "▲ ") + num(Math.abs(SNAP.usdPerOz / SNAP.prevUsdPerOz - 1) * 100, 2) + "% today</span>");
    });
  }

  /* ---------- price board ---------- */
  function paintBoards() {
    $$("[data-board]").forEach(function (b) {
      var cur = b.getAttribute("data-fixed-cur") || getCur();
      var full = b.getAttribute("data-board") === "full";
      var fx = SNAP.fx[cur] || 1;
      var oz = SNAP.usdPerOz * fx, prev = SNAP.prevUsdPerOz * fx, ch = oz - prev, pct = (oz / prev - 1) * 100;
      var dir = ch < 0 ? "down" : "up";
      out(b, "cur", esc(cur));
      out(b, "curname", esc(curName(cur)));
      out(b, "oz", money(oz, cur, 2));
      /* A23: the reported fallback has no previous close (prev equals oz), so a "▲ 0.00 (0.00%)" badge would be
         meaningless and pushed the karat table down (homepage CLS 0.13 on a feed failure). Leave it empty. */
      out(b, "change", SNAP.status === "reported" ? "" : '<span class="chg chg-' + dir + '">' + (ch < 0 ? "▼ " : "▲ ") + money(Math.abs(ch), cur, 2) + " (" + num(Math.abs(pct), 2) + "%)</span>");
      out(b, "g", money(oz / C.OZT, cur, 2));
      out(b, "tola", money(oz / C.OZT * C.TOLA, cur, 2));
      out(b, "kg", money(oz / C.OZT * 1000, cur, 0));
      var ks = [24, 22, 21, 18, 14, 10, 9];
      var rows = ks.map(function (k) {
        var g = GT.karatPerGram(SNAP, cur, k), kk = GT.KARATS.filter(function (x) { return x.k === k; })[0];
        return "<tr><th scope=row>" + k + "K <small>" + kk.mark + "</small></th><td>" + money(g, cur, 2) + "</td>" +
          (full ? "<td>" + money(g * 10, cur, 2) + "</td>" : "") +
          "<td>" + money(g * C.TOLA, cur, 2) + "</td>" +
          (full ? "<td>" + money(g * C.OZT, cur, 2) + "</td><td>" + money(g * 1000, cur, 0) + "</td>" : "") + "</tr>";
      }).join("");
      out(b, "rows", rows);
    });
  }

  /* ---------- currency table ---------- */
  function paintCurTable() {
    $$("[data-cur-table]").forEach(function (t) {
      var pages = (t.getAttribute("data-pages") || "").split(",");
      var base = t.getAttribute("data-base") || "";
      var suffix = t.getAttribute("data-suffix") || "";
      var byCountry = t.hasAttribute("data-by-country");
      t.innerHTML = GT.currencies.map(function (c) {
        var code = c[0], g24 = GT.karatPerGram(SNAP, code, 24), g22 = GT.karatPerGram(SNAP, code, 22);
        var label = byCountry && c[2] ? c[2] : c[1], after = byCountry && c[2] ? " <small>" + esc(c[1]) + "</small>" : "";
        var name = (pages.indexOf(code.toLowerCase()) > -1 ? '<a href="' + base + code.toLowerCase() + "/" + suffix + '">' + esc(label) + "</a>" : esc(label)) + after;
        return "<tr><th scope=row><b>" + code + "</b> " + name + "</th><td>" + money(g24, code, 2) + "</td><td>" + money(g22, code, 2) + "</td><td>" + money(g24 * C.TOLA, code, 2) + "</td><td>" + money(g24 * C.OZT, code, 2) + "</td></tr>";
      }).join("");
    });
  }

  /* ---------- karat tables and market cards ---------- */
  function paintKaratTables() {
    $$("[data-karat-table]").forEach(function (t) {
      var k = +t.getAttribute("data-karat-table"), base = t.getAttribute("data-base") || "", suf = t.getAttribute("data-suffix") || "";
      t.innerHTML = GT.currencies.map(function (c) {
        var g = GT.karatPerGram(SNAP, c[0], k);
        return '<tr><th scope=row><b>' + c[0] + '</b> <a href="' + base + c[0].toLowerCase() + "/" + suf + '">' + esc(c[1]) + "</a></th><td>" + money(g, c[0], 2) + "</td><td>" + money(g * 10, c[0], 2) + "</td><td>" + money(g * C.TOLA, c[0], 2) + "</td><td>" + money(g * C.OZT, c[0], 2) + "</td></tr>";
      }).join("");
    });
    $$("[data-unit-table]").forEach(function (t) {
      var cur = t.getAttribute("data-unit-table"), w = +t.getAttribute("data-unit-g") || 1, w2 = +t.getAttribute("data-unit-g2") || 0;
      t.innerHTML = [24, 22, 21, 18].map(function (k) {
        var g = GT.karatPerGram(SNAP, cur, k), kk = GT.KARATS.filter(function (x) { return x.k === k; })[0];
        return "<tr><th scope=row>" + k + "K <small>" + kk.mark + "</small></th><td>" + money(g, cur, 2) + "</td><td>" + money(g * w, cur, 2) + "</td>" + (w2 ? "<td>" + money(g * w2, cur, 2) + "</td>" : "") + "</tr>";
      }).join("");
    });
    $$("[data-markets]").forEach(function (m) {
      var base = m.getAttribute("data-base") || "", suf = m.getAttribute("data-suffix") || "", k2 = +m.getAttribute("data-k2") || 22;
      m.innerHTML = m.getAttribute("data-markets").split(",").map(function (code) {
        var name = curName(code), g24 = GT.karatPerGram(SNAP, code, 24), g22 = GT.karatPerGram(SNAP, code, k2);
        var country = (GT.currencies.filter(function (c) { return c[0] === code; })[0] || [])[2] || "";
        return '<a class="mk" href="' + base + code.toLowerCase() + "/" + suf + '"><span class="mk-h"><b>' + code + "</b><small>" + esc(country) + '</small></span><span class="mk-v">' + money(g24, code, 2) + '<small>24K per gram</small></span><span class="mk-s">' + k2 + "K " + money(g22, code, 2) + "</span></a>";
      }).join("");
    });
  }

  /* ---------- history chart ---------- */
  function initCharts() {
    $$("[data-chart]").forEach(function (fig) {
      var svg = $("svg", fig), tip = $(".chart-tip", fig), state = { range: 90, unit: "oz", pts: null, status: "sample" };
      var fixed = fig.getAttribute("data-fixed-cur");
      GT.loadHistory().then(function (h) {
        state.pts = h.points; state.status = h.status;
        out(fig.parentNode, "chartnote", h.status === "live" ? "Daily closing prices in US dollars from xaus.com, converted at today's rate." : "Example series for illustration. Not real market history.");
        draw(); recent();
      });
      var card = fig.parentNode;
      $$("button[data-view]", card).forEach(function (b) {
        b.addEventListener("click", function () {
          card.setAttribute("data-view", b.getAttribute("data-view"));
          $$("button[data-view]", card).forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
          if (b.getAttribute("data-view") === "graph") draw();
        });
      });
      document.addEventListener("gt:cur", function () { recent(); });
      /* Recent days table (A29): last 10 daily closes and the 30-day high and low, refreshed from the live history.
         Only live data replaces the rows printed in the HTML; the example series never does. */
      function recent() {
        var box = $("[data-recent]", card);
        if (!box || state.status !== "live" || !state.pts || SNAP.status !== "live") return;
        var cur = fixed || getCur(), fx = SNAP.fx[cur], mul = fixed ? +box.getAttribute("data-recent-mul") || 1 : 1;
        if (!(fx > 0)) return;
        var t = new Date().toISOString().slice(0, 10);
        var pts = state.pts.filter(function (x) { return x.d.toISOString().slice(0, 10) < t; });
        if (pts.length < 12) return;
        var last = pts[pts.length - 1].d.getTime(), win = pts.filter(function (x) { return last - x.d.getTime() < 30 * 86400000; });
        var hi = win[0], lo = win[0];
        win.forEach(function (x) { if (x.p > hi.p) hi = x; if (x.p < lo.p) lo = x; });
        var K = [24, 22, 21, 18], dp = mul > 1 || pts[pts.length - 1].p * fx / C.OZT * mul >= 1000 ? 0 : 2;
        var M = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], W = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
        var full = function (d) { return W[d.getUTCDay()] + " " + d.getUTCDate() + " " + M[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
        var day = function (d) { return '<span class="wd">' + W[d.getUTCDay()] + ' </span>' + d.getUTCDate() + " " + M[d.getUTCMonth()] + '<span class="yr"> ' + d.getUTCFullYear() + "</span>"; };
        var cells = function (p) { return K.map(function (k) { return "<td>" + new Intl.NumberFormat(LAKH[cur] ? "en-IN" : "en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp }).format(p * fx / C.OZT * GT.purity(k) * mul) + "</td>"; }).join(""); };
        out(card, "recentrows", pts.slice(-10).reverse().map(function (x) { return "<tr><th scope=row>" + day(x.d) + "</th>" + cells(x.p) + "</tr>"; }).join(""));
        out(card, "recentfoot", "<tr><th scope=row>30-day high <small>" + day(hi.d) + "</small></th>" + cells(hi.p) + "</tr><tr><th scope=row>30-day low <small>" + day(lo.d) + "</small></th>" + cells(lo.p) + "</tr>");
        if (!fixed) out(card, "recentunit", "per gram, " + esc(curName(cur)) + " (" + cur + ")");
        out(card, "recentnote", "Daily closing spot prices in US dollars from xaus.com, to " + full(pts[pts.length - 1].d) +
          (cur === "USD" ? "" : ", converted at today's exchange rate from ExchangeRate-API, so the table shows how gold moved, not the " + esc(curName(cur))) +
          ". Spot-based gold value, before tax, dealer premium and making charges.");
      }
      $$("[data-range]", fig.parentNode).forEach(function (b) {
        b.addEventListener("click", function () {
          state.range = +b.getAttribute("data-range");
          $$("[data-range]", fig.parentNode).forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
          draw();
        });
      });
      $$("[data-unit]", fig.parentNode).forEach(function (b) {
        b.addEventListener("click", function () {
          state.unit = b.getAttribute("data-unit");
          $$("[data-unit]", fig.parentNode).forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
          draw();
        });
      });
      document.addEventListener("gt:cur", draw);
      var ro = new ResizeObserver(draw); ro.observe(fig);
      function draw() {
        if (!state.pts) return;
        var cur = fixed || getCur(), fx = SNAP.fx[cur] || 1, div = state.unit === "g" ? C.OZT : 1;
        var cut = state.pts[state.pts.length - 1].d.getTime() - state.range * 86400000;
        var pts = state.pts.filter(function (x) { return x.d.getTime() >= cut; }).map(function (x) { return { d: x.d, p: x.p * fx / div }; });
        if (pts.length < 2) pts = state.pts.slice(-2).map(function (x) { return { d: x.d, p: x.p * fx / div }; });
        var W = fig.clientWidth, H = fig.clientHeight, padL = W < 520 ? 8 : 12, padR = W < 520 ? 8 : 12, padT = 18, padB = 26;
        var min = Infinity, max = -Infinity;
        pts.forEach(function (x) { if (x.p < min) min = x.p; if (x.p > max) max = x.p; });
        var span = max - min || 1; min -= span * 0.08; max += span * 0.08;
        var X = function (i) { return padL + i * (W - padL - padR) / (pts.length - 1); };
        var Y = function (p) { return padT + (max - p) * (H - padT - padB) / (max - min); };
        var line = pts.map(function (x, i) { return (i ? "L" : "M") + X(i).toFixed(1) + " " + Y(x.p).toFixed(1); }).join("");
        var area = line + "L" + X(pts.length - 1).toFixed(1) + " " + (H - padB) + "L" + X(0).toFixed(1) + " " + (H - padB) + "Z";
        var grid = "";
        for (var g = 0; g <= 3; g++) {
          var gy = padT + g * (H - padT - padB) / 3, gv = max - g * (max - min) / 3;
          grid += '<line x1="' + padL + '" x2="' + (W - padR) + '" y1="' + gy + '" y2="' + gy + '" class="cg"/>';
          grid += '<text x="' + (W - padR) + '" y="' + (gy - 5) + '" text-anchor="end" class="ct">' + esc(money(gv, cur, gv > 1000 ? 0 : 2)) + "</text>";
        }
        var ticks = "", tn = W < 520 ? 3 : 5;
        for (var t = 0; t < tn; t++) {
          var ti = Math.round(t * (pts.length - 1) / (tn - 1));
          var lbl = pts[ti].d.toLocaleDateString("en-GB", state.range > 400 ? { month: "short", year: "numeric" } : { day: "numeric", month: "short" });
          ticks += '<text x="' + X(ti) + '" y="' + (H - 7) + '" text-anchor="' + (t === 0 ? "start" : t === tn - 1 ? "end" : "middle") + '" class="ct">' + lbl + "</text>";
        }
        var last = pts[pts.length - 1];
        svg.setAttribute("viewBox", "0 0 " + W + " " + H);
        svg.innerHTML = '<defs><linearGradient id="cgrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9A24B" stop-opacity=".45"/><stop offset="1" stop-color="#C9A24B" stop-opacity="0"/></linearGradient></defs>' +
          grid + '<path d="' + area + '" fill="url(#cgrad)"/><path d="' + line + '" class="cl"/>' + ticks +
          '<circle cx="' + X(pts.length - 1) + '" cy="' + Y(last.p) + '" r="4.5" class="cdot"/>' +
          '<line class="cx" x1="0" x2="0" y1="' + padT + '" y2="' + (H - padB) + '" visibility="hidden"/><circle class="ch" r="5" visibility="hidden"/>';
        var first = pts[0].p, chg = (last.p / first - 1) * 100;
        /* A34: no percentage from the example series; a made-up change must never read as market history */
        if (state.status !== "live") { out(fig.parentNode, "rangechg", ""); } else
        out(fig.parentNode, "rangechg", '<span class="chg chg-' + (chg < 0 ? "down" : "up") + '">' + (chg < 0 ? "▼ " : "▲ ") + num(Math.abs(chg), 2) + "%</span> over the period shown");
        svg.onpointermove = function (e) {
          var r = svg.getBoundingClientRect(), x = e.clientX - r.left;
          var i = Math.max(0, Math.min(pts.length - 1, Math.round((x - padL) / (W - padL - padR) * (pts.length - 1))));
          var cx = $(".cx", svg), chh = $(".ch", svg);
          cx.setAttribute("x1", X(i)); cx.setAttribute("x2", X(i)); cx.setAttribute("visibility", "visible");
          chh.setAttribute("cx", X(i)); chh.setAttribute("cy", Y(pts[i].p)); chh.setAttribute("visibility", "visible");
          tip.hidden = false;
          tip.innerHTML = "<b>" + esc(money(pts[i].p, cur, 2)) + "</b>" + pts[i].d.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });
          var tx = X(i) + 12; if (tx > W - 150) tx = X(i) - 150;
          tip.style.left = tx + "px"; tip.style.top = Math.max(4, Y(pts[i].p) - 54) + "px";
        };
        svg.onpointerleave = function () { tip.hidden = true; $(".cx", svg).setAttribute("visibility", "hidden"); $(".ch", svg).setAttribute("visibility", "hidden"); };
      }
    });
  }

  /* ---------- tools ---------- */
  var TOOLS = {};

  TOOLS.value = function (root) {
    var cur = rootCur(root), k = +val(root, "karat") || 14, unit = val(root, "unit") || "g", w = n(root, "weight");
    var spot = GT.spotPerGram(SNAP, cur), r = GT.meltValue({ weight: w, unit: unit, karat: k, spotPerGram: spot });
    var pct = n(root, "offer") || 80;
    out(root, "value", money(r.value, cur, 2));
    out(root, "pure", trim(r.pureGrams, 3) + " g");
    out(root, "grams", trim(r.grams, 3) + " g");
    out(root, "perg", money(r.perGram, cur, 2));
    out(root, "offerpct", pct + "%");
    out(root, "offer", money(r.value * pct / 100, cur, 2));
    out(root, "range", money(r.value * 0.7, cur, 0) + " to " + money(r.value * 0.9, cur, 0));
    out(root, "formula", (unit === "g" ? "" : trim(w, 4) + " " + GT.UNITS[unit].short + " = " + trim(r.grams, 4) + " g<br>") +
      trim(r.grams, 4) + " g × " + (GT.purity(k) * 100).toFixed(GT.purity(k) === 0.9167 ? 2 : 1).replace(/\.0$/, "") + "% purity = " + trim(r.pureGrams, 4) + " g pure gold<br>" +
      trim(r.pureGrams, 4) + " g × " + money(spot, cur, 2) + " per gram (24K) = <b>" + money(r.value, cur, 2) + "</b>");
  };

  TOOLS.scrap = function (root) {
    var cur = rootCur(root), spot = GT.spotPerGram(SNAP, cur), items = [];
    $$("[data-lot]", root).forEach(function (r) {
      var i = r.getAttribute("data-lot");
      items.push({ weight: n(root, "w" + i), unit: val(root, "u" + i) || "g", karat: +val(root, "k" + i) || 14 });
    });
    var lot = GT.scrapLot(items, spot), pct = n(root, "offer") || 80;
    out(root, "value", money(lot.value, cur, 2));
    out(root, "grams", trim(lot.grams, 3) + " g (" + trim(GT.fromGrams(lot.grams, "dwt"), 2) + " dwt)");
    out(root, "pure", trim(lot.pureGrams, 3) + " g");
    out(root, "offerpct", pct + "%");
    out(root, "offer", money(lot.value * pct / 100, cur, 2));
    ["USD", "GBP", "CAD", "AUD"].forEach(function (c) { out(root, "lot-" + c, money(lot.pureGrams * GT.spotPerGram(SNAP, c), c, 2)); });
    out(root, "ktcur", esc(cur));
    [24, 22, 18, 14, 10, 9].forEach(function (k) { out(root, "kg-" + k, money(spot * GT.purity(k), cur, 2)); out(root, "kd-" + k, money(lot.perDwt(k), cur, 2)); });
    out(root, "formula", lot.rows.length ? lot.rows.map(function (r) {
      return trim(r.weight, 4) + " " + GT.UNITS[r.unit].short + " " + r.karat + "K = " + trim(r.grams, 4) + " g × " + (GT.purity(r.karat) * 100).toFixed(GT.purity(r.karat) === 0.9167 ? 2 : 1).replace(/\.0$/, "") + "% = " + trim(r.pureGrams, 4) + " g pure";
    }).join("<br>") + "<br>" + trim(lot.pureGrams, 4) + " g × " + money(spot, cur, 2) + " per gram (24K) = <b>" + money(lot.value, cur, 2) + "</b>" : "Enter a weight on at least one line.");
  };

  TOOLS.coins = function (root) {
    var cur = rootCur(root), spot = GT.spotPerGram(SNAP, cur), items = [], names = {};
    $$("[data-coin]", root).forEach(function (r) {
      var id = r.getAttribute("data-coin"), f = parseFloat(r.getAttribute("data-fine")) || 0;
      names[id] = (r.querySelector("b") || {}).textContent || id;
      out(root, "cm-" + id, money(f * spot, cur, 2));
      items.push({ id: id, fineGrams: f, qty: n(root, "q-" + id) });
    });
    var t = GT.coinMelt(items, spot), oz = GT.CONST.OZT;
    out(root, "cmcur", esc(cur));
    out(root, "value", money(t.value, cur, 2));
    out(root, "count", String(t.count));
    out(root, "pure", trim(t.pureGrams, 3) + " g (" + trim(t.pureGrams / oz, 4) + " troy oz)");
    ["USD", "GBP", "CAD", "AUD"].forEach(function (c) { out(root, "coin-" + c, money(t.pureGrams * GT.spotPerGram(SNAP, c), c, 2)); });
    out(root, "formula", t.rows.length ? t.rows.map(function (r) {
      return r.qty + " × " + esc(names[r.id]) + " = " + r.qty + " × " + trim(r.fineGrams, 4) + " g = " + trim(r.pureGrams, 4) + " g fine gold";
    }).join("<br>") + "<br>" + trim(t.pureGrams, 4) + " g × " + money(spot, cur, 2) + " per gram (24K) = <b>" + money(t.value, cur, 2) + "</b>" : "Type how many of at least one coin.");
  };

  TOOLS.convert = function (root) {
    var from = val(root, "from") || "g", v = n(root, "amount"), g = GT.toGrams(v, from);
    Object.keys(GT.UNITS).forEach(function (u) { out(root, "u-" + u, trim(GT.fromGrams(g, u), u === "kg" ? 6 : 4)); });
    $$("[data-unitrow]", root).forEach(function (r) { r.classList.toggle("is-from", r.getAttribute("data-unitrow") === from); });
    var cur = rootCur(root), k = +val(root, "karat") || 24;
    out(root, "worth", money(g * GT.karatPerGram(SNAP, cur, k), cur, 2));
    out(root, "worthk", k + "K");
    out(root, "formula", trim(v, 4) + " " + GT.UNITS[from].short + " × " + trim(GT.UNITS[from].g, 8) + " g = " + trim(g, 4) + " g");
  };

  TOOLS.jewel = function (root, src) {
    if (src === "taxPreset") root.querySelector('[name="tax"]').value = val(root, "taxPreset");
    var cur = rootCur(root), k = +val(root, "karat") || 22, unit = val(root, "unit") || "g";
    var spotRate = GT.karatPerGram(SNAP, cur, k);
    var custom = val(root, "rateMode") === "custom";
    var rateInput = root.querySelector('[name="rate"]');
    if (rateInput) { rateInput.disabled = !custom; if (!custom) rateInput.value = spotRate.toFixed(2); }
    var rate = custom ? n(root, "rate") : spotRate;
    var mt = val(root, "makingType") || "pct";
    out(root, "makingunit", mt === "pct" ? "%" : cur + " per gram");
    var r = GT.jewelleryBill({ weight: n(root, "weight"), unit: unit, ratePerGram: rate, makingType: mt, making: n(root, "making"), other: n(root, "other"), taxPct: n(root, "tax") });
    out(root, "gold", money(r.gold, cur, 2));
    out(root, "making", money(r.making, cur, 2));
    out(root, "other", money(r.other, cur, 2));
    out(root, "tax", money(r.tax, cur, 2));
    out(root, "taxpct", trim(n(root, "tax"), 2) + "%");
    out(root, "total", money(r.total, cur, 2));
    out(root, "perg", money(r.perGram, cur, 2));
    out(root, "over", num(r.overMetal, 1) + "%");
    out(root, "ratelabel", custom ? "Your jeweller's rate" : k + "K spot-based rate");
    out(root, "formula", "Gold: " + trim(r.grams, 3) + " g × " + money(rate, cur, 2) + " = " + money(r.gold, cur, 2) + "<br>" +
      "Making: " + (mt === "pct" ? trim(n(root, "making"), 2) + "% of gold value" : trim(r.grams, 3) + " g × " + money(n(root, "making"), cur, 2)) + " = " + money(r.making, cur, 2) + "<br>" +
      "Tax: " + trim(n(root, "tax"), 2) + "% × (gold + making + other) = " + money(r.tax, cur, 2) + "<br>" +
      "<b>Total = " + money(r.total, cur, 2) + "</b>");
  };

  TOOLS.zakat = function (root) {
    var cur = rootCur(root), unit = val(root, "unit") || "g", basis = val(root, "basis") || "gold";
    var holdings = [24, 22, 21, 18, 14].map(function (k) { return { k: k, grams: GT.toGrams(n(root, "g" + k), unit) }; });
    var gp = GT.spotPerGram(SNAP, cur), sp = GT.silverPerGram(SNAP, cur);
    var r = GT.zakat({ holdings: holdings, goldPerGram: gp, silverPerGram: sp, basis: basis, other: n(root, "other"), debts: n(root, "debts") });
    out(root, "zakat", money(r.zakat, cur, 2));
    out(root, "status", r.total === 0 ? "Enter your gold to begin." : r.due ? "Your wealth is at or above the nisab, so zakat is due on all of it." : "Your total is below the nisab, so no zakat is due on this amount.");
    root.classList.toggle("is-due", r.due);
    out(root, "zgold", r.due ? trim(r.zakatGoldGrams, 3) + " g of pure gold" : "None");
    var steps = [];
    r.lines.forEach(function (l) {
      steps.push("<li>" + l.k + "K: " + trim(l.grams, 3) + " g × " + (l.purity * 100).toFixed(l.purity === 0.9167 ? 2 : 1).replace(/\.0$/, "") + "% = " + trim(l.pure, 3) + " g pure, worth " + money(l.value, cur, 2) + "</li>");
    });
    if (!steps.length) steps.push("<li>No gold entered yet.</li>");
    steps.push("<li>Total pure gold: <b>" + trim(r.pure, 3) + " g</b> × " + money(gp, cur, 2) + " per gram = <b>" + money(r.goldValue, cur, 2) + "</b></li>");
    if (r.other) steps.push("<li>Plus cash and other zakatable assets: " + money(r.other, cur, 2) + " → total " + money(r.gross, cur, 2) + "</li>");
    if (r.debts) steps.push("<li>Minus debts due now: " + money(r.debts, cur, 2) + " → net " + money(r.total, cur, 2) + "</li>");
    steps.push("<li>Nisab (" + (basis === "silver" ? "595 g silver × " + money(sp, cur, 2) : "85 g gold × " + money(gp, cur, 2)) + ") = <b>" + money(r.nisab, cur, 2) + "</b></li>");
    steps.push("<li>" + (r.due ? money(r.total, cur, 2) + " is at or above the nisab. Zakat = 2.5% × " + money(r.total, cur, 2) + " = <b>" + money(r.zakat, cur, 2) + "</b>" : "Total is below the nisab. Zakat due: <b>" + money(0, cur, 2) + "</b>") + "</li>");
    out(root, "steps", steps.join(""));
    out(root, "nisab", money(r.nisab, cur, 2));
    out(root, "total", money(r.total, cur, 2));
  };

  TOOLS.karat = function (root, src) {
    var kEl = root.querySelector('[name="k"]'), pEl = root.querySelector('[name="pct"]'), mEl = root.querySelector('[name="mark"]');
    var purity;
    if (src === "pct") { purity = Math.min(100, n(root, "pct")) / 100; kEl.value = trim(purity * 24, 2); mEl.value = matchMark(purity); }
    else if (src === "mark") { var m = val(root, "mark"); if (m) { var kk = GT.KARATS.filter(function (x) { return x.mark === m; })[0]; kEl.value = kk.k; purity = kk.purity; pEl.value = trim(purity * 100, 2); } }
    else { var k = Math.min(24, n(root, "k")); purity = GT.purity(k); pEl.value = trim(purity * 100, 2); mEl.value = matchMark(purity); }
    if (purity === undefined) purity = GT.purity(n(root, "k"));
    var cur = rootCur(root), g = GT.spotPerGram(SNAP, cur) * purity;
    out(root, "perg", money(g, cur, 2)); out(root, "per10", money(g * 10, cur, 2)); out(root, "pertola", money(g * C.TOLA, cur, 2)); out(root, "peroz", money(g * C.OZT, cur, 2));
    out(root, "purity", trim(purity * 100, 2) + "%");
    out(root, "parts", trim(purity * 1000, 1) + " parts gold per 1,000");
    out(root, "formula", "Purity = karat ÷ 24 (standard grades use their legal fineness)<br>Value per gram = " + money(GT.spotPerGram(SNAP, cur), cur, 2) + " × " + trim(purity * 100, 2) + "% = <b>" + money(g, cur, 2) + "</b>");
    out(root, "table", GT.KARATS.map(function (x) {
      var on = Math.abs(x.purity - purity) < 0.0005 ? ' class="on"' : "";
      return "<tr" + on + "><th scope=row>" + x.k + "K</th><td>" + x.mark + "</td><td>" + x.shown + "</td><td>" + money(GT.spotPerGram(SNAP, cur) * x.purity, cur, 2) + "</td></tr>";
    }).join(""));
  };
  function matchMark(p) { var m = GT.KARATS.filter(function (x) { return Math.abs(x.purity - p) < 0.0005; })[0]; return m ? m.mark : ""; }

  var PRESETS = {
    IN: { cur: "INR", name: "India", duty: 6, prem: 0, tax: 3, note: "Starting values: 6% customs duty (basic duty plus agriculture cess) and 3% GST. Rates change in national budgets, so confirm the current figures." },
    PK: { cur: "PKR", name: "Pakistan", duty: 0, prem: 0, tax: 0, note: "Local rates are usually quoted per tola by jewellers' associations. For the most accurate result, enter your jeweller's quoted rate." },
    BD: { cur: "BDT", name: "Bangladesh", duty: 0, prem: 0, tax: 0, note: "Retail rates are set locally and include taxes. Enter your jeweller's quoted rate per gram for the most accurate result." },
    LK: { cur: "LKR", name: "Sri Lanka", duty: 0, prem: 0, tax: 0, note: "Enter your jeweller's quoted rate per gram, or add the local duty and tax you pay." },
    NP: { cur: "NPR", name: "Nepal", duty: 0, prem: 0, tax: 0, note: "Retail rates are quoted per tola locally. Enter your jeweller's quoted rate for the most accurate result." },
    GB: { cur: "GBP", name: "United Kingdom", duty: 0, prem: 0, tax: 20, note: "UK VAT of 20% applies to jewellery. Investment gold bars and coins are VAT exempt." },
    US: { cur: "USD", name: "United States", duty: 0, prem: 0, tax: 0, note: "There is no federal sales tax. Enter your state and local sales tax rate." },
    CA: { cur: "CAD", name: "Canada", duty: 0, prem: 0, tax: 5, note: "GST of 5% shown. Add your provincial sales tax, or enter your HST rate instead." },
    AU: { cur: "AUD", name: "Australia", duty: 0, prem: 0, tax: 10, note: "GST of 10% applies to jewellery. Investment-grade bullion is generally not subject to GST." },
    SA: { cur: "SAR", name: "Saudi Arabia", duty: 0, prem: 0, tax: 15, note: "VAT of 15% applies to jewellery. Investment gold of 99% purity or higher is zero rated." },
    EG: { cur: "EGP", name: "Egypt", duty: 0, prem: 0, tax: 0, note: "Enter your jeweller's quoted rate per gram, or the local taxes and fees you pay." },
    PH: { cur: "PHP", name: "Philippines", duty: 0, prem: 0, tax: 0, note: "Enter your jeweller's quoted rate per gram, or the local taxes and fees you pay." }
  };
  TOOLS.compare = function (root, src) {
    var code = val(root, "country") || "IN", p = PRESETS[code];
    if (src === "country") {
      root.querySelector('[name="hDuty"]').value = p.duty;
      root.querySelector('[name="hPremium"]').value = p.prem;
      root.querySelector('[name="hTax"]').value = p.tax;
      root.querySelector('[name="homeQuote"]').value = "";
    }
    var cur = p.cur, mode = val(root, "homeMode") || "est";
    root.classList.toggle("mode-quote", mode === "quote");
    var k = +val(root, "karat") || 22, grams = n(root, "grams");
    var r = GT.compare({
      grams: grams, karat: k, aedSpotG: GT.spotPerGram(SNAP, "AED"), homeSpotG: GT.spotPerGram(SNAP, cur), aedToHome: SNAP.fx[cur] / SNAP.fx.AED,
      dMaking: n(root, "dMaking"), dPremium: 0, dVatOn: val(root, "dVatOn"), dVat: 5,
      homeMode: mode, homeQuote: n(root, "homeQuote"), hMaking: n(root, "hMaking"), hTax: n(root, "hTax"), hDuty: n(root, "hDuty"), hPremium: n(root, "hPremium")
    });
    out(root, "cur", cur); out(root, "country", esc(p.name)); out(root, "note", esc(p.note));
    out(root, "spotAED", money(GT.spotPerGram(SNAP, "AED") * GT.purity(k), "AED", 2));
    out(root, "spotHome", money(GT.spotPerGram(SNAP, cur) * GT.purity(k), cur, 2));
    out(root, "metalD", money(r.dMetal, "AED", 2) + " <small>= " + money(r.dMetalHome, cur, 2) + "</small>");
    out(root, "metalH", money(r.hMetal, cur, 2));
    out(root, "dMakingV", money(r.dMaking * r.dTotalHome / (r.dTotalAED || 1), cur, 2));
    out(root, "dVatV", money(r.dVat * (SNAP.fx[cur] / SNAP.fx.AED), cur, 2));
    out(root, "dTotal", money(r.dTotalHome, cur, 2));
    out(root, "dTotalAED", money(r.dTotalAED, "AED", 2));
    out(root, "hBase", money(r.hParts.base, cur, 2));
    out(root, "hDutyV", money(r.hParts.duty + r.hParts.premium, cur, 2));
    out(root, "hMakingV", money(r.hParts.making, cur, 2));
    out(root, "hTaxV", money(r.hParts.tax, cur, 2));
    out(root, "hTotal", money(r.hTotal, cur, 2));
    var cheaper = Math.abs(r.diff) < 0.005 * (r.dTotalHome || 1) ? "About the same in both places on these inputs." :
      r.diff > 0 ? "Dubai is " + money(r.diff, cur, 2) + " (" + num(r.diffPct, 1) + "%) cheaper on these inputs." :
      p.name + " is " + money(-r.diff, cur, 2) + " (" + num(Math.abs(r.dTotalHome / r.hTotal - 1) * 100, 1) + "%) cheaper on these inputs.";
    out(root, "verdict", cheaper);
    out(root, "formula", "Spot-based value = grams × spot per gram × purity. Same metal, same value: " + money(r.dMetalHome, cur, 2) + " either way, before costs.<br>" +
      "Dubai estimate = metal + making charge" + (val(root, "dVatOn") ? " + 5% VAT" : "") + " = " + money(r.dTotalAED, "AED", 2) + " → " + money(r.dTotalHome, cur, 2) + "<br>" +
      (mode === "quote" ? "Home = grams × quoted rate + making + tax" : "Home estimate = metal + duty + premium + making + tax") + " = " + money(r.hTotal, cur, 2));
  };

  TOOLS.save = function (root) {
    var cur = rootCur(root), k = +val(root, "karat") || 24, unit = val(root, "unit") || "g";
    var target = val(root, "by"), months;
    var now = new Date();
    if (target) { var parts = target.split("-"); months = GT.monthsBetween(now, new Date(+parts[0], +parts[1] - 1, 28)); }
    else months = 12;
    var r = GT.savingsPlan({ target: n(root, "target"), unit: unit, karat: k, owned: n(root, "owned"), months: months, spotPerGram: GT.spotPerGram(SNAP, cur) });
    out(root, "monthly", money(r.monthly, cur, 2));
    out(root, "months", r.months + (r.months === 1 ? " month" : " months"));
    out(root, "cost", money(r.cost, cur, 2));
    out(root, "gap", trim(r.gapPure, 3) + " g pure gold");
    out(root, "scen", r.scenarios.map(function (s) {
      return "<tr" + (s.shift === 0 ? ' class="on"' : "") + "><th scope=row>" + (s.shift === 0 ? "Today's price" : (s.shift > 0 ? "+" : "") + s.shift + "%") + "</th><td>" + money(s.monthly, cur, 2) + "</td></tr>";
    }).join(""));
    out(root, "formula", "Gold still needed = (target − owned) × purity = " + trim(r.gapPure, 3) + " g pure<br>Cost at today's price = " + trim(r.gapPure, 3) + " g × " + money(GT.spotPerGram(SNAP, cur), cur, 2) + " = " + money(r.cost, cur, 2) + "<br>Monthly = " + money(r.cost, cur, 2) + " ÷ " + r.months + " = <b>" + money(r.monthly, cur, 2) + "</b>");
  };

  /* Gold price on a date (A29, task 202612091039). Reads the live daily history only; with the example series it shows
     nothing. Past prices convert only at a fixed dollar peg or at the rate the reader enters, never at today's rate. */
  TOOLS.ondate = function (root) {
    var isoD = function (d) { return d.toISOString().slice(0, 10); };
    var dayTxt = function (d) { return d.toLocaleDateString("en-GB", { weekday: "short", day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }); };
    if (!root._hp) {
      root._hp = GT.loadHistory().then(function (h) {
        var t = isoD(new Date());
        root._h = { status: h.status, pts: h.status === "live" ? h.points.filter(function (x) { return isoD(x.d) < t; }) : [] };
        var pts = root._h.pts, inp = root.querySelector('[name="date"]');
        if (pts.length) {
          var first = isoD(pts[0].d), last = isoD(pts[pts.length - 1].d), q = new URLSearchParams(location.search);
          inp.min = first; inp.max = last;
          var qd = q.get("date"), qc = (q.get("cur") || "").toUpperCase(), qk = q.get("k");
          if (qd && qd >= first && qd <= last) inp.value = qd;
          else if (!inp.value) { var y = new Date(pts[pts.length - 1].d); y.setUTCFullYear(y.getUTCFullYear() - 1); inp.value = isoD(y) < first ? first : isoD(y); }
          if (validCur(qc)) root.querySelector("[data-cur-select]").value = qc;
          var kr = qk && root.querySelector('[name="karat"][value="' + (+qk) + '"]'); if (kr) kr.checked = true;
        }
        TOOLS.ondate(root);
      });
      return;
    }
    var h = root._h; if (!h) return;
    var clear = function (msg) { ["oz", "g10", "tola", "chg", "around", "formula"].forEach(function (k) { out(root, k, ""); }); out(root, "pergram", "…"); out(root, "note", msg); };
    if (!h.pts.length) { clear("The daily price history is not loading right now, so this tool shows no figures rather than example ones. Please try again later."); return; }
    var pick = val(root, "date"), pts = h.pts, r = GT.closeOnDate(pts, pick);
    var firstD = pts[0].d, lastP = pts[pts.length - 1];
    out(root, "src", 'Daily closing spot prices from <a href="https://xaus.com" rel="noopener">xaus.com</a>, in US dollars per troy ounce. History available: ' + esc(dayTxt(firstD)) + " to " + esc(dayTxt(lastP.d)) + ".");
    if (!r) { clear("Pick a date from " + dayTxt(firstD) + " to " + dayTxt(lastP.d) + ", the range of our daily history."); return; }
    var cur = rootCur(root), k = +val(root, "karat") || 24, pur = GT.purity(k), rate = 1, show = cur, how = "";
    var user = n(root, "rate"), fxBox = root.querySelector('[data-o="fxfield"]');
    if (cur === "USD") { if (fxBox) fxBox.hidden = true; }
    else if (GT.PEGS[cur]) { rate = GT.PEGS[cur]; how = "converted at the fixed peg of " + rate + " " + cur + " to 1 US dollar"; if (fxBox) fxBox.hidden = true; }
    else {
      if (fxBox) fxBox.hidden = false;
      if (user > 0) { rate = user; how = "converted at the rate you entered, " + trim(user, 6) + " " + cur + " to 1 US dollar"; }
      else { show = "USD"; how = "shown in US dollars: enter the dollar rate in " + esc(curName(cur)) + " for that date to convert"; }
    }
    var g = r.p / C.OZT * pur * rate;
    out(root, "when", "Gold price on " + esc(dayTxt(r.d)) + ", " + k + "K");
    out(root, "pergram", money(g, show, 2));
    out(root, "pergramlbl", "per gram of " + k + "K, " + esc(curName(show)) + (how ? ", " + how : ""));
    out(root, "oz", money(g * C.OZT, show, 2));
    out(root, "g10", money(g * 10, show, 2));
    out(root, "tola", money(g * C.TOLA, show, 2));
    var pct = (lastP.p / r.p - 1) * 100;
    out(root, "chg", r.i === pts.length - 1 ? "This is the latest close" :
      (pct >= 0 ? "+" : "") + num(pct, 1) + "% in US dollars, to " + money(lastP.p, "USD", 2) + " an ounce on " + esc(dayTxt(lastP.d)) + (GT.PEGS[cur] ? " (the same in " + esc(curName(cur)) + "s at the peg)" : ""));
    out(root, "note", (r.exact ? "" : "No close on " + esc(dayTxt(new Date(pick + "T12:00:00Z"))) + ": markets were shut. This is the last close before it. ") +
      "Spot price for the metal, before dealer premium, making charges and tax. Keep it as a reference for your records; it is not a valuation. For tax or probate, use the price your tax office or valuer names.");
    var rows = "";
    for (var i = Math.max(0, r.i - 3); i <= Math.min(pts.length - 1, r.i + 3); i++) {
      rows += "<tr" + (i === r.i ? ' class="on"' : "") + "><th scope=row>" + esc(dayTxt(pts[i].d)) + "</th><td>" + money(pts[i].p, "USD", 2) + "</td><td>" + money(pts[i].p / C.OZT, "USD", 2) + "</td></tr>";
    }
    out(root, "around", rows);
    out(root, "formula", "Per gram = close per ounce ÷ 31.1035 × purity" + (rate !== 1 ? " × dollar rate" : "") + "<br>= " + money(r.p, "USD", 2) + " ÷ 31.1035 × " + num(pur * 100, 2) + "%" +
      (rate !== 1 ? " × " + trim(rate, 6) : "") + " = <b>" + money(g, show, 2) + "</b>");
    try { var q = new URLSearchParams(location.search); q.set("date", pick); q.set("cur", cur); q.set("k", k); history.replaceState(null, "", location.pathname + "?" + q.toString()); } catch (e) {}
  };

  function initTools() {
    $$("[data-tool]").forEach(function (root) {
      var type = root.getAttribute("data-tool"), fn = TOOLS[type];
      if (!fn) return;
      var run = function (e) {
        var src = e && e.target && e.target.name;
        if (e && e.type === "input" && e.target.tagName === "SELECT") return;
        fn(root, src || undefined);
      };
      root.addEventListener("input", run);
      root.addEventListener("change", run);
      root.addEventListener("gt:local", function () { fn(root); });
      root.addEventListener("submit", function (e) { e.preventDefault(); });
      document.addEventListener("gt:cur", function () { fn(root); });
      if (type === "compare") fn(root, "country"); else fn(root);
      root.classList.add("is-ready");
    });
    // savings planner: default target date 24 months ahead
    $$('[data-tool="save"] [name="by"]').forEach(function (el) {
      if (!el.value) { var d = new Date(); d.setMonth(d.getMonth() + 24); el.value = d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0"); el.dispatchEvent(new Event("change", { bubbles: true })); }
      var min = new Date(); min.setMonth(min.getMonth() + 1); el.min = min.getFullYear() + "-" + String(min.getMonth() + 1).padStart(2, "0");
    });
  }

  /* ---------- forms (Netlify Forms) ---------- */
  function initForms() {
    $$("form[data-netlify]").forEach(function (f) {
      f.addEventListener("submit", function (e) {
        e.preventDefault();
        var msg = $(".form-msg", f);
        if (!f.checkValidity()) { f.reportValidity(); return; }
        if (document.documentElement.getAttribute("data-mode") === "preview") {
          msg.textContent = "This is the preview. On the live site this form sends securely through Netlify.";
          msg.hidden = false; return;
        }
        var data = new URLSearchParams(new FormData(f)).toString();
        var btn = $("button[type=submit]", f); if (btn) btn.disabled = true;
        fetch(GT.config.forms.endpoint, { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: data })
          .then(function (r) { if (!r.ok) throw 0; f.reset(); msg.textContent = f.getAttribute("data-success") || "Thank you. We have received your details."; var nx = $(".form-next", f); if (nx) nx.hidden = false; })
          .catch(function () { msg.textContent = "Something went wrong. Please try again in a moment."; })
          .then(function () { msg.hidden = false; if (btn) btn.disabled = false; });
      });
    });
    // prefill alert currency
    $$('form [name="currency"][data-cur-select]').forEach(function (s) { s.value = getCur(); });
  }

  /* ---------- nav, motion ---------- */
  function initNav() {
    var b = $(".nav-toggle"), nav = $("#site-nav");
    if (b && nav) b.addEventListener("click", function () {
      var open = b.getAttribute("aria-expanded") !== "true";
      b.setAttribute("aria-expanded", open); document.body.classList.toggle("nav-open", open);
    });
  }
  function initMotion() {
    var els = $$(".anim");
    if (!("IntersectionObserver" in window)) { els.forEach(function (e) { e.classList.add("run"); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { en.target.classList.toggle("run", en.isIntersecting); });
    }, { rootMargin: "60px" });
    els.forEach(function (e) { io.observe(e); });
  }
  function initYear() { $$("[data-year]").forEach(function (e) { e.textContent = new Date().getFullYear(); }); }

  // alert form: show today's 24K price per gram next to the target field
  function paintAlertNow() {
    $$("[data-alert-now]").forEach(function (el) {
      var f = el.closest("form"), s = f && f.querySelector('[name="currency"]'), cur = s ? s.value : getCur();
      var v = GT.spotPerGram(SNAP, cur);
      if (!isFinite(v) || v <= 0) return;
      el.textContent = "24K now: " + money(v, cur, 2) + " per gram" + (SNAP.status === "live" ? "" : SNAP.status === "reported" ? " (last reported price)" : " (example figures)") + ". We email you once when it reaches your target.";
    });
  }
  /* ---------- silver boards and table (A29, /silver-price/) ----------
     Painted only from a real live silver price; otherwise the dated reference figures in the HTML stay. */
  var FINE = [[999, "Fine silver", 0.999], [958, "Britannia", 0.958], [925, "Sterling", 0.925], [900, "Coin silver", 0.9], [800, "800 silver", 0.8]];
  function silverStamp() {
    var t = SNAP.updated, when = t ? t.toLocaleString("en-GB", { hour: "2-digit", minute: "2-digit", day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }) + " UTC" : "";
    return '<span class="badge badge-live"><i></i>' + (SNAP.stale ? "Last price" : "Live") + '</span><span>Silver: ' + esc(SNAP.source) + (when ? ", " + esc(when) : "") + "." +
      (SNAP.fxSource === "ExchangeRate-API" ? ' Currency rates: <a href="https://www.exchangerate-api.com" rel="noopener">Rates By Exchange Rate API</a>.' : "") + "</span>";
  }
  function paintSilver() {
    if (!SNAP.silverLive) return;
    $$("[data-silver-board]").forEach(function (b) {
      var cur = b.getAttribute("data-fixed-cur") || "USD", g = GT.silverPerGram(SNAP, cur);
      $$("[data-s]", b).forEach(function (el) {
        var k = el.getAttribute("data-s");
        if (k === "oz") el.innerHTML = money(g * C.OZT, cur, 2);
        else if (k === "g") el.innerHTML = money(g, cur, 2);
        else if (k === "tola") el.innerHTML = money(g * C.TOLA, cur, 2);
        else if (k === "kg") el.innerHTML = money(g * 1000, cur, 0);
        else if (k === "ratio") el.textContent = "Gold to silver ratio " + num(SNAP.usdPerOz / SNAP.silverUsdPerOz, 1);
        else if (k === "rows") el.innerHTML = FINE.map(function (f) {
          var v = g * f[2];
          return "<tr><th scope=row>" + f[0] + " <small>" + f[1] + "</small></th><td>" + money(v, cur, 2) + "</td><td>" + money(v * 10, cur, 2) + "</td><td>" + money(v * C.TOLA, cur, 2) + "</td><td>" + money(v * C.OZT, cur, 2) + "</td><td>" + money(v * 1000, cur, 0) + "</td></tr>";
        }).join("");
      });
      $$("[data-sstamp]", b).forEach(function (el) { el.innerHTML = silverStamp(); });
    });
    $$("[data-silver-table] tbody tr").forEach(function (tr) {
      var b = tr.querySelector("th b"), cur = b && b.textContent, td = tr.querySelectorAll("td");
      if (!cur || !validCur(cur) || td.length < 4) return;
      var g = GT.silverPerGram(SNAP, cur);
      td[0].innerHTML = money(g, cur, 2); td[1].innerHTML = money(g * 0.925, cur, 2); td[2].innerHTML = money(g * C.OZT, cur, 2); td[3].innerHTML = money(g * 1000, cur, 0);
    });
    $$("[data-sstamp-text]").forEach(function (el) { el.innerHTML = silverStamp(); });
  }
  function paintAll() { paintStamps(); paintSilver(); paintTicker(); paintBoards(); paintCurTable(); paintKaratTables(); paintAlertNow(); }

  initNav(); initMotion(); initYear(); fillCurSelects(); initForms();
  GT.loadPrices().then(function (snap) {
    SNAP = snap; GT.SNAP = snap;
    document.documentElement.setAttribute("data-feed", snap.status);
    paintAll(); initTools(); initCharts();
    document.addEventListener("gt:cur", paintAll);
  });
})();
