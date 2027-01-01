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
    MACE_HK: 3.7429,       // Hong Kong mace (tsin), 1/10 of the gold tael (Customs and Excise Department)
    TAEL_CN: 50,           // mainland China market tael (liang)
    TAHIL: 37.7994,        // Singapore tahil, Weights and Measures Act, Third Schedule (Customary Weights), Act 30 of 2005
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
    macehk: { g: C.MACE_HK, label: "Mace (gold, 3.7429 g)", short: "mace HK" },
    taelcn: { g: C.TAEL_CN, label: "Tael (China, 50 g)", short: "tael CN" },
    tahil: { g: C.TAHIL,   label: "Tahil (Singapore, 37.7994 g)", short: "tahil" },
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

  // 2b. Scrap lot: several pieces of different karats and units, valued together (scrap gold calculator)
  GT.scrapLot = function (items, spotPerGram) {
    var t = { grams: 0, pureGrams: 0, value: 0, rows: [] };
    (items || []).forEach(function (it) {
      var r = GT.meltValue({ weight: it.weight, unit: it.unit || "g", karat: it.karat, spotPerGram: spotPerGram });
      if (!(r.grams > 0)) return;
      t.grams += r.grams; t.pureGrams += r.pureGrams; t.value += r.value;
      t.rows.push({ karat: +it.karat, unit: it.unit || "g", weight: +it.weight, grams: r.grams, pureGrams: r.pureGrams, value: r.value });
    });
    t.perDwt = function (k) { return spotPerGram * GT.purity(k) * C.DWT; };
    return t;
  };

  // 2c. Gold coins: fine gold as each mint states it, times how many, valued at spot (gold coin melt value table)
  GT.coinMelt = function (items, spotPerGram) {
    var t = { count: 0, pureGrams: 0, value: 0, rows: [] };
    (items || []).forEach(function (it) {
      var q = Math.floor(+it.qty || 0), f = +it.fineGrams || 0;
      if (!(q > 0) || !(f > 0)) return;
      t.count += q; t.pureGrams += q * f; t.value += q * f * spotPerGram;
      t.rows.push({ id: it.id, qty: q, fineGrams: f, pureGrams: q * f, value: q * f * spotPerGram });
    });
    return t;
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
    // o.holdings: [{k, grams}], o.goldPerGram (24K, pure), o.silverPerGram, o.basis "gold"|"silver", o.other,
    // o.debts: debts due now, subtracted before the nisab check (schools differ; the page says so)
    var pure = 0, lines = [];
    (o.holdings || []).forEach(function (h) {
      var g = +h.grams || 0; if (!g) return;
      var p = g * GT.purity(h.k);
      pure += p;
      lines.push({ k: h.k, grams: g, purity: GT.purity(h.k), pure: p, value: p * o.goldPerGram });
    });
    var goldValue = pure * o.goldPerGram;
    var other = Math.max(0, +o.other || 0);
    var debts = Math.max(0, +o.debts || 0);
    var gross = goldValue + other;
    var total = Math.max(0, gross - debts);
    var nisab = o.basis === "silver" ? C.NISAB_SILVER_G * o.silverPerGram : C.NISAB_GOLD_G * o.goldPerGram;
    var due = total >= nisab && total > 0;
    var zakat = due ? total * C.ZAKAT_RATE : 0;
    return { lines: lines, pure: pure, goldValue: goldValue, other: other, debts: debts, gross: gross, total: total, nisab: nisab,
      due: due, zakat: zakat, zakatGoldGrams: due && o.goldPerGram ? zakat / o.goldPerGram : 0 };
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
