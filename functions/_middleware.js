// Host canonicalisation: www.lastcallfurnishings.com -> https://lastcallfurnishings.com (301).
// http -> https is already handled by Cloudflare (Always Use HTTPS). Everything else passes through
// to static assets, _redirects and _headers unchanged.
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === "www.lastcallfurnishings.com") {
    url.hostname = "lastcallfurnishings.com";
    url.protocol = "https:";
    url.port = "";
    return Response.redirect(url.toString(), 301);
  }
  return context.next();
}
