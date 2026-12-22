#!/bin/sh
# Deploy watchdog (CEO decision 88, 22 Dec 2026). Runs on GitHub Actions at 13:47 Dhaka, after the daily noon deploy.
# The live sitemap must match a version of dist/site/sitemap.xml committed after the last noon window opened,
# whenever the sitemap changed since then. If the live site is still on an older sitemap, the daily deploy did not
# happen: write the alarm to ops/data/deploy-watch.md and fail, so the failure email and every agent see it.
set -e
curl -fsSL --retry 3 https://www.goldtallyinternational.com/sitemap.xml -o /tmp/live.xml
noon=$(( ($(date +%s) - 21600) / 86400 * 86400 + 21600 ))
match=""
for c in $(git log --format=%H -- dist/site/sitemap.xml | head -400); do
  if git show "$c:dist/site/sitemap.xml" | cmp -s - /tmp/live.xml; then match=$c; break; fi
done
newer_before_noon=""
if [ -n "$match" ]; then
  newer_before_noon=$(git log -1 --format=%H --until="@$noon" "$match..HEAD" -- dist/site/sitemap.xml)
fi
now=$(date -u +%Y-%m-%dT%H:%MZ)
if [ -z "$match" ] || [ -n "$newer_before_noon" ]; then
  when=$( [ -n "$match" ] && git log -1 --format=%cI "$match" || echo unknown )
  printf -- "- %s ALARM: live site is stale (live sitemap matches the commit of %s); the daily deploy did not publish. CEO: check Netlify deploys today.\n" "$now" "$when" >> ops/data/deploy-watch.md
  echo "STALE"; exit 1
fi
printf -- "- %s ok: live site matches %s\n" "$now" "$(git log -1 --format=%cI "$match")" >> ops/data/deploy-watch.md
echo OK
