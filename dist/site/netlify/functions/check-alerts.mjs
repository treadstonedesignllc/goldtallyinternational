// Scheduled every 30 minutes (see netlify.toml). Emails each confirmed alert once when 24K crosses its target.
import { alerts, getSnapshot, sendEmail, emailShell, SITE, OZT } from "../lib/gt.mjs";

export default async () => {
  let snap;
  try { snap = await getSnapshot(60); } catch (e) { console.log("no feed:", e.message); return; }
  const store = alerts();
  const { blobs } = await store.list();
  for (const b of blobs) {
    const a = await store.get(b.key, { type: "json" });
    if (!a || !a.confirmed || !a.target || !snap.fx[a.currency]) continue;
    const perGram = snap.usdPerOz / OZT * snap.fx[a.currency];
    const side = perGram >= a.target ? "above" : "below";
    if (a.lastSide && a.lastSide !== side) {
      const when = new Date(snap.updated).toUTCString();
      const price = perGram.toLocaleString("en-US", { style: "currency", currency: a.currency });
      try {
        const unsub = `${SITE}/.netlify/functions/unsubscribe?id=${a.id}`;
        await sendEmail({ to: a.email, headers: { "List-Unsubscribe": `<${unsub}>`, "List-Unsubscribe-Post": "List-Unsubscribe=One-Click" }, subject: `Gold has reached your ${a.currency} alert price`,
          html: emailShell("Your price alert", `<p>24K gold is now <b>${price}</b> per gram, ${side} your target of ${a.target}.</p>
<p style="font-size:13px;color:#5A5246">Source: ${snap.source}. Updated ${when}. Spot-based price before tax and making charges.</p>
<p><a href="${SITE}/gold-price/">See today's prices</a> · <a href="${unsub}">Unsubscribe</a></p>`) });
        a.target = null; // one alert, sent once
      } catch (e) { console.log("send failed", e.message); }
    }
    a.lastSide = side;
    await store.setJSON(a.id, a);
  }
};
