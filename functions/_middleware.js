// Host canonicalisation: www.lastcallfurnishings.com -> https://lastcallfurnishings.com (301).
// Also surfaces Sec-GPC to HTML via a response header rewrite hint meta injection for consent.js.
// http -> https is already handled by Cloudflare (Always Use HTTPS).
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === "www.lastcallfurnishings.com") {
    url.hostname = "lastcallfurnishings.com";
    url.protocol = "https:";
    url.port = "";
    return Response.redirect(url.toString(), 301);
  }

  const response = await context.next();
  const gpc = context.request.headers.get("Sec-GPC");
  if (gpc !== "1") return response;

  const contentType = response.headers.get("content-type") || "";
  if (!contentType.includes("text/html")) {
    const headers = new Headers(response.headers);
    headers.set("X-LCF-GPC", "1");
    return new Response(response.body, {
      status: response.status,
      statusText: response.statusText,
      headers
    });
  }

  const html = await response.text();
  if (html.includes('name="lcf-gpc"')) {
    const headers = new Headers(response.headers);
    headers.set("X-LCF-GPC", "1");
    return new Response(html, {
      status: response.status,
      statusText: response.statusText,
      headers
    });
  }

  const injected = html.replace(
    /<head([^>]*)>/i,
    '<head$1><meta name="lcf-gpc" content="1">'
  );
  const headers = new Headers(response.headers);
  headers.set("X-LCF-GPC", "1");
  headers.delete("content-length");
  return new Response(injected, {
    status: response.status,
    statusText: response.statusText,
    headers
  });
}
