#!/bin/sh
# Netlify runs this before every deploy. Exit 0 = skip, exit 1 = deploy.
# Owner's decision (11 Dec 2026): the site goes live ONCE A DAY, with the first commit after 12:00 PM Dhaka (06:00 UTC),
# carrying all the team's work since the last deploy. Each deploy costs 15 Netlify credits; one a day is about
# 450 a month, leaving room for traffic inside the 1,000 credits of the $9 plan.
# A commit whose message contains "[deploy now]" deploys at once (CEO only, for urgent fixes).
case "$(git log -1 --format=%B "$COMMIT_REF" 2>/dev/null)" in *"[deploy now]"*) exit 1;; esac
git cat-file -e "$CACHED_COMMIT_REF" 2>/dev/null || exit 1
# Nothing on the site changed since the last deploy: skip.
git diff --quiet "$CACHED_COMMIT_REF" "$COMMIT_REF" -- dist/site netlify.toml package.json && exit 0
now=$(git log -1 --format=%ct "$COMMIT_REF"); last=$(git log -1 --format=%ct "$CACHED_COMMIT_REF")
# Most recent 12:00 Dhaka (06:00 UTC) at or before this commit.
noon=$(( (now - 21600) / 86400 * 86400 + 21600 ))
# Deploy only if the last deploy was before today's noon window opened.
[ "$last" -lt "$noon" ] && exit 1
exit 0
