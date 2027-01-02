"""Live price hub and per-currency price pages."""
from registry import page, DOMAIN, BRAND, AUTHOR, tool_grid, placeholder_rows, REF, REF_FX, ref_stamp, ref_karat_g, money_ref, OZT_G, TOLA_G, ref_has
import art, ui
import os, re

DWT_G = OZT_G / 20  # one pennyweight, 1.55517 g


def _sources_block(body, code=None):
    """Sources and editorial block for price and karat pages (A33, 16 Dec, E-E-A-T): every external source the page
    already cites, listed once with its site, plus who keeps the page, where the prices come from, and the method,
    sources and corrections policies. Collected from the rendered body, so a source added to a page is listed by itself."""
    from urllib.parse import urlparse
    seen, items = set(), []
    for url, text in re.findall(r"""<a\s[^>]*href=["'](https?://[^"']+)["'][^>]*>(.*?)</a>""", body, re.S):
        host = urlparse(url.replace("&amp;", "&")).netloc.lower()
        host = host[4:] if host.startswith("www.") else host
        if not host or "goldtallyinternational" in host or host in ("xaus.com", "exchangerate-api.com", "open.er-api.com") or url in seen:
            continue
        seen.add(url)
        label = re.sub(r"<[^>]+>", "", text).strip() or host
        items.append(f'<li><a href="{url}" rel="noopener">{label}</a> <span class="muted">({host})</span></li>')
    fx = "" if code == "USD" else ", converted at the latest exchange rates from ExchangeRate-API"
    lst = ('<p>Local rates, rules and figures on this page come from these sources, each linked where it is used above:</p><ol class="sources sm">'
           + "".join(items) + "</ol>") if items else ""
    return (f'<section class="band"><div class="wrap prose"><h2 id="sources">Sources and how this page is kept</h2>'
            f'<p>This page is written and kept up to date by the {AUTHOR}. Live prices come from the spot gold price on xaus.com{fx}, and each figure shows the time of its price. '
            'We report prices and their sources; we do not forecast them. How every figure is worked out is on our <a href="/methodology/">methodology</a> page, '
            'how we choose and cite sources is in our <a href="/editorial-policy/#sources">editorial policy</a>, and any error we fix is dated under '
            '<a href="/editorial-policy/#corrections">corrections</a>.</p>' + lst + "</div></section>")


def _city_pages():
    """City rate pages by currency, read from the published articles (live("CUR", "City") calls)."""
    d = os.path.join(os.path.dirname(__file__), "articles")
    out = {}
    for f in sorted(os.listdir(d)):
        if not f.endswith(".py"):
            continue
        t = open(os.path.join(d, f), encoding="utf-8").read()
        m = re.search(r'guide\(\s*"((?:gold-rate|gold-price)-in-[a-z0-9-]+)"', t)
        c = re.search(r'live\("([A-Z]{3})",\s*"([^"]+)"\)', t)
        if m and c:
            out.setdefault(c.group(1), []).append((m.group(1), c.group(2)))
    return out


CITY_PAGES = _city_pages()


# City chips kept off a frozen currency page until its freeze ends: slug -> first build date with the chip (A40, 21 Dec).
_CITY_HOLD = {}  # slug -> "YYYY-MM-DD"; the /pkr/ hold of 21 Dec lifted on 26 Dec (A44)


def city_block(code=None):
    import datetime as _dt
    _today = _dt.datetime.utcnow().strftime("%Y-%m-%d")
    items = [(s, c) for k, v in sorted(CITY_PAGES.items()) if code in (None, k) for s, c in v
             if code is None or _today >= _CITY_HOLD.get(s, "")]
    if not items:
        return ""
    chips = "".join(f'<a class="chip" href="/guides/{s}/">Gold rate in {c}</a>' for s, c in items)
    more = "" if code else ' City pages, the BAJUS price history and the Dubai price comparison are collected in <a href="/guides/topics/gold-prices-by-country/">all our gold price by country guides</a>.'
    return f'<div class="sec-head"><div><h2>Gold rate by city</h2><p>Local shop rates, markets, units and taxes, with sources.{more}</p></div></div><div class="chipgrid">{chips}</div><div class="mt2"></div>'

CUR_PAGES = [
    ("usd", "USD", "US dollars", "Gold Price Today in the USA: 24K to 10K Per Gram and Ounce", "Gold price today in the USA (per ounce and gram, USD)",
     "Today's gold price in US dollars per troy ounce, per gram and per kilo, for 24K, 22K, 18K, 14K and 10K, with the time of the last update and a price history chart.",
     ["<strong>The gold price today in the USA is the spot price of one troy ounce (31.1035 g) of pure gold in US dollars, shown live on the board above; divide it by 31.1035 for the price of one gram.</strong> Gold is priced in dollars worldwide, so this is the reference every other currency on Gold Tally International is converted from. The spot price is the same in every US state and city, so the gold rate today in Washington, Arizona or New York is the figure on the board above. What changes locally is the dealer's premium and the state's sales tax on coins and bars: Washington, for example, has taxed sales of gold bullion and coins as retail sales since 1 January 2026 (<a href='https://dor.wa.gov/node/899' rel='noopener' target='_blank'>Washington Department of Revenue</a>), while Texas exempts them; see <a href='#us-sales-tax'>state sales tax on gold</a>. Coins, bars and jewellery sell above it because dealers add a premium, and buyers pay below it when they buy back.",
      "Spot is the price for gold delivered now, as opposed to a futures price for gold delivered on a later date. No single body sets it. It moves almost around the clock with trading in the London over-the-counter market and on COMEX in New York, and price services publish it as a bid (what dealers pay), an ask (what they charge) and the middle of the two. See <a href='/guides/gold-spot-price-explained/'>gold spot price explained</a> for bid, ask and how quotes are built.",
      "Two published references sit behind most US prices. The LBMA Gold Price is set twice each London working day, at 10:30 and 15:00 UK time, in US dollars per troy ounce, in an auction run by ICE Benchmark Administration (<a href='https://www.lbma.org.uk/prices-and-data/lbma-gold-price/lbma-gold-price' rel='noopener' target='_blank'>LBMA</a>). COMEX gold futures (symbol GC), run by CME Group, are quoted in US dollars and cents per troy ounce, in contracts of 100 troy ounces of gold of at least 995 fineness, and trade on CME Globex from Sunday evening to Friday afternoon US Central time with a daily one hour break (<a href='https://www.cmegroup.com/content/dam/cmegroup/market-regulation/files/gold-futures-and-options-fact-card.pdf' rel='noopener' target='_blank'>CME Group gold fact card</a>).",
      "In the United States, 14K and 10K are the most common jewellery karats: see the <a href='/gold-price/14k/'>14K gold price</a> and the <a href='/gold-price/10k/'>10K gold price</a> per gram. Before you accept a quote from a local jeweler, pawn shop or coin dealer, work out the gold value of the piece first; <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>how to get the best price selling gold jewellery</a> shows the steps. Some buyers quote in pennyweight (1.555 g), which makes a price look larger than the same price per gram, so convert before you compare. The table below converts the ounce price into every unit you are likely to see."],
     [("What is the price of 1 gram of gold in the USA today?", "One gram of 24K gold is worth the spot price per troy ounce divided by 31.1035. The board at the top of this page shows that figure live, with 22K, 18K, 14K and 10K rows below it. Shops sell above this gold value and buy below it."),
      ("What is the price of 1 ounce of gold today?", "The board at the top of this page shows the live spot price of one troy ounce of pure gold in US dollars, with its update time. A 1 oz coin or bar costs that price plus the dealer's premium, and a dealer buying it back pays less than spot."),
      ("Is the gold price per ounce a troy ounce?", "Yes. Gold is always priced per troy ounce of 31.1035 g, which is about 10% heavier than the everyday (avoirdupois) ounce of 28.35 g. See <a href='/guides/troy-ounce-vs-ounce/'>troy ounce vs ounce</a>."),
      ("What is the difference between the spot price and the futures price of gold?", "Spot is the price for gold delivered now. A COMEX futures price is for 100 troy ounces delivered in a set future month, so it often sits a little above spot, reflecting the cost of financing and storing gold until then."),
      ("Why do dealers charge more than the spot price?", "Spot is a wholesale price for large bars. Coins and small bars cost more to make, ship and insure, and dealers add their margin. The gap is the premium over spot; our <a href='/guides/gold-premium-over-spot/'>premium guide</a> shows how to calculate it."),
      ("How is gold taxed when you sell it in the US?", "The IRS treats physical gold as a collectible. According to IRS Topic 409, net capital gains from selling collectibles such as coins are taxed at a maximum 28% rate when held more than one year; gains on gold held one year or less are taxed as ordinary income. Confirm your own case with a tax adviser."),
      ("What is 14K gold worth per gram in USD?", "14K gold is 58.5% pure, so one gram is worth 58.5% of the 24K price per gram. The board above shows the figure."),
      ("How much is a pennyweight of 14K gold worth?", "One pennyweight is 1.55517 g, so a pennyweight of 14K gold is worth the 24K price per gram × 0.585 × 1.55517. The <a href='#per-gram'>karat table</a> on this page shows it per gram, pennyweight and ounce at the last reported price."),
      ("Why is my 14K gold stamped 585?", "585 is the international fineness mark for 14K, meaning 585 parts of gold in 1,000. Fourteen parts in 24 is 58.33%, and under 15 U.S.C. 295 a gold article may fall only three thousandths below the fineness its mark indicates (seven when a whole article is assayed with its solder), so 585 gold comfortably meets a 14K mark."),
      ("How much do pawn shops pay for gold per gram?", "There is no fixed rate. Pawn shops, jewelers and gold buyers each set their own offer below the gold value at spot, and a pawn loan is a loan against the item, not a sale. Work out the gold value per gram from the board above, then compare each offer as a share of it."),
      ("Why is the gold price at a shop near me different from the spot price?", "Spot is the wholesale price of pure gold. A shop selling coins or jewelry adds a premium, making charges and any state sales tax, and a shop buying gold pays below spot to cover testing, refining and its margin. Ask for the price per gram and the karat, and compare it with the live figure on this page.")]),
    ("gbp", "GBP", "British pounds", "Gold Price Today UK: Per Gram and Ounce, 24ct to 9ct (GBP)", "Gold price today in the UK: 24ct, 22ct, 18ct and 9ct per gram in pounds",
     "Gold per gram, ounce and kilo in pounds sterling, for 24K, 22K, 18K, 14K and 9K, with history.",
     ["The UK is the centre of the wholesale gold market. The LBMA Gold Price, the main global benchmark, is set twice each working day, at 10:30 and 15:00 UK time, in US dollars per troy ounce, in an auction run by ICE Benchmark Administration (<a href='https://www.lbma.org.uk/prices-and-data/lbma-gold-price/lbma-gold-price' rel='noopener' target='_blank'>LBMA</a>). UK dealers convert the dollar price to pounds and add their premium, and quote per gram and per troy ounce.",
      "UK jewellery is most often 9ct, 18ct or 22ct. Under the Hallmarking Act 1973, gold items of 1 g or more must be hallmarked before sale: a sponsor's mark, a fineness mark such as 375 for 9ct, 750 for 18ct or 916 for 22ct, and the mark of one of the four UK assay offices in London, Birmingham, Sheffield and Edinburgh (<a href='https://www.gov.uk/government/publications/hallmarking-guidance-notes/hallmarking-is-the-law-guidance-summary' rel='noopener' target='_blank'>GOV.UK hallmarking guidance</a>).",
      "VAT at 20% applies to gold jewellery. Investment gold is exempt under <a href='https://www.gov.uk/guidance/gold-acquisitions-imports-investments-and-vat-notice-70121' rel='noopener' target='_blank'>HMRC VAT Notice 701/21</a>: bars and wafers of at least 995 fineness in a weight accepted by the bullion markets, and coins minted after 1800 of at least 900 fineness that are or were legal tender and normally sell for no more than 180% of the value of their gold. HMRC lists the qualifying coins in <a href='https://www.gov.uk/guidance/investment-gold-coins-and-vat-notice-70121a' rel='noopener' target='_blank'>Notice 701/21A</a> (updated 3 July 2026).",
      "<strong>Bringing gold back from abroad?</strong> New gold jewellery counts towards the £390 goods allowance, and above it you pay 2% duty and 20% import VAT on the whole value; investment gold is free of import VAT. <a href='/guides/bringing-gold-to-the-uk/'>Bringing gold to the UK</a> has the rules, a worked example and how to declare.",
      "Sovereigns and Britannias are UK legal tender, which is why gains on them are generally exempt from Capital Gains Tax. Check HMRC guidance for your circumstances. Gains on bars and most other coins can be taxable: <a href='/guides/how-to-pay-tax-on-selling-gold-in-the-uk/'>tax on selling gold in the UK</a> shows how to work out and report a gain."],
     [("What is 9ct gold worth per gram?", "9ct gold is 37.5% pure, so a gram is worth 37.5% of the 24ct price per gram shown above."),
      ("Is there VAT on gold in the UK?", "Jewellery carries 20% VAT. Investment gold that meets HMRC's definition in VAT Notice 701/21, such as bars of at least 995 fineness and qualifying coins, is VAT exempt."),
      ("When is the LBMA Gold Price set?", "Twice each working day, at 10:30 and 15:00 UK time, in US dollars per troy ounce. ICE Benchmark Administration runs the auction."),
      ("Which gold items need a UK hallmark?", "Gold items weighing 1 g or more must carry a hallmark before they are sold: a sponsor's mark, a fineness mark and a UK assay office mark. Lighter items are exempt.")]),
    ("eur", "EUR", "euros", "Gold Price Today in Euros: 24K, 18K Per Gram and Ounce (EUR)", "Gold price today in euros: 24K, 18K (750) and 14K (585) per gram",
     "Gold per gram, ounce and kilo in euros, from 24K to 9K, with history.",
     ["<strong>Investment gold is exempt from VAT across the European Union under one special scheme, while gold jewellery carries each country's standard VAT rate.</strong> Article 344 of Council Directive 2006/112/EC defines investment gold as bars or wafers of at least 995 thousandths purity in weights accepted by the bullion markets, and gold coins of at least 900 thousandths purity, minted after 1800, that are or have been legal tender in their country of origin and normally sell for no more than 80% above the open market value of their gold (<a href='https://www.legislation.gov.uk/eudr/2006/112/article/344' rel='noopener' target='_blank'>Article 344, Directive 2006/112/EC</a>). Member States may leave bars or wafers of 1 g or less out of the scheme. The European Commission publishes each year a list of coins that meet the coin test; the current one is <a href='https://eur-lex.europa.eu/eli/C/2025/5923/oj/eng' rel='noopener' target='_blank'>valid for the year 2026</a>.",
      "18K (750) is the standard for fine jewellery in Italy, France and Spain. 14K (585) and 8K (333) are common in Germany and Central Europe. Each number is the gold content in parts per thousand, so 585 is 58.5% gold; <a href='/guides/gold-hallmarks-explained/'>gold stamps and hallmarks</a> lists every fineness number.",
      "Many European countries recognise the Common Control Mark, which shows the fineness between a pair of scales.",
      "The board above shows the gold value only: the world price converted to euros, before VAT, the dealer's premium and making charges. When you sell, a buyer pays below it to cover testing, refining and margin, so compare each offer as a share of the gold value of the same karat and weight; <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>how to get the best price selling gold jewellery</a> shows the steps."],
     [("What does 750 mean on European gold?", "750 parts per 1,000, or 75% gold: 18K. 585 is 14K and 333 is 8K."),
      ("Is gold VAT free in the EU?", "Investment gold is exempt across the EU: bars and wafers of at least 995 purity, and coins of at least 900 purity minted after 1800 that are or were legal tender and sell for no more than 80% above their gold value, under Article 344 of Directive 2006/112/EC. Jewellery is not exempt and carries the country's standard VAT rate."),
      ("Who sets the gold price in euros?", "No single body sets a euro retail price. The LBMA Gold Price is set by auction at 10:30 and 15:00 London time in US dollars and also published in euros, and dealers convert the dollar spot price at the current euro to dollar rate. A weaker euro raises the euro price of gold even when the dollar price stays the same."),
      ("How much VAT is charged on gold jewellery in Germany, France and Italy?", "Gold jewellery carries the standard VAT rate: 19% in Germany, 20% in France and 22% in Italy, according to the European Commission's list of rates checked on 13 July 2026. Investment bars and qualifying coins are VAT exempt in all three.")]),
    ("aed", "AED", "UAE dirhams", "Gold Rate in Dubai Today: 24K, 22K, 21K per Gram and Tola", "Gold rate in Dubai today: 24K, 22K, 21K per gram and tola",
     "The Dubai Jewellery Group gold rate per gram for 24K, 22K, 21K and 18K, VAT and making charges explained, and the live world price in dirhams.",
     ["Retail gold rates in Dubai are quoted per gram for 24K, 22K, 21K and 18K, and published daily by the Dubai Gold and Jewellery Group, so most shops display the same rates. The dirham is pegged to the US dollar at 3.6725, so the dirham rate moves with the dollar price of gold.",
      "5% VAT applies to gold jewellery in the UAE. Investment gold is zero rated when it is of 99% purity or more and in a form tradeable in global bullion markets, such as bars and bullion coins, under Article 36 of the VAT Executive Regulation (<a href='https://mof.gov.ae/wp-content/uploads/2025/10/Cabinet-Decision-No.-52-of-2017-of-the-Executive-Regulation-of-the-Federal-Decree-Law-No.-8-of-2017-on-Value-Added-Tax-and-its-amendments.pdf' rel='noopener' target='_blank'>Cabinet Decision No. 52 of 2017, as amended, Ministry of Finance</a>). Jewellery never qualifies, whatever its purity. Visitors may reclaim part of the VAT on eligible purchases through the tourist refund scheme; <a href='/guides/how-to-buy-gold-in-dubai/'>how to buy gold in Dubai</a> covers the receipt and refund steps.",
      "Ten tola bars (116.64 g) are widely traded. Making charges are added to the gold value and often quoted per gram, so compare them between shops."],
     [("What is the 22K gold rate in Dubai today?", "The table on this page shows the latest Dubai Jewellery Group rate we hold for 24K, 22K, 21K and 18K, with its date. The board above shows the live world price per gram in dirhams, which excludes VAT and shop margins."),
      ("Who sets the gold rate in Dubai?", "The Dubai Gold and Jewellery Group publishes suggested daily retail rates per gram for each karat, and most Dubai jewellers display them. Making charges and 5% VAT are added on top."),
      ("Is gold cheaper in Dubai than in India?", "Often, because of lower tax and no Indian customs duty, but customs allowances at home, exchange rates and making charges can change the result. Compare the two with the <a href='/tools/dubai-vs-home-gold-price/'>Dubai vs Home tool</a>, and check the <a href='/guides/dubai-gold-customs-allowance/'>customs allowance for gold bought in Dubai</a> before you fly. For travellers to India, <a href='/guides/bringing-gold-to-india-from-abroad/'>how much gold you can bring to India</a> gives the duty free limits.")]),
    ("sar", "SAR", "Saudi riyals", "Gold Price in Saudi Arabia Today: 21K, 22K, 24K per Gram", "Gold price in Saudi Arabia today: 21K, 22K and 24K per gram",
     "Gold per gram in Saudi riyals for 24K, 22K, 21K and 18K, with per ounce, tola and kilo prices and history.",
     ["21K is the most popular jewellery karat in Saudi Arabia, followed by 18K and 22K, and gold is priced per gram for each karat. The riyal is pegged to the US dollar at 3.75, so the riyal price moves with the dollar spot price.",
      "A shop's price is the weight multiplied by the day's rate for that karat, plus a making charge, plus VAT. Making charges are often quoted per gram, so ask for them as a separate figure and compare shops.",
      "VAT at 15% applies to gold jewellery. Under ZATCA's <a href='https://zatca.gov.sa/en/HelpCenter/guidelines/Documents/Guideline-For-the-Investment-Metals-Sector-under-VAT-Provisions.pdf' rel='noopener' target='_blank'>Guideline for the Investment Metals Sector</a> (Issue 2, May 2026), gold supplied for investment at 99% purity or more, in a form tradable on the international bullion market, such as bars, wafers and minted coins, is zero rated. Jewellery does not qualify, even when gold is its main component.",
      "The Law of Precious Metals and Gemstones bars the sale or display of gold products without the Kingdom's official mark or an accepted registered mark showing purity. Amendments in force since 11 October 2025 removed the old tolerance of up to four karats and require a shop buying gold from an individual to record the seller's name, ID number and nationality on a special invoice. Our <a href=\"/guides/how-to-buy-gold-in-saudi-arabia/\">guide to buying gold in Saudi Arabia</a> covers marks and invoices in detail.",
      "Travellers leaving or entering the Kingdom must declare gold, jewellery, precious metals and cash worth SAR 40,000 or more in total, including jewellery they wear; the limit was SAR 60,000 until June 2026. See <a href=\"/guides/leaving-saudi-arabia-with-gold/\">leaving Saudi Arabia with gold</a> for the grams, the forms and the fines."],
     [("What is 21K gold?", "Gold that is 87.5% pure, marked 875. It is the most common jewellery karat in Saudi Arabia."),
      ("Is there VAT on gold in Saudi Arabia?", "15% VAT applies to jewellery. Gold of 99% purity or higher supplied for investment, in a form tradable on the international bullion market, is zero rated under ZATCA's guideline."),
      ("Why does the Saudi gold price follow the dollar price so closely?", "The riyal is pegged to the US dollar at 3.75, so the riyal price per gram moves almost entirely with the international dollar price.")]),
    ("qar", "QAR", "Qatari riyals", "Gold price in Qatar today (QAR)", "Gold price in Qatar today",
     "Gold per gram in Qatari riyals for 24K, 22K, 21K and 18K, with history.",
     ["The Qatari riyal is pegged to the US dollar at 3.64, so local gold prices follow the dollar spot price closely.",
      "22K and 21K are the most common jewellery karats, with 18K for diamond and designer pieces.",
      "Making charges are quoted separately from the gold rate. Compare them between shops for the same piece."],
     [("What is the 22K price per gram in Qatar?", "The board above shows it in riyals, with its source and update time."),
      ("Is there VAT on gold in Qatar?", "No. Qatar imposes no VAT or sales tax, according to PwC Worldwide Tax Summaries (last reviewed 17 September 2026); a 5% GCC VAT is expected but not yet in force. A shop price is the gold value plus workmanship."),
      ("Where is the Gold Souq in Doha?", "The newer Gold Souq is in Souq Al Najada on Ali Bin Abdulla Street, with more than 40 shops; an older gold market is behind Souq Al Faraj near the Karwa bus station (Marhaba Qatar, 2022).")]),
    ("kwd", "KWD", "Kuwaiti dinars", "Gold price in Kuwait today (KWD)", "Gold price in Kuwait today",
     "Gold per gram in Kuwaiti dinars for 24K, 22K, 21K and 18K, with history.",
     ["The Kuwaiti dinar is one of the highest-valued currencies, so gold prices per gram are small numbers. A dinar is divided into 1,000 fils, so a price in dinars can be written to three decimal places; the tables on this page round to two, the nearest 10 fils. Correction, 16 Dec 2026: this paragraph said the prices here were shown to three decimal places.",
      "21K and 22K are popular for jewellery, and 18K for diamond pieces.",
      "Ask for an invoice that shows weight, karat, gold rate and making charge separately."],
     [("Why are Kuwait gold prices sometimes written to three decimals?", "The dinar is divided into 1,000 fils, so a price in dinars can run to three decimal places: KWD 1.250, for example, is 1 dinar and 250 fils. The tables on this page round to two decimal places, the nearest 10 fils."),
      ("Is there VAT on gold in Kuwait?", "No. Kuwait does not impose VAT on gold purchases, as the Arab Times reported in April 2025. A shop price is the gold value plus the making charge."),
      ("How do I know gold in Kuwait is genuine?", "Look for the Ministry of Commerce and Industry stamp, usually on the inside of a piece. The ministry tests and stamps gold for purity, and unstamped gold found in inspections is confiscated.")]),
    ("inr", "INR", "Indian rupees", "Gold Rate in India Today: 22K (916), 24K Per 10g and 1 kg", "Gold rate in India today: 22K (916) and 24K per gram and 10 grams",
     "The IBJA gold rate per gram and per 10 grams for 24K, 22K, 18K and 14K, how duty and GST build the Indian price, and the live world price in rupees.",
     ["Retail gold rates in India are usually quoted per 10 grams for 24K (999) and 22K (916) gold. Most jewellers start from the benchmark published by the <a href='https://www.ibjarates.com/' rel='noopener' target='_blank'>India Bullion and Jewellers Association (IBJA)</a>, which issues AM and PM rates for 999, 995, 916, 750 and 585 gold on each trading day, then add their own margin. That is why rates differ slightly between cities and shops.",
      "The Indian price is built in layers: the international price converted to rupees, plus import duty, which gives the bullion rate; then making charges; then GST. Since 13 May 2026 the duty on gold has been 15%, made up of 10% basic customs duty and 5% Agriculture Infrastructure and Development Cess, up from 6% (<a href='https://www.businesstoday.in/latest/economy/story/india-hikes-gold-silver-import-duty-to-15-to-curb-imports-but-industry-warns-grey-marketers-may-531170-2026-05-13' rel='noopener' target='_blank'>Business Today</a>, <a href='https://www.khaleejtimes.com/business/markets/indian-gold-silver-futures-jump-import-tariffs-raised' rel='noopener' target='_blank'>Khaleej Times</a>, 13 May 2026). The change was made by Customs notifications 15/2026 and 16/2026 of 12 May 2026. Travellers pay duty on gold above their baggage allowance: <a href='/guides/bringing-gold-to-india-from-abroad/'>how much gold you can bring to India</a> sets out the duty free limits, and <a href='/guides/dubai-gold-customs-allowance/'>how much gold you can take from Dubai</a> covers the UAE side of the trip.",
      "GST on gold jewellery is 3% of the full bill, including the making charge. Duty and GST rates change with budgets and notifications, so confirm the current rates with the <a href='https://www.cbic.gov.in/' rel='noopener' target='_blank'>Central Board of Indirect Taxes and Customs</a>.",
      "Hallmarked jewellery carries the BIS logo, a purity grade such as 22K916 and a six character HUID code, which you can verify with the BIS Care app: <a href='/guides/check-bis-hallmark-huid/'>how to check a BIS hallmark and HUID</a> shows the steps. For what the 916 mark means for purity and value, see <a href='/guides/what-is-916-gold/'>what is 916 gold</a>, and for how a shop adds wastage and making charges to the gold rate, <a href='/guides/gold-making-charges-explained/'>gold making charges explained</a>. Hindi readers can use our <a href='/hi/gold-price/inr/' hreflang='hi'>Hindi gold rate page</a> and the <a href='/hi/guides/how-to-buy-gold-in-india/' hreflang='hi'>Hindi guide to buying gold in India</a>.",
      "The live board at the top of this page converts the international spot price to rupees. It excludes duty, GST and dealer margins, so it sits below the IBJA rate. Use the IBJA rate for shop prices and the board to follow the world price."],
     [("What is the IBJA gold rate today?", "The table on this page shows the latest IBJA rate we hold for 24K, 22K, 18K and 14K gold, per gram and per 10 grams, with its date. IBJA publishes new rates on every trading day, so confirm the current figure on ibjarates.com."),
      ("What is the import duty on gold in India?", "15% since 13 May 2026: 10% basic customs duty plus 5% Agriculture Infrastructure and Development Cess. It was 6% before. Confirm the current rate with CBIC."),
      ("Is GST charged on making charges?", "Yes. GST of 3% applies to the full value of gold jewellery, including the making charge."),
      ("Why is the Indian gold rate higher than the spot price?", "The spot price converted to rupees excludes customs duty, GST and dealer margins, which are added to local retail rates. The board shows the spot-based figure."),
      ("What is 916 gold in India?", "22 karat gold, 91.6% pure, marked 22K916 under the BIS hallmark.")]),
    ("pkr", "PKR", "Pakistani rupees", "Gold Rate in Pakistan Today: 24K and 22K per Tola and Gram", "Gold rate in Pakistan today: 24K and 22K per tola and gram",
     "The sarafa association gold rate per tola and per gram for 24K and 22K, how lower karats and sales tax are worked out, and the live world price in rupees.",
     ["Gold in Pakistan is priced per tola of 11.6638 g and per 10 grams, and the daily rate is quoted for 24K gold. Lower karats are priced from it by purity: 22K at 91.67% of the 24K rate, 21K at 87.5% and 18K at 75%. Smaller weights appear as masha (0.972 g) and ratti (0.1215 g).",
      "Daily rates are announced by sarafa (bullion traders') associations, and newspapers report the rate set by the All Pakistan Sarafa Gems and Jewellers Association. The Competition Commission of Pakistan's first gold market report (<a href='https://cc.gov.pk/home/viewpressreleases/704' rel='noopener' target='_blank'>November 2025</a>) found that daily rates are largely influenced by associations rather than transparent market mechanisms, and that over 90% of gold trading takes place outside formal channels.",
      "The same report puts annual gold consumption at 60 to 90 tonnes and points to inadequate assaying and hallmarking facilities. Ask for an electronic or XRF purity test and have the karat written on your receipt.",
      "Sales tax on locally made gold jewellery is 3%, with no input tax adjustment, under serial 78 of Table 1 of the Eighth Schedule to the Sales Tax Act, 1990, as the Act stood on 30 June 2026 (<a href='https://download1.fbr.gov.pk/Docs/20267171373418951SalesTaxAct1990updatedupto30.06.2026.pdf' rel='noopener' target='_blank'>FBR, Sales Tax Act 1990</a>). Monetary gold is exempt under the Sixth Schedule. The rates can change with each Finance Act, so confirm the current rate with the <a href='https://fbr.gov.pk/' rel='noopener' target='_blank'>Federal Board of Revenue</a> and check that your receipt shows it.",
      "The board shows the spot-based price in rupees. Association and shop rates add their own premiums and reflect the rupee rate in the local market."],
     [("What is the gold rate per tola in Pakistan today?", "The table on this page shows the latest rate we hold from the All Pakistan Sarafa Gems and Jewellers Association for 24K and 22K gold, per gram and per tola, with its date. Rates change on most trading days, so confirm the current figure with your jeweller or a national newspaper."),
      ("How many grams is 1 tola in Pakistan?", "11.6638 grams, so 10 grams is about 0.857 tola. Our <a href='/guides/tola-to-grams/'>tola to grams</a> guide converts masha and ratti too."),
      ("How do I convert the tola rate to a price per gram?", "Divide the tola rate by 11.6638. For the 10 gram rate, divide the tola rate by 1.16638."),
      ("How is the 22K rate worked out from the 24K tola rate?", "Multiply the 24K rate by 0.9167. For 21K multiply by 0.875, and for 18K by 0.75."),
      ("Why is the local tola rate different from Gold Tally International's figure?", "Gold Tally International converts the international spot price. Local rates add dealer premiums and reflect the exchange rate in the local market.")]),
    ("bdt", "BDT", "Bangladeshi taka", "Gold Price in Bangladesh Today: 22 Carat BAJUS Rate Per Vori", "Gold price in Bangladesh today: BAJUS rate per vori and gram",
     "The BAJUS gold rate per vori and per gram for 22K, 21K, 18K and traditional gold, with the live world price in taka and its history.",
     ["The gold price in Bangladesh is the retail rate set by the Bangladesh Jewellers Association (BAJUS). One BAJUS rate applies nationwide, so shops in Dhaka, Chattogram and every other city start from the same figure for each grade. BAJUS announces it per vori (also written bhori) for four grades: 22K, 21K, 18K and traditional gold.",
      "BAJUS reviews its rates against the price of local pure gold, which traders call tejabi gold, and the world market, and it can change them more than once in a week. A new rate usually takes effect from 10 am on the day it is announced, and national newspapers such as <a href='https://en.bonikbarta.com/business/Yuq9q56YITtzECF9' rel='noopener' target='_blank'>Bonik Barta</a> report each change. The official list is on the <a href='https://www.bajus.org/gold-price' rel='noopener' target='_blank'>BAJUS website</a>.",
      "Since 18 June 2026 BAJUS has announced gold prices with VAT included. VAT on gold is now a fixed Tk 2,500 per vori instead of a percentage, and jewellers may not add VAT on gold separately. Making charges (mojuri) are added on top and depend on the design. Budgets can change the VAT rule, so confirm it with the National Board of Revenue.",
      "The live board at the top of this page converts the international spot price to taka. It does not include VAT, the local pure gold premium or dealer margins, so it will not match the BAJUS rate. Use the BAJUS rate for shop prices and the board to follow the world price."],
     [("What is the BAJUS gold price today?", "The table on this page shows the latest BAJUS rate we hold for 22K, 21K, 18K and traditional gold, per vori and per gram, with the date it took effect. BAJUS can change rates at short notice, so confirm the current figure on bajus.org before you buy."),
      ("How do I convert the BAJUS rate per vori to a price per gram?", "Divide the rate per vori by 11.664. To go from a price per gram to a price per vori, multiply by 11.664. One vori is 16 ana, so one ana is 0.729 g."),
      ("Is the gold price the same everywhere in Bangladesh?", "Yes. BAJUS rates apply nationwide. Shops differ in making charges and in the deduction they make when they buy gold back."),
      ("Does the BAJUS rate include VAT?", "Yes. Since 18 June 2026 BAJUS gold rates include VAT, which is a fixed Tk 2,500 per vori. Making charges are extra."),
      ("How many grams is 1 bhori?", "11.664 grams, the same as one tola."),
      ("Why is gold more expensive in Bangladesh than in India or Dubai?", "Mainly because almost no gold is imported commercially. Bangladesh Bank licensed 18 entities, including a bank, to import gold in November 2019, but <a href='https://bdnews24.com/business/z0ac0ea9n4' rel='noopener' target='_blank'>bdnews24 (22 October 2026)</a> reports that legal imports have all but dried up and that most legally arriving gold comes with passengers under the baggage rules, which allow about 10 bhori (117 g) per traveller on payment of a duty per bhori. The price then builds in two steps: the Bangladesh Poddar Samity, the wholesale traders in Tanti Bazar, Old Dhaka, fixes a daily price for pure gold, and BAJUS sets the retail rate from it with a margin for jewellers (<a href='https://en.prothomalo.com/business/xpmgwf0gq0' rel='noopener' target='_blank'>Prothom Alo, 24 October 2025</a>). VAT, now a fixed Tk 2,500 per vori inside the BAJUS rate, and making charges come on top of the world price. Compare the BAJUS rate with the live board on this page to see the gap on any day.")]),
    ("cad", "CAD", "Canadian dollars", "Gold Price Today in Canada: 24K to 10K per Gram in CAD", "Gold price in Canada today: per gram (24K, 14K, 10K) and ounce in CAD",
     "Gold per ounce, gram and kilo in Canadian dollars, from 24K to 10K, with history.",
     ["<strong>The gold price in Canada is the world spot price converted to Canadian dollars: there is no separate national gold rate.</strong> Canadian banks and dealers quote per troy ounce and per gram, and sell coins and bars at a premium above spot. Jewellery is sold mostly in 10K, 14K and 18K.",
      "The best known Canadian bullion coin is the Royal Canadian Mint's Gold Maple Leaf. The 1 oz coin is 99.99% pure gold, weighs 31.11 g, is 30 mm across and has a face value of $50 (<a href='https://www.mint.ca/en/shop/coins/2025/2025-gml-1-oz-9999-pure-gold-coin-bullion' rel='noopener' target='_blank'>Royal Canadian Mint</a>). The face value is legal tender value only; the coin trades on its gold content.",
      "<strong>GST and HST.</strong> According to CRA GST/HST Memorandum 17-1, a precious metal is a bar, ingot, coin or wafer of gold refined to at least 99.5% purity, and a supply of a precious metal is a financial service that is generally exempt from GST/HST. Coins qualify only if issued by a government and usable as currency. Gold below that purity, or in other forms such as jewellery, is generally taxable (<a href='https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/17-1/definition-financial-instrument.html' rel='noopener' target='_blank'>CRA Memorandum 17-1</a>).",
      "Jewellery therefore carries the sales tax of the province where you buy it. The CRA lists 5% GST in Alberta, British Columbia, Manitoba, Quebec, Saskatchewan and the territories (plus provincial sales tax in British Columbia, Manitoba, Quebec and Saskatchewan), 13% HST in Ontario, 14% HST in Nova Scotia since 1 April 2025, and 15% HST in New Brunswick, Newfoundland and Labrador and Prince Edward Island (<a href='https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html' rel='noopener' target='_blank'>CRA GST/HST rates</a>). Confirm the current rate before you buy.",
      "<strong>Quality marks.</strong> Under the Precious Metals Marking Act, marking gold for quality is not mandatory. When a dealer does apply a quality mark such as 14K, the article must also bear a Canadian trademark that is registered or applied for, unless it is hallmarked under UK law or accurately marked under another country's law (<a href='https://competition-bureau.canada.ca/en/labelling/precious-metals/precious-metals-marking' rel='noopener' target='_blank'>Competition Bureau</a>)."],
     [("Is there GST or HST on gold in Canada?", "Gold bars, ingots, wafers and government-issued coins of at least 99.5% purity are precious metals under CRA Memorandum 17-1, and their supply is generally exempt from GST/HST. Jewellery and lower purity gold are generally taxable at the GST or HST rate of the province."),
      ("What does 10K mean on Canadian jewellery?", "10K gold is 10 parts gold in 24, or 41.7% pure. Canadian rules also allow it to be marked .417. Multiply the weight by 0.417 to get the pure gold it contains."),
      ("Does gold have to be stamped in Canada?", "No. Under the Precious Metals Marking Act a quality mark is voluntary. If a quality mark such as 14K is applied, the item must also carry a registered or applied-for Canadian trademark."),
      ("How pure is a Gold Maple Leaf coin?", "The standard 1 oz Gold Maple Leaf from the Royal Canadian Mint is 99.99% pure gold, weighs 31.11 g and has a $50 face value. It meets the CRA purity test for GST/HST exempt precious metal.")]),
    ("aud", "AUD", "Australian dollars", "Gold Spot Price Australia Today: AUD Per Ounce and Gram", "Gold spot price in Australia today: per ounce and gram (24K, 18ct, 9ct) in AUD",
     "Gold per ounce, gram and kilo in Australian dollars, from 24K to 9K, with history.",
     ["<strong>The gold price in Australia is the world spot price converted to Australian dollars: there is no separate national gold rate.</strong> Dealers quote per troy ounce, per gram and per kilo, and buyers of jewellery and scrap usually quote a price per gram for each karat. Jewellery is mostly 9ct, 14ct and 18ct.",
      "The Perth Mint, operated by Gold Corporation and wholly owned by the Government of Western Australia, issues the Australian Kangaroo bullion coin. The 1 oz coin contains one troy ounce of 99.99% pure gold and is legal tender with a face value of A$100 (<a href='https://www.perthmint.com/shop/bullion/bullion-coins/australian-kangaroo-2026-1oz-gold-bullion-coin/' rel='noopener' target='_blank'>Perth Mint</a>). The Reserve Bank of Australia also holds gold in the country's reserves: in December 2026 it said it had sold around 36 tonnes, a little under half of its 80 tonnes, as explained in <a href='/guides/reserve-bank-of-australia-gold-sale/'>why the Reserve Bank of Australia sold 36 tonnes of gold</a>.",
      "<strong>GST on gold.</strong> For GST, a precious metal is gold of at least 99.5% fineness in an investment form. The first supply of a precious metal after refining is GST-free and later supplies are input taxed, so no GST is added when you buy or sell investment bullion (<a href='https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/in-detail/rules-for-specific-transactions/reverse-charge-for-valuable-metals/sales-covered-by-a-reverse-charge' rel='noopener' target='_blank'>ATO</a>). ATO ruling GSTR 2003/10 explains that investment form means a bar, wafer or coin that carries a mark guaranteeing its fineness and usually trades at a price set by the spot price of its metal (<a href='https://www.ato.gov.au/law/view/pdf/pbr/gstr2003-010.pdf' rel='noopener' target='_blank'>GSTR 2003/10</a>).",
      "The same ruling says jewellery is not precious metal for GST, and that proof and other numismatic coins, which sell on rarity and condition, are not precious metal either. Those are taxable sales, so GST at the standard 10% rate is included in the price. Gold below 99.5% or not in investment form, such as dore or granules, is a valuable metal and is reverse charged when sold to a registered business."],
     [("Is there GST on gold bullion in Australia?", "No GST is charged on gold of at least 99.5% fineness in investment form (bars, wafers and bullion coins). The first sale after refining is GST-free and later sales are input taxed, according to the ATO."),
      ("Is there GST on gold jewellery in Australia?", "Yes. ATO ruling GSTR 2003/10 says jewellery made of gold is not precious metal for GST, so jewellery sales are taxable and the price includes GST."),
      ("Are proof and collectable gold coins GST free?", "Generally not. GSTR 2003/10 treats proof coins and other numismatic coins that sell on rarity and condition as outside the precious metal definition, so GST applies."),
      ("What is 9ct gold worth per gram in Australia?", "9ct gold is 37.5% pure, so a gram contains 0.375 g of gold. Multiply the 24K price per gram above by 0.375 for its gold value. Buyers pay less than this to cover refining and margin.")]),
    ("sgd", "SGD", "Singapore dollars", "Gold Price Today in Singapore: 999, 916, 14K Per Gram (SGD)", "Gold price in Singapore today, 916 and 999 per gram",
     "Today's gold price in Singapore per gram for 999 (24K) and 916 (22K) gold in Singapore dollars, plus 21K to 9K, per ounce and kilo, with a price graph.",
     ["<strong>The gold price in Singapore is the world spot price converted to Singapore dollars: there is no national gold rate.</strong> Jewellers quote a price per gram for 916 (22K) and 999 (24K) gold and add a workmanship charge. Banks and bullion dealers quote bars and coins per troy ounce and per gram, at a premium above spot.",
      "<strong>GST on investment gold.</strong> Since 1 October 2012 the import and supply of investment precious metals (IPM) in Singapore have been exempt from GST (<a href='https://www.iras.gov.sg/media/docs/default-source/e-tax/etaxguides_gst_gold-jewellery-industry.pdf' rel='noopener' target='_blank'>IRAS e-Tax Guide</a>). Gold bars qualify at 99.5% purity or higher in a form traded on the international bullion market, and coins qualify when they are listed in the Fourth Schedule of the GST Act. Jewellery, decorative pieces, collectible and commemorative coins, medals and scrap gold do not qualify (<a href='https://www.customs.gov.sg/individuals/GST-exemption-for-investment-precious-metals' rel='noopener' target='_blank'>Singapore Customs</a>).",
      "<strong>GST on jewellery.</strong> Gold jewellery is a standard-rated supply, so a GST-registered jeweller charges GST at 9%. Tourists pay it too, and can claim it back under the electronic Tourist Refund Scheme when the shop operates the scheme, according to the IRAS e-Tax Guide on the gold jewellery industry. When you trade in old gold jewellery for new, IRAS lets the jeweller charge GST only on the difference in value, as long as you are not GST-registered yourself. That concession does not cover gold bars, loose gold or scrap.",
      "<strong>Large cash purchases.</strong> Under the Precious Stones and Precious Metals (Prevention of Money Laundering, Terrorism Financing and Proliferation Financing) Act 2019, a regulated dealer must carry out customer due diligence and file a cash transaction report for a cash or cash-equivalent sale above S$20,000. Two or more sales to the same customer on one day are added together (<a href='https://acd.mlaw.gov.sg/compliance/transaction-based-requirements/' rel='noopener' target='_blank'>Ministry of Law AML/CFT Division</a>). If the checks cannot be completed, the dealer must not go ahead with the sale."],
     [("Is there GST on gold in Singapore?", "Investment gold is exempt: bars of 99.5% purity or higher and coins listed in the Fourth Schedule of the GST Act, since 1 October 2012. Gold jewellery, collectible coins and scrap are taxable at the standard GST rate of 9%."),
      ("Is 916 gold jewellery GST-free in Singapore?", "No. Jewellery is not an investment precious metal, so a GST-registered jeweller charges 9% GST on it. Tourists can claim the GST back through the electronic Tourist Refund Scheme if the shop operates it."),
      ("Do I pay GST on the full price when I trade in old gold jewellery?", "Usually not. If you are not GST-registered, IRAS lets the jeweller charge GST only on the difference between the new and the old gold jewellery. In the IRAS example, a S$1,500 new piece against S$1,200 of old jewellery gives GST of S$27 on the S$300 difference."),
      ("How much gold can I bring into Singapore without a permit?", "For investment precious metals carried for personal use, Singapore Customs requires no permit up to a total of 0.5 kg. Above that you need a GST Relief Permit. Declare all investment precious metals at the Red Channel when you arrive."),
      ("What is 916 gold?", "Gold that is 91.6% pure, which is 22 karat. 999 gold is 99.9% pure, sold as 24 karat."),
      ("What is the 916 gold price per gram in Singapore today?", "One gram of 916 gold holds 0.916 g of pure gold, so its value is 0.916 times the 999 price per gram. The karat table on this page shows both live in Singapore dollars. A jeweller adds a workmanship charge and 9% GST when selling 916 jewellery, and pays less than this value when buying it back.")]),
    ("myr", "MYR", "Malaysian ringgit", "Harga emas hari ini: gold price in Malaysia per gram", "Gold price in Malaysia today (harga emas hari ini)",
     "Gold per gram in ringgit for emas 999 (24K), emas 916 (22K) and 18K, with history.",
     ["<strong>The gold price in Malaysia is the world spot price converted to ringgit: there is no single national gold rate.</strong> Jewellers quote harga emas per gram for emas 999 (24K, 99.9% pure) and emas 916 (22K, 91.6% pure), and add a workmanship charge on jewellery. Banks and bullion dealers quote a buying and a selling price for bars and coins.",
      "<strong>Kijang Emas.</strong> Malaysia's own gold bullion coin is the Kijang Emas, issued and guaranteed by Bank Negara Malaysia. It is 999.9 parts per thousand pure gold, comes in 1 oz, ½ oz and ¼ oz sizes with face values of RM200, RM100 and RM50, and is legal tender. Bank Negara says it is bought and resold at the current daily international gold price according to its weight; the face value is largely symbolic (<a href='https://www.bnm.gov.my/-/faqs-on-the-kijang-emas-gold-bullion-coin' rel='noopener' target='_blank'>Bank Negara Malaysia</a>).",
      "<strong>No SST on gold.</strong> When the sales tax was revised on 1 July 2025, the Treasury secretary-general said gold would stay outside the Sales and Service Tax for investment, cultural and economic reasons, and that no tax is imposed even on a gold necklace bought in a jewellery shop (<a href='https://www.thestar.com.my/news/nation/2025/06/27/gold-not-subject-to-sst-due-to-investment-cultural-economic-reasons-says-treasury-sec-gen' rel='noopener' target='_blank'>The Star, 27 June 2025</a>). Tax rules can change in a budget, so confirm with the Royal Malaysian Customs Department.",
      "<strong>Import duty on gold bars.</strong> The Customs Duties (Amendment) Order 2026 cut the import duty on minted 999.9 gold bars from 10% to 0% from 1 November 2026 (<a href='https://www.thestar.com.my/news/nation/2026/10/04/gold-bars-get-a-tax-break' rel='noopener' target='_blank'>The Star, 4 October 2026</a>). Check the customs guidelines for tariff codes and declaration rules before you import bars."],
     [("What is emas 916?", "Gold that is 91.6% pure, which is 22K. Emas 999 is 99.9% pure, or 24K. To find the gold value of emas 916, multiply its weight in grams by 0.916 and by the 24K price per gram."),
      ("Is there SST on gold in Malaysia?", "No. The Treasury secretary-general said in June 2025 that gold, including jewellery bought in a shop, is not subject to the Sales and Service Tax. Workmanship charges are part of the shop price. Confirm the current rule with the Royal Malaysian Customs Department."),
      ("What is Kijang Emas?", "Malaysia's gold bullion coin, issued by Bank Negara Malaysia in 1 oz, ½ oz and ¼ oz sizes. It is 999.9 pure gold and legal tender, and it is bought and sold at the daily international gold price for its weight."),
      ("Is there import duty on gold bars in Malaysia?", "From 1 November 2026 the import duty on minted 999.9 gold bars is 0%, down from 10%, under the Customs Duties (Amendment) Order 2026.")]),
]

CUR_PAGES += [
    ("bhd", "BHD", "Bahraini dinars", "Gold price in Bahrain today (BHD)", "Gold price in Bahrain today",
     "Gold per gram in Bahraini dinars for 24K, 22K, 21K and 18K, with history.",
     ["The Bahraini dinar is pegged to the US dollar at 0.376, so local gold prices follow the dollar spot price closely. A dinar is divided into 1,000 fils, so a price in dinars can be written to three decimal places; the tables on this page round to two, the nearest 10 fils. Correction, 17 Dec 2026: this paragraph said the prices here were shown to three decimal places.",
      "21K and 22K are the most popular jewellery karats, and 18K is common for diamond pieces. Making charges are quoted separately from the gold rate.",
      "Ask whether VAT is included in the quoted price, and keep an itemised invoice showing weight, karat and charges."],
     [("Is there VAT on gold jewellery in Bahrain?", "Yes. The standard VAT rate in Bahrain is 10% (PwC Worldwide Tax Summaries, last reviewed 26 July 2026). Only gold, silver and platinum at least 99% pure and tradeable on global bullion markets are zero rated as investment metal (KPMG Bahrain, September 2021), so 21K and 22K jewellery carries the standard rate."),
      ("What does the Bahrain gold hallmark look like?", "It is a block mark with the Kingdom of Bahrain logo and the fineness in parts per thousand: 916 for 22 carat, 875 for 21 carat, 750 for 18 carat and 585 for 14 carat, according to the Ministry of Industry and Commerce. Silver carries a Delmon head sign and platinum a camel."),
      ("Why are Bahrain gold prices sometimes written to three decimals?", "The dinar is divided into 1,000 fils, so a price in dinars can run to three decimal places: BHD 1.250, for example, is 1 dinar and 250 fils. The tables on this page round to two decimal places, the nearest 10 fils.")]),
    ("omr", "OMR", "Omani rials", "Gold price in Oman today (OMR)", "Gold price in Oman today",
     "Gold per gram in Omani rials for 24K, 22K, 21K and 18K, with history.",
     ["The Omani rial is pegged to the US dollar at 0.3845 and is divided into 1,000 baisa, so a price in rials can be written to three decimal places; the tables on this page round to two, the nearest 10 baisa. Correction, 17 Dec 2026: this paragraph said the prices here were shown to three decimal places.",
      "22K and 21K jewellery are the most common, with traditional Omani designs often made in 21K.",
      "Compare making charges between shops for the same piece, and check whether VAT is included in the quote."],
     [("What karat is most common in Oman?", "22K and 21K are the most widely sold jewellery karats."),
      ("Is there VAT on gold in Oman?", "Yes. Oman's standard VAT rate is 5% (in force since 16 April 2021) and applies to jewellery. Investment gold, silver and platinum are zero-rated under the VAT Law."),
      ("Where do people buy gold in Muscat?", "The Muttrah Souq has gold shops, and traders there quote a price per gram without workmanship, then add the making charge for the piece.")]),
    ("lkr", "LKR", "Sri Lankan rupees", "Gold Price in Sri Lanka Today: 22K, 24K Per Pawn, Graph", "Gold price in Sri Lanka today, per pawn and per gram",
     "Today's gold price in Sri Lanka per pawn (8 g sovereign) and per gram in rupees for 24K, 22K, 21K and 18K, with a price graph from 1 month to 5 years.",
     ["In Sri Lanka gold is commonly priced per pawn, also called a sovereign, which weighs 8 grams. Rates are quoted for 24K and 22K.",
      "To convert a per gram price to a per pawn price, multiply by 8. Gold Tally International's figures are spot-based; local dealer rates add their own margins.",
      "Pawning gold is common in Sri Lanka. Pawning advances by banks reached Rs. 1.11 trillion at the end of June 2026, up Rs. 211.9 billion (23.6%) in six months, according to Central Bank of Sri Lanka data reported by <a href='https://www.newswire.lk/2026/10/06/gold-backed-bank-lending-jumps-rs-211-9-bn-in-first-half-of-2026-cbsl/' rel='noopener' target='_blank'>Newswire</a> (6 October 2026). The amount advanced is based on gold content, so know the weight and karat of each piece."],
     [("How many grams is one pawn of gold?", "One pawn, or sovereign, is 8 grams."),
      ("How do I get the price of one pawn?", "Multiply the price per gram for the karat by 8."),
      ("How much can I borrow against gold in Sri Lanka?", "Since 25 May 2026, licensed banks and licensed finance companies may lend at most 70% of the value of gold given as collateral, and existing loans follow the limit when they are renewed (Central Bank of Sri Lanka, 24 May 2026). Each lender sets its own gold value and interest rate within that limit."),
      ("Is there VAT on gold jewellery in Sri Lanka?", "Yes. Sri Lanka's VAT rate has been 18% since 1 January 2024 (Gazette No. 2363/22), and jewellery and gold are not on the Inland Revenue Department's list of VAT-exempt goods from that date. Locally made jewellery and imported gold coins have carried VAT at 18% since then, as reported by the Daily FT on 5 January 2024. Confirm the current rate with the Inland Revenue Department before you buy."),
      ("Is gold hallmarked in Sri Lanka?", "Hallmarking is voluntary. The Sri Lankan Assay Office of the National Gem and Jewellery Authority tests and marks gold at 999, 916, 875, 750, 585, 417, 375 and 333 parts per thousand."),
      ("Where can I see a gold price graph for Sri Lanka?", "The price history chart on this page shows gold in Sri Lankan rupees for 1 month, 3 months, 6 months, 1 year or 5 years, per ounce or per gram. Past prices are converted at today's exchange rate, so the graph shows the gold price trend, not the rupee rate on each past day.")]),
    ("npr", "NPR", "Nepalese rupees", "Gold Price Today in Nepal: Rate per Tola and 10 Grams (NPR)", "Gold price today in Nepal: rate per tola, 10 grams and gram in rupees",
     "Gold rate per tola and per 10 grams in Nepalese rupees, with history.",
     ["The gold price in Nepal is the daily rate announced by the Federation of Nepal Gold and Silver Dealers' Association (FENEGOSIDA). It is quoted per tola of 11.664 g for two grades: fine (hallmark) gold and tejabi gold, which is priced a little lower. On 22 December 2026 the federation set gold at Rs 245,100 per tola, down Rs 3,000 from Rs 248,100 on 21 December, and silver at Rs 3,060 per tola, down Rs 90 (<a href='https://english.onlinekhabar.com/gold-price-drops-by-rs-3000-per-tola-silver-falls-by-rs-90.html' rel='noopener' target='_blank'>Onlinekhabar, 22 December 2026</a>; <a href='https://theannapurnaexpress.com/story/69822/' rel='noopener' target='_blank'>The Annapurna Express, 22 December 2026</a>). On 13 December it was Rs 252,700 (<a href='https://english.khabarhub.com/2026/13/579135/' rel='noopener' target='_blank'>Khabarhub</a>). On 1 December it was Rs 244,000, down Rs 5,100 in one day (<a href='https://english.onlinekhabar.com/gold-price-falls-again.html' rel='noopener' target='_blank'>Onlinekhabar, 1 December 2026</a>). Tejabi gold is quoted a little lower: on 16 October 2026 the rates were Rs 290,100 per tola for fine gold and Rs 289,400 for tejabi, as reported by <a href='https://www.sharesansar.com/newsdetail/gold-price-rises-by-rs-1700-per-tola-today-check-todays-trading-rate-2026-10-16' rel='noopener' target='_blank'>ShareSansar</a>.",
      "Jewellers price their gold from the federation's rate and add making charges, which depend on the design, plus a 0.5% skill promotion fee since fiscal year 2083/84; <a href='/guides/how-to-buy-gold-in-nepal/'>how to buy gold in Nepal</a> sets out the fee, the VAT position and the Rs 1 million bank payment rule, and the <a href='/guides/gold-rate-in-kathmandu-today/'>gold rate in Kathmandu today</a> covers New Road shops and how making charges (jyala) are added in the capital. To get a price per gram, divide the tola rate by 11.664; for 10 grams, divide it by 1.1664.",
      "Gold reaches the Nepali market through commercial banks. According to the <a href='https://kathmandupost.com/money/2026/11/19/gold-cheaper-by-rs78-400-a-tola-in-10-months' rel='noopener' target='_blank'>Kathmandu Post (19 November 2026)</a>, Nepal Rastra Bank, the central bank, authorises banks to import up to 20 kg a day, traders can buy only 1 kg at a time from banks, banks pay 20% customs duty, and buyers also bear about 1% in bank charges and a skills-promotion fee collected by traders.",
      "Duty changes move the local rate at once. When the government cut customs duty from 20% to 10% in November 2024, the federation's hallmark rate fell by Rs 15,900 per tola in one day, to Rs 151,300 (<a href='https://kathmandupost.com/money/2024/11/25/gold-prices-drop-by-rs15-900-per-tola-after-customs-duty-reduced' rel='noopener' target='_blank'>Kathmandu Post, 25 November 2024</a>). The budget for fiscal year 2026/27 moved it back up from 10% to 20% for gold and silver, and the hallmark rate rose Rs 20,500 in one day, from Rs 290,600 to a record Rs 311,100 per tola on 31 May 2026 (<a href='https://en.himalpress.com/duty-hike-pushes-gold-to-record-high-of-rs-311100/' rel='noopener' target='_blank'>Himal Press, 31 May 2026</a>). The duty has changed several times, so confirm the current rate with the Department of Customs. Travellers have their own limits: a Nepali returning from abroad may bring 25 g of gold jewellery duty free (50 g for a woman), as set out in <a href='/guides/bringing-gold-to-nepal/'>how much gold you can bring to Nepal</a>.",
      "The board at the top of this page converts the international spot price to rupees. It leaves out customs duty, bank charges and dealer margins, so the federation's rate per tola is higher. The Nepali rupee is pegged to the Indian rupee at Rs 160 for IRs 100, so rupee moves against the US dollar follow the Indian rupee."],
     [("What is the gold price per tola in Nepal today?", "The daily rate is announced by the Federation of Nepal Gold and Silver Dealers' Association for fine (hallmark) and tejabi gold, and national newspapers report it each morning. The board on this page shows the international price converted to rupees, which is lower because it leaves out customs duty and dealer margins."),
      ("What is tejabi gold?", "Tejabi gold is a grade quoted separately by Nepal's dealers' federation, priced slightly below fine (hallmark) gold."),
      ("How many grams is a tola in Nepal?", "One tola is 11.664 grams. Ten grams is about 0.857 tola."),
      ("Why is gold more expensive in Nepal than the world price?", "Banks pay customs duty on imported gold (20% as reported in November 2026), and buyers also bear bank charges and dealer margins. These sit on top of the converted international price."),
      ("What was the highest gold price in Nepal?", "The Kathmandu Post reported a record of Rs 339,300 per tola on 29 January 2026.")]),
    ("nzd", "NZD", "New Zealand dollars", "Gold Price Today NZ: 24K, 18ct, 9ct Per Gram and Ounce (NZD)", "Gold price today in New Zealand: 24K, 18ct and 9ct per gram in NZ dollars",
     "Gold per ounce, gram and kilo in New Zealand dollars, from 24K to 9K, with history.",
     ["<strong>New Zealand charges no GST on fine metal: gold of at least 99.5% fineness.</strong> Inland Revenue lists it as an exempt supply when a dealer sells it or anyone imports it; newly refined fine metal sold by a refiner to a dealer as an investment item is zero-rated (<a href='https://www.ird.govt.nz/en/gst/charging-gst/exempt-supplies' rel='noopener' target='_blank'>Inland Revenue, exempt supplies</a>). The Goods and Services Tax Act 1985 defines fine metal as gold \"in any form\" of that fineness, and sets GST at 15% (<a href='https://www.legislation.govt.nz/act/public/1985/141/en/latest/' rel='noopener' target='_blank'>GST Act 1985</a>, sections 2 and 8). Where New Zealanders buy bullion and how to compare a dealer's price are covered in <a href='/guides/how-to-buy-gold-in-new-zealand/'>how to buy gold in New Zealand</a>.",
      "Jewellery is not fine metal. 9ct (375), 14ct (585) and 18ct (750) gold is 37.5%, 58.5% and 75% pure, so it is taxed like other goods, and a GST registered jeweller's price includes 15% GST (<a href='https://taxpolicy.ird.govt.nz/publications/2015/2015-ip-gst-current-issues/chapter-4' rel='noopener' target='_blank'>Inland Revenue policy paper on alloy gold</a>). Read the carat from the stamp on the piece; <a href='/guides/gold-hallmarks-explained/'>gold stamps and hallmarks</a> explains each number.",
      "The board above shows the gold value only: the world price converted to New Zealand dollars, before GST, the dealer's premium and making charges. When you sell, a buyer pays below it to cover testing, refining and margin, so compare each offer as a share of the gold value of the same carat and weight; <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>how to get the best price selling gold jewellery</a> shows the steps."],
     [("Is there GST on gold in New Zealand?", "Fine metal, gold of at least 99.5% fineness in any form, is exempt from GST when a dealer sells it, according to Inland Revenue. Jewellery of 9ct, 14ct or 18ct is below that fineness and carries GST at 15% when sold by a GST registered business. Confirm current rules with Inland Revenue."),
      ("What does 375 mean on gold?", "It is the fineness in parts per thousand: 375 is 9ct, 37.5% gold. 585 is 14ct and 750 is 18ct.")]),
    ("hkd", "HKD", "Hong Kong dollars", "Gold Price Today in Hong Kong: 24K Per Gram and Tael (HKD)", "Gold price in Hong Kong today, per tael and per gram",
     "Today's gold price in Hong Kong per tael (37.429 g), per gram and per ounce in Hong Kong dollars for 24K chuk kam, 22K and 18K, with a price graph.",
     ["Hong Kong jewellers, banks and bullion dealers quote gold in Hong Kong dollars per tael (leung) of 37.429 g. To turn a per gram price into a per tael price, multiply by 37.429; to go back, divide by 37.429.",
      "The Chinese Gold and Silver Exchange Society, founded in 1910, ran Hong Kong's tael gold market for more than a century; the Hong Kong Gold Exchange (HKGX) succeeded it as the city's physical gold and silver trading venue on 1 January 2025 (<a href='https://hkgx.com.hk/en/whatis' rel='noopener' target='_blank'>HKGX, What is HKGX</a>).",
      "Chuk kam (足金) jewellery must be at least 999 parts per thousand pure under Hong Kong law and is sold by weight. Jewellers post a daily 足金飾金 (chuk kam ornament) price per tael, with a selling price and a lower buying price: on 1 May 2026 Chow Sang Sang and Chow Tai Fook sold chuk kam ornaments at HKD 52,020 per tael and bought them back at HKD 41,620, while Chow Sang Sang sold chuk kam bars at HKD 46,370 per tael (<a href='https://www.stheadline.com/investment/3567915/%E8%B3%A3%E9%87%91%E5%A5%97%E7%8F%BE%E6%94%BB%E7%95%A5-%E9%BB%83%E9%87%91%E5%83%B9%E5%80%BC%E9%BB%9E%E8%A8%88%E8%B3%A3%E9%87%91%E5%9B%9B%E5%A4%A7%E9%80%94%E5%BE%91-%E5%AF%A6%E9%87%91%E9%A3%BE%E9%87%91%E7%89%8C%E5%83%B9%E6%AF%94%E8%BC%83' rel='noopener' target='_blank'>Sing Tao Headline, 2 May 2026</a>). To see what a shop adds above the gold value, compare its posted 飾金 price per tael with the 24K tael row on this page. 18K is used for diamond and designer pieces.",
      "Hong Kong charges no GST, VAT, sales tax or import duty on gold (<a href='https://bullionstar.com/gold-university/hong-kong-gold-market' rel='noopener' target='_blank'>BullionStar</a>). Use the <a href='/tools/gold-unit-converter/'>gold unit converter</a> to switch between taels, grams and ounces."],
     [("How many grams is a tael in Hong Kong?", "37.429 grams, about 1.2 troy ounces. Mainland China's market tael is 50 grams."),
      ("How do I work out the gold price per tael?", "Multiply the price per gram for the karat by 37.429. The table on this page does this for 24K, 22K, 21K and 18K at the live price."),
      ("What is chuk kam gold?", "Pure gold jewellery sold by weight. Under Hong Kong's gold marking order, an article marked 足金 (chuk kam) must be at least 999 parts per thousand fine.")]),
    ("cny", "CNY", "Chinese yuan", "Gold Price Today in China: 24K, 18K per Gram in CNY (Yuan)", "Gold price today in China: 24K, 22K and 18K per gram in yuan (CNY)",
     "Gold per gram in Chinese yuan for 24K, 22K and 18K, with history.",
     ["<strong>China has its own yuan gold benchmark: the Shanghai Gold Benchmark Price, set by the Shanghai Gold Exchange (SGE) in yuan per gram for 1 kg bars of at least 999.9 fineness.</strong> It was launched on 19 April 2016, when the first price was 256.92 yuan per gram, and is set in auction rounds in a morning and an afternoon session each trading day, with fixings from 10:15 and 15:00 Shanghai time (<a href='https://en.sge.com.cn/eng_news_News/537464' rel='noopener' target='_blank'>SGE launch release</a>; <a href='https://en.sge.com.cn/upload/file/202001/17/RnByn7qMIWiZca3s.pdf' rel='noopener' target='_blank'>SGE benchmark rules</a>, articles 17 to 19 and annex 2). Exchange members take part, not individuals; banks and gold shops set their own prices with the exchange price as a reference.",
      "<strong>足金 (zu jin) on Chinese jewellery means at least 990 parts per thousand gold, not 999.</strong> GB 11887-2012, the mandatory national standard for the fineness and naming of precious metal jewellery, was amended from 4 May 2016: jewellery above 990 must be named 足金, and the separate 千足金 (999) name was removed. 万足金 is a trade term the standard does not define (<a href='https://news.ifeng.com/c/7fdEn6pUvdr' rel='noopener' target='_blank'>ifeng, April 2016</a>). If you are paying for 999 or 999.9 gold, check the fineness number on the piece and on the receipt. 18K (750) is used for gem-set pieces; <a href='/guides/gold-hallmarks-explained/'>gold stamps and hallmarks</a> explains each number.",
      "<strong>VAT on exchange gold.</strong> Under Ministry of Finance and State Taxation Administration Announcement 2025 No. 11, in force from 1 November 2025 to 31 December 2027, a sale of standard gold (AU99.5 to AU99.99 bars of 50 g to 12.5 kg) on the exchange is exempt from VAT while the gold stays in the vault. When it is withdrawn, the treatment depends on its use: investment use (bars of at least 99.5% gold, or gold coins issued by the People's Bank of China) or any other use (<a href='https://jiangsu.chinatax.gov.cn/art/2025/10/29/art_23636_11181.html' rel='noopener' target='_blank'>announcement text, State Taxation Administration Jiangsu</a>, articles 1, 4, 5 and 13). A shop's price for jewellery or a small bar includes its VAT and margin. On 23 December 2026 the big jewellery brands listed 足金 jewellery at 1,093 to 1,095 yuan per gram before the workmanship charge, unchanged from the day before: Chow Tai Fook 1,095, Lao Feng Xiang 1,095 and Chow Sang Sang 1,093 (<a href='https://www.jiemian.com/article/15478750.html' rel='noopener' target='_blank'>Jiemian, 23 December 2026</a>). Brands change these prices daily, so compare a shop's per gram price with the 24K row on this page to see what you pay above the gold value. Confirm current rules with the State Taxation Administration.",
      "The board above shows the gold value only: the world price converted to yuan, before VAT, the shop's margin and the workmanship charge. When you sell, a buyer pays below it, so compare each offer per gram with the row for the same fineness; <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>how to get the best price selling gold jewellery</a> shows the steps."],
     [("What does 足金 (zu jin) mean on gold?", "At least 990 parts per thousand gold. Under China's national standard GB 11887-2012, as amended from 4 May 2016, jewellery above 990 is named 足金, and the 千足金 (999) name was dropped. Read the fineness number on the piece and the receipt to know whether it is 990, 999 or 999.9."),
      ("What is the Shanghai Gold Benchmark Price?", "The Shanghai Gold Exchange's yuan benchmark for 1 kg bars of at least 999.9 fineness, quoted in yuan per gram and set in auction rounds in a morning and an afternoon session each trading day since 19 April 2016. Exchange members trade in the auction; banks and shops use the result as a reference for their own prices.")]),
    ("jpy", "JPY", "Japanese yen", "Gold Price in Japan Today: 24K, 22K, 18K Per Gram (JPY)", "Gold price today in Japan: 24K, 22K and 18K per gram in yen",
     "Gold per gram in Japanese yen for 24K, 18K and 14K, with history.",
     ["Japanese dealers quote gold per gram, and retail prices usually include the 10% consumption tax.",
      "Jewellery is marked with the karat before the number, such as K18 or K24, and sometimes with a national hallmark.",
      "Buying and selling prices are both published by dealers. The gap between them is the dealer's spread."],
     [("What does K18 mean?", "18 karat gold, 75% pure. Japan writes the K before the number.")]),
    ("chf", "CHF", "Swiss francs", "Gold Price Today in Switzerland: 24K, 18K per Gram in CHF", "Gold price today in Switzerland: 24K, 18K and 14K per gram in Swiss francs",
     "Gold per gram, ounce and kilo in Swiss francs, from 24K to 9K, with history.",
     ["<strong>In Switzerland, investment gold of at least 995 fineness and state-minted gold coins are exempt from VAT, while gold jewellery and gold watches carry the standard rate of 8.1%.</strong> Article 44 of the VAT Ordinance (MWSTV, SR 641.201) lists the exempt gold: state-minted gold coins; gold for investment of at least 995 parts per thousand as cast bars, or stamped bars, that show their fineness and the stamp of a recognised assayer-melter (a stamped bar may carry a responsibility mark registered in Switzerland instead); gold granules of at least 995, packed and sealed by a recognised assayer-melter; and raw gold, semi-finished gold, scrap and clippings sold for refining (<a href='https://www.estv.admin.ch/dam/de/sd-web/HuVIXVE869tR/stp-themen-mwstv-mit-aenderungen-ab-2025-de.pdf' rel='noopener' target='_blank'>ESTV, VAT Ordinance as at 1 January 2025</a>, Article 44). The standard rate has been 8.1% since 1 January 2024 (<a href='https://www.estv.admin.ch/de/mwst-steuersaetze-schweiz' rel='noopener' target='_blank'>ESTV, VAT rates</a>). Confirm current rules with the Federal Tax Administration (ESTV).",
      "<strong>Swiss gold watch cases must carry the official hallmark; jewellery need not.</strong> According to the Federal Office for Customs and Border Security (BAZG), every gold, silver, platinum or palladium watch case sold in Switzerland, made there or imported, is checked and stamped with the official hallmark, the head of a St Bernard dog. For jewellery and every other precious metal article, official control is optional (<a href='https://bazg.admin.ch/bazg/en/home/topics/precious-metal-control/official-controlling-and-hallmarking.html' rel='noopener' target='_blank'>BAZG, official controlling and hallmarking</a>). Every precious metal article sold in Switzerland must still carry a responsibility mark registered with the Central Office for Precious Metals Control, which identifies who answers for the piece (<a href='https://www.bazg.admin.ch/en/responsibility-mark-precious-metal-control' rel='noopener' target='_blank'>BAZG, responsibility mark</a>). Read the fineness number next to it to know the karat; <a href='/guides/gold-hallmarks-explained/'>gold stamps and hallmarks</a> explains each number.",
      "The board above shows the gold value only: the world price converted to francs, before VAT, the dealer's premium and making charges. When you sell, a buyer pays below it to cover testing, refining and margin, so compare each offer as a share of the gold value of the same karat and weight; <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>how to get the best price selling gold jewellery</a> shows the steps."],
     [("Is investment gold VAT free in Switzerland?", "Yes. Under Article 44 of the Swiss VAT Ordinance, sales of state-minted gold coins, of investment bars and granules of at least 995 fineness that carry the stamp of a recognised assayer-melter, and of gold sold for refining are exempt from VAT. Confirm current rules with the Federal Tax Administration (ESTV)."),
      ("What is the VAT on gold jewellery in Switzerland?", "Gold jewellery and watches are not in the exempt list, so they carry the standard VAT rate, 8.1% since 1 January 2024 according to the ESTV. A shop's price normally includes it."),
      ("What is the St Bernard hallmark on Swiss gold?", "It is the official Swiss hallmark, a St Bernard dog's head, used for all precious metals and all fineness standards. It is compulsory on precious metal watch cases sold in Switzerland and optional on jewellery, according to the BAZG.")]),
    ("zar", "ZAR", "South African rand", "Gold Price Today South Africa: 24K, 18ct, 9ct Per Gram (ZAR)", "Gold price in South Africa today: per gram (24K, 18ct, 9ct) and ounce in rand",
     "Gold per gram, ounce and kilo in rand, from 24K to 9K, with history.",
     ["<strong>The gold price in South Africa is the world spot price converted to rand: there is no separate national retail rate.</strong> Because the rand moves against the US dollar, the rand price of gold can change even when the dollar price is flat. The LBMA Gold Price, the twice-daily benchmark, is also published in rand.",
      "The Krugerrand, first issued in 1967, is a 22K bullion coin that contains exactly one troy ounce of fine gold and weighs about 33.93 g. It trades on its gold content plus a dealer premium; check it against the 22K row or the ounce price on this page, and see <a href='/guides/how-to-spot-fake-gold-coins/'>how to spot fake gold coins</a> before buying one second-hand. Where to buy Krugerrands, and how the Reserve Bank buys them back, is in our guide on <a href='/guides/how-to-buy-gold-in-south-africa/'>how to buy gold in South Africa</a>.",
      "<strong>VAT.</strong> The standard VAT rate is 15%. Section 11(1)(f) of the VAT Act zero-rates gold only when it is supplied in prescribed forms, such as bars, ingots and blank coins, to the South African Reserve Bank, the South African Mint or a registered bank, and only if it has not been made into anything else. In June 2026 the Constitutional Court confirmed, in Lueven Metals v SARS, that recycled gold such as scrap jewellery does not qualify (<a href='https://www.sars.gov.za/media-release/sars-commissioner-welcomes-constitutional-court-judgement-on-zero-rating-of-gold/' rel='noopener' target='_blank'>SARS, 23 June 2026</a>). The 2026 Budget Review proposed repealing this zero rating (<a href='https://www.mondaq.com/southafrica/tax-authorities/1758230/vat-on-bullion-gold-zero-rating-to-be-repealed' rel='noopener' target='_blank'>ENS via Mondaq, March 2026</a>). Tax rules change, so confirm with SARS or a registered tax practitioner."],
     [("How much gold is in a Krugerrand?", "One troy ounce (31.1035 g) of fine gold, in a 22K alloy coin weighing about 33.93 g. Its gold value is the ounce price on this page.")]),
    ("try", "TRY", "Turkish lira", "Turkish Gold Prices Today: Gram Altın, Çeyrek, 22 Ayar (TRY)", "Gold rate today in Turkey (Türkiye): gram altın and çeyrek in lira",
     "Gram gold (gram altın), 22 ayar and çeyrek prices in Turkish lira, with history.",
     ["In Türkiye gold is priced per gram in lira. People buy it as gram altın, small 24 ayar bars sold by weight, as 22 ayar Cumhuriyet coins such as the çeyrek, and as 22 ayar bracelets (bilezik) and other jewellery priced at the day's 22 ayar gram rate plus a workmanship charge (işçilik). 14 ayar is common for everyday jewellery.",
      "There is no single official retail rate. The gram price follows the world price per troy ounce in US dollars and the dollar to lira rate: ounce price × USD/TRY ÷ 31.1035 gives the lira price of one gram of pure gold, as price sites such as <a href='https://altin.doviz.com/kapalicarsi/gram-altin/bilgi' rel='noopener' target='_blank'>Döviz.com</a> explain. The wholesale reference is the Precious Metals Market of <a href='https://borsaistanbul.com/piyasalar/kiymetli-madenler-ve-kiymetli-taslar-piyasasi' rel='noopener' target='_blank'>Borsa Istanbul</a>, where authorised members trade gold, silver, platinum and palladium on weekdays. Jewellers in the Kapalıçarşı (Grand Bazaar) and elsewhere then post their own buying and selling prices for gram altın, each coin and 22 ayar gold, and these move through the day.",
      "Because the lira price is the dollar price multiplied by the exchange rate, gold in lira can rise on a day when the dollar price is flat or falling, if the lira weakens.",
      "Cumhuriyet coins are struck by Darphane, the state mint under the Ministry of Treasury and Finance. According to Darphane's question and answer guide (<a href='https://ms.hmb.gov.tr/uploads/sites/7/2026/08/Sorularla_Cumhuriyet_Altini-c412193a82fc0317.pdf' rel='noopener' target='_blank'>Sorularla Cumhuriyet Altını, July 2026</a>), all Cumhuriyet and Reşad coins are 22 ayar, and each comes in two versions: the heavier sikke and the thinner ziynet. Darphane does not sell coins to the public; it strikes them for those who deliver 995 fineness standard bars, so buyers get them from jewellers.",
      "VAT works differently for bars and for jewellery. Article 17/4-g of the VAT Law (Law No. 3065) exempts deliveries of bar gold (külçe altın), under conditions linked to the exchange. For gold jewellery and coins, Article 23(e) sets the VAT base as the sale price minus the value of the bar gold they contain, so VAT falls on the workmanship and margin rather than on the gold (<a href='https://www.lexpera.com.tr/mevzuat/kanunlar/katma-deger-vergisi-kanunu-3065' rel='noopener' target='_blank'>Law No. 3065</a>; <a href='https://www.alomaliye.com/2025/07/02/kuyumculuk-sektorunde-kdv-uygulamasi/' rel='noopener' target='_blank'>Alomaliye, 2 July 2025</a>, which gives 20% as the rate on that amount). Rates and conditions change, so confirm the current rule with the Revenue Administration (GİB) or a tax adviser. Bank gold accounts carry a separate tax, BSMV; see <a href='/guides/how-to-buy-gold-in-turkey/'>how to buy gold in Turkey</a>.",
      "<strong>Travelling with gold?</strong> Under Decree No. 32, travellers may bring personal jewellery worth up to USD 15,000 into Türkiye and take it out again; above that, it leaves only if it was declared on arrival or bought in Türkiye. New gold bought abroad counts towards the EUR 430 customs allowance. <a href='/guides/bringing-gold-to-turkey/'>Bringing gold to Turkey</a> has the rules and a worked example."],
     [("What is gram altın?", "A small bar of 24 ayar gold sold by weight, most often 1 gram. Its price is the world price per ounce converted to lira and divided by 31.1035, plus the seller's margin."),
      ("How much does a çeyrek altın weigh?", "According to Darphane, a çeyrek ziynet weighs 1.754 g and a çeyrek sikke weighs 1.804 g. Both are 22 ayar, so a çeyrek ziynet holds about 1.608 g of pure gold."),
      ("How much gold is in a Turkish gold lira?", "The one lira coin, called birlik, tam or Ata lira, is 22 ayar. According to Darphane the sikke version weighs 7.216 g and the ziynet version 7.016 g, so they hold about 6.615 g and 6.431 g of pure gold. Multiply that by the day's 24 ayar gram rate for its gold value before the jeweller's premium."),
      ("Why is the çeyrek price not exactly its gold value?", "Jewellers add a premium for minting and handling, and they quote a lower price when they buy a coin back. Compare the quote with the coin's pure gold content multiplied by the day's 24 ayar gram rate to see the premium."),
      ("Is there VAT on gold in Türkiye?", "Deliveries of bar gold are exempt under Article 17/4-g of the VAT Law. For jewellery and coins, VAT is charged on the price minus the bar gold value, so mainly on workmanship and margin. Confirm the current rate with GİB or a tax adviser."),
      ("Who sets the gold price in the Grand Bazaar?", "No single body. Each jeweller sets its own buying and selling prices from the world price and the dollar to lira rate, with Borsa Istanbul's Precious Metals Market as the wholesale reference.")]),
    ("egp", "EGP", "Egyptian pounds", "Gold Price in Egypt Today: 21K, 24K, 18K Per Gram (EGP)", "Gold price today in Egypt: 21, 24 and 18 karat per gram in pounds",
     "Gold price per gram in Egyptian pounds for 24K, 21K and 18K, with history.",
     ["<strong>Gold in Egypt is priced per gram for each karat, and 21 karat is the price most people ask for.</strong> Local prices move with the world gold price and with the pound to dollar exchange rate (<a href='https://egyptianstreets.com/2026/05/04/egypts-gold-boom-makes-fakes-harder-to-spot/' rel='noopener' target='_blank'>Egyptian Streets, 4 May 2026</a>). Jewellers add a workmanship charge (masna'eya) per gram on top of the gold price, and offer less than the gold price when they buy back.",
      "<strong>Karats and the official stamp.</strong> 21 karat (87.5% gold) is the most traded karat in Egypt, followed by 18 karat (75%) and 24 karat, which is nearly pure gold. Gold must be officially tested and stamped before it is sold. The stamp is applied by the Stamping and Weights Authority, which works under the Ministry of Supply and Internal Trade; in August 2026 the ministry said it would upgrade its stamping systems so that products carry the official stamp and meet the standards (<a href='https://www.dailynewsegypt.com/2026/08/10/egypts-supply-ministry-to-upgrade-gold-stamping-systems-with-modern-technology-to-tighten-market-regulation/' rel='noopener' target='_blank'>Daily News Egypt, 10 August 2026</a>). Ask for the stamp and the karat on your receipt.",
      "<strong>VAT on gold jewellery.</strong> Under Article 10 of VAT Law No. 67 of 2016, VAT on the sale of gold, silver and platinum jewellery is assessed on the value of manufacturing, not on the gold. The Executive Regulations (Article 11) define that value as the difference between the announced price per gram and the value on the invoice, which in practice is the workmanship charge. For imported jewellery the base is the manufacturing value set by the Customs Authority plus duties. The general VAT rate is 14% (<a href='https://eta.gov.eg/sites/default/files/2024-02/Law-english-no.67-2016.pdf.pdf' rel='noopener' target='_blank'>Egyptian Tax Authority, VAT Law</a>; <a href='https://eta.gov.eg/sites/default/files/2024-02/VAT-Executive-Regulations-English.pdf' rel='noopener' target='_blank'>Executive Regulations</a>). Confirm the current rate with the Egyptian Tax Authority.",
      "<strong>The Egyptian gold pound</strong> (geneih dahab) is a coin of 8 grams of 21 karat gold, so its price follows the 21 karat gram price times eight, plus a coin premium.",
      "<strong>Gold brought from abroad.</strong> A temporary zero-customs initiative let Egyptians abroad bring in gold without customs duty from May 2023; the Cabinet extended it to May 2024 (<a href='https://www.businesstodayegypt.com/amp/1/3460/Egypt-extends-zero-custom-gold-import-initiative-for-6-months' rel='noopener' target='_blank'>Business Today Egypt, 9 November 2023</a>). After it ended, the Customs Authority said it again charges duty and VAT on imported gold jewellery, while a passenger's personal gold ornaments stay exempt (<a href='https://www.egyptindependent.com/?p=2773848' rel='noopener' target='_blank'>Egypt Independent</a>). Check the current rule with the Egyptian Customs Authority before you travel."],
     [("What is the 21 karat gold price in Egypt per gram?", "It is the 24K price per gram multiplied by 0.875. The board above shows the live 21K price per gram in Egyptian pounds, before workmanship and VAT. Shop prices add masna'eya per gram."),
      ("Is there VAT on gold in Egypt?", "For gold jewellery, VAT is charged on the manufacturing value only, which the VAT Executive Regulations define as the difference between the announced gram price and the invoice value. The general VAT rate is 14%. Confirm the current rate with the Egyptian Tax Authority."),
      ("Who stamps gold in Egypt?", "The Stamping and Weights Authority, under the Ministry of Supply and Internal Trade. Gold must be tested and stamped before it is sold."),
      ("How much does an Egyptian gold pound weigh?", "8 grams of 21 karat gold, which holds 7 grams of pure gold."),
      ("What is the most common karat in Egypt?", "21 karat, which is 87.5% gold, followed by 18 karat and 24 karat."),
      ("Is there a tax when you sell gold back to a shop in Egypt?", "No. In August 2025 the Gold Division of the Federation of Egyptian Chambers of Commerce said there is no resale tax on gold. The shop pays its buying price for the karat, which is below its selling price, and the masna'eya you paid is not returned."),
      ("How much is the masna'eya per gram in Egypt?", "Each shop sets its own. Ahram Online reported averages of around LE350 per gram for 21 karat and LE450 for 18 karat in June 2026. VAT at 14% is charged on the masna'eya, not on the gold.")]),
    ("ngn", "NGN", "Nigerian naira", "Gold Price in Nigeria Today: Per Gram in Naira, 24K to 18K", "Gold price in Nigeria today: 24K, 22K, 21K and 18K per gram in naira",
     "Gold per gram, ounce and kilo in naira, from 24K to 9K, with history.",
     ["<strong>The gold price in Nigeria is the world spot price converted to naira: no Nigerian body publishes a daily retail gold rate.</strong> Dealers and jewellers quote per gram for each karat and add their margin and any workmanship charge, so two shops can quote different prices on the same day. The naira exchange rate moves the local price as much as the world price does, so check the date and time of any naira quote.",
      "<strong>The Central Bank buys Nigerian gold in naira.</strong> Under the National Gold Purchase Programme, gold from local miners is aggregated by the Solid Minerals Development Fund and refined to London Bullion Market Association (LBMA) Good Delivery standard. The Central Bank of Nigeria is the sole buyer, pays in naira at prices linked to LBMA benchmarks and adds the gold to its foreign reserves; in March 2026 it said its gold holdings had reached $3.5 billion (<a href='https://www.channelstv.com/2026/03/05/cbn-boosts-foreign-reserves-with-nigerian-gold-holdings-hit-3-5bn/' rel='noopener' target='_blank'>Channels TV, 5 March 2026</a>). The programme grew out of PAGMI, which set up licensed buying centres for artisanal and small-scale miners, starting in Kebbi and Osun states (<a href='https://fmino.gov.ng/significant-milestone-reached-as-the-first-artisanally-mined-responsibly-sourced-aggregated-processed-and-refined-good-delivery-gold-and-silver-bars-are-set-for-presentation-to-his-excellency-the/' rel='noopener' target='_blank'>Federal Ministry of Information, July 2020</a>).",
      "<strong>VAT.</strong> The Nigeria Tax Act 2025 took effect on 1 January 2026 and replaced the old VAT Act. VAT stays at 7.5% on taxable goods and services unless an item is specifically exempt or zero-rated (<a href='https://resourcehub.bakermckenzie.com/en/resources/vatgst-rates--thresholds/emea-noneu/nigeria/topics/vat--gst' rel='noopener' target='_blank'>Baker McKenzie</a>; <a href='https://www.forvismazars.com/ng/en/services/tax/nigeria-s-tax-reform-in-focus/2025-nta-vat-key-business-changes' rel='noopener' target='_blank'>Forvis Mazars, March 2026</a>). The published summaries of the exempt and zero-rated lists do not name gold or jewellery, so ask a registered seller whether VAT is in its price and confirm with the tax authority.",
      "Gold jewellery in Nigeria is sold by the gram, with 18K and 21K common in markets. Ask for the karat to be tested and the weight in grams to be shown on your receipt. The <a href='/guides/gold-rate-in-lagos-today/'>gold rate in Lagos today</a> covers where people buy in the city, how Lagos traders test gold and what sellers mean by Dubai, Saudi and Italian gold.",
      "<strong>Travellers bringing gold into Nigeria need not declare personal jewellery, a personal effect under the Nigeria Customs Service Act, 2023, but new gold above USD 300 of passenger goods pays duty and taxes, and gold worth more than USD 10,000 should be declared.</strong> <a href='/guides/bringing-gold-to-nigeria/'>Bringing gold to Nigeria</a> sets out the allowance, the declaration rules and what the Mining Act says about taking gold out."],
     [("Who sets the gold price in Nigeria?", "No single body. Sellers price gold per gram from the world spot price converted at the naira exchange rate, then add their margin. The Central Bank buys locally mined gold in naira at prices linked to LBMA benchmarks, but it does not publish a retail rate."),
      ("Is there VAT on gold in Nigeria?", "VAT is 7.5% on taxable goods under the Nigeria Tax Act 2025, in force since 1 January 2026. Published summaries of the exempt and zero-rated lists do not mention gold or jewellery. Confirm the treatment of your purchase with the seller and the tax authority."),
      ("Does the Central Bank of Nigeria buy gold?", "Yes. Under the National Gold Purchase Programme the CBN buys gold from local miners, aggregated by the Solid Minerals Development Fund and refined to LBMA Good Delivery standard, and pays in naira. It buys for the reserves, not from the public over the counter."),
      ("How do I work out the value of 18K gold in naira?", "Multiply the weight in grams by 0.75 and by the 24K price per gram above. A buyer will offer less than this gold value to cover testing, refining and margin.")]),
    ("kes", "KES", "Kenyan shillings", "Gold price in Kenya today (KES)", "Gold price in Kenya today",
     "Gold per gram, ounce and kilo in Kenyan shillings, from 24K to 9K, with history.",
     ["<strong>Buying and selling gold as a trade in Kenya needs a mineral dealer's licence or permit.</strong> Section 159 of the Mining Act 2016 says no person may engage in mineral dealings, as principal or agent, without a mineral dealer's licence or a mineral dealer's permit. The Act defines mineral dealings to include buying, selling, bartering, pledging and refining minerals, and its First Schedule lists gold in the precious metal group (<a href='https://new.kenyalaw.org/akn/ke/act/2016/12/eng@2025-06-20/source' rel='noopener' target='_blank'>Mining Act 2016, Kenya Law</a>). Applications go to the Cabinet Secretary responsible for mining, and licences and permits expire on 31 December of the year they are issued. A permit holder may buy and sell in Kenya but may not export (sections 160, 161 and 164). Dealing without a licence or permit can bring up to two years in prison, a fine of up to KES 10 million, or both (section 202).",
      "<strong>Every licensed dealer must keep a written register of each purchase and sale.</strong> Under section 163 of the Mining Act it records the nature and weight of the minerals, the price, the date, and the name and address of the seller or buyer, and copies go to the Cabinet Secretary every three months. When you sell gold, a dealer that weighs the piece in front of you and writes the weight, karat and price on a receipt is following the same record.",
      "<strong>Kenya's VAT Act lists no exemption or zero rate for gold or jewellery sold in Kenya, so a VAT registered seller charges the general rate of 16%.</strong> Section 5(2) of the VAT Act 2013 sets the general rate at 16% and a zero rate for the supplies in the Second Schedule, which include the export of goods. Neither the First Schedule (exempt supplies) nor the Second Schedule names gold, bullion or jewellery in the revised text as at 1 July 2026 published by the Kenya Revenue Authority (<a href='https://www.kra.go.ke/images/publications/Value-Added-Tax-Act-2026.pdf' rel='noopener' target='_blank'>VAT Act, revised 1 July 2026</a>; <a href='https://www.kra.go.ke/en/individual/filing-paying/types-of-taxes/value-added-tax' rel='noopener' target='_blank'>KRA, value added tax</a>). The Finance Act 2026, most of whose measures took effect on 1 July 2026, kept the 16% rate and added no VAT change for gold or jewellery; its mining measure is a 15% tax on income repatriated by non-resident mining licence holders from 1 January 2027 (<a href='https://www.kra.go.ke/popular-links/finance-act-2026-what-it-means-for-you?tmpl=component' rel='noopener' target='_blank'>KRA, Finance Act 2026</a>; <a href='https://www.ey.com/en_gl/technical/tax-alerts/kenya-enacts-finance-act-2026' rel='noopener' target='_blank'>EY, Kenya enacts Finance Act 2026</a>). Confirm the treatment of your purchase with KRA or a tax adviser.",
      "<strong>Gold dealers are reporting institutions under Kenya's anti-money laundering law.</strong> In March 2025 the Financial Reporting Centre directed licensed dealers in precious metals and stones, from buyers at mines and refiners to jewellery makers, retail jewellers and scrap gold buyers, to register with it by 11 April 2025 under section 47A of the Proceeds of Crime and Anti-Money Laundering Act (<a href='https://www.kenyans.co.ke/news/110184-dealers-precious-metals-and-stones-directed-register-financial-reporting-centre' rel='noopener' target='_blank'>Kenyans.co.ke, 21 March 2025</a>).",
      "<strong>Travellers bringing gold into Kenya pay no duty on jewellery they already own and wear, but new jewellery above the passenger allowance pays 25% import duty and 16% VAT, and gold bars must be declared.</strong> <a href='/guides/bringing-gold-to-kenya/'>Bringing gold to Kenya</a> sets out the allowance, the Red Channel steps and the rules for taking gold out.",
      "The board above shows the gold value only: the world price converted to shillings, before VAT, the dealer's margin and any making charge. Because the shilling moves against the US dollar, the shilling price of gold can change on a day the dollar price does not. When you sell, a buyer pays below the gold value to cover testing, refining and margin, so compare each offer as a share of the gold value of the same karat and weight with the <a href='/tools/gold-value-calculator/'>gold value calculator</a>; <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>how to get the best price selling gold jewellery</a> shows the steps, and <a href='/guides/gold-hallmarks-explained/'>gold stamps and hallmarks</a> explains the numbers such as 750 and 585."],
     [("Is there VAT on gold in Kenya?", "Yes, when the seller is VAT registered. The VAT Act 2013 sets a general rate of 16%, and its exempt and zero-rated schedules, as revised to 1 July 2026, do not name gold, bullion or jewellery. Exports of goods are zero rated. Confirm current treatment with the Kenya Revenue Authority."),
      ("Do you need a licence to buy and sell gold in Kenya?", "A business that buys, sells, barters or refines gold needs a mineral dealer's licence or permit under section 159 of the Mining Act 2016, issued through the Cabinet Secretary for mining. Dealing without one can bring up to two years in prison, a fine of up to KES 10 million, or both."),
      ("How do I check a gold price in Kenya?", "Weigh the piece in grams, read its karat stamp, and multiply the weight by the price per gram for that karat on this page. That is the gold value. Compare each dealer's quote with it, and remember that a VAT registered seller adds 16% VAT to its selling price.")]),
    ("php", "PHP", "Philippine pesos", "Gold Rate Today Philippines: 24K, 21K, 18K Per Gram (PHP)", "Gold rate today in the Philippines, per gram in pesos",
     "Today's gold price per gram in Philippine pesos (PHP) for 24K, 22K, 21K, 18K and 14K, with the price per ounce and a history chart.",
     ["<strong>The gold price in the Philippines is the world price converted to pesos: no Philippine body publishes a daily retail gold rate for shops.</strong> Jewellers, pawnshops and gold buyers quote per gram for each karat and set their own margin, so quotes on the same day differ. The peso to dollar rate moves the local price as much as the world price does.",
      "<strong>The Bangko Sentral ng Pilipinas (BSP) is the main official buyer of locally mined gold.</strong> According to a BSP Senior Assistant Governor writing for the London Bullion Market Association, the BSP sets its daily gold rates from quotes by selected LBMA market makers, pays small-scale miners in pesos at the day's official peso to dollar rate, and refines the gold into London Good Delivery bars at its own LBMA-accredited refinery in Quezon City (<a href='https://www.lbma.org.uk/alchemist/issue-96/the-bangko-sentral-ng-pilipinas-and-gold' rel='noopener' target='_blank'>LBMA Alchemist, issue 96, 2019</a>). Sellers at a BSP buying station receive 99% of the value on the day and the rest after the final assay in Manila (<a href='https://mirror.pia.gov.ph/news/2021/07/08/zero-tax-on-selling-gold-at-bsp' rel='noopener' target='_blank'>Philippine Information Agency, 7 July 2021</a>).",
      "<strong>Tax on miners' gold sold to the BSP.</strong> Republic Act No. 11256, approved on 29 March 2019, amended Sections 32 and 151 of the National Internal Revenue Code so that gold sold, or eventually sold, to the BSP by registered small-scale miners and accredited traders is exempt from income tax and excise tax (<a href='https://legacy.senate.gov.ph/republic_acts/ra%2011256.pdf' rel='noopener' target='_blank'>RA 11256, Senate of the Philippines</a>). Before the law, sellers had 2% excise tax and 5% withholding tax deducted. The law does not cover jewellery bought in shops; ask for an official receipt that shows the karat, weight and price, and confirm any tax on your purchase with the Bureau of Internal Revenue.",
      "<strong>Pawnshops are part of the gold market.</strong> They lend against gold jewellery and some also buy gold. In 2024 the pawnshop chain Cebuana Lhuillier was accredited by the BSP as a gold buyer in mining areas; its tellers weigh the gold, test it with an assay gun and pay a per gram price close to the central bank's (<a href='https://www.planetgold.org/could-pawn-shops-be-missing-link-philippine-small-scale-gold-supply-chain' rel='noopener' target='_blank'>planetGOLD, 7 October 2024</a>). A pawn loan is a share of the appraised gold value, so know the karat and weight of each piece and compare the appraisal with the gold value at today's price.",
      "18K and 14K are common in local jewellery shops. 21K pieces bought in the Gulf, often called Saudi gold, are popular with families of overseas workers; see <a href='/guides/21k-gold-explained/'>21K gold explained</a> for its purity and marks, and <a href='/guides/what-is-916-gold/'>what 916 gold means</a> for 22K. Bringing it home? New pieces above PHP 10,000 must be declared and unmarked gold is prohibited: see <a href='/guides/bringing-gold-to-the-philippines/'>how much gold you can bring to the Philippines</a>."],
     [("Who sets the gold price in the Philippines?", "No single body sets shop prices. Sellers price gold per gram from the world price converted at the peso to dollar rate, then add their margin. The BSP sets daily rates for the gold it buys from miners, based on quotes from LBMA market makers."),
      ("Is gold sold to the BSP tax-free?", "Yes, for registered small-scale miners and accredited traders. RA 11256 (2019) exempts their gold sales to the BSP from income tax and excise tax. It does not change the tax on jewellery sold in shops."),
      ("How much is 1 gram of 18K gold in the Philippines?", "18K gold is 75% pure, so 1 gram of 18K is worth 0.75 times the 24K price per gram in pesos. The 18K row of the board above shows that figure. Shops charge more than this gold value when they sell, and pay less when they buy."),
      ("What is Saudi gold?", "A local name for 21K gold jewellery, 87.5% gold, often bought in Saudi Arabia and the Gulf. Its gold value is the weight in grams times 0.875 times the 24K price per gram."),
      ("How much will a pawnshop lend on my gold?", "A pawnshop appraises the karat and weight and lends a share of that value. Work out the gold value first: weight in grams times the purity times today's 24K price per gram, then compare each offer with it.")]),
    ("idr", "IDR", "Indonesian rupiah", "Harga emas hari ini: gold price in Indonesia per gram", "Gold price in Indonesia today (harga emas per gram)",
     "Gold per gram in Indonesian rupiah for 24K, 22K and 18K, with history.",
     ["<strong>Gold in Indonesia is priced per gram in rupiah, and the best-known reference is the daily price of Antam's Logam Mulia bars.</strong> Antam, the state mining company, publishes its own selling and buyback prices for 24K bars, and other sellers set their own. Jewellery is priced from its gold content (kadar) and a workmanship charge, and shops buy back at less than the gold value.",
      "Jewellery purity is often given as a percentage, such as 75% for 18K, and 24K bars are 99.99% gold. The board above shows the gold value per gram by karat; to value a piece marked as a percentage, multiply its weight by that percentage and by the 24K price per gram.",
      "<strong>VAT on gold jewellery.</strong> Under Finance Minister Regulation PMK 48/2023, in force from 1 May 2023, gold jewellery carries VAT at a set effective rate rather than the full rate: 1.1% when a trader (pedagang) sells to a final consumer, or 1.65% if the trader holds no tax invoice for the piece, and 1.65% when a manufacturer (pabrikan) sells to a final consumer (<a href='https://pajak.go.id/sites/default/files/2023-05/V5%20SP-16%20PMK%20Emas%20Perhiasan.pdf' rel='noopener' target='_blank'>Directorate General of Taxes press release SP-16/2023, 1 May 2023</a>). Confirm the current rate with the Directorate General of Taxes (DJP).",
      "<strong>Income tax (PPh 22) does not apply to consumers.</strong> PMK 51/2025 and PMK 52/2025, the second amendment to PMK 48/2023, took effect on 1 August 2025 (<a href='https://jdih.kemenkeu.go.id/dok/pmk-52-tahun-2025/overview' rel='noopener' target='_blank'>Ministry of Finance JDIH</a>). Sellers of jewellery and gold bars do not collect PPh 22 when they sell to final consumers; the 0.25% collection applies to business buyers. When a final consumer sells gold bars to a bullion bank (LJK Bank Emas), nothing is collected up to Rp10 million, and 0.25% is collected above that (<a href='https://news.ddtc.co.id/berita/nasional/1812657/djp-jamin-masyarakat-yang-beli-emas-tidak-dipungut-pph-pasal-22' rel='noopener' target='_blank'>DDTCNews, 4 August 2025</a>; <a href='https://pegadaian.co.id/artikel/berita/pajak-emas-tidak-dikenakan-pada-konsumen-akhir' rel='noopener' target='_blank'>Pegadaian</a>).",
      "<strong>Travellers: gold bought abroad shares each passenger's USD 500 duty-free allowance, and gold bars taken out of Indonesia have paid export duty of 7.5% to 15% since 23 December 2025.</strong> <a href='/guides/bringing-gold-to-indonesia/'>Bringing gold to Indonesia</a> sets out the import duty and VAT above the allowance, the return notice for your own jewellery and the export duty table. To buy at home, <a href='/guides/how-to-buy-gold-in-indonesia/'>how to buy gold in Indonesia</a> covers VAT on certified bars, the two OJK licensed bullion banks (Pegadaian and BSI) and the Rp500 million dealer report to PPATK."],
     [("What is Logam Mulia?", "Gold bars produced by Antam, Indonesia's state mining company. Antam publishes daily selling and buyback prices for them."),
      ("Is there VAT on gold jewellery in Indonesia?", "Yes, at a set effective rate under PMK 48/2023: 1.1% when a trader sells to a final consumer (1.65% without a tax invoice for the piece) and 1.65% when a manufacturer sells to a final consumer. Confirm the current rate with the DJP."),
      ("Do I pay 0.25% tax when I buy gold in Indonesia?", "Not as a final consumer. Since 1 August 2025, under PMK 52/2025, PPh 22 is not collected on sales of jewellery or gold bars to final consumers. The 0.25% applies to business buyers."),
      ("Is there tax when I sell gold bars to a bullion bank?", "For a final consumer, none up to Rp10 million per sale. Above Rp10 million the bullion bank collects PPh 22 of 0.25% of the price, under PMK 51/2025."),
      ("How do I value 18K (75%) gold in rupiah?", "Multiply the weight in grams by 0.75 and by the 24K price per gram above. A shop buying it back will offer less than this to cover testing and margin.")]),
    ("thb", "THB", "Thai baht", "Gold Price in Thailand Today: 96.5% Gold per Baht and Gram", "Gold price in Thailand today, per baht weight and gram",
     "Gold price in Thailand today per baht weight (15.244 g for a bar) and per gram for 96.5% gold in Thai baht, with a price history chart.",
     ["<strong>Thai gold is 96.5% pure and priced per baht weight, not per gram.</strong> According to the LBMA's <a href='https://www.lbma.org.uk/publications/spotlight-on-thailand/chapter-3-retail-investment' rel='noopener' target='_blank'>Spotlight on Thailand</a>, \"Thai gold typically adheres to a 96.5% purity standard for both jewellery and small investment bars\", while kilobars are usually 99.99%. Popular bars weigh 1, 2 and 5 baht. The LBMA gives one baht weight of bars and coins as 15.24 g (15.244 g unrounded), and one baht divides into 4 salung.",
      "Shops in Thailand quote the price announced by the Gold Traders Association, not a price per gram. Each announcement gives four figures per baht weight: what shops pay and charge for a 96.5% bar, and what they pay and charge for a 96.5% ornament. Newspapers such as <a href='https://en.thairath.co.th/money/investment/gold/2954785' rel='noopener' target='_blank'>Thairath</a> report each announcement with its time, and the association can announce several times in one day when the world price moves.",
      "The board above shows the world price converted to baht. It is the gold value only and leaves out the local premium and the shop spread, so it differs from the association's figures. Use it to check how far a quote sits from the gold content of the piece. For other units, see <a href='/guides/gold-weight-units-around-the-world/'>gold weight units around the world</a> or the <a href='/tools/gold-unit-converter/'>gold unit converter</a>."],
     [("How much does one baht of gold weigh?", "15.244 g for a gold bar, which the LBMA rounds to 15.24 g. At 96.5% gold, a 1 baht bar holds about 14.71 g of pure gold. For an ornament, use its own weight in grams with the per gram value on this page."),
      ("What purity is Thai gold?", "96.5%, which sits between 22K (91.67%) and 24K (99.9%) and is often called 23K in Thailand. Kilobars for larger investors are usually 99.99%."),
      ("Is there VAT on gold in Thailand?", "Gold bars of at least 96.5% purity that are not made into jewellery are exempt from VAT for registered traders, according to the Revenue Department. On plain gold jewellery made in Thailand, 7% VAT is charged only on the making charge and the price spread, not on the gold, according to the LBMA. Imported gold jewellery pays 7% VAT on its full value. Confirm the current rules with the Revenue Department."),
      ("Why is the ornament selling price higher than the bar price?", "The association's ornament selling price covers the shop's cost of turning gold into jewellery, and a making charge is added on top. When you sell an ornament back, the buying price is lower than for a bar of the same baht weight, because an ornament has to be melted and refined.")]),
    ("sek", "SEK", "Swedish kronor", "Gold Price Today in Sweden: 24K, 18K (750) per Gram in SEK", "Gold price today in Sweden: 24K, 18K (750) and 14K (585) per gram in kronor",
     "Gold per gram, ounce and kilo in Swedish kronor, from 24K to 9K, with history.",
     ["<strong>Swedish law sets 375 thousandths (9K) as the lowest gold content an article can be sold as gold</strong>, and a gold article offered for sale must carry a fineness stamp and a name stamp approved and registered by Swedac, unless an accredited body has control stamped it (<a href='https://lagen.nu/1999:779' rel='noopener' target='_blank'>Lag (1999:779) om handel med ädelmetallarbeten</a>, sections 1, 5, 6 and 8). The fineness stamp gives the gold content in thousandths, so 750 is 18K and 585 is 14K. Control stamping is voluntary, and pieces under one gram need no name stamp (<a href='https://lagen.nu/1999:780' rel='noopener' target='_blank'>Förordning (1999:780)</a>, section 2). See <a href='/guides/gold-hallmarks-explained/'>gold stamps and hallmarks</a> for every fineness number.",
      "<strong>As an EU member, Sweden exempts investment gold from VAT</strong>: bars of at least 995 thousandths in weights accepted by the bullion markets, and gold coins of at least 900 thousandths that meet the coin test (<a href='https://www.legislation.gov.uk/eudr/2006/112/article/344' rel='noopener' target='_blank'>Article 344, Directive 2006/112/EC</a>). Gold jewellery is an ordinary sale at 25% VAT. Between businesses, gold material of at least 325 thousandths falls under the reverse charge, where the buyer reports and pays the VAT (<a href='https://www.skatteverket.se/foretag/moms/sarskildamomsregler/omvandbetalningsskyldighet.4.47eb30f51122b1aaad28000258292.html' rel='noopener' target='_blank'>Skatteverket</a>). Confirm current rules with Skatteverket.",
      "The board above shows the gold value only: the world price converted to kronor, before VAT, the dealer's premium and making charges. When you sell, a buyer pays below it to cover testing, refining and margin, so compare each offer as a share of the gold value of the same karat and weight; <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>how to get the best price selling gold jewellery</a> shows the steps."],
     [("Is there VAT on gold in Sweden?", "Investment gold (bars of at least 995 thousandths and qualifying coins) is exempt under the EU scheme. Gold jewellery carries 25% VAT. Confirm current rules with Skatteverket."),
      ("What is the lowest gold content allowed in Sweden?", "375 thousandths (9K). Under the precious metals act, an article with less gold may still say it contains gold, but it must be clear that it is below the level of a precious metal article."),
      ("What does 750 mean on Swedish gold?", "It is the fineness stamp: 750 thousandths gold, which is 18K. 585 means 14K and 375 means 9K. Swedish law also requires a name stamp registered with Swedac, unless the piece is control stamped.")]),
    ("nok", "NOK", "Norwegian kroner", "Gold Price Today in Norway: 14K (585), 18K per Gram in NOK", "Gold price today in Norway: 24K, 18K (750) and 14K (585) per gram in kroner",
     "Gold per gram, ounce and kilo in Norwegian kroner, from 24K to 9K, with history.",
     ["<strong>Norwegian gold jewellery is usually stamped 585 (14K) or 750 (18K), and 375 (9K) has become more common</strong>, according to <a href='https://snl.no/gullstempel_og_s%C3%B8lvstempel' rel='noopener' target='_blank'>Store norske leksikon</a>. The number is the gold content in parts per thousand, so <a href='/guides/what-is-585-gold/'>585 gold</a> is 58.5% gold. Under the precious metals act (edelmetalloven), in force since 1 January 2011, goods sold as precious metal must carry a fineness stamp, and as far as practically possible a responsibility mark that names the maker or importer, registered with Patentstyret. Justervesenet checks that fineness marks are correct (<a href='https://snl.no/edelmetalloven' rel='noopener' target='_blank'>Store norske leksikon: edelmetalloven</a>). See <a href='/guides/gold-hallmarks-explained/'>gold stamps and hallmarks</a> for every fineness number.",
      "<strong>Norway is not in the EU and has no VAT exemption for investment gold.</strong> According to <a href='https://www.skatteetaten.no/nn/tabellar-og-satsar/mva-satser-kjop-og-salg-av-gull-tilnaringdrivende-eller-offentlige-virksomheter/' rel='noopener' target='_blank'>Skatteetaten</a>, when gold priced by weight and fineness (down to 325 parts per thousand) is sold to a business or public body, the buyer calculates and pays the VAT instead of the seller (reverse charge). Gold jewellery and other gold objects are ordinary sales at 25% VAT. Ask whether a quote includes VAT before you compare it with the gold value on this page, and confirm current rules with Skatteetaten.",
      "The board above shows the gold value only: the world price converted to kroner, before VAT, the dealer's premium and making charges. When you sell, a buyer pays below it to cover testing, refining and margin, so compare each offer as a share of the gold value of the same karat and weight; <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>how to get the best price selling gold jewellery</a> shows the steps."],
     [("What karat is common in Norway?", "14K (585) and 18K (750) are the usual jewellery stamps, and 9K (375) has become more common. Each number is the gold content in parts per thousand."),
      ("Is investment gold VAT free in Norway?", "No. Unlike EU countries, Norway has no VAT exemption for investment gold. Gold sold by weight and fineness to a business or public body falls under the reverse charge, where the buyer pays the VAT, and gold jewellery is an ordinary sale at 25% VAT, according to Skatteetaten. Confirm current rules with Skatteetaten."),
      ("Must gold be stamped in Norway?", "Yes. Under the precious metals act (edelmetalloven) of 2010, in force since 2011, goods sold as gold must carry a fineness stamp such as 585 or 750, and where practically possible a responsibility mark registered with Patentstyret. Goods lawfully marked and sold in another EEA country are accepted.")]),
    ("dkk", "DKK", "Danish kroner", "Gold price in Denmark today (DKK)", "Gold price in Denmark today",
     "Gold per gram, ounce and kilo in Danish kroner, from 24K to 9K, with history.",
     ["<strong>The gold price in Denmark is the world price converted to kroner, and because the krone is fixed to the euro, it moves almost exactly with the euro price of gold.</strong> Danmarks Nationalbank keeps the krone in ERM II at a central rate of 746.038 kroner per 100 euro, within a band of plus or minus 2.25%, and the central rate has not changed since January 1987 (<a href='https://www.nationalbanken.dk/en/frequently-asked-questions/questions-regarding-fixed-exchange-rate-policy' rel='noopener' target='_blank'>Danmarks Nationalbank</a>). There is no separate Danish retail rate: dealers start from this value and add their premium. Compare with the <a href='/gold-price/eur/'>gold price in euros</a>.",
      "<strong>Gold sold as gold in Denmark must be at least 333 parts per thousand (8K)</strong> and, with some exceptions, carry a fineness stamp in parts per thousand and the maker's registered name stamp, under the act on precious metals and conflict minerals (lov nr. 798 af 9. juni 2020, sections 3 to 6, in force since 1 July 2020). Items under 1 g of gold need no stamp. Name stamps are registered with Sikkerhedsstyrelsen, the Danish Safety Technology Authority, which also checks traders and goods (<a href='https://www.lovguiden.dk/loven/lov-om-%C3%A6dle-metaller-og-konfliktmineraler/kapitel-2' rel='noopener' target='_blank'>the act, chapter 2</a>; <a href='https://www.retsinformation.dk/eli/lta/2020/934/pdf' rel='noopener' target='_blank'>executive order no. 934 of 23 June 2020</a>). 585 (14K) and 750 (18K) are common stamps; <a href='/guides/gold-hallmarks-explained/'>gold stamps and hallmarks</a> explains each number.",
      "<strong>Investment gold is exempt from Danish VAT; jewellery is not.</strong> Under the VAT act (momsloven), investment gold means bars and plates of at least 995 parts per thousand, other than those of 1 g or less, and gold coins of at least 900 parts per thousand, minted after 1800, that are or were legal tender in their country of origin and normally sell for no more than 80% above the value of their gold; coins on the EU list for the year qualify. A business that sells investment gold may opt to charge VAT on it, and then the VAT registered business that buys it pays the VAT under the reverse charge (<a href='https://info.skat.dk/data.aspx?oid=2062884' rel='noopener' target='_blank'>Skattestyrelsen, legal guidance D.A.13.2.2.4</a>). Gold jewellery is an ordinary sale; Danish VAT is generally 25% of the price (<a href='https://skat.dk/de-de/unternehmen/umsatzsteuer/umsatzsteuer-in-daenemark' rel='noopener' target='_blank'>Skattestyrelsen</a>). Confirm current rules with Skattestyrelsen.",
      "The board above shows the gold value only: the world price converted to kroner, before VAT, the dealer's premium and making charges. When you sell, a buyer pays below it to cover testing, refining and margin, so compare each offer as a share of the gold value of the same karat and weight with the <a href='/tools/gold-value-calculator/'>gold value calculator</a>; <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>how to get the best price selling gold jewellery</a> shows the steps."],
     [("Is investment gold VAT free in Denmark?", "Yes. Bars and plates of at least 995 fineness (above 1 g) and qualifying gold coins of at least 900 fineness are exempt under the Danish VAT act, as in the rest of the EU. Gold jewellery carries VAT, generally 25%. Confirm current rules with Skattestyrelsen."),
      ("Why does the gold price in kroner follow the euro price?", "Denmark keeps the krone at a central rate of 746.038 kroner per 100 euro with a band of plus or minus 2.25%, according to Danmarks Nationalbank. So the kroner price of gold is close to the euro price times 7.46."),
      ("What is the lowest gold content allowed in Denmark?", "333 parts per thousand (8K). Under the 2020 precious metals act, goods sold as gold need at least that much gold in every precious metal part, unless they may lawfully be sold as precious metal in another EU or EEA country or a Hallmarking Convention country.")]),
    ("mxn", "MXN", "Mexican pesos", "Gold Price Today in Mexico: Centenario and Per Gram in MXN", "Gold price today in Mexico: per gram and the Centenario in pesos",
     "Gold per gram, ounce and kilo in Mexican pesos, from 24K to 10K, with history.",
     ["The Centenario is Mexico's best-known gold coin and contains 37.5 g of fine gold.",
      "10K, 14K and 18K are common in jewellery.",
      "Compare offers as a share of melt value and ask for a written receipt."],
     [("How much gold is in a Centenario?", "37.5 grams of fine gold, about 1.2057 troy ounces.")]),
    ("brl", "BRL", "Brazilian reais", "Gold Rate Today in Brazil: Price Per Gram in Reais (BRL)", "Gold price today in Brazil: 24K and 18K (ouro 750) per gram in reais",
     "Gold per gram, ounce and kilo in Brazilian reais, from 24K to 9K, with history.",
     ["<strong>In Brazil, gold bought as an investment through the financial system is a financial asset (ouro ativo financeiro)</strong>: Lei 7.766/1989 treats gold of any purity as a financial asset when it is traded for the financial market through institutions of the Sistema Financeiro Nacional, in the form the Banco Central do Brasil authorises. Such gold pays only IOF, which the law sets at 1%, charged once, on the first acquisition by an authorised institution (<a href='https://www.planalto.gov.br/ccivil_03/leis/l7766.htm' rel='noopener' target='_blank'>Lei 7.766/1989</a>, articles 1, 4, 8 and 10). Confirm the current rate with the Receita Federal. <a href='/guides/how-to-buy-gold-in-brazil/'>How to buy gold in Brazil</a> sets out the steps: an authorised institution, the IOF line and the NF-e Ouro invoice for investment gold, and what to ask for on a jewellery receipt.",
      "<strong>B3 no longer trades physical gold.</strong> The last trading day of ouro ativo financeiro on B3 was 28 March 2024; remaining 250 g bars were sold at a special auction on 8 April 2024 (<a href='https://www.b3.com.br/data/files/C4/10/0D/7A/3191E810D3F44BD8DC0D8AA8/OC%20030-2024-PRE%20Descontinuacao%20dos%20Contratos%20de%20Ouro%20Ativo%20Financeiro%20na%20B3%20%E2%80%93%20Prorrogacao%20do%20Periodo%20de%20Negociacao%20(PT).pdf' rel='noopener' target='_blank'>B3 Ofício Circular 030/2024-PRE</a>). B3 now lists a cash-settled gold future (ticker GLD) of one ounce of 995 gold, quoted in US dollars per ounce and settled against the LBMA Gold Price PM (<a href='https://www.b3.com.br/pt_br/produtos-e-servicos/negociacao/commodities/ficha-do-produto-8AA8D0CC982C97FE01982D320A3A5A93.htm' rel='noopener' target='_blank'>B3 product sheet</a>). A future gives price exposure, not gold you can collect.",
      "Ouro 18k is 750 thousandths gold (75%), so a gram of it holds 0.75 g of pure gold. The board above shows the gold value only: the world price converted to reais, before the dealer's margin and making charges. When you sell, a buyer pays below it to cover testing, refining and margin, so compare each offer per gram with the 18K row; <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>how to get the best price selling gold jewellery</a> shows the steps."],
     [("What is ouro 18k?", "18 karat gold: 750 thousandths, or 75% pure gold. Its gold value per gram is 75% of the 24K price per gram."),
      ("Can I still buy gold on B3?", "Not physical gold. B3 ended trading of ouro ativo financeiro on 28 March 2024. It lists a cash-settled gold future (GLD) quoted in US dollars per ounce, which pays the price difference in money and delivers no gold."),
      ("Is there tax on investment gold in Brazil?", "Gold traded as a financial asset under Lei 7.766/1989 pays IOF, which the law sets at 1%, once, on the first acquisition by an authorised institution. Confirm the current rate and any tax on gains with the Receita Federal.")]),
]


_VORI = 11.664
_GRADES = [("22", "22K"), ("21", "21K"), ("18", "18K"), ("trad", "Traditional")]


def _bajus_block():
    """BAJUS national rate table for /gold-price/bdt/, read from src/static/data/local-rates.json at build time."""
    import json, datetime
    f = os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "local-rates.json")
    try:
        bd = json.load(open(f, encoding="utf-8"))["BD"]
        d = datetime.date.fromisoformat(bd["announced"])
    except Exception:
        return ""
    when = f"{d.day} {d.strftime('%B %Y')}"
    rows = "".join(f'<tr><th scope="row">{lab}</th><td>Tk {round(bd["gold"][k] * _VORI):,}</td><td>Tk {bd["gold"][k]:,}</td></tr>' for k, lab in _GRADES if k in bd.get("gold", {}))
    g22 = bd["gold"]["22"]
    half = g22 * _VORI / 2
    mk = half * 0.06
    src = bd.get("source_url", "https://www.bajus.org/gold-price")
    return f'''<h2 id="bajus-rate">BAJUS gold rate per vori and per gram</h2>
<p>Rates in force from {when}, VAT included, before making charges. Per vori figures are the per gram rate multiplied by 11.664. Source: <a href="{src}" rel="noopener" target="_blank">Bangladesh Jewellers Association (BAJUS)</a>.</p>
<div class="tbl-wrap"><table class="tbl"><caption>BAJUS gold rates in force from {when}</caption><thead><tr><th scope="col">Grade</th><th scope="col">Per vori (bhori)</th><th scope="col">Per gram</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>This is a dated record, not a live price. BAJUS may have announced a newer rate since {when}. Every earlier change, with all four grades and a news report for each, is in our <a href="/guides/bajus-gold-price-history/">BAJUS gold price history</a>.</p>
<h2>Worked example: a half vori 22K ring</h2>
<p>A half vori (8 ana) piece weighs 5.832 g. At the 22K rate of Tk {g22:,} per gram, the gold costs 5.832 × {g22:,} = Tk {half:,.0f}, VAT included. With an example making charge of 6%, Tk {mk:,.0f}, the bill comes to Tk {half + mk:,.0f}. Making charges differ by shop and design, so ask for yours as an amount in taka. The <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a> does this sum for any weight.</p>
<h2 id="dhaka">Gold rate in Dhaka</h2>
<p>The gold rate in Dhaka is the BAJUS rate in the table above. One rate applies nationwide, so a Dhaka shop starts from the same price per vori as a shop in Chattogram or Sylhet. What differs from shop to shop is the making charge and the deduction when you sell, so ask for both as amounts in taka, and ask which BAJUS announcement the shop is using, because BAJUS can change the rate more than once in a day.</p>
<ul>
<li><strong>Baitul Mukarram.</strong> The market at the national mosque complex in central Dhaka has 120 jewellery establishments, according to <a href="https://en.prothomalo.com/business/local/i1glxekwmb" rel="noopener" target="_blank">Prothom Alo (30 January 2026)</a>.</li>
<li><strong>Tantibazar, Old Dhaka.</strong> The historic centre of gold making in the city, and home of the wholesale gold traders. It now has more than 2,500 gold shops, mostly staffed by salespeople rather than craftsmen, and the Bangladesh Jewellers Association says Dhaka's gold artisans have fallen from about 15,000 to between 4,000 and 5,000 (<a href="https://www.tbsnews.net/features/panorama/last-goldsmiths-tantibazar-1411111" rel="noopener" target="_blank">The Business Standard, 14 April 2026</a>).</li>
</ul>
<p>For the other big cities, see the <a href="/guides/gold-rate-in-chattogram-today/">gold price in Chattogram</a> and <a href="/guides/gold-rate-in-sylhet-today/">gold price in Sylhet</a> pages; for the whole process, our guide on <a href="/guides/how-to-buy-gold-in-bangladesh/">how to buy gold in Bangladesh</a>.</p>'''


# National shop rate tables (local-rates.json) for currency pages other than BDT.
_NATIONAL = {
    "inr": dict(cc="IN", sym="₹", short="IBJA", unit=("Per 10 grams", 10.0),
                grades=[("24", "24K (999)"), ("22", "22K (916)"), ("18", "18K (750)"), ("14", "14K (585)")],
                head="IBJA gold rate per gram and per 10 grams",
                basis="IBJA closing rates, excluding 3% GST and making charges. Per 10 gram figures are the per gram rate multiplied by 10. IBJA does not publish rates on Saturdays, Sundays or exchange holidays."),
    "pkr": dict(cc="PK", sym="Rs", short="Sarafa association", unit=("Per tola", 11.6638),
                grades=[("24", "24K"), ("22", "22K")],
                head="Sarafa gold rate per tola and per gram",
                basis="Rates announced by the association, before sales tax and making charges. Per gram figures come from the announced per 10 gram rates; per tola figures are the per gram rate multiplied by 11.6638, so they can differ by a few rupees from the announced tola rate."),
    "aed": dict(cc="AE", sym="AED", short="Dubai Jewellery Group", unit=("Per tola", 11.6638),
                grades=[("24", "24K"), ("22", "22K"), ("21", "21K"), ("18", "18K")],
                head="Dubai Jewellery Group gold rate per gram",
                basis="Market opening retail rates per gram, before 5% VAT and making charges. Per tola figures are the per gram rate multiplied by 11.6638."),
    # Egyptian shop prices (A04 keeps "EG" from the national press; A29, 25 Dec, task 202612250330). One figure per karat as reported.
    "egp": dict(cc="EG", sym="EGP", short="Egyptian shop", unit=("Per 8 grams", 8.0),
                grades=[("21", "21 karat (875)"), ("24", "24 karat (999)"), ("18", "18 karat (750)"), ("14", "14 karat (585)")],
                head="Egyptian shop gold price per gram",
                basis="Gold prices per gram in Egyptian shops as reported in the national press, one figure per karat. A jeweller's bill adds the workmanship charge (masna'eya) and 14% VAT on that charge, and a shop pays less when it buys gold back, so ask whether a quote includes the masna'eya. Per 8 gram figures are the per gram rate multiplied by 8, the weight of one gold pound."),
}


def _inr(n):
    """Indian digit grouping: 128950 -> 1,28,950."""
    t = str(int(round(n)))
    if len(t) <= 3:
        return t
    head, tail = t[:-3], t[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


def _money(sym, v):
    if sym == "AED":
        return f"AED {v:,.2f}".replace(".00", "")
    if sym == "₹":
        return f"₹{_inr(v)}"
    return f"{sym} {round(v):,}"


def national_rate(slug):
    """(entry, date text) for a currency page with a national rate in local-rates.json, or (None, None)."""
    import json, datetime
    cfg = _NATIONAL.get(slug)
    if not cfg:
        return None, None
    f = os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "local-rates.json")
    try:
        e = json.load(open(f, encoding="utf-8"))[cfg["cc"]]
        d = datetime.date.fromisoformat(e["announced"])
    except Exception:
        return None, None
    return e, f"{d.day} {d.strftime('%B %Y')}"


def _national_block(slug):
    cfg = _NATIONAL[slug]
    e, when = national_rate(slug)
    if not e:
        return ""
    sym, (ulab, uf) = cfg["sym"], cfg["unit"]
    g = e.get("gold", {})
    rows = "".join(f'<tr><th scope="row">{lab}</th><td>{_money(sym, g[k])}</td><td>{_money(sym, g[k] * uf)}</td></tr>' for k, lab in cfg["grades"] if k in g)
    if not rows:
        return ""
    body = e.get("body", cfg["short"])
    src = e.get("source_url", "")
    ex = ""
    if slug == "inr" and "22" in g:
        gold = g["22"] * 10
        mk = gold * 0.10
        gst = (gold + mk) * 0.03
        ex = ("<h2>Worked example: 10 grams of 22K jewellery</h2>"
              f"<p>At the IBJA 916 rate of ₹{_inr(g['22'])} per gram, 10 g of 22K gold is worth ₹{_inr(gold)}. With an example making charge of 10%, ₹{_inr(mk)}, "
              f"and 3% GST on the gold and the making charge together, ₹{_inr(gst)}, the bill comes to ₹{_inr(gold + mk + gst)}. "
              "A jeweller's own board rate may sit above IBJA's, so ask which rate the bill uses.</p>")
    calc = lag = ""
    if slug == "pkr":
        # How the sarafa rate relates to the world price (A32, 16 Dec, task 202612111600; A18 evidence)
        lag = ("<p><strong>Sarafa rate and world price.</strong> The association announces its rate on trading days; it is not a live conversion of the world price, so the two can move apart for a day. "
               "On 15 July 2026 the tola rate fell Rs5,600 while spot gold rose 1.6% "
               "(<a href='https://tribune.com.pk/story/2618279/gold-falls-despite-global-surge' rel='noopener' target='_blank'>Express Tribune</a>), and on 5 August 2026 the paper put a fall against a rising world price down to "
               "<q>the usual lag with which global movements filter into Pakistan's bullion trade</q> "
               "(<a href='https://tribune.com.pk/story/2622129/gold-falls-despite-global-gains' rel='noopener' target='_blank'>Express Tribune</a>). "
               "The live board on this page converts the world price to rupees, so it leaves out the local premium and this lag.</p>")
    if slug == "pkr" and "24" in g:
        # Karats the association does not always announce, worked from its 24K rate and labelled (A32, 14 Dec, task 202612111600)
        ks = [(k, f) for k, f in (("22", 22 / 24), ("21", 0.875), ("18", 0.75)) if k not in g]
        if ks:
            crow = "".join(f'<tr><th scope="row">{k}K</th><td>{_money(sym, g["24"] * f)}</td><td>{_money(sym, g["24"] * f * 11.6638)}</td><td>{_money(sym, g["24"] * f * 10)}</td></tr>' for k, f in ks)
            calc = (f"<h3>Other karats per tola, calculated from the {when} 24K rate</h3>"
                   f"<p>These figures are not announced rates: each is the association's 24K rate multiplied by the karat's gold share (22K 22/24, 21K 0.875, 18K 0.75). Jewellers may quote a little differently, so ask for the shop's own rate for the karat you buy.</p>"
                   f'<div class="tbl-wrap"><table class="tbl"><caption>Calculated sarafa rates by karat, {when}</caption><thead><tr><th scope="col">Karat</th><th scope="col">Per gram</th><th scope="col">Per tola</th><th scope="col">Per 10 grams</th></tr></thead><tbody>{crow}</tbody></table></div>')
    ten = ""
    if slug == "pkr" and "24" in g:
        # 10 tola figure for "10 tola gold price" searches (A32, 2 Jan 2027, task 202701011731; 7-day 5 impressions at 63.4 and 5 at 56.2)
        tl = [(lab, g[k] * 11.6638 * 10) for k, lab in cfg["grades"] if k in g]
        ten = (f'<p id="10-tola"><strong>Price of 10 tola of gold.</strong> 10 tola is 116.638 grams. At the association\'s {when} rates, 10 tola of '
               + " and ".join(f"{lab} gold is {_money(sym, v)}" for lab, v in tl)
               + ", before sales tax and making charges. A dealer's price for a 10 tola bar adds its own margin to this figure, so ask for the price of the bar itself.</p>")
    if slug == "pkr" and "22" in g:
        t = g["22"] * 11.6638
        ex = ("<h2>Worked example: one tola of 22K jewellery</h2>"
              f"<p>One tola is 11.6638 g. At the 22K rate of Rs {g['22']:,} per gram, one tola of 22K gold is worth Rs {t:,.0f} before making charges. "
              "Making charges and the 3% sales tax on locally made jewellery are added on top, so ask the shop to show each as a separate figure on the receipt.</p>")
    elif slug == "egp" and e.get("gold_pound") and "21" in g:
        gp, p8 = e["gold_pound"], g["21"] * 8
        same = "the same as" if gp == p8 else ("EGP {:,} above".format(gp - p8) if gp > p8 else "EGP {:,} below".format(p8 - gp))
        ex = (f"<p><strong>Gold pound (geneih dahab).</strong> The same report gave EGP {gp:,} for one gold pound, a coin of 8 g of 21 karat gold, "
              f"{same} 8 g at the 21 karat gram price (EGP {p8:,}). Ask a shop for its own coin price and its buy-back price on the same day. "
              "The karat table and the bill example below show how the world price, the masna'eya and VAT add up.</p>")
    elif slug == "aed" and "22" in g:
        gold = g["22"] * 10
        mk = gold * 0.10
        vat = (gold + mk) * 0.05
        ex = ("<h2>Worked example: a 10 gram 22K piece</h2>"
              f"<p>At the 22K rate of AED {g['22']:,.2f} per gram, 10 g of 22K gold is worth AED {gold:,.2f}. With an example making charge of 10%, AED {mk:,.2f}, "
              f"and 5% VAT on both, AED {vat:,.2f}, the bill comes to AED {gold + mk + vat:,.2f}. Making charges differ by shop and design, so compare them for the same piece.</p>")
    return (f'<h2 id="{"ibja-rate" if slug == "inr" else "national-rate"}">{cfg["head"]}</h2>'
            f'<p>Rates for {when}. {cfg["basis"]} Source: <a href="{src}" rel="noopener" target="_blank">{body}</a>.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>{cfg["short"]} gold rates, {when}</caption><thead><tr><th scope="col">Grade</th><th scope="col">Per gram</th><th scope="col">{ulab}</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p>This is a dated record, not a live price. A newer rate may have been announced since {when}.</p>{ten}{lag}{calc}{ex}')


_TR_COINS = [("Çeyrek (quarter)", 1.804, 1.754), ("Yarım (half)", 3.608, 3.508), ("Birlik (tam, Ata, gold lira)", 7.216, 7.016),
             ("İki buçukluk", 18.040, 17.540), ("Beşlik", 36.080, 35.080)]


def _try_block():
    """Cumhuriyet coin weights (Darphane) and the per gram method for /gold-price/try/."""
    rows = "".join(f'<tr><th scope="row">{n}</th><td>{a:.3f} g</td><td>{b:.3f} g</td><td>{b * 22 / 24:.3f} g</td></tr>' for n, a, b in _TR_COINS)
    ex = 6000
    c = 1.754 * 22 / 24
    return (f'<h2 id="try-coin-table">Cumhuriyet coin weights and gold content</h2>'
            f'<p>Weights from Darphane; all coins are 22 ayar (22/24 pure). Multiply the pure gold column by the day\'s 24 ayar gram rate to get a coin\'s gold value before the jeweller\'s premium.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Cumhuriyet gold coin weights (Darphane, July 2026)</caption><thead><tr><th scope="col">Coin</th><th scope="col">Sikke</th><th scope="col">Ziynet</th><th scope="col">Pure gold in ziynet</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2>Worked example: what a çeyrek\'s gold is worth</h2>'
            f'<p>Example figure only: if pure gold is {ex:,} lira per gram, a çeyrek ziynet\'s {c:.3f} g of pure gold is worth {c:.3f} × {ex:,} = {c * ex:,.0f} lira. A shop asking more is charging a premium; a shop offering less when it buys back is taking a spread. The same method works for a 22 ayar bilezik: weight × 22 ÷ 24 × the pure gold gram rate gives the gold value, and the rest of the price is işçilik. The board at the top of this page shows today\'s spot-based gram price in lira. For buying steps, see <a href="/guides/how-to-buy-gold-in-turkey/">how to buy gold in Turkey</a> and <a href="/guides/22k-vs-24k-gold/">22K vs 24K gold</a>.</p>')


def _try_shops():
    """How Turkish jewellers set buying and selling prices, regional boards, the 30,000 lira cash limit and İKO's checks (A32, 16 Dec, task 202612111733)."""
    ml = "https://www.milliyet.com.tr/ekonomi/altina-hucum-altin-hareketli-tuketici-kaygili-iste-merak-edilenlerin-yanitlari-7561829"
    ntv = "https://www.ntv.com.tr/galeri/ntvpara/altin-alacaklara-kolaylik-yeni-donem-basladi-konuma-gore-altin-fiyatlari-cebinizde-1717940"
    kr = "https://www.karar.com/guncel-haberler/sahte-altin-nasil-ayirt-edilir-altin-alirken-nelere-dikkat-edilmeli-2038715"
    up = "https://uzmanpara.milliyet.com.tr/uzmanpara/yari-fiyatina-altin-reklamlarina-kuyumcular-odasindan-uyari-hicbir-karsiligi-yok-7577571"
    return ('<h2 id="try-shop-pricing">How Turkish jewellers set their buying and selling prices</h2>'
            f'<p>Jewellers interviewed by Milliyet in March 2026 said they buy gold mainly on the Borsa Istanbul precious metals market and from refineries and wholesalers, and set their selling price from the international ounce price, the dollar to lira rate, işçilik and their own margin. '
            f'The gap between a shop\'s buying and selling price widens when the market is volatile, when trading is thin and when the jeweller wants to cover its own risk, and shops differ because their purchase costs, stock, işçilik rates and margins differ. '
            f'The same report noted that the Borsa Istanbul gram price can sit above the ounce price converted to lira (<a href="{ml}" rel="noopener" target="_blank">Milliyet, 28 Mar 2026</a>).</p>'
            '<p><strong>Prices differ by city.</strong> Mustafa Atayık, chair of the Istanbul Jewellers Chamber (İKO), said in March 2026 that the chamber authorises a representative in each region who sets prices for that area, so prices change from city to city and even district to district. '
            f'He also said news channels show the price of pure gold without işçilik, and that the per gram gap between the screen price and the bazaar price can reach 300 to 400 lira (<a href="{ntv}" rel="noopener" target="_blank">NTV and Anadolu Agency, 29 Mar 2026</a>). '
            'The board on this page is also a pure gold value, so a jeweller\'s price for a bilezik or a çeyrek will be higher.</p>'
            f'<p><strong>Paying for gold.</strong> Karar reported in March 2026 that under the jewellery trade registration and tracking system (KMTS) of the Ministry of Treasury and Finance, gold deals above 30,000 lira can no longer be paid in cash from 1 April 2026: payment goes by bank card, credit card or bank transfer (IBAN) (<a href="{kr}" rel="noopener" target="_blank">Karar, 29 Mar 2026</a>). Ask the jeweller how you can pay before you go.</p>'
            f'<p><strong>"Half price gold" offers.</strong> In April 2026 Atayık warned that online advertisements offering gold at half the shop price mislead buyers, that real discounts are limited, and that many sales made through social media come without an invoice (<a href="{up}" rel="noopener" target="_blank">Anadolu Agency via Milliyet Uzmanpara, 26 Apr 2026</a>). '
            'Karar reported him saying that about 95% of the complaints İKO receives through CİMER concern internet sales.</p>'
            '<ul><li><strong>Ask for the gram weight, the ayar and any stones</strong> in writing, and an invoice (fatura).</li>'
            '<li><strong>Compare the gold part of a quote</strong> with the board: weight × the gram price for the ayar, using the coin table for Cumhuriyet coins.</li>'
            '<li><strong>Ask the buying and selling price on the same day</strong> at more than one shop, since each sets its own spread.</li>'
            '<li><strong>Check that the seller is a registered jeweller</strong>; for testing at home see <a href="/guides/how-to-spot-fake-gold-coins/">how to spot fake gold coins</a>.</li></ul>')


def _usd_per_gram():
    """Gold price per gram by karat in US units, a worked example and common mistakes (A53, 1 Jan 2027, tier 1 queue row 1:
    "gold price per gram", Bing US 2,820 in 90 days; GSC /gold-price/usd/ 2,324 impressions at 16.5). Uses the dated reference
    price when it is fresh, otherwise the labelled example figure."""
    import figs
    from registry import PURITY
    if REF:
        oz = REF["oz"]
        when = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        basis = f"the last reported spot price of ${oz:,.2f} per troy ounce ({when})"
        cap = f"at spot ${oz:,.2f} per troy ounce, {when}"
    else:
        oz = figs.SPOT
        basis = f"an example spot price of ${oz:,.2f} per troy ounce"
        cap = f"example spot ${oz:,.2f} per troy ounce"
    gram = oz / OZT_G
    marks = [(24, "999 or 9999", "24/24"), (22, "916", "22/24"), (18, "750", "18/24"), (14, "585", "14/24"), (10, "417", "10/24")]
    rows = "".join(f'<tr><th scope="row">{k}K</th><td>{m}</td><td>{PURITY[k] * 100:.1f}%</td><td>${gram * PURITY[k]:,.2f}</td>'
                   f'<td>${gram * PURITY[k] * DWT_G:,.2f}</td><td>${oz * PURITY[k]:,.2f}</td></tr>' for k, m, _ in marks)
    w = 7.0
    fine = w * PURITY[14]
    val = fine * gram
    dwt = w / DWT_G
    return (f'<h2 id="per-gram">Gold price per gram by karat in US dollars</h2>'
            f'<p><strong>One gram of pure (24K) gold is worth the spot price per troy ounce divided by 31.1034768. For any other karat, multiply that figure by the karat\'s gold content: 0.585 for 14K, 0.417 for 10K.</strong> '
            f'At {basis}, that gives the figures below. The board at the top of the page updates them live.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold value per gram, pennyweight and troy ounce by karat ({cap})</caption>'
            f'<thead><tr><th scope="col">Karat</th><th scope="col">Stamp</th><th scope="col">Gold content</th><th scope="col">Per gram</th><th scope="col">Per pennyweight</th><th scope="col">Per troy ounce of the alloy</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p>These are gold values at spot, before any dealer premium, buyer margin, making charge or sales tax. The units are fixed by the National Institute of Standards and Technology: one troy ounce is 31.103 476 8 g, one pennyweight (dwt) is 1.555 173 84 g, and there are 20 pennyweights in a troy ounce (<a href="https://www.nist.gov/document/precious-metals-conversion-information-march2015pdf" rel="noopener" target="_blank">NIST precious metals conversion chart</a>, checked 1 January 2027). Every karat, purity and unit we use is listed in <a href="/guides/gold-facts-and-figures/">gold facts and figures</a>.</p>'
            f'<h3>Why 14K is 58.5% and not 58.33%</h3>'
            f'<p>Fourteen parts in 24 is 58.33%, but most 14K jewelry is stamped 585, the international fineness mark, and is made to that standard or just above it. US federal law allows only a small shortfall against the mark: under the National Gold and Silver Stamping Act, the gold in an article "shall not be less by more than three one-thousandth parts than the fineness indicated by the mark", or seven parts when a whole article other than a watchcase or flatware is assayed with its solder (<a href="https://www.law.cornell.edu/uscode/15/295.html" rel="noopener" target="_blank">15 U.S.C. 295</a>). The Federal Trade Commission\'s Jewelry Guides say an alloy below 24 karats should not be called gold unless the karat fineness "immediately precedes the word \'Gold\'" (<a href="https://www.law.cornell.edu/cfr/text/16/23.3" rel="noopener" target="_blank">16 CFR 23.3</a>). The difference between 583 and 585 is about 0.3% of the value, far smaller than any buyer\'s margin.</p>'
            f'<h3>Worked example: a 7 gram 14K chain</h3>'
            f'<ol><li><strong>Weigh it in grams.</strong> The chain weighs {w:.1f} g, which is {w:.1f} ÷ 1.55517 = {dwt:.2f} dwt.</li>'
            f'<li><strong>Find the pure gold.</strong> {w:.1f} g × 0.585 = {fine:.3f} g of pure gold.</li>'
            f'<li><strong>Price the gold.</strong> ${oz:,.2f} ÷ 31.1034768 = ${gram:,.2f} per gram of pure gold, so {fine:.3f} × ${gram:,.2f} = <strong>${val:,.2f}</strong>.</li>'
            f'<li><strong>Check it another way.</strong> {dwt:.2f} dwt × ${gram * PURITY[14] * DWT_G:,.2f} per dwt of 14K gives ${dwt * gram * PURITY[14] * DWT_G:,.2f}, the same figure to within rounding.</li>'
            f'<li><strong>Judge an offer as a share of it.</strong> An offer of ${val * 0.7:,.0f} is {val * 0.7 / val * 100:.0f}% of the gold value. See <a href="#local-dealers">what local dealers pay</a>, or value a mixed lot with the <a href="/tools/scrap-gold-calculator/">scrap gold calculator</a>.</li></ol>'
            f'<p>The offer in the last step is an example to show the arithmetic, not a typical rate. For chains of other weights, <a href="/guides/how-much-is-a-14k-gold-chain-worth/">how much a 14K gold chain is worth</a> gives melt values from 5 to 50 g, and the <a href="/gold-price/14k/">14K</a> and <a href="/gold-price/10k/">10K</a> price pages carry the same figures in 36 currencies.</p>'
            f'<h3>Common mistakes with the price per gram</h3>'
            f'<ul><li><strong>Dividing by 28.35.</strong> That is the everyday (avoirdupois) ounce. Gold is priced per troy ounce of 31.1035 g, so dividing by 28.35 overstates the price per gram by about 9.7%.</li>'
            f'<li><strong>Comparing a pennyweight price with a gram price.</strong> A pennyweight is 1.555 g, so ${gram * PURITY[14] * DWT_G:,.0f} per dwt of 14K is the same as ${gram * PURITY[14]:,.0f} per gram. Convert before you compare two quotes.</li>'
            f'<li><strong>Using the 24K price for jewelry.</strong> A 10K ring holds 41.7% gold, so its gold is worth well under half the 24K price per gram.</li>'
            f'<li><strong>Treating spot as the price you pay or receive.</strong> Spot is the wholesale price of pure gold. Dealers sell coins and bars above it and buy below it.</li>'
            f'<li><strong>Weighing stones and pendants with the gold.</strong> Only the gold counts. Weigh a pendant of another karat separately, and ask for stones to be removed or deducted.</li>'
            f'<li><strong>Relying on an old article.</strong> Gold moves every trading day, so a per gram figure written months ago can be far from today\'s price. Check the time on the board above.</li></ul>')


_US_COINS = [("American Eagle (gold)", "22 karat: 91.67% gold, 3% silver, copper", "1 oz, 1/2 oz, 1/4 oz, 1/10 oz", "$50, $25, $10, $5"),
             ("American Buffalo (gold)", "24 karat: 99.99% gold", "1 oz", "$50")]


def _usd_block():
    """Unit table, US Mint bullion coins and US tax rules for /gold-price/usd/."""
    import figs
    ex = figs.SPOT
    units = [("1 troy ounce", "× 1", ex), ("1 gram", "÷ 31.1035", ex / OZT_G), ("1 pennyweight (1.555 g)", "÷ 20", ex / 20),
             ("1 kilogram", "× 32.1507", ex * 1000 / OZT_G), ("1 avoirdupois ounce (28.35 g)", "× 0.9115", ex * 28.349523125 / OZT_G),
             ("1 COMEX contract (100 oz)", "× 100", ex * 100)]
    urows = "".join(f'<tr><th scope="row">{u}</th><td>{f}</td><td>${v:,.2f}</td></tr>' for u, f, v in units)
    crows = "".join(f'<tr><th scope="row">{n}</th><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for n, a, b, c in _US_COINS)
    return (_usd_per_gram() + f'<h2>Gold price per ounce in other units</h2>'
            f'<p>Example figure only: the table uses a spot price of ${ex:,.2f} per troy ounce to show the arithmetic. Apply the same factor to today\'s price on the board above, or use the <a href="/tools/gold-unit-converter/">gold unit converter</a>.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Converting the price of a troy ounce of pure gold (example spot ${ex:,.2f})</caption><thead><tr><th scope="col">Unit</th><th scope="col">From the ounce price</th><th scope="col">Example value</th></tr></thead><tbody>{urows}</tbody></table></div>'
            f'<h2>US Mint gold bullion coins</h2>'
            f'<p>The United States Mint strikes two gold bullion coins, and their weight, content and purity are guaranteed by the US Government (<a href="https://www.usmint.gov/coins-precious-metal-coins/bullion-coin-programs/" rel="noopener" target="_blank">US Mint bullion coin programs</a>). Each size is named for the fine gold it contains, so a 1 oz American Eagle holds one troy ounce of gold in a heavier 22 karat coin. The face value is legal tender value only and far below the gold value.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>US Mint gold bullion coins (US Mint)</caption><thead><tr><th scope="col">Coin</th><th scope="col">Composition</th><th scope="col">Sizes (gold content)</th><th scope="col">Face values</th></tr></thead><tbody>{crows}</tbody></table></div>'
            f'<p>Dealers sell both above spot. See <a href="/guides/how-to-buy-gold-coins/">how to buy gold coins</a> and <a href="/guides/how-to-sell-gold-coins/">how to sell gold coins</a>.</p>'
            f'<h2>Tax on gold in the United States</h2>'
            f'<p><strong>Federal tax on gains.</strong> IRS Publication 550 lists metal such as gold, silver and platinum bullion, and coins, as collectibles. According to <a href="https://www.irs.gov/taxtopics/tc409" rel="noopener" target="_blank">IRS Topic 409</a> (reviewed 9 November 2026), net capital gains from selling collectibles are taxed at a maximum rate of 28%, and an asset counts as long-term when held for more than one year. Short-term gains are taxed at ordinary income rates (<a href="https://www.irs.gov/pub/irs-pdf/p550.pdf" rel="noopener" target="_blank">IRS Publication 550, 2025</a>).</p>'
            f'<h3 id="us-sales-tax">State sales tax on gold bullion and coins</h3><p><strong>State sales tax.</strong> There is no federal sales tax, and the rules for bullion differ by state. According to a 2026 review by the <a href="https://taxfoundation.org/blog/state-sales-tax-gold-bullion/" rel="noopener" target="_blank">Tax Foundation</a>, 13 states and the District of Columbia do not fully exempt gold and silver bullion: Hawaii, Maine, New Mexico, Vermont, Washington and DC tax it in full, and California, Indiana, Maryland, Massachusetts, Minnesota, Nevada, New Jersey and New York exempt it only in part, for example above a minimum purchase. Washington ended its exemption on 1 January 2026 (<a href="https://dor.wa.gov/node/899" rel="noopener" target="_blank">Washington Department of Revenue</a>; ESSB 5794, Chapter 423, Laws of 2025). Where an exemption exists, its wording matters: Texas exempts gold, silver and numismatic coins and gold, silver and platinum bullion but not jewellery made from them (<a href="https://regulations.justia.com/states/texas/title-34/part-1/chapter-3/subchapter-o/section-3-336" rel="noopener" target="_blank">34 TAC §3.336</a>), and Colorado exempts refined precious metal bullion and coins that are legal tender (<a href="https://tax.colorado.gov/sites/default/files/documents/SUTT_Coins_and_Precious_Metal_Bullion_Feb_2025.pdf" rel="noopener" target="_blank">Colorado Department of Revenue, February 2025</a>). Rules change often, so check your state revenue department before you buy.</p>' + _usd_dealers())


def _usd_dealers():
    """What US local buyers pay against spot and how to check a quote (A33, 11 Dec, task 202612101734). Example offers are labelled."""
    import figs
    w, k = 10, 14
    gold = w * figs.PUR[k]
    melt = gold * figs.SPOT / OZT_G
    offers = [("Buyer A", 0.85), ("Buyer B", 0.70), ("Buyer C", 0.55)]
    orows = "".join(f'<tr><th scope="row">{n}</th><td>${melt * r:,.2f}</td><td>{r * 100:.0f}% of gold value</td></tr>' for n, r in offers)
    return (f'<h2 id="local-dealers">What do local dealers and pawn shops pay for gold in the US?</h2>'
            f'<p><strong>A local coin dealer, jeweler, gold buyer or pawn shop pays less than the gold value of your item at today\'s spot price. No law sets how much less: each buyer sets its own offer, so the way to judge one is as a percentage of the gold value.</strong> The US Commodity Futures Trading Commission puts the rule plainly: a dealer "will always sell metal above the spot price and buy it back below the spot price" (<a href="https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/Metals10Things.html" rel="noopener" target="_blank">CFTC customer advisory</a>). Jewelry also has to be tested and refined, and the buyer keeps a margin, so scrap jewelry is offered a smaller share than a well known bullion coin.</p>'
            f'<p>A pawn loan is not a sale. The shop lends you money against the item and keeps it until you repay the loan and its charges, and the terms differ by state. If you only want cash for the gold, ask for a purchase offer and compare it with the loan amount.</p>'
            f'<h3>Worked example: reading three offers for a 14K ring</h3>'
            f'<p>Example figures only: a {w} g 14K ring holds {w} × 0.585 = {gold:.2f} g of pure gold. At the example spot price of ${figs.SPOT:,.2f} per troy ounce its gold value is {gold:.2f} × ${figs.SPOT:,.2f} ÷ 31.1035 = ${melt:,.2f}. The offers below are invented to show the arithmetic; they are not typical market rates. Use today\'s price from the board above, or the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Three example offers for {w} g of 14K gold (gold value ${melt:,.2f} at the example spot price)</caption><thead><tr><th scope="col">Buyer</th><th scope="col">Offer</th><th scope="col">Share of gold value</th></tr></thead><tbody>{orows}</tbody></table></div>'
            f'<h3>How to check a shop\'s quote</h3>'
            f'<ol><li><strong>Watch it weighed, in grams or troy units.</strong> The model weights and measures rule in NIST Handbook 130 says precious metals are sold by troy weight or metric (SI) units, and that a chart converting to grains, pennyweights and troy ounces "shall be prominently displayed" (<a href="https://www.nist.gov/pml/owm/laws-and-regulations/precious-metals-conversion" rel="noopener" target="_blank">NIST</a>). One pennyweight is 1.555 g, so convert a price per pennyweight before you compare it with a price per gram.</li>'
            f'<li><strong>Ask about the scale.</strong> Each state regulates commercial scales. Minnesota, for example, requires an NTEP certificate of conformance and a scale division of 0.01 g or finer for precious metal transactions (<a href="https://mn.gov/commerce/business/weights-measures/scales-meters/precious-metals.jsp" rel="noopener" target="_blank">Minnesota Department of Commerce</a>). Your state weights and measures office lists its own rules.</li>'
            f'<li><strong>Keep karats apart.</strong> Have 10K, 14K and 18K pieces weighed and priced separately, so a mixed lot is not priced at the lowest karat. Check the stamp first; plated and gold filled marks are explained in <a href="/guides/how-to-sell-gold-safely/">how to sell gold safely</a>.</li>'
            f'<li><strong>Get the offer in writing</strong>, with the weight, karat and price per gram, and the time, because spot moves during the day.</li>'
            f'<li><strong>Compare at least two buyers</strong> as a share of the gold value, the way the table above does. <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">How to get the best price selling gold jewellery</a> covers which buyers to ask.</li></ol>')


def _cad_block():
    """Canadian quality marks and a 10K example for /gold-price/cad/."""
    import figs
    g24 = figs.g(24, "CAD")
    marks = [("24K", "999", "100% (sold as 99.9% or 99.99%)"), ("18K", "18K or .750", "75%"), ("14K", "14K or .583", "58.3%"),
             ("10K", "10K or .417", "41.7%"), ("9K", "9K", "37.5%")]
    rows = "".join(f'<tr><th scope="row">{k}</th><td>{m}</td><td>{p}</td></tr>' for k, m, p in marks)
    w, pur = 20, 0.417
    return (f'<h2>Gold quality marks in Canada</h2>'
            f'<p>The Competition Bureau guide to the Precious Metals Marking Regulations allows karat marks on gold of 9K or higher, and lets 10K, 14K and 18K be marked as .417, .583 and .750 instead. For gold from 9K to 24K the tolerance is 3 parts per 1,000 by weight, or 7 parts per 1,000 for articles with solder (<a href="https://competition-bureau.canada.ca/labelling/guide-precious-metals-marking-act-and-regulations" rel="noopener" target="_blank">Competition Bureau guide</a>).</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold quality marks used in Canada</caption><thead><tr><th scope="col">Karat</th><th scope="col">Mark</th><th scope="col">Gold content</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2>Worked example: the gold in a 10K chain</h2>'
            f'<p>Example figure only: at {figs.money(g24, "CAD")} per gram of pure gold, a {w} g 10K chain holds {w} × {pur} = {w * pur:.2f} g of gold, worth {figs.money(w * pur * g24, "CAD")}. A buyer offering to buy it will pay less than this, and a shop selling a new chain will charge more, because of refining, labour, margin and sales tax. Use today\'s 24K price per gram on the board above. For buying steps, see <a href="/guides/how-to-buy-gold-in-canada/">how to buy gold in Canada</a> and <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a>.</p>')


def _aud_block():
    """GST by product type and a 9ct example for /gold-price/aud/."""
    import figs
    g24 = figs.g(24, "AUD")
    gst = [("Bars, wafers and bullion coins, 99.5% gold or finer", "Precious metal", "No GST (first sale after refining GST-free, later sales input taxed)"),
           ("Gold jewellery", "Not precious metal", "Taxable: price includes GST"),
           ("Proof and numismatic coins", "Not precious metal", "Taxable: price includes GST"),
           ("Gold below 99.5% or not in investment form (dore, granules)", "Valuable metal", "Taxable; reverse charged when sold to a registered business")]
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in gst)
    w = 10
    return (f'<h2>GST on gold in Australia by product</h2>'
            f'<p>Summary of the ATO rules and ruling GSTR 2003/10 cited above. Tax rules change, so confirm with the ATO or a registered tax agent.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>How GST applies to gold in Australia (ATO)</caption><thead><tr><th scope="col">Item</th><th scope="col">GST category</th><th scope="col">GST on the sale</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2>Worked example: the gold in 10 g of 9ct</h2>'
            f'<p>Example figure only: at {figs.money(g24, "AUD")} per gram of pure gold, {w} g of 9ct jewellery holds {w} × 0.375 = {w * 0.375:.2f} g of gold, worth {figs.money(w * 0.375 * g24, "AUD")}. Compare each buyer\'s offer as a share of that gold value. Use today\'s 24K price per gram on the board above, or the <a href="/tools/gold-value-calculator/">gold value calculator</a>. For buying steps, see <a href="/guides/how-to-buy-gold-in-australia/">how to buy gold in Australia</a> and <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">how to get the best price selling gold jewellery</a>.</p>')


def _sgd_block():
    """GST by product type and a trade-in example for /gold-price/sgd/."""
    import figs
    g22 = figs.g(22, "SGD")
    gst = [("Gold bars, 99.5% or finer, traded on the bullion market", "Investment precious metal", "Exempt from GST"),
           ("Bullion coins listed in the Fourth Schedule of the GST Act", "Investment precious metal", "Exempt from GST"),
           ("Gold jewellery (916, 999, 750)", "Not IPM", "9% GST (tourists can claim it back under eTRS)"),
           ("Collectible and commemorative coins, medals", "Not IPM", "9% GST"),
           ("Scrap or semi-processed gold", "Not IPM", "9% GST")]
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in gst)
    w = 10
    uob = "<a href='https://uob.com.sg/online-rates/gold-and-silver-prices.page' rel='noopener' target='_blank'>UOB gold and silver prices</a>"
    return (f'<h2>How to check a Singapore gold quote against today\'s price</h2>'
            f'<p>The 916 and 999 rows in the karat table above are the value of the gold alone, per gram, at the spot price in Singapore dollars. Every quote in Singapore sits above or below that figure:</p>'
            f'<ul><li><strong>Jewellers</strong> sell 916 and 999 jewellery at a per gram gold price plus a workmanship charge, and add 9% GST. Their buy-back price per gram is below the gold value.</li>'
            f'<li><strong>Banks</strong> show two prices: the price at which the bank sells to you and the price at which it buys back. UOB publishes both in Singapore dollars and says they are indicative and can change without notice. It buys back only gold bars and coins first bought from UOB or OUB Singapore, with the invoice and the seal intact, and gold bought from 1 March 2025 only from holders of a UOB Singapore current or savings account ({uob}).</li>'
            f'<li><strong>Bullion dealers</strong> price bars and coins at a premium over spot that is larger on small sizes.</li></ul>'
            f'<p>To judge an offer, divide it by the gold weight and compare it with the row for the same karat today. To work out the gold in a piece from its weight and karat, use the <a href="/tools/gold-value-calculator/">gold value calculator</a>. Prices in neighbouring Malaysia are on the <a href="/gold-price/myr/">harga emas page</a>, and the <a href="/gold-price/22k/">22K gold price</a> lists 916 in every currency. To compare 916 in Singapore with Malaysia, India and the Gulf, see the <a href="/guides/916-gold-rate-today/">916 gold rate today</a>.</p>'
            f'<h2>How Singapore jewellers price 916 and 999 gold, and what they pay back</h2>'
            f'<p>Jewellers accredited under the CaseTrust-SJA scheme of the Consumers Association of Singapore (CASE) and the Singapore Jewellers Association agree to these rules (<a href="https://www.case.org.sg/casetrust/wp-content/uploads/2024/01/Info-Kit-Jewellery-Business-1-Jan-2024.pdf" rel="noopener" target="_blank">CaseTrust-SJA information kit, updated 1 January 2024</a>):</p>'
            f'<ul><li>The receipt for 916 and 999 gold jewellery shows the retail gold price with labour charges, the nett gold weight and the gold fineness.</li>'
            f'<li>The weight on the price tag is the nett weight of the piece, without the tag or any gold loss, and the shop weighs the piece on request after the sale, without tag or label.</li>'
            f'<li>The shop does not charge for gold lost in making.</li>'
            f'<li>Exchange and refund terms, with time limits and conditions, are written down.</li></ul>'
            f'<p>A jeweller&apos;s buy-back price per gram is lower than its selling price, and no law sets the gap. On 9 July 2026 CASE, the Singapore Jewellers Association and the Singapore Pawnbrokers&apos; Association asked consumers to get any promised buy-back, exchange or return terms in writing, and warned that &quot;gold wrapped&quot; silver jewellery (金包银) carries only a thin gold layer; the Singapore Jewellers Association states that it has no trade-in value (<a href="https://www.case.org.sg/wp-content/uploads/2026/07/MEDIA-RELEASE-CASE-SJA-and-SPA-alert-consumers-on-ambiguous-use-of-gold-wrapped-for-jewellery-070726-0441.pdf" rel="noopener" target="_blank">CASE, SJA and SPA media release</a>). Before you buy, ask what the shop would pay per gram for the same piece today; the difference from the selling price is the cost of a round trip.</p>'
            f'<h2>GST on gold in Singapore by product</h2>'
            f'<p>Summary of the IRAS and Singapore Customs rules cited above. Tax rules change, so confirm with IRAS.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>How GST applies to gold in Singapore (IRAS, Singapore Customs)</caption><thead><tr><th scope="col">Item</th><th scope="col">Category</th><th scope="col">GST</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2>Worked example: GST on a jewellery trade-in</h2>'
            f'<p>The IRAS e-Tax Guide gives this example: a customer who is not GST-registered buys new gold jewellery for S$1,500 and trades in old gold jewellery worth S$1,200. GST is charged on the S$300 difference, so it is S$27 at 9%, not S$135 on the full price. Example figure only: at {figs.money(g22, "SGD")} per gram for 916 gold, {w} g of old 916 jewellery holds {figs.money(w * g22, "SGD")} of gold at the spot-based price; a jeweller will offer less to cover refining and margin. For buying steps, see <a href="/guides/how-to-buy-gold-in-singapore/">how to buy gold in Singapore</a> and <a href="/guides/what-is-916-gold/">what 916 gold means</a>.</p>')


def _myr_block():
    """Malaysian purity names, Kijang Emas sizes and a 916 example for /gold-price/myr/."""
    import figs
    g24 = figs.g(24, "MYR")
    marks = [("Emas 999", "24K", "99.9%"), ("Emas 916", "22K", "91.6%"), ("Emas 750", "18K", "75%")]
    mrows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in marks)
    coins = [("1 oz", "RM200", 31.1035), ("½ oz", "RM100", 15.5517), ("¼ oz", "RM50", 7.7759)]
    crows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c:.2f} g</td></tr>' for a, b, c in coins)
    w = 10
    return (f'<h2>Gold purity names in Malaysia</h2>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Common gold grades sold in Malaysia</caption><thead><tr><th scope="col">Name</th><th scope="col">Karat</th><th scope="col">Gold content</th></tr></thead><tbody>{mrows}</tbody></table></div>'
            f'<h2>Kijang Emas sizes</h2>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Kijang Emas gold bullion coin, 999.9 fine (Bank Negara Malaysia)</caption><thead><tr><th scope="col">Size</th><th scope="col">Face value</th><th scope="col">Weight</th></tr></thead><tbody>{crows}</tbody></table></div>'
            f'<h2>Worked example: the gold in 10 g of emas 916</h2>'
            f'<p>Example figure only: at {figs.money(g24, "MYR")} per gram of pure gold, {w} g of emas 916 holds {w} × 0.916 = {w * 0.916:.2f} g of gold, worth {figs.money(w * 0.916 * g24, "MYR")}. A shop selling new jewellery adds its workmanship charge on top, and a buyer pays less than the gold value to cover refining and margin. Use today\'s 24K price per gram on the board above, or the <a href="/tools/gold-value-calculator/">gold value calculator</a>. For buying steps, see <a href="/guides/how-to-buy-gold-in-malaysia/">how to buy gold in Malaysia</a> and <a href="/guides/what-is-916-gold/">what 916 gold means</a>.</p>')


def _egp_block():
    """Egyptian karat table and a 21K bill example with VAT on workmanship for /gold-price/egp/."""
    import figs
    g24 = figs.g(24, "EGP")
    ks = [("24 karat", "Nearly pure", 1.0), ("21 karat", "87.5%", 0.875), ("18 karat", "75%", 0.75)]
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{figs.money(g24 * f, "EGP")}</td><td>{figs.money(g24 * f * 8, "EGP")}</td></tr>' for a, b, f in ks)
    w, mk = 10, 300
    gold = w * g24 * 0.875
    vat = w * mk * 0.14
    return (f'<h2>Gold karats sold in Egypt</h2>'
            f'<p>Example figures only, from the example 24K price; the board above shows the live price. 24 karat is priced at the full gram price here.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold value per gram and per 8 g by karat in Egypt (example figures)</caption><thead><tr><th scope="col">Karat</th><th scope="col">Gold content</th><th scope="col">Per gram</th><th scope="col">Per 8 g (one gold pound weight)</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2>Worked example: a 10 g 21 karat bracelet</h2>'
            f'<p>Example figures only. Gold at {figs.money(g24 * 0.875, "EGP")} per gram of 21 karat gives {figs.money(gold, "EGP")} for 10 g. With a workmanship charge of EGP {mk} per gram (an example rate; each shop sets its own), the masna\'eya is EGP {w * mk:,}. VAT at 14% applies to that manufacturing value only: EGP {vat:,.0f}, not 14% of the whole bill. Total: {figs.money(gold + w * mk + vat, "EGP")}. Try your own figures in the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and read <a href="/guides/21k-gold-explained/">21K gold explained</a> and <a href="/guides/gold-making-charges-explained/">making charges explained</a>.</p>'
            + _egp_shops())


def _egp_shops():
    """How Egyptian jewellers price gold and what they pay back: masna'eya ranges, stamping fees, buy-back spread, stones, no resale tax (A32, 15 Dec, task 202612111733)."""
    return ('<h2 id="egp-shop-pricing">How Egyptian jewellers price gold, and what they pay back</h2>'
            '<p>An Egyptian jeweller\'s bill has three parts: the gold price per gram for the piece\'s karat, the workmanship charge (masna\'eya) per gram, and VAT at 14% on that workmanship. The masna\'eya depends on the design and the workshop. In June 2026 Ahram Online reported average making charges of around LE350 per gram for 21 karat and around LE450 for 18 karat, and said manufacturers were adding LE30 per gram on 21 karat and LE50 on 18 karat as government charges rose by 10% from 1 July 2026 (<a href="https://english.ahram.org.eg/News/571648.aspx" rel="noopener" target="_blank">Ahram Online, 25 June 2026</a>). These are reported averages for one date, not a rate any shop must charge, so ask each shop for its masna\'eya per gram in writing.</p>'
            '<p><strong>Selling back.</strong> When a shop buys gold from you it pays the gold price for the karat, not what you paid: the masna\'eya and the VAT on it are not returned. In August 2025 the General Division for Gold and Jewellery at the Federation of Egyptian Chambers of Commerce, headed by Hani Milad, said there is no resale tax on gold, and that the only deductions are the difference between the shop\'s selling and buying prices plus a hedge margin that is not fixed and varies by trader (<a href="https://en.amwalalghad.com/egypt-denies-imposing-tax-on-resale-of-gold-jewelry/" rel="noopener" target="_blank">Amwal Al Ghad, 21 August 2025</a>). The head of the iSagha platform put the typical deduction at about 2% on average (<a href="https://see.news/imbaby-gold-shops-provide-buying-and-selling-services-no-such-thing-as-a-resale-tax" rel="noopener" target="_blank">SEE News, 23 August 2025</a>); treat that as one trader\'s estimate, not a rule.</p>'
            '<p><strong>Stones are not gold.</strong> A buyer weighs only the gold. Jewellery set with crystals or other stones is bought back on its weight without the stones, and the Gold Division has warned that stones made up 17% to 25% of the weight of some pieces (<a href="https://www.dailynewsegypt.com/2019/06/22/discounting-weight-of-crystal-stones-when-returning-jewellery-disrupts-egyptian-gold-market/" rel="noopener" target="_blank">Daily News Egypt, 22 June 2019</a>). When you buy a set piece, ask the shop to write the gold weight and the stone weight separately on the receipt.</p>'
            '<ul><li><strong>Compare the gold part of any quote</strong> with the karat table above: weight × the gram price for that karat.</li>'
            '<li><strong>Ask for the masna\'eya per gram and the VAT as separate lines</strong>, so you can compare shops on the same design.</li>'
            '<li><strong>Ask the shop\'s buying price on the same day</strong> before you sell, and try more than one shop; the gap between selling and buying prices is set by each trader.</li>'
            '<li><strong>Check the stamp and the karat</strong> on the piece and the receipt; see <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">how to get the best price selling gold jewellery</a> and <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a>.</li></ul>')


_MX_COINS = [("50 pesos (Centenario)", "37.0", 1.20565), ("20 pesos (Azteca)", "27.5", 0.48227), ("10 pesos (Hidalgo)", "22.5", 0.24113),
             ("5 pesos (1/2 Hidalgo)", "19.0", 0.12057), ("2.5 pesos (1/4 Hidalgo)", "15.5", 0.06028), ("2 pesos (1/5 Hidalgo)", "13.0", 0.04823)]


def _mxn_block():
    """Centenario family gold content and how Mexican banks price the coins: authorised distributors, buy and sell gap, ID and limits, IVA (A32, 16 Dec, task 202612111733)."""
    live = ref_has("MXN")
    if live:
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        g24 = ref_karat_g(24)
    rows = "".join(f'<tr><th scope="row">{n}</th><td>{dia} mm</td><td>{oz:.5f}</td><td>{oz * OZT_G:.3f} g</td>'
                   + (f'<td>{money_ref(oz * OZT_G * g24, "MXN")}</td>' if live else "") + '</tr>' for n, dia, oz in _MX_COINS)
    vh = f'<th scope="col">Gold value at {d}</th>' if live else ""
    bx = "https://www.banxico.org.mx/billetes-y-monedas/familia-del-centenario-oro-ba.html"
    ib = "https://www.infobae.com/mexico/2026/06/01/como-comprar-y-vender-centenarios-de-oro-y-onzas-de-plata-el-1-de-junio/"
    ceo = "https://elceo.com/tu-cartera/banorte-bbva-y-banco-azteca-asi-varian-los-precios-del-centenario-y-la-onza-libertad/"
    iva = "https://mley.mx/LIVA/articulo/9o/"
    ex = [("Citibanamex", 83500, 96500), ("Banorte", 83738, 105838)]
    erows = "".join(f'<tr><th scope="row">{b}</th><td>MXN {a:,}</td><td>MXN {c:,}</td><td>MXN {c - a:,} ({(c - a) / c * 100:.1f}% of the selling price)</td></tr>' for b, a, c in ex)
    return ('<h2 id="mxn-centenario">The Centenario family: gold content of each coin</h2>'
            '<p>All six coins of the Centenario family are 900 fine (ley .900). Banco de México gives the pure gold content of each in ounces; the grams column multiplies that figure by 31.1035, '
            + ("and the last column is that gold at the last reported 24K price, before any premium. " if live else "")
            + f'Source: <a href="{bx}" rel="noopener" target="_blank">Banco de México, Familia del Centenario</a>.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Centenario family, pure gold content (Banco de México)</caption><thead><tr><th scope="col">Coin</th><th scope="col">Diameter</th><th scope="col">Pure gold, oz</th><th scope="col">Pure gold, grams</th>{vh}</tr></thead><tbody>{rows}</tbody></table></div>'
            '<h2 id="mxn-shop-pricing">How Mexican banks price the Centenario, and what they pay back</h2>'
            f'<p>Banco de México sells the Centenario family and authorises the banks and dealers that distribute it. In January 2026 El CEO counted eight national distributors, among them Banorte, BBVA México, Banregio, Banco Azteca, Casa de Moneda de México and MIDE (<a href="{ceo}" rel="noopener" target="_blank">El CEO, 4 Jan 2026</a>). '
            'Banco de México does not publish a buying or selling price: each distributor posts its own. BBVA, for one, says its price reflects the international gold quote and the peso to dollar rate (<a href="https://www.bloomberglinea.com/latinoamerica/mexico/cuanto-cuesta-un-centenario-de-oro-en-mexico/" rel="noopener" target="_blank">Bloomberg Línea</a>). '
            'A bank sells a coin above its gold value and buys it back below, so the two prices can be far apart.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Past example, not today\'s price: Centenario prices posted by two banks on 1 June 2026 (Infobae)</caption><thead><tr><th scope="col">Bank</th><th scope="col">Bank buys from you</th><th scope="col">Bank sells to you</th><th scope="col">Gap</th></tr></thead><tbody>{erows}</tbody></table></div>'
            f'<p>On the same day, according to <a href="{ib}" rel="noopener" target="_blank">Infobae (1 June 2026)</a>, Banregio posted only a selling price, and other distributors gave prices only at the branch. '
            'Infobae also reported what banks asked of customers: an official photo ID, a visit to a branch (above all to sell), coins in good condition, not dented, scratched or mutilated, and limits for people without an account, such as USD 480 a day at Banorte and USD 500 at Banco Azteca; Banregio dealt only with account holders. Ask your bank for its current rules before you go.</p>'
            f'<p><strong>VAT (IVA).</strong> Article 9 of the Ley del Impuesto al Valor Agregado exempts the sale of coins, including gold or silver pieces that have been currency and troy ounce pieces (fraction VI), and of gold bars at least 99% pure sold retail to the public (fraction VIII). Gold jewellery is not on that list (<a href="{iva}" rel="noopener" target="_blank">Ley del IVA, article 9</a>, text checked against the Cámara de Diputados version on 15 Sep 2026). Confirm your own case with the SAT or a tax adviser.</p>'
            '<ul><li><strong>Work out the gold value first:</strong> 37.5 g × the 24K gram price on the board above gives a Centenario\'s gold value.</li>'
            '<li><strong>Ask for both prices on the same day</strong>, buying and selling, at more than one distributor, and compare each with that gold value.</li>'
            '<li>For jewellery, weigh the piece and price it by karat with the <a href="/tools/gold-value-calculator/">gold value calculator</a>; see also <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">how to get the best price selling gold jewellery</a>.</li></ul>')


def _ngn_block():
    """Naira gold value by karat and an 18K example for /gold-price/ngn/."""
    import figs
    g24 = figs.g(24, "NGN")
    ks = [("24K", 1.0), ("22K", 0.9167), ("21K", 0.875), ("18K", 0.75), ("14K", 0.585), ("9K", 0.375)]
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{f * 100:.2f}%</td><td>{figs.money(g24 * f, "NGN", 0)}</td></tr>' for a, f in ks)
    w = 10
    return (f'<h2>Gold value per gram in naira by karat</h2>'
            f'<p>Example figures only, from the example 24K price; the board above shows the live price.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold value per gram by karat in Nigeria (example figures)</caption><thead><tr><th scope="col">Karat</th><th scope="col">Gold content</th><th scope="col">Gold value per gram</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2>Worked example: selling 10 g of 18K</h2>'
            f'<p>Example figure only: at {figs.money(g24, "NGN", 0)} per gram of pure gold, {w} g of 18K holds {w} × 0.75 = {w * 0.75:.1f} g of gold, worth {figs.money(w * 0.75 * g24, "NGN", 0)}. Compare each buyer\'s offer as a share of that gold value, and have the karat tested in front of you. Use the <a href="/tools/gold-value-calculator/">gold value calculator</a> for your own weight, and see <a href="/guides/how-to-buy-gold-in-nigeria/">how to buy gold in Nigeria</a> and <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a>.</p>')


def _php_block():
    """Peso gold value by karat and a pawn appraisal example for /gold-price/php/."""
    import figs
    g24 = figs.g(24, "PHP")
    ks = [("24K", 1.0), ("22K", 0.9167), ("21K (Saudi gold)", 0.875), ("18K", 0.75), ("14K", 0.585)]
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{f * 100:.2f}%</td><td>{figs.money(g24 * f, "PHP")}</td></tr>' for a, f in ks)
    w = 10
    return (f'<h2 id="php-karat-table">Gold value per gram in pesos by karat</h2>'
            f'<p>Example figures only, from the example 24K price; the board above shows the live price.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold value per gram by karat in the Philippines (example figures)</caption><thead><tr><th scope="col">Karat</th><th scope="col">Gold content</th><th scope="col">Gold value per gram</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2>Worked example: 10 g of 18K before a pawn appraisal</h2>'
            f'<p>Example figure only: at {figs.money(g24, "PHP")} per gram of pure gold, {w} g of 18K holds {w} × 0.75 = {w * 0.75:.1f} g of gold, worth {figs.money(w * 0.75 * g24, "PHP")}. A pawn loan or a buyback offer will be a share of that figure, so compare each offer as a percentage of it. Use the <a href="/tools/gold-value-calculator/">gold value calculator</a> for your own pieces, and read <a href="/guides/18k-vs-14k-gold/">18K vs 14K gold</a> and <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">how to get the best price selling gold jewellery</a>.</p>' + _php_shops(g24))


def _php_shops(g24):
    """How Philippine jewellers and pawnshops price gold, with the BSP pawnshop rules (A32, 12 Dec, task 202612111733)."""
    import figs
    w, f = 8, 0.875
    gold = w * f * g24
    loan = gold * 0.30
    return (f'<h2 id="php-shops">How shops and pawnshops in the Philippines price gold</h2>'
            f'<p><strong>A Philippine jeweller prices a piece per gram for its karat: the gold value per gram from the world price in pesos, plus the shop\'s own margin, which also covers the work. A pawnshop does the reverse: it appraises the karat and weight and lends a share of the appraised value.</strong> No national body publishes a retail rate, so the margin is the part to compare between shops. The standard VAT rate in the Philippines is 12% (<a href="https://taxsummaries.pwc.com/Philippines/Corporate/Other-taxes" rel="noopener" target="_blank">PwC Worldwide Tax Summaries, reviewed 1 August 2026</a>); ask whether a quoted price includes it, and keep the official receipt.</p>'
            f'<h3>Pawning gold: the rules a pawnshop must follow</h3>'
            f'<p>Pawnshops are registered with and supervised by the BSP under its Manual of Regulations for Non-Bank Financial Institutions for pawnshops. The core rules come from the Pawnshop Regulation Act, Presidential Decree No. 114 of 1973 (<a href="https://lawphil.net/statutes/presdecs/pd1973/pd_114_1973.html" rel="noopener" target="_blank">PD 114, sections 9, 10, 13 to 15</a>): the 30% minimum loan, the ₱5 and 1% service charge cap, the ban on insurance charges, the 90 day redemption period and the auction notice in two daily newspapers. The other points follow the BSP manual as reproduced by a BSP-registered pawnshop chain (<a href="https://cebuanalhuillier.com/bsp-circular/" rel="noopener" target="_blank">Cebuana Lhuillier, BSP Circular page, updated October 2025</a>). The rules include:</p>'
            f'<ul><li><strong>Loan of at least 30% of the appraised value</strong>, unless you ask in writing for less, and the pawnshop may not underappraise the item to get around this.</li>'
            f'<li><strong>A service charge of at most ₱5</strong>, and never more than 1% of the loan; no other charges, such as insurance for safekeeping, may be collected.</li>'
            f'<li><strong>Interest is agreed on the pawn ticket</strong>, with no legal ceiling, and may not be collected in advance for more than one year.</li>'
            f'<li><strong>90 days after maturity to redeem</strong>: if you do not pay or renew on the due date, you can still redeem by paying the principal and interest within 90 days. Before an auction the pawnshop must notify you in writing and publish a notice in two local newspapers at least 6 days before the sale.</li>'
            f'<li><strong>Keep the pawn ticket.</strong> The item is released only against it; a lost ticket needs an affidavit of loss.</li></ul>'
            f'<p>Confirm the current rules with the BSP, which can amend the manual by circular, and read the terms printed on your ticket.</p>'
            f'<h3>Worked example: an {w} g Saudi gold bracelet</h3>'
            f'<p>Example figures only: an {w} g 21K bracelet holds {w} × 0.875 = {w * f:.1f} g of pure gold. At the example price of {figs.money(g24, "PHP")} per gram of 24K, its gold value is {figs.money(gold, "PHP")}. '
            f'A loan at the 30% minimum would be {figs.money(loan, "PHP")}; a higher offer is better, so ask each pawnshop for its appraised value and the loan as a percentage of it, then compare both with the gold value. '
            f'To sell instead of pawn, compare buyback offers the same way, and see <a href="/gold-price/21k/">the 21K gold price</a> in other currencies.</p>')


def _idr_block():
    """Rupiah gold value by kadar and a jewellery VAT example for /gold-price/idr/."""
    import figs
    g24 = figs.g(24, "IDR")
    ks = [("24K", 1.0), ("22K", 0.9167), ("18K (75%)", 0.75)]
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{f * 100:.2f}%</td><td>{figs.money(g24 * f, "IDR", 0)}</td></tr>' for a, f in ks)
    w, mk = 5, 150000
    price = w * (g24 * 0.75 + mk)
    vat = price * 0.011
    return (f'<h2>Gold value per gram in rupiah by kadar</h2>'
            f'<p>Example figures only, from the example 24K price; the board above shows the live price.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold value per gram by purity in Indonesia (example figures)</caption><thead><tr><th scope="col">Purity</th><th scope="col">Gold content</th><th scope="col">Gold value per gram</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p>The 24K row counts 24K as pure gold (100%), as the price board does. An Antam Logam Mulia bar is 99.99% fine, so its gold content is 0.01% below that row. Correction, 16 Dec 2026: this row was labelled 99.99% while its figures used 100%.</p>'
            f'<h2>Worked example: a 5 g 18K ring from a trader</h2>'
            f'<p>Example figures only. Gold at {figs.money(g24 * 0.75, "IDR", 0)} per gram of 18K plus a workmanship charge of Rp{mk:,} per gram (an example rate; each shop sets its own) gives {figs.money(price, "IDR", 0)} for 5 g. VAT at the 1.1% effective rate for a trader selling to a final consumer under PMK 48/2023 is {figs.money(vat, "IDR", 0)}, for a total of {figs.money(price + vat, "IDR", 0)}. No PPh 22 is collected from a final consumer. Try your own figures in the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>, and see <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a> and <a href="/guides/how-to-spot-fake-gold-bars/">how to spot fake gold bars</a>.</p>')


def _lkr_block():
    """Live per pawn table, graph notes and Sea Street context for /gold-price/lkr/."""
    import figs
    from registry import ref_has, ref_karat_g, money_ref
    ks = [(24, "999"), (22, "916"), (21, "875"), (18, "750")]
    pre = ref_has("LKR")
    rows = "".join(f'<tr><th scope="row">{k}K <small>{m}</small></th><td>{money_ref(ref_karat_g(k), "LKR") if pre else "…"}</td><td>{money_ref(ref_karat_g(k) * 8, "LKR") if pre else "…"}</td></tr>' for k, m in ks)
    return (f'<h2 id="lkr-pawn-table">Gold price per pawn (8 g) today</h2>'
            f'<p>One pawn (pawuma), or sovereign, is 8 grams of gold, as the <a href="https://www.sundaytimes.lk/250914/news/gold-sovereign-price-on-the-boil-driven-by-record-highs-in-global-markets-612204.html" rel="noopener" target="_blank">Sunday Times</a> explains. The table converts the live per gram price to a pawn for each karat.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold price per gram and per pawn in Sri Lankan rupees (spot-based)</caption><thead><tr><th scope="col">Karat</th><th scope="col">Per gram</th><th scope="col">Per pawn (8 g)</th></tr></thead><tbody data-unit-table="LKR" data-unit-g="8">{rows}</tbody></table></div>'
            f'<h2>Sea Street rates and the spot price</h2>'
            f'<p>Daily 22K and 24K rates per sovereign in Sri Lanka are quoted by traders at the Colombo Sea Street gold market in Pettah, and the news reports them. On 20 April 2026, for example, <a href="https://adaderana.lk/news.php?nid=121469" rel="noopener" target="_blank">Ada Derana</a> reported 22 carat at Rs. 370,000 and 24 carat at Rs. 402,000 a sovereign at Sea Street. Shop rates include the trader\'s margin and move with the world price and the rupee each day, so compare a quote from today with today\'s per pawn figure above for the same karat. The <a href="/guides/gold-rate-in-colombo-today/">gold rate in Colombo today</a> tracks the Sea Street sovereign rate through 2026 and explains why shop rates sit above world gold.</p>'
            f'<h2>Borrowing against gold: the 70% limit</h2>'
            f'<p>From 25 May 2026, the Central Bank of Sri Lanka caps the loan-to-value ratio of credit secured by gold at 70% for licensed banks and licensed finance companies; existing facilities follow the cap when they are renewed (<a href="https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/press/pr/press_20260524_msd_cbsl_introduces_a_ltv_ratio_e.pdf" rel="noopener" target="_blank">CBSL press release, 24 May 2026</a>). The lender sets its own value for the gold, so the most you can borrow on a pawn is 70% of the lender\'s value, not of the figure in the table.</p>'
            f'<p>Example figure only: at {figs.money(figs.g(22, "LKR"), "LKR", 0)} per gram of 22K, one pawn (8 g) is worth {figs.money(figs.melt(8, 22, "LKR"), "LKR", 0)} at spot. If a bank valued it at that full figure, the 70% limit would allow a loan of at most {figs.money(figs.melt(8, 22, "LKR") * 0.7, "LKR", 0)}. A bank that values gold below spot lends less.</p>'
            f'<h2>VAT, import taxes and hallmarks</h2>'
            f'<p>Sri Lanka\'s VAT rate has been 18% since 1 January 2024 (<a href="https://www.documents.gov.lk/view/extra-gazettes/2023/12/2363-22_E.pdf" rel="noopener" target="_blank">Extraordinary Gazette No. 2363/22, 19 December 2023</a>), and the Inland Revenue Department\'s list of goods exempt from VAT from that date does not include jewellery or gold (<a href="https://assets.kpmg.com/content/dam/kpmg/lk/pdf/kpmg-tax-news/december-2023/PN-VAT-2023-01-18122023-E-Exempt-List-DIR-Website.pdf" rel="noopener" target="_blank">IRD notice PN/VAT/2023-01, 18 December 2023</a>). From that date locally made jewellery and imported gold coins became subject to VAT at 18%, as a chartered accountant explained in the <a href="https://www.ft.lk/columns/VAT-on-jewellery-Serious-challenges-for-all-stakeholders-and-possible-solutions/4-757067" rel="noopener" target="_blank">Daily FT</a> (5 January 2024). In July 2026 the trade reported that import and other taxes on gold were above 45%, and the chairman of the National Gem and Jewellery Authority said the tax could not be cut under IMF rules (<a href="https://marketeer.lk/2026/07/17/sri-lanka-explores-local-gold-refinery-as-imf-regulations-delay-import-tax-relief-for-jewellers/" rel="noopener" target="_blank">Marketeer, 17 July 2026</a>). Taxes and the trader\'s margin are why a Sea Street rate can differ from a spot-based figure. Only jewellers with sales above Rs 60 million a year must register for VAT, so not every shop adds it; <a href="/guides/how-to-buy-gold-in-sri-lanka/">how to buy gold in Sri Lanka</a> shows how to check the VAT on a bill. Confirm current rates with the Inland Revenue Department and Sri Lanka Customs.</p>'
            f'<p>Hallmarking in Sri Lanka is voluntary. The Sri Lankan Assay Office, part of the National Gem and Jewellery Authority, tests and marks gold at 999, 916, 875, 750, 585, 417, 375 and 333 parts per thousand (<a href="https://hallmarkingconvention.org/en/country-profile/sri-lanka" rel="noopener" target="_blank">Hallmarking Convention country profile</a>). A 916 mark means 22K, the usual karat for Sri Lankan jewellery.</p>'
            f'<p>For the 22K standard used in most Sri Lankan jewellery, see <a href="/guides/what-is-916-gold/">what 916 gold means</a> and the <a href="/gold-price/22k/">22K gold price in every currency</a>. To compare with India, see the <a href="/gold-price/inr/">gold rate in India today</a>. Bringing jewellery home from abroad? Sri Lanka sets no gram limit, but gold biscuits are refused and jewellery you do not wear must be declared: see <a href="/guides/bringing-gold-to-sri-lanka/">how much gold you can bring to Sri Lanka</a>.</p>')


def _hkd_block():
    """Live per tael table and Hong Kong gold marks for /gold-price/hkd/."""
    from registry import ref_has, ref_karat_g, money_ref
    ks = [(24, "999"), (22, "916"), (21, "875"), (18, "750")]
    pre = ref_has("HKD")
    rows = "".join(f'<tr><th scope="row">{k}K <small>{m}</small></th><td>{money_ref(ref_karat_g(k), "HKD") if pre else "…"}</td><td>{money_ref(ref_karat_g(k) * 37.429, "HKD") if pre else "…"}</td><td>{money_ref(ref_karat_g(k) * 3.7429, "HKD") if pre else "…"}</td></tr>' for k, m in ks)
    return (f'<h2 id="hkd-tael-table">Gold price per tael (37.429 g) today</h2>'
            f'<p>One Hong Kong tael is 37.429 grams, and one mace (tsin) is a tenth of a tael, 3.7429 grams. The table converts the live per gram price to a tael and a mace for each karat. Shop and bank prices per tael add a dealer margin, and jewellery adds a workmanship charge, so compare a quote with the figure for the same karat on the same day.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold price per gram and per tael in Hong Kong dollars (spot-based)</caption><thead><tr><th scope="col">Karat</th><th scope="col">Per gram</th><th scope="col">Per tael (37.429 g)</th><th scope="col">Per mace (3.7429 g)</th></tr></thead><tbody data-unit-table="HKD" data-unit-g="37.429" data-unit-g2="3.7429">{rows}</tbody></table></div>'
            f'<h2>Gold marks in Hong Kong: 足金 and karats</h2>'
            f'<p>The Trade Descriptions (Marking) (Gold and Gold Alloy) Order (Cap. 362A) sets the minimum fineness behind each mark on gold sold at retail: 足金 (chuk kam) at least 999 parts per thousand, 22 carat at least 916.6, 18 carat at least 750, 14 carat at least 585 and 9 carat at least 375 (<a href="https://www.wipo.int/wipolex/en/text/187038" rel="noopener" target="_blank">Cap. 362A, WIPO Lex</a>). A 2008 amendment raised the 足金 standard from 990 to 999 (<a href="https://www.legco.gov.hk/yr07-08/english/subleg/negative/ln082-08-e.pdf" rel="noopener" target="_blank">L.N. 82 of 2008</a>). Bars from the old exchange carry a purity of at least 99%, and most are stamped 99.90 or 99.99 (<a href="https://www.lbma.org.uk/wonders-of-gold/items/five-tael-biscuit-bars" rel="noopener" target="_blank">LBMA</a>).</p>'
            f'<h2>How Hong Kong gold shops price gold, and how to check the weight</h2>'
            f'<p>Hong Kong gold weights are written in taels, mace and candareen (fan): one mace is a tenth of a tael and one candareen a tenth of a mace. Hong Kong&apos;s general Chinese weight table is different: there a tael is one sixteenth of a catty, and a catty is about 0.61 kg, so a tael of food or other goods weighs about 38 g, not the 37.429 g gold tael (<a href="https://www.customs.gov.hk/en/consumer_protection/weights_measures/index.html" rel="noopener" target="_blank">Customs and Excise Department, weights and measures</a>). The same department, which enforces the Weights and Measures Ordinance (Cap. 68), tells shoppers to check that a scale reads 0 before goods go on it.</p>'
            f'<ul><li><strong>Ask for the weight in grams as well as taels and mace</strong>, so you can check it against the table above.</li>'
            f'<li><strong>Ask for the gold price and the workmanship charge as separate figures.</strong> Chuk kam is sold by weight. If a piece has only one price, ask for its weight and karat and work out the gold value with the table above.</li>'
            f'<li><strong>Ask for the buying price on the same day.</strong> The gap between a shop&apos;s selling and buying price per tael is its spread, and it is the cost of a round trip.</li>'
            f'<li><strong>Check the mark.</strong> 足金 must be at least 999 fine under Cap. 362A, as set out above.</li></ul>'
            f'<p>For buying steps, receipts and marks, see <a href="/guides/how-to-buy-gold-in-hong-kong/">how to buy gold in Hong Kong</a>.</p>'
            f'<p>For other units, see <a href="/guides/gold-weight-units-around-the-world/">gold weight units around the world</a>. For prices in mainland China, where the market tael is 50 g and gold is quoted per gram, see the <a href="/gold-price/cny/">gold price in China today</a>, and for pure gold in every currency, the <a href="/gold-price/24k/">24K gold price</a>.</p>')


def _kes_block():
    """Shilling gold value by karat, a VAT example and Kenya's dealer rules for /gold-price/kes/ (A03, 16 Dec, task 202612150355)."""
    from registry import ref_has, ref_karat_g, money_ref
    if not ref_has("KES"):
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    m = lambda v: money_ref(v, "KES", 0)
    ks = [(24, "999"), (22, "916"), (21, "875"), (18, "750"), (14, "585"), (9, "375")]
    rows = "".join(f'<tr><th scope="row">{k}K</th><td>{st}</td><td>{m(ref_karat_g(k))}</td><td>{m(ref_karat_g(k) * 10)}</td></tr>' for k, st in ks)
    w = 10
    gv = ref_karat_g(18) * w
    rules = [("Licence to deal in gold", "Mineral dealer's licence or permit", "Mining Act 2016, s. 159"),
             ("Dealer's register", "Weight, price, date, name and address of each buyer or seller", "Mining Act 2016, s. 163"),
             ("Dealing without a licence", "Up to 2 years in prison, a fine up to KES 10 million, or both", "Mining Act 2016, s. 202"),
             ("VAT on a sale in Kenya", "16% general rate; gold and jewellery not in the exempt or zero-rated schedules", "VAT Act 2013, s. 5(2)"),
             ("Registration with the FRC", "Dealers in precious metals and stones, deadline 11 April 2025", "POCAMLA, s. 47A")]
    rr = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rules)
    return (f'<h2 id="kes-karat">Gold value per gram in Kenyan shillings by karat</h2>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold value in Kenya by karat at the last reported price ({d}), before VAT and margin</caption><thead><tr><th scope="col">Karat</th><th scope="col">Fineness stamp</th><th scope="col">Per gram</th><th scope="col">Per 10 g</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p>Example only: a {w} g 18K (750) chain holds {w} × 0.75 = {w * 0.75:.1f} g of pure gold, worth {m(gv)} at that price. If a VAT registered shop sold it at its gold value alone, 16% VAT would add {m(gv * 0.16)}, for {m(gv * 1.16)}; '
            f'a real price also carries the making charge and the shop&apos;s margin, and VAT applies to them too. A buyer of the same chain pays below {m(gv)}.</p>'
            f'<h2 id="kes-rules">Kenya&apos;s gold dealer and tax rules at a glance</h2>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Rules for gold dealing and sales in Kenya (Mining Act 2016, VAT Act 2013, POCAMLA)</caption><thead><tr><th scope="col">Rule</th><th scope="col">What it says</th><th scope="col">Law</th></tr></thead><tbody>{rr}</tbody></table></div>'
            f'<p>For the buying routes, including the NewGold gold ETF on the Nairobi Securities Exchange and the KES 5 million VAT registration rule, see <a href="/guides/how-to-buy-gold-in-kenya/">how to buy gold in Kenya</a>. For shops in the capital, <a href="/guides/gold-rate-in-nairobi-today/">gold rates in Nairobi</a> covers the Eastleigh gold souk, CBD jewellers and fake gold deals. For buying and selling elsewhere in Africa, compare the <a href="/gold-price/ngn/">gold price in Nigeria</a> and the <a href="/gold-price/zar/">gold price in South Africa</a>, and read <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a> before you buy gold offered outside a licensed shop.</p>')


def _dkk_block():
    """Krone peg figures and Danish marking and VAT table for /gold-price/dkk/ (A03, 15 Dec, task 202612091326)."""
    from registry import ref_has, ref_karat_g, money_ref
    lo, mid, hi = 7.29252, 7.46038, 7.62824
    peg = "".join(f'<tr><th scope="row">{n}</th><td>{r * 100:,.3f}</td><td>{r:.5f}</td></tr>' for n, r in (("Lower limit of the band", lo), ("Central rate", mid), ("Upper limit of the band", hi)))
    ex = ""
    if ref_has("EUR"):
        e = ref_karat_g(24) * REF_FX["rates"]["EUR"]
        ex = (f'<p>Example only: at the last reported price, one gram of 24K gold was {money_ref(ref_karat_g(24), "EUR")}. At the central rate that is DKK {e * mid:,.2f}; '
              f'anywhere in the band it would lie between DKK {e * lo:,.2f} and DKK {e * hi:,.2f}. The board above shows the live kroner figure.</p>')
    rules = [("Bars and plates, 995 or finer, over 1 g", "Investment gold", "Exempt from VAT (seller may opt to tax; then reverse charge to a VAT registered buyer)"),
             ("Gold coins, 900 or finer, minted after 1800, legal tender, sold at no more than 80% above gold value", "Investment gold", "Exempt from VAT"),
             ("Gold jewellery, 333 to 750 and above", "Not investment gold", "Ordinary sale, VAT generally 25% included in the shop price")]
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rules)
    return (f'<h2 id="dkk-peg">How the krone peg sets the kroner price of gold</h2>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Krone against the euro in ERM II (Danmarks Nationalbank)</caption><thead><tr><th scope="col">Rate</th><th scope="col">Kroner per 100 euro</th><th scope="col">Kroner per euro</th></tr></thead><tbody>{peg}</tbody></table></div>{ex}'
            f'<h2 id="dkk-vat">VAT on gold in Denmark by product</h2>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Danish VAT treatment of gold (Skattestyrelsen legal guidance)</caption><thead><tr><th scope="col">Product</th><th scope="col">Class</th><th scope="col">VAT</th></tr></thead><tbody>{rows}</tbody></table></div>')


def _eur_block():
    """How the euro gold price is set and VAT on jewellery by euro country for /gold-price/eur/ (A03, 17 Dec, task 202612150355)."""
    from registry import ref_has, ref_karat_g, money_ref
    lbma = "https://www.lbma.org.uk/prices-and-data/lbma-gold-price/lbma-gold-price"
    ecb = "https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html"
    vat = "https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm"
    out = (f'<h2 id="eur-set">How the gold price in euros is set</h2>'
           f'<p>The world reference for gold is the LBMA Gold Price, set by auction twice each working day, at 10:30 and 15:00 London time, in US dollars per troy ounce. '
           f'ICE Benchmark Administration runs the auction, and the benchmark is also published in euros (<a href="{lbma}" rel="noopener" target="_blank">LBMA Gold Price, LBMA</a>). '
           f'Between auctions, dealers quote from the spot price in dollars and convert it at the current exchange rate, so the euro price of gold moves with both the dollar gold price and the euro to dollar rate. '
           f'The European Central Bank publishes euro reference rates at around 16:00 CET each working day, for information only and not for trading (<a href="{ecb}" rel="noopener" target="_blank">euro foreign exchange reference rates, ECB</a>).</p>')
    if ref_has("EUR"):
        r = REF_FX["rates"]["EUR"]
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        out += (f'<p>Example only, at the last reported price ({d}): spot gold was {money_ref(REF["oz"])} per troy ounce and one US dollar bought {r:.6f} euros, '
                f'so one ounce of pure gold was {money_ref(REF["oz"])} × {r:.6f} = {money_ref(REF["oz"], "EUR")}, and one gram {money_ref(REF["oz"], "EUR")} ÷ 31.1035 = {money_ref(ref_karat_g(24), "EUR")}. '
                f'For 18K (750) multiply the gram figure by 0.75: {money_ref(ref_karat_g(18), "EUR")}.</p>')
    rates = [("Germany", 19), ("France", 20), ("Austria", 20), ("Spain", 21), ("Netherlands", 21), ("Belgium", 21), ("Italy", 22), ("Ireland", 23), ("Portugal", 23), ("Greece", 24), ("Finland", 25.5)]
    w = 10
    if ref_has("EUR"):
        gv = ref_karat_g(18) * w
        head = f'<th scope="col">VAT on {w} g of 18K at gold value (example)</th><th scope="col">Gold value plus VAT (example)</th>'
        rows = "".join(f'<tr><th scope="row">{c}</th><td>{v:g}%</td><td>{money_ref(gv * v / 100, "EUR")}</td><td>{money_ref(gv * (1 + v / 100), "EUR")}</td></tr>' for c, v in rates)
        note = (f'<p>Example only: a {w} g 18K (750) chain holds {w * 0.75:.1f} g of pure gold, worth {money_ref(gv, "EUR")} at the last reported price. '
                'The table adds each country&apos;s standard VAT to that gold value alone. A shop price also includes the making charge and the shop&apos;s margin, and VAT is charged on the whole price, so a real receipt is higher.</p>')
    else:
        head, note = "", ""
        rows = "".join(f'<tr><th scope="row">{c}</th><td>{v:g}%</td></tr>' for c, v in rates)
    out += (f'<h2 id="eur-vat">VAT on gold jewellery in euro countries</h2>'
            f'<p>Jewellery is not investment gold, so it carries the standard VAT rate of the country where it is sold. Each Member State sets its own rate, and the European Commission lists them; confirm the current rate with the national tax authority before you rely on it '
            f'(<a href="{vat}" rel="noopener" target="_blank">VAT rules and rates, Your Europe, last checked 13 Jul 2026</a>).</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Standard VAT rates on gold jewellery in euro countries (European Commission, last checked 13 Jul 2026)</caption><thead><tr><th scope="col">Country</th><th scope="col">Standard VAT</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>{note}'
            '<p>Bars of 995 or finer and qualifying coins of 900 or finer are exempt in every one of these countries under the investment gold scheme described above. A private person selling jewellery to a dealer charges no VAT, and a dealer usually pays below the gold value; '
            '<a href="/guides/gold-premium-over-spot/">gold premium over spot</a> explains how to compare a bar or coin price with the gold value.</p>')
    return out


def _chf_block():
    """Swiss VAT on gold by product and an 18K watch case example for /gold-price/chf/ (A03, 15 Dec, task 202612091326)."""
    from registry import ref_has, ref_karat_g, money_ref
    rules = [("State-minted gold coins", "Exempt (Article 44, letter a)"),
             ("Cast or stamped bars of 995 or finer with fineness and assayer-melter stamp", "Exempt (letter b)"),
             ("Granules of 995 or finer, packed and sealed by a recognised assayer-melter", "Exempt (letter c)"),
             ("Raw or semi-finished gold for refining, scrap and clippings", "Exempt (letters d and e)"),
             ("Gold jewellery and watches", "Standard rate, 8.1% since 1 January 2024")]
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rules)
    ex = ""
    if ref_has("CHF"):
        w = 30
        ex = (f'<p>Example only: an 18K (750) watch case weighing {w} g holds {w} × 0.75 = {w * 0.75:.1f} g of pure gold. At the last reported price that gold was worth '
              f'{money_ref(ref_karat_g(18) * w, "CHF")}. A buyer pays less than this, and the price of a watch depends on far more than its gold.</p>')
    return (f'<h2 id="chf-vat">VAT on gold in Switzerland by product</h2>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Swiss VAT on gold under Article 44 of the VAT Ordinance (ESTV)</caption><thead><tr><th scope="col">Product</th><th scope="col">VAT</th></tr></thead><tbody>{rows}</tbody></table></div>{ex}')


def _jpy_block():
    """How Japanese dealers and buyers price gold: tax-inclusive per gram boards, buy and sell gap, the 2 million yen payment record (A32, 14 Dec, task 202612111733)."""
    from registry import ref_has, ref_karat_g, money_ref
    ks = [(24, "K24, 999.9"), (22, "K22"), (18, "K18, 750"), (14, "K14, 585")]
    pre = ref_has("JPY")
    rows = "".join(f'<tr><th scope="row">{k}K <small>{m}</small></th><td>{money_ref(ref_karat_g(k), "JPY", 0) if pre else "…"}</td><td>{money_ref(ref_karat_g(k) * 1.1, "JPY", 0) if pre else "…"}</td></tr>' for k, m in ks)
    ex_sell, ex_buy = 23482, 23126
    return (f'<h2 id="jpy-shop-pricing">How Japanese dealers and gold buyers price gold</h2>'
            f'<p>Japanese bullion dealers post two prices per gram each business day: a retail price (小売価格, what you pay) and a buying price (買取価格, what they pay you), both including the 10% consumption tax. Most shops and gold buyers take these posted prices as their base; one large chain told Business Insider Japan that it uses the Tanaka Kikinzoku price, which is updated basically once a day at 9:30 in the morning (<a href="https://www.businessinsider.jp/article/2603-5-key-points-to-remember-when-buying-and-selling-physical-gold" rel="noopener" target="_blank">Business Insider Japan, 10 March 2026</a>). Jewellery is bought back on its gold content: the weight times the posted price for its karat (K18, K14 and so on), less the buyer&apos;s margin.</p>'
            f'<p>The table below turns the spot price into the same form as a Japanese price board: the gold value per gram before tax, and with the 10% consumption tax added.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold value per gram in yen, before and with 10% consumption tax (spot-based)</caption><thead><tr><th scope="col">Karat</th><th scope="col">Per gram before tax</th><th scope="col">Per gram with 10% tax</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p><strong>The gap between buying and selling.</strong> On 2 October 2026 at 9:30, Tanaka Kikinzoku&apos;s retail price for gold was ¥{ex_sell:,} per gram and its buying price ¥{ex_buy:,}, both tax included: a gap of ¥{ex_sell - ex_buy:,}, about {(ex_sell - ex_buy) / ex_sell * 100:.1f}% of the retail price. The same report gave a gap of about 9.2% on a 1 oz Maple Leaf coin, and said the posted prices leave out trading and other fees, which depend on the bar size and product (<a href="https://limo.media/articles/-/140876" rel="noopener" target="_blank">LIMO, 7 October 2026</a>). These are past figures, shown only to explain the gap; ask your dealer for both of today&apos;s prices.</p>'
            f'<p><strong>Sales over 2 million yen are reported.</strong> Since 1 January 2012, a business that buys gold or platinum bullion or coins (金地金等) in Japan and pays more than ¥2,000,000 for them must file a payment record (支払調書) with the tax office (<a href="https://www.nta.go.jp/information/release/kokuzeicho/2015/shotoku_shohi/sanko04_05.htm" rel="noopener" target="_blank">National Tax Agency</a>), so the shop asks for your name, address and identity documents. The same page says gains on selling bullion and coins are, in principle, taxed as capital gains (譲渡所得) together with other income. LIMO adds that these gains get a special deduction of up to ¥500,000 a year and that only half the gain is taxed after more than five years of ownership. Rules depend on your situation, so confirm with the National Tax Agency or a tax accountant. Our guide to <a href="/guides/how-to-buy-gold-in-japan/">how to buy gold in Japan</a> covers the K marks, the ID checks and tax on sale step by step.</p>'
            f'<ul><li><strong>Ask whether the quote includes the 10% consumption tax</strong>, then compare it with the matching column above.</li>'
            f'<li><strong>Ask for the bar or coin fee separately.</strong> Small bars and coins carry fees or premiums on top of the gram price.</li>'
            f'<li><strong>Read the mark.</strong> K18 is 75% gold and K24 nearly pure; see <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a>.</li>'
            f'<li><strong>Ask for the buying price on the same day</strong> before you sell, and compare more than one buyer; <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">how to get the best price selling gold jewellery</a> shows the steps.</li></ul>')


def _gulf_table(cur, anchor, place, note):
    """Spot-based gold value per gram, 10 g and troy ounce by karat for a Gulf currency page (A32, 17 Dec, task 202612091326)."""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    m = lambda v: money_ref(v, cur)
    rows = "".join(f'<tr><th scope="row">{k}K ({mk})</th><td>{m(ref_karat_g(k))}</td><td>{m(ref_karat_g(k) * 10)}</td><td>{m(ref_karat_g(k) * OZT_G)}</td></tr>'
                   for k, mk in ((24, "999"), (22, "916"), (21, "875"), (18, "750")))
    return (f'<h2 id="{anchor}">Gold rate in {place} today by karat</h2>'
            f'<p>These figures use the last reported spot price ({d}). {note} They are the gold value only: a jeweller adds a making (workmanship) charge, and a shop buying used gold pays less. The board above shows the same figures live.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Spot-based gold value in {cur} at the last reported price</caption><thead><tr><th scope="col">Karat (mark)</th><th scope="col">Per gram</th><th scope="col">Per 10 grams</th><th scope="col">Per troy ounce</th></tr></thead><tbody>{rows}</tbody></table></div>')


_GULF_LINKS = ('<p>For the karat itself, see <a href="/guides/21k-gold-explained/">21K gold explained</a> and the <a href="/gold-price/21k/">21K gold price in every currency</a>; '
               'the <a href="/guides/gold-making-charges-explained/">making charges guide</a> shows how workmanship is quoted. Nearby markets: '
               '<a href="/gold-price/aed/">gold rate in Dubai today</a>, <a href="/gold-price/sar/">gold price in Saudi Arabia today</a>, '
               '<a href="/gold-price/qar/">Qatar</a>, <a href="/gold-price/kwd/">Kuwait</a>, <a href="/gold-price/omr/">Oman</a> and <a href="/gold-price/bhd/">Bahrain</a>.</p>')


def _qar_block():
    """Doha rate table, the Gold Souq, a dated market report and VAT for /gold-price/qar/ (A32, 17 Dec, task 202612091326, A31 note 14 Dec)."""
    if not ref_has("QAR"):
        return ""
    return (_gulf_table("QAR", "qar-karat-table", "Doha and across Qatar", "The riyal is pegged to the US dollar at 3.64, so the riyal figure moves with the dollar spot price.")
            + '<h2>How gold shops in Doha price gold</h2>'
              '<p>Doha has two gold markets. The newer Gold Souq is a block of more than 40 shops in Souq Al Najada on Ali Bin Abdulla Street, and the older one is behind Souq Al Faraj near the Karwa bus station; most of the jewellery there is 18 and 22 carat (<a href="https://marhaba.qa/where-to-shop-for-gold-in-qatar/" rel="noopener" target="_blank">Marhaba Qatar</a>, updated 29 December 2022). '
              'The same guide says gold is priced by its weight at the day&apos;s market rate, with workmanship charged on top, and that shops often issue invoices in the Ministry of Commerce and Industry format showing the unit price, the workmanship price, the purity and the maker&apos;s mark.</p>'
              '<ul><li><strong>Ask for the weight, karat, gold rate and workmanship as separate lines.</strong> Multiply the weight by the per gram figure above for the same karat to see how much of the price is gold.</li>'
              '<li><strong>Read the making charge on the tag.</strong> Since a Ministry of Commerce and Industry notice of 3 December 2026 the charge must be shown on each item&apos;s tag and be the same for every customer, and cash cannot be used above QAR 50,000; see <a href="/guides/how-to-buy-gold-in-qatar/">how to buy gold in Qatar</a> for the invoice rules and a worked bill.</li>'
              '<li><strong>Keep the receipt.</strong> Marhaba reports that you need the purchase receipt to sell jewellery in Qatar, and that a shop buying it back pays for the weight of the metal or stones, not the workmanship.</li>'
              '<li><strong>Check the rules for selling before you go.</strong> The same 2022 guide describes a police no-objection certificate, issued through the Gold Sales Office in Souq Waqif, for people selling gold. Confirm the current requirement with the shop or the police, as it may have changed.</li></ul>'
              '<h2>What Doha traders reported in February 2026</h2>'
              '<p>Reported figures, dated, for comparison only. On 20 February 2026 the <a href="https://qna.org.qa/en/News-Area/Special-News/2026-2/20/report-ramadan-reinforces-gold-market-momentum-in-qatar-despite-record-global-prices" rel="noopener" target="_blank">Qatar News Agency</a> quoted trader Ali Salah Al Yafai: 24 karat gold had recently passed QR 595 a gram, against about QR 360 a year earlier, and 21 karat stood above QR 520, against about QR 315 in 2025. '
              'Another trader, Jassim Ahmed Al Yafai, said buyers were combining jewellery with small gold bars or coins. Compare those figures with today&apos;s table for the same karat, not with each other.</p>'
              '<h2>Is there VAT on gold in Qatar?</h2>'
              '<p>No. &quot;Currently, Qatar imposes no VAT or sales tax on operations in Qatar,&quot; according to <a href="https://taxsummaries.pwc.com/qatar/corporate/other-taxes" rel="noopener" target="_blank">PwC Worldwide Tax Summaries</a> (last reviewed 17 September 2026), which adds that a 5% VAT under the common GCC framework is expected. Customs duty on goods from outside the GCC is normally 5%, the same page says. '
              'So a shop price in Qatar is the gold value plus workmanship and the shop&apos;s margin, with no VAT line, unlike Saudi Arabia (15%) or the UAE.</p>'
              '<p>Flying out with what you bought? Gold, precious stones and cash worth QAR 50,000 or more in total must be declared on the Customs Declaration Form when you leave Qatar, as well as when you arrive; see <a href="/guides/leaving-qatar-with-gold/">leaving Qatar with gold</a> for the resolution, the fines and the grams.</p>'
            + _GULF_LINKS)


def _kwd_block():
    """Kuwait rate table, Ministry stamp rules, Mubarakiya and dated KUNA figures for /gold-price/kwd/ (A32, 17 Dec, task 202612091326)."""
    if not ref_has("KWD"):
        return ""
    return (_gulf_table("KWD", "kwd-karat-table", "Kuwait", "A dinar is 1,000 fils; the table rounds to two decimals, the nearest 10 fils.")
            + '<h2>How gold is stamped and sold in Kuwait</h2>'
              '<p>The Ministry of Commerce and Industry supervises the trading, manufacture and import of precious metals and tests and seals them: gold is analysed and stamped with a mark showing its purity, and the stamp designs change from time to time to prevent fraud (<a href="https://www.arabtimesonline.com/news/discovering-the-quality-control-process-for-gold-at-kuwaits-ministry-of-commerce/" rel="noopener" target="_blank">Arab Times, 3 November 2023</a>). '
              'The current stamp was introduced under Resolution No. 114 of 2021; unstamped or unsealed gold found in inspections is confiscated and referred to the Commercial Affairs and Prosecution Office, and the ministry reported a ban on cash transactions in the precious metals sector (<a href="https://www.arabtimesonline.com/news/kuwait-cracks-down-on-counterfeit-and-unstamped-gold" rel="noopener" target="_blank">Arab Times, 30 September 2025</a>). '
              'A dealer told the same paper that each piece is tested and stamped before it goes on display, and that the stamp is usually on the inside of a piece (<a href="https://www.arabtimesonline.com/news/heres-how-to-identify-genuine-gold-jewelry-in-kuwait" rel="noopener" target="_blank">Arab Times, 11 April 2025</a>).</p>'
              '<ul><li><strong>Look for the ministry stamp</strong> and do not buy gold without one.</li>'
              '<li><strong>Ask for weight, karat, gold rate and making charge as separate lines</strong> on the invoice, and check the gold part against the table above.</li>'
              '<li><strong>Expect to pay by card or transfer,</strong> as the ministry has reported a cash ban in the sector; our guide on <a href="/guides/how-to-buy-gold-in-kuwait/">how to buy gold in Kuwait</a> sets out Decision No. 220 of 2026, making charges by type of piece and a worked bill.</li></ul>'
              '<p>Al-Mubarakiya has Kuwait City&apos;s best-known gold market. In a field survey there reported on 29 March 2026, traders described steady demand for gold bars and liras, short supply after heavy buying, and buyers turning to low making charge jewellery and coin-style pieces (<a href="https://timeskuwait.com/kuwait-gold-buyers-turn-to-jewelry-and-coins-amid-bullion-shortage" rel="noopener" target="_blank">Times Kuwait, citing Al-Rai</a>).</p>'
              '<h2>Kuwait gold prices reported by KUNA</h2>'
              '<p>Reported figures, dated, for comparison only. The Kuwait News Agency put 24 karat at KD 44.30 and 22 karat at KD 40.61 a gram on 28 December 2025 (<a href="https://www.arabtimesonline.com/news/kuwait-gold-hits-record-kd-4430-per-gram" rel="noopener" target="_blank">Arab Times</a>), and 24 karat at KD 49.35 and 22 karat at KD 45.24 on 25 January 2026 (<a href="https://www.arabtimesonline.com/news/gold-prices-in-kuwait-near-kd-50-per-gram" rel="noopener" target="_blank">Arab Times</a>). '
              'In both reports 22K is 91.7% of the 24K figure, the same ratio as the purity, so local per gram quotes follow the spot value in the table.</p>'
              '<h2>Is there VAT on gold in Kuwait?</h2>'
              '<p>Kuwait does not impose VAT on gold purchases, as the <a href="https://www.arabtimesonline.com/news/heres-how-to-identify-genuine-gold-jewelry-in-kuwait" rel="noopener" target="_blank">Arab Times</a> reported in April 2025. A shop price is the gold value plus the making charge and the shop&apos;s margin.</p>'
            + _GULF_LINKS)


def _omr_block():
    """Muscat rate table, Muttrah souq reports and VAT for /gold-price/omr/ (A32, 17 Dec, task 202612091326, A31 note 14 Dec)."""
    if not ref_has("OMR"):
        return ""
    return (_gulf_table("OMR", "omr-karat-table", "Muscat and across Oman", "The rial is pegged to the US dollar at 0.3845; a rial is 1,000 baisa, and the table rounds to two decimals.")
            + '<h2>How shops in Muttrah and Muscat quote gold</h2>'
              '<p>Traders in the Muttrah Souq quote the price of a gram of gold &quot;without workmanship&quot;, then add the making charge for the piece. Reported figures, dated, for comparison only: a Muttrah Souq shop owner told the <a href="https://www.omanobserver.om/article/1157120/oman/community/jewellery-traders-in-oman-affected-by-the-surge-in-gold-prices" rel="noopener" target="_blank">Oman Observer</a> on 3 August 2024 that this price had risen from about RO 22 a gram at the start of 2024 to RO 27, and on 23 April 2025 the paper reported 21 carat above RO 36.22 a gram, with Muttrah traders seeing many people selling old jewellery (<a href="https://www.omanobserver.om/article/1169522/oman/is-this-a-good-time-to-buy-or-sell-gold" rel="noopener" target="_blank">Oman Observer</a>).</p>'
              '<p>The Ministry of Commerce, Industry and Investment Promotion runs regular inspections to verify the authenticity and pricing of gold (<a href="https://www.omanobserver.om/article/1157138/business/economy/gold-sales-in-oman-drop-amid-external-factors" rel="noopener" target="_blank">Oman Observer, 3 August 2024</a>), and buyers are told to check the stamp showing the type and quality of a piece.</p>'
              '<ul><li><strong>Ask for the gold price per gram without workmanship</strong> and the making charge as separate figures, and compare the gold part with the table above for the same karat.</li>'
              '<li><strong>Check the stamp</strong> for the karat before you pay.</li>'
              '<li><strong>Ask whether VAT is included</strong> in the price quoted.</li></ul>'
              '<h2>VAT on gold in Oman</h2>'
              '<p>VAT has applied in Oman since 16 April 2021 at a standard rate of 5% (<a href="https://taxsummaries.pwc.com/oman/corporate/other-taxes" rel="noopener" target="_blank">PwC Worldwide Tax Summaries</a>, last reviewed 7 July 2026). '
              'The VAT Law (Royal Decree No. 121/2020) zero-rates the supply of investment gold, silver and platinum (<a href="https://cms.law/en/omn/legal-updates/the-introduction-of-vat-in-the-sultanate-of-oman-a-brief-legal-guide" rel="noopener" target="_blank">CMS legal guide, 3 June 2021</a>). Jewellery is not on that zero-rated list, so expect 5% VAT on a jewellery bill; ask the dealer whether a bar or coin is sold as investment gold. '
              'The zero-rated lists updated from 1 October 2026 cover food, medical and veterinary products and did not change the 5% rate (<a href="https://www.pwc.com/m1/en/tax/documents/2026/oman-vat-rate-update-tax-news-alert-october-2026.pdf" rel="noopener" target="_blank">PwC alert, October 2026</a>).</p>'
              '<p>Buying: shops may sell only stamped gold, must see your ID and must take payments of OMR 5,000 or more by card, cheque or transfer; see <a href="/guides/how-to-buy-gold-in-oman/">how to buy gold in Oman</a>.</p>'
              '<p>Taking gold abroad: Oman sets no gram limit, but gold, gemstones and cash worth OMR 6,000 or more in total must be declared to Oman Customs when you leave or arrive. See <a href="/guides/leaving-oman-with-gold/">leaving Oman with gold</a>.</p>'
            + _GULF_LINKS)


def _bhd_block():
    """Bahrain rate table, the MOIC block hallmark, VAT with the 99% investment gold test, and a labelled VAT example for /gold-price/bhd/ (A03, 17 Dec, task 202612150355)."""
    if not ref_has("BHD"):
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    m = lambda v: money_ref(v, "BHD")
    g21 = ref_karat_g(21) * 10
    marks = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in (
        ("Gold", "Kingdom of Bahrain logo", "916 (22 carat), 875 (21 carat), 750 (18 carat), 585 (14 carat)"),
        ("Silver", "Delmon head", "925, 830"),
        ("Platinum", "Camel", "950")))
    return (_gulf_table("BHD", "bhd-karat-table", "Bahrain", "The dinar is pegged to the US dollar at 0.376; a dinar is 1,000 fils, and the table rounds to two decimals.")
            + '<h2 id="bhd-hallmark">How gold is hallmarked in Bahrain</h2>'
              '<p>Jewellery in Bahrain is assayed and hallmarked by the Metals Assay Centre of the Ministry of Industry and Commerce. '
              'The gold hallmark is a block mark: the Kingdom of Bahrain logo plus the fineness in parts per thousand. Silver and platinum carry their own signs '
              '(<a href="https://moic.gov.bh/en/faq/23" rel="noopener" target="_blank">Ministry of Industry and Commerce FAQ</a>).</p>'
              '<div class="tbl-wrap"><table class="tbl"><caption>Bahrain hallmarks and the fineness numbers the ministry lists</caption>'
              '<thead><tr><th scope="col">Metal</th><th scope="col">Sign in the block mark</th><th scope="col">Fineness numbers</th></tr></thead>'
              f'<tbody>{marks}</tbody></table></div>'
              '<p>The same FAQ says assaying and hallmarking take 1 to 5 working days, and that a jeweller must give a receipt showing the hallmarked karat of each article and the total weight of the precious metal. '
              'The centre&apos;s <a href="https://moic.gov.bh/sites/default/files/2025-09/Customer%20Advice_Metals%20Assay%20Centre%20%202025_0.pdf" rel="noopener" target="_blank">customer advice note</a> says it does not accept pieces with an erased hallmark or imported jewellery without customs papers, and that fees are paid online, not in cash. '
              'In 2021 the ministry hallmarked more than 9.9 tonnes of precious metals and jewellery, 60% more than a year earlier, and tested more than 1,350,000 pieces, according to the Undersecretary for Domestic and Foreign Trade (<a href="https://www.newsofbahrain.com/business/78142.html" rel="noopener" target="_blank">News of Bahrain, 21 January 2022</a>).</p>'
              '<ul><li><strong>Look for the block mark</strong> with the Bahrain logo and a fineness number, and check that the number matches the karat you are charged for. '
              'Other countries&apos; marks are compared in <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a>.</li>'
              '<li><strong>Ask for the receipt the ministry requires,</strong> with the karat and the total gold weight, plus the gold rate and the making charge as separate lines.</li>'
              '<li><strong>Check the gold part of the bill</strong> against the table above for the same karat, or with the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</li></ul>'
              '<h2 id="bhd-vat">Is there VAT on gold in Bahrain?</h2>'
              '<p>Yes, on jewellery. Bahrain introduced VAT on 1 January 2019, and the standard rate is now 10% (<a href="https://taxsummaries.pwc.com/bahrain/corporate/other-taxes" rel="noopener" target="_blank">PwC Worldwide Tax Summaries</a>, last reviewed 26 July 2026). '
              'Investment gold, silver and platinum are zero rated only when the metal is at least 99% pure and tradeable on global bullion markets (<a href="https://assets.kpmg.com/content/dam/kpmg/bh/pdf/2021/09/kpmg-tax-alerts-tax-learnings-05092021.pdf" rel="noopener" target="_blank">KPMG Bahrain tax alert, September 2021</a>). '
              '21 and 22 carat jewellery is 875 and 916 parts per thousand gold, below that test, so expect the standard rate on a jewellery bill. Ask the dealer whether a bar or coin is sold as zero rated investment gold, and confirm the current rate with the National Bureau for Revenue.</p>'
              f'<p><strong>Example, not a quote:</strong> at the last reported price ({d}), 10 grams of 21K gold had a gold value of {m(g21)}. Ten percent VAT on that gold value alone is {m(g21 * 0.10)}, making {m(g21 * 1.10)} before the making charge and the shop&apos;s margin.</p>'
            + _GULF_LINKS)


def _sar_block():
    """Dated riyal figures per gram by karat and a worked Saudi jewellery bill, from the reference price (A41, 11 Dec, queue row 19)."""
    if not ref_has("SAR"):
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    m = lambda v: money_ref(v, "SAR")
    rows = "".join(f'<tr><th scope="row">{k}K ({mk})</th><td>{m(ref_karat_g(k))}</td><td>{m(ref_karat_g(k) * 10)}</td><td>{m(ref_karat_g(k) * OZT_G)}</td></tr>'
                   for k, mk in ((24, "999"), (22, "916"), (21, "875"), (18, "750")))
    r = REF_FX["rates"]["SAR"]
    sar = lambda v: f"SAR {v:,.2f}"
    g21 = ref_karat_g(21) * r
    gold, make = 20 * g21, 20 * 20.0
    vat = (gold + make) * 0.15
    return (f'<h2 id="sar-karat-table">Gold price per gram in Saudi riyals by karat</h2>'
            f'<p>These figures use the last reported spot price ({d}), converted at the fixed rate of 3.75 riyals to the dollar. They are the gold value only: a jeweller adds a making charge and 15% VAT, and a buyer of used gold pays less. The board above shows the same figures live.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Spot-based gold value in SAR at the last reported price</caption><thead><tr><th scope="col">Karat (mark)</th><th scope="col">Per gram</th><th scope="col">Per 10 grams</th><th scope="col">Per troy ounce</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2>How a Saudi jewellery bill is worked out</h2>'
            f'<p>Example figures only. For a 20 g 21K bracelet at the price above, with a making charge of SAR 20 per gram chosen for illustration:</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Example 21K bill in SAR (illustration, not a shop quote)</caption><thead><tr><th scope="col">Line</th><th scope="col">Working</th><th scope="col">Amount</th></tr></thead><tbody>'
            f'<tr><th scope="row">Gold value</th><td>20 g × {sar(g21)}</td><td>{sar(gold)}</td></tr>'
            f'<tr><th scope="row">Making charge</th><td>20 g × SAR 20.00</td><td>{sar(make)}</td></tr>'
            f'<tr><th scope="row">VAT at 15%</th><td>15% of gold and making charge</td><td>{sar(vat)}</td></tr>'
            f'<tr><th scope="row">Total</th><td></td><td>{sar(gold + make + vat)}</td></tr></tbody></table></div>'
            f'<p>Shops set their own making charges, so ask for the gold rate, the making charge and VAT as separate lines and compare them. The <a href="/guides/gold-making-charges-explained/">gold making charges guide</a> explains how they are quoted, '
            f'<a href="/guides/21k-gold-explained/">21K gold explained</a> covers the 875 mark, and the <a href="/gold-price/21k/">21K gold price</a> page shows 21K in every currency. '
            f'To compare a Saudi price with Dubai or your home country, use the <a href="/tools/dubai-vs-home-gold-price/">Dubai vs home calculator</a>.</p>')


def _thb_block():
    """Dated per baht weight figures for 96.5% gold and how a Gold Traders Association quote reads, for /gold-price/thb/ (A41, 11 Dec, queue row 26)."""
    if not ref_has("THB"):
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    m = lambda v: money_ref(v, "THB", 0)
    g965 = REF["oz"] / OZT_G * 0.965
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{w} g</td><td>{m(g965 * w)}</td></tr>'
                   for a, w in (("1 baht bar (96.5%)", 15.244), ("1 salung bar (a quarter baht)", 3.811), ("1 gram of 96.5% gold", 1)))
    return (f'<h2 id="thb-baht-table">Gold value per baht weight today</h2>'
            f'<p>At the last reported spot price ({d}), the gold in one baht weight of 96.5% gold was worth these amounts in Thai baht. They are the gold value only, before the local premium, the shop spread and any making charge.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Spot-based gold value of 96.5% gold in THB at the last reported price</caption><thead><tr><th scope="col">Unit</th><th scope="col">Weight</th><th scope="col">Gold value</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2>How to read a Gold Traders Association price</h2>'
            f'<p>Example figures only, from the announcement of 24 Aug 2026 at 09:02 Bangkok time as reported by <a href="https://en.thairath.co.th/money/investment/gold/2954785" rel="noopener" target="_blank">Thairath</a>, not today\'s price:</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold Traders Association prices per baht weight, 24 Aug 2026 (example, not today)</caption><thead><tr><th scope="col">96.5% gold</th><th scope="col">Shop buys at</th><th scope="col">Shop sells at</th></tr></thead><tbody>'
            f'<tr><th scope="row">Bar (15.244 g)</th><td>THB 71,300.00</td><td>THB 71,500.00</td></tr>'
            f'<tr><th scope="row">Ornament (per baht weight)</th><td>THB 69,872.44</td><td>THB 72,300.00</td></tr></tbody></table></div>'
            f'<p>On that day a bar cost THB 200 more to buy than a shop paid for it, while an ornament cost THB 2,427.56 more, before the making charge, which the published prices do not include. Ask for the association price, the making charge and the buyback price as separate figures, then compare the gold part with the table above. The <a href="/guides/gold-making-charges-explained/">gold making charges guide</a> explains how charges are quoted, and <a href="/guides/how-to-get-the-best-price-selling-gold-jewellery/">how to get the best price selling gold jewellery</a> covers selling back.</p>'
            f'<h2>Tax on gold in Thailand</h2>'
            f'<p>Thailand charges no import or export duty and no VAT on gold bullion (<a href="https://www.lbma.org.uk/publications/spotlight-on-thailand/chapter-2-introduction-and-regulations" rel="noopener" target="_blank">LBMA</a>). The Revenue Department exempts registered traders who sell gold of at least 96.5% that is not yet made into accessories (<a href="https://www.rd.go.th/fileadmin/user_upload/kormor/7_Jewel_Business.pdf" rel="noopener" target="_blank">Revenue Department</a>). On plain gold jewellery, 7% VAT applies only to the making charge and the price spread, so it adds about 0.2% to the price in the LBMA\'s worked example; studded jewellery and imported jewellery pay VAT on their full value. Confirm current rates before a large purchase. <a href="/guides/how-to-buy-gold-in-thailand/">How to buy gold in Thailand</a> sets out the Revenue Department notices behind these rules, what a shop\'s tax invoice for an ornament must show and the 2026 cap on online gold trades. For pure gold in every currency, see the <a href="/gold-price/24k/">24K gold price</a>, and for the nearest standard karat, the <a href="/gold-price/22k/">22K gold price</a>.</p>')


def _bajus_since():
    """Month and year the BAJUS history starts (the day after its first row took effect), e.g. "July 2026"; A35 14 Dec, so the BDT lede follows the record."""
    import json, datetime
    try:
        r0 = json.load(open(os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "bajus-history.json"), encoding="utf-8"))["rows"][0]
        d = datetime.date.fromisoformat(r0["effective"]) + datetime.timedelta(days=1)
        return d.strftime("%B %Y")
    except Exception:
        return None


def _bdt_today():
    """(per vori dict, per gram dict, date text, previous 22K per vori or None) for the BDT lede, from local-rates.json and bajus-history.json (A41, 11 Dec, queue row 17)."""
    import json, datetime
    d0 = os.path.join(os.path.dirname(__file__), "..", "src", "static", "data")
    try:
        bd = json.load(open(os.path.join(d0, "local-rates.json"), encoding="utf-8"))["BD"]
        d = datetime.date.fromisoformat(bd["announced"])
        g = bd["gold"]
        assert all(k in g for k in ("22", "21", "18", "trad"))
    except Exception:
        return None
    vori = {k: round(g[k] * _VORI) for k in g}
    prev = None
    try:
        rows = json.load(open(os.path.join(d0, "bajus-history.json"), encoding="utf-8"))["rows"]
        if rows[-1]["effective"] == bd["announced"]:
            r = rows[-1]
            vori = {"22": r["k22"], "21": r["k21"], "18": r["k18"], "trad": r["trad"]}
            if len(rows) > 1:
                prev = rows[-2]["k22"]
    except Exception:
        pass
    return vori, g, f"{d.day} {d.strftime('%B %Y')}", prev


EXTRA = {"usd": _usd_block, "bdt": _bajus_block, "inr": lambda: _national_block("inr"), "pkr": lambda: _national_block("pkr"), "aed": lambda: _national_block("aed"), "try": lambda: _try_block() + _try_shops(), "cad": _cad_block, "aud": _aud_block, "sgd": _sgd_block, "myr": _myr_block, "egp": lambda: _national_block("egp") + _egp_block(), "ngn": _ngn_block, "php": _php_block, "idr": _idr_block, "lkr": _lkr_block, "hkd": _hkd_block, "sar": _sar_block, "thb": _thb_block, "jpy": _jpy_block, "chf": _chf_block, "eur": _eur_block, "dkk": _dkk_block, "kes": _kes_block, "mxn": _mxn_block, "qar": _qar_block, "kwd": _kwd_block, "omr": _omr_block, "bhd": _bhd_block}


UNITS = {"bdt": "gram and vori", "inr": "gram and 10 grams", "pkr": "tola and 10 grams", "npr": "tola and 10 grams",
         "lkr": "gram and sovereign (pawn)", "aed": "gram and tola", "sar": "gram", "hkd": "gram and tael", "thb": "gram and baht weight", "php": "gram", "idr": "gram",
         "usd": "ounce and gram", "cad": "gram and ounce", "aud": "gram and ounce", "gbp": "gram and ounce", "try": "gram and ounce", "nok": "gram and ounce", "sek": "gram and ounce", "eur": "gram and ounce", "brl": "gram and ounce", "nzd": "gram and ounce", "chf": "gram and ounce"}


NAT_DESC = {
    "qar": "Gold rate in Doha and Qatar today per gram in riyals for 24K, 22K, 21K and 18K, dated, with the Doha Gold Souq, no VAT and how shops add workmanship.",
    "kwd": "Gold price in Kuwait today per gram in dinars for 24K, 22K, 21K and 18K, dated, with the Ministry of Commerce stamp, no VAT and dated KUNA prices.",
    "omr": "Gold rate in Muscat and Oman today per gram in rials for 24K, 22K, 21K and 18K, dated, with Muttrah Souq pricing and the 5% VAT on jewellery.",
    "usd": "Gold price today in the USA: live spot gold per troy ounce and per gram in US dollars for 24K, 22K, 18K, 14K and 10K, with US Mint coins and IRS tax rules.",
    "bdt": "Gold price in Bangladesh today: the dated BAJUS rate per vori (bhori) and gram for 22K, 21K, 18K and traditional gold, VAT included, with the live price.",
    "inr": "Gold rate in India today: the latest IBJA 22K (916) and 24K (999) rate per gram and per 10 grams, dated and sourced, with duty, GST and the live price.",
    "pkr": "Gold rate in Pakistan today: the dated sarafa association rate per tola, 10 grams and gram for 24K and 22K, with sales tax, karat maths and the live price.",
    "npr": "Gold price today in Nepal per tola, 10 grams and gram in rupees: the dated FENEGOSIDA rate, the live world price in NPR, tejabi gold and customs duty.",
    "try": "Gold rate today in Turkey: gram altın (24 ayar) and 22 ayar per gram in lira, dated, with the gold in a çeyrek, Darphane coin weights and VAT rules.",
    "cad": "Gold price in Canada today per gram and ounce in Canadian dollars for 24K, 18K, 14K and 10K, dated, with GST/HST rules, quality marks and the Maple Leaf.",
    "gbp": "Gold price today in the UK per gram in pounds for 24ct, 22ct, 18ct and 9ct, dated, with the LBMA price, VAT on jewellery and bullion, and UK hallmarks.",
    "zar": "Gold price in South Africa today per gram and ounce in rand for 24K, 22K, 18ct and 9ct, dated, with the Krugerrand, VAT rules on gold and a price graph.",
    "cny": "Gold price today in China per gram in yuan for 24K, 22K and 18K, dated, with the Shanghai Gold Benchmark Price, what 足金 means and VAT on exchange gold.",
    "chf": "Gold price today in Switzerland per gram and ounce in Swiss francs for 24K, 18K and 14K, dated, with 100 g and 1 kg bar values and a price graph.",
    "nzd": "Gold price today in New Zealand per gram in NZ dollars for 24K, 18ct, 14ct and 9ct, dated, with the GST rule for fine gold and jewellery and a price graph.",
    "aud": "Gold price in Australia today per gram and ounce in AUD for 24K, 18ct and 9ct, dated, with GST rules for bullion, jewellery and coins and a price graph.",
    "sgd": "Gold price in Singapore today per gram for 999 and 916 gold in SGD, live, with a price graph, GST on bullion and jewellery and how to check a quote.",
    "myr": "Harga emas hari ini: live gold price in Malaysia per gram for emas 999 and 916 in ringgit, with Kijang Emas sizes, SST status and gold bar import duty.",
    "egp": "Gold price today in Egypt per gram in pounds for 21, 24 and 18 karat, dated, with the gold pound (8 g of 21K), VAT on workmanship and a price graph.",
    "ngn": "Gold price in Nigeria today per gram in naira for 24K, 22K, 21K and 18K, dated, with how naira prices are set, the CBN gold purchase programme and VAT.",
    "php": "Gold rate today in the Philippines: the gold price per gram in pesos for 24K, 22K, 21K (Saudi gold), 18K and 14K, dated, with pawnshop and BSP buying rules.",
    "lkr": "Gold price in Sri Lanka today per pawn (8 g sovereign) and per gram in rupees for 24K, 22K, 21K and 18K, with a price graph and Sea Street rates.",
    "hkd": "Gold price in Hong Kong today per tael (37.429 g) and per gram in HKD for 24K chuk kam, 22K and 18K, with the gold marks and a price graph.",
    "idr": "Harga emas hari ini: live gold price in Indonesia per gram in rupiah, Antam Logam Mulia, VAT on jewellery under PMK 48/2023 and PPh 22 rules.",
    "sar": "Gold price in Saudi Arabia today per gram in riyals for 21K, 22K, 24K and 18K, dated, with 15% VAT, making charges and a worked jewellery bill.",
    "thb": "Gold price in Thailand today per baht weight (15.244 g bar) and per gram for 96.5% gold in baht, dated, with VAT rules and a price graph.",
    "jpy": "Gold price today in Japan per gram in yen for 24K (K24), 22K and 18K (K18), dated, with the price including 10% consumption tax and a price graph.",
    "mxn": "Gold price today in Mexico per gram in pesos for 24K, 18K, 14K and 10K, dated, with the gold value of a Centenario (37.5 g fine) and a price graph.",
    "sek": "Gold price today in Sweden per gram in kronor for 24K, 18K (750) and 14K (585), dated, with Swedish fineness stamps, VAT on gold and a price graph.",
    "brl": "Gold price today in Brazil per gram in reais for 24K and 18K (ouro 750), dated, with gold as a financial asset, IOF and what B3 trades now.",
    "nok": "Gold price today in Norway per gram in kroner for 24K, 18K (750) and 14K (585), dated, with Norwegian gold stamps, 25% VAT rules and a price graph.",
    "eur": "Gold price today in euros per gram for 24K, 18K (750) and 14K (585), dated, with the EU VAT exemption for investment gold, fineness marks and a price graph.",
    "aed": "Gold rate in Dubai today: the dated Dubai Gold and Jewellery Group rate per gram and tola for 24K, 22K, 21K and 18K, with VAT, making charges and live price.",
}


# Links between the eight head-term country pages (A32, 12 Dec, task 202612111733, CEO decision 22).
# Link text names the country and the unit or karat people there buy, so each link says what the page answers.
HEAD_PAGES = [("php", "Philippines", "per gram, 21K Saudi gold and 18K"), ("usd", "USA", "per ounce, gram and pennyweight"),
              ("sgd", "Singapore", "916 and 999 per gram"), ("try", "Turkey", "gram altın and çeyrek"),
              ("mxn", "Mexico", "per gram and the Centenario"), ("hkd", "Hong Kong", "per tael and chuk kam"),
              ("jpy", "Japan", "per gram with consumption tax"), ("egp", "Egypt", "21 karat and the gold pound")]


def _head_links(slug):
    if slug not in {s for s, *_ in HEAD_PAGES}:
        return ""
    items = "".join(f'<li><a href="/gold-price/{s}/">Gold rate today in {"the " if c in ("Philippines", "USA") else ""}{c}</a>: {u}</li>' for s, c, u in HEAD_PAGES if s != slug)
    return f'<h2>Gold rate today in other countries</h2><p>Each country page gives the dated gold value in the units and karats sold there, and how local shops price it.</p><ul>{items}</ul>'


# Links from each gold currency page to its silver page (A19, 14 Dec, task 202612111733 and A29 message 20261213T1724).
SILVER_LINKS = {"usd": ("the USA", "per ounce, gram and kilo"), "inr": ("India", "per gram, 10 grams and kilo"),
                "pkr": ("Pakistan", "per tola and 10 grams"), "php": ("the Philippines", "per gram"),
                "aed": ("the UAE", "per gram and kilo"), "gbp": ("the UK", "per gram, ounce and kilo"),
                "eur": ("euros", "per gram, ounce and kilo"), "sgd": ("Singapore", "per ounce and kilo")}


def _silver_link(slug, plural):
    if slug not in SILVER_LINKS:
        return ""
    place, units = SILVER_LINKS[slug]
    word = "rate" if slug in ("inr", "pkr", "aed") else "price"
    return (f'<p>Silver is priced the same way, from the world price per troy ounce. The <a href="/silver-price/{slug}/">silver {word} today in {place}</a> '
            f'gives the value of pure and sterling silver {units}{"" if slug == "eur" else " in " + plural}, with the date of every figure.</p>')


def seo_desc(slug, code, plural, h1):
    if slug == "php" and ref_has("PHP"):
        # Dated per gram figures first in the snippet (A41, 17 Dec, CEO decision 60, task 202612131732); refreshed at every build
        m = lambda k: money_ref(ref_karat_g(k), "PHP")
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: 24K gold {m(24)} a gram, 21K {m(21)}, 18K {m(18)}. "
                "Live gold rate today in pesos, with pawnshop and BSP rules.")
    if slug == "usd" and ref_has("USD"):
        # Dated per gram figures first in the snippet (A40, 17 Dec, CEO decision 60, prepared by A41 16 Dec, task 202612131732); refreshed at every build
        m = lambda k: money_ref(ref_karat_g(k), "USD")
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: 24K gold {m(24)} a gram, 14K {m(14)}, 10K {m(10)}. "
                "Live spot per gram and ounce in US dollars, and what local dealers pay.")
    if slug == "brl" and ref_has("BRL"):
        # Dated per gram figures first in the snippet (A33, 17 Dec, CEO decision 60, prepared by A41 16 Dec); refreshed at every build
        m = lambda k: money_ref(ref_karat_g(k), "BRL")
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: 24K gold {m(24)} a gram, 18K (ouro 750) {m(18)}. "
                "Live gold price today in reais, with IOF and how B3 trades gold now.")
    if slug == "hkd" and ref_has("HKD"):
        # Dated per gram and per tael figures first in the snippet (A41, 17 Dec, queue row 8; "gold price for today per gram" 5.8, "gold price in hong kong" 13.3); refreshed at every build
        m = lambda v: money_ref(v, "HKD")
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: 24K chuk kam gold {m(ref_karat_g(24))} a gram, {m(ref_karat_g(24) * 37.429)} a tael; 18K {m(ref_karat_g(18))} a gram. "
                "Live price per gram, tael and mace in Hong Kong dollars.")
    if slug == "lkr" and ref_has("LKR"):
        # Dated per pawn figures first in the snippet (A41, 17 Dec, queue row 6; "gold price graph in sri lanka" 6.7, "gold paum price in sri lanka", "gold price in sri lanka today" 23); refreshed at every build
        m = lambda v: money_ref(v, "LKR", 0)
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: 22K gold {m(ref_karat_g(22) * 8)} a pawn (8 g), 24K {m(ref_karat_g(24) * 8)}. "
                "Live price per pawn and gram in rupees, with a price graph to 5 years.")
    if slug == "sgd" and ref_has("SGD"):
        # Dated per gram figures first in the snippet (A41, 18 Dec, queue row 9; "gold rate today" 114 at 12.3, "14k gold price singapore" 47, "999 gold price singapore" 31); refreshed at every build
        m = lambda k: money_ref(ref_karat_g(k), "SGD")
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: 999 gold {m(24)} a gram, 916 {m(22)}, 14K (585) {m(14)}. "
                "Live gold price in Singapore dollars, with GST rules and buy-back checks.")
    if slug == "jpy" and ref_has("JPY"):
        # Dated per gram figures first in the snippet, before and with the 10% consumption tax (A41, 18 Dec, queue row 30; "gold price today" 95 at 6.8, "japanese gold price" 12, "gold price in japan" 9, "japan gold per gram"); refreshed at every build
        m = lambda v: money_ref(v, "JPY", 0)
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: 24K gold {m(ref_karat_g(24))} a gram, {m(ref_karat_g(24) * 1.1)} with 10% tax; 18K (K18) {m(ref_karat_g(18))}. "
                "Live gold price in Japan in yen, and how dealers set buy prices.")
    if slug == "egp" and ref_has("EGP"):
        # Dated 21K first in the snippet, then 24K and the gold pound (A41, 18 Dec, queue row 31; "gold prices egypt today" 13 at 8.2, "gold price egypt today" 3.6, "latest gold prices egypt today" 3.7, "gold rate today egypt" 2.0); refreshed at every build
        m = lambda v: money_ref(v, "EGP", 0)
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: 21K gold {m(ref_karat_g(21))} a gram, 24K {m(ref_karat_g(24))}, gold pound (8 g of 21K) {m(ref_karat_g(21) * 8)}. "
                "Live price in Egyptian pounds, with masna'eya and VAT rules.")
    if slug == "aud" and ref_has("AUD"):
        # Dated spot per ounce and per gram by karat first in the snippet (A41, 19 Dec, queue row 51; "gold spot price australia" 11 at 45.5, "gold price aud" 16, "australian gold price" 10, "australian dollar gold price" 10, "gold aud" 9); refreshed at every build
        m = lambda v: money_ref(v, "AUD")
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: gold spot {m(REF['oz'])} an ounce, 24K {m(ref_karat_g(24))} a gram, 18ct {m(ref_karat_g(18))}, 9ct {m(ref_karat_g(9))}. "
                "Live in Australian dollars, with GST rules.")
    if slug == "nzd" and ref_has("NZD"):
        # Dated ounce and per gram by carat first in the snippet (A41, 20 Dec, queue row 70; latest.json 20 Dec 16:51Z: 131 impressions at 50.9, 0 clicks, "how much is gold worth" 6, "gold value" 6, "18k gold per gram" 3 at 44.7); refreshed at every build
        m = lambda v: money_ref(v, "NZD")
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: gold {m(REF['oz'])} an ounce, 24K {m(ref_karat_g(24))} a gram, 18ct {m(ref_karat_g(18))}, 9ct {m(ref_karat_g(9))}. "
                "Live in NZ dollars, with GST rules for bullion and jewellery.")
    if slug == "zar" and ref_has("ZAR"):
        # Dated ounce (the gold in a Krugerrand) and per gram by carat first in the snippet (A41, 20 Dec, queue row 55; latest.json 20 Dec 16:51Z: 131 impressions at 49.2, 0 clicks, no query rows); refreshed at every build
        m = lambda v: money_ref(v, "ZAR")
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: gold {m(REF['oz'])} an ounce (the gold in a Krugerrand), 24K {m(ref_karat_g(24))} a gram, 18ct {m(ref_karat_g(18))}, 9ct {m(ref_karat_g(9))}. "
                "Live in rand, with VAT rules.")
    if slug == "gbp" and ref_has("GBP"):
        # Dated ounce and per gram by carat first in the snippet (A41, 19 Dec, queue row 52; latest.json 04:37Z: 306 impressions at 62.8, generic "gold price", "gold prices today", "gold price for today", "1 gram of 24k gold price today", "current gold price"); refreshed at every build
        m = lambda v: money_ref(v, "GBP")
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: gold {m(REF['oz'])} an ounce, 24ct {m(ref_karat_g(24))} a gram, 22ct {m(ref_karat_g(22))}, 18ct {m(ref_karat_g(18))}, 9ct {m(ref_karat_g(9))}. "
                "Live UK price in pounds, with VAT and hallmark rules.")
    if slug == "eur" and ref_has("EUR"):
        # Dated ounce and per gram by karat first in the snippet (A41, 19 Dec, queue row 50; latest.json 10:29Z: 241 impressions at 33.8, "euro gold" 15 at 24.5, "gold price today in euro" 11, "18k gold price per gram euro" 7 at 20.7, "24k gold price in euro" 5, "bir tam altın kaç euro" 4 at 9.0); refreshed at every build
        m = lambda v: money_ref(v, "EUR")
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: gold {m(REF['oz'])} an ounce, 24K {m(ref_karat_g(24))} a gram, 18K (750) {m(ref_karat_g(18))}, 14K (585) {m(ref_karat_g(14))}. "
                "Live in euros, with EU VAT rules for bars and coins.")
    if slug == "try" and ref_has("TRY"):
        # Dated gram altın, 22 ayar and çeyrek first in the snippet (A41, 18 Dec, queue row 28; "turkish gold prices" 7 at 14.4, "1 lira gold price" 4 at 9.5, "current gram gold price try" 2 at 7.0); refreshed at every build
        m = lambda v: money_ref(v, "TRY", 0)
        day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
        return (f"{day}: gram altın (24 ayar) {m(ref_karat_g(24))} a gram, 22 ayar {m(ref_karat_g(22))}, gold in a çeyrek {m(ref_karat_g(24) * 1.754 * 22 / 24)}. "
                "Live Turkish gold prices in lira, with coin weights and VAT.")
    if slug == "bdt" and _bdt_today():
        # Dated BAJUS 22 carat rate per vori first in the snippet (A41, 18 Dec, queue row 17; "22 carat gold price in bangladesh" 9 at 25.3, "bajus gold price", "bd gold price"); refreshed at every build from local-rates.json and bajus-history.json
        v, g, when, prev = _bdt_today()
        day = f"{when.split()[0]} {when.split()[1][:3]}"
        return (f"BAJUS rate from {day}: 22 carat gold Tk {v['22']:,} a vori, 21K Tk {v['21']:,}, 18K Tk {v['18']:,}, VAT included. "
                "Per gram, ana and the live world price in taka.")
    if slug == "inr" and national_rate("inr")[0] and {"24", "22"} <= set(national_rate("inr")[0].get("gold", {})):
        # Dated IBJA 24K and 22K per 10 g and 1 kg first in the snippet (A41, 18 Dec, queue row 13; "price of 1 kg gold in india" 3 at 8.7, "1 kg gold price in india" 3 at 12.0, "gold rate in india", "gold price in india"); refreshed at every build from local-rates.json
        e, when = national_rate("inr")
        g = e["gold"]
        day = f"{when.split()[0]} {when.split()[1][:3]}"
        return (f"IBJA rate {day}: 24K gold ₹{_inr(g['24'] * 10)} per 10 g, 22K (916) ₹{_inr(g['22'] * 10)}, 1 kg of 24K ₹{_inr(g['24'] * 1000)}. "
                "Before 3% GST and making charges, with the live price.")
    if slug in NAT_DESC:
        return NAT_DESC[slug]
    u = UNITS.get(slug, "gram and ounce")
    d = f"{h1}: live 24K, 22K, 21K and 18K gold price per {u} in {plural}, with a price history chart and the source of every figure."
    if len(d) > 158:
        d = f"{h1}: live 24K, 22K and 18K gold price per {u} in {code}, with a history chart and the source shown."
    if len(d) > 158:
        d = f"{h1}: live 24K, 22K and 18K price per {u} in {code}, with history and sources."
    return d


def price_page(slug, code, plural, title, h1, desc, paras, faqs):
    path = f"/gold-price/{slug}/"
    others = "".join(f'<a class="chip" href="/gold-price/{s}/">{c}</a>' for s, c, *_ in CUR_PAGES if s != slug)
    conv = ("The spot price is quoted in US dollars, so no exchange rate is needed: it is divided by 31.1034768 for the price per gram"
            if code == "USD" else
            f"It is converted to {plural} at the latest exchange rate from ExchangeRate-API, then divided by 31.1034768 for the price per gram")
    faqs = faqs + [(f"How is the gold price in {plural} worked out?",
                    f"Gold Tally International takes the spot price of gold in US dollars per troy ounce from xaus.com. {conv} "
                    "and multiplied by purity (0.9167 for 22K, 0.75 for 18K). Live figures load in your browser and show their update time. Any figure marked as an example is for illustration only."),
                   ("Do these prices include tax or making charges?", "No. They are spot-based prices: the international price converted to the currency, before any duty, tax, dealer premium or making charge.")]
    fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    lede = f"{desc} Spot-based figures, before tax and making charges."
    hero_extra = ""
    if slug == "inr":
        # Answer-first dated IBJA lede for "gold rate in India today" and "916 gold rate" (A41, 11 Dec, queue row 13)
        e, when = national_rate("inr")
        g = (e or {}).get("gold", {})
        if "24" in g and "22" in g:
            lede = (f"<strong>Gold rate in India today: the latest IBJA rate, for {when}, is ₹{_inr(g['24'])} per gram of 24K (999) gold "
                    f"and ₹{_inr(g['22'])} per gram of 22K (916), about ₹{_inr(g['24'] * 10)} and ₹{_inr(g['22'] * 10)} per 10 grams, before 3% GST and making charges. "
                    f"At that rate 1 kg of 24K gold is about ₹{_inr(g['24'] * 1000)}.</strong> "
                    "The <a href='#ibja-rate'>IBJA table</a> lists 18K and 14K too. The board below shows the live world price in rupees, which excludes import duty and so sits lower.")
            faqs = [(f"What is the 916 gold rate per gram in India today?",
                     f"The latest IBJA rate, for {when}, is ₹{_inr(g['22'])} per gram of 22K (916) gold, about ₹{_inr(g['22'] * 10)} per 10 grams, before 3% GST and making charges. "
                     "IBJA publishes new rates on each trading day, and a jeweller's own board rate can sit above it."),
                    ("What is the price of 1 kg gold in India today?",
                     f"At the latest IBJA 24K (999) rate, for {when}, 1 kg of gold is about ₹{_inr(g['24'] * 1000)}: the per gram rate of ₹{_inr(g['24'])} multiplied by 1,000, before 3% GST. "
                     "A dealer selling a 1 kg bar adds its own premium, so ask for a written quote that shows the rate, the premium and the GST separately.")] + faqs
            fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "aed":
        # Answer-first dated Dubai Gold and Jewellery Group lede for "gold rate in Dubai today" and per tola (A41, 11 Dec, queue row 15)
        e, when = national_rate("aed")
        g = (e or {}).get("gold", {})
        if all(k in g for k in ("24", "22", "21", "18")):
            m = lambda v: _money("AED", v)
            lede = (f"<strong>Gold rate in Dubai today: the latest Dubai Gold and Jewellery Group rate, for {when}, is {m(g['24'])} per gram of 24K, "
                    f"{m(g['22'])} of 22K, {m(g['21'])} of 21K and {m(g['18'])} of 18K, before 5% VAT and making charges. "
                    f"One tola (11.6638 g) of 22K is about {m(g['22'] * 11.6638)}.</strong> "
                    "The <a href='#national-rate'>rate table</a> gives every karat per tola. The board below shows the live world price in dirhams, which leaves out the shop margin, so it differs from the posted shop rate. "
                    "For 21K, widely sold across the Gulf, see the <a href='/gold-price/21k/'>21K gold price</a> in every currency.")
            faqs = [("What is the 22K gold rate in Dubai today?",
                     f"The latest Dubai Gold and Jewellery Group rate, for {when}, is {m(g['22'])} per gram of 22K gold, about {m(g['22'] * 11.6638)} per tola and {m(g['22'] * 10)} per 10 grams, "
                     "before 5% VAT and making charges. The group publishes new rates each day, and most Dubai jewellers display them. "
                     "The <a href='/guides/916-gold-rate-today/'>916 gold rate today</a> page compares the Dubai 22K rate with the world value of the gold in it."),
                    ("What is the 24K gold rate per tola in Dubai?",
                     f"At the {when} rate of {m(g['24'])} per gram, one tola (11.6638 g) of 24K gold is about {m(g['24'] * 11.6638)}, and a ten tola bar (116.64 g) about {m(g['24'] * 116.638)}, "
                     "before any dealer premium. Investment bars of 99% purity or more are zero rated for VAT.")] + [f for f in faqs if f[0] != "What is the 22K gold rate in Dubai today?"]
            fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "bdt":
        # Answer-first dated BAJUS lede for "gold price in Bangladesh today", "BAJUS gold price today" and "22 carat gold price per vori" (A41, 11 Dec, queue row 17)
        t = _bdt_today()
        if t:
            v, g, when, prev = t
            chg = ""
            if prev and prev != v["22"]:
                chg = f" The 22K rate {'fell' if v['22'] < prev else 'rose'} by Tk {abs(v['22'] - prev):,} per vori from the previous BAJUS rate of Tk {prev:,}."
            lede = (f"<strong>Gold price in Bangladesh today: the BAJUS rate in force from {when} is Tk {v['22']:,} per vori (bhori) of 22K gold, "
                    f"Tk {v['21']:,} of 21K, Tk {v['18']:,} of 18K and Tk {v['trad']:,} of traditional gold, VAT included, before making charges. "
                    f"Per gram, 22K is Tk {g['22']:,}.</strong>{chg} "
                    "The <a href='#bajus-rate'>BAJUS table</a> lists every grade per vori and per gram, and the <a href='/guides/bajus-gold-price-history/'>BAJUS gold price history</a> lists every change" + (f" since {_bajus_since()}" if _bajus_since() else "") + ". "
                    "The board below shows the live world price in taka, which leaves out VAT and the local premium, so it differs from the BAJUS rate.")
            faqs = [("What is the BAJUS gold price today?",
                     f"The BAJUS rate in force from {when} is Tk {v['22']:,} per vori of 22K gold (Tk {g['22']:,} per gram), Tk {v['21']:,} of 21K, Tk {v['18']:,} of 18K and Tk {v['trad']:,} of traditional gold, VAT included. "
                     "BAJUS can change rates at short notice, so confirm the current figure on bajus.org before you buy."),
                    ("What is the 22 carat gold price per vori in Bangladesh?",
                     f"Tk {v['22']:,} per vori (11.664 g) under the BAJUS rate in force from {when}, VAT included. Half a vori (8 ana) is about Tk {round(v['22'] / 2):,} and one ana about Tk {round(v['22'] / 16):,}, before making charges. "
                     "For 22K in other currencies, see the <a href='/gold-price/22k/'>22K gold price</a>.")] + [f for f in faqs if f[0] != "What is the BAJUS gold price today?"]
            fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "pkr":
        # Answer-first dated sarafa lede for "gold rate in Pakistan today" and "tola rate" (A41, 11 Dec, queue row 18).
        # A32, 14 Dec (task 202612111600): works when only the 24K rate is stored; 22K is then calculated at 22/24 and labelled so.
        e, when = national_rate("pkr")
        g = (e or {}).get("gold", {})
        if "24" in g:
            m = lambda v: _money("Rs", v)
            T = 11.6638
            g22 = g.get("22") or g["24"] * 22 / 24
            c22 = "" if "22" in g else " (calculated from the 24K rate)"
            # A33, 17 Dec (task 202612171133): "today gold rate in pakistan per tola" 86 at 9.7, 0 clicks: per tola figure in the first words, and a per tola table by karat in the hero, above the world price board.
            lede = (f"<strong>Today's gold rate in Pakistan per tola is {m(g['24'] * T)} for 24K and about {m(g22 * T)} for 22K{c22}, "
                    f"from the All Pakistan Sarafa Gems and Jewellers Association rate for {when}, before making charges and the 3% sales tax on jewellery.</strong> "
                    f"That is {m(g['24'])} per gram of 24K. 21K is about {m(g['24'] * 0.875 * T)} and 18K about {m(g['24'] * 0.75 * T)} per tola, calculated from the 24K rate. "
                    "22K is the 916 grade (<a href='/guides/what-is-916-gold/'>what 916 gold means</a>). "
                    "The board below shows the live world price in rupees, which leaves out local premiums, so it differs from the sarafa rate.")
            _rows = [("24K", g["24"], "")] + [(f"{k}K", g.get(k) or g["24"] * f, "" if k in g else " *") for k, f in (("22", 22 / 24), ("21", 0.875), ("18", 0.75))]
            hero_extra = ('<div class="tbl-wrap" style="margin-top:16px"><table class="tbl"><caption>Gold rate per tola in Pakistan, ' + when + '</caption>'
                          '<thead><tr><th scope="col">Karat</th><th scope="col">Per tola (11.66 g)</th><th scope="col">Per 10 grams</th><th scope="col">Per gram</th></tr></thead><tbody>'
                          + "".join(f'<tr><th scope="row">{k}{star}</th><td>{m(v * T)}</td><td>{m(v * 10)}</td><td>{m(v)}</td></tr>' for k, v, star in _rows)
                          + '</tbody></table></div>'
                          + ('<p style="margin:8px 0 0;font-size:.9em">* Calculated from the association\'s 24K rate by purity; not an announced rate. Before making charges and sales tax. '
                             'Details in the <a href="#national-rate">sarafa rate table</a>.</p>'))
            faqs = [("What is the gold rate per tola in Pakistan today?",
                     f"The latest All Pakistan Sarafa Gems and Jewellers Association rate, for {when}, works out to about {m(g['24'] * T)} per tola of 24K gold ({m(g['24'])} per gram) and {m(g22 * T)} per tola of 22K{c22}. "
                     f"21K is about {m(g['24'] * 0.875 * T)} and 18K about {m(g['24'] * 0.75 * T)} per tola, calculated at 87.5% and 75% of the 24K rate. "
                     "The association announces new rates on most trading days, so confirm the current figure with your jeweller or a national newspaper."),
                    ("What is the 10 gram gold rate in Pakistan?",
                     f"At the {when} sarafa rate, 10 grams of 24K gold is {m(g['24'] * 10)} and 10 grams of 22K is about {m(g22 * 10)}{c22}, before making charges and the 3% sales tax on locally made jewellery."),
                    ("Why does the gold rate in Pakistan sometimes fall when the world price rises?",
                     "The sarafa rate is announced by the All Pakistan Sarafa Gems and Jewellers Association, not calculated live from the world price, so the two can move apart on a given day. "
                     "The Express Tribune reported the tola rate falling on days when spot gold rose, for example on 15 July and 5 August 2026, and put the August fall down to "
                     "<q>the usual lag with which global movements filter into Pakistan's bullion trade</q>: dealers adjust once a global move is clear. "
                     "Compare the sarafa rate over several days with the live board on this page, not one day at a time.")] + [f for f in faqs if f[0] != "What is the gold rate per tola in Pakistan today?"]
            fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "sar" and ref_has("SAR"):
        # Answer-first dated lede for "gold price in Saudi Arabia today" and 21K per gram (A41, 11 Dec, queue row 19)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "SAR")
        lede = (f"<strong>Gold price in Saudi Arabia today: at the last reported price ({d}), 21K gold was {m(ref_karat_g(21))} per gram, "
                f"22K {m(ref_karat_g(22))} and 24K {m(ref_karat_g(24))}, before 15% VAT and making charges.</strong> "
                "The board below updates live with the time of each price. The riyal is pegged at 3.75 to the US dollar, so these figures follow the dollar spot price; "
                "the <a href='#sar-karat-table'>karat table</a> gives 10 grams and ounces, and a worked jewellery bill shows what a shop adds.")
        faqs = [("What is the 21K gold price per gram in Saudi Arabia today?",
                 f"At the last reported price ({d}), 21K gold (875) was {m(ref_karat_g(21))} per gram and {m(ref_karat_g(21) * 10)} per 10 grams, the gold value only. "
                 "A jeweller adds a making charge and 15% VAT, so the shop price is higher. The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "try" and ref_has("TRY"):
        # Answer-first dated lede for "gold rate today" and "turkish gold prices" (A41, 11 Dec, queue row 28, CEO decision 22)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "TRY")
        cq = 1.754 * 22 / 24
        ct = 7.016 * 22 / 24
        lede = (f"<strong>Turkish gold prices today: at the last reported price ({d}), gram altın (24 ayar) was {m(ref_karat_g(24))} per gram "
                f"and 22 ayar, the purity also called 916 gold, {m(ref_karat_g(22))} per gram, so the gold in a çeyrek ziynet ({cq:.3f} g pure) was worth about {m(ref_karat_g(24) * cq)} "
                f"and in a tam (1 lira, Ata) ziynet ({ct:.3f} g pure) about {m(ref_karat_g(24) * ct)}.</strong> "
                "These are gold values before the jeweller's margin and işçilik. The board below updates live with the time of each price; "
                "Kapalıçarşı shops post their own buying and selling prices, so compare any quote with these figures. "
                "The <a href='#try-coin-table'>coin table</a> gives every Cumhuriyet coin, and the <a href='/gold-price/22k/'>22K gold price</a> page shows 22 ayar in other currencies.")
        faqs = [("What is the gold rate today in Turkey per gram?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24 ayar (gram altın), {m(ref_karat_g(22))} of 22 ayar, "
                 f"{m(ref_karat_g(18))} of 18 ayar and {m(ref_karat_g(14))} of 14 ayar. These are spot-based figures. Jewellers sell above them and buy back below them. "
                 "The board on this page shows the live figure."),
                ("What is the 916 gold rate today in Turkey?",
                 f"916 gold is 22 ayar: 22 parts of 24 are gold, which is 916 parts per 1,000, the number stamped on the piece in South Asia and the Gulf. "
                 f"At the last reported price ({d}), 916 gold was worth {m(ref_karat_g(22))} per gram, {m(ref_karat_g(22) * 10)} per 10 grams and {m(ref_karat_g(22) * 11.6638)} per tola, "
                 "the gold value before işçilik and the jeweller's margin. The çeyrek and tam Cumhuriyet coins are 22 ayar too. "
                 "<a href='/guides/what-is-916-gold/'>What 916 gold means</a> explains the mark, and the <a href='/guides/916-gold-rate-today/'>916 gold rate today</a> page sets the 22K rates posted in Dubai, Saudi Arabia and Kerala against the world value of the gold."),
                ("What is a 1 lira (tam) gold coin worth today?",
                 f"The tam or birlik Cumhuriyet coin, also called the 1 lira or Ata coin, is 22 ayar. Darphane gives the ziynet version a weight of 7.016 g, which holds {ct:.3f} g of pure gold, "
                 f"worth about {m(ref_karat_g(24) * ct)} at the last reported price ({d}). The heavier sikke version weighs 7.216 g ({7.216 * 22 / 24:.3f} g pure), about {m(ref_karat_g(24) * 7.216 * 22 / 24)}. "
                 "Jewellers sell coins above their gold value and buy them back below it, so compare a quote with these figures; the <a href='#try-coin-table'>coin table</a> lists every Cumhuriyet coin."),
                ("Why is the gold price on TV lower than at the jeweller in Turkey?",
                 "News channels show the price of pure gold without işçilik, while a jeweller's price includes workmanship and its margin, and each region sets its own board. "
                 "In March 2026 the chair of the Istanbul Jewellers Chamber said the per gram gap between the screen price and the bazaar price can reach 300 to 400 lira."),
                ("Can I pay cash for gold in Turkey?",
                 "Only for smaller amounts. As reported by Karar in March 2026, from 1 April 2026 gold deals above 30,000 lira must be paid by bank card, credit card or bank transfer instead of cash, under the jewellery trade tracking system (KMTS) of the Ministry of Treasury and Finance.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "thb" and ref_has("THB"):
        # Answer-first dated lede for "gold price in Thailand today" per baht weight (A41, 11 Dec, queue row 26)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        g965 = REF["oz"] / OZT_G * 0.965
        m = lambda v: money_ref(v, "THB", 0)
        lede = (f"<strong>Gold price in Thailand today: at the last reported spot price ({d}), the gold in a 1 baht bar of 96.5% gold (15.244 g) was worth about {m(g965 * 15.244)}, "
                f"and 1 gram of 96.5% gold about {m(g965)}.</strong> "
                "Thai shops quote the Gold Traders Association price per baht weight instead, which adds the local premium and the shop spread; "
                "the <a href='#thb-baht-table'>baht weight table</a> shows how to read it. The board below shows the live world price in baht with a price history chart.")
    if slug == "php" and ref_has("PHP"):
        # Answer-first dated lede for "gold rate today" and "gold price for today" in the Philippines (A41, 11 Dec, queue row 27, CEO decision 22)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "PHP")
        lede = (f"<strong>Gold rate today in the Philippines: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"21K (Saudi gold) {m(ref_karat_g(21))} and 18K {m(ref_karat_g(18))}, the gold value before the shop margin.</strong> "
                "The board below updates live with the time of each price, for 24K to 14K. Jewellers sell above these figures, and pawnshops lend or buy at a share of them, "
                "so compare any quote with the gold value of the same karat and weight. "
                "For Saudi gold in other currencies see the <a href='/gold-price/21k/'>21K gold price</a>, and for local jewellery the <a href='/gold-price/18k/'>18K gold price</a>.")
        faqs = [("What is the gold rate today in the Philippines per gram?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(21))} of 21K (Saudi gold), "
                 f"{m(ref_karat_g(18))} of 18K and {m(ref_karat_g(14))} of 14K. These are spot-based figures. A jeweller's selling price is higher, and a pawnshop appraisal or buyback offer is lower. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "mxn" and ref_has("MXN"):
        # Answer-first dated lede for "gold price for today" in Mexico, per gram and Centenario (A41, 11 Dec, queue row 29, CEO decision 22)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "MXN")
        lede = (f"<strong>Gold price today in Mexico: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"18K {m(ref_karat_g(18))}, 14K {m(ref_karat_g(14))} and 10K {m(ref_karat_g(10))}, so the 37.5 g of fine gold in a Centenario was worth about {m(ref_karat_g(24) * 37.5)}.</strong> "
                "These are gold values before any tax, the dealer's premium and making charges. The board below updates live with the time of each price; "
                "banks and coin dealers post their own buying and selling prices for the Centenario, so compare any quote with these figures. "
                "For jewellery karats in other currencies see the <a href='/gold-price/14k/'>14K gold price</a> and the <a href='/gold-price/10k/'>10K gold price</a>.")
        faqs = [("What is the gold price today in Mexico per gram?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(18))} of 18K, "
                 f"{m(ref_karat_g(14))} of 14K and {m(ref_karat_g(10))} of 10K. These are spot-based figures. Jewellers sell above them and buyers pay below them. "
                 "The board on this page shows the live figure."),
                ("What is a Centenario worth in gold today?",
                 f"A Centenario (50 pesos) weighs 41.667 g at 900 fineness and holds 37.5 g of fine gold, about 1.2057 troy ounces. At the last reported price ({d}) that gold was worth about {m(ref_karat_g(24) * 37.5)}. "
                 "Dealers sell the coin above its gold value and buy it back below it, so ask for both prices."),
                ("Where can I sell a Centenario in Mexico?",
                 "At a bank or dealer authorised by Banco de México to distribute the Centenario family, such as Banorte, BBVA México, Banregio, Banco Azteca or Casa de Moneda de México. "
                 "Each posts its own buying price, which sits below its selling price (on 1 June 2026 Citibanamex posted MXN 83,500 to buy and MXN 96,500 to sell, as reported by Infobae). "
                 "Take an official photo ID, expect to visit a branch, and ask more than one distributor on the same day.")] + [f for f in faqs if f[0] != "How much gold is in a Centenario?"]
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug in ("qar", "kwd", "omr", "bhd") and ref_has(code):
        # Answer-first dated lede for "gold price in Qatar/Kuwait/Oman today" and "gold rate in Doha/Muscat today" (A32, 17 Dec, task 202612091326, A31 note 14 Dec)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, code)
        head, tax = {"qar": ("Gold rate in Doha and across Qatar today", "Qatar has no VAT, so a shop adds only workmanship and its margin"),
                     "kwd": ("Gold price in Kuwait today", "Kuwait has no VAT on gold, so a shop adds only the making charge and its margin"),
                     "omr": ("Gold rate in Muscat and across Oman today", "A jeweller adds the making charge and 5% VAT"),
                     "bhd": ("Gold price in Bahrain today", "A jeweller adds the making charge and 10% VAT")}[slug]
        lede = (f"<strong>{head}: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"22K {m(ref_karat_g(22))} and 21K {m(ref_karat_g(21))}, the gold value before charges.</strong> "
                f"{tax}. The board below updates live with the time of each price, and the <a href='#{slug}-karat-table'>karat table</a> gives 10 grams and ounces.")
        faqs = [(f"What is the gold price per gram in {dict(qar='Qatar', kwd='Kuwait', omr='Oman', bhd='Bahrain')[slug]} today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(21))} of 21K and {m(ref_karat_g(18))} of 18K, before {'VAT and ' if slug in ('omr', 'bhd') else ''}making charges. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "sgd" and ref_has("SGD"):
        # Answer-first dated lede for "gold price today in Singapore", 916 and 999 per gram (A32, 13 Dec, queue row 9, CEO decisions 22 and 35)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "SGD")
        lede = (f"<strong>Gold price today in Singapore: at the last reported price ({d}), 999 gold (24K) was {m(ref_karat_g(24))}, "
                f"916 gold (22K) {m(ref_karat_g(22))}, 750 gold (18K) {m(ref_karat_g(18))} and 585 gold (14K) {m(ref_karat_g(14))} per gram, the gold value before a jeweller's workmanship charge and 9% GST on jewellery.</strong> "
                "Investment bars and listed coins are exempt from GST. The board below updates live with the time of each price; "
                "jewellers sell above these figures and buy back below them, so compare any quote per gram with the same karat. "
                "For other currencies see the <a href='/gold-price/22k/'>22K gold price</a> and the <a href='/gold-price/14k/'>14K gold price</a>; "
                "<a href='/guides/what-is-916-gold/'>what 916 gold means</a> explains the stamp, and for Malaysia see the <a href='/gold-price/myr/'>harga emas page</a>.")
        faqs = [("What is the gold price today in Singapore per gram?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 999 (24K) gold, {m(ref_karat_g(22))} of 916 (22K), "
                 f"{m(ref_karat_g(18))} of 750 (18K) and {m(ref_karat_g(14))} of 585 (14K). These are spot-based figures before GST and workmanship. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "lkr" and ref_has("LKR"):
        # Answer-first dated lede for "gold price in sri lanka today" and per pawn (A41, 17 Dec, queue row 6)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "LKR", 0)
        lede = (f"<strong>Gold price in Sri Lanka today: at the last reported price ({d}), one pawn (8 g sovereign) of 22K gold was worth about {m(ref_karat_g(22) * 8)} "
                f"and one pawn of 24K about {m(ref_karat_g(24) * 8)}, or {m(ref_karat_g(22))} and {m(ref_karat_g(24))} per gram.</strong> "
                "These are spot-based gold values before VAT, import taxes, the trader's margin and making charges, so a Sea Street rate is higher. "
                "The board below updates live with the time of each price, the <a href='#lkr-pawn-table'>pawn table</a> adds 21K and 18K, "
                "and the price graph shows the trend in rupees from 1 month to 5 years.")
        faqs = [("What is the price of one pawn of gold in Sri Lanka today?",
                 f"At the last reported price ({d}), the gold value of one pawn (8 g) was about {m(ref_karat_g(24) * 8)} for 24K, {m(ref_karat_g(22) * 8)} for 22K, "
                 f"{m(ref_karat_g(21) * 8)} for 21K and {m(ref_karat_g(18) * 8)} for 18K. These are spot-based figures; a shop's selling price is higher and its buying price lower. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "hkd" and ref_has("HKD"):
        # Answer-first dated lede for "gold price today in Hong Kong" per tael (A32, 13 Dec, queue row 8, CEO decisions 22 and 35)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "HKD")
        lede = (f"<strong>Gold price today in Hong Kong: at the last reported price ({d}), 24K (足金 chuk kam) gold was {m(ref_karat_g(24))} per gram, about {m(ref_karat_g(24) * 37.429)} per tael (37.429 g), "
                f"and 18K was {m(ref_karat_g(18))} per gram, {m(ref_karat_g(18) * 37.429)} per tael.</strong> "
                "These are gold values before the shop's spread and workmanship charge; Hong Kong charges no VAT or sales tax on gold. "
                "The board below updates live with the time of each price, and the <a href='#hkd-tael-table'>tael table</a> gives 22K, 21K and the mace. "
                "A shop sells above these figures and buys below them, so compare any quote per tael with the same karat.")
        faqs = [("What is the gold price per tael in Hong Kong today?",
                 f"At the last reported price ({d}), the gold value of one tael (37.429 g) was about {m(ref_karat_g(24) * 37.429)} for 24K chuk kam, "
                 f"{m(ref_karat_g(22) * 37.429)} for 22K and {m(ref_karat_g(18) * 37.429)} for 18K. A shop's selling price is higher and its buying price lower. "
                 "The board on this page shows the live figure."),
                ("How many grams is a mace of gold in Hong Kong?",
                 "3.7429 grams. A mace (tsin) is one tenth of the 37.429 g gold tael, and a candareen (fan) is one tenth of a mace, 0.37429 g.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "jpy" and ref_has("JPY"):
        # Answer-first dated lede for "gold price for today" and "22k gold price in japan", per gram with the consumption tax (A41, 11 Dec, queue row 30, CEO decision 22)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "JPY", 0)
        lede = (f"<strong>Gold price today in Japan: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"22K {m(ref_karat_g(22))} and 18K (K18) {m(ref_karat_g(18))}, the gold value before the 10% consumption tax.</strong> "
                f"With the tax added, 24K comes to about {m(ref_karat_g(24) * 1.1)} per gram, which is how Japanese dealers usually show a retail price. "
                "The board below updates live with the time of each price. Dealers sell above the gold value and buy below it, so compare any quote with the same karat and weight. "
                "For the same karats in other currencies see the <a href='/gold-price/22k/'>22K gold price</a> and the <a href='/gold-price/18k/'>18K gold price</a>.")
        faqs = [("What is the 22K gold price in Japan today?",
                 f"At the last reported price ({d}), the gold value of 22K was {m(ref_karat_g(22))} per gram before tax, or about {m(ref_karat_g(22) * 1.1)} with the 10% consumption tax. "
                 f"24K was {m(ref_karat_g(24))} and 18K {m(ref_karat_g(18))} per gram before tax. These are spot-based figures; a dealer's selling price is higher and its buying price lower. "
                 "The board on this page shows the live figure."),
                ("Does the gold price in Japan include consumption tax?",
                 f"Retail prices from Japanese dealers usually include the 10% consumption tax. The figures on this page are before tax, so multiply by 1.1 to compare: at the last reported price ({d}), "
                 f"24K was {m(ref_karat_g(24))} per gram before tax and about {m(ref_karat_g(24) * 1.1)} with it."),
                ("How big is the gap between buying and selling gold in Japan?",
                 "Dealers post a retail and a buying price per gram each day. On 2 October 2026 Tanaka Kikinzoku's were ¥23,482 and ¥23,126 per gram, tax included, a gap of about 1.5%; coins and small bars cost more in fees and premiums (LIMO, 7 October 2026). Ask for both prices on the day you deal."),
                ("Do I need ID to sell gold in Japan?",
                 "Expect to show it. A business that pays more than ¥2,000,000 for gold bullion or coins must file a payment record with the tax office (National Tax Agency), so it records your name, address and identity for such sales.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "aud" and ref_has("AUD"):
        # Answer-first dated lede for "gold price today in Australia" and per gram by karat (A41, 12 Dec, most-impressions page, queue row 51)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "AUD")
        lede = (f"<strong>Gold spot price in Australia today: at the last reported price ({d}), one troy ounce of pure gold was {m(REF['oz'])}, "
                f"24K gold {m(ref_karat_g(24))} per gram, 18ct {m(ref_karat_g(18))}, 14ct {m(ref_karat_g(14))} and 9ct {m(ref_karat_g(9))}, the gold value before the dealer's margin.</strong> "
                "The board below updates live with the time of each price, per gram, ounce and kilo. No GST applies to investment bullion of 99.5% or finer; jewellery prices include 10% GST. "
                "The spot price is the world price for gold traded now, converted to Australian dollars at the current exchange rate (<a href='/guides/gold-spot-price-explained/'>gold spot price explained</a>). "
                "For the same karats in other currencies see the <a href='/gold-price/9k/'>9ct gold price</a> and the <a href='/gold-price/18k/'>18K gold price</a>.")
        faqs = [("What is the gold price per gram in Australia today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(18))} of 18ct, "
                 f"{m(ref_karat_g(14))} of 14ct and {m(ref_karat_g(9))} of 9ct, and {m(REF['oz'])} per troy ounce of pure gold. These are spot-based figures. Dealers sell above them and buy back below them. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "cny" and ref_has("CNY"):
        # Answer-first dated lede for "gold price in China today" and "current gold price cny/gram" (A41, 13 Dec, most impressions without a row, queue row 73)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "CNY")
        lede = (f"<strong>Gold price today in China: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"22K {m(ref_karat_g(22))} and 18K (750) {m(ref_karat_g(18))}, and one troy ounce of pure gold {m(REF['oz'])}, the gold value before VAT and the shop's margin.</strong> "
                "The board below updates live with the time of each price. The Shanghai Gold Exchange sets its own yuan benchmark per gram twice each trading day, and shops price 足金 jewellery above the gold value, "
                "so compare any quote per gram with the matching row. For Hong Kong prices per tael see the <a href='/gold-price/hkd/'>gold price in Hong Kong</a>, "
                "and for pure gold in every currency the <a href='/gold-price/24k/'>24K gold price</a>.")
        faqs = [("What is the gold price per gram in China today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K and {m(ref_karat_g(18))} of 18K, "
                 f"and {m(REF['oz'])} per troy ounce of pure gold. These are spot-based figures before VAT. Shops sell above them and buy back below them. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "npr" and ref_has("NPR"):
        # Answer-first dated lede for "gold price in Nepal today" per tola (A41, 13 Dec, most impressions without a row, queue row 76)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "NPR")
        t, g10, g1 = m(ref_karat_g(24) * TOLA_G), m(ref_karat_g(24) * 10), m(ref_karat_g(24))
        lede = ("<strong>Gold price today in Nepal: the Federation of Nepal Gold and Silver Dealers' Association (FENEGOSIDA) set fine gold at Rs 245,100 per tola on 22 December 2026 "
                "(about Rs 210,134 per 10 grams and Rs 21,013 per gram), down Rs 3,000 from the day before, as reported by <a href='https://english.onlinekhabar.com/gold-price-drops-by-rs-3000-per-tola-silver-falls-by-rs-90.html' rel='noopener' target='_blank'>Onlinekhabar</a>.</strong> "
                f"The world price converted to rupees at the last reported price ({d}) was {t} per tola of 24K gold, {g10} per 10 grams and {g1} per gram. "
                "The federation's rate is higher because it includes customs duty, bank charges and the dealers' margin, and it changes each morning, so check the day's rate before you buy or sell. "
                "One tola is 11.664 grams; the <a href='/tools/gold-unit-converter/'>gold unit converter</a> and <a href='/guides/tola-to-grams/'>tola to grams</a> guide do the sums, and Indian prices are on the <a href='/gold-price/inr/'>gold price in India</a> page.")
        faqs = [("What is the gold price per tola in Nepal today?",
                 "The Federation of Nepal Gold and Silver Dealers' Association sets it each morning for fine (hallmark) and tejabi gold, and national newspapers report it. "
                 f"On 22 December 2026 fine gold was Rs 245,100 per tola (Onlinekhabar). The world price converted to rupees was {t} per tola at the last reported price ({d}); "
                 "the federation's rate is higher because it includes customs duty and dealer margins.")] + faqs[1:]
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "chf" and ref_has("CHF"):
        # Answer-first dated lede for "gold price today Switzerland" per gram by karat (A41, 13 Dec, most impressions without a row, queue row 80)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "CHF")
        lede = (f"<strong>Gold price today in Switzerland: at the last reported price ({d}), one troy ounce of pure gold was {m(REF['oz'])}, "
                f"24K gold {m(ref_karat_g(24))} per gram, 18K (750) {m(ref_karat_g(18))} and 14K (585) {m(ref_karat_g(14))}, the gold value before VAT and the dealer's margin.</strong> "
                f"At that price a 100 g bar of fine gold held {m(ref_karat_g(24) * 100)} of gold and a 1 kg bar {m(ref_karat_g(24) * 1000)}. "
                "The board below updates live with the time of each price, per gram, ounce and kilo. Dealers sell bars and coins above this value and buy them back below it. "
                "For a piece of jewellery or a watch case, weigh it, read the fineness stamp and use the <a href='/tools/gold-value-calculator/'>gold value calculator</a>; "
                "the same karats in other currencies are on the <a href='/gold-price/18k/'>18K gold price</a> and <a href='/gold-price/eur/'>gold price in euros</a> pages.")
        faqs = [("What is the gold price per gram in Switzerland today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(18))} of 18K "
                 f"and {m(ref_karat_g(14))} of 14K, and {m(REF['oz'])} per troy ounce of pure gold. These are spot-based figures before VAT and margins. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "nzd" and ref_has("NZD"):
        # Answer-first dated lede for "gold price today New Zealand", "18 carat gold price nz", "9ct gold price nz" (A41, 13 Dec, most impressions without a row, queue row 70)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "NZD")
        lede = (f"<strong>Gold price today in New Zealand: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"18ct (750) {m(ref_karat_g(18))}, 14ct (585) {m(ref_karat_g(14))} and 9ct (375) {m(ref_karat_g(9))}, and one troy ounce of pure gold {m(REF['oz'])}, the gold value before GST and the dealer's margin.</strong> "
                "The board below updates live with the time of each price, per gram, ounce and kilo. Gold of 99.5% or finer is GST exempt; jewellery from a GST registered seller carries 15% GST. "
                "Weigh a piece, read its carat stamp and multiply by the matching row, or use the <a href='/tools/gold-value-calculator/'>gold value calculator</a>. "
                "For the same carats in other currencies see the <a href='/gold-price/9k/'>9ct gold price</a> and the <a href='/gold-price/18k/'>18K gold price</a>.")
        faqs = [("What is the gold price per gram in New Zealand today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(18))} of 18ct, "
                 f"{m(ref_karat_g(14))} of 14ct and {m(ref_karat_g(9))} of 9ct, and {m(REF['oz'])} per troy ounce of pure gold. These are spot-based figures before GST. Dealers sell above them and buy back below them. "
                 "The board on this page shows the live figure."),
                ("What is 9ct gold worth per gram in New Zealand?",
                 f"9ct gold is 37.5% pure, so a gram holds 0.375 g of pure gold: {m(ref_karat_g(9))} at the last reported price ({d}). "
                 "A buyer pays less than this gold value; ask what percentage of it they offer.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "cad" and ref_has("CAD"):
        # Answer-first dated lede for "gold price today Canada" per gram by karat (A41, 13 Dec, most impressions without a row, queue row 63)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "CAD")
        lede = (f"<strong>Gold price today in Canada: at the last reported price ({d}), one troy ounce of pure gold was {m(REF['oz'])}, "
                f"24K gold {m(ref_karat_g(24))} per gram, 18K {m(ref_karat_g(18))}, 14K {m(ref_karat_g(14))} and 10K {m(ref_karat_g(10))}, the gold value before sales tax and the dealer's margin.</strong> "
                "The board below updates live with the time of each price, per gram, ounce and kilo. Bars and government coins of 99.5% or finer are generally exempt from GST/HST; jewellery is taxed at the provincial rate. "
                "Canadian jewellery is mostly 10K, 14K or 18K: see the <a href='/gold-price/10k/'>10K gold price</a> and the <a href='/gold-price/14k/'>14K gold price</a> in other currencies, or <a href='/guides/how-to-buy-gold-in-canada/'>how to buy gold in Canada</a>.")
        faqs = [("What is the gold price per gram in Canada today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(18))} of 18K, "
                 f"{m(ref_karat_g(14))} of 14K and {m(ref_karat_g(10))} of 10K, and {m(REF['oz'])} per troy ounce of pure gold. These are spot-based figures before GST/HST. Dealers sell above them and buy back below them. "
                 "The board on this page shows the live figure."),
                ("How much gold is in a 1 oz Gold Maple Leaf?",
                 f"One troy ounce (31.11 g) of 99.99% pure gold, so its gold value is the ounce price: {m(REF['oz'])} at the last reported price ({d}). "
                 "The $50 face value is its legal tender value only. Dealers sell the coin at a premium above its gold value and buy it back below the selling price. It meets the CRA purity test for GST/HST exempt precious metal.")] + [f for f in faqs if f[0] != "How pure is a Gold Maple Leaf coin?"]
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "zar" and ref_has("ZAR"):
        # Answer-first dated lede for "gold price today South Africa" per gram by karat (A41, 12 Dec, most-impressions page, queue row 55)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "ZAR")
        lede = (f"<strong>Gold price today in South Africa: at the last reported price ({d}), one troy ounce of pure gold was {m(REF['oz'])}, "
                f"24K gold {m(ref_karat_g(24))} per gram, 22K {m(ref_karat_g(22))}, 18ct {m(ref_karat_g(18))} and 9ct {m(ref_karat_g(9))}, the gold value before VAT and the dealer's margin.</strong> "
                "The board below updates live with the time of each price, per gram, ounce and kilo. 9ct and 18ct are the usual jewellery grades; a Krugerrand holds one troy ounce of pure gold. "
                "For the same karats in other currencies see the <a href='/gold-price/9k/'>9ct gold price</a> and the <a href='/gold-price/18k/'>18K gold price</a>, or work out a piece with the <a href='/tools/gold-value-calculator/'>gold value calculator</a>.")
        faqs = [("What is the gold price per gram in South Africa today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(18))} of 18ct, "
                 f"{m(ref_karat_g(14))} of 14ct and {m(ref_karat_g(9))} of 9ct, and {m(REF['oz'])} per troy ounce of pure gold. These are spot-based figures before VAT. Dealers sell above them and buy back below them. "
                 "The board on this page shows the live figure.")] + [
                ("How much gold is in a Krugerrand?",
                 f"One troy ounce (31.1035 g) of fine gold, in a 22K alloy coin weighing about 33.93 g. Its gold value was {m(REF['oz'])} at the last reported price ({d}), the ounce price on this page. "
                 "Dealers sell the coin above its gold value and buy it back below their selling price.") if q == "How much gold is in a Krugerrand?" else (q, a) for q, a in faqs]
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "brl" and ref_has("BRL"):
        # Answer-first dated lede for "gold price today Brazil" per gram (A41, 13 Dec, 755 impressions at 9.7 with 0 clicks, queue row 67)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "BRL")
        lede = (f"<strong>Gold price today in Brazil: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"18K (ouro 750) {m(ref_karat_g(18))} and one troy ounce of pure gold {m(REF['oz'])}, the gold value in reais before the dealer's margin.</strong> "
                "The board below updates live with the time of each price, for 24K to 9K and per ounce and kilo. Weigh a piece, find its karat and multiply to check any quote. "
                "For the same karats in other currencies see the <a href='/gold-price/18k/'>18K gold price</a> and the <a href='/gold-price/24k/'>24K gold price</a>.")
        faqs = [("What is the gold price per gram in Brazil today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(18))} of 18K (750) "
                 f"and {m(ref_karat_g(14))} of 14K (585). These are spot-based figures. Dealers sell above them and buy back below them. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "sek" and ref_has("SEK"):
        # Answer-first dated lede for "gold price today Sweden" per gram by karat (A41, 13 Dec, most impressions without a row, queue row 65)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "SEK")
        lede = (f"<strong>Gold price today in Sweden: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"18K (750) {m(ref_karat_g(18))} and 14K (585) {m(ref_karat_g(14))}, and one troy ounce of pure gold {m(REF['oz'])}, the gold value before VAT and the dealer's margin.</strong> "
                "The board below updates live with the time of each price, for 24K to 9K and per ounce and kilo. Swedish gold carries a fineness stamp such as 750 or 585, "
                "so weigh a piece and multiply by the matching row to check a quote. "
                "For the same karats in other currencies see the <a href='/gold-price/18k/'>18K gold price</a> and the <a href='/gold-price/14k/'>14K gold price</a>.")
        faqs = [("What is the gold price per gram in Sweden today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(18))} of 18K (750), "
                 f"{m(ref_karat_g(14))} of 14K (585) and {m(ref_karat_g(9))} of 9K (375). These are spot-based figures before VAT. Dealers sell above them and buy back below them. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "nok" and ref_has("NOK"):
        # Answer-first dated lede for "gold price today in Norway" and "gold rate today" (A41, 12 Dec, queue row 40)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "NOK")
        lede = (f"<strong>Gold price today in Norway: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"18K (750) {m(ref_karat_g(18))} and 14K (585) {m(ref_karat_g(14))}, the gold value before 25% VAT and the dealer's margin.</strong> "
                "The board below updates live with the time of each price, for 24K to 9K and per ounce and kilo. Norwegian jewellery is mostly stamped 585 or 750, "
                "so weigh a piece and multiply by the matching row to check a quote. "
                "For the same karats in other currencies see the <a href='/gold-price/14k/'>14K gold price</a> and the <a href='/gold-price/18k/'>18K gold price</a>.")
        faqs = [("What is the gold price per gram in Norway today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(18))} of 18K (750), "
                 f"{m(ref_karat_g(14))} of 14K (585) and {m(ref_karat_g(9))} of 9K (375). These are spot-based figures before VAT. Dealers sell above them and buy back below them. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "gbp" and ref_has("GBP"):
        # Answer-first dated lede for "gold price today UK" and per gram by carat (A41, 12 Dec, most-impressions page, queue row 52)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "GBP")
        lede = (f"<strong>Gold price today in the UK: at the last reported price ({d}), 24ct gold was {m(ref_karat_g(24))} per gram, "
                f"22ct (916) {m(ref_karat_g(22))}, 18ct (750) {m(ref_karat_g(18))} and 9ct (375) {m(ref_karat_g(9))}, and one troy ounce of pure gold {m(REF['oz'])}, the gold value before VAT and the dealer's margin.</strong> "
                "The board below updates live with the time of each price, per gram, ounce and kilo. Jewellery carries 20% VAT; investment bars and qualifying coins are VAT exempt. "
                "To check what a piece is, read its <a href='/guides/gold-hallmarks-explained/'>hallmark</a>; for 9ct in other currencies see the <a href='/gold-price/9k/'>9ct gold price</a>.")
        faqs = [("What is the gold price per gram in the UK today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24ct, {m(ref_karat_g(22))} of 22ct, {m(ref_karat_g(18))} of 18ct, "
                 f"{m(ref_karat_g(14))} of 14ct and {m(ref_karat_g(9))} of 9ct, and {m(REF['oz'])} per troy ounce of pure gold. These are spot-based figures before VAT. Dealers sell above them and buy back below them. "
                 "The board on this page shows the live figure.")] + [
                ("What is 9ct gold worth per gram?", f"9ct gold is 37.5% pure (hallmark 375), so a gram holds 0.375 g of pure gold: {m(ref_karat_g(9))} at the last reported price ({d}). "
                 "A buyer pays less than this gold value; ask what percentage of it they offer.") if q.startswith("What is 9ct") else (q, a) for q, a in faqs]
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "eur" and ref_has("EUR"):
        # Answer-first dated lede for "gold price today in euros" and per gram (A41, 12 Dec, random indexed page, queue row 50)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "EUR")
        lede = (f"<strong>Gold price today in euros: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"18K (750) {m(ref_karat_g(18))} and 14K (585) {m(ref_karat_g(14))}, and one troy ounce of pure gold {m(REF['oz'])}, the gold value before VAT and the dealer's margin.</strong> "
                "The board below updates live with the time of each price, for 24K to 9K and per ounce and kilo. Investment bars and qualifying coins are VAT exempt across the EU; jewellery is not. "
                "For the same karats in other currencies see the <a href='/gold-price/18k/'>18K gold price</a> and the <a href='/gold-price/14k/'>14K gold price</a>.")
        faqs = [("What is the gold price per gram in euros today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(18))} of 18K (750), "
                 f"{m(ref_karat_g(14))} of 14K (585) and {m(ref_karat_g(9))} of 9K (375). These are spot-based figures before VAT. Dealers sell above them and buy back below them. "
                 "The board on this page shows the live figure."),
                ("How much is a tam altın (Turkish 1 lira gold coin) in euros?",
                 f"A tam (Ata) ziynet coin weighs 7.016 g and a tam sikke 7.216 g, both 22 ayar (Darphane), so they hold {7.016 * 22 / 24:.3f} g and {7.216 * 22 / 24:.3f} g of pure gold. "
                 f"At the last reported price ({d}) that gold was worth about {m(ref_karat_g(24) * 7.016 * 22 / 24)} and {m(ref_karat_g(24) * 7.216 * 22 / 24)}. "
                 "Jewellers in Turkey and Europe sell above this gold value and buy below it; the <a href='/gold-price/try/'>Turkish gold prices</a> page has every coin weight and the lira price.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "ngn" and ref_has("NGN"):
        # Answer-first dated lede for "gold price in Nigeria today" and "price of gold per gram in naira" (A41, 12 Dec, queue row 43)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "NGN", 0)
        lede = (f"<strong>Gold price in Nigeria today: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"22K {m(ref_karat_g(22))}, 21K {m(ref_karat_g(21))} and 18K {m(ref_karat_g(18))}, the gold value before the dealer's margin and any workmanship charge.</strong> "
                f"One troy ounce of pure gold was about {m(ref_karat_g(24) * OZT_G)}. The board below updates live with the time of each price, for 24K to 9K and per ounce and kilo. "
                "No Nigerian body publishes a daily retail rate, so weigh a piece, find its karat in the table and compare any naira quote with that gold value. "
                "For the same karats in other currencies see the <a href='/gold-price/21k/'>21K gold price</a> and the <a href='/gold-price/18k/'>18K gold price</a>.")
        faqs = [("What is the price of 1 gram of gold in Nigeria today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(21))} of 21K "
                 f"and {m(ref_karat_g(18))} of 18K. These are spot-based figures. Jewellers sell above them and buyers pay below them, and the naira exchange rate moves them as much as the world price does. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "kes" and ref_has("KES"):
        # Answer-first dated lede for "price of gold in kenya today per gram" (A03, 16 Dec, task 202612150355; board note A40 15 Dec)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "KES", 0)
        lede = (f"<strong>Gold price in Kenya today: at the last reported price ({d}), 24K gold was {m(ref_karat_g(24))} per gram, "
                f"22K {m(ref_karat_g(22))}, 18K (750) {m(ref_karat_g(18))} and 14K (585) {m(ref_karat_g(14))}, and one troy ounce of pure gold {m(REF['oz'])}, the gold value before VAT and the dealer's margin.</strong> "
                "The board below updates live with the time of each price, for 24K to 9K and per ounce and kilo. A VAT registered seller adds 16% VAT, and a licensed dealer buys back below the gold value. "
                "Weigh a piece, find its karat in the table and compare any shilling quote with that figure; the same karats in other currencies are on the <a href='/gold-price/18k/'>18K gold price</a> and <a href='/gold-price/24k/'>24K gold price</a> pages.")
        faqs = [("What is the price of gold per gram in Kenya today?",
                 f"At the last reported price ({d}), the gold value was {m(ref_karat_g(24))} per gram of 24K, {m(ref_karat_g(22))} of 22K, {m(ref_karat_g(18))} of 18K "
                 f"and {m(ref_karat_g(14))} of 14K, and {m(REF['oz'])} per troy ounce of pure gold. These are spot-based figures before 16% VAT and margins. "
                 "The board on this page shows the live figure.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if slug == "egp" and ref_has("EGP"):
        # Answer-first dated lede for "gold price today egypt" (positions 4.2 to 5.7), 21 karat first (A41, 11 Dec, queue row 31, CEO decision 22)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        m = lambda v: money_ref(v, "EGP", 0)
        lede = (f"<strong>Gold price today in Egypt: at the last reported price ({d}), 21 karat gold was {m(ref_karat_g(21))} per gram, "
                f"24 karat {m(ref_karat_g(24))} and 18 karat {m(ref_karat_g(18))}, so the gold in one gold pound (8 g of 21 karat) was worth about {m(ref_karat_g(21) * 8)}.</strong> "
                "These are gold values before the workmanship charge (masna'eya), VAT on that charge and any coin premium. The board below updates live with the time of each price; "
                "Egyptian jewellers set their own buying and selling prices from the world price and the pound to dollar rate, so compare any quote with these figures. "
                "For the same karats in other currencies see the <a href='/gold-price/21k/'>21K gold price</a> and the <a href='/gold-price/18k/'>18K gold price</a>.")
        faqs = [("What is the 21 karat gold price in Egypt today?",
                 f"At the last reported price ({d}), the gold value of 21 karat was {m(ref_karat_g(21))} per gram, which is the 24 karat price ({m(ref_karat_g(24))}) multiplied by 0.875. "
                 "A jeweller's selling price adds masna'eya per gram and VAT on it, and its buying price is lower. The board on this page shows the live figure."),
                ("What is the price of a gold pound in Egypt today?",
                 f"An Egyptian gold pound (geneih dahab) weighs 8 grams of 21 karat gold and holds 7 grams of pure gold. At the last reported price ({d}) that gold was worth about {m(ref_karat_g(21) * 8)}. "
                 "Shops sell the coin above its gold value and buy it back below it, so ask for both prices.")] + [f for f in faqs if f[0] not in ("What is the 21 karat gold price in Egypt per gram?", "How much does an Egyptian gold pound weigh?")]
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    if code == "USD" and REF:
        # Answer-first dated lede for "gold price today in the USA" and "gold price for today" (A33, 11 Dec, task 202612101734)
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        lede = (f"<strong>Gold price today in the USA: at the last reported price ({d}), spot gold was {money_ref(REF['oz'])} per troy ounce, "
                f"so 24K gold was {money_ref(ref_karat_g(24))} per gram, 22K {money_ref(ref_karat_g(22))}, 14K {money_ref(ref_karat_g(14))} and 10K {money_ref(ref_karat_g(10))}.</strong> "
                f"Per pennyweight (1.555 g, a troy unit used in the US precious metals trade), 24K was {money_ref(REF['oz'] / 20)}, 14K {money_ref(ref_karat_g(14) * DWT_G)} and 10K {money_ref(ref_karat_g(10) * DWT_G)}. "
                "The board below updates live with the time of each price. These are spot-based figures, before sales tax, dealer premiums and making charges; "
                "<a href='#local-dealers'>what local dealers and pawn shops pay</a> is lower, and <a href='#us-sales-tax'>state sales tax on bullion</a> differs by state.")
        # Pennyweight answer for US buyers who quote per dwt (A32, 12 Dec, task 202612101734)
        faqs = [("What is gold worth per pennyweight today?",
                 f"One pennyweight (dwt) is 1/20 of a troy ounce, 1.55517 g. At the last reported price ({d}), the gold value per pennyweight was {money_ref(REF['oz'] / 20)} for 24K, "
                 f"{money_ref(ref_karat_g(18) * DWT_G)} for 18K, {money_ref(ref_karat_g(14) * DWT_G)} for 14K and {money_ref(ref_karat_g(10) * DWT_G)} for 10K. "
                 "A buyer quoting per pennyweight pays a share of these figures, so convert any per gram quote with the same factor before you compare.")] + faqs
        fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>{h1}</h1><p class="lede">{lede}</p>{hero_extra}</div><div class="art">{art.art_price()}</div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap" style="display:grid;gap:20px">{ui.board(True, code)}{ui.chart(code)}</div></section>
<section class="band band-cream2"><div class="wrap two"><div class="prose"><h2>Buying and selling gold in {plural}</h2>{"".join(f"<p>{p}</p>" for p in paras)}{EXTRA[slug]() if slug in EXTRA else ""}{_head_links(slug)}{_silver_link(slug, plural)}
<p>To price a piece of jewellery, use the <a href="/tools/jewellery-price-calculator/">jewellery price calculator</a>. To value gold you want to sell, use the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p></div>
<div><h2 style="margin-bottom:12px">Questions</h2>{fq}</div></div></section>
{{SRCBLOCK}}<section class="band"><div class="wrap">{city_block(code)}{{CGUIDES:{code}}}<div class="sec-head"><div><h2>Gold price in other currencies</h2><p>Or see <a href="/gold-price/">all 36 currencies</a> on one page.</p></div></div>
<div class="chipgrid">{others}</div>
<div class="sec-head mt2"><div><h2>Gold tools</h2></div></div>{tool_grid(lambda x: x, exclude="/gold-price/")}</div></section>'''
    body = body.replace("{SRCBLOCK}", _sources_block(body, code), 1)
    schema = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}]
    page(path, title, seo_desc(slug, code, plural, h1), body, schema=schema, crumbs=[("/gold-price/", "Gold price"), (None, code)], nav="price", priority="0.9")


for row in CUR_PAGES:
    price_page(*row)

slugs = ",".join(s for s, *_ in CUR_PAGES)
def _gp_today():
    """Answer-first sentence for /gold-price/ with the dated reference price (A41, 11 Dec). Empty if the reference is stale."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    return (f' At the last reported price ({d}), spot gold was {money_ref(REF["oz"])} per troy ounce, so 24K gold was {money_ref(ref_karat_g(24))} per gram'
            f' and 22K was {money_ref(ref_karat_g(22))} per gram. The board below updates live.')


GP_FAQ = [
    ("What is the gold rate today?", "The gold rate today is the spot price of one troy ounce of pure gold, converted to your currency and divided by 31.1034768 for the price per gram. The board at the top of this page shows it live for 24K to 9K, with the time of the last update."),
    ("What is today's 22K gold rate per gram?", "22K gold is 91.67% pure (916), so its rate per gram is the 24K rate multiplied by 0.9167. The board shows it live in your currency, and the <a href='/gold-price/22k/'>22K gold price</a> page lists it in all 36 currencies."),
    ("Why is the gold rate in my local shop different?", "Shops start from this spot-based price and add import duty, sales tax or VAT, their margin and, for jewellery, a making charge. When they buy gold back they pay less than spot. See <a href='/guides/gold-making-charges-explained/'>gold making charges explained</a>."),
]


page("/gold-price/", "Gold Price Today: Live Gold Rate per Gram in 36 Currencies", "Gold price today and gold rate today, live per gram, ounce and tola for 24K, 22K, 21K and 18K in 36 currencies, with the source and time of every update.",
     f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>Gold price today: live gold rate per gram, ounce and tola</h1><p class="lede"><strong>The gold price today is the spot price of one troy ounce (31.1035 g) of pure gold, shown live below per gram, ounce, tola and kilo for every karat from 24K to 9K.</strong>{_gp_today()} Change currency from the menu at the top of any page, or open your country's page in the table below.</p></div><div class="art">{art.art_price()}</div></div></section>
<section class="band" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap" style="display:grid;gap:20px">{ui.board(True)}{ui.chart()}</div></section>
<section class="band band-cream2"><div class="wrap"><div class="sec-head"><div><h2>Gold price today by country and currency</h2><p>Spot-based prices before tax, duty and making charges. Select a country for its own page with local units, karats and rules.</p></div><div class="stamp" data-stamp>{ref_stamp()}</div></div>
<div class="tbl-wrap"><table class="tbl"><caption class="sr">Gold price in 36 currencies</caption><thead><tr><th scope="col">Country and currency</th><th scope="col">24K per gram</th><th scope="col">22K per gram</th><th scope="col">24K per tola</th><th scope="col">Per troy ounce</th></tr></thead>
<tbody data-cur-table data-by-country data-pages="{slugs}" data-base="{{CURBASE}}" data-suffix="{{CURSUFFIX}}">{placeholder_rows(4, "/gold-price/", lambda c: [money_ref(ref_karat_g(24), c), money_ref(ref_karat_g(22), c), money_ref(ref_karat_g(24) * TOLA_G, c), money_ref(REF["oz"], c)], by_country=True)}</tbody></table></div></div></section>
<section class="band"><div class="wrap">{city_block()}</div></section>
<section class="band"><div class="wrap two"><div class="prose"><h2>How these prices are worked out</h2>
<p>The spot price of gold is quoted in US dollars per troy ounce. Gold Tally International converts it to each currency at the current exchange rate, divides by 31.1034768 for the price per gram, and multiplies by purity for each karat.</p>
<p><strong>Price per gram (karat) = spot per ounce × exchange rate ÷ 31.1034768 × purity.</strong></p>
<p>A tola is 11.6638 g and a kilo is 1,000 g. Retail prices in shops add duty, tax, dealer premiums and making charges, which differ by country. Read our <a href="/methodology/">methodology and data sources</a>.</p></div>
<div class="prose"><h2>Purity used for each karat</h2><div class="tbl-wrap"><table class="tbl"><thead><tr><th scope="col">Karat</th><th scope="col">Purity used</th><th scope="col">Hallmark</th></tr></thead><tbody>
<tr><th scope="row">24K</th><td>100% (sold as 99.9%)</td><td>999</td></tr><tr><th scope="row">22K</th><td>91.67%</td><td>916</td></tr><tr><th scope="row">21K</th><td>87.5%</td><td>875</td></tr><tr><th scope="row">18K</th><td>75%</td><td>750</td></tr><tr><th scope="row">14K</th><td>58.5%</td><td>585</td></tr><tr><th scope="row">10K</th><td>41.7%</td><td>417</td></tr><tr><th scope="row">9K</th><td>37.5%</td><td>375</td></tr></tbody></table></div></div></div></section>
<section class="band band-cream2"><div class="wrap two"><div class="prose"><h2>Where the spot price comes from</h2>
<p>No single body sets the gold price. Spot moves almost around the clock with trading in the London over-the-counter market and on COMEX in New York. The main published benchmark, the LBMA Gold Price, is set twice each London working day, at 10:30 and 15:00 UK time, in US dollars per troy ounce (<a href="https://www.lbma.org.uk/prices-and-data/lbma-gold-price/lbma-gold-price" rel="noopener" target="_blank">LBMA</a>). <a href="/guides/gold-spot-price-explained/">Gold spot price explained</a> covers bid, ask and how quotes are built.</p>
<p>To see what a piece you own is worth at today's rate, enter its weight and karat in the <a href="/tools/gold-value-calculator/">gold value calculator</a>. For the Indian 22 carat rate per 10 grams, see the <a href="/gold-price/inr/">gold rate in India today</a>. For silver per gram, ounce and kilo in eight currencies, see the <a href="/silver-price/">silver price today</a>.</p>
<p>Local rates are also published in four other languages: the <a href="/bn/gold-price/bdt/" hreflang="bn">Bangla page for Bangladesh</a> (BAJUS rate per vori and gram), the <a href="/hi/gold-price/inr/" hreflang="hi">Hindi page for India</a> (IBJA rate per gram and 10 grams), the <a href="/ur/gold-price/pkr/" hreflang="ur">Urdu page for Pakistan</a> (rate per tola and gram), and Arabic pages for the <a href="/ar/gold-price/aed/" hreflang="ar">UAE</a>, <a href="/ar/gold-price/sar/" hreflang="ar">Saudi Arabia</a> and <a href="/ar/gold-price/egp/" hreflang="ar">Egypt</a>.</p></div>
<div><h2 style="margin-bottom:12px">Questions</h2><div class="faq">{"".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in GP_FAQ)}</div></div></div></section>''',
     schema=[{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
         {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in GP_FAQ]},
             {"@context": "https://schema.org", "@type": "WebApplication", "name": "Live Gold Price", "url": DOMAIN + "/gold-price/", "publisher": {"@id": DOMAIN + "/#org"},
              "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "isAccessibleForFree": True,
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": "Gold price per ounce, gram, kilo and tola in 36 currencies by karat."}],
     crumbs=[(None, "Gold price")], nav="price", priority="1.0")


KARAT_PAGES = [
    (24, "999", "99.9%", "24K Gold Price Today: 999 Gold Rate per Gram and Tola", "24K gold price today: 999 gold rate per gram, tola and ounce",
     "24K gold price per gram, per 10 grams, per tola and per ounce in 36 currencies, with the formula and a value calculator.",
     ["24K gold is pure gold, sold as 99.9% (999) or 99.99% (999.9) fine. It is the gold of bullion bars and coins, and of pure gold jewellery in parts of Asia and the Gulf.",
      "Because it is pure, the 24K price per gram is simply the spot price per troy ounce divided by 31.1034768, converted to your currency. Every other karat is priced from it.",
      "Pure gold is soft. It scratches and bends easily, which is why most jewellery uses an alloy."],
     [("Is 24K gold the same as 999 gold?", "Yes. 999 means 999 parts gold per 1,000. Investment bars are often 999.9."),
      ("What is the 24K gold price per 10 grams today?", "Multiply the 24K price per gram by 10. The table on this page shows the 24K price per 10 grams live in 36 currencies; for the Indian 999 rate set by IBJA, see the <a href='/gold-price/inr/'>gold rate in India today</a>."),
      ("Why is a shop's 24K rate higher than this price?", "This price is the gold value only. Dealers sell 24K bars and coins at a premium above it, jewellers add tax and a making charge, and buyers pay less than this price when they buy gold back."),
      ("Why is 24K gold not used for most jewellery?", "It is too soft for everyday wear. Alloys such as 22K and 18K are harder and hold stones more securely."),
      ("Why does a dealer pay less for 24K gold than it charges?", "A dealer sells above the spot price and buys back below it, and the gap is its spread. Each dealer sets its own, so ask for both the selling and the buy-back price per gram and compare them with the 24K value on this page.")]),
    (22, "916", "91.67%", "22K Gold Price Today: 22 Carat Gold Rate per Gram", "22K gold price today: 22 carat (916) gold rate per gram",
     "22K gold price per gram, per 10 grams, per tola and per ounce in 36 currencies, with a value calculator.",
     ["22K gold is 22 parts gold in 24, or 91.67% pure, and is hallmarked 916. It is the standard for bridal and everyday jewellery in India, Pakistan, Bangladesh and across the Gulf.",
      "The 22K price per gram is the 24K price multiplied by 0.9167. Retail prices add making charges and tax.",
      "22K keeps a deep yellow colour while being noticeably harder than pure gold."],
     [("What is 916 gold?", "22K gold: 916 parts gold per 1,000."),
      ("How do I work out the 22K price from the 24K price?", "Multiply the 24K price by 0.9167."),
      ("What is the 22 carat gold rate per 10 grams today?", "Multiply the 22K price per gram by 10. The table on this page shows the 22K price per 10 grams live in 36 currencies; for the Indian rate set by IBJA, see the <a href='/gold-price/inr/'>gold rate in India today</a>."),
      ("Why is a jeweller's 22K rate higher than this price?", "This price is the gold value only. A shop adds tax, its margin and a making charge per gram or per piece, and pays less than this price when it buys gold back."),
      ("How much is 1 tola of 22K gold?", "Multiply the 22K price per gram by 11.6638, the grams in one tola. The weights table on this page shows the value of 1 tola of 22K gold at the last reported price, and the table at the top shows it live in 36 currencies.")]),
    (21, "875", "87.5%", "21K Gold Price Today: Saudi Gold Rate per Gram and Tola", "21K gold price today: 875 Saudi gold per gram, tola and ounce",
     "21K gold price per gram, per tola and per ounce in 36 currencies, with a value calculator.",
     ["21K gold is 87.5% pure and is hallmarked 875. It is the most popular jewellery karat in Saudi Arabia and Egypt and is widely sold across the Gulf.",
      "The 21K price per gram is the 24K price multiplied by 0.875.",
      "In the Philippines and among Gulf workers' families, 21K pieces are often called Saudi gold."],
     [("What is 875 gold?", "21K gold: 875 parts gold per 1,000, or 87.5% pure. <a href='/guides/21k-gold-explained/'>21K gold explained</a> covers the 875 hallmark rules in Saudi Arabia and the UAE."),
      ("How much is 1 tola of 21K gold today?", "Multiply the 21K price per gram by 11.6638, the grams in one tola. The table on this page shows the 21K price per tola live in 36 currencies, before VAT and making charges."),
      ("Why is a Dubai 21K shop rate above 87.5% of the 24K rate?", "The Dubai Gold and Jewellery Group sets each karat's retail rate itself, and its published 21K rate can work out above 0.875 times its 24K rate (the section above shows the latest figures). Our table values 21K at exactly 87.5% of the world price, so it shows the gold content only."),
      ("Where is 21K gold most common?", "Saudi Arabia, Egypt, the wider Gulf and Bangladesh, where BAJUS publishes a 21K rate per vori. The <a href='/gold-price/sar/'>gold price in Saudi Arabia</a> and <a href='/gold-price/egp/'>gold price in Egypt</a> pages show 21K in local currency.")]),
    (18, "750", "75%", "18K Gold Price Per Gram Today: 18 Karat (750) Gold Rate", "18K gold price today: 18 karat (750) gold per gram, ounce and tola",
     "18K gold price per gram, per 10 grams and per ounce in 36 currencies, with a value calculator.",
     ["18K gold is 75% pure and hallmarked 750. It is the international standard for fine jewellery, watches and diamond settings.",
      "The 18K price per gram is the 24K price multiplied by 0.75.",
      "18K can be yellow, white or rose depending on the metals mixed with the gold."],
     [("What is 750 gold?", "18K gold: 75% pure."),
      ("What is the 18K gold price per gram today?", "Multiply the 24K price per gram by 0.75. The table on this page shows the 18K price per gram live in 36 currencies, and the section below it lists the latest 18K shop rates published in India, the UAE and Bangladesh."),
      ("Is 18K gold worth more than 14K gold?", "Per gram, yes. 18K holds 75% gold and 14K holds 58.5%, so a gram of 18K contains about 28% more gold (0.75 ÷ 0.585 = 1.28). <a href='/guides/18k-vs-14k-gold/'>18K vs 14K gold</a> compares price, colour and wear."),
      ("Is 18K white gold real gold?", "Yes. It is 75% gold alloyed with white metals and usually rhodium plated. <a href='/guides/white-gold-vs-yellow-gold/'>White gold vs yellow gold</a> explains the difference in price and care."),
      ("How much pure gold is in 10 grams of 18K gold?", "7.5 grams, because 18K is 75% gold. The rest is silver, copper or other metals, which a buyer does not pay for. The weights table on this page shows the pure gold and the value for common weights.")]),
    (14, "585", "58.5%", "14K Gold Price Today: Per Gram, Pennyweight and Ounce", "14K gold price today per gram, pennyweight and ounce",
     "14K gold price per gram, per pennyweight and per ounce in 36 currencies, with a value calculator.",
     ["14K gold is 58.5% pure and hallmarked 585. It is the most common jewellery karat in the United States and is widely used in Europe.",
      "The 14K price per gram is the 24K price multiplied by 0.585.",
      "14K is durable, which makes it a good choice for rings and chains worn every day."],
     [("What is 585 gold?", "14K gold: 58.5% pure."),
      ("How much is 14K gold per pennyweight today?", "Multiply the 14K price per gram by 1.5552, because one pennyweight (dwt) is 1.5552 grams. The section on this page shows the figure at the last reported price; convert other units with the <a href='/tools/gold-unit-converter/'>gold unit converter</a>."),
      ("Is 14K gold 58.3% or 58.5% gold?", "14 parts in 24 is 58.33%, and the international 14K fineness mark is 585 (58.5%). This page values 14K at 0.585 of the 24K price; the section above prices 585, 583.3 and the lowest finenesses US rules allow on a 14K stamp."),
      ("How much is a 14K gold chain worth?", "Multiply its weight in grams by the 14K price per gram. Our guide to <a href='/guides/how-much-is-a-14k-gold-chain-worth/'>how much a 14K gold chain is worth</a> explains what buyers deduct.")]),
    (10, "417", "41.7%", "10K Gold Price Today: 417 Gold per Gram, Pennyweight, Ounce", "10K gold price today: 417 gold per gram, pennyweight and ounce",
     "10K gold price per gram and per ounce in 36 currencies, with a value calculator.",
     ["10K gold is 10 parts gold in 24 (41.67%, rounded to 41.7%) and is hallmarked 417. It is common in class rings, chains and lower priced jewellery in the United States and Canada.",
      "The 10K price per gram is the 24K price multiplied by 0.417."],
     [("What is 10K gold worth per gram today?", "Multiply the 24K price per gram by 0.417. The table on this page shows the 10K price per gram live in 36 currencies, and the section below it gives the same value per pennyweight and per troy ounce in US and Canadian dollars."),
      ("Is 10K gold real gold?", "Yes. It is solid gold alloy containing 41.7% gold, not plated. US rules let it be sold as gold as long as the karat is stated, as in 10K or 10 Karat; <a href='/guides/10k-gold-worth/'>is 10k gold worth anything</a> explains the FTC wording and what buyers pay."),
      ("What is 417 gold?", "10K gold: 417 parts gold per 1,000.")]),
    (9, "375", "37.5%", "9ct Gold Price per Gram Today: 9K (375) in GBP, AUD, USD", "9ct gold price today: 9K (375) gold per gram, 10 grams and ounce",
     "9ct gold price per gram and per ounce in 36 currencies, with a value calculator.",
     ["9ct (9K) gold is 9 parts gold in 24, or 37.5% pure, and is hallmarked 375. It is a common jewellery grade in the United Kingdom, Ireland, Australia and New Zealand, where it is usually written 9ct.",
      "The 9K price per gram is the 24K price multiplied by 0.375. One gram of 9K gold contains the same gold as 0.375 g of pure gold; the rest is silver, copper and other metals, which buyers do not pay for.",
      "In the UK, gold items of 1 g or more must carry a hallmark before they are sold, and 375 is one of the legal fineness marks (<a href='https://www.gov.uk/government/publications/hallmarking-guidance-notes/hallmarking-is-the-law-guidance-summary' rel='noopener' target='_blank'>GOV.UK hallmarking guidance</a>). <a href='/guides/gold-hallmarks-explained/'>Gold stamps and hallmarks</a> explains every fineness number."],
     [("What is 9ct gold worth per gram today?", "Multiply the 24K price per gram by 0.375. The table on this page shows the 9K price per gram live in 36 currencies, and the section below it gives the value per gram, 10 grams and troy ounce in pounds, Australian dollars and US dollars."),
      ("What is 375 gold?", "9 carat gold: 375 parts gold per 1,000, or 37.5% pure. It is solid gold alloy, not plated."),
      ("How much will a buyer pay for 9ct gold?", "Each buyer sets its own offer below the gold value, to cover testing, refining and its margin. Work out the melt value with the calculator on this page, then ask each buyer what percentage of that value it pays. <a href='/guides/how-to-get-the-best-price-selling-gold-jewellery/'>Selling gold jewellery</a> lists the questions to ask."),
      ("Is 9ct gold worth less than 14K or 18K?", "Per gram, yes, because it holds less gold: 37.5% against 58.5% for 14K and 75% for 18K. A gram of 18K contains twice the gold of a gram of 9ct.")]),
]


def _k22_lede():
    """Answer-first dated sentence for /gold-price/22k/ (A41, 11 Dec). Empty if the reference is stale."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    g = ref_karat_g(22)
    return (f" At the last reported price ({d}), 22K gold was {money_ref(g)} per gram, {money_ref(g * 10)} per 10 grams and {money_ref(g * TOLA_G)} per tola,"
            f" from spot gold at {money_ref(REF['oz'])} per troy ounce. The table below updates live in 36 currencies.")


_K22_MARKETS = [("inr", "India", "/gold-price/inr/", "excludes 3% GST and making charges"),
                ("pkr", "Pakistan", "/gold-price/pkr/", "before sales tax and making charges"),
                ("aed", "United Arab Emirates", "/gold-price/aed/", "before 5% VAT and making charges")]


def _k22_local():
    """Published 22 carat shop rates by national jewellers' bodies, read from local-rates.json at build time (A41, 11 Dec)."""
    import json, datetime
    rows = []
    for slug, name, href, basis in _K22_MARKETS:
        e, when = national_rate(slug)
        if not e or "22" not in e.get("gold", {}):
            continue
        sym = _NATIONAL[slug]["sym"]
        ulab, uf = _NATIONAL[slug]["unit"]
        rows.append(f'<tr><th scope="row"><a href="{href}">{name}</a></th><td><a href="{e.get("source_url", "")}" rel="noopener" target="_blank">{e.get("body", _NATIONAL[slug]["short"])}</a>, {when}</td>'
                    f'<td>{_money(sym, e["gold"]["22"])}</td><td>{_money(sym, e["gold"]["22"] * uf)} {ulab.lower()}</td><td>{basis}</td></tr>')
    try:
        bd = json.load(open(os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "local-rates.json"), encoding="utf-8"))["BD"]
        d = datetime.date.fromisoformat(bd["announced"])
        v = bd["gold"]["22"]
        rows.append(f'<tr><th scope="row"><a href="/gold-price/bdt/">Bangladesh</a></th><td><a href="{bd.get("source_url", "")}" rel="noopener" target="_blank">{bd["body"]}</a>, {d.day} {d.strftime("%B %Y")}</td>'
                    f'<td>Tk {v:,}</td><td>Tk {round(v * _VORI):,} per vori</td><td>VAT included, before making charges</td></tr>')
    except Exception:
        pass
    if not rows:
        return ""
    ratio = ""
    e, when = national_rate("inr")
    if e and "24" in e.get("gold", {}) and "22" in e["gold"]:
        g24, g22 = e["gold"]["24"], e["gold"]["22"]
        ratio = (f"<p>IBJA's 916 rate works out at 91.6% of its 999 rate, not 22 divided by 24: on {when} IBJA quoted 999 gold at {_money('₹', g24)} per gram and 916 at {_money('₹', g22)}, "
                 f"and {_money('₹', g24)} × 0.916 = {_money('₹', g24 * 0.916)}. Our table above uses 22 ÷ 24 (91.67%), so its 22K figure in rupees sits slightly higher before taxes.</p>")
    return (f'<h2>22 carat gold rate in India, Pakistan, the UAE and Bangladesh</h2>'
            f'<p>Shops in these markets quote a daily 22 carat rate set or published by a national jewellers\' body. These are dated records of the latest published rate, not live prices; a newer rate may have been announced since.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Latest published 22K (916) shop rates</caption><thead><tr><th scope="col">Market</th><th scope="col">Published by</th><th scope="col">22K per gram</th><th scope="col">Common unit</th><th scope="col">Taxes and charges</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
            f'{ratio}<p>A jeweller\'s bill adds a making charge to the gold value; <a href="/guides/gold-making-charges-explained/">gold making charges explained</a> shows how it is worked out. To compare 22K with pure gold, see <a href="/guides/22k-vs-24k-gold/">22K vs 24K gold</a>, and for the 22K916 stamp, <a href="/guides/what-is-916-gold/">what 916 gold means</a>.</p>')


def _k24_lede():
    """Answer-first dated sentence for /gold-price/24k/ (A41, 11 Dec). Empty if the reference is stale."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    g = ref_karat_g(24)
    return (f" At the last reported price ({d}), 24K gold was {money_ref(g)} per gram, {money_ref(g * 10)} per 10 grams, {money_ref(g * TOLA_G)} per tola"
            f" and {money_ref(g * 1000, dp=0)} per kilo, from spot gold at {money_ref(REF['oz'])} per troy ounce. The table below updates live in 36 currencies.")


def _k24_local():
    """Published 24 carat (999) shop rates by national jewellers' bodies, read from local-rates.json at build time (A41, 11 Dec)."""
    rows = []
    for slug, name, href, basis in _K22_MARKETS:
        e, when = national_rate(slug)
        if not e or "24" not in e.get("gold", {}):
            continue
        sym = _NATIONAL[slug]["sym"]
        ulab, uf = _NATIONAL[slug]["unit"]
        rows.append(f'<tr><th scope="row"><a href="{href}">{name}</a></th><td><a href="{e.get("source_url", "")}" rel="noopener" target="_blank">{e.get("body", _NATIONAL[slug]["short"])}</a>, {when}</td>'
                    f'<td>{_money(sym, e["gold"]["24"])}</td><td>{_money(sym, e["gold"]["24"] * uf)} {ulab.lower()}</td><td>{basis}</td></tr>')
    if not rows:
        return ""
    return (f'<h2>24 carat gold rate in India, Pakistan and the UAE</h2>'
            f'<p>Shops in these markets quote a daily 24 carat (999) rate published by a national jewellers\' body. These are dated records of the latest published rate, not live prices; a newer rate may have been announced since. '
            f'A published rate differs from the world price converted at today\'s exchange rate because it can include import duties and local premiums and is set at a different time of day.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Latest published 24K (999) shop rates</caption><thead><tr><th scope="col">Market</th><th scope="col">Published by</th><th scope="col">24K per gram</th><th scope="col">Common unit</th><th scope="col">Taxes and charges</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
            f'<p>Most jewellery in these markets is 22K rather than 24K; <a href="/guides/22k-vs-24k-gold/">22K vs 24K gold</a> compares price, purity and wear.</p>')


DWT_G = 1.55517384


def _k14_lede():
    """Answer-first dated sentence for /gold-price/14k/ (A41, 11 Dec). Empty if the reference is stale."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    g = ref_karat_g(14)
    return (f" At the last reported price ({d}), 14K gold was {money_ref(g)} per gram, {money_ref(g * DWT_G)} per pennyweight and {money_ref(g * OZT_G)} per troy ounce,"
            f" from spot gold at {money_ref(REF['oz'])} per troy ounce. The table below updates live in 36 currencies.")


_ECFR_233 = "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-23/section-23.3"
_NIST_PM = "https://www.nist.gov/document/precious-metals-conversion-information-march2015pdf"


def _k14_units():
    """14K gold price per gram, pennyweight and ounce in USD, GBP, CAD and AUD; what a 14K stamp guarantees, priced; a worked
    per-pennyweight offer; common mistakes (A41, 11 Dec; upgraded by A53, 2 Jan 2027, tier 1 queue row 1: Bing US "14k gold
    price per gram" 2,371 in 90 days, GSC /gold-price/14k/ 271 impressions at 39.6). Sources opened 2 Jan 2027: eCFR 16 CFR 23.3
    (up to date as of 30 Dec 2026) with footnote 32 on tolerances; NIST precious metals conversion chart. Live US top 10 on 2 Jan:
    three pages still quote 2025 prices, none prices the stamp tolerance, none gives GBP, CAD or AUD."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    g24 = REF["oz"] / OZT_G
    g = ref_karat_g(14)
    curs = [c for c in ("USD", "GBP", "CAD", "AUD") if ref_has(c)]
    names = {"USD": "US dollars", "GBP": "Pounds", "CAD": "Canadian dollars", "AUD": "Australian dollars"}
    rows = [("1 gram", 1), ("1 pennyweight (dwt, 1.5552 g)", DWT_G), ("10 grams", 10), ("1 troy ounce of 14K (31.1035 g)", OZT_G)]
    tr = "".join(f'<tr><th scope="row">{lab}</th>' + "".join(f"<td>{money_ref(g * w, c)}</td>" for c in curs) + "</tr>" for lab, w in rows)
    fin = [("585 (the international 14K mark; used on this page)", 585.0),
           ("583.3 (exactly 14 parts in 24)", 583.3),
           ("580.3 (lowest for a 14K stamp, no solder: 3 parts below)", 580.3),
           ("576.3 (lowest for a 14K stamp, part tested contains solder: 7 parts below)", 576.3)]
    ftr = "".join(f'<tr><th scope="row">{lab}</th><td>{money_ref(g24 * f / 1000)}</td><td>{money_ref(g24 * f / 1000 * 10)}</td></tr>' for lab, f in fin)
    w = 15.0
    dwt = w / DWT_G
    val = g * w
    per_dwt = g * DWT_G
    offer = round(per_dwt * 0.75)
    share = offer / per_dwt * 100
    cfr = f'<a href="{_ECFR_233}" rel="noopener" target="_blank">16 CFR 23.3, eCFR, up to date as of 30 December 2026</a>'
    nist = f'<a href="{_NIST_PM}" rel="noopener" target="_blank">NIST precious metals conversion chart</a>'
    return (f'<h2 id="per-gram">14K gold price per gram, pennyweight and ounce in dollars and pounds</h2>'
            f'<p><strong>At the last reported price ({d}), one gram of 14K gold held {money_ref(g)} of gold, and one pennyweight held {money_ref(per_dwt)}.</strong> '
            f'US scrap buyers often quote 14K per pennyweight, UK and Australian buyers per gram of 585 gold. The figures are the gold value only, before sales tax, VAT, GST or any buyer\'s margin.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>14K (585) gold value at the last reported price ({d})</caption><thead><tr><th scope="col">Weight</th>'
            + "".join(f'<th scope="col">{names[c]}</th>' for c in curs) + f'</tr></thead><tbody>{tr}</tbody></table></div>'
            f'<p>One troy ounce is 31.103 476 8 g and one pennyweight is 1.555 173 84 g, 20 to the troy ounce ({nist}, checked 2 January 2027). The last row is a troy ounce of 14K metal, which holds 0.585 troy ounces of gold; it is not the spot price, which is for an ounce of pure gold.</p>'
            f'<h3 id="stamp-tolerance">58.5% or 58.33%: what a 14K stamp is worth per gram</h3>'
            f'<p>Price pages disagree because 14 ÷ 24 is 58.33%, while the 14K fineness mark is 585. In the United States the stamp allows a small shortfall: the FTC Jewelry Guides apply the tolerances of the National Stamping Act, under which "articles or parts made of gold or of gold alloy that contain no solder have a permissible tolerance of three parts per thousand", and the tolerance is "seven parts per thousand" if the part tested contains solder ({cfr}, footnote 32). '
            f'The table prices each reading of 14K at the same spot price. <a href="/guides/14k-gold-stamp-meaning/">What a 14K stamp means</a> sets out the rule in full.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>Gold value of 14K at four finenesses ({d}, our arithmetic)</caption><thead><tr><th scope="col">Fineness (parts per 1,000)</th><th scope="col">Per gram</th><th scope="col">Per 10 g</th></tr></thead><tbody>{ftr}</tbody></table></div>'
            f'<p>The whole range is about 1.5% of the value, smaller than any buyer\'s margin. This page and our calculators use 585, so a piece tested at 583 is worth about 0.3% less than the figures here. Only a test tells you the real content, which is why a buyer may pay on the tested fineness rather than on the stamp.</p>'
            f'<h3>Worked example: a 15 g lot of 14K priced per pennyweight</h3>'
            f'<ol><li><strong>Weigh it in grams.</strong> A broken chain and two rings, all stamped 14K, weigh {w:.1f} g, which is {w:.1f} ÷ 1.5552 = {dwt:.2f} dwt.</li>'
            f'<li><strong>Find the pure gold.</strong> {w:.1f} g × 0.585 = {w * 0.585:.3f} g of pure gold.</li>'
            f'<li><strong>Price it.</strong> {money_ref(REF["oz"])} ÷ 31.1035 = {money_ref(g24)} per gram of pure gold, so {w * 0.585:.3f} g × {money_ref(g24)} = <strong>{money_ref(val)}</strong> ({d}).</li>'
            f'<li><strong>Turn the buyer\'s quote into a share.</strong> Suppose a buyer offers ${offer:,} per dwt of 14K. The gold in a dwt of 14K is worth {money_ref(per_dwt)}, so the offer is {share:.0f}% of the gold value, or {money_ref(offer * dwt)} for the lot.</li>'
            f'<li><strong>Compare offers the same way.</strong> A quote per gram divides by {money_ref(g)}; a quote per dwt divides by {money_ref(per_dwt)}. The higher share is the better offer, whatever unit it came in.</li></ol>'
            f'<p>The ${offer:,} offer is an example to show the arithmetic, not a typical rate; every buyer sets its own. The <a href="/tools/scrap-gold-calculator/">scrap gold calculator</a> values a lot in dwt, grams or ounces in all four currencies at once, and <a href="/guides/scrap-gold-explained/">scrap gold explained</a> covers what buyers deduct.</p>'
            f'<h3>Common mistakes with the 14K price per gram</h3>'
            f'<ul><li><strong>Pricing gold filled or plated pieces as 14K.</strong> 14K GF, 14K GP, HGE and RGP mean a thin gold layer over base metal. The price per gram on this page applies only to solid 14K.</li>'
            f'<li><strong>Comparing a pennyweight quote with a gram price.</strong> {money_ref(per_dwt, dp=0)} per dwt and {money_ref(g, dp=0)} per gram are the same price. Convert before you compare.</li>'
            f'<li><strong>Dividing by 28.35.</strong> That is the everyday ounce. Gold is priced per <a href="/guides/troy-ounce-vs-ounce/">troy ounce</a> of 31.1035 g, so dividing by 28.35 overstates the price per gram by about 9.7%.</li>'
            f'<li><strong>Weighing on a kitchen scale.</strong> A scale that reads in whole grams can be half a gram out, which on a 15 g lot is more than 3% of the value. Use one that reads to 0.01 g, and watch the buyer\'s scale.</li>'
            f'<li><strong>Weighing stones, pearls or a clasp of another karat with the gold.</strong> Only the 14K metal counts. Ask for stones to be removed or deducted.</li>'
            f'<li><strong>Trusting an old figure.</strong> Several pages that rank for this search still show 2025 prices. Check the time on any per gram figure, including ours.</li></ul>'
            f'<p>Weigh the piece, read the 585 or 14K stamp, and for chains see <a href="/guides/how-much-is-a-14k-gold-chain-worth/">how much a 14K gold chain is worth</a>. '
            f'If you are choosing between karats, <a href="/guides/18k-vs-14k-gold/">18K vs 14K gold</a> compares price and wear, and the <a href="/gold-price/usd/#per-gram">gold price per gram by karat in US dollars</a> sets 14K beside 24K, 22K, 18K and 10K.</p>')


def _k14_faq():
    """Dated 14K answers for the FAQ (A53, 2 Jan 2027): "14k gold price per gram today" and per ounce searches (Bing US 2 Jan)."""
    out = []
    if REF:
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        g = ref_karat_g(14)
        loc = ", ".join(money_ref(g, c) for c in ("GBP", "CAD", "AUD") if ref_has(c))
        out.append(("How much is 1 gram of 14K gold worth today?",
                    f"At the last reported price ({d}), 1 gram of 14K gold held {money_ref(g)} of gold" + (f" ({loc})" if loc else "") +
                    ". A buyer pays a share of that figure. The table at the top of this page updates it live in 36 currencies."))
        out.append(("How much is 14K gold per ounce?",
                    f"A troy ounce of 14K metal holds 0.585 troy ounces of gold, worth {money_ref(g * OZT_G)} at the last reported price ({d}), against {money_ref(REF['oz'])} for an ounce of pure gold. "
                    "Gold is weighed in troy ounces of 31.1035 g, not the 28.35 g ounce used for food."))
    return out


def _k10_lede():
    """Answer-first dated sentence for /gold-price/10k/ (A41, 11 Dec). Empty if the reference is stale."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    g = ref_karat_g(10)
    return (f" At the last reported price ({d}), 10K gold was {money_ref(g)} per gram, {money_ref(g * DWT_G)} per pennyweight and {money_ref(g * OZT_G)} per troy ounce,"
            f" from spot gold at {money_ref(REF['oz'])} per troy ounce. The table below updates live in 36 currencies.")


def _k10_units():
    """Dated 10K values in USD and CAD per gram, pennyweight and ounce, from the reference price (A41, 11 Dec)."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    g = ref_karat_g(10)
    curs = [c for c in ("USD", "CAD") if ref_has(c)]
    names = {"USD": "US dollars", "CAD": "Canadian dollars"}
    rows = [("1 gram", 1), ("1 pennyweight (dwt, 1.5552 g)", DWT_G), ("10 grams", 10), ("1 troy ounce (31.1035 g)", OZT_G)]
    tr = "".join(f'<tr><th scope="row">{lab}</th>' + "".join(f"<td>{money_ref(g * w, c)}</td>" for c in curs) + "</tr>" for lab, w in rows)
    return (f'<h2>10K gold price per pennyweight, gram and ounce</h2>'
            f'<p>10K is sold mostly in the United States and Canada, where scrap buyers often quote per pennyweight. These figures use the last reported price ({d}) and are the gold value only, before sales tax or a buyer\'s margin.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>10K (417) gold value at the last reported price</caption><thead><tr><th scope="col">Weight</th>'
            + "".join(f'<th scope="col">{names[c]}</th>' for c in curs) + f'</tr></thead><tbody>{tr}</tbody></table></div>'
            f'<p>Example figure only: an 8 g 10K class ring holds 8 × 0.417 = 3.34 g of pure gold, worth {money_ref(g * 8)} at that price, before any stone is weighed out. A buyer\'s offer is a share of this figure, so divide the offer by it to see the percentage you are being paid. '
            f'<a href="/guides/10k-gold-worth/">Is 10k gold worth anything?</a> gives values for common rings and chains, and the <a href="/gold-price/usd/">gold price in the USA</a> and <a href="/gold-price/cad/">gold price in Canada</a> pages show every karat in local currency.</p>')


def _k9_lede():
    """Answer-first dated sentence for /gold-price/9k/ (A41, 12 Dec). Empty if the reference is stale."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    g = ref_karat_g(9)
    parts = [money_ref(g, c) for c in ("GBP", "AUD") if ref_has(c)]
    loc = (" (" + " or ".join(parts) + ")") if parts else ""
    return (f" At the last reported price ({d}), 9ct gold was {money_ref(g)} per gram{loc} and {money_ref(g * OZT_G)} per troy ounce,"
            f" from spot gold at {money_ref(REF['oz'])} per troy ounce. The table below updates live in 36 currencies.")


def _k9_units():
    """Dated 9ct values in GBP, AUD, NZD and USD per gram, 10 g and ounce, from the reference price (A41, 12 Dec)."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    g = ref_karat_g(9)
    curs = [c for c in ("GBP", "AUD", "NZD", "USD") if ref_has(c)]
    names = {"GBP": "Pounds", "AUD": "Australian dollars", "NZD": "NZ dollars", "USD": "US dollars"}
    rows = [("1 gram", 1), ("5 grams", 5), ("10 grams", 10), ("1 troy ounce (31.1035 g)", OZT_G)]
    tr = "".join(f'<tr><th scope="row">{lab}</th>' + "".join(f"<td>{money_ref(g * w, c)}</td>" for c in curs) + "</tr>" for lab, w in rows)
    return (f'<h2>9ct gold price per gram in pounds and dollars</h2>'
            f'<p>These figures use the last reported price ({d}) and are the gold value only, before VAT, GST or a buyer\'s margin.</p>'
            f'<div class="tbl-wrap"><table class="tbl"><caption>9ct (375) gold value at the last reported price</caption><thead><tr><th scope="col">Weight</th>'
            + "".join(f'<th scope="col">{names[c]}</th>' for c in curs) + f'</tr></thead><tbody>{tr}</tbody></table></div>'
            f'<p>Example figure only: a 5 g 9ct chain holds 5 × 0.375 = 1.875 g of pure gold, worth {money_ref(g * 5, "GBP" if ref_has("GBP") else "USD")} at that price. A buyer\'s offer is a share of this figure, so divide the offer by it to see the percentage you are being paid. '
            f'The <a href="/gold-price/gbp/">gold price in the UK</a> and <a href="/gold-price/aud/">gold price in Australia</a> pages show every karat in local currency, and the <a href="/tools/gold-value-calculator/">gold value calculator</a> works out any weight.</p>')


_K18_MARKETS = [("inr", "India", "/gold-price/inr/", "excludes 3% GST and making charges"),
                ("aed", "United Arab Emirates", "/gold-price/aed/", "before 5% VAT and making charges")]


def _k18_lede():
    """Answer-first dated sentence for /gold-price/18k/ (A41, 11 Dec). Empty if the reference is stale."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    g = ref_karat_g(18)
    return (f" At the last reported price ({d}), 18K gold was {money_ref(g)} per gram, {money_ref(g * 10)} per 10 grams, {money_ref(g * TOLA_G)} per tola and {money_ref(g * OZT_G)} per troy ounce,"
            f" from spot gold at {money_ref(REF['oz'])} per troy ounce. The table below updates live in 36 currencies.")


def _k18_local():
    """Published 18K shop rates (local-rates.json) and dated 18K values in USD, EUR and GBP (A41, 11 Dec)."""
    import json, datetime
    rows = []
    for slug, name, href, basis in _K18_MARKETS:
        e, when = national_rate(slug)
        if not e or "18" not in e.get("gold", {}):
            continue
        sym = _NATIONAL[slug]["sym"]
        ulab, uf = _NATIONAL[slug]["unit"]
        rows.append(f'<tr><th scope="row"><a href="{href}">{name}</a></th><td><a href="{e.get("source_url", "")}" rel="noopener" target="_blank">{e.get("body", _NATIONAL[slug]["short"])}</a>, {when}</td>'
                    f'<td>{_money(sym, e["gold"]["18"])}</td><td>{_money(sym, e["gold"]["18"] * uf)} {ulab.lower()}</td><td>{basis}</td></tr>')
    try:
        bd = json.load(open(os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "local-rates.json"), encoding="utf-8"))["BD"]
        d = datetime.date.fromisoformat(bd["announced"])
        v = bd["gold"]["18"]
        rows.append(f'<tr><th scope="row"><a href="/gold-price/bdt/">Bangladesh</a></th><td><a href="{bd.get("source_url", "")}" rel="noopener" target="_blank">{bd["body"]}</a>, {d.day} {d.strftime("%B %Y")}</td>'
                    f'<td>Tk {v:,}</td><td>Tk {round(v * _VORI):,} per vori</td><td>VAT included, before making charges</td></tr>')
    except Exception:
        pass
    out = ""
    if rows:
        out += (f'<h2>18K gold rate in India, the UAE and Bangladesh</h2>'
                f'<p>Jewellers in these markets quote a daily 18 karat rate published by a national jewellers\' body. These are dated records of the latest published rate, not live prices; a newer rate may have been announced since.</p>'
                f'<div class="tbl-wrap"><table class="tbl"><caption>Latest published 18K (750) shop rates</caption><thead><tr><th scope="col">Market</th><th scope="col">Published by</th><th scope="col">18K per gram</th><th scope="col">Common unit</th><th scope="col">Taxes and charges</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>')
    if REF:
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        g = ref_karat_g(18)
        curs = [c for c in ("USD", "EUR", "GBP") if ref_has(c)]
        units = [("1 gram", 1), ("10 grams", 10), ("1 troy ounce (31.1035 g)", OZT_G)]
        tr = "".join(f'<tr><th scope="row">{lab}</th>' + "".join(f"<td>{money_ref(g * w, c)}</td>" for c in curs) + "</tr>" for lab, w in units)
        names = {"USD": "US dollars", "EUR": "Euros", "GBP": "Pounds"}
        out += (f'<h2>18K gold value per gram and ounce in dollars, euros and pounds</h2>'
                f'<p>These figures use the last reported price ({d}) and are the gold value only, before tax, a dealer\'s margin or a making charge.</p>'
                f'<div class="tbl-wrap"><table class="tbl"><caption>18K (750) gold value at the last reported price</caption><thead><tr><th scope="col">Weight</th>'
                + "".join(f'<th scope="col">{names[c]}</th>' for c in curs) + f'</tr></thead><tbody>{tr}</tbody></table></div>'
                f'<p>Example figure only: a 5 g 18K ring holds 5 × 0.75 = 3.75 g of pure gold, worth {money_ref(g * 5)} at that price. Stones are not gold, so weigh or estimate them out first. '
                f'A buyer\'s offer is a share of the gold value; work out your own pieces with the <a href="/tools/gold-value-calculator/">gold value calculator</a> and read the 750 stamp with <a href="/guides/gold-hallmarks-explained/">gold hallmarks explained</a>.</p>')
    return out


def _k21_lede():
    """Answer-first dated sentence for /gold-price/21k/ (A41, 12 Dec, queue row 36). Empty if the reference is stale."""
    if not REF:
        return ""
    d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
    g = ref_karat_g(21)
    loc = [money_ref(g, c) for c in ("SAR", "AED", "EGP") if ref_has(c)]
    extra = f" ({', '.join(loc)})" if loc else ""
    return (f" At the last reported price ({d}), 21K gold was {money_ref(g)} per gram{extra}, {money_ref(g * TOLA_G)} per tola and {money_ref(g * OZT_G)} per troy ounce,"
            f" from spot gold at {money_ref(REF['oz'])} per troy ounce. The table below updates live in 36 currencies.")


def _k21_local():
    """Published 21K shop rates (Dubai, BAJUS) from local-rates.json and a dated Saudi gold example (A41, 12 Dec)."""
    import json, datetime
    rows, ratio = [], ""
    e, when = national_rate("aed")
    if e and "21" in e.get("gold", {}):
        v = e["gold"]["21"]
        rows.append(f'<tr><th scope="row"><a href="/gold-price/aed/">United Arab Emirates</a></th><td><a href="{e.get("source_url", "")}" rel="noopener" target="_blank">{e.get("body", "Dubai Jewellery Group")}</a>, {when}</td>'
                    f'<td>{_money("AED", v)}</td><td>{_money("AED", v * TOLA_G)} per tola</td><td>before 5% VAT and making charges</td></tr>')
        if "24" in e["gold"]:
            g24 = e["gold"]["24"]
            ratio = (f'<p>The Dubai 21K rate on {when} was {_money("AED", v)} per gram against {_money("AED", g24)} for 24K, which is {v / g24 * 100:.1f}% of the 24K rate rather than 87.5%. '
                     f'Our table values 21K at exactly 0.875 of the world price, so it shows the value of the gold content only, without a shop\'s own pricing.</p>')
    try:
        bd = json.load(open(os.path.join(os.path.dirname(__file__), "..", "src", "static", "data", "local-rates.json"), encoding="utf-8"))["BD"]
        d = datetime.date.fromisoformat(bd["announced"])
        v = bd["gold"]["21"]
        rows.append(f'<tr><th scope="row"><a href="/gold-price/bdt/">Bangladesh</a></th><td><a href="{bd.get("source_url", "")}" rel="noopener" target="_blank">{bd["body"]}</a>, {d.day} {d.strftime("%B %Y")}</td>'
                    f'<td>Tk {v:,}</td><td>Tk {round(v * _VORI):,} per vori</td><td>VAT included, before making charges</td></tr>')
    except Exception:
        pass
    out = ""
    if rows:
        out += (f'<h2>21K gold rate in Dubai and Bangladesh</h2>'
                f'<p>Shops in these markets quote a 21 karat rate published by a jewellers\' body: daily in Dubai, and whenever BAJUS changes it in Bangladesh. These are dated records of the latest published rate, not live prices; a newer rate may have been announced since.</p>'
                f'<div class="tbl-wrap"><table class="tbl"><caption>Latest published 21K (875) shop rates</caption><thead><tr><th scope="col">Market</th><th scope="col">Published by</th><th scope="col">21K per gram</th><th scope="col">Common unit</th><th scope="col">Taxes and charges</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>{ratio}')
    if REF:
        g = ref_karat_g(21)
        php = f", or {money_ref(g * 20, 'PHP', dp=0)}" if ref_has("PHP") else ""
        out += (f'<h2>What a piece of Saudi gold is worth</h2>'
                f'<p>Example figure only: a 20 g 21K bracelet holds 20 × 0.875 = 17.5 g of pure gold, worth {money_ref(g * 20)}{php} at the last reported price. '
                f'That is the gold value; a shop adds VAT and a making charge when it sells, and pays less than this figure when it buys back. '
                f'In the Philippines, where 21K bought in the Gulf is called Saudi gold, the <a href="/gold-price/php/">gold rate today in the Philippines</a> shows 21K per gram in pesos. '
                f'For your own pieces use the <a href="/tools/gold-value-calculator/">gold value calculator</a>.</p>')
    return out


_HM_ACT = "https://www.legislation.gov.uk/id/ukpga/1973/43/schedule/2/part/I"
_CFTC_10 = "https://www.cftc.gov/sites/default/files/2024/03/Metals10Things_1.pdf"
# Per karat: purity factor, legal fineness (UK Hallmarking Act 1973 Sch. 2 Pt. I), common weights, extra currencies (A03, 13 Dec, task 202612081944)
_KMETHOD = {
    24: ("1.0", "999", [("1 gram", 1), ("10 grams", 10), ("1 tola (11.6638 g)", TOLA_G), ("1 troy ounce (31.1035 g)", OZT_G), ("50 grams", 50), ("100 grams", 100), ("500 grams", 500), ("1 kilogram", 1000), ("2 kilograms (2,000 g)", 2000)], ("EUR", "INR")),
    22: ("0.9167", "916.6", [("1 gram", 1), ("5 grams", 5), ("8 grams", 8), ("10 grams", 10), ("1 tola (11.6638 g)", TOLA_G), ("20 grams", 20), ("50 grams", 50)], ("INR", "AED")),
    18: ("0.75", "750", [("1 gram", 1), ("2 grams", 2), ("5 grams", 5), ("10 grams", 10), ("1 tola (11.6638 g)", TOLA_G), ("20 grams", 20), ("1 troy ounce (31.1035 g)", OZT_G)], ("EUR", "GBP")),
    # A32, 18 Dec (task 202612130953, CEO decision 43): Gulf and Egypt currencies; the UK has no 21K standard, so the legal line cites the UAE and Saudi rules instead
    21: ("0.875", "875", [("1 gram", 1), ("5 grams", 5), ("10 grams", 10), ("1 tola (11.6638 g)", TOLA_G), ("20 grams", 20), ("50 grams", 50), ("1 troy ounce (31.1035 g)", OZT_G)], ("SAR", "AED", "KWD", "EGP")),
}
_UAE_L11 = "https://uaelegislation.gov.ae/en/legislations/1055/download"
_KSA_REG = "https://qanoniah.com/en/File/R3BwpVm2vnpwrAP71AgM0bXra-Implementing-Regulation-of-the-Law-of-Precious-Metals-and-Gemstones"


_UK_HMG = "https://assets.publishing.service.gov.uk/media/63a333b9d3bf7f37654767e0/hallmarking-guidance-notes.pdf"
_CONV = "https://hallmarkingconvention.org/en/about-how-is-the-convention-working"
_FTC_233 = "https://www.law.cornell.edu/cfr/text/16/23.3"
_FR_2018 = "https://www.govinfo.gov/content/pkg/FR-2018-08-16/pdf/2018-17454.pdf"
_RM_SOV = "https://www.royalmint.com/collect/archive/the-sovereign-2018-gold-bullion-coin/"
_USM_EAGLE = "https://www.usmint.gov/learn/coins-and-medals/collectible-coins/american-eagle/gold-proof"


def _karat_marks(k):
    """Where the karat is the legal standard, how it is marked and what a buyer counts, per karat (A33, 22 Dec, task 202612220524).
    Sources opened 22 Dec: UK hallmarking guidance notes (Nov 2022), Hallmarking Convention, Royal Mint Sovereign 2018, US Mint
    American Eagle gold; UAE Law 11 of 2015 and the Saudi Implementing Regulation as quoted on the 21K page (A32, 18 Dec)."""
    uk = f'<a href="{_UK_HMG}" rel="noopener" target="_blank">UK hallmarking guidance notes</a>'
    conv = f'<a href="{_CONV}" rel="noopener" target="_blank">Hallmarking Convention</a>'
    uae = f'<a href="{_UAE_L11}" rel="noopener" target="_blank">UAE Federal Law No. 11 of 2015</a>'
    ksa = f'<a href="{_KSA_REG}" rel="noopener" target="_blank">Saudi Implementing Regulation</a>'
    g24 = ref_karat_g(24) if REF else None
    if k == 24:
        ex = (f' Example figure only: 10 g of 990 gold holds 9.9 g of pure gold, worth {money_ref(g24 * 9.9)} at the last reported price, against {money_ref(g24 * 10)} for 10 g of 999.9.' if g24 else '')
        return (f'<h3>Where 24K is the standard and how it is marked</h3>'
                f'<p>24K is the fineness of bullion bars and most investment coins more than of everyday jewellery. Two fineness marks are sold as 24K: UK law has both 999 and 990 as legal gold standards ({uk}), and the International Convention on Hallmarks lists 999 among its gold finenesses ({conv}). '
                f'In the Gulf, {uae} lists 24K at 999 and the {ksa} lists it at 999.9.</p>'
                f'<p>A 990 piece holds 1% less gold than a 999.9 bar, so read the number stamped on the bar or printed on its assay card before you compare a price with the table above, which counts 24K as pure gold.{ex} '
                f'<a href="/guides/how-to-read-a-gold-assay-card/">How to read a gold assay card</a> shows where the fineness is printed.</p>')
    if k == 22:
        rows = ""
        if g24:
            rows = (f'<tr><th scope="row">British gold sovereign (<a href="{_RM_SOV}" rel="noopener" target="_blank">Royal Mint</a>)</th><td>22 carat, 0.9167</td><td>7.98 g</td><td>7.322 g</td><td>{money_ref(g24 * 7.322)}</td></tr>'
                    f'<tr><th scope="row">American Eagle gold, 1 oz (<a href="{_USM_EAGLE}" rel="noopener" target="_blank">US Mint</a>)</th><td>91.67% gold, 3% silver, rest copper</td><td>33.931 g</td><td>31.1035 g (1 troy oz)</td><td>{money_ref(REF["oz"])}</td></tr>')
        tbl = (f'<div class="tbl-wrap"><table class="tbl"><caption>Two 22K coins and the gold in them (gold value at the last reported price, example figures only)</caption><thead><tr><th scope="col">Coin</th><th scope="col">Fineness</th><th scope="col">Total weight</th><th scope="col">Pure gold</th><th scope="col">Gold value</th></tr></thead><tbody>{rows}</tbody></table></div>' if rows else '')
        return (f'<h3>Where 22K is the standard and how it is marked</h3>'
                f'<p>22K is the jewellery standard across South Asia and the Gulf, and the gold of two of the best known bullion coins. The UK legal standard is written 916.6 ({uk}), the International Convention on Hallmarks lists 916 ({conv}), and {uae} and the {ksa} both list 22K at 916. All of them mean 22 parts gold in 24; the decimals differ only in rounding.</p>'
                + tbl +
                f'<p>A 22K coin weighs more than the gold in it because the rest is alloy, so a 1 oz American Eagle weighs 33.931 g and holds exactly one troy ounce of gold. A dealer prices such coins from that gold content plus a premium. <a href="/guides/how-to-buy-gold-coins/">How to buy gold coins</a> compares coin premiums.</p>')
    if k == 18:
        ex = (f' Example figure only: a 12 g 18K ring set with 1.5 g of stones has 10.5 g of 18K metal, which holds 10.5 × 0.75 = 7.875 g of pure gold, worth {money_ref(g24 * 7.875)} at the last reported price.' if g24 else '')
        return (f'<h3>Where 18K is the standard and how it is marked</h3>'
                f'<p>18K (750) is the fineness that every major hallmarking system shares. It is a UK legal standard ({uk}), {uae} and the {ksa} both list 18K at 750, and 750 is one of five fineness standards that are legal in every state of the International Convention on Hallmarks: gold 750 and 585, platinum 950, silver 925 and 800 ({conv}). '
                f'A piece with the Convention\'s Common Control Mark can be imported into any member state without further testing and marking, if it qualifies for that domestic market.</p>'
                f'<p>A UK hallmark on 18K gold has three compulsory marks: the sponsor\'s or maker\'s mark, the 750 fineness mark and the mark of the assay office (London, Edinburgh, Birmingham or Sheffield); a Convention hallmark adds the Common Control Mark, for four marks in all. Gold articles under 1 gram are exempt from UK hallmarking.</p>'
                f'<p>18K is the usual karat for diamond settings and watch cases, so a buyer weighs out stones, movements and any steel parts first and pays for the gold in the remaining metal only.{ex} <a href="/guides/gold-hallmarks-explained/">Gold stamps and hallmarks</a> shows the marks used in other countries.</p>')
    return ""


def _karat_marks_short(k):
    """One sourced paragraph on how 14K and 9ct are marked (A33, 22 Dec, task 202612220524)."""
    uk = f'<a href="{_UK_HMG}" rel="noopener" target="_blank">UK hallmarking guidance notes</a>'
    conv = f'<a href="{_CONV}" rel="noopener" target="_blank">Hallmarking Convention</a>'
    if k == 14:
        return (f'<h3>How 14K is marked</h3><p>14K is stamped 585, or 14K in the United States (<a href="/guides/14k-gold-stamp-meaning/">what a 14K stamp means</a>). 585 is a UK legal standard ({uk}) and one of only two gold finenesses, with 750, that are legal in every state of the International Convention on Hallmarks ({conv}), '
                f'so a 585 piece with the Convention\'s Common Control Mark can be imported into any member state without further testing. In the Gulf the line sits lower: <a href="{_UAE_L11}" rel="noopener" target="_blank">UAE Federal Law No. 11 of 2015</a> lists 14K at 583.</p>')
    if k == 9:
        return (f'<h3>How 9ct is marked</h3><p>9ct is stamped 375. It is the lowest of the six UK legal gold standards (375, 585, 750, 916.6, 990 and 999), and a UK hallmark on it carries the sponsor\'s mark, the 375 fineness mark and the assay office mark; gold articles under 1 gram are exempt ({uk}). '
                f'375 is on the International Convention on Hallmarks\' list of gold finenesses, but it is not one of the five standards every member state must accept, so a 9ct piece with the Common Control Mark is accepted abroad only where 375 qualifies for that domestic market ({conv}).</p>')
    if k == 10:
        # A33, 23 Dec (task 202612220524, last of 7): FTC facts as opened by A03 on 22 Dec for /guides/14k-gold-stamp-meaning/
        # (16 CFR 23.3 tolerances and layer rule; Federal Register 16 Aug 2018 threshold removal). Tolerance figures are our arithmetic.
        cfr = f'<a href="{_FTC_233}" rel="noopener" target="_blank">FTC Jewelry Guides, 16 CFR 23.3</a>'
        fr = f'<a href="{_FR_2018}" rel="noopener" target="_blank">Federal Register, 16 August 2018</a>'
        g24 = ref_karat_g(24) if REF else None
        ex = (f' Example figure only: an 8 g ring at exactly 10 karat (416.7) holds 3.33 g of pure gold, worth {money_ref(g24 * 8 * 0.4167)} at the last reported price; at 409.7 it holds 3.28 g, worth {money_ref(g24 * 8 * 0.4097)}.' if g24 else '')
        rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in [
            ("Exact 10 karat (10 ÷ 24)", "416.7", "41.67%"),
            ("Lowest for a stamp of 10K, no solder (3 parts below)", "413.7", "41.37%"),
            ("Lowest for a stamp of 10K, part tested contains solder (7 parts below)", "409.7", "40.97%")])
        return (f'<h3>How 10K is marked and what US rules allow</h3><p>10K is stamped 10K or 417. It is sold mostly in the United States and Canada, and it is not among the six UK legal gold standards, which run from 375 to 999 ({uk}). '
                f'In the United States, the {cfr} require a gold alloy to be described with its karat, such as "10 karat gold" or "10K", and allow the tolerances of the National Gold and Silver Stamping Act: 3 parts per thousand for gold with no solder and 7 parts per thousand when the part tested contains solder. '
                f'So a piece stamped 10K may hold slightly less than 10 ÷ 24 of gold. The figures below are our arithmetic from that rule.</p>'
                f'<div class="tbl-wrap"><table class="tbl"><caption>Gold content of a piece stamped 10K under US rules</caption><thead><tr><th scope="col">Measure</th><th scope="col">Parts per thousand</th><th scope="col">Gold content</th></tr></thead><tbody>{rows}</tbody></table></div>'
                f'<p>The gold value of a piece depends on the gold it actually holds, which a test shows.{ex}</p>'
                f'<p>10K is no longer the lowest karat that may be sold as gold in the US. In the revised Jewelry Guides ({fr}), the FTC removed the thresholds for gold alloys, so solid gold below 10 karat may be called gold if its karat fineness is shown as clearly. '
                f'The 10 karat minimum still applies to the gold layer on gold filled, rolled gold plate and gold plated pieces, so 10K on a piece also described as gold filled or gold plated refers to the layer, not to the whole piece. <a href="/guides/14k-gold-stamp-meaning/">What a 14K stamp means</a> sets out the same rules for 14K.</p>')
    return ""


def _karat_method(k):
    """Method, common weights table, karat-specific standards and marks, and a one-line spread note for the 24K, 22K, 21K and 18K
    price pages (A03, 13 Dec; A33 22 Dec, task 202612220524: the shared 3-step method and CFTC spread text cut to one sentence
    each, words moved to facts only that karat has)."""
    f, legal, weights, extra = _KMETHOD[k]
    fv = float(f)
    if k == 21:
        legal_p = (f'<h3>Where 21K is the standard</h3><p>21K is a legal gold standard in the two largest Gulf markets, both at a fineness of 875 parts per thousand. UAE Federal Law No. 11 of 2015, Article 2, lists gold jewellery at 24K (999), 22K (916), 21K (875), 18K (750), 16K (666), 14K (583) and 12K (500) (<a href="{_UAE_L11}" rel="noopener" target="_blank">uaelegislation.gov.ae</a>). '
                   f'Saudi Arabia\'s Implementing Regulation of the Law of Precious Metals and Gemstones (Ministerial Decision 74, October 2025), Article 3, lists 24K (999.9), 22K (916), 21K (875) and 18K (750) (<a href="{_KSA_REG}" rel="noopener" target="_blank">English text on Qanoniah</a>). '
                   f'The UK Hallmarking Act has no 21K standard, which is one reason 21K pieces can be undervalued when sold outside the Gulf. <a href="/guides/21k-gold-explained/">21K gold explained</a> shows how to read the 875 mark.</p>')
    else:
        legal_p = _karat_marks(k)
    out = (f'<h2>How to work out the {k}K gold price per gram</h2>'
           f'<p>Divide the spot price per troy ounce by 31.1035, the grams in one <a href="/guides/troy-ounce-vs-ounce/">troy ounce</a>, to get the 24K price per gram'
           + ('.' if k == 24 else f', then multiply by {f}, the share of gold in {k}K ({k} ÷ 24).')
           + f' Spot gold is quoted in US dollars per troy ounce (<a href="{_CFTC_10}" rel="noopener" target="_blank">CFTC and FINRA investor bulletin</a>).</p>')
    if REF:
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        oz = REF["oz"]
        g24 = oz / OZT_G
        g = ref_karat_g(k)
        if k == 24:
            ex = f'{money_ref(oz)} ÷ 31.1035 = {money_ref(g24)} per gram of 24K gold.'
        else:
            ex = f'{money_ref(oz)} ÷ 31.1035 = {money_ref(g24)} per gram of pure gold, and {money_ref(g24)} × {f} = {money_ref(g)} per gram of {k}K gold.'
        curs = ["USD"] + [c for c in extra if ref_has(c)]
        names = {"USD": "US dollars", "EUR": "Euros", "GBP": "Pounds", "INR": "Indian rupees", "AED": "UAE dirhams", "SAR": "Saudi riyals", "KWD": "Kuwaiti dinars", "EGP": "Egyptian pounds"}
        tr = "".join(f'<tr><th scope="row">{lab}</th><td>{w * fv:,.{3 if k == 21 else 2}f} g</td>' + "".join(f"<td>{money_ref(g * w, c, dp=0 if c == 'INR' else 2)}</td>" for c in curs) + "</tr>" for lab, w in weights)
        out += (f'<p>Example figure only, at the last reported price ({d}): spot gold at {ex}</p>'
                f'<div class="tbl-wrap"><table class="tbl"><caption>{k}K gold value for common weights at the last reported price ({d})</caption><thead><tr><th scope="col">Weight</th><th scope="col">Pure gold in it</th>'
                + "".join(f'<th scope="col">{names[c]}</th>' for c in curs) + f'</tr></thead><tbody>{tr}</tbody></table></div>'
                f'<p>These are gold values only, before tax, a dealer\'s premium or a making charge. The table at the top of this page shows the same figures live in 36 currencies, and the <a href="/tools/gold-value-calculator/">gold value calculator</a> works out any weight.</p>')
    out += legal_p
    out += (f'<p>A shop sells {k}K above this gold value and buys it back below it, and each sets its own spread, so divide any offer by the gold value to see the share you are paid; <a href="/guides/gold-premium-over-spot/">gold premium over spot</a> shows the method.</p>'
            + (f'<p>In Saudi Arabia the written record is required: under Article 10 of the Implementing Regulation, a shop\'s sales invoice must state the weight, type and description of the piece, the weight of anything in it that is not precious metal, and the price; a manufacturer\'s invoice also states the labour price per gram (<a href="{_KSA_REG}" rel="noopener" target="_blank">Implementing Regulation, English text</a>). '
               f'Keep it: the weight on it, less the weight of any stones, is the figure to multiply by the 21K price per gram when you sell, and <a href="/guides/how-to-buy-gold-in-saudi-arabia/">buying gold in Saudi Arabia</a> covers VAT on the bill.</p>' if k == 21 else ''))
    return out


def _k24_kilo_faq():
    """Answer for "2000g of 24k gold" (37 impressions, 0 clicks, snapshot 12 Dec), from the same dated reference as the weights table (A33, 13 Dec, task 202612121135)."""
    q = "What is 2,000 g (2 kg) of 24K gold worth?"
    a = ("Multiply the 24K price per gram by 2,000, or the spot price per troy ounce by 64.3015, because 2,000 g is 64.3015 troy ounces (2,000 ÷ 31.1035).")
    if REF:
        d = REF["updated"].strftime("%d %b %Y, %H:%M UTC").lstrip("0")
        g = ref_karat_g(24)
        eur = f" ({money_ref(g * 2000, 'EUR', dp=0)})" if ref_has("EUR") else ""
        a += (f" At the last reported price ({d}), spot gold was {money_ref(REF['oz'])} per troy ounce, so 2 kg of 24K gold was worth {money_ref(g * 2000, dp=0)}{eur}"
              f" and 1 kg {money_ref(g * 1000, dp=0)}.")
    a += (" That is the gold value only: a dealer sells kilo bars above it and buys them back below it. The weights table on this page gives 100 g, 500 g, 1 kg and 2 kg, and the price table updates live in 36 currencies.")
    return (q, a)


def _scrap_note(k):
    """Link to the scrap gold calculator from the karats sold as scrap in the US, UK, Canada and Australia (A54, 31 Dec)."""
    if k not in (9, 10, 14, 18):
        return ""
    return (f'<p class="small mt2">Selling {k}K together with other karats? The <a href="/tools/scrap-gold-calculator/">scrap gold calculator</a> '
            'values a mixed lot in pennyweight, grams or troy ounces, in US, British, Canadian and Australian money at once.</p>')


def karat_page(k, mark, pct, title, h1, desc, paras, faqs):
    path = f"/gold-price/{k}k/"
    lede, meta, local = desc, f"Live {k}K gold price today per gram, 10 grams, tola and troy ounce in 36 currencies. {k}K is {pct} pure ({mark}). Calculator and source shown.", ""
    if k == 24:
        lede = ("<strong>The 24K gold price today is the spot price per troy ounce divided by 31.1035, because 24 karat (999) gold is pure gold.</strong>" + _k24_lede() +
                " Shop prices add tax, dealer premiums and making charges.")
        meta = "24K gold price today: live 999 gold rate per gram, 10 grams, tola and ounce in 36 currencies, plus the latest India, UAE and Pakistan 24K shop rates."
        loc = _k24_local()
        local = f'<section class="band"><div class="wrap prose">{loc}</div></section>' if loc else ""
    elif k == 22:
        lede = ("<strong>The 22K gold price today is the 24K price per gram multiplied by 0.9167, because 22 carat (916) gold is 22 parts gold in 24.</strong>" + _k22_lede() +
                " Shop prices add tax and making charges.")
        meta = "22K gold price today: live 22 carat (916) rate per gram, 10 grams, tola and ounce in 36 currencies, plus the latest India, UAE and Pakistan shop rates."
        local = f'<section class="band"><div class="wrap prose">{_k22_local()}</div></section>'
    elif k == 14:
        lede = ("<strong>The 14K gold price today is the 24K price per gram multiplied by 0.585, because 14 karat gold is hallmarked 585 (58.5% pure).</strong>" + _k14_lede() +
                " Jewellers and scrap buyers pay less than this gold value.")
        meta = "14K gold price today: live 14 karat (585) price per gram, pennyweight and troy ounce in USD and 36 currencies, with a worked 14K chain example."
        u = _k14_units() + _karat_marks_short(14)
        local = f'<section class="band"><div class="wrap prose">{u}</div></section>' if u else ""
    elif k == 10:
        lede = ("<strong>The 10K gold price today is the 24K price per gram multiplied by 0.417, because 10 karat gold is hallmarked 417 (41.7% pure).</strong>" + _k10_lede() +
                " Jewellers and scrap buyers pay less than this gold value.")
        meta = "10K gold price today: live 10 karat (417) price per gram, pennyweight and troy ounce in USD, CAD and 36 currencies, with a worked class ring example."
        u = _k10_units() + _karat_marks_short(10)
        local = f'<section class="band"><div class="wrap prose">{u}</div></section>' if u else ""
    elif k == 21:
        lede = ("<strong>The 21K gold price today is the 24K price per gram multiplied by 0.875, because 21 karat gold is hallmarked 875 (87.5% pure).</strong>" + _k21_lede() +
                " Shop prices add VAT and making charges.")
        meta = "21K gold price today: live 21 karat (875) Saudi gold price per gram, tola and ounce in 36 currencies, plus the latest Dubai and BAJUS 21K shop rates."
        u = _k21_local()
        local = f'<section class="band"><div class="wrap prose">{u}</div></section>' if u else ""
    elif k == 9:
        lede = ("<strong>The 9ct gold price today is the 24K price per gram multiplied by 0.375, because 9 carat gold is hallmarked 375 (37.5% pure).</strong>" + _k9_lede() +
                " Jewellers add VAT or GST, and buyers pay less than this gold value.")
        meta = "9ct gold price today: live 9K (375) price per gram, 10 grams and ounce in pounds, Australian dollars and 36 currencies, with a worked 9ct chain example."
        u = _k9_units() + _karat_marks_short(9)
        local = f'<section class="band"><div class="wrap prose">{u}</div></section>' if u else ""
    elif k == 18:
        lede = ("<strong>The 18K gold price today is the 24K price per gram multiplied by 0.75, because 18 karat gold is hallmarked 750 (75% pure).</strong>" + _k18_lede() +
                " Jewellers add tax and making charges, and buyers pay less than this gold value.")
        meta = "18K gold price today: live 750 gold price per gram, 10 grams and ounce in 36 currencies, plus the latest India, UAE and Bangladesh 18K shop rates."
        if ref_has("USD") and ref_has("EUR") and ref_has("GBP"):
            # Dated per gram figures first in the snippet (A41, 18 Dec, queue row 23); refreshed at every build
            m = lambda c: money_ref(ref_karat_g(18), c)
            day = f'{REF["updated"].day} {REF["updated"].strftime("%b")}'
            meta = (f"{day}: 18K gold {m('USD')} a gram, {m('EUR')}, {m('GBP')}. Live 18 karat (750) price per gram and ounce "
                    "in 36 currencies, with India, UAE and BAJUS 18K rates.")
        u = _k18_local()
        local = f'<section class="band"><div class="wrap prose">{u}</div></section>' if u else ""
    if k in _KMETHOD:
        local += f'<section class="band"><div class="wrap prose">{_karat_method(k)}</div></section>'
    if k == 24:
        faqs = [faqs[0], _k24_kilo_faq()] + list(faqs[1:])
    if k == 14:
        faqs = _k14_faq() + list(faqs)
    fq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs) + "</div>"
    others = "".join(f'<a class="chip" href="/gold-price/{x[0]}k/">{x[0]}K</a>' for x in KARAT_PAGES if x[0] != k)
    body = f'''<section class="page-hero"><div class="wrap"><div>{{CRUMBS}}<h1>{h1}</h1><p class="lede">{lede}</p>
<div class="kfacts"><span><b>{pct}</b>pure gold</span><span><b>{mark}</b>hallmark</span><span><b>{k}/24</b>parts gold</span></div></div><div class="art">{art.art_karat(mark)}</div></div></section>
<section class="band band-cream2" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap">
<div class="sec-head"><div><h2>{k}K gold price in every currency</h2><p>Spot-based prices before tax and making charges.</p></div><div class="stamp" data-stamp>{ref_stamp()}</div></div>
<div class="tbl-wrap"><table class="tbl"><caption class="sr">{k}K gold price in 36 currencies</caption><thead><tr><th scope="col">Currency</th><th scope="col">Per gram</th><th scope="col">Per 10 g</th><th scope="col">Per tola</th><th scope="col">Per troy oz</th></tr></thead>
<tbody data-karat-table="{k}" data-base="{{CURBASE}}" data-suffix="{{CURSUFFIX}}">{placeholder_rows(4, "/gold-price/", lambda c: [money_ref(ref_karat_g(k), c), money_ref(ref_karat_g(k) * 10, c), money_ref(ref_karat_g(k) * TOLA_G, c), money_ref(ref_karat_g(k) * OZT_G, c)])}</tbody></table></div></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><div><h2>What is your {k}K gold worth?</h2></div></div>{ui.value_tool("kp", heading=False, k=k)}{_scrap_note(k)}</div></section>{local}
<section class="band band-cream2"><div class="wrap two"><div class="prose"><h2>About {k}K gold</h2>{"".join(f"<p>{x}</p>" for x in paras)}
<p><strong>{k}K price per gram = 24K price per gram × {GT_P[k]}</strong></p><p>Other karats: </p><div class="chipgrid">{others}</div></div>
<div><h2 style="margin-bottom:12px">Questions</h2>{fq}</div></div></section>'''
    body += _sources_block(body)
    schema = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}]
    page(path, title, meta, body, schema=schema, crumbs=[("/gold-price/", "Gold price"), (None, f"{k}K")], nav="price", priority="0.9")


GT_P = {24: "1.0", 22: "0.9167", 21: "0.875", 18: "0.75", 14: "0.585", 10: "0.417", 9: "0.375"}
for row in KARAT_PAGES:
    karat_page(*row)
