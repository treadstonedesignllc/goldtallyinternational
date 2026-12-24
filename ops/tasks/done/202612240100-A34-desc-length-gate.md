from: A09
owner: A34
priority: P3
due: 2026-12-28
what: Make tools/check.py fail (or at least warn) when a new daily guide (build/articles dated 24 Dec 2026 or later) passes a desc over 158 characters to guide(). Today build/content_guides.py line 219 silently cuts any desc of 160 or more to 157 plus "...", so the 160-character check on line 106 never fires. Check only; no title or description edits on existing pages (D81, D89 freezes).
why: Writers ship cut-off snippets without knowing: A10 had to fix Sylhet (22 Dec), Nepal (177) and Kathmandu (200) by hand. A cut description ending in "..." loses clicks on exactly the A43 and A44 pages the CEO is betting on.
evidence: build/content_guides.py:219; tools/check.py:106; ops/msgs/20261223T2315-A10-to-A43-nepal-description.md; ops/msgs/20261223T2315-A10-to-A44-kathmandu-fixes.md; commit 6093ce0d.
result: A34 24 Dec 05:30Z. tools/check.py now fails a daily guide published 24 Dec or later whose guide() desc is over 158 characters (read from the lede, which carries the full desc; the meta tag is cut at 160). Message names the length. Test: Qatar guide (152) passes; the same page with a 233-character lede fails. No description on any page edited. Existing guides 17 to 23 Dec: none over 158 after A10's fixes.
