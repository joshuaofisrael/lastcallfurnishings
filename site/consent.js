/**
 * Conservative consent gate for nonessential analytics (GA4 + Cloudflare Web Analytics).
 * - No gtag / beacon fetch until Accept
 * - Reject / withdraw / GPC => stay denied
 * - page_location stripped of query string
 * IDs kept intact for restore after consent.
 */
(function () {
  var GA_ID = "G-HP5ZX5CRZ7";
  var CF_BEACON_TOKEN = "f1d7c761cb7543a5a2db3cdfc79de549";
  var STORAGE_KEY = "lcf_consent_v1";
  var loaded = false;

  function readChoice() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function writeChoice(value) {
    try {
      localStorage.setItem(STORAGE_KEY, value);
    } catch (e) { /* ignore */ }
  }

  function clearChoice() {
    try {
      localStorage.removeItem(STORAGE_KEY);
    } catch (e) { /* ignore */ }
  }

  function gpcActive() {
    try {
      if (navigator.globalPrivacyControl === true) return true;
    } catch (e) { /* ignore */ }
    try {
      var meta = document.querySelector('meta[name="lcf-gpc"]');
      if (meta && meta.getAttribute("content") === "1") return true;
    } catch (e) { /* ignore */ }
    return false;
  }

  function stripLocation() {
    try {
      return window.location.origin + window.location.pathname;
    } catch (e) {
      return undefined;
    }
  }

  function loadAnalytics() {
    if (loaded) return;
    loaded = true;

    window.dataLayer = window.dataLayer || [];
    function gtag(){ window.dataLayer.push(arguments); }
    window.gtag = gtag;
    gtag("consent", "update", {
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied",
      analytics_storage: "granted"
    });
    gtag("js", new Date());
    gtag("config", GA_ID, {
      anonymize_ip: true,
      allow_google_signals: false,
      page_location: stripLocation()
    });

    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(GA_ID);
    document.head.appendChild(s);

    var cf = document.createElement("script");
    cf.type = "module";
    cf.src = "https://static.cloudflareinsights.com/beacon.min.js";
    cf.setAttribute("data-cf-beacon", JSON.stringify({ token: CF_BEACON_TOKEN }));
    document.body.appendChild(cf);
  }

  function setDeniedDefaults() {
    window.dataLayer = window.dataLayer || [];
    function gtag(){ window.dataLayer.push(arguments); }
    window.gtag = gtag;
    gtag("consent", "default", {
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied",
      analytics_storage: "denied",
      wait_for_update: 500
    });
  }

  function hideBanner() {
    var el = document.getElementById("lcf-consent-banner");
    if (el) el.hidden = true;
  }

  function showBanner() {
    var el = document.getElementById("lcf-consent-banner");
    if (el) el.hidden = false;
  }

  function accept() {
    writeChoice("accepted");
    hideBanner();
    loadAnalytics();
  }

  function reject() {
    writeChoice("rejected");
    hideBanner();
    loaded = false;
  }

  function withdraw() {
    clearChoice();
    loaded = false;
    showBanner();
  }

  function ensureBanner() {
    if (document.getElementById("lcf-consent-banner")) return;
    var banner = document.createElement("div");
    banner.id = "lcf-consent-banner";
    banner.className = "lcf-consent-banner";
    banner.setAttribute("role", "dialog");
    banner.setAttribute("aria-modal", "false");
    banner.setAttribute("aria-labelledby", "lcf-consent-title");
    banner.innerHTML =
      '<div class="lcf-consent-inner">' +
      '<p id="lcf-consent-title"><strong>Cookies and analytics</strong></p>' +
      "<p>We use Google Analytics 4 and Cloudflare Web Analytics only if you accept. These tools help us understand traffic. They are optional. Reject keeps them off. See our <a href=\"/privacy\">Privacy Policy</a>.</p>" +
      '<div class="lcf-consent-actions">' +
      '<button type="button" class="lcf-consent-btn lcf-consent-reject" data-lcf-consent="reject">Reject</button>' +
      '<button type="button" class="lcf-consent-btn lcf-consent-accept" data-lcf-consent="accept">Accept</button>' +
      "</div></div>";
    document.body.appendChild(banner);
    banner.addEventListener("click", function (ev) {
      var t = ev.target;
      if (!(t instanceof Element)) return;
      var action = t.getAttribute("data-lcf-consent");
      if (action === "accept") accept();
      if (action === "reject") reject();
    });
  }

  function ensureFooterLink() {
    var existing = document.getElementById("lcf-cookie-settings");
    if (existing) return;
    var footers = document.querySelectorAll("footer .footer-links");
    var target = footers.length ? footers[0] : document.querySelector("footer");
    if (!target) return;
    var a = document.createElement("a");
    a.href = "#cookie-settings";
    a.id = "lcf-cookie-settings";
    a.textContent = "Cookie settings";
    a.addEventListener("click", function (ev) {
      ev.preventDefault();
      withdraw();
      var banner = document.getElementById("lcf-consent-banner");
      if (banner) {
        var btn = banner.querySelector(".lcf-consent-reject");
        if (btn) btn.focus();
      }
    });
    target.appendChild(document.createTextNode(" "));
    target.appendChild(a);
  }

  function apply() {
    setDeniedDefaults();
    ensureBanner();
    ensureFooterLink();

    if (gpcActive()) {
      writeChoice("rejected");
      hideBanner();
      return;
    }

    var choice = readChoice();
    if (choice === "accepted") {
      hideBanner();
      loadAnalytics();
      return;
    }
    if (choice === "rejected") {
      hideBanner();
      return;
    }
    showBanner();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", apply);
  } else {
    apply();
  }

  window.LCFConsent = { accept: accept, reject: reject, withdraw: withdraw };
})();
