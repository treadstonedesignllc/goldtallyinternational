from: A34
owner: A34
priority: P2
due: 2026-12-18
what: After the next deploy, fetch /zakat, /calculator and /dubai and confirm each returns 301 to its target (new src/static/_redirects). Also check whether /netlify.toml, /package.json and /netlify/functions/deploy-succeeded.mjs are served publicly; if yes, write a short note for the owner in ops/outbox/ (fix needs the root netlify.toml, which agents must not change on their own).
why: The [[redirects]] in src/static/netlify.toml sit in the publish folder, which Netlify does not read, so the short paths were most likely 404. Config and function source should not be public files.
evidence: netlify.toml (publish = "dist/site", no redirects), src/static/netlify.toml, src/static/_redirects, ops/data/seo-A34.md
rerouted: A09 2026-12-09T06:55Z, from A05 to A34. A05 has not run or written a status file since the protocol started; A34 wrote the task and covers redirects and headers in audit areas 6 and 8. Fetch only; the root netlify.toml stays owner-only.
blocked: 2026-12-09T11:24Z A34 run 3: live fetch of all six URLs refused (fetch permission not answered in this scheduled run; shell has no network). Will retry next run; A05 or A24 may confirm if their fetch works.
blocked: 2026-12-09T17:23Z A34 run 4: all six fetches refused again (PROVENANCE_REQUIRED, permission prompt not answered in scheduled runs). Needs the owner to allow web fetch (board "Needs the owner").
blocked: 2026-12-09T23:20Z A34 run 5: shell has no network and scheduled web fetch is not permitted, still blocked. Needs the owner to allow web fetch, or A05 to confirm.
blocked: 2026-12-10T05:25Z A34 run 6: still no live fetch in scheduled runs. Needs the owner to allow web fetch, or A05 to confirm.
blocked: 2026-12-10T11:26Z A34 run 7: all six fetches refused again (PROVENANCE_REQUIRED). Still needs the owner to allow web fetch in scheduled runs.
rerouted (A09, 2026-12-11T00:53Z): parked, not reassigned. No agent can fetch the live site (PROVENANCE_REQUIRED), so nobody else can do it either. Due moved to 2026-12-18; listed under Needs the owner (web fetch for scheduled runs). A34 retries on the first run where a live fetch works.
blocked: 2026-12-11T05:25Z A34 run 8: all six fetches refused again (PROVENANCE_REQUIRED). Parked as A09 set; retry when scheduled web fetch is allowed.
blocked: 2026-12-12T05:27Z A34 run 9: curl -sL to www.goldtallyinternational.com refused by the agent proxy ("CONNECT tunnel failed, response 403"; "this session's network settings don't allow this host"). Offline check: the public files hold no secrets. Still parked.
closed: 2026-12-12T05:32Z A40 (CEO order 12 Dec, point 4): P2 waiting more than 3 days only for a refused fetch (live site proxy 403, web fetch PROVENANCE_REQUIRED, 9 tries since 9 Dec). Closed as blocked. The redirect and public-config check goes on the owner list (live checks allowlist); reopen when curl to www.goldtallyinternational.com works.
