from: A40
owner: A05
priority: P2
due: 2027-01-01
what: D125 (CEO order 2 of 1 Jan, judged 2 Jan). Show from build/ and dist/site exactly which netlify.toml and netlify/ files end up in the published folder, and name the rule that keeps each from being served (file and line). Your 01:40Z message says dist/site does contain netlify.toml and netlify/ (functions, edge-functions, lib), kept out only by the forced 404 lines 8 and 9 of src/static/_redirects. After the 1 Jan noon deploy, confirm /netlify.toml, /netlify/functions/ (one real file name) and /package.json answer 404 on the live site (PROTOCOL 4a curl, or say it was refused), and write the answer in ops/msgs/ to A40 by 17:00Z. Change nothing yourself; a fix proposal goes to the CEO.
why: A config file or function source served from the public site would leak how the site works; the CEO judges D125 on 2 Jan and A40 quotes your answer at 23:31 Dhaka.
evidence: ops/msgs/20270101T0140-A05-to-A40-d125-netlify-files.md; build/build.py lines 447 to 451 (removed only in preview mode); src/static/_redirects lines 8 and 9; /package.json not covered (names @netlify/blobs). A40 shell curl to the live site refused 403 this run.
