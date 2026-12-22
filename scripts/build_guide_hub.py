#!/usr/bin/env python3
"""Generate Last Call Furnishings guide-hub pages and retire storefront URLs."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path("/workspace/site")
TODAY = "2026-12-22"
GA = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-HP5ZX5CRZ7"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-HP5ZX5CRZ7');
</script>"""
CF = """<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "f1d7c761cb7543a5a2db3cdfc79de549"}'></script><!-- End Cloudflare Web Analytics -->"""

NAV = """  <a class="brand" href="/">Last Call Furnishings</a>
  <input type="checkbox" id="navtoggle" class="navtoggle" aria-label="Open menu">
  <label for="navtoggle" class="navbtn" aria-hidden="true">Menu</label>
  <nav aria-label="Main">
    <a href="/guides/">Guides</a>
    <a href="/tools/">Tools</a>
    <a href="/deals/">Deal directory</a>
    <a href="/clearance-updates/">Clearance updates</a>
    <a href="/about">About</a>
    <a href="/contact/">Contact</a>
  </nav>"""

FOOTER = """<footer>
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
  <p class="footer-links">
    <a href="/guides/">Guides</a>
    <a href="/tools/">Tools</a>
    <a href="/deals/">Deal directory</a>
    <a href="/clearance-updates/">Clearance updates</a>
  </p>
  <p>Last Call Furnishings does not sell furniture or process payments. Purchases happen on the retailer's own site. Email <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a>.</p>
</footer>"""


def page(path: str, title: str, description: str, canonical: str, body: str, extra_head: str = "", extra_js: str = "", og_image: str = "https://lastcallfurnishings.com/img/live-edge-dining-table.jpg") -> None:
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Last Call Furnishings">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{og_image}">
<link rel="canonical" href="{canonical}">
<link rel="stylesheet" href="/styles.css">
{extra_head}
{GA}
</head>
<body>
<header>
{NAV}
</header>
{body}
{FOOTER}
{extra_js}
{CF}
</body>
</html>
"""
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")


def write_core() -> None:
    page(
        "index.html",
        "Furniture Buying Guides, Sizing Tools, and Clearance Deal Finder | Last Call Furnishings",
        "Evergreen furniture buying guides, free sizing and delivery tools, and a clearance and outlet directory that links to retailers' own sites. Last Call Furnishings does not sell furniture.",
        "https://lastcallfurnishings.com/",
        """
<section class="hero">
  <h1>Buy furniture with measurements, materials, and real retailer clearance pages.</h1>
  <p>Last Call Furnishings is an evergreen furniture-buying guide and deal-finder. We publish sizing, delivery, materials, and upholstery guides, plus free tools you can use before you shop. When you are ready to buy, we send you to the retailer's own clearance or outlet page.</p>
  <p class="fine">We do not sell furniture, add a markup, or take payment. Purchases happen directly on the retailer's site.</p>
  <div class="hero-cta">
    <a class="btn" href="/guides/">Read the buying guides</a>
    <a class="btn" href="/tools/">Open the free tools</a>
    <a class="soft-link" href="/deals/">Browse the deal directory</a>
  </div>
</section>
<section class="trust-strip" aria-label="How this site works">
  <div class="trust-item"><strong>Guides first</strong>Original notes on wood vs veneer, room clearance, delivery paths, and upholstery wear.</div>
  <div class="trust-item"><strong>Free client-side tools</strong>Check room clearance and doorway, hallway, stair, and elevator fit in your browser.</div>
  <div class="trust-item"><strong>Retailer-direct deals</strong>Clearance updates show the retailer, category, markdown range, and last verified date.</div>
</section>
<main class="page-wide">
  <h2>Start with the decision in front of you</h2>
  <div class="hub-grid">
    <a class="hub-card" href="/guides/solid-wood-vs-veneer-mdf"><h3>Solid wood vs veneer and MDF</h3><p>How to read edges, backs, drawer boxes, and listing language before you pay for “solid wood.”</p></a>
    <a class="hub-card" href="/guides/furniture-clearance-calendar"><h3>When retailers actually markdown</h3><p>Floor models, last-chance pages, holiday weekends, and the difference between a sale banner and a real clearance cut.</p></a>
    <a class="hub-card" href="/guides/measure-delivery-path"><h3>Measure the delivery path</h3><p>Doorways, stairwells, landings, and elevators, with the packed size that actually has to travel.</p></a>
    <a class="hub-card" href="/guides/room-clearance-sizing"><h3>Sofa, bed, and dining clearance</h3><p>Walkways, chair pull-out, nightstand reach, and the leftover floor that makes a room usable.</p></a>
    <a class="hub-card" href="/guides/upholstery-durability-guide"><h3>Upholstery durability</h3><p>Rub counts, fabric vs bonded leather vs top-grain, and what those labels do not promise.</p></a>
    <a class="hub-card" href="/tools/room-clearance-calculator"><h3>Room clearance calculator</h3><p>Enter room and furniture sizes and see leftover walkway on each side.</p></a>
  </div>
  <h2>Clearance updates</h2>
  <p>These cards come from <a href="/clearance-updates.json">clearance-updates.json</a>. Each entry lists the retailer, category, what was available, the markdown range observed, a direct retailer link, and the last verified date. Feed last updated: <span data-updates-stamp>2026-12-22</span>.</p>
  <div class="retailer-note">Purchases happen on the retailer's site. Last Call Furnishings does not upcharge, hold inventory, or process checkout.</div>
  <div class="update-grid" data-clearance-updates data-limit="6"></div>
  <p><a href="/clearance-updates/">See every clearance update</a> · <a href="/deals/">Open the full deal directory</a></p>
  <h2>More buying help already on the site</h2>
  <p>Keep using the existing sizing and delivery guides: <a href="/guides/dining-table-size-guide">dining table size</a>, <a href="/guides/how-to-measure-for-a-recliner">recliner measuring</a>, <a href="/guides/tv-stand-size-guide">TV stand size</a>, <a href="/guides/bedroom-furniture-freight-delivery">freight delivery</a>, and <a href="/guides/buying-furniture-online-checklist">the online buying checklist</a>.</p>
</main>
""",
        extra_head="""<script type="application/ld+json">
{"@context":"https://schema.org","@type":"WebSite","name":"Last Call Furnishings","url":"https://lastcallfurnishings.com/","publisher":{"@type":"Organization","name":"Joshua Israel Ventures LLC","legalName":"Joshua Israel Ventures LLC","url":"https://lastcallfurnishings.com/","brand":{"@type":"Brand","name":"Last Call Furnishings"}}}
</script>""",
        extra_js='<script src="/clearance-updates.js"></script>',
    )

    page(
        "guides/index.html",
        "Furniture Buying Guides | Last Call Furnishings",
        "Original furniture buying guides on materials, clearance timing, delivery measuring, room sizing, and upholstery durability.",
        "https://lastcallfurnishings.com/guides/",
        """
<main class="page">
  <h1>Furniture buying guides</h1>
  <p>These guides are written for shoppers who need a measurement, a materials check, or a clearer read on a clearance tag. Last Call Furnishings does not sell the furniture described here.</p>
  <ul class="guide-list">
    <li><h2><a href="/guides/solid-wood-vs-veneer-mdf">How to spot real solid wood vs veneer and MDF</a></h2><p>Edges, backs, drawer boxes, weight, and listing language that usually tells the truth if you know where to look.</p></li>
    <li><h2><a href="/guides/furniture-clearance-calendar">When major US furniture retailers run real clearance</a></h2><p>Floor models, last-chance pages, holiday weekends, and how to tell a banner sale from a deeper markdown.</p></li>
    <li><h2><a href="/guides/measure-delivery-path">How to measure doorways, stairwells, and elevators</a></h2><p>The packed size, the tightest turn, and the elevator cab that decides whether a sofa arrives in one piece.</p></li>
    <li><h2><a href="/guides/room-clearance-sizing">Sofa, bed, and dining-table room clearance</a></h2><p>Walkways, chair pull-out, and leftover floor after the furniture is in place.</p></li>
    <li><h2><a href="/guides/upholstery-durability-guide">Upholstery durability: rub count, fabric, bonded leather, top-grain</a></h2><p>What double rubs measure, and why bonded leather is not a cheaper version of top-grain.</p></li>
    <li><h2><a href="/guides/dining-table-size-guide">Dining table size guide</a></h2><p>Chair clearances, seats per side, and a room calculator.</p></li>
    <li><h2><a href="/guides/how-to-measure-for-a-recliner">How to measure for a recliner</a></h2><p>Doorways, wall clearance, and open length.</p></li>
    <li><h2><a href="/guides/tv-stand-size-guide">TV stand size guide</a></h2><p>Screen width, overhang, and viewing height.</p></li>
    <li><h2><a href="/guides/bedroom-furniture-freight-delivery">Freight delivery guide</a></h2><p>Threshold drop-off, timing, and being home for the truck.</p></li>
    <li><h2><a href="/guides/buying-furniture-online-checklist">Buying furniture online checklist</a></h2><p>Measure, confirm delivery type, and read the retailer's return rules.</p></li>
    <li><h2><a href="/guides/accent-chair-loveseat-size-guide">Loveseat and accent chair fit</a></h2><p>Door clear width, walkways, and conversation distance.</p></li>
    <li><h2><a href="/guides/clearance-furniture-glossary">Clearance furniture glossary</a></h2><p>Freight, veneer, tip-over, and other terms shoppers meet on listings.</p></li>
  </ul>
  <p>More sizing notes: <a href="/guides/coffee-table-side-table-size-guide">coffee tables</a>, <a href="/guides/nightstand-height-guide">nightstand height</a>, <a href="/guides/queen-platform-bed-buying-guide">queen platform beds</a>, <a href="/guides/clearance-dresser-buying-guide">dressers</a>, <a href="/guides/counter-stool-height-guide">counter stools</a>.</p>
</main>
""",
    )

    page(
        "tools/index.html",
        "Free Furniture Sizing and Delivery Tools | Last Call Furnishings",
        "Free client-side furniture tools: room clearance calculator and doorway, hallway, stair, and elevator delivery fit checker.",
        "https://lastcallfurnishings.com/tools/",
        """
<main class="page">
  <h1>Free furniture tools</h1>
  <p>Both tools run in your browser. Nothing is uploaded. They are planning aids, not a guarantee that a retailer or carrier will accept a delivery path.</p>
  <ul class="guide-list">
    <li><h2><a href="/tools/room-clearance-calculator">Room and furniture clearance sizing calculator</a></h2><p>Enter room length and width, furniture footprint, and the walkway you want. See leftover clearance on each side.</p></li>
    <li><h2><a href="/tools/delivery-fit-checker">Doorway and hallway delivery fit checker</a></h2><p>Check packed width, depth, and height against doors, halls, stair turns, and elevator cabs.</p></li>
  </ul>
  <p>Pair the tools with <a href="/guides/room-clearance-sizing">room clearance sizing</a> and <a href="/guides/measure-delivery-path">the delivery-path measuring guide</a>.</p>
</main>
""",
    )

    page(
        "deals/index.html",
        "Clearance and Outlet Deal Directory | Last Call Furnishings",
        "A curated directory of major furniture retailers' clearance, outlet, and sale sections. Links go to the retailer's own site. Last Call Furnishings does not sell furniture.",
        "https://lastcallfurnishings.com/deals/",
        """
<main class="page-wide">
  <h1>Clearance and outlet deal directory</h1>
  <p>This directory points to major furniture retailers' own clearance, outlet, last-chance, and sale sections. We do not list our own SKUs or prices. Stock and markdowns change on the retailer site, so open the link and confirm the current tag, delivery window, and return rule before you buy.</p>
  <div class="retailer-note">Purchases happen directly on the retailer's site. Last Call Furnishings does not add a markup, take payment, or fulfill orders. If affiliate links are added later, they will be disclosed on this page and in the editorial policy.</div>
  <p>For dated availability notes, use <a href="/clearance-updates/">Clearance Updates</a>. Feed last updated: <span data-updates-stamp>2026-12-22</span>.</p>
  <table class="dir-table">
    <thead><tr><th>Retailer</th><th>What to open</th><th>Notes</th></tr></thead>
    <tbody>
      <tr><td>IKEA</td><td><a href="https://www.ikea.com/us/en/cat/last-chance/" rel="noopener noreferrer" target="_blank">Last Chance</a></td><td>Discontinued furniture and accessories while supplies last. Also check the As-Is section in a local store.</td></tr>
      <tr><td>Article</td><td><a href="https://www.article.com/c/sale" rel="noopener noreferrer" target="_blank">Sale and Last Chance</a></td><td>Online-only assortment. Last Chance tags are usually deeper than ordinary sale tags.</td></tr>
      <tr><td>Castlery</td><td><a href="https://www.castlery.com/us/sale" rel="noopener noreferrer" target="_blank">Sale and clearance</a></td><td>Year-end sale sets plus pieces tagged Sale or Clearance.</td></tr>
      <tr><td>Crate &amp; Barrel</td><td><a href="https://www.crateandbarrel.com/sale/clearance-furniture/1" rel="noopener noreferrer" target="_blank">Furniture clearance</a></td><td>Many clearance pieces are final sale. Read the return line before checkout.</td></tr>
      <tr><td>CB2</td><td><a href="https://www.cb2.com/sale/furniture/1" rel="noopener noreferrer" target="_blank">Furniture clearance</a></td><td>Clearance furniture, often final sale.</td></tr>
      <tr><td>West Elm</td><td><a href="https://www.westelm.com/shop/sale/sale-furniture/" rel="noopener noreferrer" target="_blank">Furniture sale</a> · <a href="https://www.westelm.com/shop/sale/clearance+sale-furniture/productpricetype-m-sale-ff0010151c-1/" rel="noopener noreferrer" target="_blank">Clearance furniture</a></td><td>Sale and clearance are separate filters. Floor samples are usually in-store.</td></tr>
      <tr><td>Pottery Barn</td><td><a href="https://www.potterybarn.com/shop/sale/shop-all-clearance/" rel="noopener noreferrer" target="_blank">Clearance</a> · <a href="https://www.potterybarn.com/shop/sale/sale-furniture/" rel="noopener noreferrer" target="_blank">Furniture sale</a></td><td>Also look for open-box outlet deals on the Pottery Barn sale hub.</td></tr>
      <tr><td>Wayfair</td><td><a href="https://www.wayfair.com/deals/clearance" rel="noopener noreferrer" target="_blank">Clearance</a> · <a href="https://www.wayfair.com/furniture/cat/furniture-sale-c541538.html" rel="noopener noreferrer" target="_blank">Furniture sale</a></td><td>Marketplace listings. Check the seller, delivery type, and return window on the product page.</td></tr>
      <tr><td>Rooms To Go</td><td><a href="https://www.roomstogo.com/outlet" rel="noopener noreferrer" target="_blank">Outlet</a> · <a href="https://www.roomstogo.com/sales/last-chance" rel="noopener noreferrer" target="_blank">Last Chance</a></td><td>Outlet stores carry floor samples and overstock that may differ from the website.</td></tr>
      <tr><td>Ashley</td><td><a href="https://www.ashleyfurniture.com/c/clearance-furniture/" rel="noopener noreferrer" target="_blank">Clearance furniture</a> · <a href="https://www.ashleyfurniture.com/c/outlet/" rel="noopener noreferrer" target="_blank">Outlet</a></td><td>Clearance and outlet are different assortments. Call the store for floor models.</td></tr>
      <tr><td>Bob's Discount Furniture</td><td><a href="https://www.mybobs.com/c/clearance" rel="noopener noreferrer" target="_blank">Clearance</a> · <a href="https://www.mybobs.com/outlet" rel="noopener noreferrer" target="_blank">Outlet</a></td><td>Clearance is marked-down regular stock. Outlet is a separate buy.</td></tr>
      <tr><td>Havertys</td><td><a href="https://www.havertys.com/products/category-page/clearance" rel="noopener noreferrer" target="_blank">Sale</a> · <a href="https://www.havertys.com/store-locations/all-store-locations/clearance-centers" rel="noopener noreferrer" target="_blank">Clearance Centers</a></td><td>Clearance Centers are physical locations. Online sale stock is not the same as a floor model.</td></tr>
      <tr><td>RH</td><td><a href="https://rh.com/us/en/sale" rel="noopener noreferrer" target="_blank">Sale</a></td><td>Member pricing is common. Confirm whether a piece is excluded.</td></tr>
      <tr><td>Design Within Reach</td><td><a href="https://www.dwr.com/sale" rel="noopener noreferrer" target="_blank">Sale</a></td><td>Year-end markdowns plus outlet studios listed on DWR's site.</td></tr>
      <tr><td>World Market</td><td><a href="https://www.worldmarket.com/c/sale/" rel="noopener noreferrer" target="_blank">Sale</a></td><td>Seasonal furniture and decor markdowns.</td></tr>
      <tr><td>Raymour &amp; Flanigan</td><td><a href="https://www.raymourflanigan.com/sale" rel="noopener noreferrer" target="_blank">Sale</a></td><td>Regional retailer. Ask the store about floor models.</td></tr>
      <tr><td>Bassett</td><td><a href="https://www.bassettfurniture.com/sale" rel="noopener noreferrer" target="_blank">Sale</a></td><td>Custom upholstery can still have a long lead time on sale.</td></tr>
      <tr><td>Interior Define</td><td><a href="https://www.interiordefine.com/sale" rel="noopener noreferrer" target="_blank">Sale</a></td><td>Made-to-order seating. Sale price does not always mean faster delivery.</td></tr>
    </tbody>
  </table>
  <h2>How to use a clearance page without getting burned</h2>
  <ol>
    <li>Measure the room and the delivery path first. Use the <a href="/tools/">free tools</a>.</li>
    <li>Read materials, not just the sale badge. Start with <a href="/guides/solid-wood-vs-veneer-mdf">solid wood vs veneer</a> and <a href="/guides/upholstery-durability-guide">upholstery durability</a>.</li>
    <li>Check whether clearance is final sale. Many retailer clearance pages say no returns.</li>
    <li>Ask the store about floor models. Those rarely appear as a clean online SKU.</li>
  </ol>
</main>
""",
    )

    page(
        "clearance-updates/index.html",
        "Clearance Updates: Furniture Retailer Availability | Last Call Furnishings",
        "Dated clearance and outlet updates across major furniture retailers, with category, markdown range, direct retailer link, and last verified date.",
        "https://lastcallfurnishings.com/clearance-updates/",
        """
<main class="page-wide">
  <h1>Clearance updates</h1>
  <p>This page reads <a href="/clearance-updates.json">clearance-updates.json</a>. Each card shows the retailer, category, what was available, the markdown range observed, a direct link to the retailer's clearance or sale page, and the last verified date. A later refresh only needs to edit that JSON file.</p>
  <p>Feed last updated: <strong data-updates-stamp>2026-12-22</strong>.</p>
  <div class="retailer-note">Last Call Furnishings does not sell these pieces. Open the retailer link to confirm current stock and price. Purchases happen on the retailer's site.</div>
  <div class="update-grid" data-clearance-updates></div>
  <p><a href="/deals/">Open the deal directory</a> · <a href="/guides/furniture-clearance-calendar">Read when retailers usually markdown</a></p>
</main>
""",
        extra_js='<script src="/clearance-updates.js"></script>',
    )

    page(
        "shop.html",
        "Clearance and Outlet Deal Directory | Last Call Furnishings",
        "The former shop URL now opens the clearance and outlet deal directory. Links go to retailers' own sites.",
        "https://lastcallfurnishings.com/deals/",
        """
<main class="moved-box">
  <h1>The shop is now a deal directory</h1>
  <p>Last Call Furnishings no longer sells furniture. Use the <a href="/deals/">Clearance and Outlet Deal Directory</a> for retailer links, or start with the <a href="/guides/">buying guides</a>.</p>
</main>
""",
        extra_head='<meta http-equiv="refresh" content="0; url=/deals/"><meta name="robots" content="noindex, follow">',
    )


def write_legal() -> None:
    page(
        "about.html",
        "About Last Call Furnishings | Joshua Israel Ventures LLC",
        "Last Call Furnishings is an evergreen furniture buying-guide and deal-finder operated by Joshua Israel Ventures LLC. We do not sell furniture or process payments.",
        "https://lastcallfurnishings.com/about",
        """
<main class="page">
  <h1>About Last Call Furnishings</h1>
  <p><strong>Joshua Israel Ventures LLC</strong> owns and operates lastcallfurnishings.com and the Last Call Furnishings name. Last Call Furnishings is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company. It is not a separate company.</p>
  <p>The site is an evergreen furniture-buying guide and deal-finder. We publish original guides on materials, sizing, delivery paths, clearance timing, and upholstery. We also maintain free client-side tools and a directory of major retailers' clearance and outlet pages.</p>
  <p>We do not operate a storefront, warehouse, or dropship checkout. We do not add a markup to retailer prices. When you buy furniture, you buy it from the retailer on that retailer's own site.</p>
  <h2>What we publish</h2>
  <ul>
    <li>Buying guides with measurements, materials checks, and delivery planning.</li>
    <li>Free tools that run in your browser.</li>
    <li>A clearance and outlet directory with direct retailer links.</li>
    <li>Clearance updates with a last verified date, stored in a JSON file that can be refreshed without rewriting the page.</li>
  </ul>
  <h2>How to reach us</h2>
  <p>Email <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a> or use the <a href="/contact/">contact form</a>. Editorial standards are on the <a href="/editorial/">editorial policy</a> page.</p>
</main>
""",
    )

    page(
        "editorial/index.html",
        "Editorial Policy | Last Call Furnishings",
        "How Last Call Furnishings writes, dates, and updates furniture guides, tools, and clearance updates.",
        "https://lastcallfurnishings.com/editorial/",
        """
<main class="page">
  <h1>Editorial policy</h1>
  <p class="byline">Last Call Furnishings is operated by Joshua Israel Ventures LLC.</p>
  <p>Guides are written to help a shopper measure, compare materials, and read a retailer listing. We do not invent reviews, hide a retailer's return limits, or present a sale banner as a guaranteed lowest price.</p>
  <h2>Clearance updates</h2>
  <p>Clearance updates live in <a href="/clearance-updates.json">clearance-updates.json</a>. Each entry names the retailer, category, availability note, markdown range, retailer URL, and last verified date. We do not hardcode expired SKU prices as if they were current offers. If a later check cannot confirm a page, the entry should say so or be removed.</p>
  <h2>Retailer links</h2>
  <p>Directory and update links go to the retailer's own site. Purchases happen there. If affiliate links are added later, we will disclose that relationship on the relevant pages and in this policy. A commission, if one exists later, will not change the measuring or materials advice.</p>
  <h2>Corrections</h2>
  <p>If a guide or update is wrong, email <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a> or use the <a href="/contact/">contact form</a>. We update the page and the last verified date when a fact changes.</p>
  <h2>Independence</h2>
  <p>Last Call Furnishings does not sell furniture. Retailers do not approve our guides before publication.</p>
</main>
""",
    )

    page(
        "privacy.html",
        "Privacy Policy | Last Call Furnishings",
        "Privacy policy for lastcallfurnishings.com, operated by Joshua Israel Ventures LLC: contact form, analytics, hosting, and outbound retailer links.",
        "https://lastcallfurnishings.com/privacy",
        """
<main class="page">
  <h1>Privacy Policy</h1>
  <p class="fine">Last updated 22 December 2026.</p>
  <p><strong>Joshua Israel Ventures LLC</strong> owns and operates lastcallfurnishings.com and the Last Call Furnishings brand, and is the data controller for the personal information described here. Contact: <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a>.</p>
  <h2>What we collect</h2>
  <ul>
    <li><strong>Contact form.</strong> Our contact form is delivered by FormSubmit (formsubmit.co), which forwards your name, email, and message to our inbox. If you email us directly, we receive whatever you include.</li>
    <li><strong>Analytics and hosting.</strong> The site is hosted on Cloudflare and uses Cloudflare Web Analytics. The site also loads Google Analytics 4 (measurement ID G-HP5ZX5CRZ7), which may set first-party analytics cookies. You can opt out with Google’s browser add-on or by blocking googletagmanager.com and google-analytics.com.</li>
    <li><strong>Tools.</strong> The sizing and delivery tools run in your browser. The numbers you type are not sent to our server.</li>
  </ul>
  <h2>Retailer sites</h2>
  <p>When you follow a clearance or outlet link, you leave this site. The retailer's privacy policy applies to anything you do there, including any purchase.</p>
  <h2>Advertising</h2>
  <p>This site is built so it can carry advertising later, including Google AdSense if approved. If ads are enabled, Google and other vendors may use cookies to serve and measure ads. We will update this policy when advertising is turned on. You can manage Google ad settings at <a href="https://adssettings.google.com/" rel="noopener noreferrer" target="_blank">adssettings.google.com</a>.</p>
  <h2>How we use information</h2>
  <p>We use contact messages to answer you. We use analytics to understand which guides and tools are useful. We do not sell personal information.</p>
  <h2>Your choices</h2>
  <p>You can ask to see, correct, or delete personal information we hold by emailing <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a>.</p>
  <h2>Children</h2>
  <p>This site is not directed at children under 13.</p>
  <h2>Governing law</h2>
  <p>This privacy policy is governed by the laws of the State of Florida.</p>
</main>
""",
    )

    page(
        "contact/index.html",
        "Contact Last Call Furnishings",
        "Contact Last Call Furnishings, operated by Joshua Israel Ventures LLC. We reply by email.",
        "https://lastcallfurnishings.com/contact/",
        """
<section class="hero">
  <h1>Contact us</h1>
  <p>Questions about a guide, a tool, a clearance update, or a correction? Send a message and we will reply by email. We do not take furniture orders on this site.</p>
</section>
<form class="contact-form" action="https://formsubmit.co/joshuaofisrael@gmail.com" method="POST">
  <input type="hidden" name="_subject" value="[Contact: lastcallfurnishings.com]">
  <input type="hidden" name="_next" value="https://lastcallfurnishings.com/contact/thanks">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_captcha" value="false">
  <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
  <label for="name">Name</label>
  <input id="name" type="text" name="name" required autocomplete="name">
  <label for="email">Email</label>
  <input id="email" type="email" name="email" required autocomplete="email">
  <label for="message">Message</label>
  <textarea id="message" name="message" required></textarea>
  <button class="btn" type="submit">Send message</button>
  <p class="fine" style="margin-top:14px">Or email <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a>. Joshua Israel Ventures LLC operates this site.</p>
</form>
""",
    )

    page(
        "terms.html",
        "Terms of Use | Last Call Furnishings",
        "Terms of use for lastcallfurnishings.com. Joshua Israel Ventures LLC operates the site. Last Call Furnishings does not sell furniture.",
        "https://lastcallfurnishings.com/terms",
        """
<main class="page">
  <h1>Terms of Use</h1>
  <p class="fine">Last updated 22 December 2026.</p>
  <p>These terms cover your use of lastcallfurnishings.com. <strong>Joshua Israel Ventures LLC</strong> operates the site. Last Call Furnishings is a trade name of Joshua Israel Ventures LLC.</p>
  <h2>No furniture sales on this site</h2>
  <p>Last Call Furnishings does not sell furniture, take payment, or fulfill orders. Links to retailers go to those retailers' own sites. Any purchase is between you and the retailer.</p>
  <h2>General information only</h2>
  <p>Guides, tools, and clearance updates are general information. They are not a guarantee of fit, delivery, price, or stock. Measure your own space and read the retailer's terms before you buy.</p>
  <h2>Limitation of liability</h2>
  <p>To the fullest extent permitted by law, Joshua Israel Ventures LLC is not liable for indirect or consequential damages arising from use of this website or from a purchase made on a retailer site.</p>
  <h2>Governing law</h2>
  <p>These terms are governed by the laws of the State of Florida.</p>
</main>
""",
    )

    page(
        "disclaimer.html",
        "Disclaimer | Last Call Furnishings",
        "Disclaimer for lastcallfurnishings.com: guides and tools are general information, retailer links leave this site, and Joshua Israel Ventures LLC operates Last Call Furnishings.",
        "https://lastcallfurnishings.com/disclaimer",
        """
<main class="page">
  <h1>Disclaimer</h1>
  <p class="fine">Last updated 22 December 2026.</p>
  <p>Last Call Furnishings is a brand owned and operated by <strong>Joshua Israel Ventures LLC</strong>.</p>
  <h2>Guides and tools</h2>
  <p>Buying guides, size tables, calculators, and clearance notes are general guidance. They are not professional interior design, structural, or delivery advice. Measure your own rooms, doorways, stairs, and elevators.</p>
  <h2>Retailer links</h2>
  <p>Clearance and outlet links go to third-party retailer sites. Prices, stock, delivery, and returns are controlled by those retailers. We do not add a markup and we do not process those orders.</p>
  <h2>Advertising and future affiliate links</h2>
  <p>The site may display advertising later. If affiliate links are added, they will be disclosed. Today, directory links are ordinary retailer URLs.</p>
</main>
""",
    )

    page(
        "shipping.html",
        "Furniture Delivery Planning | Last Call Furnishings",
        "How furniture delivery usually works: parcel vs freight, threshold drop-off, and measuring the path before you order from a retailer.",
        "https://lastcallfurnishings.com/shipping",
        """
<main class="page">
  <h1>Furniture delivery planning</h1>
  <p>Last Call Furnishings does not ship furniture. This page explains the delivery terms you will meet on retailer sites so you can plan before you order.</p>
  <p>Small boxed pieces often travel by parcel. Sofas, beds, and dining tables often travel by freight. Freight may be a threshold or first-dry-area drop, which means the crew leaves the carton at the door or garage and you move it inside. Room-of-choice and white-glove delivery usually cost more.</p>
  <p>Measure the path before you pay. Use the <a href="/guides/measure-delivery-path">delivery-path guide</a> and the <a href="/tools/delivery-fit-checker">fit checker</a>. Confirm the retailer's delivery window, who must be home, and what happens if the truck cannot complete the drop.</p>
</main>
""",
    )

    page(
        "returns.html",
        "Furniture Returns: Read the Retailer's Rules | Last Call Furnishings",
        "Last Call Furnishings does not sell furniture. Learn what to check on a retailer's return, clearance, and damage rules before you buy.",
        "https://lastcallfurnishings.com/returns",
        """
<main class="page">
  <h1>Returns happen with the retailer</h1>
  <p>Last Call Furnishings does not sell furniture and cannot accept a return. If you buy from a retailer link on this site, that retailer's return policy controls the order.</p>
  <p>Clearance and outlet pieces are often final sale. Open the listing and look for final sale, as-is, or floor-model language before checkout. Photograph damage at delivery and follow the retailer's claim window, which is often only a few days.</p>
  <p>More background: <a href="/guides/furniture-returns-what-to-expect">furniture returns guide</a>.</p>
</main>
""",
    )

    page(
        "how-it-works/index.html",
        "How Last Call Furnishings Works",
        "How to use Last Call Furnishings: read a guide, run a free tool, then shop the retailer's own clearance page.",
        "https://lastcallfurnishings.com/how-it-works/",
        """
<main class="page">
  <h1>How this site works</h1>
  <ol>
    <li>Read the guide that matches the decision: materials, clearance timing, delivery path, room size, or upholstery.</li>
    <li>Run the free tools with your own measurements.</li>
    <li>Open a retailer clearance or outlet page from the <a href="/deals/">deal directory</a> or <a href="/clearance-updates/">clearance updates</a>.</li>
    <li>Buy on the retailer's site if the piece, price, and delivery terms still work.</li>
  </ol>
  <p>We do not reserve inventory, take payment, or add a markup.</p>
</main>
""",
    )

    page(
        "404.html",
        "Page not found | Last Call Furnishings",
        "This page could not be found on Last Call Furnishings.",
        "https://lastcallfurnishings.com/404.html",
        """
<main class="page">
  <h1>Page not found</h1>
  <p>Sorry, we could not find that page. It may have moved.</p>
  <p><a href="/">Go to the homepage</a> · <a href="/guides/">Browse guides</a> · <a href="/deals/">Open the deal directory</a></p>
</main>
""",
        extra_head='<meta name="robots" content="noindex, follow">',
    )


def write_guides() -> None:
    page(
        "guides/solid-wood-vs-veneer-mdf.html",
        "Solid Wood vs Veneer and MDF: How to Tell Before You Buy | Last Call Furnishings",
        "A practical inspection guide for solid wood, veneer, plywood, and MDF furniture: edges, backs, drawer boxes, weight, finish, and listing language.",
        "https://lastcallfurnishings.com/guides/solid-wood-vs-veneer-mdf",
        """
<main class="page">
  <p class="fine"><a href="/guides/">Guides</a> / Materials</p>
  <h1>How to spot real solid wood vs veneer and MDF</h1>
  <p>Furniture listings use “wood” for almost everything that is brown and rigid. Solid wood, wood veneer over plywood, wood veneer over MDF, and printed paper or vinyl over particleboard can look similar in a photo. They do not wear, repair, or hold screws the same way. This guide is an inspection sequence you can use in a store, on a clearance floor, or from a listing that shows the back, underside, and drawer boxes.</p>

  <h2>Start with the edges, not the pretty face</h2>
  <p>A solid-wood top shows the same grain wrapping over the edge, or a solid edge band that is clearly a thicker piece of the same species. Veneer is a thin slice of real wood glued to a substrate. On a veneered top the face grain often stops at a crisp line and the edge shows a different pattern, a plastic edge band, or a repeating printed grain. MDF edges look like dense, flour-like fiber if the finish is chipped. Particleboard edges look like compressed chips.</p>
  <p>Run a fingernail along an unfinished or lightly finished edge if the store allows it. Solid wood has pores and growth rings that continue. A printed finish repeats a pattern that does not match the face. If every table in the row shows the exact same knot in the exact same place, you are looking at a printed surface, not a flitch of wood.</p>

  <h2>Turn the piece around</h2>
  <p>The back and underside are where cost-cutting shows up. A solid-wood dresser often uses solid sides and a thinner back panel. That is normal. What you want to know is whether the visible case is solid, plywood, or MDF. Plywood shows layered plies on an unfinished edge. MDF is uniform. Particleboard is chunky. A paper dust cover under a dresser is not a defect by itself; a stapled cardboard back on a piece sold as “solid wood furniture” is a reason to read the materials list again.</p>

  <h2>Open every drawer</h2>
  <p>Drawer boxes tell the truth faster than a marketing name. Solid wood or plywood drawer boxes with dovetail or well-fitted dado joints usually outlast a stapled MDF box. Look at the drawer bottom: a thin hardboard panel in a groove is common and acceptable; a bottom that is only stapled on is weaker. Check the runners. Soft-close metal slides can sit on a mediocre case, so slides alone do not prove solid wood.</p>
  <p>Pull a drawer all the way out and look at the case behind it. Unfinished solid wood or plywood inside a case is a good sign. A shiny printed interior that matches the outside “oak” exactly is often a laminate.</p>

  <h2>Weight, smell, and screws</h2>
  <p>Solid hardwood is usually heavier than a same-size MDF case, but weight alone is a weak test because glass, stone, and thick MDF are also heavy. Fresh particleboard can smell sweet or chemical. Screw holes in MDF strip more easily than holes in solid wood or plywood, which matters if you will move the piece and reassemble it. Ask whether replacement hardware is available. Clearance floor models often have stripped cam locks even when the case is decent.</p>

  <h2>How listings hide the mix</h2>
  <table class="sizes">
    <thead><tr><th>Listing phrase</th><th>What it often means</th><th>What to confirm</th></tr></thead>
    <tbody>
      <tr><td>Solid wood</td><td>May mean solid wood only on legs, or solid wood plus veneer panels</td><td>Which parts are solid: top, legs, frame, drawer fronts?</td></tr>
      <tr><td>Wood veneer</td><td>Real wood skin over plywood, MDF, or particleboard</td><td>What is the substrate, and is the edge band wood or plastic?</td></tr>
      <tr><td>Engineered wood</td><td>Usually MDF, particleboard, or plywood</td><td>Ask for the actual substrate and finish</td></tr>
      <tr><td>Oak finish / walnut finish</td><td>Color, not species</td><td>Is there any oak or walnut in the piece?</td></tr>
      <tr><td>Rubberwood / acacia / mango</td><td>Often solid wood, sometimes with veneer accents</td><td>Confirm tops vs legs vs drawer fronts</td></tr>
    </tbody>
  </table>
  <p>A mixed piece can still be a good buy. A plywood case with a real wood veneer and solid legs is more repairable than a printed particleboard case. The problem is paying solid-wood money for a printed case, or expecting a veneer top to be sanded like a solid plank after a deep scratch.</p>

  <h2>Clearance-floor checks</h2>
  <p>Floor models collect chips on corners, swollen MDF near plant saucers, and sun fade on one side. Veneer chips are hard to hide because the substrate color shows through. Solid wood can often be sanded and refinished if the damage is shallow. Ask whether the floor model is sold as-is, whether hardware is complete, and whether the retailer will note existing damage on the receipt.</p>
  <p>If you are shopping online, ask for photos of the back, the underside, an open drawer, and a close-up of an edge. A seller who cannot show those views is asking you to trust the adjective “wood.”</p>
  <p>Next: <a href="/guides/furniture-clearance-calendar">when retailers markdown</a> · <a href="/deals/">deal directory</a> · <a href="/guides/upholstery-durability-guide">upholstery durability</a></p>
</main>
""",
    )

    page(
        "guides/furniture-clearance-calendar.html",
        "When US Furniture Retailers Run Real Clearance and Floor-Model Markdowns | Last Call Furnishings",
        "When major US furniture retailers typically mark down floor models, last-chance stock, and seasonal overstock, and how to tell a real clearance cut from a sale banner.",
        "https://lastcallfurnishings.com/guides/furniture-clearance-calendar",
        """
<main class="page">
  <p class="fine"><a href="/guides/">Guides</a> / Clearance timing</p>
  <h1>When major US furniture retailers run real clearance and floor-model markdowns</h1>
  <p>Furniture “sales” run almost every weekend. Real clearance is narrower: discontinued collections, floor models, last-chance pages, open-box returns, and seasonal overstock that a retailer needs out of the building. This guide is a calendar of when those deeper cuts usually appear, plus a way to check whether a tag is actually a markdown.</p>

  <h2>Three different discounts that get mixed together</h2>
  <ul>
    <li><strong>Promotional sale.</strong> A temporary price on current goods. The sofa is still in the line. The cut may be real, but the piece is not leaving the assortment.</li>
    <li><strong>Clearance or last chance.</strong> The retailer is exiting a SKU, color, or collection. Online last-chance pages are the cleanest public version of this.</li>
    <li><strong>Floor model or as-is.</strong> The piece sat in a showroom. The discount can be the deepest, and the return rule is often stricter. These rarely have a stable online SKU.</li>
  </ul>
  <p>A banner that says “sale” is not proof of clearance. Open the retailer’s clearance, outlet, or last-chance page, then compare the current price with the regular price on that same listing. If the retailer will not show a regular price, treat the percentage-off claim as unverified.</p>

  <h2>A practical yearly rhythm</h2>
  <p>These windows are patterns, not promises. Confirm the live page. Use the <a href="/clearance-updates/">clearance updates</a> for dated notes.</p>
  <table class="sizes">
    <thead><tr><th>Window</th><th>What often happens</th><th>What to watch</th></tr></thead>
    <tbody>
      <tr><td>January</td><td>Holiday leftovers, white-glove delivery slots open up, some floor models from holiday sets</td><td>Returns from December can refill open-box pages</td></tr>
      <tr><td>Presidents Day / late winter</td><td>Mattress and upholstery promotions; some case-goods clearance</td><td>Promotions are not the same as discontinued stock</td></tr>
      <tr><td>Memorial Day</td><td>Broad furniture promotions, outdoor sets start to move</td><td>Check whether indoor floor models are included</td></tr>
      <tr><td>July</td><td>Mid-year floor resets at some chains; outdoor clearance begins in hot climates</td><td>Ask the store, not only the website</td></tr>
      <tr><td>Labor Day</td><td>One of the more reliable furniture promotion weekends</td><td>Delivery calendars fill quickly</td></tr>
      <tr><td>October–November</td><td>Holiday sets arrive; older collections move to clearance to free floor space</td><td>Black Friday furniture deals are often packages, not floor models</td></tr>
      <tr><td>Late December</td><td>Year-end events at several national chains; last-chance pages stay useful after the holiday</td><td>Confirm the event end date on the retailer site</td></tr>
    </tbody>
  </table>

  <h2>Where floor models actually live</h2>
  <p>IKEA’s public Last Chance page is an online discontinued assortment; the deeper as-is deals are usually in the store. Rooms To Go publishes an outlet hub and also runs outlet stores with floor samples and overstock. Havertys lists Clearance Centers separately from the online sale page. Ashley separates clearance from outlet. West Elm, Pottery Barn, Crate &amp; Barrel, and CB2 publish clearance pages online, and many of those pieces are final sale. RH and Design Within Reach run seasonal sale events; member or outlet terms can change the real price.</p>
  <p>Call the store and ask four questions: Do you have floor models in this category? Are they sold as-is? Can I inspect the back and underside? What is the return rule if a hidden defect shows up after delivery? Write the answers down. A verbal “we can probably return it” is not a policy.</p>

  <h2>How to tell a real markdown in five minutes</h2>
  <ol>
    <li>Open the clearance or last-chance page, not the homepage banner.</li>
    <li>Find the regular price and the current price on the same listing.</li>
    <li>Check whether the piece is still offered in other colors at full price. If yes, this color may be the clearance.</li>
    <li>Read delivery. A cheap sofa with expensive freight can lose to a smaller cut with included delivery.</li>
    <li>Read returns. Final-sale clearance is a different product from a returnable sale piece.</li>
  </ol>
  <p>We do not publish a fake “today’s lowest price” list. Retailer pages change faster than a static article. Use the <a href="/deals/">deal directory</a> for the current official URLs, then confirm the tag yourself.</p>
</main>
""",
    )

    page(
        "guides/measure-delivery-path.html",
        "How to Measure Doorways, Stairwells, and Elevators Before Furniture Delivery | Last Call Furnishings",
        "Measure clear door width, hallway turns, stairwells, landings, and elevator cabs before furniture delivery. Includes packed-size checks and a free fit tool.",
        "https://lastcallfurnishings.com/guides/measure-delivery-path",
        """
<main class="page">
  <p class="fine"><a href="/guides/">Guides</a> / Delivery path</p>
  <h1>How to measure doorways, stairwells, and elevators before furniture delivery</h1>
  <p>Most failed furniture deliveries die in the path, not in the room. A sofa that fits the living room can still fail a 30-inch apartment door, a stair landing, or an elevator cab. Measure the packed size if the retailer publishes it. If they only publish assembled size, assume the carton is larger in at least one direction and ask.</p>

  <h2>What to measure, in order</h2>
  <ol>
    <li><strong>Street or curb to the first door.</strong> Note steps, a narrow gate, or a tight stoop.</li>
    <li><strong>Building entry door.</strong> Measure clear width with the door open 90 degrees, from the door face to the stop. Do not measure the trim.</li>
    <li><strong>Hallways.</strong> Width at the narrowest point, including radiators, shoe cabinets, and door swings.</li>
    <li><strong>Turns.</strong> A 90-degree turn needs more than hallway width. Measure the landing or the open floor at the corner.</li>
    <li><strong>Stairs.</strong> Width between rails, headroom, and the landing depth at the top and bottom.</li>
    <li><strong>Elevator.</strong> Cab width, depth, and height, plus the door opening. A sofa that fits the cab can still fail the elevator door.</li>
    <li><strong>Apartment or room door.</strong> Same clear-width method as the building door.</li>
  </ol>

  <h2>Clear width is not the listed door size</h2>
  <p>A door sold as 32 inches is often closer to 30 inches of usable opening once the door slab is open. The ADA Standards describe clear width for a swinging door as the opening with the door at 90 degrees. Older homes, closets, and some apartment doors are narrower than that. Take the door off its hinges if you are within an inch. That usually returns the thickness of the door, not a miracle.</p>

  <h2>The diagonal trick, used carefully</h2>
  <p>A rigid carton can sometimes tip through a doorway if the diagonal of the carton face is less than the door height and the remaining dimension is less than the clear width. Soft upholstery can compress a little. Glass, stone, and fully assembled case goods cannot. Do not plan a delivery around crushing a sofa through a door. If the numbers are tight, ask the retailer whether the piece ships knocked down.</p>

  <h2>Stairs and elevators</h2>
  <p>On stairs, the limiting dimension is often the landing, not the stair width. A long dining table or a boxed sectional needs room to pivot. Measure landing depth and the ceiling height above the turn. In a walk-up, count the flights and note whether the crew can rest the carton. For elevators, measure the cab with the door fully open and note any handrail that steals depth. If the building requires a freight elevator reservation, book it before the delivery day.</p>

  <h2>A worked example</h2>
  <p>Suppose a boxed sofa is 86 inches long, 38 inches deep, and 36 inches high. Your apartment door clear width is 31 inches and the door height is 80 inches. The sofa cannot go through standing on its feet. If you tip it so the 36-inch height becomes the vertical dimension, 36 inches still does not fit a 31-inch opening. If you can stand the carton so 38 inches is vertical, 38 is still wider than 31. This carton does not fit that door unless the retailer ships the sofa in sections or the door comes off and the frame is wider than the listing. Run the same numbers in the <a href="/tools/delivery-fit-checker">delivery fit checker</a>.</p>
  <p>After the path is clear, check the room with the <a href="/tools/room-clearance-calculator">room clearance calculator</a>.</p>
</main>
""",
    )

    page(
        "guides/room-clearance-sizing.html",
        "Sofa, Bed, and Dining Table Room Clearance Sizing Guide | Last Call Furnishings",
        "How much floor to leave around a sofa, bed, and dining table: walkways, chair pull-out, nightstand reach, and leftover clearance after furniture is placed.",
        "https://lastcallfurnishings.com/guides/room-clearance-sizing",
        """
<main class="page">
  <p class="fine"><a href="/guides/">Guides</a> / Room sizing</p>
  <h1>Sofa, bed, and dining-table room clearance sizing</h1>
  <p>A piece “fits” only if people can still walk, sit, and open drawers. This guide uses common planning clearances, then sends you to the calculator with your own room size. These are planning numbers, not building-code approvals.</p>

  <h2>The walkway number to start with</h2>
  <p>Plan about 36 inches for a route people use every day, such as the path from a door to a hallway. That matches the minimum clear width for accessible walking surfaces in the ADA Standards and is a comfortable household target. A secondary squeeze behind a sofa can be tighter, but a 24-inch gap feels like a corridor, not a living room.</p>

  <h2>Sofas and sectionals</h2>
  <p>Leave 14 to 18 inches between the sofa seat and a coffee table so knees and feet have room and a cup is still reachable. If two seats face each other, keep the conversation distance roughly 4 to 7 feet seat-front to seat-front when the room allows it. A sectional needs the same walkway on the open sides, plus space for a chaise to be walked around. Measure the chaise, not only the sofa length. Recliners need extra rear clearance; use the <a href="/guides/how-to-measure-for-a-recliner">recliner measuring guide</a>.</p>

  <h2>Beds</h2>
  <p>A queen mattress is about 60 by 80 inches. The bed frame is larger. Leave about 24 to 30 inches on the sides you use to make the bed, and enough room to open nightstand drawers. A storage bed needs the drawer pull length in front of the drawer, which can be 18 inches or more. If the only path to the closet runs beside the bed, protect that 36-inch walkway first and shrink the nightstands second.</p>

  <h2>Dining tables</h2>
  <p>The National Kitchen and Bath Association planning guidelines use about 24 inches of width per diner and recommend 32 inches from the table edge to a wall if nobody walks behind the chair, 36 inches if people edge past, and 44 inches to walk past. A 60 by 36 inch table that seats six therefore wants a room near 11 by 9 feet if people need to edge past seated diners. The <a href="/guides/dining-table-size-guide">dining table size guide</a> has the longer table and a seating calculator.</p>

  <h2>Put the numbers in one place</h2>
  <p>Write room length and width, then subtract the furniture footprint and the clearances you refuse to give up. If the leftover number is negative, the piece does not fit the way you live, even if it fits the empty floor. Use the <a href="/tools/room-clearance-calculator">room clearance calculator</a> for that arithmetic, then measure the delivery path before you order.</p>
  <table class="sizes">
    <thead><tr><th>Piece</th><th>Clearance to protect</th><th>Common miss</th></tr></thead>
    <tbody>
      <tr><td>Sofa</td><td>36" walkway; 14–18" to coffee table</td><td>Ignoring chaise depth</td></tr>
      <tr><td>Bed</td><td>24–30" on used sides; drawer pull for storage beds</td><td>Nightstands blocking the closet path</td></tr>
      <tr><td>Dining table</td><td>32–44" from table edge depending on traffic</td><td>Measuring the table and forgetting chairs</td></tr>
    </tbody>
  </table>
</main>
""",
    )

    page(
        "guides/upholstery-durability-guide.html",
        "Upholstery Durability: Rub Count, Fabric, Bonded Leather, and Top-Grain | Last Call Furnishings",
        "How to read upholstery durability: double rubs, fabric vs bonded leather vs top-grain leather, and what those labels do not promise.",
        "https://lastcallfurnishings.com/guides/upholstery-durability-guide",
        """
<main class="page">
  <p class="fine"><a href="/guides/">Guides</a> / Upholstery</p>
  <h1>Upholstery durability: rub count, fabric, bonded leather, and top-grain</h1>
  <p>Upholstery fails in predictable ways: abrasion, seam slip, cushion collapse, and finish cracking. Listings compress all of that into a fabric name and sometimes a rub count. This guide separates those claims so you can compare a clearance sofa with a full-price one without treating leather as automatically tougher than cloth.</p>

  <h2>What a rub count actually measures</h2>
  <p>A double-rub or Wyzenbeek number counts how many back-and-forth cycles a fabric survived on a lab machine before it showed wear. It is an abrasion test, not a stain test, a fade test, or a pet-claw test. Residential seating is often discussed in bands such as light duty under about 15,000 double rubs, medium duty around 15,000 to 30,000, and heavy duty above that. Those bands are industry rules of thumb, not a law. A 50,000 double-rub polyester can still pill, and a lower-count wool can still wear well if the weave is tight and the household is gentle.</p>
  <p>Martindale is the other common abrasion number, more often seen on imported fabric. Do not compare a Martindale number with a Wyzenbeek number as if they were the same scale.</p>

  <h2>Fabric is a family, not a grade</h2>
  <p>Performance polyester and olefin can take abrasion and cleaning better than a loose linen weave. Cotton can be comfortable and still show wear on arms. Boucle loops snag. Velvet can crush. A removable, washable cover is a durability feature even when the cloth itself is ordinary. Ask whether the cover comes off, whether the fabric is railroaded, and whether replacement covers exist. Clearance sofas often have discontinued fabric, which matters if you later need a cushion recovered.</p>

  <h2>Bonded leather is not a cheaper top-grain</h2>
  <p>Top-grain leather is the upper layer of the hide after the surface is sanded or corrected. Full-grain keeps more of the original surface. Both can last for years if the hide is decent and the finish is not abused. Bonded leather is shredded leather fiber mixed with binders and pressed onto a backing, then embossed. It can look convincing in a photo. It often peels or flakes once the coating fails, and it does not age like hide. If a listing says “leather match,” “bicast,” “bonded,” or “leather gel,” assume the seating surfaces may be real leather while the sides and back are not, or that the whole cover is a composite. Ask which surfaces are top-grain.</p>

  <h2>What to inspect on a floor model</h2>
  <ul>
    <li>Sit on the front rail and the arms. Those wear first.</li>
    <li>Look for peeling at seams, especially on bonded or bicast covers.</li>
    <li>Press cushions. Collapsed foam is expensive to fix and common on floor samples.</li>
    <li>Check the deck under the cushions. Broken sinuous springs show up as a hammock seat.</li>
    <li>Ask for the cleaning code: W, S, WS, or X. A beautiful fabric you cannot clean is a poor household choice.</li>
  </ul>
  <p>Pair this with <a href="/guides/boucle-furniture-care">boucle care</a> if the cover is looped yarn, and with the <a href="/deals/">deal directory</a> when you are ready to compare retailer clearance pages.</p>
</main>
""",
    )


def write_tools() -> None:
    page(
        "tools/room-clearance-calculator.html",
        "Room and Furniture Clearance Sizing Calculator | Last Call Furnishings",
        "Free client-side calculator for leftover walkway around a sofa, bed, or dining table. Enter room and furniture sizes in inches.",
        "https://lastcallfurnishings.com/tools/room-clearance-calculator",
        """
<main class="page">
  <p class="fine"><a href="/tools/">Tools</a> / Room clearance</p>
  <h1>Room and furniture clearance sizing calculator</h1>
  <p>Enter the room and the furniture footprint in inches. The calculator subtracts the piece from the room and reports leftover clearance on each pair of sides. It assumes the furniture is centered. It does not know about doors, radiators, or a chaise that sticks out. Read the <a href="/guides/room-clearance-sizing">room clearance guide</a> for the planning numbers.</p>
  <div class="calc">
    <label>Room length (inches) <input id="rl" type="number" min="1" step="0.1" value="144"></label>
    <label>Room width (inches) <input id="rw" type="number" min="1" step="0.1" value="120"></label>
    <label>Furniture length (inches) <input id="fl" type="number" min="1" step="0.1" value="84"></label>
    <label>Furniture depth (inches) <input id="fd" type="number" min="1" step="0.1" value="38"></label>
    <label>Walkway you want on the long sides (inches) <input id="need" type="number" min="0" step="0.1" value="36"></label>
    <button class="btn" type="button" id="run">Calculate clearance</button>
    <output id="out" aria-live="polite"></output>
  </div>
  <p>This tool runs in your browser. Nothing is uploaded.</p>
</main>
""",
        extra_js="""<script>
(function(){
  function n(id){var v=parseFloat(document.getElementById(id).value);return isNaN(v)?null:v}
  function run(){
    var rl=n("rl"), rw=n("rw"), fl=n("fl"), fd=n("fd"), need=n("need")||0, out=document.getElementById("out");
    if(!(rl&&rw&&fl&&fd)){out.textContent="Enter room and furniture sizes.";return}
    var leftL=rl-fl, leftW=rw-fd;
    var sideL=leftL/2, sideW=leftW/2;
    var lines=[];
    lines.push("Leftover along room length: "+leftL.toFixed(1)+" in ("+sideL.toFixed(1)+" in each end if centered).");
    lines.push("Leftover along room width: "+leftW.toFixed(1)+" in ("+sideW.toFixed(1)+" in each side if centered).");
    if(leftL<0||leftW<0){lines.push("The furniture footprint is larger than the room in at least one direction.")}
    else if(sideL<need||sideW<need){lines.push("Centered placement does not leave the "+need+" in walkway you asked for on every side.")}
    else{lines.push("Centered placement leaves at least "+need+" in on each side.")}
    out.textContent=lines.join("\\n");
  }
  document.getElementById("run").addEventListener("click", run);
  run();
})();
</script>""",
    )

    page(
        "tools/delivery-fit-checker.html",
        "Doorway and Hallway Delivery Fit Checker | Last Call Furnishings",
        "Free client-side checker for furniture delivery fit through doors, hallways, stair landings, and elevator cabs.",
        "https://lastcallfurnishings.com/tools/delivery-fit-checker",
        """
<main class="page">
  <p class="fine"><a href="/tools/">Tools</a> / Delivery fit</p>
  <h1>Doorway and hallway delivery fit checker</h1>
  <p>Enter the packed or assembled size that has to travel, then the tightest door, hall, stair landing, and elevator measurements. The checker tests whether any orientation of the box can pass each opening. Read <a href="/guides/measure-delivery-path">how to measure the delivery path</a> first.</p>
  <div class="calc">
    <label>Piece length (inches) <input id="pl" type="number" min="1" step="0.1" value="86"></label>
    <label>Piece depth (inches) <input id="pd" type="number" min="1" step="0.1" value="38"></label>
    <label>Piece height (inches) <input id="ph" type="number" min="1" step="0.1" value="36"></label>
    <label>Door clear width (inches) <input id="dw" type="number" min="1" step="0.1" value="32"></label>
    <label>Door height (inches) <input id="dh" type="number" min="1" step="0.1" value="80"></label>
    <label>Hallway width (inches) <input id="hw" type="number" min="1" step="0.1" value="36"></label>
    <label>Stair or landing width (inches) <input id="sw" type="number" min="1" step="0.1" value="36"></label>
    <label>Elevator door width (inches) <input id="ew" type="number" min="0" step="0.1" value="36"></label>
    <label>Elevator cab depth (inches) <input id="ed" type="number" min="0" step="0.1" value="54"></label>
    <label>Elevator cab height (inches) <input id="eh" type="number" min="0" step="0.1" value="84"></label>
    <button class="btn" type="button" id="run">Check the path</button>
    <output id="out" aria-live="polite"></output>
  </div>
  <p>This tool runs in your browser. Soft cushions can compress; this checker treats the size you enter as rigid.</p>
</main>
""",
        extra_js="""<script>
(function(){
  function n(id){var v=parseFloat(document.getElementById(id).value);return isNaN(v)?null:v}
  function fitsOpening(dims, openW, openH){
    var perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
    for(var i=0;i<perms.length;i++){
      var a=dims[perms[i][0]], b=dims[perms[i][1]], c=dims[perms[i][2]];
      if(a<=openW && b<=openH) return {ok:true, across:a, up:b, through:c};
      if(b<=openW && a<=openH) return {ok:true, across:b, up:a, through:c};
    }
    return {ok:false};
  }
  function run(){
    var dims=[n("pl"),n("pd"),n("ph")], out=document.getElementById("out");
    if(dims.some(function(x){return !x})){out.textContent="Enter the piece length, depth, and height.";return}
    var lines=[];
    var door=fitsOpening(dims, n("dw"), n("dh"));
    lines.push(door.ok ? "Door: a rigid orientation fits ("+door.across+" in across, "+door.up+" in up)." : "Door: no rigid orientation fits this clear width and height.");
    var hall=n("hw");
    if(hall){
      var hallOk=dims.some(function(x){return x<=hall}) && Math.min.apply(null,dims)<=hall;
      var smallest=Math.min.apply(null,dims);
      lines.push(smallest<=hall ? "Hallway: the smallest dimension is "+smallest+" in, within the "+hall+" in hall if you can carry it that way." : "Hallway: even the smallest dimension is wider than the hall.");
    }
    var stair=n("sw");
    if(stair){
      var smin=Math.min.apply(null,dims);
      lines.push(smin<=stair ? "Stairs or landing: smallest dimension "+smin+" in can pass a "+stair+" in width, but confirm landing depth for the long side." : "Stairs or landing: the piece is wider than the measured width in every orientation.");
    }
    var ew=n("ew"), ed=n("ed"), eh=n("eh");
    if(ew&&ed&&eh){
      var elevDoor=fitsOpening(dims, ew, eh);
      var cab = (dims[0]<=ed && dims[1]<=ew && dims[2]<=eh) || (dims[0]<=ew && dims[1]<=ed && dims[2]<=eh) || (dims[0]<=ed && dims[2]<=ew && dims[1]<=eh) || (dims[1]<=ed && dims[2]<=ew && dims[0]<=eh) || (dims[2]<=ed && dims[0]<=ew && dims[1]<=eh) || (dims[1]<=ed && dims[0]<=ew && dims[2]<=eh);
      lines.push(elevDoor.ok ? "Elevator door: a rigid orientation fits." : "Elevator door: no rigid orientation fits.");
      lines.push(cab ? "Elevator cab: the piece can occupy the cab in at least one orientation." : "Elevator cab: the piece does not fit the cab dimensions entered.");
    }
    out.textContent=lines.join("\\n");
  }
  document.getElementById("run").addEventListener("click", run);
  run();
})();
</script>""",
    )


STORE_PAGES = {
    "nightstand": "/guides/usb-nightstand-buying-guide",
    "storage-bed": "/guides/full-storage-bed-buying-guide",
    "recliner": "/guides/how-to-measure-for-a-recliner",
    "queen-oak-platform-bed": "/guides/queen-platform-bed-buying-guide",
    "queen-spindle-platform-bed": "/guides/queen-platform-bed-buying-guide",
    "queen-metal-bamboo-bed": "/guides/queen-platform-bed-buying-guide",
    "full-upholstered-usb-bed": "/guides/queen-platform-bed-buying-guide",
    "queen-bedroom-set": "/guides/queen-platform-bed-buying-guide",
    "tufted-loveseat": "/guides/accent-chair-loveseat-size-guide",
    "boucle-accent-chair": "/guides/accent-chair-loveseat-size-guide",
    "lounge-chair": "/guides/accent-chair-loveseat-size-guide",
    "tall-4-drawer-dresser": "/guides/clearance-dresser-buying-guide",
    "wide-7-drawer-dresser": "/guides/clearance-dresser-buying-guide",
    "rattan-dining-set": "/guides/dining-table-size-guide",
    "live-edge-dining-table": "/guides/dining-table-size-guide",
    "arch-storage-cabinet": "/guides/storage-cabinet-placement-guide",
    "black-accent-cabinet": "/guides/storage-cabinet-placement-guide",
    "rattan-tv-stand": "/guides/tv-stand-size-guide",
    "acacia-media-cabinet": "/guides/tv-stand-size-guide",
    "oak-2-drawer-nightstand": "/guides/nightstand-height-guide",
    "teak-coffee-table": "/guides/coffee-table-side-table-size-guide",
    "bf-rubberwood-square-coffee-table": "/guides/coffee-table-side-table-size-guide",
    "bf-rattan-door-nightstand": "/guides/nightstand-height-guide",
    "bf-wave-drawer-nightstand": "/guides/nightstand-height-guide",
    "bf-fluted-nightstand": "/guides/nightstand-height-guide",
    "bf-modular-floating-wall-shelf": "/guides/wall-shelf-mounting-load-guide",
    "bf-three-tier-wall-shelf": "/guides/wall-shelf-mounting-load-guide",
    "bf-boucle-swivel-counter-stool": "/guides/counter-stool-height-guide",
    "bf-backless-boucle-counter-stool": "/guides/counter-stool-height-guide",
    "bf-seagrass-flush-mount-light": "/guides/pendant-light-height-hardwired-fixture-guide",
    "bf-rattan-pendant-light": "/guides/pendant-light-height-hardwired-fixture-guide",
    "bf-nesting-end-tables-set-of-2": "/guides/coffee-table-side-table-size-guide",
    "bf-seagrass-two-tier-side-table": "/guides/coffee-table-side-table-size-guide",
    "bf-bamboo-sheet-set-queen": "/deals/",
    "bf-solid-wood-platform-bed-full": "/guides/queen-platform-bed-buying-guide",
    "bf-curved-metal-platform-bed-twin": "/guides/queen-platform-bed-buying-guide",
    "hk-glass-cone-pendant-light": "/guides/pendant-light-height-hardwired-fixture-guide",
    "hk-rattan-sideboard-cabinet": "/guides/storage-cabinet-placement-guide",
    "hk-seagrass-boucle-dining-chair": "/guides/dining-table-size-guide",
    "hk-glass-top-cane-nightstand": "/guides/nightstand-height-guide",
    "hk-floating-wall-shelf-black-oak": "/guides/wall-shelf-mounting-load-guide",
    "bundles": "/guides/room-clearance-sizing",
    "bundles/": "/guides/room-clearance-sizing",
    "bundles/index.html": "/guides/room-clearance-sizing",
    "bundles/guest-room-ready": "/guides/room-clearance-sizing",
    "bundles/mid-century-living-room": "/guides/room-clearance-sizing",
    "bundles/mid-century-queen-bedroom": "/guides/room-clearance-sizing",
    "bundles/queen-bed-and-bamboo-sheets": "/guides/room-clearance-sizing",
    "bundles/reading-corner": "/guides/room-clearance-sizing",
    "bundles/spindle-queen-sleep-set": "/guides/room-clearance-sizing",
    "hubs/bundles": "/deals/",
    "reserved": "/deals/",
    "success": "/deals/",
    "cancel": "/deals/",
    "checkout-pending": "/deals/",
    "shop": "/deals/",
}


def write_moved_pages() -> None:
    for slug, dest in STORE_PAGES.items():
        if slug in {"shop", "bundles", "bundles/"}:
            continue
        rel = slug if slug.endswith(".html") else f"{slug}.html"
        if slug.startswith("bundles/") and not slug.endswith(".html"):
            rel = f"{slug}.html"
        title_slug = slug.replace(".html", "")
        page(
            rel,
            "This furniture listing has moved | Last Call Furnishings",
            "Last Call Furnishings no longer sells this piece. Use the buying guides and retailer clearance directory instead.",
            f"https://lastcallfurnishings.com{dest if dest.endswith('/') else dest}",
            f"""
<main class="moved-box">
  <h1>This listing is no longer sold here</h1>
  <p>Last Call Furnishings does not sell furniture or process checkout. The old page <code>/{title_slug}</code> now points shoppers to current buying help.</p>
  <p><a class="btn" href="{dest}">Continue</a></p>
  <p><a href="/guides/">Guides</a> · <a href="/deals/">Deal directory</a> · <a href="/tools/">Tools</a></p>
</main>
""",
            extra_head=f'<meta http-equiv="refresh" content="0; url={dest}"><meta name="robots" content="noindex, follow">',
        )


def write_redirects() -> None:
    lines = ["/google4e121eec3fdeca39.html /google4e121eec3fdeca39 200"]
    for slug, dest in STORE_PAGES.items():
        clean = slug.replace(".html", "")
        lines.append(f"/{clean} {dest} 301")
        lines.append(f"/{clean}.html {dest} 301")
    (ROOT / "_redirects").write_text("\n".join(lines) + "\n", encoding="utf-8")


def update_remaining_chrome() -> None:
    skip = {
        "index.html", "about.html", "privacy.html", "terms.html", "disclaimer.html",
        "shipping.html", "returns.html", "shop.html", "404.html",
        "guides/index.html",
    }
    header_re = re.compile(r"<header>.*?</header>", re.S)
    footer_re = re.compile(r"<footer>.*?</footer>", re.S)
    new_header = "<header>\n" + NAV + "\n</header>"
    for path in ROOT.rglob("*.html"):
        rel = str(path.relative_to(ROOT))
        if rel in skip or rel.startswith("tools/") or rel.startswith("deals/") or rel.startswith("clearance-updates/"):
            continue
        if rel.startswith("guides/solid-wood") or rel.startswith("guides/furniture-clearance") or rel.startswith("guides/measure-delivery") or rel.startswith("guides/room-clearance") or rel.startswith("guides/upholstery"):
            continue
        text = path.read_text(encoding="utf-8")
        text = header_re.sub(new_header, text, count=1)
        text = footer_re.sub(FOOTER, text, count=1)
        text = text.replace('<script src="/checkout.js"></script>\n', "")
        text = text.replace('<script src="/checkout.js"></script>', "")
        text = text.replace("If we cannot fulfill your order, we refund you in full.", "Purchases happen on the retailer's site.")
        path.write_text(text, encoding="utf-8")


def write_sitemap() -> None:
    urls = [
        "/",
        "/guides/",
        "/guides/solid-wood-vs-veneer-mdf",
        "/guides/furniture-clearance-calendar",
        "/guides/measure-delivery-path",
        "/guides/room-clearance-sizing",
        "/guides/upholstery-durability-guide",
        "/tools/",
        "/tools/room-clearance-calculator",
        "/tools/delivery-fit-checker",
        "/deals/",
        "/clearance-updates/",
        "/about",
        "/editorial/",
        "/privacy",
        "/contact/",
        "/terms",
        "/disclaimer",
        "/shipping",
        "/returns",
        "/how-it-works/",
        "/image-policy/",
        "/hubs/",
        "/hubs/furniture",
        "/hubs/black-friday-cyber-monday",
        "/hubs/christmas-gifts",
        "/hubs/hanukkah-gifts",
    ]
    for p in sorted((ROOT / "guides").glob("*.html")):
        if p.name == "index.html":
            continue
        loc = f"/guides/{p.stem}"
        if loc not in urls:
            urls.append(loc)
    extras = [
        "/black-friday", "/early-black-friday-sales", "/hanukkah", "/advent-calendars",
        "/white-elephant", "/white-elephant-rules", "/pokemon-30th-delta-reign",
        "/matching-family-christmas-pajamas", "/christmas-pajama-order-by-dates",
        "/cozy-gifts-under-50",
    ]
    for e in extras:
        if e not in urls:
            urls.append(e)
    parts = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        pri = "1.0" if u == "/" else "0.8" if u.startswith("/guides") or u.startswith("/tools") or u in {"/deals/", "/clearance-updates/"} else "0.5"
        parts.append("  <url>")
        parts.append(f"    <loc>https://lastcallfurnishings.com{u}</loc>")
        parts.append(f"    <lastmod>{TODAY}</lastmod>")
        parts.append(f"    <priority>{pri}</priority>")
        parts.append("  </url>")
    parts.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(parts) + "\n", encoding="utf-8")


def write_llms() -> None:
    (ROOT / "llms.txt").write_text(
        """# Last Call Furnishings

> Last Call Furnishings is an evergreen furniture-buying guide and deal-finder operated by Joshua Israel Ventures LLC. The site publishes original guides, free sizing and delivery tools, and a directory of major furniture retailers' clearance and outlet pages. Last Call Furnishings does not sell furniture, add a markup, or process payments. Purchases happen on the retailer's own site.

## Core pages

- [Home](https://lastcallfurnishings.com/): guides, tools, and clearance updates
- [Buying guides](https://lastcallfurnishings.com/guides/)
- [Free tools](https://lastcallfurnishings.com/tools/)
- [Deal directory](https://lastcallfurnishings.com/deals/)
- [Clearance updates](https://lastcallfurnishings.com/clearance-updates/)
- [About](https://lastcallfurnishings.com/about)
- [Editorial policy](https://lastcallfurnishings.com/editorial/)
- [Privacy](https://lastcallfurnishings.com/privacy)
- [Contact](https://lastcallfurnishings.com/contact/)

## New guides

- [Solid wood vs veneer and MDF](https://lastcallfurnishings.com/guides/solid-wood-vs-veneer-mdf)
- [Furniture clearance calendar](https://lastcallfurnishings.com/guides/furniture-clearance-calendar)
- [Measure the delivery path](https://lastcallfurnishings.com/guides/measure-delivery-path)
- [Room clearance sizing](https://lastcallfurnishings.com/guides/room-clearance-sizing)
- [Upholstery durability](https://lastcallfurnishings.com/guides/upholstery-durability-guide)
""",
        encoding="utf-8",
    )


def main() -> None:
    write_core()
    write_legal()
    write_guides()
    write_tools()
    write_moved_pages()
    write_redirects()
    update_remaining_chrome()
    write_sitemap()
    write_llms()
    checkout = ROOT / "checkout.js"
    if checkout.exists():
        checkout.unlink()
    buy = Path("/workspace/functions/api/buy-click.js")
    if buy.exists():
        buy.unlink()
    print("built guide hub")


if __name__ == "__main__":
    main()

