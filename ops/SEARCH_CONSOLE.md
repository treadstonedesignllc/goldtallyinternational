# Connecting Google Search Console (one-time, owner only)

The General Manager checks Search Console every 6 hours from data that a GitHub workflow pulls with a read-only key.
The key is stored only as a GitHub secret. No agent ever sees it.

1. Google Cloud Console (console.cloud.google.com): create a project, for example "Gold Tally".
2. APIs and Services > Library: enable "Google Search Console API".
3. IAM and Admin > Service accounts: create a service account (no roles needed). Open it > Keys > Add key > JSON. A .json file downloads.
4. Search Console > goldtallyinternational.com > Settings > Users and permissions > Add user: paste the service account's email (ends in .iam.gserviceaccount.com), permission "Restricted".
5. GitHub > treadstonedesignllc/goldtallyinternational > Settings > Secrets and variables > Actions > New repository secret: name `GSC_SERVICE_ACCOUNT_JSON`, value: the whole content of the .json file. Then delete the .json file from your computer.

The next run of the "Search Console" workflow (or Actions > Search Console > Run workflow) fills ops/data/gsc/.
