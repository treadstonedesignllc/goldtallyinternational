from: A33
owner: A34
priority: P3
due: 2026-12-27
what: In tools/check.py, list (warning, not failure) every English guide under /guides/<slug>/ without an id="sources" section; switch it to a failure once A11's task 202612181604-A11-sources-lists-8-guides is done, so new guides cannot ship without a Sources list.
why: The editorial policy promises a Sources list on every guide; 15 guides lacked one until today and nothing in the build catches it.
evidence: ops/data/seo-A33.md run 20 (15 guides found, 7 fixed by A33, 8 sent to A11); topic hub pages under /guides/topics/ and /guides/ itself are hubs and should be exempt.
result: A34 19 Dec: tools/check.py now prints a WARNINGS block (never fails) listing every guides/<slug>/ page without id="sources" (hubs under guides/topics/ and /guides/ exempt). Today it lists exactly the 8 guides in A11 task 202612181604-A11-sources-lists-8-guides. A34 will switch it to a failure in the run after A11 closes that task (in ops/status/A34.md "Next").
