"""Page registry and shared constants."""
from datetime import date
import art

DOMAIN = "https://www.goldtallyinternational.com"
TODAY = date.today().isoformat()
BRAND = "Gold Tally International"
COMPANY = "Treadstone Design LLC"
COMPANY_URL = "https://treadstonedesignfz-llc.com"
EMAIL = "hello@goldtallyinternational.com"
AUTHOR = "Gold Tally International Editorial Team"

# Brand entity (A35). One @id for the organisation on every page, so search engines and answer engines
# join every page to one entity. Always the full name: "Gold Tally" alone collides with an unrelated
# gold-backed money app (Tally / TallyMoney) in search results.
ORG_ID = DOMAIN + "/#org"
SITE_ID = DOMAIN + "/#website"
LOGO = DOMAIN + "/assets/img/logo-512.png"
ORG_DESC = ("Free gold tools and guides: My Gold Vault values your gold piece by piece in local units and 15 languages, "
            "the Gold Market Signal reads market conditions four times a day, plus live gold prices in 36 currencies.")
# Official profiles only, added once the owner has created them (LinkedIn, Crunchbase, Wikidata, social accounts).
# Drafts for the owner are in ops/outbox/listings/. Never list a profile the company does not control.
SAME_AS = []
ORG_REF = {"@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": DOMAIN + "/",
           "logo": {"@type": "ImageObject", "url": LOGO}}


def org_node():
    """Full Organization node, for the home and About pages."""
    n = {"@context": "https://schema.org", "@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": DOMAIN + "/",
         "logo": {"@type": "ImageObject", "url": LOGO, "width": 512, "height": 512}, "description": ORG_DESC,
         "email": EMAIL, "foundingDate": "2026-12-06",
         "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": EMAIL, "url": DOMAIN + "/contact/"},
         "address": {"@type": "PostalAddress", "addressLocality": "Dubai", "addressCountry": "AE"},
         "knowsAbout": ["Gold price", "Gold karat and purity", "Tola", "Vori", "Gold jewellery pricing", "Zakat on gold", "Gold market analysis", "Gold bullion"],
         "parentOrganization": {"@type": "Organization", "name": COMPANY, "url": COMPANY_URL}}
    if SAME_AS:
        n["sameAs"] = SAME_AS
    return n

PAGES = []  # filled by content modules


def page(path, title, desc, body, schema=None, crumbs=None, nav=None, og_type="website", noindex=False, priority="0.7"):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, schema=schema or [], crumbs=crumbs, nav=nav,
                      og_type=og_type, noindex=noindex, priority=priority))



NAV = [("/gold-price/", "Live prices", "price"), ("/tools/", "Tools", "tools"), ("/guides/", "Guides", "guides"),
       ("/methodology/", "Methodology", "method"), ("/about/", "About", "about")]

TOOLS = [
    ("/my-gold/", "My Gold Vault", "Add your gold in vori, tola or grams and see every piece and your total valued live.", "save"),
    ("/gold-market-signal/", "Gold Market Signal", "Live reading of trend, rates, central banks and news, scored bearish to bullish.", "price"),
    ("/gold-price/", "Live Gold Price", "Spot per ounce, gram, kilo and tola in 36 currencies, by karat, with history.", "price"),
    ("/tools/gold-value-calculator/", "Gold Value Calculator", "Karat and weight in, melt value out, plus what buyers usually pay.", "value"),
    ("/tools/gold-unit-converter/", "Unit Converter", "Grams, troy ounces, tola, pennyweight, kilos and tael.", "convert"),
    ("/tools/jewellery-price-calculator/", "Jewellery Price Calculator", "Gold value, making charge and tax: the real bill.", "jewel"),
    ("/tools/zakat-on-gold-calculator/", "Zakat on Gold", "Gold or silver nisab, 2.5% due, every step of the working shown.", "zakat"),
    ("/tools/karat-purity-converter/", "Karat and Purity", "Karat to percentage to hallmark to value, in both directions.", "karat"),
    ("/tools/dubai-vs-home-gold-price/", "Dubai vs Home", "Dubai against your country, spot figures kept apart from retail.", "compare"),
    ("/tools/gold-savings-planner/", "Gold Savings Planner", "The monthly saving to own a set amount of gold by a date.", "save"),
    ("/tools/gold-price-widget/", "Free Gold Price Widget", "Live gold prices by karat for your own website, in any currency and unit.", "price"),
]


def tool_grid(link, exclude=None):
    cards = []
    for href, name, desc, ic in TOOLS:
        if href == exclude:
            continue
        cards.append(f'<a class="tcard" href="{link(href)}"><span class="ic">{art.icon(ic)}</span><h3>{name}</h3><p>{desc}</p><span class="go arrow">Open tool </span></a>')
    return '<div class="tgrid">' + "".join(cards) + "</div>"




CURRENCIES = [('USD', 'US dollar', 'United States'), ('EUR', 'Euro', 'Eurozone'), ('GBP', 'British pound', 'United Kingdom'), ('AED', 'UAE dirham', 'United Arab Emirates'), ('SAR', 'Saudi riyal', 'Saudi Arabia'), ('QAR', 'Qatari riyal', 'Qatar'), ('KWD', 'Kuwaiti dinar', 'Kuwait'), ('BHD', 'Bahraini dinar', 'Bahrain'), ('OMR', 'Omani rial', 'Oman'), ('INR', 'Indian rupee', 'India'), ('PKR', 'Pakistani rupee', 'Pakistan'), ('BDT', 'Bangladeshi taka', 'Bangladesh'), ('LKR', 'Sri Lankan rupee', 'Sri Lanka'), ('NPR', 'Nepalese rupee', 'Nepal'), ('CAD', 'Canadian dollar', 'Canada'), ('AUD', 'Australian dollar', 'Australia'), ('NZD', 'New Zealand dollar', 'New Zealand'), ('SGD', 'Singapore dollar', 'Singapore'), ('MYR', 'Malaysian ringgit', 'Malaysia'), ('HKD', 'Hong Kong dollar', 'Hong Kong'), ('CNY', 'Chinese yuan', 'China'), ('JPY', 'Japanese yen', 'Japan'), ('CHF', 'Swiss franc', 'Switzerland'), ('ZAR', 'South African rand', 'South Africa'), ('TRY', 'Turkish lira', 'Türkiye'), ('EGP', 'Egyptian pound', 'Egypt'), ('NGN', 'Nigerian naira', 'Nigeria'), ('KES', 'Kenyan shilling', 'Kenya'), ('PHP', 'Philippine peso', 'Philippines'), ('IDR', 'Indonesian rupiah', 'Indonesia'), ('THB', 'Thai baht', 'Thailand'), ('SEK', 'Swedish krona', 'Sweden'), ('NOK', 'Norwegian krone', 'Norway'), ('DKK', 'Danish krone', 'Denmark'), ('MXN', 'Mexican peso', 'Mexico'), ('BRL', 'Brazilian real', 'Brazil')]


def placeholder_rows(cols, link_base=None):
    """Table rows with names and empty number cells, so the layout does not move when prices arrive."""
    out = []
    for code, name, _ in CURRENCIES:
        nm = f'<a href="{link_base}{code.lower()}/">{name}</a>' if link_base else name
        out.append(f"<tr><th scope=row><b>{code}</b> {nm}</th>" + "<td>…</td>" * cols + "</tr>")
    return "".join(out)
