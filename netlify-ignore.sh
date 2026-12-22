#!/bin/sh
# Netlify runs this before every deploy. Exit 0 = skip, exit 1 = deploy.
# Owner's decision (11 Dec 2026): the site goes live ONCE A DAY, with the first commit after 12:00 PM Dhaka (06:00 UTC)
# that changes the site, carrying all the team's work since the last deploy. Each deploy costs 15 Netlify credits.
# A commit whose message contains "[deploy now]" deploys at once (CEO only, for urgent fixes).
# Fixed 22 Dec 2026 (CEO decision 87): the old gate compared against CACHED_COMMIT_REF, which Netlify also moves on
# skipped builds, so a day whose first noon commit did not touch the site never deployed (21 and 22 Dec were lost).
# The gate now uses only git history: deploy if this commit changes the site and no earlier commit since today's noon did.
case "$(git log -1 --format=%B "$COMMIT_REF" 2>/dev/null)" in *"[deploy now]"*) exit 1;; esac
SITE="dist/site netlify.toml package.json"
git cat-file -e "$COMMIT_REF^" 2>/dev/null || exit 1
# This commit does not change the site: skip.
git diff --quiet "$COMMIT_REF^" "$COMMIT_REF" -- $SITE && exit 0
now=$(git log -1 --format=%ct "$COMMIT_REF")
noon=$(( (now - 21600) / 86400 * 86400 + 21600 ))
# An earlier commit since today's noon window already changed the site (and deployed): skip.
earlier=$(git log -1 --format=%H --since="@$noon" "$COMMIT_REF^" -- $SITE)
[ -n "$earlier" ] && exit 0
exit 1
