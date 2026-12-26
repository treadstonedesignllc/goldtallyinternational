#!/bin/sh
# Netlify runs this before every deploy. Exit 0 = skip, exit 1 = deploy.
# Owner's decision (11 Dec 2026): the site goes live ONCE A DAY, with the first build after 12:00 PM Dhaka (06:00 UTC)
# that carries a site change. Each deploy costs 15 Netlify credits. "[deploy now]" in a commit message deploys at once (CEO only).
# CEO decision 101 (26 Dec): Netlify builds only the newest commit of each push, so a gate that judges single commits can miss
# the day. The live site now carries /deployed.txt (written by netlify-stamp.sh at build time): the gate skips when today's
# window was already deployed, or when nothing under the site changed since the deployed commit; otherwise it deploys.
case "$(git log -1 --format=%B "$COMMIT_REF" 2>/dev/null)" in *"[deploy now]"*) exit 1;; esac
SITE="dist/site netlify.toml package.json netlify-stamp.sh"
t=$(git log -1 --format=%ct "$COMMIT_REF")
window=$(date -u -d "@$(( t - 21600 ))" +%Y-%m-%d)
live=$(curl -fsS --max-time 15 https://www.goldtallyinternational.com/deployed.txt 2>/dev/null)
lw=$(printf "%s" "$live" | sed -n 's/.*window=\([0-9-]*\).*/\1/p')
lc=$(printf "%s" "$live" | sed -n 's/.*commit=\([0-9a-f]*\).*/\1/p')
if [ -n "$lw" ] && [ -n "$lc" ]; then
  [ "$lw" = "$window" ] && exit 0                       # today's window already deployed
  if git cat-file -e "$lc" 2>/dev/null; then
    git diff --quiet "$lc" "$COMMIT_REF" -- $SITE && exit 0   # nothing new for the site since the live deploy
  fi
  exit 1
fi
# No stamp readable: fall back to the git-only rule (decision 87).
git cat-file -e "$COMMIT_REF^" 2>/dev/null || exit 1
git diff --quiet "$COMMIT_REF^" "$COMMIT_REF" -- $SITE && exit 0
noon=$(( (t - 21600) / 86400 * 86400 + 21600 ))
earlier=$(git log -1 --format=%H --since="@$noon" "$COMMIT_REF^" -- $SITE)
[ -n "$earlier" ] && exit 0
exit 1
