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

/* Gold Tally International calculation core. Pure functions, no DOM. Every formula shown on the site lives here. */
(function () {
  var GT = window.GT = window.GT || {};

  var C = GT.CONST = {
    OZT: 31.1034768,       // grams in one troy ounce
    TOLA: 11.6638,         // grams in one tola
    VORI: 11.664,          // grams in one vori (bhori), Bangladesh, as BAJUS uses it
    PAVAN: 8,              // grams in one jewellers' pavan or sovereign (South India, Sri Lanka pawn)
    DWT: 1.55517384,       // grams in one pennyweight
    KG: 1000,
    TAEL_HK: 37.429,       // Hong Kong tael (leung)
    TAEL_CN: 50,           // mainland China market tael (liang)
    AVOZ: 28.349523125,    // avoirdupois ounce, not used for gold
    NISAB_GOLD_G: 85,
    NISAB_SILVER_G: 595,
    ZAKAT_RATE: 0.025
  };

  // Purity used for calculation. 24K is calculated as 1.0 (sold as 99.9% fine).
  GT.KARATS = [
    { k: 24, purity: 1.0,    shown: "99.9%",  mark: "999" },
    { k: 22, purity: 0.9167, shown: "91.67%", mark: "916" },
    { k: 21, purity: 0.875,  shown: "87.5%",  mark: "875" },
    { k: 18, purity: 0.75,   shown: "75%",    mark: "750" },
    { k: 14, purity: 0.585,  shown: "58.5%",  mark: "585" },
    { k: 10, purity: 0.417,  shown: "41.7%",  mark: "417" },
    { k: 9,  purity: 0.375,  shown: "37.5%",  mark: "375" }
  ];
  GT.purity = function (k) {
    for (var i = 0; i < GT.KARATS.length; i++) if (GT.KARATS[i].k === +k) return GT.KARATS[i].purity;
    return Math.min(1, Math.max(0, +k / 24));
  };

  GT.UNITS = {
    g:    { g: 1,          label: "Grams",            short: "g" },
    kg:   { g: C.KG,       label: "Kilograms",        short: "kg" },
    ozt:  { g: C.OZT,      label: "Troy ounces",      short: "oz t" },
    tola: { g: C.TOLA,     label: "Tola",             short: "tola" },
    vori: { g: C.VORI,     label: "Vori (bhori)",     short: "vori" },
    pavan: { g: C.PAVAN,   label: "Pavan or sovereign (8 g)", short: "pavan" },
    dwt:  { g: C.DWT,      label: "Pennyweight",      short: "dwt" },
    taelhk: { g: C.TAEL_HK, label: "Tael (Hong Kong)", short: "tael HK" },
    taelcn: { g: C.TAEL_CN, label: "Tael (China, 50 g)", short: "tael CN" },
    avoz: { g: C.AVOZ,     label: "Ounce (avoirdupois)", short: "oz av" }
  };
  GT.toGrams = function (v, unit) { return (+v || 0) * GT.UNITS[unit].g; };
  GT.fromGrams = function (g, unit) { return g / GT.UNITS[unit].g; };

  // Spot price per gram of pure gold in a currency
  GT.spotPerGram = function (snap, cur) {
    return snap.usdPerOz / C.OZT * (snap.fx[cur] || 1);
  };
  GT.karatPerGram = function (snap, cur, k) { return GT.spotPerGram(snap, cur) * GT.purity(k); };
  GT.silverPerGram = function (snap, cur) { return snap.silverUsdPerOz / C.OZT * (snap.fx[cur] || 1); };

  // 2. Melt value
  GT.meltValue = function (o) {
    var grams = GT.toGrams(o.weight, o.unit);
    var pure = grams * GT.purity(o.karat);
    var perGram = o.spotPerGram * GT.purity(o.karat);
    return { grams: grams, pureGrams: pure, perGram: perGram, value: pure * o.spotPerGram };
  };

  // 4. Jewellery bill
  GT.jewelleryBill = function (o) {
    var grams = GT.toGrams(o.weight, o.unit || "g");
    var gold = grams * o.ratePerGram;
    var making = o.makingType === "pct" ? gold * (o.making || 0) / 100 : grams * (o.making || 0);
    var other = +o.other || 0;
    var subtotal = gold + making + other;
    var tax = subtotal * (o.taxPct || 0) / 100;
    var total = subtotal + tax;
    return { grams: grams, gold: gold, making: making, other: other, subtotal: subtotal, tax: tax, total: total,
      perGram: grams ? total / grams : 0, overMetal: gold ? (total / gold - 1) * 100 : 0 };
  };

  // 5. Zakat
  GT.zakat = function (o) {
    // o.holdings: [{k, grams}], o.goldPerGram (24K, pure), o.silverPerGram, o.basis "gold"|"silver", o.other
    var pure = 0, lines = [];
    (o.holdings || []).forEach(function (h) {
      var g = +h.grams || 0; if (!g) return;
      var p = g * GT.purity(h.k);
      pure += p;
      lines.push({ k: h.k, grams: g, purity: GT.purity(h.k), pure: p, value: p * o.goldPerGram });
    });
    var goldValue = pure * o.goldPerGram;
    var other = +o.other || 0;
    var total = goldValue + other;
    var nisab = o.basis === "silver" ? C.NISAB_SILVER_G * o.silverPerGram : C.NISAB_GOLD_G * o.goldPerGram;
    var due = total >= nisab && total > 0;
    return { lines: lines, pure: pure, goldValue: goldValue, other: other, total: total, nisab: nisab,
      due: due, zakat: due ? total * C.ZAKAT_RATE : 0, zakatGoldGrams: due ? pure * C.ZAKAT_RATE : 0 };
  };

  // 8. Savings plan, at today's price only
  GT.savingsPlan = function (o) {
    var targetPure = GT.toGrams(o.target, o.unit) * GT.purity(o.karat);
    var ownedPure = GT.toGrams(o.owned || 0, o.unit) * GT.purity(o.karat);
    var gap = Math.max(0, targetPure - ownedPure);
    var cost = gap * o.spotPerGram;
    var months = Math.max(1, Math.round(o.months || 1));
    var monthly = cost / months;
    var scen = [-10, 0, 10, 20].map(function (s) { return { shift: s, monthly: monthly * (1 + s / 100) }; });
    return { gapPure: gap, cost: cost, months: months, monthly: monthly, scenarios: scen };
  };

  GT.monthsBetween = function (from, to) {
    var m = (to.getFullYear() - from.getFullYear()) * 12 + (to.getMonth() - from.getMonth());
    if (to.getDate() < from.getDate()) m -= 1;
    return Math.max(1, m);
  };

  // 7. Dubai vs home
  GT.compare = function (o) {
    // o.grams, o.karat, o.aedSpotG, o.homeSpotG, o.aedToHome
    var p = GT.purity(o.karat);
    var dMetal = o.grams * o.aedSpotG * p;                 // AED
    var hMetal = o.grams * o.homeSpotG * p;                // home currency
    var dMaking = dMetal * (o.dMaking || 0) / 100;
    var dPrem = dMetal * (o.dPremium || 0) / 100;
    var dSub = dMetal + dPrem + dMaking;
    var dVat = o.dVatOn ? dSub * (o.dVat || 0) / 100 : 0;
    var dTotalAED = dSub + dVat;
    var hTotal, hParts;
    if (o.homeMode === "quote") {
      var metalQuoted = o.grams * (o.homeQuote || 0);
      var hMk = metalQuoted * (o.hMaking || 0) / 100;
      var hTx = (metalQuoted + hMk) * (o.hTax || 0) / 100;
      hTotal = metalQuoted + hMk + hTx;
      hParts = { base: metalQuoted, duty: 0, premium: 0, making: hMk, tax: hTx };
    } else {
      var duty = hMetal * (o.hDuty || 0) / 100;
      var prem = hMetal * (o.hPremium || 0) / 100;
      var mk = (hMetal + duty + prem) * (o.hMaking || 0) / 100;
      var tx = (hMetal + duty + prem + mk) * (o.hTax || 0) / 100;
      hTotal = hMetal + duty + prem + mk + tx;
      hParts = { base: hMetal, duty: duty, premium: prem, making: mk, tax: tx };
    }
    var dTotalHome = dTotalAED * o.aedToHome;
    return { dMetal: dMetal, dMetalHome: dMetal * o.aedToHome, hMetal: hMetal, dPrem: dPrem, dMaking: dMaking, dVat: dVat,
      dTotalAED: dTotalAED, dTotalHome: dTotalHome, hTotal: hTotal, hParts: hParts,
      diff: hTotal - dTotalHome, diffPct: dTotalHome ? (hTotal / dTotalHome - 1) * 100 : 0 };
  };
  /* Gold price on a date (A29, task 202612091039). points: [{d: Date (noon UTC), p: USD per oz}] sorted by date.
     Returns the close on iso (YYYY-MM-DD) or, when the market was shut that day, the last close before it:
     { i, d, p, exact }. Returns null when iso is before the first close or after the last one. */
  GT.closeOnDate = function (points, iso) {
    if (!points || !points.length || !/^\d{4}-\d{2}-\d{2}$/.test(iso || "")) return null;
    var key = function (x) { return x.d.toISOString().slice(0, 10); };
    if (iso < key(points[0]) || iso > key(points[points.length - 1])) return null;
    var lo = 0, hi = points.length - 1;
    while (lo < hi) { var mid = (lo + hi + 1) >> 1; if (key(points[mid]) <= iso) lo = mid; else hi = mid - 1; }
    return { i: lo, d: points[lo].d, p: points[lo].p, exact: key(points[lo]) === iso };
  };
  /* Currencies with a fixed official US dollar peg: units per US dollar. Past prices convert at these rates;
     every other currency needs the user's own dated rate, never today's. */
  GT.PEGS = { AED: 3.6725, SAR: 3.75, QAR: 3.64, BHD: 0.376, OMR: 0.3845 };
})();

/* Gold Tally International: country detection and language switching.
 * Works without any network call: the visitor's country is read from the browser's time zone
 * and language settings, confirmed by the visitor, then remembered.
 * Elements with data-i18n="key" are translated; pages with data-i18n-full on <html> also switch direction (RTL).
 */
(function () {
  var GT = window.GT = window.GT || {};

  var LANGS = {
    en: { name: "English", font: "" },
    bn: { name: "বাংলা", font: "Noto+Sans+Bengali:wght@400;600;700" },
    hi: { name: "हिन्दी", font: "Noto+Sans+Devanagari:wght@400;600;700" },
    ur: { name: "اردو", font: "Noto+Naskh+Arabic:wght@400;600;700", rtl: true },
    ar: { name: "العربية", font: "Noto+Naskh+Arabic:wght@400;600;700", rtl: true },
    fa: { name: "فارسی", font: "Noto+Naskh+Arabic:wght@400;600;700", rtl: true },
    tr: { name: "Türkçe" }, id: { name: "Bahasa Indonesia" }, ms: { name: "Bahasa Melayu" },
    zh: { name: "中文" }, es: { name: "Español" }, fr: { name: "Français" },
    pt: { name: "Português" }, ru: { name: "Русский" }, de: { name: "Deutsch" }
  };
  GT.LANGS = LANGS;

  // Country to language (countries not listed use English)
  var C2L = {
    BD: "bn", IN: "hi", PK: "ur", AE: "ar", SA: "ar", QA: "ar", KW: "ar", BH: "ar", OM: "ar", EG: "ar", JO: "ar", LB: "ar", IQ: "ar",
    SY: "ar", YE: "ar", LY: "ar", TN: "ar", DZ: "ar", MA: "ar", SD: "ar", PS: "ar", MR: "ar", IR: "fa", AF: "fa", TR: "tr", ID: "id",
    MY: "ms", BN: "ms", CN: "zh", TW: "zh", HK: "zh", MO: "zh", SG: "en", ES: "es", MX: "es", AR: "es", CO: "es", PE: "es", CL: "es",
    VE: "es", EC: "es", GT: "es", CU: "es", BO: "es", DO: "es", HN: "es", PY: "es", SV: "es", NI: "es", CR: "es", PA: "es", UY: "es",
    FR: "fr", BE: "fr", SN: "fr", CI: "fr", CM: "fr", ML: "fr", BF: "fr", NE: "fr", TD: "fr", GN: "fr", BJ: "fr", TG: "fr", MG: "fr",
    CD: "fr", CG: "fr", GA: "fr", HT: "fr", LU: "fr", MC: "fr", BR: "pt", PT: "pt", AO: "pt", MZ: "pt", CV: "pt", GW: "pt",
    RU: "ru", BY: "ru", KZ: "ru", KG: "ru", DE: "de", AT: "de", CH: "de", LI: "de"
  };
  GT.C2L = C2L;

  // Time zone to country, for the most common zones (fallback: language region)
  var TZ = {
    "Asia/Dhaka": "BD", "Asia/Kolkata": "IN", "Asia/Calcutta": "IN", "Asia/Karachi": "PK", "Asia/Dubai": "AE", "Asia/Riyadh": "SA",
    "Asia/Qatar": "QA", "Asia/Kuwait": "KW", "Asia/Bahrain": "BH", "Asia/Muscat": "OM", "Africa/Cairo": "EG", "Asia/Amman": "JO",
    "Asia/Beirut": "LB", "Asia/Baghdad": "IQ", "Asia/Tehran": "IR", "Asia/Kabul": "AF", "Europe/Istanbul": "TR", "Asia/Jakarta": "ID",
    "Asia/Makassar": "ID", "Asia/Jayapura": "ID", "Asia/Kuala_Lumpur": "MY", "Asia/Singapore": "SG", "Asia/Shanghai": "CN",
    "Asia/Hong_Kong": "HK", "Asia/Taipei": "TW", "Asia/Tokyo": "JP", "Asia/Seoul": "KR", "Asia/Manila": "PH", "Asia/Bangkok": "TH",
    "Asia/Ho_Chi_Minh": "VN", "Asia/Kathmandu": "NP", "Asia/Colombo": "LK", "Asia/Yangon": "MM", "Europe/London": "GB",
    "Europe/Dublin": "IE", "Europe/Paris": "FR", "Europe/Berlin": "DE", "Europe/Madrid": "ES", "Europe/Rome": "IT",
    "Europe/Amsterdam": "NL", "Europe/Brussels": "BE", "Europe/Vienna": "AT", "Europe/Zurich": "CH", "Europe/Lisbon": "PT",
    "Europe/Stockholm": "SE", "Europe/Oslo": "NO", "Europe/Copenhagen": "DK", "Europe/Warsaw": "PL", "Europe/Moscow": "RU",
    "Africa/Lagos": "NG", "Africa/Nairobi": "KE", "Africa/Johannesburg": "ZA", "Africa/Casablanca": "MA", "Africa/Algiers": "DZ",
    "Africa/Tunis": "TN", "Africa/Accra": "GH", "Africa/Addis_Ababa": "ET", "Africa/Dakar": "SN", "Africa/Abidjan": "CI",
    "America/New_York": "US", "America/Chicago": "US", "America/Denver": "US", "America/Los_Angeles": "US", "America/Phoenix": "US",
    "America/Anchorage": "US", "Pacific/Honolulu": "US", "America/Toronto": "CA", "America/Vancouver": "CA", "America/Edmonton": "CA",
    "America/Winnipeg": "CA", "America/Halifax": "CA", "America/Mexico_City": "MX", "America/Sao_Paulo": "BR",
    "America/Argentina/Buenos_Aires": "AR", "America/Bogota": "CO", "America/Lima": "PE", "America/Santiago": "CL",
    "Australia/Sydney": "AU", "Australia/Melbourne": "AU", "Australia/Brisbane": "AU", "Australia/Perth": "AU", "Australia/Adelaide": "AU",
    "Pacific/Auckland": "NZ"
  };

  // Country to currency (countries not listed use US dollars)
  var C2C = {
    BD: "BDT", IN: "INR", PK: "PKR", AE: "AED", SA: "SAR", QA: "QAR", KW: "KWD", BH: "BHD", OM: "OMR", EG: "EGP", JO: "JOD", LB: "LBP",
    IQ: "IQD", IR: "IRR", AF: "AFN", TR: "TRY", ID: "IDR", MY: "MYR", SG: "SGD", CN: "CNY", HK: "HKD", TW: "TWD", JP: "JPY", KR: "KRW",
    PH: "PHP", TH: "THB", VN: "VND", NP: "NPR", LK: "LKR", MM: "MMK", GB: "GBP", IE: "EUR", FR: "EUR", DE: "EUR", ES: "EUR", IT: "EUR",
    NL: "EUR", BE: "EUR", AT: "EUR", PT: "EUR", FI: "EUR", GR: "EUR", LU: "EUR", CH: "CHF", SE: "SEK", NO: "NOK", DK: "DKK", PL: "PLN",
    RU: "RUB", NG: "NGN", KE: "KES", ZA: "ZAR", MA: "MAD", DZ: "DZD", TN: "TND", GH: "GHS", ET: "ETB", US: "USD", CA: "CAD", MX: "MXN",
    BR: "BRL", AR: "ARS", CO: "COP", PE: "PEN", CL: "CLP", AU: "AUD", NZ: "NZD", BN: "BND", SN: "XOF", CI: "XOF", ML: "XOF", BF: "XOF",
    NE: "XOF", TG: "XOF", BJ: "XOF", CM: "XAF", TD: "XAF", GA: "XAF", CG: "XAF", KZ: "KZT", UZ: "UZS", MV: "MVR"
  };
  GT.C2C = C2C;

  // Global interface strings. Vault strings live in vault.js.
  var D = {
    nav_prices: { bn: "আজকের দাম", hi: "आज के भाव", ur: "آج کے نرخ", ar: "الأسعار المباشرة", fa: "قیمت لحظه‌ای", tr: "Canlı fiyatlar", id: "Harga langsung", ms: "Harga semasa", zh: "实时 Gold 价格", es: "Precios en vivo", fr: "Prix en direct", pt: "Preços ao vivo", ru: "Цены онлайн", de: "Live-Preise" },
    nav_tools: { bn: "টুলস", hi: "टूल्स", ur: "ٹولز", ar: "الأدوات", fa: "ابزارها", tr: "Araçlar", id: "Alat", ms: "Alat", zh: "工具", es: "Herramientas", fr: "Outils", pt: "Ferramentas", ru: "Инструменты", de: "Rechner" },
    nav_guides: { bn: "গাইড", hi: "गाइड", ur: "رہنما", ar: "الأدلة", fa: "راهنماها", tr: "Rehberler", id: "Panduan", ms: "Panduan", zh: "指南", es: "Guías", fr: "Guides", pt: "Guias", ru: "Руководства", de: "Ratgeber" },
    nav_method: { bn: "পদ্ধতি", hi: "कार्यप्रणाली", ur: "طریقہ کار", ar: "المنهجية", fa: "روش‌شناسی", tr: "Yöntem", id: "Metodologi", ms: "Metodologi", zh: "方法", es: "Metodología", fr: "Méthodologie", pt: "Metodologia", ru: "Методология", de: "Methodik" },
    nav_about: { bn: "আমাদের সম্পর্কে", hi: "हमारे बारे में", ur: "ہمارے بارے میں", ar: "من نحن", fa: "درباره ما", tr: "Hakkımızda", id: "Tentang", ms: "Tentang", zh: "关于", es: "Acerca de", fr: "À propos", pt: "Sobre", ru: "О нас", de: "Über uns" },
    nav_alerts: { bn: "দামের সতর্কতা", hi: "भाव अलर्ट", ur: "قیمت الرٹ", ar: "تنبيهات الأسعار", fa: "هشدار قیمت", tr: "Fiyat uyarıları", id: "Peringatan harga", ms: "Amaran harga", zh: "价格提醒", es: "Alertas de precio", fr: "Alertes de prix", pt: "Alertas de preço", ru: "Уведомления", de: "Preisalarme" },
    nav_signal: { bn: "সিগন্যাল", hi: "सिग्नल", ur: "سگنل", ar: "الإشارة", fa: "سیگنال", tr: "Sinyal", id: "Sinyal", ms: "Isyarat", zh: "信号", es: "Señal", fr: "Signal", pt: "Sinal", ru: "Сигнал", de: "Signal" },
    nav_vault: { bn: "আমার Gold", hi: "मेरा Gold", ur: "میرا Gold", ar: "Gold الخاص بي", fa: "Gold من", tr: "Gold'um", id: "Gold Saya", ms: "Gold Saya", zh: "我的 Gold", es: "Mi Gold", fr: "Mon Gold", pt: "Meu Gold", ru: "Мой Gold", de: "Mein Gold" },
    live: { bn: "লাইভ", hi: "लाइव", ur: "لائیو", ar: "مباشر", fa: "زنده", tr: "Canlı", id: "Langsung", ms: "Langsung", zh: "实时", es: "En vivo", fr: "En direct", pt: "Ao vivo", ru: "Онлайн", de: "Live" },
    ask_title: { bn: "মনে হচ্ছে আপনি {c} থেকে দেখছেন", hi: "लगता है आप {c} से देख रहे हैं", ur: "لگتا ہے آپ {c} سے دیکھ رہے ہیں", ar: "يبدو أنك تتصفح من {c}", fa: "به نظر می‌رسد از {c} بازدید می‌کنید", tr: "{c} konumundan geliyor gibisiniz", id: "Sepertinya Anda berada di {c}", ms: "Nampaknya anda berada di {c}", zh: "您似乎在{c}", es: "Parece que nos visitas desde {c}", fr: "Vous semblez être en {c}", pt: "Parece que você está em {c}", ru: "Похоже, вы находитесь в стране: {c}", de: "Sie scheinen in {c} zu sein" },
    ask_body: { en: "Choose your country to see prices in your currency and local units.", bn: "আপনার দেশ বেছে নিন, তাহলে দাম আপনার মুদ্রা ও স্থানীয় এককে দেখাবে।", hi: "अपना देश चुनें ताकि भाव आपकी मुद्रा और स्थानीय इकाइयों में दिखें।", ur: "اپنا ملک منتخب کریں تاکہ قیمتیں آپ کی کرنسی اور مقامی اکائیوں میں نظر آئیں۔", ar: "اختر بلدك لعرض الأسعار بعملتك ووحداتك المحلية.", fa: "کشور خود را انتخاب کنید تا قیمت‌ها با واحد پول و واحدهای محلی شما نمایش داده شوند.", tr: "Fiyatları kendi para biriminiz ve yerel birimlerinizle görmek için ülkenizi seçin.", id: "Pilih negara Anda untuk melihat harga dalam mata uang dan satuan lokal.", ms: "Pilih negara anda untuk melihat harga dalam mata wang dan unit tempatan.", zh: "选择您的国家，以本地货币和单位查看价格。", es: "Elige tu país para ver los precios en tu moneda y unidades locales.", fr: "Choisissez votre pays pour voir les prix dans votre devise et vos unités locales.", pt: "Escolha seu país para ver os preços na sua moeda e unidades locais.", ru: "Выберите страну, чтобы видеть цены в вашей валюте и местных единицах.", de: "Wählen Sie Ihr Land, um Preise in Ihrer Währung und Ihren Einheiten zu sehen." },
    ask_yes: { en: "Continue", bn: "চালিয়ে যান", hi: "जारी रखें", ur: "جاری رکھیں", ar: "متابعة", fa: "ادامه", tr: "Devam", id: "Lanjutkan", ms: "Teruskan", zh: "继续", es: "Continuar", fr: "Continuer", pt: "Continuar", ru: "Продолжить", de: "Weiter" },
    ask_country: { en: "Country", bn: "দেশ", hi: "देश", ur: "ملک", ar: "البلد", fa: "کشور", tr: "Ülke", id: "Negara", ms: "Negara", zh: "国家", es: "País", fr: "Pays", pt: "País", ru: "Страна", de: "Land" },
    hint_on: { en: "Prices shown for {c} in {cur}", bn: "{c} এর জন্য {cur} এ দাম দেখানো হচ্ছে", hi: "{c} के लिए {cur} में भाव दिख रहे हैं", ur: "{c} کے لیے {cur} میں قیمتیں", ar: "الأسعار معروضة لـ {c} بعملة {cur}" },
    hint_on_sub: { en: "Live in another country? Change it and every price, unit and tool switches to your currency.", bn: "অন্য দেশে থাকেন? দেশ বদলালে সব দাম, একক আর টুল আপনার মুদ্রায় চলে আসবে।", hi: "किसी और देश में हैं? देश बदलें, हर भाव, इकाई और टूल आपकी मुद्रा में बदल जाएगा।", ur: "کسی اور ملک میں ہیں؟ ملک بدلیں، ہر قیمت، اکائی اور ٹول آپ کی کرنسی میں آ جائے گا۔", ar: "تعيش في بلد آخر؟ غيّره وستتحول كل الأسعار والوحدات والأدوات إلى عملتك." },
    hint_off: { en: "See every price in your currency", bn: "সব দাম আপনার মুদ্রায় দেখুন", hi: "हर भाव अपनी मुद्रा में देखें", ur: "ہر قیمت اپنی کرنسی میں دیکھیں", ar: "اعرض كل الأسعار بعملتك" },
    hint_off_sub: { en: "Choose your country and the whole site switches to your currency and local units.", bn: "দেশ বেছে নিন, পুরো সাইট আপনার মুদ্রা ও স্থানীয় এককে চলে আসবে।", hi: "अपना देश चुनें, पूरी साइट आपकी मुद्रा और स्थानीय इकाइयों में बदल जाएगी।", ur: "اپنا ملک منتخب کریں، پوری سائٹ آپ کی کرنسی اور مقامی اکائیوں میں آ جائے گی۔", ar: "اختر بلدك وسيتحول الموقع كله إلى عملتك ووحداتك المحلية." },
    hint_change: { en: "Change country", bn: "দেশ বদলান", hi: "देश बदलें", ur: "ملک بدلیں", ar: "غيّر البلد" },
    hint_choose: { en: "Choose country", bn: "দেশ বেছে নিন", hi: "देश चुनें", ur: "ملک منتخب کریں", ar: "اختر البلد" },
    ask_lang: { en: "Language", bn: "ভাষা", hi: "भाषा", ur: "زبان", ar: "اللغة", fa: "زبان", tr: "Dil", id: "Bahasa", ms: "Bahasa", zh: "语言", es: "Idioma", fr: "Langue", pt: "Idioma", ru: "Язык", de: "Sprache" }
  };
  GT.I18N_GLOBAL = D;

  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

  GT.detectCountry = function () {
    var tz = "";
    try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
    if (TZ[tz]) return TZ[tz];
    var langs = navigator.languages || [navigator.language || ""];
    for (var i = 0; i < langs.length; i++) { var m = /-([A-Z]{2})$/i.exec(langs[i]); if (m) return m[1].toUpperCase(); }
    return "US";
  };
  GT.countryName = function (code, lang) {
    try { return new Intl.DisplayNames([lang || GT.lang || "en"], { type: "region" }).of(code); } catch (e) { return code; }
  };
  GT.getCountry = function () { return store("gt-country") || store("gt-country-auto") || null; };
  GT.homeLang = function () { var c = GT.getCountry() || GT.detectCountry(); return store("gt-home-lang") || C2L[c] || "en"; };

  var DICTS = [D];
  GT.addDict = function (d) { DICTS.push(d); };
  GT.t = function (key, vars) {
    var lang = GT.lang || "en", s = null;
    for (var i = DICTS.length - 1; i >= 0; i--) { var e = DICTS[i][key]; if (e) { s = e[lang] || e.en || null; if (s) break; } }
    if (s === null) s = key;
    if (vars) Object.keys(vars).forEach(function (k) { s = s.split("{" + k + "}").join(vars[k]); });
    return s;
  };

  function loadFont(lang) {
    var f = LANGS[lang] && LANGS[lang].font;
    if (!f || document.getElementById("font-" + lang)) return;
    var l = document.createElement("link");
    l.rel = "stylesheet"; l.id = "font-" + lang;
    l.href = "https://fonts.googleapis.com/css2?family=" + f + "&display=swap";
    document.head.appendChild(l);
  }

  GT.applyLang = function (lang) {
    if (!LANGS[lang]) lang = "en";
    GT.lang = lang;
    var html = document.documentElement;
    html.setAttribute("data-lang", lang);
    if (html.hasAttribute("data-i18n-full")) { html.lang = lang; html.dir = LANGS[lang].rtl ? "rtl" : "ltr"; }
    loadFont(lang);
    Array.prototype.forEach.call(document.querySelectorAll("[data-i18n]"), function (el) {
      if (!el.hasAttribute("data-i18n-en")) el.setAttribute("data-i18n-en", el.textContent);
      var k = el.getAttribute("data-i18n");
      el.textContent = lang === "en" ? el.getAttribute("data-i18n-en") : GT.t(k);
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-i18n-ph]"), function (el) {
      if (!el.hasAttribute("data-i18n-ph-en")) el.setAttribute("data-i18n-ph-en", el.placeholder);
      el.placeholder = lang === "en" ? el.getAttribute("data-i18n-ph-en") : GT.t(el.getAttribute("data-i18n-ph"));
    });
    paintToggle();
    document.dispatchEvent(new CustomEvent("gt:lang", { detail: lang }));
  };

  /* Floating language button: shown only where this page has a version in another language
     (hreflang alternate), so it never offers a language the page does not have. One tap opens that version. */
  var btn;
  function altLangs() {
    var out = {}, links = document.querySelectorAll('link[rel="alternate"][hreflang]');
    for (var i = 0; i < links.length; i++) { var h = links[i].getAttribute("hreflang"); if (LANGS[h]) out[h] = links[i].getAttribute("href"); }
    return out;
  }
  function paintToggle() {
    if (!btn) return;
    var alts = altLangs(), here = PAGE_LANG || "en", target = null;
    if (here !== "en") target = alts.en ? "en" : null;
    else {
      var home = GT.homeLang();
      if (home !== "en" && alts[home]) target = home;
      else for (var k in alts) { if (k !== "en") { target = k; break; } }
    }
    btn.hidden = !target;
    var dock = btn.parentNode; if (dock) dock.classList.toggle("no-alt", !target);
    if (!target) { btn.dataset.target = ""; return; }
    btn.querySelector("b").textContent = LANGS[target].name;
    btn.setAttribute("aria-label", "Read this page in " + LANGS[target].name);
    btn.setAttribute("lang", target);
    btn.dataset.target = target;
  }
  function buildToggle() {
    btn = document.createElement("button");
    btn.type = "button"; btn.className = "lang-fab";
    btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M2.5 12h19M12 2.5c3 3.2 3 15.8 0 19M12 2.5c-3 3.2-3 15.8 0 19" fill="none" stroke="currentColor" stroke-width="1.6"/></svg><b></b>';
    btn.addEventListener("click", function () {
      var t = btn.dataset.target, alt = t && altLangs()[t];
      if (!alt) { openPicker(); return; }
      store("gt-lang", t);
      location.href = alt.replace(/^https?:\/\/[^/]+/, "");
    });
    btn.addEventListener("contextmenu", function (e) { e.preventDefault(); openPicker(); });
    var more = document.createElement("button");
    more.type = "button"; more.className = "lang-more"; more.setAttribute("aria-label", "Country and language settings");
    more.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
    more.addEventListener("click", openPicker);
    var wrap = document.createElement("div"); wrap.className = "lang-dock";
    wrap.appendChild(btn); wrap.appendChild(more);
    document.body.appendChild(wrap);
    // Keep the dock off form fields on phones: it steps aside while a field has focus
    var isField = function (el) { return el && /^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName) && !wrap.contains(el); };
    document.addEventListener("focusin", function (e) { if (isField(e.target)) wrap.classList.add("dock-away"); });
    document.addEventListener("focusout", function (e) { if (isField(e.target)) setTimeout(function () { if (!isField(document.activeElement)) wrap.classList.remove("dock-away"); }, 120); });
  }

  /* Country and language picker (opened from the dock chip or the hint; never shown automatically) */
  var ALL = "AF AL DZ AD AO AG AR AM AU AT AZ BS BH BD BB BY BE BZ BJ BT BO BA BW BR BN BG BF BI KH CM CA CV CF TD CL CN CO KM CG CD CR CI HR CU CY CZ DK DJ DM DO EC EG SV GQ ER EE SZ ET FJ FI FR GA GM GE DE GH GR GD GT GN GW GY HT HN HK HU IS IN ID IR IQ IE IL IT JM JP JO KZ KE KI KW KG LA LV LB LS LR LY LI LT LU MO MG MW MY MV ML MT MH MR MU MX FM MD MC MN ME MA MZ MM NA NR NP NL NZ NI NE NG MK NO OM PK PW PS PA PG PY PE PH PL PT QA RO RU RW KN LC VC WS SM ST SA SN RS SC SL SG SK SI SB SO ZA KR SS ES LK SD SR SE CH SY TW TJ TZ TH TL TG TO TT TN TR TM TV UG UA AE GB US UY UZ VU VE VN YE ZM ZW".split(" ");
  var picker;
  function openPicker(first) {
    if (picker) { picker.remove(); picker = null; }
    var detected = GT.getCountry() || GT.detectCountry();
    var lang = C2L[detected] || "en";
    var uiLang = first ? lang : (GT.lang || "en");
    if (first && uiLang !== "en") loadFont(uiLang);
    var prev = GT.lang; GT.lang = uiLang;
    var names = ALL.map(function (c) { return [c, GT.countryName(c, uiLang)]; }).sort(function (a, b) { return a[1].localeCompare(b[1], uiLang); });
    picker = document.createElement("div");
    picker.className = "lang-modal"; picker.setAttribute("role", "dialog"); picker.setAttribute("aria-modal", "true");
    picker.setAttribute("dir", LANGS[uiLang].rtl ? "rtl" : "ltr"); picker.setAttribute("lang", uiLang);
    picker.innerHTML = '<div class="lang-card"><div class="lang-globe" aria-hidden="true"></div>' +
      '<h2></h2><p></p>' +
      '<label class="lang-f"><span data-k="ask_country"></span><select data-c></select></label>' +
      '<label class="lang-f"><span data-k="ask_lang"></span><select data-l></select></label>' +
      '<button type="button" class="btn lang-go"></button></div>';
    picker.querySelector("h2").textContent = GT.t("ask_title", { c: GT.countryName(detected, uiLang) });
    picker.querySelector("p").textContent = GT.t("ask_body");
    picker.querySelector('[data-k="ask_country"]').textContent = GT.t("ask_country");
    picker.querySelector('[data-k="ask_lang"]').textContent = GT.t("ask_lang");
    picker.querySelector(".lang-go").textContent = GT.t("ask_yes");
    GT.lang = prev;
    var cs = picker.querySelector("[data-c]"), ls = picker.querySelector("[data-l]");
    cs.innerHTML = names.map(function (n) { return '<option value="' + n[0] + '">' + n[1].replace(/[<&]/g, "") + "</option>"; }).join("");
    cs.value = detected;
    ls.innerHTML = Object.keys(LANGS).map(function (k) { return '<option value="' + k + '">' + LANGS[k].name + "</option>"; }).join("");
    ls.value = first ? lang : (GT.lang || lang);
    cs.addEventListener("change", function () { ls.value = C2L[cs.value] || "en"; });
    picker.querySelector(".lang-go").addEventListener("click", function () {
      store("gt-country", cs.value); store("gt-geo-hint", "1");
      store("gt-home-lang", ls.value === "en" ? (C2L[cs.value] || "en") : ls.value);
      store("gt-lang", ls.value);
      var cur = C2C[cs.value];
      if (cur && GT.setCurrency) GT.setCurrency(cur);
      picker.remove(); picker = null;
      GT.applyLang(ls.value);
      document.dispatchEvent(new CustomEvent("gt:country", { detail: cs.value }));
      paintChip();
    });
    picker.addEventListener("keydown", function (e) { if (e.key === "Escape" && !first) { picker.remove(); picker = null; } });
    picker.addEventListener("click", function (e) { if (e.target === picker && !first) { picker.remove(); picker = null; } });
    document.body.appendChild(picker);
    setTimeout(function () { var b = picker && picker.querySelector(".lang-go"); if (b) b.focus(); }, 30);
  }
  GT.openLangPicker = openPicker;

  // Pages written in a language (under /bn/, /hi/, /ur/, /ar/) carry data-page-lang and always show that language
  var PAGE_LANG = document.documentElement.getAttribute("data-page-lang") || "";

  /* Country from the visitor's IP, worked out at the edge by our host (/api/geo returns only a country code).
     No blocking question: prices open in the visitor's currency, and a small hint appears later. */
  function detectByIP() {
    return new Promise(function (resolve) {
      var done = false, t = setTimeout(function () { if (!done) { done = true; resolve(null); } }, 2500);
      try {
        fetch("/api/geo", { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
          if (done) return; done = true; clearTimeout(t);
          var c = j && typeof j.country === "string" && /^[A-Z]{2}$/.test(j.country) ? j.country : null;
          resolve(c);
        }).catch(function () { if (!done) { done = true; clearTimeout(t); resolve(null); } });
      } catch (e) { done = true; clearTimeout(t); resolve(null); }
    });
  }
  function personalise(c) {
    store("gt-country-auto", c);
    var cur = C2C[c];
    // Respect a currency the visitor picked before; otherwise open in their own currency
    if (cur && !store("gt-cur")) {
      var apply = function () { if (GT.setCurrency) GT.setCurrency(cur); };
      if (GT.setCurrency) apply(); else document.addEventListener("DOMContentLoaded", apply);
    }
    paintChip(); paintToggle();
    document.dispatchEvent(new CustomEvent("gt:country", { detail: c }));
  }

  /* Country and currency chip in the dock: always visible, opens the picker */
  var chip;
  function paintChip() {
    if (!chip) return;
    var c = GT.getCountry();
    var cur = store("gt-cur") || (c && C2C[c]) || (GT.config && GT.config.defaultCurrency) || "USD";
    chip.querySelector("b").textContent = cur;
    chip.setAttribute("aria-label", "Country and currency: " + (c ? GT.countryName(c, "en") + ", " : "") + cur + ". Change");
  }
  function buildChip() {
    var dock = document.querySelector(".lang-dock");
    if (!dock) return;
    chip = document.createElement("button");
    chip.type = "button"; chip.className = "geo-chip";
    chip.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21Z" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="9.5" r="2.5" fill="currentColor"/></svg><b></b>';
    chip.addEventListener("click", function () { hideHint(true); openPicker(); });
    dock.insertBefore(chip, dock.firstChild);
    paintChip();
    document.addEventListener("gt:cur", paintChip);
  }

  /* The hint: appears after the visitor has had time to look, never blocks, shown once */
  var hint;
  function hideHint(seen) {
    if (seen) store("gt-geo-hint", "1");
    if (!hint) return;
    hint.classList.remove("on");
    var h = hint; hint = null;
    setTimeout(function () { if (h.parentNode) h.parentNode.removeChild(h); }, 400);
    var d = document.querySelector(".lang-dock"); if (d) { d.classList.add("geo-pulse"); setTimeout(function () { d.classList.remove("geo-pulse"); }, 2400); }
  }
  function typing() { var a = document.activeElement; return !!a && /^(INPUT|SELECT|TEXTAREA)$/.test(a.tagName); }
  function showHint() {
    if (typing()) return; // never cover a form the visitor is filling in; it can show on a later page
    if (hint || store("gt-geo-hint") || store("gt-country") || document.querySelector(".lang-modal")) return;
    var c = GT.getCountry(), cur = store("gt-cur") || (c && C2C[c]) || "USD";
    var name = c ? GT.countryName(c, GT.lang || "en") : "";
    hint = document.createElement("div");
    hint.className = "geo-hint"; hint.setAttribute("role", "status");
    if (LANGS[GT.lang] && LANGS[GT.lang].rtl) hint.setAttribute("dir", "rtl");
    hint.innerHTML = '<span class="geo-hint-ic" aria-hidden="true"><i></i></span><div class="geo-hint-tx"><strong></strong><span></span></div>' +
      '<button type="button" class="geo-hint-go"></button><button type="button" class="geo-hint-x" aria-label="Close">&times;</button>';
    hint.querySelector("strong").textContent = c ? GT.t("hint_on", { c: name, cur: cur }) : GT.t("hint_off");
    hint.querySelector(".geo-hint-tx span").textContent = c ? GT.t("hint_on_sub") : GT.t("hint_off_sub");
    hint.querySelector(".geo-hint-go").textContent = c ? GT.t("hint_change") : GT.t("hint_choose");
    hint.querySelector(".geo-hint-go").addEventListener("click", function () { hideHint(true); openPicker(); });
    hint.querySelector(".geo-hint-x").addEventListener("click", function () { hideHint(true); });
    document.body.appendChild(hint);
    requestAnimationFrame(function () { requestAnimationFrame(function () { if (hint) hint.classList.add("on"); }); });
    setTimeout(function () { hideHint(true); }, 14000);
  }
  function scheduleHint() {
    if (store("gt-geo-hint") || store("gt-country")) return;
    var fired = false;
    function go() { if (fired) return; fired = true; window.removeEventListener("scroll", onScroll); showHint(); }
    function onScroll() { if ((window.scrollY || 0) > window.innerHeight * 0.9) go(); }
    window.addEventListener("scroll", onScroll, { passive: true });
    setTimeout(go, 9000);
    document.addEventListener("focusin", function (e) { if (hint && !hint.contains(e.target) && typing()) hideHint(false); });
  }

  function init() {
    buildToggle();
    buildChip();
    var saved = store("gt-lang");
    GT.applyLang(PAGE_LANG || saved || "en");
    if (!store("gt-country")) {
      if (store("gt-country-auto")) { personalise(store("gt-country-auto")); scheduleHint(); }
      else detectByIP().then(function (c) { if (c) personalise(c); scheduleHint(); });
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();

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
    if (snap.status === "live") {
      var t = snap.updated;
      var when = t.toLocaleString("en-GB", { hour: "2-digit", minute: "2-digit", day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }) + " UTC";
      var fxw = snap.fxUpdated ? " (updated " + snap.fxUpdated.toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "UTC" }) + ")" : "";
      var fxs = snap.fxSource === "ExchangeRate-API" ? ' Currency rates: <a href="https://www.exchangerate-api.com" rel="noopener">Rates By Exchange Rate API</a>' + esc(fxw) + "." : "";
      return '<span class="badge badge-live"><i></i>' + (snap.stale ? "Last price" : "Live") + '</span><span>Gold and silver: ' + esc(snap.source) + ", " + esc(when) + "." + fxs + "</span>";
    }
    if (snap.status === "reported") {
      var rw = snap.updated.toLocaleString("en-GB", { hour: "2-digit", minute: "2-digit", day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }) + " UTC";
      var rf = snap.fxUpdated ? " (" + snap.fxUpdated.toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "UTC" }) + ")" : "";
      return '<span class="badge badge-sample">Last reported price</span><span>Spot gold ' + money(snap.usdPerOz, "USD", 2) + ' an ounce. Source: <a href="/gold-market-signal/">Gold Market Signal brief</a>, ' + esc(rw) +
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
    var r = GT.zakat({ holdings: holdings, goldPerGram: gp, silverPerGram: sp, basis: basis, other: n(root, "other") });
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
    if (r.other) steps.push("<li>Plus cash and other zakatable assets: " + money(r.other, cur, 2) + " → total " + money(r.total, cur, 2) + "</li>");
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
          .then(function (r) { if (!r.ok) throw 0; f.reset(); msg.textContent = f.getAttribute("data-success") || "Thank you. We have received your details."; })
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
