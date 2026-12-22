#!/usr/bin/env python3
"""Remove leftover storefront language and rewrite hub pages."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path("/workspace/site")

REPLACEMENTS = [
    ('href="/shop"', 'href="/deals/"'),
    ("href='/shop'", "href='/deals/'"),
    ('href="/bundles/"', 'href="/guides/room-clearance-sizing"'),
    ('href="/bundles"', 'href="/guides/room-clearance-sizing"'),
    ('href="/reserved"', 'href="/deals/"'),
    ("we use Stripe and do not store full card numbers", "the retailer processes the card on its own checkout"),
    ("Confirm the legal seller name (ours is listed on our terms page).", "Confirm the legal seller name on the retailer's site."),
    ("Ours: <a href=\"/returns\">Returns</a>.", "Read the retailer's return page before you pay."),
    ("We refund in full if we cannot fulfill.", "Ask the retailer what happens if stock disappears after payment."),
    ("Buy the Power Recliner", "Read the recliner measuring guide"),
    ('href="/recliner">Read the recliner measuring guide', 'href="/guides/how-to-measure-for-a-recliner">Read the recliner measuring guide'),
    ("Shop all clearance finds", "Open the deal directory"),
    ("Shop Clearance Furniture: Beds, Sofas, Dressers, Dining", "Clearance and outlet deal directory"),
    ("This item is reserved for you", "Clearance updates"),
    ("Back to pieces", "Back to the guides"),
    ("Product photographs show the piece we are offering.", "Photographs on older pages may show furniture that is no longer sold here. Current pages use images only as illustration for guides."),
    ("our live clearance nightstands", "typical nightstand heights"),
    ("compare our live clearance nightstands", "compare typical nightstand heights"),
    ("how our live clearance nightstands compare", "how typical nightstand heights compare"),
    ("Prices are our everyday prices with shipping included. We never show made up before prices.", "Last Call Furnishings does not sell these pieces. Shop the retailer's own site and confirm the current price there."),
    ("Click Buy and we'll confirm availability.", "Open the retailer page and confirm availability there."),
    ("secure Stripe checkout", "retailer checkout"),
    ("full refund if we cannot fulfill", "the retailer's own return rules"),
]

RELATED = """<!--hubs:related--><section class="hub-related"><h2>Related furniture help</h2><ul><li><a href="/deals/">Clearance and outlet deal directory</a></li><li><a href="/clearance-updates/">Clearance updates</a></li><li><a href="/guides/">Buying guides</a></li><li><a href="/tools/">Free sizing tools</a></li><li><a href="/guides/solid-wood-vs-veneer-mdf">Solid wood vs veneer and MDF</a></li><li><a href="/guides/measure-delivery-path">Measure the delivery path</a></li><li><a href="/guides/room-clearance-sizing">Room clearance sizing</a></li><li><a href="/hubs/furniture">Furniture hub</a></li></ul></section>"""


def rewrite_hubs() -> None:
    furniture = ROOT / "hubs/furniture.html"
    text = furniture.read_text(encoding="utf-8")
    text = re.sub(
        r"<main class=\"hub-wrap\">.*?</main>",
        """<main class="hub-wrap">
<h1>Furniture guides, tools, and clearance pages</h1>
<p>Last Call Furnishings no longer sells furniture. Use the guides and free tools first, then open a retailer's own clearance or outlet page from the deal directory.</p>
<ul class="hub-list">
<li><a href="/guides/">Buying guides</a><p>Materials, clearance timing, delivery measuring, room sizing, and upholstery durability.</p></li>
<li><a href="/tools/">Free tools</a><p>Room clearance calculator and doorway, hallway, stair, and elevator fit checker.</p></li>
<li><a href="/deals/">Deal directory</a><p>Direct links to major furniture retailers' clearance, outlet, and sale sections.</p></li>
<li><a href="/clearance-updates/">Clearance updates</a><p>Dated availability notes with last verified dates.</p></li>
<li><a href="/guides/solid-wood-vs-veneer-mdf">Solid wood vs veneer and MDF</a><p>How to inspect edges, backs, and drawer boxes before you pay for “solid wood.”</p></li>
<li><a href="/guides/furniture-clearance-calendar">When retailers run real clearance</a><p>Floor models, last-chance pages, and how to tell a banner sale from a deeper markdown.</p></li>
<li><a href="/guides/measure-delivery-path">Measure doorways, stairs, and elevators</a><p>The packed size and the tightest turn on the delivery path.</p></li>
<li><a href="/guides/room-clearance-sizing">Sofa, bed, and dining clearance</a><p>Walkways and leftover floor after the furniture is in place.</p></li>
<li><a href="/guides/upholstery-durability-guide">Upholstery durability</a><p>Rub counts, fabric, bonded leather, and top-grain.</p></li>
</ul>
</main>""",
        text,
        count=1,
        flags=re.S,
    )
    text = text.replace(
        "Our curated clearance furniture shop with shipping included, plus every sizing, buying and delivery guide.",
        "Furniture buying guides, free sizing tools, and retailer clearance pages.",
    )
    furniture.write_text(text, encoding="utf-8")

    hubs = ROOT / "hubs/index.html"
    text = hubs.read_text(encoding="utf-8")
    text = text.replace(
        "Black Friday, Christmas, Hanukkah and furniture hubs in one place: gift guides, start dates, and clearance furniture with shipping included.",
        "Furniture guides, clearance updates, and archived seasonal notes in one place.",
    )
    text = text.replace(
        '<li><a href="/hubs/bundles">Room Bundles</a><p>Our main offer: furniture bundles picked to go together, sold for one price with shipping included to the lower 48. Every bundle costs less than buying its pieces one at a time.</p></li>',
        '<li><a href="/deals/">Deal directory</a><p>Retailer clearance and outlet pages. Purchases happen on the retailer site.</p></li>',
    )
    text = text.replace(
        "Our curated clearance furniture shop with shipping included, plus every sizing, buying and delivery guide.",
        "Furniture buying guides, free tools, and retailer clearance pages.",
    )
    hubs.write_text(text, encoding="utf-8")


def rewrite_black_friday() -> None:
    html = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Black Friday Furniture Shopping Notes | Last Call Furnishings</title>
<meta name="description" content="How to shop Black Friday and year-end furniture markdowns on retailer sites. Last Call Furnishings does not sell furniture.">
<link rel="canonical" href="https://lastcallfurnishings.com/black-friday">
<link rel="stylesheet" href="/styles.css">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-HP5ZX5CRZ7"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-HP5ZX5CRZ7');
</script>
</head>
<body>
<header>
  <a class="brand" href="/">Last Call Furnishings</a>
  <input type="checkbox" id="navtoggle" class="navtoggle" aria-label="Open menu">
  <label for="navtoggle" class="navbtn" aria-hidden="true">Menu</label>
  <nav aria-label="Main">
    <a href="/guides/">Guides</a>
    <a href="/tools/">Tools</a>
    <a href="/deals/">Deal directory</a>
    <a href="/clearance-updates/">Clearance updates</a>
    <a href="/about">About</a>
    <a href="/contact/">Contact</a>
  </nav>
</header>
<main class="page">
  <h1>Black Friday furniture shopping notes</h1>
  <p>Black Friday 2026 has passed. This page stays up as a shopping note for the next holiday weekend and for year-end clearance. Last Call Furnishings does not sell furniture. Open the retailer's own sale or clearance page and confirm the current price there.</p>
  <p>Start with <a href="/guides/furniture-clearance-calendar">when retailers run real clearance</a>, then use the <a href="/deals/">deal directory</a> and <a href="/clearance-updates/">clearance updates</a>. Measure first with the <a href="/tools/">free tools</a>. The older <a href="/early-black-friday-sales">store start-date notes</a> remain as a record.</p>
</main>
<footer>
  <p class="footer-legal">© 2026 Joshua Israel Ventures LLC. All rights reserved. Last Call Furnishings is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p>
  <p class="footer-links">
    <a href="/about">About</a>
    <a href="/editorial/">Editorial policy</a>
    <a href="/privacy">Privacy</a>
    <a href="/contact/">Contact</a>
    <a href="/terms">Terms</a>
    <a href="/disclaimer">Disclaimer</a>
    <a href="/image-policy/">Image policy</a>
  </p>
  <p>Last Call Furnishings does not sell furniture or process payments. Purchases happen on the retailer's own site. Email <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a>.</p>
</footer>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "f1d7c761cb7543a5a2db3cdfc79de549"}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""
    (ROOT / "black-friday.html").write_text(html, encoding="utf-8")


def rewrite_curate() -> None:
    path = ROOT / "guides/how-we-curate-clearance-furniture.html"
    html = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>How We Choose Clearance Pages and Buying Advice | Last Call Furnishings</title>
<meta name="description" content="How Last Call Furnishings chooses retailer clearance pages and writes furniture buying advice. We do not sell furniture.">
<link rel="canonical" href="https://lastcallfurnishings.com/guides/how-we-curate-clearance-furniture">
<link rel="stylesheet" href="/styles.css">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-HP5ZX5CRZ7"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-HP5ZX5CRZ7');
</script>
</head>
<body>
<header>
  <a class="brand" href="/">Last Call Furnishings</a>
  <input type="checkbox" id="navtoggle" class="navtoggle" aria-label="Open menu">
  <label for="navtoggle" class="navbtn" aria-hidden="true">Menu</label>
  <nav aria-label="Main">
    <a href="/guides/">Guides</a>
    <a href="/tools/">Tools</a>
    <a href="/deals/">Deal directory</a>
    <a href="/clearance-updates/">Clearance updates</a>
    <a href="/about">About</a>
    <a href="/contact/">Contact</a>
  </nav>
</header>
<main class="page">
  <p class="fine"><a href="/guides/">Guides</a> / How we choose clearance pages</p>
  <h1>How we choose clearance pages and buying advice</h1>
  <p>Last Call Furnishings used to list furniture for sale. It no longer does. This page explains how we now choose which retailer clearance pages to list and how we write buying advice.</p>
  <h2>What earns a place in the directory</h2>
  <ul>
    <li>The link goes to the retailer's own clearance, outlet, last-chance, or sale section.</li>
    <li>The retailer is a known furniture seller, not a random marketplace listing.</li>
    <li>We can describe the category and the kind of markdown without inventing a current SKU price.</li>
  </ul>
  <h2>What we check before a clearance update</h2>
  <p>Each update in <a href="/clearance-updates.json">clearance-updates.json</a> needs a retailer, category, availability note, markdown range, direct link, and last verified date. If a later check cannot confirm the page, the note should say so.</p>
  <h2>What the guides are for</h2>
  <p>Guides help you measure, read materials, and understand delivery before you buy from a retailer. They are not a substitute for the retailer's current listing.</p>
  <p><a href="/deals/">Open the deal directory</a> · <a href="/editorial/">Editorial policy</a></p>
</main>
<footer>
  <p class="footer-legal">© 2026 Joshua Israel Ventures LLC. All rights reserved. Last Call Furnishings is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p>
  <p>Last Call Furnishings does not sell furniture or process payments. Purchases happen on the retailer's own site.</p>
</footer>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "f1d7c761cb7543a5a2db3cdfc79de549"}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""
    path.write_text(html, encoding="utf-8")


def main() -> None:
    rewrite_hubs()
    rewrite_black_friday()
    rewrite_curate()
    related_re = re.compile(r"<!--hubs:related-->.*?<!--/hubs:related-->", re.S)
    for path in ROOT.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        for old, new in REPLACEMENTS:
            text = text.replace(old, new)
        text = related_re.sub(RELATED, text)
        text = text.replace("after you pay", "after you pay the retailer")
        path.write_text(text, encoding="utf-8")
    routes = ROOT / "_routes.json"
    routes.write_text(
        '{\n  "version": 1,\n  "include": ["/*"],\n  "exclude": ["/img/*", "/styles.css", "/clearance-updates.js", "/clearance-updates.json"]\n}\n',
        encoding="utf-8",
    )
    Path("/workspace/README.md").write_text(
        """# lastcallfurnishings.com

Source for https://lastcallfurnishings.com (Cloudflare Pages project `last-call-furnishings`).

Last Call Furnishings is an evergreen furniture-buying guide and deal-finder operated by Joshua Israel Ventures LLC. The site does not sell furniture, add a markup, or process payments. Clearance and outlet links go to retailers' own sites.

- `site/` holds the static site.
- `site/clearance-updates.json` is the refreshable clearance-updates feed.
- `functions/_middleware.js` redirects www to the apex host.
- `wrangler.toml` sets `pages_build_output_dir = "site"`.
""",
        encoding="utf-8",
    )
    print("cleaned storefront leftovers")


if __name__ == "__main__":
    main()
