// GET /.netlify/functions/prices  -> current snapshot for the browser (cached 60 s)
// GET /.netlify/functions/prices?history=1 -> { points: [{ d, p }] } daily USD closes, if your provider supplies them
import { json, getSnapshot, cache } from "../lib/gt.mjs";

export default async (req) => {
  try {
    const url = new URL(req.url);
    if (url.searchParams.get("history")) {
      const h = await cache().get("history", { type: "json" });
      if (!h) return json({ error: "history not available" }, 503);
      return json(h, 200, { "cache-control": "public, max-age=3600" });
    }
    const snap = await getSnapshot(Number(process.env.FEED_CACHE_SECONDS || 60));
    return json(snap, 200, { "cache-control": "public, max-age=30" });
  } catch (e) {
    // The site falls back to its labelled example figures when this fails.
    return json({ error: "feed unavailable" }, 503, { "cache-control": "no-store" });
  }
};
