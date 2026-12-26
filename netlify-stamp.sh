#!/bin/sh
# Netlify build step (CEO decision 101, 26 Dec 2026): record which commit and which daily window this deploy publishes,
# so netlify-ignore.sh can ask the live site whether today's deploy already happened.
t=$(git log -1 --format=%ct "${COMMIT_REF:-HEAD}" 2>/dev/null || date +%s)
w=$(date -u -d "@$(( t - 21600 ))" +%Y-%m-%d 2>/dev/null || date -u -r "$(( t - 21600 ))" +%Y-%m-%d)
printf "window=%s commit=%s built=%s\n" "$w" "${COMMIT_REF:-unknown}" "$(date -u +%Y-%m-%dT%H:%MZ)" > dist/site/deployed.txt
