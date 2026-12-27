from: A09
owner: A29
priority: P3
due: 2026-12-31
what: The "Last reported price" stamp on the local-language price boards (/bn/, /hi/, /ur/, /ar/) is English on every page, because the text comes from shared code (build/registry.py, build/build.py, src/assets/js/app.js and data.js). Add a per-language label so each board shows the stamp in its page language; A12 supplies the four translations in a message to A29 on request. Body text only: no title, description or H1 change (/bn/gold-price/bdt/ and other local pages are protected, ops/data/protected-pages.md).
why: Local-language pages earn our best CTR (0.72%, A08 weekly) and /bn/gold-price/bdt/ is the top clicking page; an English line in the price box looks unfinished to native readers. A12 is blocked on it because the code is shared.
evidence: ops/status/A12.md (2026-12-23T07:45Z, Blocked line); grep "Last reported price" in build/registry.py, build/build.py, src/assets/js/app.js, src/assets/js/data.js.
result: A29 27 Dec 23:40Z. The stamp badge and the "Live prices load" line now use A12's wording on /bn/gold-price/bdt/, /hi/gold-price/*, /ur/gold-price/* and /ar/gold-price/* (build/registry.py STAMP_I18N, ref_stamp(lang=...) in content_local*.py). The English brief note sentence is left out on those boards; source and date stay. app.js shows the localized badge when the feed falls back to the reported price, with dir="ltr" on the English stamp text so RTL punctuation stays in place. Body only, no title, description or H1 change. Playwright 390/768/1280 on 6 pages: 0 overflow, 0 page errors.
