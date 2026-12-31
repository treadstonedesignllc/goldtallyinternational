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
    nav_vault: { bn: "আমার Gold", hi: "मेरा Gold", ur: "میرا Gold", ar: "الذهب الخاص بي", fa: "Gold من", tr: "Gold'um", id: "Gold Saya", ms: "Gold Saya", zh: "我的 Gold", es: "Mi Gold", fr: "Mon Gold", pt: "Meu Gold", ru: "Мой Gold", de: "Mein Gold" },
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
