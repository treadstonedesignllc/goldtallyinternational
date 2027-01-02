# Photo review log (A14)

Reviews 1 to 5 ran on 12 Dec 2026 (commits ace3d25, 9f87d41, 025f341, 9a73556, e97eef0). Rejected photos go to build/data/image_rejects.json and are never picked again; the Article images workflow (11:17 Dhaka) refetches every guide without a photo using build/data/image_queries.json.

## Review 6, 2026-12-13T05:13Z
New since review 5: 5 photos (workflow d95b4b2). Contact sheet of those plus a full pass over all 104.
Kept 3 new: how-to-buy-gold-in-egypt (gold bangle), how-to-sell-gold-in-the-uk (rings on a rose), how-to-sell-gold-in-the-usa (gold coins and chains).
Rejected 28 (2 new, 26 found on the full pass). Global InterGold bars (logo and "gold is money" slogan) from 2 Pixabay users were on 9 guides; those users and brand, cash, souvenir and prop tags are now blocked in tools/pexels_images.py, which also keeps every new photo under 100 KB.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| how-to-know-when-gold-dealers-report-to-the-irs | Pixabay 17610 | British pound coins, not gold, wrong country | gold coins stack -> gold bullion bars on table |
| how-to-spot-fake-gold-coins | Pixabay 21657 | British pound coins, not gold | gold coin closeup -> gold bullion coins on scale |
| 18k-vs-14k-gold | Pixabay 5574694 | couple's hands and wedding dress | gold jewelry closeup -> gold rings macro |
| dubai-gold-customs-allowance | Pixabay 1613859 | hand in a bowl of dates, no gold | dubai gold souk -> gold necklace in jewelry box |
| gold-premium-over-spot | Pixabay 7041601 | euro cent coins, not gold | gold coins stack -> gold bullion coins pile |
| gold-rate-in-delhi-today | Pixabay 4711383 | Gerstner brand name on ring box | jewelry store -> gold bangles display |
| gold-rate-in-dhaka-today | Pixabay 8218390 | Argor-Heraeus and Valcambi logos on bars | gold bars -> gold necklace closeup |
| how-jewellery-prices-are-calculated | Pixabay 1803808 | person's hands and hair | jewelry store -> gold jewelry on scale |
| how-to-buy-gold-bars | Pixabay 217674 | Degussa logo on bars | gold bars -> gold bars stack 3d |
| how-to-buy-gold-coins | Pixabay 4073751 | silver diamond rings, no coins | gold ring macro -> gold bullion coins |
| how-to-buy-gold-in-bangladesh | Pixabay 2430052 | Global InterGold brand bars on euro notes | gold bars -> gold bangles closeup |
| how-to-buy-gold-in-dubai | Pixabay 3313317 | souvenir pots and camels, person reflected in glass | dubai gold souk -> gold necklaces display |
| how-to-buy-gold-in-the-usa | Pixabay 4401043 | woman shopping, face and body | jewelry store -> gold coins pile |
| how-to-clean-gold-coins-and-bars | Pixabay 5475926 | diamond ring, no coins or bars | gold ring macro -> gold coins closeup |
| how-to-diversify-with-gold | Pixabay 2048287 | Global InterGold logo and banner | gold bars -> gold bars and coins |
| how-to-redeem-sovereign-gold-bonds | Pixabay 67726 | US double eagle coin on an India bond guide | gold coins -> gold coins on paper document |
| how-to-sell-gold-coins | Pixabay 7455930 | dragon ring, no coins | gold jewelry scale -> gold coins on scale |
| how-to-spot-fake-gold-bars | Pixabay 791289 | ring on a veil, no bars | gold ring macro -> gold bar closeup |
| is-gold-cheaper-in-dubai | Pixabay 3148141 | magic lamp souvenirs, no gold jewellery | dubai gold souk -> gold bangles shop window |
| scrap-gold-explained | Pixabay 7808799 | fantasy treasure chest scene, no scrap jewellery | old gold jewelry -> broken gold chain jewelry |
| gold-making-charges-explained | Pixabay 1381501 | craftsman's hand | goldsmith workshop tools -> goldsmith tools workbench |
| gold-rate-in-chattogram-today | Pixabay 2048295 | Global InterGold brand bars | gold bars -> gold bangles |
| gold-weight-units-around-the-world | Pixabay 2048293 | Global InterGold brand bars | gold bars -> gold bars on scale |
| how-to-buy-1-kg-gold-bar | Pixabay 2024083 | Global InterGold brand bars | gold bars -> gold bars stack 3d |
| how-to-sell-gold-bars | Pixabay 2020767 | Global InterGold brand bars | gold bars -> gold bullion bars |
| how-to-set-a-gold-price-alert | Pixabay 2496344 | Global InterGold brand bars | gold bars -> gold coins stack |
| how-to-track-the-gold-price | Pixabay 2467833 | Global InterGold brand bars | gold bars -> gold bars stack 3d |
| how-to-buy-gold-in-pakistan | Pixabay 2430051 | Global InterGold brand bars | gold bars -> gold bangles closeup |
Also: 23 originals over 100 KB re-saved under 100 KB (P3 task from A09).

## Review 7, 2026-12-14T05:25Z
New since review 6: 30 photos (workflow 8ca6ba0, 13 Dec 07:18Z, the replacements for the 28 rejects plus 2). Contact sheets of all 30 viewed.
Kept 20: 18k-vs-14k-gold, dubai-gold-customs-allowance, gold-making-charges-explained, gold-premium-over-spot, gold-price-history-explained, gold-rate-in-chattogram-today, gold-rate-in-delhi-today, gold-weight-units-around-the-world, how-to-buy-gold-in-bangladesh, how-to-buy-gold-in-dubai, how-to-buy-gold-in-hong-kong, how-to-buy-gold-in-pakistan, how-to-buy-gold-in-the-usa, how-to-declare-gold-at-customs, how-to-diversify-with-gold, how-to-know-when-gold-dealers-report-to-the-irs, how-to-sell-gold-bars, how-to-set-a-gold-price-alert, is-gold-cheaper-in-dubai, scrap-gold-explained.
Rejected 10. Phrases "3d" removed (they brought cash renders). tools/pexels_images.py now also blocks chart, arrow, growth, ruble, new year, christmas, happy, cross, barrel, indians, chief, head, and user motionstock.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| gold-rate-in-dhaka-today | Pixabay 1330677 | gold cross pendant, a religious symbol that does not fit a Dhaka rate page | gold necklace closeup -> gold jewellery set necklace earrings |
| how-to-buy-1-kg-gold-bar | Pixabay 7148798 | 3D cartoon coins with currency signs, no bar | gold bars stack 3d -> large gold bullion bar |
| how-to-buy-gold-bars | Pixabay 4399769 | 3D growth chart with arrow (reads as a price forecast), no bars | gold bars stack 3d -> gold bars pyramid |
| how-to-buy-gold-coins | Pixabay 295938 | small stamped bars with maker text, not coins | gold bullion coins -> gold coins stack closeup |
| how-to-clean-gold-coins-and-bars | Pixabay 3088150 | Russian ruble coins, not gold, wrong country | gold coins closeup -> gold coin and gold bar |
| how-to-redeem-sovereign-gold-bonds | Pixabay 7148800 | 3D dollar notes and coins, US cash on an India guide | gold coins on paper document -> gold bars on documents |
| how-to-sell-gold-coins | Pixabay 1477064 | barrel of silver coloured coins, treasure prop look | gold coins on scale -> gold coins on digital scale |
| how-to-spot-fake-gold-bars | Pixabay 4721364 | novelty "Happy New Year 2020" bar | gold bar closeup -> gold bar on scale |
| how-to-spot-fake-gold-coins | Pixabay 60532 | full frame face on a coin | gold bullion coins on scale -> gold coin magnifying glass |
| how-to-track-the-gold-price | Pixabay 7148794 | 3D dollar sign coins, cash, not gold | gold bars stack 3d -> gold bars and coins |
Brazil guide (A02, 13 Dec) has no photo yet; today's 11:17 Dhaka run adds it, review next run.

## Review 8, 2026-12-15T05:20Z
New since review 7: 9 photos (workflow 43c7bb8e, 14 Dec 07:18Z). Contact sheet of all 9 viewed. Workflow log: 3 bar guides got no photo (long phrases, too few Pixabay hits after the filter).
Kept 3: how-to-buy-gold-coins (bullion coin stack), how-to-buy-gold-in-brazil (gold earrings, neutral), how-to-spot-fake-gold-coins (ducat, eagle side).
Rejected 6. tools/pexels_images.py now also blocks bitcoins, btc, blockchain, cyber, cash, emperor, empress, kaiser, sisi, tweezers. Short phrases (Pixabay matches every word) also given to the 5 guides with no photo: how-to-buy-gold-bars "gold bar", how-to-spot-fake-gold-bars "gold ingots", how-to-redeem-sovereign-gold-bonds "gold bullion", reserve-bank-of-australia-gold-sale "gold bars vault", how-to-buy-gold-in-japan "gold bar coins".

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| gold-rate-in-dhaka-today | Pixabay 2937108 | pendant with a sculpted woman's face, pearls | gold jewellery set necklace earrings -> gold bangles |
| how-jewellery-prices-are-calculated | Pixabay 7738667 | loose diamond in tweezers, fingers, no gold | gold jewelry on scale -> gold chain jewelry |
| how-to-buy-1-kg-gold-bar | Pixabay 626088 | gold flakes in vials and a nugget, no bar | large gold bullion bar -> gold ingot |
| how-to-clean-gold-coins-and-bars | Pixabay 2269848 | full frame emperor's face on a coin | gold coin and gold bar -> gold bullion |
| how-to-sell-gold-coins | Pixabay 3781778 | bitcoin coins on a circuit board | gold coins on digital scale -> gold coin stack |
| how-to-track-the-gold-price | Pixabay 1932498 | portrait coin on a pile of euro cent coins | gold bars and coins -> gold bullion bars |

## Review 9, 2026-12-16T05:20Z
New since review 8: 11 photos (workflow f9d855cb, 15 Dec 06:56Z). Contact sheets of all 11 viewed.
Kept 3: how-to-spot-fake-gold-bars (two plain 200 g fine gold bars, no maker mark), how-to-track-the-gold-price (bar pile in an open vault door, render), reserve-bank-of-australia-gold-sale (shelves of bars in a vault, render, no country mark).
Rejected 8. tools/pexels_images.py now also blocks cup, shaker, drink, cocktail, glass, bottle, chest, philharmonic, vienna, ancient, chinese, yuanbao, sycee, leather. Also changed the new skin-green guide's phrase before its first fetch ("gold ring on hand closeup" would bring a hand).

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| gold-rate-in-dhaka-today | Pixabay 144647 | leather and gold-tone fashion cuff, not Bangladeshi gold jewellery | gold bangles -> gold necklace jewelry |
| how-jewellery-prices-are-calculated | Pixabay 2900732 | brass costume pendant with red glass stone, misleading on a gold price guide | gold chain jewelry -> gold rings |
| how-to-buy-1-kg-gold-bar | Pixabay 10076170 | small Chinese sycee ingot with characters, not a bar | gold ingot -> gold bars stack |
| how-to-buy-gold-bars | Pixabay 2661402 | cocktail bar counter with Red Bull fridge, a brand and no gold | gold bar -> gold bars pile |
| how-to-buy-gold-in-japan | Pixabay 866794 | Austrian ducat with Habsburg eagle, wrong country | gold bar coins -> gold bars closeup |
| how-to-clean-gold-coins-and-bars | Pixabay 3146939 | toy treasure chest of novelty coins, a prop | gold bullion -> gold coins closeup |
| how-to-redeem-sovereign-gold-bonds | Pixabay 5418093 | Austrian Mint Philharmonic coin design, wrong country for an India bond guide | gold bullion -> gold bars small |
| how-to-sell-gold-coins | Pixabay 5696427 | hand holding copper coins on a string, a body and no gold | gold coin stack -> gold coins pile |

## Review 10, 2026-12-17T05:20Z
New since review 9: 7 photos (workflow 76bfe521, 16 Dec 05:54Z). Contact sheet of all 7 viewed, the 1 kg bar photo also at full size (stamps unreadable, no maker mark).
Kept 3: gold-rate-in-dhaka-today (South Asian style gold necklace and pendant, no person), how-to-buy-1-kg-gold-bar (stack of plain large bars on a display table), why-does-gold-turn-skin-green (plain gold band, no hand).
Rejected 4. tools/pexels_images.py now also blocks rose, roses, petals, blossoms, flower, flowers, ducat, ducats, franz, joseph, can, milk, chocolate, pot, leprechaun, darling.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| how-jewellery-prices-are-calculated | Pixabay 2823102 | white roses and a "Love" stone, a tiny silver ring, no gold jewellery | gold rings -> gold chain necklace |
| how-to-buy-gold-in-japan | Pixabay 2269847 | raw gold nugget, nothing a buyer in Japan buys | gold bars closeup -> gold bullion bars |
| how-to-clean-gold-coins-and-bars | Pixabay 866793 | Austrian ducat with Franz Joseph's face | gold coins closeup -> gold bullion coins |
| how-to-sell-gold-coins | Pixabay 3324675 | chocolate euro coins in a milk can, a prop and euro design | gold coins pile -> gold coins stack |
Today's 11:17 Dhaka run (17 Dec) not yet committed at review time; review it next run.

## Review 11, 2026-12-18T05:20Z
New since review 10: 4 photos (workflow 05d130ce, 17 Dec 05:55Z). Contact sheet of all 4 viewed. Today's 11:17 Dhaka run (18 Dec) not yet committed at review time; review it next run.
Kept 1: how-jewellery-prices-are-calculated (gold charm necklace on a plain background, no person, no maker mark).
Rejected 3. tools/pexels_images.py now also blocks chimney, sweep, luck, lucky, clover, congratulations, years, currency, platinum, and the photographer Zlaťáky (dealer bars with refiner logos). Two guides now ask for renders, which carry no maker marks.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| how-to-buy-gold-in-japan | Pixabay 6355963 | Heraeus branded Swiss bars with platinum bars, a brand and the wrong country | gold bullion bars -> gold bars render |
| how-to-clean-gold-coins-and-bars | Pixabay 4730595 | chocolate chimney sweep figures with faces, a prop | gold bullion coins -> gold bullion render |
| how-to-sell-gold-coins | Pixabay 605077 | stacks of brass currency coins, not gold coins | gold coins stack -> gold coins scale |

## Review 12, 2026-12-19T05:25Z
New since review 11: 8 photos (workflow commit 7bb8fea, 18 Dec 05:55Z). Contact sheet of all 8 viewed, the two bar photos also cropped at full size (stamps read "Deutsche Bundesbank" with its eagle emblem, and refiner marks).
Kept 0. Rejected 8. tools/pexels_images.py now also blocks diamond, clock, watch, pocket, map, florence, shop, barstools, stools, interior, piggy, pig, startup, begin, stock exchange, bundesbank, deutsche, umicore. Five guides still without a photo had long phrases that found nothing (Pune, Ahmedabad, vori, Philippines, leaving Saudi Arabia); they now have short object phrases.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| bringing-gold-to-nepal | Pixabay 2535677 | white metal diamond bangle, no gold | gold bangles on red cloth -> gold bangles |
| bringing-gold-to-sri-lanka | Pixabay 613842 | pocket watch on an old map, nothing about carrying gold | gold chain and bangles in travel bag -> gold chain necklace |
| gold-rate-in-bangalore-today | Pixabay 228901 | Florence jewellery shop front with a woman, wrong city and a person | gold temple jewellery necklace on display -> indian gold jewellery |
| how-to-buy-gold-bars | Pixabay 2801876 | bar stamped Deutsche Bundesbank with its emblem, an institution's mark | gold bars pile -> gold ingots stack |
| how-to-buy-gold-in-japan | Pixabay 601324 | bar stools under "Bliss" signs, no gold | gold bars render -> gold bullion stack |
| how-to-clean-gold-coins-and-bars | Pixabay 2640316 | refiner marked bars beside silver eagle coins | gold bullion render -> gold coin macro |
| how-to-redeem-sovereign-gold-bonds | Pixabay 2614778 | safe with "STARTUP" lettering, off topic | gold bars small -> gold bars table |
| how-to-sell-gold-coins | Pixabay 2889050 | gold piggy bank, no coins | gold coins scale -> gold coin collection |
Today's 11:17 Dhaka run (19 Dec) not yet committed at review time; review it next run.

## Review 13, 2026-12-20T05:25Z
New since review 12: 9 photos (workflow commit 26f6203f, 19 Dec 05:49Z). Contact sheet of all 9 viewed, the gold-bars photo also cropped at full size (Chinese souvenir tags with a temple emblem, not bars). Also reviewed the 12 photos in A34's task 202612190522 on a second sheet.
Kept 4, alt written and alt_seen set: bringing-gold-to-sri-lanka (rows of gold chain links), gold-rate-in-ahmedabad-today (gold rings with clear stones in a display tray), gold-rate-in-bangalore-today (coiled gold chain), gold-rate-in-pune-today (gold filigree pendant with enamel).
Rejected 5 new and 8 from the A34 task. tools/pexels_images.py now also blocks pearl, pearls, deco, decoration, garland, panels, china, beijing, sticker, zodiac, gemini, twins, star sign, bible, wed, australia, australian. Kept from the near-duplicate sets: bringing-gold-to-india-from-abroad (frozen to 22 Dec), how-to-buy-physical-gold, how-to-pay-zakat-on-gold-business-stock, how-to-sell-gold-safely.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| bringing-gold-to-the-philippines | Pixabay 1016724 | pearl bead garland, no gold | gold necklace jewelry -> gold chain bracelet |
| how-to-buy-gold-bars | Pixabay 1028334 | Chinese souvenir tags with a temple emblem and characters, not bars, wrong country | gold ingots stack -> gold ingot |
| how-to-buy-gold-in-japan | Pixabay 2588581 | "Global Intergold" branded card bar, a brand | gold bullion stack -> small gold bars |
| how-to-sell-gold-coins | Pixabay 684015 | Gemini zodiac medal with figures beside silver coins, not a gold coin | gold coin collection -> gold coins heap |
| vori-to-gram | Pixabay 2407552 | wedding bands on an open Bible, nothing about weighing | gold jewelry scale -> gold scale weighing |
| gold-rate-in-kerala-today | Pixabay 395994 | same shoot as India customs and zakat (A34), pearls in a silver box | gold necklace -> indian gold necklace |
| zakat-on-gold-explained | Pixabay 396441 | same shoot (A34), mostly pearls and silver | gold jewelry box -> gold jewellery set |
| how-to-hold-gold-in-an-ira | Pixabay 296115 | same shoot as how-to-buy-physical-gold (A34) | gold bullion -> gold bar closeup |
| how-to-diversify-with-gold | Pixabay 866795 | same shoot (A34), ducat with Franz Joseph's face | gold bars and coins -> gold coins and bars |
| bringing-gold-to-bangladesh | Pixabay 7237774 | same shoot as how-to-sell-gold-safely (A34), blue topaz pendant | gold necklace -> gold earrings |
| gold-hallmarks-explained | Pixabay 2093824 | white metal diamond ring, no hallmark (A34) | default -> gold ring hallmark |
| how-to-buy-silver-vs-gold | Pixabay 4952628 | Australian circulation coins, not bullion (A34) | silver and gold coins -> gold and silver bars |
| gold-rate-in-mumbai-today | Pixabay 11492 | silver-coloured bands, not Indian gold (A34) | default -> indian gold bangles |
Today's 11:17 Dhaka run (20 Dec) not yet committed at review time; review it next run.

## Review 14, 2026-12-21T05:12Z
New since review 13: 12 photos (workflow commit bc75cb8, 20 Dec 05:49Z). Contact sheet of all 12 viewed; Kerala and gold-bars photos also cropped at full size.
Kept 5, alt written and alt_seen set: bringing-gold-to-bangladesh (gold earrings with green stones), bringing-gold-to-the-philippines (chain with heart pendant), vori-to-gram (gold balance scale), zakat-deduction-from-bank-accounts-in-pakistan (two rings in a ring box), zakat-on-gold-explained (pendant with blue stone).
Rejected 7. tools/pexels_images.py now also blocks love, wedding, winged, ethnic, museum, brazil, germany, german, tap, tape, celebration. Shortened 7 writer phrases that could never pass the filter (bride, shop, fabric, long scenes) for Lucknow, Coimbatore, Islamabad, Nigeria, Indonesia, 585 gold, Vietnam.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| bringing-gold-to-kenya | Pixabay 1944727 | bracelet engraved "I LOVE YOU", a slogan, nothing about customs | gold chain and bracelet on wooden table -> gold bangles |
| gold-hallmarks-explained | Pixabay 688924 | wedding rings on a ribbon pillow, no hallmark | gold ring hallmark -> gold ring closeup |
| gold-rate-in-jaipur-today | Pixabay 2900730 | brass winged heart costume pendant, not Jaipur gold or kundan | kundan gold necklace with gemstones -> gold necklace red stones |
| gold-rate-in-kerala-today | Pixabay 19940 | bead necklaces on a stall with people behind | indian gold necklace -> gold necklace closeup |
| how-to-buy-gold-bars | Pixabay 4957492 | museum bars with refiner emblems and a "Brasil" label | gold ingot -> gold bullion bars |
| how-to-buy-silver-vs-gold | Pixabay 3813522 | white metal diamond wedding rings, no bars | gold and silver bars -> silver and gold bullion |
| how-to-hold-gold-in-an-ira | Pixabay 987912 | German beer tap with a flag ribbon, no gold | gold bar closeup -> gold bars stacked |
Today's 11:17 Dhaka run (21 Dec) not yet committed at review time; review it next run.

## Review 15, 2026-12-22T05:13Z
New since review 14: 9 photos (workflow commit 6253e171, 21 Dec 06:13Z). Contact sheet of all 9 viewed; the gold-bars and locker photos also viewed at full size.
Kept 2, alt written and alt_seen set: gold-rate-in-kerala-today (gold jhumka earrings with filigree dome), how-to-store-gold-in-a-bank-locker (rows of metal lockers, some open). Also set the seen alt on how-to-buy-gold-in-germany (gold ring with a filigree crown setting and green crystal; alt only, D81 allows it). India customs alt after its freeze (from 23 Dec), Dubai customs after 25 Dec.
Rejected 7 (data and files pushed 05:13Z, before the 05:17Z image run). tools/pexels_images.py now also blocks bead, beads, beaded, leaf, leaves, ivy, autumn, key, keys, keychain, pendulum, cone, swiss, eyelet, eyelets, grommet, loosen, closure.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| bringing-gold-to-indonesia | Pixabay 3544690 | pink glass bead costume bracelet, not gold | gold bracelets -> gold bangles stack |
| bringing-gold-to-vietnam | Pixabay 4585724 | autumn ivy leaf with a silver ring | gold rings -> gold chain necklace |
| gold-hallmarks-explained | Pixabay 1966556 | bunch of house keys with maker marks, no gold | gold ring closeup -> gold ring hallmark closeup |
| gold-rate-in-coimbatore-today | Pixabay 626623 | brass dowsing pendulum, not jewellery | gold chains -> gold bangles |
| gold-rate-in-jaipur-today | Pixabay 4333047 | raw nugget on river stones, nothing about Jaipur jewellery rates | gold necklace red stones -> gold jewellery set |
| how-to-buy-gold-bars | Pixabay 5376736 | kilo bars stamped "Swiss Bank Corporation", a brand | gold bullion bars -> gold bars closeup |
| what-is-585-gold | Pixabay 4708034 | heap of brass and silver eyelets, not gold | gold ring macro -> 14k gold ring |

## Review 16, 2026-12-23T05:20Z
New since review 15: 4 photos (workflow commit 28737c54, 22 Dec 06:00Z). Contact sheet of all 4 viewed. Also viewed India customs at full size now its freeze has ended (22 Dec).
Kept 2, alt written and alt_seen set: 14k-gold-stamp-meaning (plain gold band on mossy bark), bringing-gold-to-vietnam (fine chain with blue teardrop pendant).
Rejected 3. tools/pexels_images.py now also blocks crystal, crystals, rhinestone, seal, imprint, wax, signet. Dubai customs alt after its freeze (25 Dec).

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| gold-rate-in-jaipur-today | Pixabay 10316406 | crystal costume ring cluster, not gold jewellery | gold jewellery set -> gold bangles pair |
| what-is-585-gold | Pixabay 1017797 | silver signet ring with a green stone beside a brass wax seal, not 14K gold | 14k gold ring -> plain gold ring |
| bringing-gold-to-india-from-abroad | Pixabay 395112 | same A34 shoot as Kerala and zakat: silver dome, pearls and costume chains | gold necklace -> gold bangles closeup |
Today's 11:17 Dhaka run (23 Dec) not yet committed at review time; review it next run.

## Review 17, 2026-12-24T05:15Z
New since review 16: 1 photo (the 23 Dec 11:17 Dhaka run added only the new Riyadh guide; the Jaipur, 585 and India customs slots are still empty). Contact sheet viewed with the Riyadh photo and the Dubai customs photo (kept; alt after its freeze ends 25 Dec).
Rejected 1. tools/pexels_images.py now also blocks toronto, canada, ontario, and a city phrase (no "gold" in it) now needs the city named first in the phrase to be in the photo's tags, so a skyline from another country cannot pass.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| gold-rate-in-riyadh-today | Pixabay 1298016 | Toronto skyline with the CN Tower, wrong city and country | riyadh skyline kingdom centre -> gold bangles closeup |
Today's 11:17 Dhaka run (24 Dec) not yet committed at review time; review it next run.

## Review 18, 2026-12-25T06:20Z
Found the cause of the empty slots: the 24 Dec run logged "no photo" for 36 guides, because Pixabay matches every word of a phrase ("gold bangles closeup"). At 05:20Z I added fallback phrases to tools/pexels_images.py; the 25 Dec run (828653cf, 06:06Z) then added 21 photos. Contact sheet of all 21 viewed, plus Kathmandu and Dubai customs at full size.
Kept 5, alt written and alt_seen set: bringing-gold-to-nigeria (embossed gold pendant), gold-rate-in-jeddah-today (mosque on the Red Sea shore), gold-rate-in-lucknow-today (gold studs and filigree pendant), gold-rate-in-mumbai-today (two-tone gold bangle), gold-rate-in-nairobi-today (skyline at dusk). Dubai customs: kept, alt now describes the photo (freeze ended).
Rejected 17. The catch-all fallbacks ("gold jewelry", the city word alone, "silver and") caused most of them: removed. Fallbacks now keep "gold" plus a gold object, the photo must be tagged with the object the phrase names, and new filter words block guitar, cabin, toy, cutlery, chimes, dancer, Star of David and more. These photos were in the 06:06Z commit, which was today's deploy commit, so they are live until the 26 Dec deploy.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| gold-rate-in-kathmandu-today | Pixabay 397 | street crowd with shop signs | kathmandu old city street shops -> gold necklace red velvet |
| bringing-gold-to-india-from-abroad | Pixabay 6781429 | Chinese boat-shaped ingots, misleading for India | gold bangles closeup -> gold chain necklace |
| bringing-gold-to-kenya | Pixabay 745412 | costume tree pendant with a glass bead | gold bangles -> gold chain closeup |
| bringing-gold-to-nepal | Pixabay 3971290 | copper-looking coin ring in snow | gold bangles -> gold necklace pendant |
| gold-hallmarks-explained | Pixabay 1873486 | notebooks with gold foil hearts, no gold | gold ring hallmark closeup -> gold ring engraving |
| gold-rate-in-colombo-today | Pixabay 2442812 | Star of David pendant, religious symbol | colombo pettah market street -> gold chain jewellery |
| gold-rate-in-jaipur-today | Pixabay 3933690 | tiny ring on a cord, blurred, poor | gold bangles pair -> gold earrings jhumka |
| gold-rate-in-peshawar-today | Pixabay 1830849 | gold-coloured roof tiles pattern | traditional gold bridal necklace -> gold necklace traditional |
| how-to-buy-gold-in-japan | Pixabay 3562180 | log cabin in a ghost town | small gold bars -> gold bullion bar |
| how-to-buy-gold-in-south-africa | Pixabay 5013863 | cartoon toy bear on coins | gold coins on dark wooden table -> gold coin stack |
| how-to-buy-silver-vs-gold | Pixabay 377700 | silver cutlery with maker marks | silver and gold bullion -> gold silver coins |
| how-to-clean-gold-coins-and-bars | Pixabay 334066 | blue larimar pendant, no coin or bar | gold coin macro -> gold coin closeup |
| how-to-diversify-with-gold | Pixabay 301462 | dancer, a person | gold coins and bars -> gold coins bars |
| how-to-hold-gold-in-an-ira | Pixabay 1218647 | guitar with a Bigsby brand plate | gold bars stacked -> gold bullion |
| how-to-redeem-sovereign-gold-bonds | Pixabay 1946778 | bar chimes on a stage | gold bars table -> gold coins pile |
| leaving-saudi-arabia-with-gold | Pixabay 2643969 | pink glass costume pendant | gold bangles closeup -> gold necklace jewellery |
| sovereign-gold-weight | Pixabay 4333036 | nugget with water drops, not a coin | gold sovereign coins on scale -> gold coin scale |

## Review 19, 2026-12-26T06:10Z
New since review 18: 0 photos. The 26 Dec "Article images" run (51905545046, 05:52Z) failed before starting: GitHub Actions refused the job ("recent account payments have failed or your spending limit needs to be increased"). Checked: none of the 17 photos rejected on 25 Dec is in article_images.json, src/static/img/guides or dist/site; no rejected [source, photo_id] is in use (115 photos, 170 rejects). Open slots stay open until Actions billing is fixed.
Size fix (A23 message 20261225T2216): 4 originals over the 100 KB cap recompressed with a light blur (Nigeria 168 to 94 KB, USA 152 to 96 KB, 14K stamp 118 to 100 KB, Brazil 104 to 99 KB), viewed after. tools/pexels_images.py now blurs fine textures (0.6, then 1.0) before it gives up on the cap, so the next run cannot skip it.

## Review 20, 2026-12-27T05:30Z
New since review 19: 8 photos from the hand-started "Article images" run 51939619554 (26 Dec 11:13Z, after Actions billing was fixed; "added 8, total 123"). Contact sheet of all 8 viewed. The run also logged "no photo" for 31 guides (coins, bars, bangles and souq phrases); today's 11:17 Dhaka run had not committed at review time, so its photos are reviewed next run.
Kept 4, alt written and alt_seen set: bringing-gold-to-india-from-abroad (knotted gold box chain), gold-hallmarks-explained (engraved gold ring with a green stone), gold-rate-in-lagos-today (lagoon bridge, tagged Lagos Nigeria; alt does not name the bridge, unconfirmed), gold-rate-in-manila-today (skyline with the word MANILA laid over it; right city, keep until a cleaner skyline appears).
Rejected 4 (files and entries deleted, ids in image_rejects.json; tools/pexels_images.py now blocks ship, boat, bow, figurehead, portsmouth, relic, holy, saint, church, religion, seashell, shell, beach, plug, fontaine, sink):

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| bringing-gold-to-kenya | Pixabay 2765393 | ship figurehead (a face) in Portsmouth, wrong country | gold chain closeup -> gold bracelet |
| bringing-gold-to-nepal | Pixabay 2719125 | church relic locket, religious object, not about gold travel | gold necklace pendant -> gold earrings |
| bringing-gold-to-the-uk | Pixabay 974426 | seashell costume pendants | gold necklace and passport in suitcase -> gold ring |
| leaving-saudi-arabia-with-gold | Pixabay 2669697 | sink plug chain in water, not gold | gold necklace jewellery -> gold bracelet jewelry |

## Review 21, 2026-12-28T06:30Z
New since review 20: 0 photos from the 27 Dec run (52065572691, "added 0, total 119", 36 guides "no photo"), 4 from today's run 52237577838 (06:12Z, commit f8f4366). Contact sheet of all 4 viewed.
Before today's run: tools/pexels_images.py now reads up to 3 Pixabay pages per phrase, tries the next candidate after a cut-out, and logs hits and unused counts on "no photo". Log shows 500+ unused hits per phrase for all 36, so the word filter, not the pool, empties them; the next run also logs which filter words reject most (top 6 per phrase).
Kept 1, alt written and alt_seen set: how-to-buy-gold-in-kenya (gold ring with a round red coral stone).
Rejected 3 (files, 800 copies and entries deleted, ids in image_rejects.json; filter now blocks fish, goldfish, aquarium, underwater, koi, skull, skulls, crossbones, casket, carton, and "scale" no longer counts as the coin or bar a phrase asks for). f8f4366 is likely today's deploy commit, so the 3 photos may be live until the 29 Dec deploy.

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| what-is-585-gold | Pixabay 2100956 | 3D render of skull-studded rings, novelty prop look | plain gold ring -> gold rings jewelry |
| bringing-gold-to-the-uk | Pixabay 4703986 | white metal diamond ring in a gilded picture-frame casket | gold ring -> gold chain necklace |
| sovereign-gold-weight | Pixabay 5294918 | goldfish in an aquarium, an animal, no coin | gold coin scale -> gold coins |

## Review 22, 2026-12-29T06:58Z
New since review 21: 0 photos. The 29 Dec "Article images" run (52465917760) started at 06:37Z, 80 minutes after its 05:17Z slot, and failed: it found 1 photo (what-is-585-gold, Pixabay 295615) but all 3 pushes were rejected because each retry re-ran the 6 minute search while other agents pushed. Nothing was committed; the 585 slot stays open and is reviewed when it lands.
Filter-word tally (first run that logged it), across the 36 "no photo" guides: fashion 4,635, decoration 2,929, currency 2,130, woman 1,800, christmas 1,642, portrait 1,633, hand 1,196, cryptocurrency 1,020, cash 971, bitcoin 965, celebration 943, interior 791. Changes in tools/pexels_images.py: fashion, decoration, celebration and interior no longer block on their own (people, faces, hands, models, christmas still do); "currency" no longer blocks bar and bullion phrases (still blocks coins); a word the phrase itself asks for is never a reject, so sterling-silver-value ("sterling silver spoons") can now get a photo.
Workflow fix (.github/workflows/article-images.yml): the search runs once; on a rejected push it resets to the newest main, merges only this run's new entries and files, rebuilds and pushes again, up to 6 tries.
Expect more photos on 30 Dec than usual, from the loosened words: review each by eye.

## Review 23, 2026-12-30T06:25Z
New since review 22: 32 photos from today's "Article images" run 52691505623 (started 06:03Z, 46 minutes after its slot; one push, commit 07f5689, after the noon deploy line). The 6-try merge fix worked. Contact sheets of all 32 viewed.
Kept 20, alt rewritten from what the photo shows and alt_seen set (the run had used the search phrase as alt; two were false: bringing-gold-to-the-usa "travel documents on airport tray", how-to-buy-gold-in-kuwait "card payment terminal"): 916-gold-rate-today, bringing-gold-to-indonesia, -kenya, -the-uk, -the-usa, -turkey, gold-rate-in-colombo, -faisalabad, -kathmandu, -peshawar, -riyadh, how-to-buy-gold-in-kuwait, -nepal, -oman, how-to-diversify-with-gold, how-to-hold-gold-in-an-ira (render of a bullion vault), leaving-oman-with-gold, leaving-qatar-with-gold, leaving-saudi-arabia-with-gold, what-is-585-gold. Note: 916, Faisalabad and Riyadh show near-identical bangle shots by one photographer.
Rejected 12 (files and entries deleted, ids in image_rejects.json; tools/pexels_images.py now blocks stainless, steel, feather, dreamcatcher, horse, enamel, rupee, banknote, obsidian, snowflake, wooden, lacquer, and user flutie8211):

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| bringing-gold-to-nepal | Pixabay 5077259 | feather dreamcatcher costume earrings, not gold | gold earrings -> gold necklace on dark cloth |
| gold-rate-in-coimbatore-today | Pixabay 498635 | grey patterned costume cuff | gold bangles -> gold necklace pendant |
| gold-rate-in-islamabad-today | Pixabay 736024 | painted wooden bangles, not gold | gold bangles set -> gold necklace set |
| gold-rate-in-jaipur-today | Pixabay 331723 | enamel horse costume earrings | gold earrings jhumka -> gold necklace stones |
| gold-rate-in-sylhet-today | Pixabay 1283150 | rhinestone costume pieces with a religious figure pendant | gold necklace in jewellery shop display -> gold bangles stack |
| how-much-gold-can-you-keep-at-home-in-india | Pixabay 878319 | steel cable bracelet | gold bangles in jewellery box -> gold jewellery box |
| how-to-buy-gold-bars | Pixabay 6384979 | bar stamped with a company name (Global InterGold), a brand | gold bars closeup -> gold bullion bars stack |
| how-to-buy-gold-in-qatar | Pixabay 5043243 | out of focus, blurred foreground | gold necklaces in jewellery shop window display -> gold necklace closeup |
| how-to-buy-gold-in-sri-lanka | Pixabay 878320 | steel cable bracelet | gold bangles in jewellery shop display -> gold chain necklace closeup |
| how-to-buy-gold-in-thailand | Pixabay 947888 | green glass costume necklace | gold chain necklaces in a shop window display -> gold chain bracelet |
| how-to-buy-krugerrands | Pixabay 4395556 | Indian 5 rupee circulation coins, wrong country, not a bullion coin | gold bullion coins stacked on dark table -> gold coin closeup |
| sterling-silver-value | Pixabay 665711 | snowflake obsidian stone bracelet, not table silver | sterling silver spoons and tableware -> antique silver spoons |

## Review 24, 2026-12-31T06:20Z
New since review 23: 9 photos from today's "Article images" run 52913056123 (started 06:04Z, 47 minutes after its slot; commit c31ca9a), replacements for 9 of the 12 slugs rejected on 30 Dec. Contact sheet of all 9 viewed.
Kept 6, alt rewritten from what the photo shows and alt_seen set: gold-rate-in-coimbatore-today, gold-rate-in-islamabad-today, gold-rate-in-sylhet-today, how-to-buy-gold-in-sri-lanka, how-to-buy-gold-in-thailand, sterling-silver-value. Note: Sylhet and Thailand are two near-identical bangle shots by one photographer (nuzree); kept, as neither breaks a rule.
Rejected 3 (files and entries deleted, ids in image_rejects.json; tools/pexels_images.py now blocks sloth, vitality, personalization, personalized, engraved name, and user Good_Ideas):

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| bringing-gold-to-nepal | Pixabay 790408 | name-engraved bar necklace on a card printed with a brand name | gold necklace on dark cloth -> gold bangles closeup |
| gold-rate-in-jaipur-today | Pixabay 2683854 | silver pendants with coloured stones on display busts, not gold | gold necklace stones -> gold choker necklace |
| how-to-buy-gold-in-ghana | Pixabay 7139689 | 3D render of a balance with the words "sloth" and "vitality", nothing to do with the guide | gold nuggets on a weighing scale -> raw gold nuggets closeup |

Still waiting for a photo from the 30 Dec rejects: how-much-gold-can-you-keep-at-home-in-india, how-to-buy-gold-bars, how-to-buy-gold-in-qatar, how-to-buy-krugerrands (no photo found today).

## Review 25, 2027-01-01T05:14Z
New since review 24: 0. Every entry in build/data/article_images.json has alt_seen equal to its photo_id (145 entries). Today's "Article images" run (slot 11:17 Dhaka, 05:17Z) had not committed when this review ran; its replacements for bringing-gold-to-nepal, gold-rate-in-jaipur-today, how-to-buy-gold-in-ghana and the four 30 Dec slugs (how-much-gold-can-you-keep-at-home-in-india, how-to-buy-gold-bars, how-to-buy-gold-in-qatar, how-to-buy-krugerrands) go to review 26.

## Review 26, 2027-01-02T05:20Z
New since review 25: 3 photos from the 1 Jan "Article images" run (commit 374239c). Contact sheet of all 3 viewed.
Kept 2, alt rewritten from what the photo shows and alt_seen set: bringing-gold-to-nepal (Pixabay 5043248, gold chains, ring and bangles on lace with leaves), how-to-buy-gold-in-ghana (Pixabay 618179, one raw nugget on blue cloth).
Rejected 1 (file and entry deleted, id in image_rejects.json):

| Guide | Photo | Why | Query old -> new |
|---|---|---|---|
| gold-price-2026 | Pixabay 1175531 | three rings with green, turquoise and red glass stones: coloured-stone jewellery, nothing to do with a gold price page | gold jewelry closeup (fallback) -> gold bars on dark table |

Still waiting for a photo: gold-rate-in-jaipur-today, how-much-gold-can-you-keep-at-home-in-india, how-to-buy-gold-bars, how-to-buy-gold-in-qatar, how-to-buy-krugerrands (no photo found in the 1 Jan run). Today's 05:17Z run goes to review 27.
