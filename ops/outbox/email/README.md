# Email outbox (A17, Email and Newsletter Manager)

- `<YYYY-MM-DD>.md`: the email version of each issue of The Weekly Gold Tally (subject, preview text, body). Drafts only; nothing is sent by agents.
- Each issue is generated from `build/newsletter/<date>.json`, which also builds the web edition at /newsletter/<date>/:
  `python3 build/content_newsletter.py <date> > ops/outbox/email/<date>.md`

## Sign-up flow plan (waits for the owner)
No form that collects email addresses is on the site, and none will be added until the owner chooses an email provider.
When the owner has chosen one:
1. Owner creates the account, verifies the sending domain (SPF, DKIM, DMARC on goldtallyinternational.com) and sets the sender postal address. Agents do not touch DNS or accounts.
2. Double opt-in only: the sign-up confirms by email before any newsletter is sent.
3. One small inline form at the end of the /newsletter/ page and in the aside of each issue, asking for the email address only. No popup, no blocking dialog, no pre-ticked boxes.
4. Every email carries a one-click unsubscribe link and the web edition link; no tracking pixels or tracking parameters added by us.
5. The privacy page already describes the newsletter; A17 asks the owner to confirm the provider name is added there before the form goes live.
