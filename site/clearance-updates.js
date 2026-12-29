(function () {
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function card(item) {
    return (
      '<article class="update-card">' +
      '<p class="meta">' + esc(item.retailer) + " · " + esc(item.category) + "</p>" +
      "<h3>" + esc(item.retailer) + "</h3>" +
      "<p>" + esc(item.availability) + "</p>" +
      "<p><strong>Markdown range:</strong> " + esc(item.markdown_range) + "</p>" +
      '<p><a href="' + esc(item.url) + '" rel="noopener noreferrer" target="_blank">Open ' + esc(item.retailer) + " clearance or sale page</a></p>" +
      '<p class="verified">Last verified: ' + esc(item.last_verified) + "</p>" +
      "</article>"
    );
  }

  function render(target, data, limit) {
    var items = (data && data.updates) || [];
    if (limit) items = items.slice(0, limit);
    if (!items.length) {
      target.innerHTML = "<p>No clearance updates are published yet.</p>";
      return;
    }
    target.innerHTML = items.map(card).join("");
    var stamp = document.querySelectorAll("[data-updates-stamp]");
    for (var i = 0; i < stamp.length; i++) {
      stamp[i].textContent = data.last_updated || "";
    }
  }

  function boot() {
    var nodes = document.querySelectorAll("[data-clearance-updates]");
    if (!nodes.length) return;
    fetch("/clearance-updates.json", { credentials: "same-origin" })
      .then(function (r) {
        if (!r.ok) throw new Error("updates unavailable");
        return r.json();
      })
      .then(function (data) {
        nodes.forEach(function (node) {
          var limit = parseInt(node.getAttribute("data-limit") || "0", 10);
          render(node, data, limit > 0 ? limit : 0);
        });
      })
      .catch(function () {
        nodes.forEach(function (node) {
          node.innerHTML = '<p>Clearance updates could not be loaded. Open the <a href="/clearance-updates/">Clearance Updates</a> page or the <a href="/deals/">deal directory</a>.</p>';
        });
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
