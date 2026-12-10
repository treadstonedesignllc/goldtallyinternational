// Runs automatically after every successful Netlify deploy. Tells IndexNow (Bing, Yandex, Seznam,
// Naver and others; Bing's index feeds ChatGPT search and Copilot) about pages that changed today.
const SITE = "https://www.goldtallyinternational.com";
const KEY = "e10b2b1eec46931d0d08e2c29e04b2d0";

export const handler = async () => {
  try {
    const xml = await (await fetch(SITE + "/sitemap.xml", { headers: { "cache-control": "no-cache" } })).text();
    // Builds stamp lastmod with the build machine date (Asia/Dhaka, UTC+6), so compare in that zone, not UTC.
    const today = new Date().toLocaleDateString("en-CA", { timeZone: "Asia/Dhaka" });
    const urls = new Set();
    for (const m of xml.matchAll(/<loc>([^<]+)<\/loc><lastmod>([^<]+)<\/lastmod>/g)) {
      // lastmod changes only when a page's content changes (build/build.py), except live price pages, which change daily by design.
      if (m[2] === today && !m[1].includes("/gold-price/") && !m[1].includes("/gold-market-signal/")) urls.add(m[1]);
    }
    // Live pages: only when their text changed today (new section, FAQ, brief), not for new figures alone.
    try {
      const live = await (await fetch(SITE + "/data/indexnow-live.json", { headers: { "cache-control": "no-cache" } })).json();
      for (const [path, day] of Object.entries(live)) if (day === today) urls.add(SITE + path);
    } catch (e) {
      console.log("indexnow-live.json unreadable", e.message);
    }
    if (!urls.size) return { statusCode: 200, body: "IndexNow: nothing changed today" };
    const res = await fetch("https://api.indexnow.org/indexnow", {
      method: "POST",
      headers: { "content-type": "application/json; charset=utf-8" },
      body: JSON.stringify({ host: "www.goldtallyinternational.com", key: KEY, keyLocation: `${SITE}/${KEY}.txt`, urlList: [...urls].slice(0, 1000) }),
    });
    console.log("IndexNow", res.status, urls.size, "urls");
    return { statusCode: 200, body: `IndexNow ${res.status}, ${urls.size} urls` };
  } catch (e) {
    console.log("IndexNow failed", e.message);
    return { statusCode: 200, body: "IndexNow failed: " + e.message };
  }
};
