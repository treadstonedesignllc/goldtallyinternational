/* Gold Tally International configuration: the one place to control the live price feed.
 *
 * CURRENT SETUP (free): gold and silver from xaus.com, currency rates from ExchangeRate-API's open
 * access endpoint. Both are free and need no key. ExchangeRate-API requires the visible link
 * "Rates By Exchange Rate API", which the site prints in every price stamp and in the footer.
 *
 * TO UPGRADE LATER to a paid feed: set mode to "function" and follow the steps below.
 *
 * HOW THE LIVE FEED WORKS
 * The browser never talks to the price provider directly, so the API key stays secret.
 * 1. Choose a licensed gold price and currency provider.
 * 2. In Netlify: Site configuration > Environment variables, add
 *      GOLD_FEED_PROVIDER   (name of the adapter in netlify/functions/prices.mjs)
 *      GOLD_FEED_API_KEY    (your key)
 *      FX_FEED_API_KEY      (if your currency feed is separate)
 * 3. Set feed.enabled below to true and redeploy.
 *
 * Until feed.enabled is true, every page uses the example set in data.js and labels it
 * "Example figures, not live". Nothing on the site will present those numbers as live.
 */
window.GT = window.GT || {};
GT.config = {
  siteName: "Gold Tally International",
  defaultCurrency: "USD",
  feed: {
    enabled: true,
    // "direct": the browser reads two free public sources (works with drag-and-drop deploys).
    // "function": the browser reads /.netlify/functions/prices, which proxies a paid feed with a secret key.
    mode: "direct",
    spotUrl: "https://xaus.com/api/v1/spot",          // gold and silver spot, USD per troy ounce
    historyUrl: "https://xaus.com/api/v1/history",    // daily gold closes, up to 5 years
    fxUrl: "https://open.er-api.com/v6/latest/USD",   // currency rates, updated daily (attribution required)
    endpoint: "/.netlify/functions/prices",
    historyEndpoint: "/.netlify/functions/prices?history=1",
    cacheSeconds: 60,
    sourceLabel: "xaus.com"
  },
  forms: {
    // Netlify Forms handle alerts, newsletter and contact from day one.
    endpoint: "/"
  }
};
