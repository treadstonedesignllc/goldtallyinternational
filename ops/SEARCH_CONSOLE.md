# Search Console connection (set up 10 December 2026)

Keyless and read-only. No key, password or secret exists anywhere.

- Google Cloud project: `gold-tally-search-console` (number 614114255857), owner: the owner's Google account.
- APIs on: Google Search Console API, IAM Service Account Credentials API, Security Token Service API.
- Robot account: `gsc-reader@gold-tally-search-console.iam.gserviceaccount.com` (no Cloud roles). Restricted user in Search Console for https://www.goldtallyinternational.com/.
- Workload Identity Federation: pool `github`, OIDC provider `github` (issuer https://token.actions.githubusercontent.com), condition `assertion.repository=='treadstonedesignllc/goldtallyinternational'`. Only this repository can act as the robot account.
- Workflow: `.github/workflows/search-console.yml` every 6 hours, writes `ops/data/gsc/latest.json` and `history.csv`.

To switch it off: remove the robot account from Search Console users, or disable the pool in Google Cloud.
