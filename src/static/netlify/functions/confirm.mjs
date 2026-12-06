import { alerts, SITE } from "../lib/gt.mjs";
export default async (req) => {
  const id = new URL(req.url).searchParams.get("id") || "";
  const store = alerts();
  const rec = /^[a-f0-9]{48}$/.test(id) ? await store.get(id, { type: "json" }) : null;
  if (rec) { rec.confirmed = true; await store.setJSON(id, rec); }
  return Response.redirect(`${SITE}/thank-you/`, 302);
};
