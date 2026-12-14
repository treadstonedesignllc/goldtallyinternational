_ac_steps = [
    ("Match the card to the invoice", "Check that the refiner, weight, fineness and serial number on the card match your purchase invoice."),
    ("Match the card to the bar", "Read the weight, fineness and serial number stamped on the bar through the window and compare them with the printed details."),
    ("Inspect the seal", "Look for lifted edges, cuts, glue marks, bubbles or a window that has been replaced. A sealed card should look and feel uniform."),
    ("Use the refiner's verification tool", "Where the refiner offers one, scan the QR code or the bar surface with the official app, or enter the serial number on its website."),
    ("Weigh the bar in its card", "Weigh it on an accurate scale. The total will be slightly above the bar weight because of the card, so compare with an identical sealed bar if you can."),
    ("If anything does not match, stop", "Contact the seller with photographs before opening the card. An opened card can lower the resale price and weaken a claim."),
]

guide("how-to-read-a-gold-assay-card", "How to Read a Gold Assay Card and Check It Is Genuine", "Gold assay cards",
      "What each line on a gold assay card means, how to match the weight, fineness and serial number to your bar, verify it with the refiner and spot tampering.",
      "mark", 7, f'''
<p><strong>A gold assay card is the sealed package that holds a small gold bar and states its refiner, weight, fineness and, on most bars, a serial number.</strong> To read one, check that each detail on the card matches the marks on the bar and your invoice, inspect the seal for tampering, and use the refiner's own verification tool if it offers one. A card is evidence, not proof: counterfeit cards exist, so the checks matter. Buying a bar online? Read <a href="/guides/how-to-buy-gold-online-safely/">how to buy gold online safely</a> before you pay.</p>

<h2>What is printed on an assay card?</h2>
{tbl(["Detail", "What it tells you", "Example"], [
    ["Refiner or mint", "Who made the bar and stands behind it", "Name and logo of the refinery"],
    ["Weight", "The bar's gold weight", "1 g, 5 g, 1 oz, 1 tola, 100 g"],
    ["Fineness", "Purity in parts per thousand", "999.9 means 99.99% gold"],
    ["Serial number", "A unique number also stamped on the bar", "Letters and digits, often six or more"],
    ["Assayer details", "On many cards, the assayer's signature or a certification statement", "Printed signature block"],
    ["Security features", "Holograms, special print, QR codes or a numbered seal", "Varies by refiner"],
], "What a gold assay card shows")}
<p>The fineness number converts directly to karat: 999.9 and 999 are 24K. Our <a href="/guides/gold-facts-and-figures/">gold facts and figures</a> page lists every standard purity, and the <a href="/tools/karat-purity-converter/">karat and purity converter</a> turns any fineness into karat.</p>

<h2>Step by step: how to check an assay card</h2>
<ol>{"".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in _ac_steps)}</ol>

<h2>How refiner verification apps work</h2>
<p>Some refiners now record a digital fingerprint of each bar. MKS PAMP's VERISCAN system captures the surface profile of each PAMP bar at production and stores it in a central database. When you scan the bar with the app, it compares your scan with that record, much as a fingerprint reader does. MKS PAMP says scans work inside or outside the sealed card, and larger bars can be checked on all six sides. In March 2023, MKS PAMP announced that AlpVision, the anti counterfeiting technology behind VERISCAN, had received Security Feature accreditation under the Gold Bar Integrity programme, which the London Bullion Market Association launched with the World Gold Council.</p>
<p>Other refiners use QR codes, serial number lookups on their websites or special printing on the card. Use only the refiner's official app or website, reached from the refiner's own homepage, never a link printed on a card you are unsure about.</p>

<h2>Signs a card may have been tampered with</h2>
<ul>
<li>The plastic window is cloudy, scratched at the edges or looks reattached.</li>
<li>The card edges are lifted, uneven or show glue.</li>
<li>Printing is blurred, the colours differ from the refiner's published images, or a hologram does not change as you tilt it.</li>
<li>The serial number on the card and the bar do not match, or the bar has no serial number when the refiner's bars of that size normally do.</li>
<li>The bar moves loosely in a card designed to hold it tight.</li>
</ul>
<p>Any one of these is a reason to ask the seller questions and, if needed, to have the bar tested by a dealer with an XRF or ultrasound machine. Our guide on <a href="/guides/how-to-spot-fake-gold-bars/">spotting fake gold bars</a> describes those tests, and <a href="/guides/how-to-avoid-gold-scams/">how to avoid gold scams</a> covers the sales tricks that often come with fake bars.</p>

<h2>Should you open the card?</h2>
<p>Usually not. The sealed card is part of what makes a small bar easy to sell: a dealer can rely on the seal and skip some testing. Many dealers pay less for a bar whose card has been opened. If you keep the card intact and store it flat and dry, it will protect the bar from scratches as well. See <a href="/guides/how-to-store-gold-safely/">how to store gold safely</a>.</p>

<h2>Bars without a card</h2>
<p>Larger cast bars are often sold with a separate certificate instead of a sealed card. Keep that certificate with the invoice. A bar from a refiner on the LBMA Good Delivery list is widely recognised even without its paperwork, but a buyer may still test it before paying. For more on choosing bars, read <a href="/guides/how-to-buy-gold-bars/">how to buy gold bars</a>, and if you plan to sell, read <a href="/guides/how-to-sell-gold-bars/">how to sell a gold bar</a>.</p>''',
      faqs=[("What does an assay card prove?", "It records the refiner's statement of the bar's weight, fineness and serial number. It is strong evidence when it matches the bar and invoice, but counterfeit cards exist, so check it against the refiner's verification tools."),
            ("Can I verify a gold bar serial number online?", "Some refiners offer serial number lookups or verification apps. Use only the tool linked from the refiner's own website."),
            ("Does opening the assay card reduce the value?", "The gold is the same, but many dealers pay less for a bar whose sealed card has been opened, because they may need to test it."),
            ("Is an assay card the same as an assay certificate?", "Both record the refiner, weight, fineness and usually a serial number. An assay card is the sealed package around a small minted bar; larger cast bars often come with a separate paper certificate instead. Keep either one with your invoice."),
            ("What does 999.9 on an assay card mean?", "It means the bar is 999.9 parts gold per thousand, or 99.99% pure, which is 24 karat.")],
      tools=[("/tools/karat-purity-converter/", "Karat and Purity Converter"), ("/tools/gold-unit-converter/", "Unit Converter"), ("/gold-price/24k/", "24K gold price today")],
      keyfigs=[("999.9 fineness", "99.99% gold"), ("VERISCAN LBMA accreditation", "March 2023"), ("1 troy ounce", "31.1035 g")],
      howto=_ac_steps, date="2026-12-07", updated="2026-12-14", cat="howto",
      sources=[("MKS PAMP: VERISCAN bullion authentication technology achieved LBMA accreditation (1 March 2023)", "https://www.mkspamp.com/veriscantms-bullion-authentication-technology-achieved-lbma-accreditation"),
               ("LBMA: Gold Bar Integrity Initiative, Security Feature specification", "https://www.lbma.org.uk/good-delivery/lbma-gold-bar-integrity-initiative-security-feature")])
