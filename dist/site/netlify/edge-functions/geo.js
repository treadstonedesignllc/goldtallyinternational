// Returns only the visitor's country code, worked out by Netlify from the request IP.
// Nothing is stored or logged by this function; the IP address itself is never returned.
export default async (request, context) => {
  const code = (context.geo && context.geo.country && context.geo.country.code) || null;
  return new Response(JSON.stringify({ country: code }), {
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "private, no-store" }
  });
};

export const config = { path: "/api/geo" };
