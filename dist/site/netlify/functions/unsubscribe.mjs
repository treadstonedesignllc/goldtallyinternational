// GET shows one button; only POST deletes the alert (link scanners only GET). POST also serves RFC 8058 one-click unsubscribe.
import { alerts, SITE, ALERT_ID, actionPage, actionButton } from "../lib/gt.mjs";
export default async (req) => {
  const id = new URL(req.url).searchParams.get("id") || "";
  if (!ALERT_ID.test(id)) return actionPage("Link not recognised", `<p>This unsubscribe link is not complete. Open the link from your email again, or write to us through the <a href="${SITE}/contact/" style="color:#7A5A12">contact page</a> and we will remove you.</p>`, 400);
  if (req.method === "POST") {
    await alerts().delete(id);
    return actionPage("You are unsubscribed", "<p>Your Gold Tally International alert and emails have been removed.</p>");
  }
  return actionPage("Unsubscribe from gold price emails", `<p>Press the button to remove your Gold Tally International price alert and stop its emails.</p>${actionButton("/.netlify/functions/unsubscribe", id, "Unsubscribe")}`);
};
