"""Language versions of pages (A12, Localisation Specialist).

Localised pages live under /bn/, /hi/, /ur/ and /ar/ and are registered with
page(..., lang="bn", alt_of="/english/path/"). The build then gives every page in the group:
- the right <html lang> and dir="rtl" for Urdu and Arabic, og:locale and the script's web font;
- <link rel="alternate" hreflang> to every version, itself included, plus x-default (English);
- the same alternates in sitemap.xml (xhtml:link), and a language switch in the header.

Owner's rule: the word "Gold" stays in English inside every language ("আজকের Gold এর দাম").
Write naturally for local readers, never word for word, with local units and numerals where natural.
"""

LOCALES = {
    "en": {"name": "English", "dir": "ltr", "og": "en_GB", "font": "", "family": ""},
    "bn": {"name": "বাংলা", "dir": "ltr", "og": "bn_BD", "font": "Noto+Sans+Bengali:wght@400;600;700", "family": "Noto Sans Bengali"},
    "hi": {"name": "हिन्दी", "dir": "ltr", "og": "hi_IN", "font": "Noto+Sans+Devanagari:wght@400;600;700", "family": "Noto Sans Devanagari"},
    "ur": {"name": "اردو", "dir": "rtl", "og": "ur_PK", "font": "Noto+Naskh+Arabic:wght@400;600;700", "family": "Noto Naskh Arabic"},
    "ar": {"name": "العربية", "dir": "rtl", "og": "ar_AE", "font": "Noto+Naskh+Arabic:wght@400;600;700", "family": "Noto Naskh Arabic"},
}
ORDER = ["en", "bn", "hi", "ur", "ar"]

# Header and footer words. Nav strings match the data-i18n dictionary in src/assets/js/i18n.js,
# so the page reads the same before and after scripts run.
CHROME = {
    "skip": {"bn": "মূল লেখায় যান", "hi": "मुख्य सामग्री पर जाएँ", "ur": "اصل مواد پر جائیں", "ar": "انتقل إلى المحتوى"},
    "home": {"bn": "হোম", "hi": "होम", "ur": "ہوم", "ar": "الرئيسية"},
    "nav_vault": {"bn": "আমার Gold", "hi": "मेरा Gold", "ur": "میرا Gold", "ar": "الذهب الخاص بي"},
    "nav_signal": {"bn": "সিগন্যাল", "hi": "सिग्नल", "ur": "سگنل", "ar": "الإشارة"},
    "nav_prices": {"bn": "আজকের দাম", "hi": "आज के भाव", "ur": "آج کے نرخ", "ar": "الأسعار المباشرة"},
    "nav_tools": {"bn": "টুলস", "hi": "टूल्स", "ur": "ٹولز", "ar": "الأدوات"},
    "nav_guides": {"bn": "গাইড", "hi": "गाइड", "ur": "رہنما", "ar": "الأدلة"},
    "nav_method": {"bn": "পদ্ধতি", "hi": "कार्यप्रणाली", "ur": "طریقہ کار", "ar": "المنهجية"},
    "nav_about": {"bn": "আমাদের সম্পর্কে", "hi": "हमारे बारे में", "ur": "ہمارے بارے میں", "ar": "من نحن"},
    "nav_alerts": {"bn": "দামের সতর্কতা", "hi": "भाव अलर्ट", "ur": "قیمت الرٹ", "ar": "تنبيهات الأسعار"},
    "language": {"en": "Language", "bn": "ভাষা", "hi": "भाषा", "ur": "زبان", "ar": "اللغة"},
    "tagline": {"bn": "Gold-এর সব হিসাব, এক জায়গায়। প্রতিটি দামের সাথে উৎস ও সময়, প্রতিটি টুলে সূত্র, আর কোনো পূর্বাভাস নেই।", "ar": "كل حسابات الذهب في مكان واحد. لكل سعر مصدره ووقته، ولكل أداة معادلتها، ولا توقعات للأسعار.", "hi": "Gold का हर हिसाब, एक जगह। हर भाव के साथ उसका स्रोत और समय, हर टूल में फ़ॉर्मूला, और कोई अनुमान नहीं।", "ur": "Gold کا ہر حساب ایک جگہ۔ ہر قیمت کے ساتھ اس کا ماخذ اور وقت، ہر ٹول میں فارمولا، اور کوئی پیش گوئی نہیں۔"},
    "legal": {"bn": "এখানকার সংখ্যা শুধু তথ্যের জন্য। কেনা বা বেচার আগে আপনার দোকানে দাম মিলিয়ে নিন।", "ar": "الأرقام هنا للمعلومات فقط. تأكد من السعر لدى المحل قبل الشراء أو البيع.", "hi": "यहां के आंकड़े सिर्फ़ जानकारी के लिए हैं। खरीदने या बेचने से पहले अपने ज्वैलर से भाव की पुष्टि करें।", "ur": "یہاں کے اعداد صرف معلومات کے لیے ہیں۔ خریدنے یا بیچنے سے پہلے اپنے جیولر سے ریٹ کی تصدیق کریں۔"},
}

ALTS = {}       # English path -> {lang: path}
_GROUP = {}     # any path in a group -> its English path


def register(en_path, lang, path):
    g = ALTS.setdefault(en_path, {"en": en_path})
    g[lang] = path
    _GROUP[en_path] = en_path
    _GROUP[path] = en_path


def alternates(path):
    """{lang: path} for every version of this page, in a fixed order, or {} if the page has no other version."""
    g = ALTS.get(_GROUP.get(path, ""), {})
    return {l: g[l] for l in ORDER if l in g} if len(g) > 1 else {}


def t(key, lang, default=""):
    return CHROME.get(key, {}).get(lang, default)


BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def group_south_asian(n):
    """6,10,222 style grouping used in Bangladesh, India and Pakistan."""
    s = str(int(round(n)))
    if len(s) <= 3:
        return s
    head, tail, parts = s[:-3], s[-3:], []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


def bn_num(n):
    """Whole number in Bangla digits with South Asian grouping: ২,০৯,৪২৫."""
    return group_south_asian(n).translate(BN_DIGITS)


def bn_digits(s):
    return str(s).translate(BN_DIGITS)
