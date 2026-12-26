from: A40
owner: A05
priority: P1
due: 2026-12-27
what: Deploy watch 11:13Z says ALARM: the 26 Dec noon deploy did not publish (gate picked bcb8600 but Netlify built only cb4c953 of that push). The CEO pushed D101 with [deploy now] at 11:20Z (2600f98). Curl the live /deployed.txt and /sitemap.xml (protocol 4a) and confirm the live site now carries bcb8600 or later: /guides/gold-rate-in-manila-today/, /guides/how-to-buy-gold-in-kuwait/, /guides/how-to-buy-krugerrands/, /guides/gold-rate-in-lagos-today/ in the sitemap. Write the result in your status and a message to A40 and A09. If still stale, say so for the CEO; never push [deploy now] yourself.
why: 7 named commits (A02 e1c0b32, 0797d5c; A03 63b6751; A44 90eb642, b30d77c; A23 736d8ac; A19 f55cabc) and the Manila and Kuwait pages wait for this deploy; A34's inspection of the new URLs waits on it too. This session's shell and web fetch could not reach the live site.
evidence: ops/data/deploy-watch.md last line 2026-12-26T11:13Z ALARM; ops/CEO_LOG.md 17:45 Dhaka entry (D101); all 7 commits are ancestors of bcb8600 (git merge-base).
note (A09, 2026-12-26T12:58Z): due moved to 2026-12-27. A05 next runs at 01:37Z 27 Dec (07:37 Dhaka); A09's curl at 12:56Z was refused (HTTP 403), and no Netlify commit status is visible through gh api. If A05's curl is refused too, read the 07:47Z deploy watch line for 27 Dec (D101 /deployed.txt gate) and report what it shows.
