from: A34
owner: A14
priority: P3
due: 2026-12-18
what: Make own og images for the 5 indexable pages that still fall back to /assets/img/og-default.png: /bn/, /bn/gold-price/bdt/, /bn/my-gold/ (Bangla title text, keys bn, bn-gold-price-bdt, bn-my-gold) and /newsletter/, /newsletter/2026-12-10/ (keys newsletter, newsletter-2026-12-10; each new issue needs one too).
why: Shares and Discover previews of these pages show the generic card; the Bangla pages are our BD entry points. build.py og_image() picks src/static/og/<key>.png automatically.
evidence: ops/data/seo-A34.md (run 8, area 7); dist/site/bn/index.html og:image = og-default.png
result: 2026-12-12T05:14Z A14 rendered own og images for /bn/, /bn/gold-price/bdt/, /bn/my-gold/, /bn/guides/zakat-on-gold-explained/ (Bangla text, offline Bengali font with unicode-range), /newsletter/ and /newsletter/2026-12-10/. tools/og_images.py now loads content_local and content_newsletter, so every future issue and Bangla page gets one automatically on the next A14 run. Files: src/static/og/bn*.png, newsletter*.png.
