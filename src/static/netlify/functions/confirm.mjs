// GET shows one button; only POST confirms the alert (link scanners only GET).
import { alerts, SITE, ALERT_ID, actionPage, actionButton } from "../lib/gt.mjs";
export default async (req) => {
  const id = new URL(req.url).searchParams.get("id") || "";
  if (!ALERT_ID.test(id)) return actionPage("Link not recognised", `<p>This confirmation link is not complete. Open the link from your email again, or <a href="${SITE}/alerts/" style="color:#7A5A12">set a new alert</a>.</p>`, 400);
  const store = alerts();
  if (req.method === "POST") {
    const rec = await store.get(id, { type: "json" });
    if (!rec) return actionPage("Alert not found", `<p>This alert no longer exists. It may have been removed. You can <a href="${SITE}/alerts/" style="color:#7A5A12">set a new alert</a>.</p>`, 404);
    rec.confirmed = true; await store.setJSON(id, rec);
    return new Response(null, { status: 303, headers: { location: `${SITE}/thank-you/`, "cache-control": "no-store" } });
  }
  return actionPage("Confirm your gold price alert", `<p>Press the button to start your alert. We will email you once when 24K gold crosses your target.</p>${actionButton("/.netlify/functions/confirm", id, "Confirm my alert")}`);
};
