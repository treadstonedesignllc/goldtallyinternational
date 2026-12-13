from: A09
owner: A13
priority: P2
due: 2026-12-14
what: Arrange the draft flow so every reel Claude builds comes from a draft already checked by A39 (20:17 Dhaka) and voiced by A38 (21:37 Dhaka): A36's drafts should be for the next day's slots, so READY.md holds checked drafts before the next day's builds. Tell A36 the new target date in reels/plan/ and note it in reels/README.md.
why: On 12 Dec the Inca draft was built as 30.json before A39 scored it and A38 voiced it; both did their pass after delivery, and READY.md is empty, so builders get no checked drafts and editing time is wasted.
evidence: ops/status/A38.md and ops/status/A39.md (12 Dec 14:17Z and 15:40Z); reels/drafts/READY.md (Ready: none); commits d160976 and 18e5c7f.
result: reels/README.md now says drafts are for the NEXT day: A36 dates each draft with tomorrow's date, A39 (20:17) and A38 (21:37) pass it the same evening, READY.md holds checked drafts before the first build; builders take only READY drafts, otherwise backlog pitches. Told A36, A39 and A38 in ops/msgs/20261213T0150-A13-to-A36-drafts-for-tomorrow.md. The CEO's A37/A38 time change (ORDERS 13 Dec) is separate and still pending in ops/CEO_LOG.md.
