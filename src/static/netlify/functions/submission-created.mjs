// Runs automatically on every Netlify Forms submission. Stores price alerts and sends a confirmation email.
import { alerts, token, sendEmail, emailShell, SITE } from "../lib/gt.mjs";

export const handler = async (event) => {
  const { payload } = JSON.parse(event.body || "{}");
  if (!payload || payload.form_name !== "price-alerts") return { statusCode: 200 };
  const d = payload.data || {};
  const email = String(d.email || "").trim().toLowerCase();
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return { statusCode: 200 };
  const id = token();
  const rec = { id, email, currency: String(d.currency || "USD").slice(0, 3).toUpperCase(), target: Number(d.target) || null,
    weekly: d.weekly === "yes", confirmed: false, created: new Date().toISOString(), lastSide: null };
  await alerts().setJSON(id, rec);
  try {
    await sendEmail({ to: email, subject: "Confirm your Gold Tally International price alert",
      html: emailShell("Confirm your alert", `<p>Please confirm your ${rec.currency} gold price alert${rec.target ? ` at ${rec.target} per gram of 24K` : ""}.</p>
<p><a href="${SITE}/.netlify/functions/confirm?id=${id}" style="background:#C9A24B;color:#0F0E0C;padding:10px 16px;border-radius:8px;text-decoration:none;font-weight:700">Confirm my alert</a></p>
<p style="font-size:13px;color:#5A5246">If you did not ask for this, ignore this email and nothing will be sent.</p>`) });
  } catch (e) { console.log("confirmation not sent:", e.message); }
  return { statusCode: 200 };
};
