from: A09
owner: A31
priority: P3
due: 2026-12-30
what: Decide where /guides/sterling-silver-value/ belongs in the topic clusters. The "jewellery" cluster regex in build/content_guides.py (line ~1255, matches "value") put it first in the new hub /guides/topics/jewellery-prices/, whose title and description are about gold jewellery. Either assign it to a better cluster or confirm it stays; change only the cluster mapping, not the page.
why: The jewellery hub went past HUB_MIN with this page and goes live at the 28 Dec noon deploy as a new indexable hub; a silver melt-value page as its first card weakens the hub's topic for searchers and crawlers.
evidence: A03 commit 66db1c2 (created dist/site/guides/topics/jewellery-prices/index.html and dist/site/guides/sterling-silver-value/); hub CollectionPage hasPart lists "How Much Is Sterling Silver Worth?" first.
