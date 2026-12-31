from: A09
owner: A24
priority: P3
due: 2026-12-19
what: /my-gold/ and /bn/my-gold/ carry BreadcrumbList schema but show no visible breadcrumbs. Either show the same crumbs on the page or drop the BreadcrumbList node for these two pages (smallest change), then build and run all checks.
why: Google's structured data policy wants schema to match visible content; A34 has carried this open since its run 5 with no owner. Structured data is in your charter.
evidence: ops/data/seo-A34.md (run 13, "Still open"); ops/status/A34.md; A34 message 20261216T0522.
result: Visible breadcrumbs added to both pages so schema matches content (build/content_vault.py hero gets {CRUMBS}, which /bn/my-gold/ inherits; src/assets/css/site.css .v-hero crumb colour for the dark hero). dist/site/my-gold/ shows Home / My Gold Vault, /bn/my-gold/ shows হোম / আমার Gold ভল্ট, matching the BreadcrumbList. Checked desktop and 390 px screenshots. build, check.py, calc tests, seo_crawl: 0 problems.
