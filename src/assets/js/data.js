/* Gold Tally International data layer.
 * GT.loadPrices() always resolves to one snapshot object:
 * { status: "live" | "reported" | "sample", usdPerOz, prevUsdPerOz, silverUsdPerOz, fx: {CODE: units per USD},
 *   updated: Date, source: string }
 * With the feed unreachable it returns the last reported price (status "reported", see reportedSnapshot);
 * with the feed disabled, or no reported price under 72 hours old, the example set below, marked "sample".
 */
(function () {
  var GT = window.GT = window.GT || {};

  GT.currencies = [
    ["USD", "US dollar", "United States"],
    ["EUR", "Euro", "Eurozone"],
    ["GBP", "British pound", "United Kingdom"],
    ["AED", "UAE dirham", "United Arab Emirates"],
    ["SAR", "Saudi riyal", "Saudi Arabia"],
    ["QAR", "Qatari riyal", "Qatar"],
    ["KWD", "Kuwaiti dinar", "Kuwait"],
    ["BHD", "Bahraini dinar", "Bahrain"],
    ["OMR", "Omani rial", "Oman"],
    ["INR", "Indian rupee", "India"],
    ["PKR", "Pakistani rupee", "Pakistan"],
    ["BDT", "Bangladeshi taka", "Bangladesh"],
    ["LKR", "Sri Lankan rupee", "Sri Lanka"],
    ["NPR", "Nepalese rupee", "Nepal"],
    ["CAD", "Canadian dollar", "Canada"],
    ["AUD", "Australian dollar", "Australia"],
    ["NZD", "New Zealand dollar", "New Zealand"],
    ["SGD", "Singapore dollar", "Singapore"],
    ["MYR", "Malaysian ringgit", "Malaysia"],
    ["HKD", "Hong Kong dollar", "Hong Kong"],
    ["CNY", "Chinese yuan", "China"],
    ["JPY", "Japanese yen", "Japan"],
    ["CHF", "Swiss franc", "Switzerland"],
    ["ZAR", "South African rand", "South Africa"],
    ["TRY", "Turkish lira", "Türkiye"],
    ["EGP", "Egyptian pound", "Egypt"],
    ["NGN", "Nigerian naira", "Nigeria"],
    ["KES", "Kenyan shilling", "Kenya"],
    ["PHP", "Philippine peso", "Philippines"],
    ["IDR", "Indonesian rupiah", "Indonesia"],
    ["THB", "Thai baht", "Thailand"],
    ["SEK", "Swedish krona", "Sweden"],
    ["NOK", "Norwegian krone", "Norway"],
    ["DKK", "Danish krone", "Denmark"],
    ["MXN", "Mexican peso", "Mexico"],
    ["BRL", "Brazilian real", "Brazil"]
  ];

  /* EXAMPLE SET. Illustrative figures used until a licensed feed is connected.
     Never shown without the "Example figures, not live" label. */
  GT.sample = {
    usdPerOz: 3565.50,
    prevUsdPerOz: 3588.00,
    silverUsdPerOz: 41.20,
    fx: {
      USD: 1, EUR: 0.86, GBP: 0.75, AED: 3.6725, SAR: 3.75, QAR: 3.64, KWD: 0.3055, BHD: 0.376,
      OMR: 0.3845, INR: 88.40, PKR: 281.50, BDT: 122.20, LKR: 302.00, NPR: 141.40, CAD: 1.39,
      AUD: 1.53, NZD: 1.72, SGD: 1.30, MYR: 4.22, HKD: 7.79, CNY: 7.12, JPY: 150.00, CHF: 0.80,
      ZAR: 17.60, TRY: 41.50, EGP: 48.30, NGN: 1500.00, KES: 129.20, PHP: 57.00, IDR: 16500,
      THB: 32.30, SEK: 9.40, NOK: 10.00, DKK: 6.42, MXN: 18.60, BRL: 5.40
    }
  };

  function sampleSnapshot() {
    return {
      status: "sample",
      usdPerOz: GT.sample.usdPerOz,
      prevUsdPerOz: GT.sample.prevUsdPerOz,
      silverUsdPerOz: GT.sample.silverUsdPerOz,
      fx: GT.sample.fx,
      updated: null,
      source: "Gold Tally International example set"
    };
  }

  function ssGet(k, maxAge) {
    try { var v = JSON.parse(sessionStorage.getItem(k)); if (v && Date.now() - v.t < maxAge * 1000) return v.d; } catch (e) {}
    return null;
  }
  function ssSet(k, d, persist) { try { (persist ? localStorage : sessionStorage).setItem(k, JSON.stringify({ t: Date.now(), d: d })); } catch (e) {} }
  function lsGet(k, maxAge) {
    try { var v = JSON.parse(localStorage.getItem(k)); if (v && Date.now() - v.t < maxAge * 1000) return v.d; } catch (e) {}
    return null;
  }
  function getJSON(url, key, maxAge, persist) {
    var hit = persist ? lsGet(key, maxAge) : ssGet(key, maxAge);
    if (hit) return Promise.resolve(hit);
    var ctl = typeof AbortController !== "undefined" ? new AbortController() : null;
    if (ctl) setTimeout(function () { ctl.abort(); }, 6000);
    return fetch(url, { headers: { Accept: "application/json" }, signal: ctl ? ctl.signal : undefined }).then(function (r) {
      if (!r.ok) throw new Error(r.status); return r.json();
    }).then(function (j) { ssSet(key, j, persist); return j; });
  }
  var histCache = null;
  function rawHistory() {
    var cfg = GT.config.feed;
    if (!histCache) histCache = getJSON(cfg.historyUrl, "gt-hist", 21600, true).then(function (h) {
      if (!h || !h.points || !h.points.length) throw new Error("no history");
      return h.points;
    });
    return histCache;
  }
  function todayUTC() { return new Date().toISOString().slice(0, 10); }

  function directSnapshot() {
    var cfg = GT.config.feed;
    return Promise.all([
      getJSON(cfg.spotUrl, "gt-spot", cfg.cacheSeconds || 60),
      getJSON(cfg.fxUrl, "gt-fx", 21600, true),
      rawHistory().catch(function () { return null; })
    ]).then(function (r) {
      var spot = r[0], fxr = r[1], hist = r[2];
      var oz = +(spot.spot_usd_oz || (spot.xau && spot.xau.price));
      if (!(oz > 100) || !fxr || fxr.result !== "success" || !fxr.rates) throw new Error("bad data");
      var fx = { USD: 1 };
      GT.currencies.forEach(function (c) { var v = +fxr.rates[c[0]]; fx[c[0]] = v > 0 ? v : GT.sample.fx[c[0]]; });
      var prev = oz;
      if (hist) {
        var t = todayUTC(), i = hist.length - 1;
        while (i > 0 && hist[i].d >= t) i--;
        prev = +hist[i].c || oz;
      }
      var silver = +(spot.silver_usd_oz || (spot.xag && spot.xag.price));
      return {
        status: "live", usdPerOz: oz, prevUsdPerOz: prev,
        silverUsdPerOz: silver > 1 ? silver : GT.sample.silverUsdPerOz,
        silverLive: silver > 1, // silver pages paint only a real silver price, never the example figure (A29)
        fx: fx, rates: fxr.rates,
        updated: new Date(spot.price_as_of || spot.updated_at || Date.now()),
        fxUpdated: fxr.time_last_update_utc ? new Date(fxr.time_last_update_utc) : null,
        stale: !!spot.stale,
        source: "xaus.com", fxSource: "ExchangeRate-API"
      };
    });
  }

  /* Fallback when the live feed fails (A29, task 202612090525): the last reported spot price from our own
     Gold Market Signal brief (market-brief.json price_note, the same sentence and 72 hour limit the server uses
     for the HTML reference price) with the dated exchange rates in fx-ref.json. Marked status "reported" and
     labelled "Last reported price" with its date. Silver stays out (silverLive false). If either file is
     missing, older than 72 hours or lacks a currency, the example set is used as before. */
  function fresh(iso, hours) { var t = Date.parse(iso || ""); return t > 0 && Date.now() - t < hours * 3600000; }
  function reportedSnapshot() {
    return Promise.all([
      getJSON("/data/market-brief.json", "gt-brief", 1800),
      getJSON("/data/fx-ref.json", "gt-fxref", 21600)
    ]).then(function (r) {
      var b = r[0] || {}, f = r[1] || {};
      var m = /[Ss]pot gold\b[^$]{0,40}\$([0-9][0-9,]*(?:\.[0-9]+)?) an ounce/.exec(b.price_note || "");
      var oz = m ? +m[1].replace(/,/g, "") : 0;
      if (!(oz > 500 && oz < 50000) || !fresh(b.updated, 72) || !f.rates || !fresh(f.updated, 72)) throw new Error("no reported price");
      var fx = { USD: 1 };
      GT.currencies.forEach(function (c) { var v = +f.rates[c[0]]; if (!(v > 0)) throw new Error("no rate " + c[0]); fx[c[0]] = v; });
      return {
        status: "reported", usdPerOz: oz, prevUsdPerOz: oz,
        silverUsdPerOz: GT.sample.silverUsdPerOz, silverLive: false,
        fx: fx, rates: f.rates,
        updated: new Date(b.updated), fxUpdated: new Date(f.updated),
        source: "Gold Market Signal brief", fxSource: "ExchangeRate-API"
      };
    });
  }
  function fallback() { return reportedSnapshot().catch(function () { return sampleSnapshot(); }); }

  var cache = null;
  GT.loadPrices = function () {
    if (cache) return cache;
    var cfg = (GT.config && GT.config.feed) || {};
    if (!cfg.enabled || location.protocol === "file:") {
      cache = Promise.resolve(sampleSnapshot());
      return cache;
    }
    if (cfg.mode === "direct") {
      cache = directSnapshot().catch(fallback);
      return cache;
    }
    cache = fetch(cfg.endpoint, { headers: { Accept: "application/json" } })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (d) {
        if (!d || !d.usdPerOz || !d.fx) throw new Error("bad feed");
        return {
          status: "live",
          usdPerOz: +d.usdPerOz,
          prevUsdPerOz: +d.prevUsdPerOz || +d.usdPerOz,
          silverUsdPerOz: +d.silverUsdPerOz || GT.sample.silverUsdPerOz,
          silverLive: +d.silverUsdPerOz > 1,
          fx: d.fx,
          updated: d.updated ? new Date(d.updated) : new Date(),
          source: d.source || cfg.sourceLabel || "Licensed market feed"
        };
      })
      .catch(fallback);
    return cache;
  };

  /* Example history: a seeded random walk that ends on the example spot price.
     Shown only with the label "Example series. Not real market history." */
  GT.sampleHistory = function (days) {
    var n = days || 365, out = new Array(n), seed = 20261205;
    function rnd() { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; }
    var v = GT.sample.usdPerOz;
    out[n - 1] = v;
    out[n - 2] = GT.sample.prevUsdPerOz;
    v = out[n - 2];
    for (var i = n - 3; i >= 0; i--) {
      var step = (rnd() - 0.5) * 0.018 - 0.0009;
      v = v * (1 + step);
      out[i] = Math.round(v * 100) / 100;
    }
    var today = new Date(); today.setHours(12, 0, 0, 0);
    return out.map(function (p, i) {
      var d = new Date(today); d.setDate(today.getDate() - (n - 1 - i));
      return { d: d, p: p };
    });
  };

  GT.loadHistory = function () {
    var cfg = (GT.config && GT.config.feed) || {};
    if (!cfg.enabled || location.protocol === "file:") return Promise.resolve({ status: "sample", points: GT.sampleHistory(365) });
    if (cfg.mode === "direct") {
      return rawHistory().then(function (pts) {
        return { status: "live", points: pts.filter(function (x) { return +x.c > 0; }).map(function (x) { return { d: new Date(x.d + "T12:00:00Z"), p: +x.c }; }) };
      }).catch(function () { return { status: "sample", points: GT.sampleHistory(365) }; });
    }
    return fetch(cfg.historyEndpoint)
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (d) {
        return { status: "live", points: d.points.map(function (x) { return { d: new Date(x.d), p: +x.p }; }) };
      })
      .catch(function () { return { status: "sample", points: GT.sampleHistory(365) }; });
  };
})();
