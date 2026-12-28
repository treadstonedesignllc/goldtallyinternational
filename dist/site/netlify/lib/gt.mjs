// Shared helpers for Gold Tally International functions. Nothing here runs until the environment variables are set in Netlify.
import { getStore } from "@netlify/blobs";

export const SITE = process.env.SITE_URL || "https://www.goldtallyinternational.com";
export const FROM = process.env.EMAIL_FROM || "Gold Tally International <alerts@goldtallyinternational.com>";
export const OZT = 31.1034768;

export const alerts = () => getStore("alerts");
export const cache = () => getStore("price-cache");

export function json(body, status = 200, extra = {}) {
  return new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", ...extra } });
}

export function token() {
  const a = new Uint8Array(24);
  crypto.getRandomValues(a);
  return Array.from(a, (b) => b.toString(16).padStart(2, "0")).join("");
}

/* ---- email: set EMAIL_PROVIDER to resend, postmark or brevo, and EMAIL_API_KEY ---- */
export async function sendEmail({ to, subject, html, headers = {} }) {
  const key = process.env.EMAIL_API_KEY;
  const provider = (process.env.EMAIL_PROVIDER || "").toLowerCase();
  if (!key || !provider) throw new Error("Email provider not configured");
  let r;
  if (provider === "resend") {
    r = await fetch("https://api.resend.com/emails", { method: "POST", headers: { Authorization: `Bearer ${key}`, "content-type": "application/json" }, body: JSON.stringify({ from: FROM, to: [to], subject, html, ...(Object.keys(headers).length ? { headers } : {}) }) });
  } else if (provider === "postmark") {
    r = await fetch("https://api.postmarkapp.com/email", { method: "POST", headers: { "X-Postmark-Server-Token": key, "content-type": "application/json", Accept: "application/json" }, body: JSON.stringify({ From: FROM, To: to, Subject: subject, HtmlBody: html, MessageStream: "outbound", ...(Object.keys(headers).length ? { Headers: Object.entries(headers).map(([Name, Value]) => ({ Name, Value })) } : {}) }) });
  } else if (provider === "brevo") {
    const m = FROM.match(/^(.*)<(.+)>$/);
    r = await fetch("https://api.brevo.com/v3/smtp/email", { method: "POST", headers: { "api-key": key, "content-type": "application/json" }, body: JSON.stringify({ sender: { name: m ? m[1].trim() : "Gold Tally International", email: m ? m[2] : FROM }, to: [{ email: to }], subject, htmlContent: html, ...(Object.keys(headers).length ? { headers } : {}) }) });
  } else throw new Error("Unknown EMAIL_PROVIDER");
  if (!r.ok) throw new Error(`Email failed: ${r.status}`);
}

export function emailShell(title, inner) {
  return `<div style="font-family:Arial,sans-serif;background:#F6F1E6;padding:24px"><div style="max-width:520px;margin:auto;background:#fff;border-radius:12px;overflow:hidden">
<div style="background:#0F0E0C;padding:16px 22px"><img src="${SITE}/assets/img/logo.png" width="207" height="44" alt="Gold Tally International" style="display:block"></div>
<div style="padding:22px;color:#0F0E0C;font-size:15px;line-height:1.6"><h1 style="font:700 22px Georgia,serif;margin:0 0 12px">${title}</h1>${inner}</div>
<div style="padding:14px 22px;background:#EBE1CB;font-size:12px;color:#5A5246">Gold Tally International, operated by Treadstone Design LLC, Dubai. Information only, not financial advice. No price predictions.</div></div></div>`;
}

/* ---- price feed: pick a provider, then fill in fetchProviderSnapshot() ----
   Must return { usdPerOz, prevUsdPerOz, silverUsdPerOz, fx: { USD: 1, EUR: 0.86, ... }, updated: ISO string, source: "Provider name" } */
export async function fetchProviderSnapshot() {
  const provider = process.env.GOLD_FEED_PROVIDER;
  if (!provider) throw new Error("Price feed not configured");
  // The adapter for the chosen licensed provider goes here (GOLD_FEED_API_KEY, FX_FEED_API_KEY).
  throw new Error(`No adapter written yet for provider: ${provider}`);
}

export async function getSnapshot(maxAgeSeconds = 60) {
  const store = cache();
  const hit = await store.get("latest", { type: "json" });
  if (hit && Date.now() - hit.fetchedAt < maxAgeSeconds * 1000) return hit.data;
  const data = await fetchProviderSnapshot();
  await store.setJSON("latest", { fetchedAt: Date.now(), data });
  return data;
}

/* ---- one-button pages for emailed links (A29, 28 Dec 2026) ----
   Mail security scanners open every link in an email before the reader does, so a GET never changes an alert:
   it shows one button, and only the POST from that button (or a mail client's RFC 8058 one-click POST) acts. */
export const ALERT_ID = /^[a-f0-9]{48}$/;
export function actionPage(title, inner, status = 200) {
  return new Response(`<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><meta name=robots content=noindex><title>${title}</title>
<body style="font-family:Arial,sans-serif;background:#F6F1E6;color:#0F0E0C;margin:0;padding:24px 16px"><main style="max-width:520px;margin:auto;background:#fff;border-radius:12px;padding:22px;line-height:1.6;font-size:16px">
<h1 style="font:700 24px Georgia,serif;margin:0 0 12px">${title}</h1>${inner}
<p style="margin-top:18px"><a href="${SITE}/" style="color:#7A5A12">Back to Gold Tally International</a></p></main></body></html>`,
    { status, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex", "referrer-policy": "no-referrer" } });
}
export function actionButton(action, id, label) {
  return `<form method=post action="${action}?id=${id}"><button type=submit style="background:#C9A24B;color:#0F0E0C;border:0;border-radius:8px;padding:12px 18px;font:700 16px Arial,sans-serif;min-height:44px;cursor:pointer">${label}</button></form>`;
}
