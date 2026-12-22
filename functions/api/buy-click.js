/**
 * Buy-click notice for lastcallfurnishings.com.
 * When a shopper clicks Buy and the SKU's Stripe link in checkout.js is null,
 * the client beacons here and we email Joshua so he can turn that link on.
 */
const NOTIFY_TO = "joshuaofisrael@gmail.com";
const BOT_UA = /bot|crawler|spider|crawl|headless|wget|curl|python-requests|httpclient|scrapy|preview/i;
const SITE = "https://lastcallfurnishings.com";

function json(body, status) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": "no-store",
      "x-robots-tag": "noindex, nofollow",
      "access-control-allow-origin": SITE,
    },
  });
}

function clip(value, max) {
  return String(value == null ? "" : value).trim().slice(0, max);
}

function formatET(d) {
  return new Intl.DateTimeFormat("en-US", {
    timeZone: "America/New_York",
    weekday: "long",
    year: "numeric",
    month: "short",
    day: "numeric",
    hour: "numeric",
    minute: "2-digit",
    second: "2-digit",
    hour12: true,
    timeZoneName: "short",
  }).format(d);
}

function money(price) {
  const n = Number(String(price).replace(/[^0-9.]/g, ""));
  if (!Number.isFinite(n) || n <= 0) return clip(price, 20) || "(not listed)";
  return "$" + n.toLocaleString("en-US", { maximumFractionDigits: 0 });
}

async function rateLimited(key, ttlSeconds) {
  try {
    const cache = caches.default;
    const req = new Request("https://rate-limit.lastcallfurnishings.com/" + encodeURIComponent(key));
    if (await cache.match(req)) return true;
    await cache.put(
      req,
      new Response("1", { headers: { "Cache-Control": "max-age=" + ttlSeconds } })
    );
  } catch (err) {
    console.log("rate_limit_error", String(err));
  }
  return false;
}

export async function onRequestOptions() {
  return new Response(null, {
    status: 204,
    headers: {
      "access-control-allow-origin": SITE,
      "access-control-allow-methods": "POST, OPTIONS",
      "access-control-allow-headers": "content-type, accept",
      "access-control-max-age": "86400",
    },
  });
}

export async function onRequestPost(context) {
  const request = context.request;
  const ua = request.headers.get("User-Agent") || "";
  const ip = request.headers.get("CF-Connecting-IP") || "";

  if (!ua || BOT_UA.test(ua)) {
    return json({ ok: true, ignored: "bot" });
  }

  let data = {};
  try {
    const ctype = request.headers.get("Content-Type") || "";
    if (ctype.includes("application/json") || ctype.includes("text/plain") || !ctype) {
      const text = await request.text();
      data = text ? JSON.parse(text) : {};
    } else if (ctype.includes("form")) {
      const form = await request.formData();
      form.forEach((v, k) => { data[k] = v; });
    } else {
      const text = await request.text();
      data = text ? JSON.parse(text) : {};
    }
  } catch {
    return json({ ok: false, error: "Invalid body." }, 400);
  }

  const sku = clip(data.sku, 80);
  if (!sku || !/^[A-Za-z0-9_-]+$/.test(sku)) {
    return json({ ok: false, error: "Missing sku." }, 400);
  }

  const isTest = data.test === true || data.test === "true" || data.test === 1 || data.test === "1";
  const name = clip(data.name, 160) || sku;
  const priceStr = money(data.price);
  const page = clip(data.page || data.from_path, 300);
  const now = new Date();
  const timeEt = formatET(now);

  // Dedupe bursts: same IP+SKU for 30 minutes; any SKU from one IP within 20s.
  // Test notices still go through once, but share the same limits.
  if (await rateLimited("sku:" + ip + ":" + sku + (isTest ? ":test" : ""), 1800)) {
    return json({ ok: true, deduped: true });
  }
  if (!isTest && (await rateLimited("ip:" + ip, 20))) {
    return json({ ok: true, deduped: true });
  }

  const subject =
    (isTest ? "[TEST] " : "") + "[Last Call] Buy click: " + name + " — " + priceStr;

  const notice = isTest
    ? "THIS IS A TEST NOTIFICATION from the Last Call Furnishings buy-click setup. No shopper clicked Buy. You can ignore this."
    : "Someone clicked Buy on lastcallfurnishings.com. Stripe checkout is currently off, so they were sent to the reserved page and were not charged. Turn this SKU's Stripe link on in checkout.js if you want to take payment.";

  const howToEnable =
    'In /workspace/dropship/site/checkout.js set this line, then redeploy:\n  ' +
    (sku.includes("-") ? JSON.stringify(sku) : sku) +
    ': "https://buy.stripe.com/YOUR_LIVE_LINK",';

  const payload = {
    _subject: subject,
    _template: "box",
    _captcha: "false",
    notice: notice,
    product: name,
    sku: sku,
    price: priceStr,
    page: page,
    time_et: timeEt,
    time_utc: now.toISOString(),
    how_to_enable: howToEnable,
    test: isTest ? "YES — this is a test" : "no",
    site: SITE,
  };

  console.log("buy_click", JSON.stringify({ sku, name, price: priceStr, page, timeEt, isTest, ip }));

  let emailed = false;
  let emailDetail = "";
  try {
    const mail = await fetch("https://formsubmit.co/ajax/" + NOTIFY_TO, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json",
        Origin: SITE,
        Referer: SITE + "/",
      },
      body: JSON.stringify(payload),
    });
    const text = await mail.text();
    console.log("email_forward_status", mail.status, text.slice(0, 300));
    let parsed = {};
    try { parsed = JSON.parse(text); } catch {}
    emailed = mail.ok && String(parsed.success).toLowerCase() === "true";
    emailDetail = String(parsed.message || "").slice(0, 200);
  } catch (err) {
    console.log("email_forward_failed", String(err));
    emailDetail = String(err).slice(0, 200);
  }

  return json({ ok: true, emailed, detail: emailDetail });
}

export async function onRequestGet() {
  return new Response("Method not allowed", { status: 405 });
}
