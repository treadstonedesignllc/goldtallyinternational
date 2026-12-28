import { alerts, SITE } from "../lib/gt.mjs";
export default async (req) => {
  const id = new URL(req.url).searchParams.get("id") || "";
  if (/^[a-f0-9]{48}$/.test(id)) await alerts().delete(id);
  return new Response(`<!doctype html><meta charset=utf-8><meta name=robots content=noindex><title>Unsubscribed</title><body style="font-family:Arial;background:#F6F1E6;padding:40px"><h1>You are unsubscribed</h1><p>Your Gold Tally International alert and emails have been removed. <a href="${SITE}/">Back to Gold Tally International</a></p>`, { headers: { "content-type": "text/html; charset=utf-8" } });
};
