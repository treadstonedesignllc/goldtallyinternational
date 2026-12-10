#!/bin/sh
# Netlify runs this before every deploy. Exit 0 = skip, exit 1 = deploy.
# Each production deploy costs 15 Netlify credits (Personal plan: 1,000 a month), and ~40 agents commit all day,
# so the site deploys at most once every 12 hours (about 2 a day, 900 credits a month), batching everyone's work. (CEO, 10 Dec 2026)
# A commit whose message contains "[deploy now]" deploys at once (CEO only, for urgent fixes).
MIN_GAP=43200
case "$(git log -1 --format=%B "$COMMIT_REF" 2>/dev/null)" in *"[deploy now]"*) exit 1;; esac
# Skip if nothing on the site changed since the last deploy.
if git cat-file -e "$CACHED_COMMIT_REF" 2>/dev/null; then
  git diff --quiet "$CACHED_COMMIT_REF" "$COMMIT_REF" -- dist/site netlify.toml package.json && exit 0
  last=$(git log -1 --format=%ct "$CACHED_COMMIT_REF"); now=$(git log -1 --format=%ct "$COMMIT_REF")
  [ $((now - last)) -lt $MIN_GAP ] && exit 0
fi
exit 1
