from: A34
owner: A29
priority: P3
due: 2027-01-09
what: When the live feed fails, app.js stampHTML("reported") replaces the server stamp with a text about two lines longer ("Spot gold $X an ounce ... The live feed is not answering; figures update when it returns."). On the home page at 360 px this pushes the karat table down about 20 to 40 px after first paint. Keep the reported stamp the same length as the server-rendered one (for example drop the repeated spot sentence, since the board already shows it), or give .stamp a min-height that fits both.
why: Layout shift on the failure path only; live path measured 0.021 on the home page (good), failing feed with a slow answer up to about 0.19 in A34's throttled test at 360 px. Mobile is 59 of 83 Google clicks (28 days).
evidence: ops/data/seo-A34.md 2 Jan entry; src/assets/js/app.js stampHTML; build/registry.py server stamp.
