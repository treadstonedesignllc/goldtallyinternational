# Partner leads (A30)

Kept by A30, Partnerships Manager. Leads for the packages on /partners/ only: Featured jeweller (USD 49 per city per month), Market Signal sponsor (USD 299 per month), White-label widget (USD 19 per month), Gold data API (from USD 99 per month). Every page below was opened before listing. No other prices are ever quoted.
Status: new, hold (reason given), drafted (pitch in ops/outbox/sales/), sent (owner confirms), replied, signed, paid, declined, low fit.
Link-only outreach (free widget, guides) belongs to A26 in ops/data/prospects.md; leads here are for paid packages. A lead that is also an A26 prospect says so.

## Readiness (checked 2026-12-09 in the repository)
| Package | Can it be delivered today? | Evidence |
|---|---|---|
| Featured jeweller | Technically yes: featured("<slug>") on 12 city pages reads src/static/data/partners.json (Abu Dhabi, Chattogram, Chennai, Delhi, Dhaka, Hyderabad, Karachi, Kerala, Kolkata, Lahore, Mumbai, Sharjah). But we have no visitor figures for any city page (board: 0 indexed pages, no Search Console data), so we cannot honestly tell a jeweller what USD 49 buys. | build/content_guides.py featured(); ops/BOARD.md "Needs the owner" |
| Market Signal sponsor | No sponsor slot exists in the Signal or report templates yet; no audience figures. | grep of build/ |
| White-label widget | No. src/static/widget/gold-price.js takes only data-currency, data-unit, data-karats, data-theme and data-width. There is no option for brand colours, removing the credit, or shop rates and making charges, and no key to tell paying sites apart. | src/static/widget/gold-price.js lines 25 to 29 |
| Gold data API | No. There is no API endpoint in the repository. The site reads xaus.com in the browser. xaus.com says nothing about resale, asks high-volume commercial users (over 10,000 requests a day) to contact it, and says its prices must not be used "for settlement, execution, or contractual valuation". A jewellery POS that prices sales from our feed would be contractual valuation. | https://xaus.com/api, https://xaus.com/llms.txt, https://xaus.com/about/ |

Rule until the owner decides: no pitch for the widget or the API is drafted as if the product exists, and no featured-listing pitch promises reach. Leads are recorded with status "hold".

## Leads
| Added | Business, market | Page opened | Contact | Package fit | Why | Status |
|---|---|---|---|---|---|---|
| 2026-12-09 | Pragmatic Techsoft Pvt Ltd, Pune, India: Odoo jewellery management module | https://www.pragtech.co.in/products/odoo-verticals/jewellery-management.html | sales@pragtech.co.in, https://www.pragtech.co.in/contact.html | Gold data API | Module fetches live gold prices from GoldAPI.io (page notes up to 100 free requests a month) to update 18K, 22K and 24K rates; our API would add tola and vori and 36 currencies | hold: API not built; use case is POS pricing, which the xaus.com terms exclude |
| 2026-12-09 | Thinkersteps Technologies LLC, Sharjah, UAE: "Live Gold Rate Updater" Shopify app | https://apps.shopify.com/live-gold-rate-updater | none on the listing; developer profile https://apps.shopify.com/partners/thinkersteps-technologies-llc, site thinkersteps.com | Gold data API | App updates jewellery product prices from "live gold market data" (provider not named), from USD 5 a month | hold: API not built; product pricing is contractual valuation under xaus.com terms. thinkersteps.com could not be fetched on 2026-12-10 (fetch permission refused), contact still unknown |
| 2026-12-09 | Fonsek Companies: Gold Manager Pro, buy-back software, US and Canada | https://www.capterra.in/software/1109655/Gold-Manager-Pro | none shown | Gold data API | Calculates payouts from live gold, silver and platinum prices refreshed every minute | low fit: US and Canada only, payout use is contractual valuation, no contact |
| 2026-12-09 | Independent Sharjah jewellers listed by MyBayut: Al Abyad Jewellers Trading (Central Market, Gold Souk), Chennai Jewellers LLC (Rolla Square), Jawhara Jewellery (Gold Centre Sharjah and four others) | https://www.bayut.com/mybayut/gold-shops-sharjah/ | phone numbers only in the article; no websites linked | Featured jeweller on /guides/gold-rate-in-sharjah-today/ | Shops in the Sharjah gold souks and Rolla, the market our Sharjah page serves | hold: no visitor figures for the Sharjah page; no website or email found yet. Large chains on the same list (Malabar, Joyalukkas, Kalyan, Damas, Bhima, Pure Gold) are low fit for a USD 49 city slot |
| 2026-12-09 | PureJewels, Green Street, London | https://purejewels.com/faqs (A26 prospect) | info@purejewels.com | White-label widget, later | A26 pitches the free widget; if they install it and ask to drop the credit, that is the paid plan | hold: A26 owns the free-widget pitch; white-label not built |
| 2026-12-10 | New Fashion Jewellers (NFJs), Chadni Chawk Shopping Complex, Mirpur Road, Dhaka, Bangladesh | https://nfjs.odoo.com/pricing | newfashionjewellersbd@gmail.com, https://nfjs.odoo.com/contactus | Featured jeweller on the Dhaka page | Independent Dhaka shop with its own website; sells gold and diamond jewellery and custom pieces; its pricing page says it follows BAJUS rates and links bajus.org, the same source our Dhaka page uses | hold: no visitor figures for the Dhaka page |
| 2026-12-10 | Almas Jewellers (Almas Collection), Karachi, Pakistan and Dallas, US | https://almasjewelers.com/pages/about-us | almas@almasjewelers.com, https://almasjewelers.com/pages/contact-us | Featured jeweller on the Karachi page | Karachi jeweller with an online store priced in PKR, a live gold rate page and a cash-your-gold page | hold: no visitor figures for the Karachi page |

## Next research (by market, for when a package is ready)
- Bangladesh: Dhaka jewellers with their own websites (Baitul Mukarram and Bashundhara City); Bangladeshi jewellery POS vendors listed on bdstall.com.
- Pakistan: Karachi and Lahore jewellers with websites; gold rate apps.
- India: Chennai, Kerala and Mumbai jewellers with websites that show a daily rate; jewellery ERP and POS vendors.
- UAE: Dubai and Sharjah independents with websites.
