// Last Call Furnishings checkout.
// To take payment for a SKU, set its LINKS value to the live Stripe Payment Link
// (https://buy.stripe.com/...) and redeploy. Leave it null to notify Joshua of
// the click and send the shopper to /reserved (no charge).
// Example:
//   recliner: "https://buy.stripe.com/........",
const LINKS = {
  nightstand: null,
  bed: null,
  recliner: null,
  "queen-oak-platform-bed": null,
  "queen-spindle-platform-bed": "https://buy.stripe.com/dRm14o6Ig1VT3tt9Ukb3r21",
  "queen-metal-bamboo-bed": "https://buy.stripe.com/cNi9AU4A81VTe87aYob3r22",
  "full-upholstered-usb-bed": "https://buy.stripe.com/28E6oI2s0eIFd431nOb3r23",
  "queen-bedroom-set": null,
  "tufted-loveseat": null,
  "boucle-accent-chair": null,
  "lounge-chair": null,
  "tall-4-drawer-dresser": null,
  "wide-7-drawer-dresser": "https://buy.stripe.com/cNidRad6EaspbZZd6wb3r26",
  "rattan-dining-set": null,
  "live-edge-dining-table": "https://buy.stripe.com/8x200k7Mk9ol1ll4A0b3r27",
  "arch-storage-cabinet": null,
  "black-accent-cabinet": null,
  "rattan-tv-stand": null,
  "acacia-media-cabinet": "https://buy.stripe.com/cNi8wQeaIfMJ2pp4A0b3r28",
  "oak-2-drawer-nightstand": null,
  "teak-coffee-table": null,
  "bf-rubberwood-square-coffee-table": null,
  "bf-rattan-door-nightstand": null,
  "bf-wave-drawer-nightstand": null,
  "bf-fluted-nightstand": null,
  "bf-modular-floating-wall-shelf": null,
  "bf-three-tier-wall-shelf": null,
  "bf-boucle-swivel-counter-stool": null,
  "bf-backless-boucle-counter-stool": null,
  "bf-seagrass-flush-mount-light": null,
  "bf-rattan-pendant-light": null,
  "bf-nesting-end-tables-set-of-2": null,
  "bf-seagrass-two-tier-side-table": null,
  "bf-bamboo-sheet-set-queen": "https://buy.stripe.com/eVq14oaYw2ZX2ppgiIb3r2b",
  "bf-solid-wood-platform-bed-full": "https://buy.stripe.com/cNicN60jS7gd2pp3vWb3r2c",
  "bf-curved-metal-platform-bed-twin": "https://buy.stripe.com/6oUbJ23w4dEB9RR0jKb3r2d",
  "hk-glass-cone-pendant-light": null,
  "hk-rattan-sideboard-cabinet": null,
  "hk-seagrass-boucle-dining-chair": null,
  "hk-glass-top-cane-nightstand": null,
  "hk-floating-wall-shelf-black-oak": null,
  "bundle-mid-century-queen-bedroom": null,
  "bundle-spindle-queen-sleep-set": null,
  "bundle-queen-bed-and-bamboo-sheets": "https://buy.stripe.com/aFaeVe4A8bwt9RR5E4b3r2g",
  "bundle-guest-room-ready": null,
  "bundle-reading-corner": null,
  "bundle-mid-century-living-room": null
};

const PRODUCTS = {
  nightstand: {"name": "USB Nightstand", "price": 229},
  bed: {"name": "Full Storage Bed", "price": 549},
  recliner: {"name": "Power Recliner", "price": 699},
  "queen-oak-platform-bed": {"name": "Queen Oak Platform Bed", "price": 1219},
  "queen-spindle-platform-bed": {"name": "Queen Spindle Platform Bed", "price": 999},
  "queen-metal-bamboo-bed": {"name": "Queen Metal and Bamboo Platform Bed", "price": 579},
  "full-upholstered-usb-bed": {"name": "Full Upholstered Bed with USB", "price": 919},
  "queen-bedroom-set": {"name": "Queen Bed with 2 Fluted Nightstands", "price": 1799},
  "tufted-loveseat": {"name": "Tufted Loveseat, Camel", "price": 1399},
  "boucle-accent-chair": {"name": "Cream Boucle Accent Chair", "price": 539},
  "lounge-chair": {"name": "Angled Oak Lounge Chair", "price": 749},
  "tall-4-drawer-dresser": {"name": "Tall 4 Drawer Dresser", "price": 1099},
  "wide-7-drawer-dresser": {"name": "Wide 7 Drawer Dresser", "price": 1569},
  "rattan-dining-set": {"name": "Rattan Dining Set, Table and 4 Chairs", "price": 1599},
  "live-edge-dining-table": {"name": "Live Edge Rosewood Dining Table", "price": 939},
  "arch-storage-cabinet": {"name": "Arched Oak Storage Cabinet", "price": 419},
  "black-accent-cabinet": {"name": "Black Sculpted Door Cabinet", "price": 259},
  "rattan-tv-stand": {"name": "Rattan Arched TV Stand for TVs up to 65\"", "price": 449},
  "acacia-media-cabinet": {"name": "Acacia Media Cabinet", "price": 989},
  "oak-2-drawer-nightstand": {"name": "Oak 2 Drawer Nightstand", "price": 329},
  "teak-coffee-table": {"name": "Live Edge Teak Coffee Table", "price": 819},
  "bf-rubberwood-square-coffee-table": {"name": "Rounded Square Wood Coffee Table", "price": 129},
  "bf-rattan-door-nightstand": {"name": "Rattan Door Nightstand with Cubby", "price": 99},
  "bf-wave-drawer-nightstand": {"name": "Wave Front One Drawer Nightstand", "price": 119},
  "bf-fluted-nightstand": {"name": "Fluted Nightstand with Drawer and Cabinet", "price": 199},
  "bf-modular-floating-wall-shelf": {"name": "Modular Floating Wall Shelf", "price": 169},
  "bf-three-tier-wall-shelf": {"name": "Three Tier Wood Wall Shelf", "price": 229},
  "bf-boucle-swivel-counter-stool": {"name": "Boucle Swivel Counter Stool, White Oak", "price": 169},
  "bf-backless-boucle-counter-stool": {"name": "Backless Boucle Counter Stool", "price": 189},
  "bf-seagrass-flush-mount-light": {"name": "Seagrass Flush Mount Ceiling Light", "price": 169},
  "bf-rattan-pendant-light": {"name": "Rattan Pendant Light with Glass Diffuser", "price": 269},
  "bf-nesting-end-tables-set-of-2": {"name": "Nesting Round End Tables, Set of 2", "price": 279},
  "bf-seagrass-two-tier-side-table": {"name": "Two Tier Wood and Seagrass Side Table", "price": 299},
  "bf-bamboo-sheet-set-queen": {"name": "Bamboo Sheet Set, Queen", "price": 269},
  "bf-solid-wood-platform-bed-full": {"name": "Solid Wood Platform Bed Frame, Full", "price": 419},
  "bf-curved-metal-platform-bed-twin": {"name": "Curved Metal Platform Bed Frame, Twin, Black", "price": 389},
  "hk-glass-cone-pendant-light": {"name": "Clear Glass Cone Pendant Light, Brass", "price": 269},
  "hk-rattan-sideboard-cabinet": {"name": "Rattan Door Sideboard Cabinet, Raw Oak", "price": 289},
  "hk-seagrass-boucle-dining-chair": {"name": "Arched Back Seagrass and Boucle Dining Chair", "price": 329},
  "hk-glass-top-cane-nightstand": {"name": "Glass Top Cane Nightstand", "price": 169},
  "hk-floating-wall-shelf-black-oak": {"name": "Modular Floating Wall Shelf, Black Oak", "price": 169},
  "bundle-mid-century-queen-bedroom": {"name": "Mid Century Queen Bedroom Bundle", "price": 2629},
  "bundle-spindle-queen-sleep-set": {"name": "Spindle Queen Sleep Set", "price": 1339},
  "bundle-queen-bed-and-bamboo-sheets": {"name": "Queen Bed and Bamboo Sheets Bundle", "price": 719},
  "bundle-guest-room-ready": {"name": "Guest Room Ready Bundle", "price": 619},
  "bundle-reading-corner": {"name": "Cozy Reading Corner Bundle", "price": 1319},
  "bundle-mid-century-living-room": {"name": "Mid Century Living Room Bundle", "price": 2199}
};

const RESERVED_PATH = "/reserved";
const NOTIFY_URL = "/api/buy-click";
const FORMSUBMIT_URL = "https://formsubmit.co/ajax/joshuaofisrael@gmail.com";
const BOT_UA = /bot|crawler|spider|crawl|headless|wget|curl|python-requests|httpclient|scrapy|preview/i;

function isLiveStripe(url) {
  return typeof url === "string" && /^https:\/\/buy\.stripe\.com\//.test(url.trim());
}

function parsePrice(text) {
  const m = String(text || "").replace(/,/g, "").match(/\$(\d+(?:\.\d+)?)/);
  return m ? Number(m[1]) : null;
}

function productInfo(el) {
  const sku = (el && el.getAttribute("data-sku")) || "";
  const meta = PRODUCTS[sku] || {};
  const price = meta.price != null ? meta.price : parsePrice(el && el.textContent);
  const heading = document.querySelector("article h1, main h1, h1");
  const name = meta.name || (heading && heading.textContent.trim()) || sku;
  return { sku: sku, name: name, price: price, page: location.href };
}

function reservedUrl(info) {
  const u = new URL(RESERVED_PATH, location.origin);
  if (info.sku) u.searchParams.set("sku", info.sku);
  if (info.name) u.searchParams.set("name", info.name);
  if (info.price != null && info.price !== "") u.searchParams.set("price", String(info.price));
  u.searchParams.set("from", location.pathname);
  return u.pathname + u.search;
}

function isObviousBot() {
  const ua = navigator.userAgent || "";
  if (!ua) return true;
  return BOT_UA.test(ua);
}

function shouldNotify(sku) {
  if (isObviousBot()) return false;
  if (!sku) return false;
  try {
    const now = Date.now();
    const map = JSON.parse(sessionStorage.getItem("lcf-buy-clicks") || "{}");
    if (map[sku]) return false;
    if (map._last && now - map._last < 15000) return false;
    map[sku] = now;
    map._last = now;
    sessionStorage.setItem("lcf-buy-clicks", JSON.stringify(map));
  } catch (e) {}
  return true;
}

function fallbackFormSubmit(payload) {
  const body = JSON.stringify({
    _subject: (payload.test ? "[TEST] " : "") + "[Last Call] Buy click: " + (payload.name || payload.sku),
    _template: "box",
    _captcha: "false",
    notice: payload.test
      ? "THIS IS A TEST NOTIFICATION from the Last Call Furnishings buy-click setup. No shopper clicked Buy."
      : "Someone clicked Buy on lastcallfurnishings.com. Stripe checkout is currently off.",
    product: payload.name || "",
    sku: payload.sku || "",
    price: payload.price != null ? "$" + payload.price : "",
    page: payload.page || "",
    time_et: payload.time_et || ""
  });
  try {
    fetch(FORMSUBMIT_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: body,
      keepalive: true,
      credentials: "omit"
    }).catch(function () {});
  } catch (e) {}
}

function notify(info, isTest) {
  const payload = {
    sku: info.sku,
    name: info.name,
    price: info.price,
    page: info.page,
    from_path: location.pathname,
    test: !!isTest
  };
  const body = JSON.stringify(payload);
  // Beacon the Worker (logs + email attempt). Also email via FormSubmit from the
  // shopper's browser so the notice still arrives if the Worker cannot send mail.
  try {
    if (navigator.sendBeacon) {
      navigator.sendBeacon(NOTIFY_URL, new Blob([body], { type: "application/json" }));
    } else {
      fetch(NOTIFY_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: body,
        keepalive: true,
        credentials: "omit"
      }).catch(function () {});
    }
  } catch (e) {}
  fallbackFormSubmit(payload);
  try {
    if (typeof gtag === "function") {
      gtag("event", "buy_click", {
        sku: info.sku,
        item_name: info.name,
        value: info.price,
        currency: "USD",
        page_path: location.pathname
      });
    }
  } catch (e) {}
}

function anyLiveStripe() {
  for (const sku in LINKS) {
    if (isLiveStripe(LINKS[sku])) return true;
  }
  return false;
}

document.querySelectorAll("[data-sku]").forEach(function (el) {
  if (el.tagName !== "A") return;
  const sku = el.getAttribute("data-sku");
  const info = productInfo(el);
  const url = LINKS[sku];
  el.removeAttribute("aria-disabled");
  el.classList.remove("disabled");
  if (isLiveStripe(url)) {
    el.setAttribute("href", url);
  } else {
    el.setAttribute("href", reservedUrl(info));
  }
  el.addEventListener("click", function (ev) {
    if (isLiveStripe(LINKS[sku])) return;
    const modified = ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey || ev.button !== 0;
    if (shouldNotify(sku)) notify(info, false);
    if (!modified) {
      ev.preventDefault();
      location.href = reservedUrl(info);
    }
  });
});

if (!anyLiveStripe()) {
  document.querySelectorAll(".checkout-clarity").forEach(function (p) {
    p.textContent = "You won’t be charged yet. Click Buy and we’ll confirm this piece is still available, then email you to finish checkout.";
  });
  document.querySelectorAll(".note").forEach(function (p) {
    if (/Buy is paused/i.test(p.textContent)) {
      p.innerHTML = "<strong>Checkout is on hold</strong> for a moment. Click Buy and we’ll confirm this piece is still available. You won’t be charged yet. <a href=\"/contact/\">Contact us</a> with any questions.";
    }
  });
}
