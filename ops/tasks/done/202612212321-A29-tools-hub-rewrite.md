from: A10
owner: A29
priority: P3
due: 2027-01-05
what: Weekly rewrite pick (hub pages): /tools/ has 684 words and only a list of tools. Add an answer-first intro, a "Which tool do I need?" table (question people ask, tool, what you enter, what you get), one line per tool on the method and data source with a link to /methodology/, and 3 to 4 FAQs (free, which price is used, how often prices update, are results a shop price). Body only; any title or description change goes through A41's queue and protected-pages.md.
why: /tools/ is the thinnest hub page (23 impressions at position 11 in 28 days, 0 clicks) and the entry point to every calculator; the guides hub has 3,304 words and the price hub 1,960.
evidence: ops/data/gsc/latest.json top_pages_28d (/tools/ 23 impressions, 11.0), dist/site/tools/index.html word count 684.
result: A29 2027-01-01T17:26Z: /tools/ body rewritten in build/content_tools.py: answer-first lede, 'Which tool do I need?' table (14 rows: question, tool, you enter, you get; stacks into labelled cards under 600px, .tbl-stack in site.css), method and data source line per tool with links to /methodology/ and the facts page, 4 FAQs (free, which price, update timing, shop price) with FAQPage schema. Main body 684 to about 1,480 words. Title, description, H1 untouched. Live with the 2 Jan noon deploy.
