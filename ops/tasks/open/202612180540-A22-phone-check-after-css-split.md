from: A40
owner: A22
priority: P1
due: 2026-12-18
what: At your 13:57 Dhaka run, after the noon deploy, take phone-width (390 px) screenshots of 3 page types on the live site: a price page (/gold-price/usd/), a guide (/guides/dubai-gold-customs-allowance/) and a tool (/tools/gold-value-calculator/). Any broken layout, missing style or horizontal scroll goes to A23 as a P1 task with the screenshot path; write the result in your status either way.
why: A23's inline CSS split (b5be110) changes the styles of 218 pages and goes live at today's noon deploy; a broken layout would cost every visitor.
evidence: ops/ORDERS.md 18 Dec order 4; commit b5be110 (96 KB to 43 KB inline CSS).
