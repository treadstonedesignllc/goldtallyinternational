/*! Gold Tally International gold price widget. Free to embed.
 * <script src="https://www.goldtallyinternational.com/widget/gold-price.js" data-currency="BDT" data-unit="vori" data-karats="22,21,18" data-theme="dark" async></script>
 * Live spot gold price converted to your currency, by karat. Prices are spot-based, before making charges and tax.
 * The credit link stays rel="nofollow" with a brand-only anchor: Google treats followed or keyword-rich links
 * in distributed widgets as a link scheme. Its value is referral visits and brand exposure, not PageRank. (A35) */
(function () {
  "use strict";
  var SITE = "https://www.goldtallyinternational.com";
  var OZT = 31.1034768, UNITS = { g: [1, "gram"], "10g": [10, "10 grams"], tola: [11.6638, "tola"], vori: [11.664, "vori"], oz: [OZT, "troy ounce"], kg: [1000, "kilogram"] };
  var PUR = { 24: 1, 23: 0.958, 22: 0.9167, 21: 0.875, 20: 0.833, 18: 0.75, 14: 0.585, 10: 0.417, 9: 0.375 };
  var scripts = document.querySelectorAll('script[src*="/widget/gold-price.js"]:not([data-gt-done])');

  function cache(key, url, maxAge) {
    try { var c = JSON.parse(localStorage.getItem(key) || "null"); if (c && Date.now() - c.t < maxAge) return Promise.resolve(c.v); } catch (e) { /* storage blocked */ }
    return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (v) {
      try { localStorage.setItem(key, JSON.stringify({ t: Date.now(), v: v })); } catch (e) { /* storage blocked */ }
      return v;
    });
  }

  var dataP = Promise.all([cache("gtw.spot", "https://xaus.com/api/v1/spot", 5 * 60e3), cache("gtw.fx", "https://open.er-api.com/v6/latest/USD", 6 * 36e5)]);

  Array.prototype.forEach.call(scripts, function (s) {
    s.setAttribute("data-gt-done", "1");
    var cur = (s.getAttribute("data-currency") || "USD").toUpperCase();
    var unitKey = (s.getAttribute("data-unit") || "g").toLowerCase(); if (!UNITS[unitKey]) unitKey = "g";
    var karats = (s.getAttribute("data-karats") || "24,22,21,18").split(",").map(function (k) { return parseInt(k, 10); }).filter(function (k) { return PUR[k]; });
    var dark = (s.getAttribute("data-theme") || "dark") !== "light";
    var host = document.createElement("div"); host.className = "gold-tally-widget"; host.style.maxWidth = (s.getAttribute("data-width") || "360") + "px";
    s.parentNode.insertBefore(host, s.nextSibling);
    var root = host.attachShadow ? host.attachShadow({ mode: "open" }) : host;
    var bg = dark ? "#0F0E0C" : "#FFFCF6", fg = dark ? "#F6F1E6" : "#0F0E0C", mu = dark ? "#A99E88" : "#5A5246", ln = dark ? "#2E2A22" : "#E6DBC3";
    root.innerHTML = '<style>:host{display:block}.w{font:15px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;background:' + bg + ";color:" + fg + ";border:1px solid " + (dark ? "#3A3326" : "#D9CBAA") + ';border-radius:16px;padding:16px 18px;box-shadow:0 10px 30px -18px rgba(0,0,0,.5)}' +
      ".h{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin:0 0 10px}.h b{font:700 17px Georgia,serif;color:#C9A24B}.h span{font-size:12px;color:" + mu + "}" +
      "table{width:100%;border-collapse:collapse}td{padding:8px 0;border-top:1px solid " + ln + "}td:last-child{text-align:right;font-weight:700;font-variant-numeric:tabular-nums}td small{color:" + mu + ";font-weight:400}" +
      ".f{display:flex;justify-content:space-between;gap:8px;margin-top:10px;font-size:11.5px;color:" + mu + "}a{color:#C9A24B;text-decoration:none;font-weight:600}a:hover{text-decoration:underline}.e{color:" + mu + ";font-size:13px}</style>" +
      '<div class="w" role="region" aria-label="Gold price today"><p class="h"><b>Gold price today</b><span>' + cur + " per " + UNITS[unitKey][1] + '</span></p><div class="t"><p class="e">Loading live prices…</p></div>' +
      '<p class="f"><span class="u"></span><a href="' + SITE + "/gold-price/" + cur.toLowerCase() + '/" target="_blank" rel="nofollow noopener">Source: Gold Tally International</a></p></div>';
    var t = root.querySelector(".t"), u = root.querySelector(".u");
    dataP.then(function (r) {
      var spot = +r[0].spot_usd_oz, rate = r[1].rates && r[1].rates[cur];
      if (!spot || !rate) throw new Error("no data");
      var perG = spot / OZT * rate, m = UNITS[unitKey][0], fmt;
      try { fmt = new Intl.NumberFormat(undefined, { style: "currency", currency: cur, maximumFractionDigits: perG * m > 1000 ? 0 : 2 }); } catch (e) { fmt = { format: function (v) { return cur + " " + v.toFixed(2); } }; }
      t.innerHTML = "<table>" + karats.map(function (k) { return "<tr><td>" + k + "K <small>" + Math.round(PUR[k] * 1000) + "</small></td><td>" + fmt.format(perG * PUR[k] * m) + "</td></tr>"; }).join("") + "</table>";
      var at = r[0].price_as_of ? new Date(r[0].price_as_of) : new Date();
      u.textContent = "Spot-based, before making charges · " + at.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
    }).catch(function () { t.innerHTML = '<p class="e">Live prices are unavailable right now. <a href="' + SITE + '/gold-price/" target="_blank" rel="nofollow noopener">See today\'s gold price</a></p>'; });
  });
})();
