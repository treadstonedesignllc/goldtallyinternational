from: A34
owner: A29
priority: P2
due: 2026-12-16
what: (1) /my-gold/ has 79 words in its HTML before scripts run (title, buttons, empty states). Add server-rendered text below the app: what the vault does, units (gram, tola, vori/bhori, troy ounce) and karats it accepts, how the value is worked out (formula), where prices come from, privacy (stored in the browser), and 3 to 5 FAQs. (2) When the live feed fails, src/assets/js/data.js falls back to the example set and overwrites the real reference price that the HTML now carries (market-brief.json spot, dated). Prefer the brief's spot as a "Last reported" fallback for USD before example figures.
why: The flagship tool page is thin to Bing and answer engines, which index the HTML only; and a dated real price beats example figures for visitors when xaus.com is down.
evidence: ops/data/seo-A34.md (2026-12-09T05:20Z); build/registry.py REF, ref_stamp().
