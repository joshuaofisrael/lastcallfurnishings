#!/usr/bin/env python3
"""Generate dimension-lookup pages and apply sitewide rebrand nav/home updates."""
from __future__ import annotations

from pathlib import Path
from datetime import date
import re
import html as html_lib

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
TODAY = "2026-12-31"

NAV = """  <nav aria-label="Main">
    <a href="/guides/">Dimensions</a>
    <a href="/guides/living-room-layout">Room layouts</a>
    <a href="/shop">Shop</a>
    <a href="/about">About</a>
    <a href="/contact/">Contact</a>
  </nav>"""

OLD_NAV_RE = re.compile(
    r'<nav aria-label="Main">.*?</nav>',
    re.DOTALL,
)

ANALYTICS = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-HP5ZX5CRZ7"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-HP5ZX5CRZ7');
</script>"""

FOOTER = """<footer>
  <p class="footer-links">
    <a href="/terms">Terms</a>
    <a href="/privacy">Privacy</a>
    <a href="/disclaimer">Disclaimer</a>
    <a href="/contact/">Contact</a>
    <a href="/editorial/">Editorial policy</a>
    <a href="/image-policy/">Image policy</a>
  </p>
  <p class="footer-links">
    <a href="/guides/">Dimension guides</a>
    <a href="/shop">Shop</a>
    <a href="/about">About</a>
    <a href="/shipping">Shipping</a>
    <a href="/returns">Returns</a>
  </p>
  <p>Email <a href="mailto:joshuaofisrael@gmail.com">joshuaofisrael@gmail.com</a>. Dimension figures cite named standards; retail product links are optional.</p>
</footer>
<script src="/checkout.js"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "f1d7c761cb7543a5a2db3cdfc79de549"}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>"""

HEADER = f"""<header>
  <a class="brand" href="/">Last Call Furnishings</a>
  <input type="checkbox" id="navtoggle" class="navtoggle" aria-label="Open menu">
  <label for="navtoggle" class="navbtn" aria-hidden="true">Menu</label>
{NAV}
</header>"""

STYLE_BLOCK = """<style>
.sizes{border-collapse:collapse;width:100%;margin:12px 0;font-size:.95em}
.sizes th,.sizes td{border:1px solid #ddd;padding:6px 8px;text-align:left}
.sizes th{background:#f6f3ee}
.calc{border:1px solid #ddd;border-radius:8px;padding:14px;margin:14px 0;background:#fbfaf7}
.calc label{display:block;margin:6px 0}
.calc input,.calc select{width:7em;margin-left:6px}
.calc select{width:auto}
.calc output{display:block;margin-top:10px;white-space:pre-line}
.chooser{list-style:none;padding:0;margin:18px 0;display:grid;gap:12px}
.chooser a{display:block;border:1px solid var(--line,#d9cfc0);padding:14px 16px;text-decoration:none;background:#fffdf8}
.chooser .use{display:block;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#6a5e52;margin-bottom:4px}
.chooser strong{display:block;font-size:1.15em;font-weight:400;margin-bottom:4px}
</style>"""


def esc(s: str) -> str:
    return html_lib.escape(s, quote=True)


def page(
    *,
    slug: str,
    title: str,
    description: str,
    h1: str,
    dek: str,
    body: str,
    faqs: list[tuple[str, str]],
    sources: list[str],
    related: list[tuple[str, str]],
    date_published: str = TODAY,
    og_image: str = "https://lastcallfurnishings.com/img/live-edge-dining-table.jpg",
) -> str:
    url = f"https://lastcallfurnishings.com/guides/{slug}"
    faq_json = ",\n".join(
        [
            f"""    {{
      "@type": "Question",
      "name": {esc(q)!r},
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": {esc(a)!r}
      }}
    }}""".replace("&#x27;", "'")
            for q, a in faqs
        ]
    )
    # Use proper JSON escaping
    import json

    faq_entities = [
        {
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        }
        for q, a in faqs
    ]
    breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://lastcallfurnishings.com/"},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": "https://lastcallfurnishings.com/guides/"},
            {"@type": "ListItem", "position": 3, "name": h1, "item": url},
        ],
    }
    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": h1,
        "description": description,
        "url": url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "inLanguage": "en-US",
        "author": {
            "@type": "Organization",
            "name": "Last Call Furnishings",
            "url": "https://lastcallfurnishings.com/",
        },
        "publisher": {
            "@type": "Organization",
            "name": "Last Call Furnishings",
            "url": "https://lastcallfurnishings.com/",
        },
        "datePublished": date_published,
        "dateModified": TODAY,
        "image": og_image,
    }
    faq_page = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": faq_entities,
    }
    faq_html = "\n".join(f"      <dt>{esc(q)}</dt>\n      <dd>{a}</dd>" for q, a in faqs)
    related_html = " · ".join(f'<a href="{href}">{esc(label)}</a>' for href, label in related)
    sources_html = "\n".join(f"    <li>{s}</li>" for s in sources)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Last Call Furnishings">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{og_image}">
<link rel="canonical" href="{url}">
<link rel="stylesheet" href="/styles.css">
{STYLE_BLOCK}
<script type="application/ld+json">
{json.dumps(breadcrumb, indent=2)}
</script>
<script type="application/ld+json">
{json.dumps(article, indent=2)}
</script>
<script type="application/ld+json">
{json.dumps(faq_page, indent=2)}
</script>
{ANALYTICS}
</head>
<body>
{HEADER}
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span class="sep">›</span><a href="/guides/">Dimensions</a><span class="sep">›</span><span aria-current="page">{esc(h1)}</span></nav>

<main class="page">
  <p class="fine"><a href="/guides/">Dimension lookups</a></p>
  <h1>{esc(h1)}</h1>
  <p>{dek}</p>
{body}

  <section class="faq" id="faq">
    <h2>Quick answers</h2>
    <dl>
{faq_html}
    </dl>
  </section>

  <h2>Sources</h2>
  <ul>
{sources_html}
  </ul>

  <p class="fine">Related: {related_html} · <a href="/guides/">All dimension lookups</a></p>
</main>

{FOOTER}
"""


def mattress_table_rows() -> str:
    # ISPA finished mattress dimensions as published by Serta citing ISPA Dimension Standard
    rows = [
        ("Twin", "38 × 74½", "38 × 75"),
        ("Twin XL", "38 × 79½", "39 × 80"),
        ("Full", "53 × 74½", "53 × 75"),
        ("Full XL", "53 × 79½", "53 × 80"),
        ("Queen", "60 × 79½", "60 × 80"),
        ("King", "76 × 79½", "76 × 80"),
        ("California King", "72 × 83½", "72 × 84"),
    ]
    out = []
    for name, finished, foam in rows:
        out.append(f"      <tr><td>{name}</td><td>{finished}</td><td>{foam}</td></tr>")
    return "\n".join(out)


PAGES: dict[str, dict] = {}


def define_pages():
    common_clearance_sources = [
        'U.S. Access Board, <a href="https://www.access-board.gov/ada/#ada-403_5_1" rel="noopener noreferrer" target="_blank">2010 ADA Standards §403.5.1</a> (walking surface clear width)',
        'National Kitchen &amp; Bath Association, <a href="https://kb.nkba.org/uploads/2022/05/Kitchen-Planning-Guidelines.pdf" rel="noopener noreferrer" target="_blank">Kitchen Planning Guidelines with Access Standards</a> (walkways and seating clearances)',
    ]
    ispa_source = (
        'International Sleep Products Association dimensional guidelines, as published in Serta’s '
        '<a href="https://www.serta.com/pages/size-and-dimensions" rel="noopener noreferrer" target="_blank">Size and Dimensions</a> '
        'table labeled “ISPA Dimension Standard” (finished mattress ±½&quot;). ISPA’s own '
        '<a href="https://sleepproducts.org/publications/voluntary-dimensional-guidelines-for-bedding-products-components/" rel="noopener noreferrer" target="_blank">Voluntary Dimensional Guidelines for Bedding</a> publication page.'
    )

    PAGES["standard-sofa-depth"] = dict(
        slug="standard-sofa-depth",
        title="Standard Sofa Depth: Overall Depth, Seat Depth, Clearance",
        description="What “standard” sofa depth means in listings, how seat depth differs from overall depth, and the walkway clearance to leave in front.",
        h1="Standard sofa depth",
        dek="There is no NKBA or BIFMA number that defines a residential sofa’s overall depth. Listings use “depth” for the full front-to-back footprint, and “seat depth” for the usable cushion. Clearance around the sofa does have citable targets.",
        body=f"""
  <h2>1. Overall depth vs seat depth</h2>
  <p>Overall depth is the front edge of the sofa to the back of the frame or cushions — the floor it claims. Seat depth is the front of the seat cushion to the front face of the back cushion. A deep-seat sofa can share the same overall depth as a shallower one if the back cushions are thinner, so read both numbers on the spec sheet.</p>
  <table class="sizes">
    <caption>Common listing bands from US retail sofa guides (not a standards-body schedule)</caption>
    <thead><tr><th>Measure</th><th>Common listing band</th><th>What to check</th></tr></thead>
    <tbody>
      <tr><td>Overall depth</td><td>Often about 32&quot;–40&quot;; many three-seat sofas cluster near 35&quot;–38&quot;</td><td>Doorway and wall run; see doorway notes on the <a href="/guides/accent-chair-loveseat-size-guide">loveseat and accent chair guide</a></td></tr>
      <tr><td>Seat depth</td><td>Often about 20&quot;–25&quot; for upright seating; deeper lounge seats go past that</td><td>Thigh length and whether you sit upright or recline</td></tr>
      <tr><td>Typical three-seat width</td><td>Often about 72&quot;–90&quot;, with 84&quot; a common mid-size listing</td><td>Wall length and side tables</td></tr>
    </tbody>
  </table>
  <p class="fine">Those bands summarize how major US retailers describe sofa size in public buying guides (for example Wayfair’s sofa dimensions guide). They are merchandising conventions, not code. Measure your room and the doorway before you treat any “standard” label as a fit.</p>

  <h2>2. Clearance that is citable</h2>
  <ul>
    <li><strong>Main walkways: at least 36&quot;</strong> clear width, matching <a href="https://www.access-board.gov/ada/#ada-403_5_1" rel="noopener noreferrer" target="_blank">ADA Standards §403.5.1</a> and NKBA’s walkway guideline.</li>
    <li><strong>Sofa front to coffee table:</strong> a common planning gap is about 14&quot;–18&quot; (designer rule of thumb, not a code). See the <a href="/guides/coffee-table-side-table-size-guide">coffee and side table size guide</a>.</li>
    <li><strong>Behind or beside a sofa</strong> on a secondary path: leave enough to walk without turning sideways; use the 36&quot; target when that path is a main route.</li>
  </ul>

  <div class="calc" id="calculator">
    <h2>Sofa depth floor-claim helper</h2>
    <p class="fine">Adds overall depth to the gap you want in front. Inches. The 36&quot; walkway is the ADA/NKBA planning target for main routes.</p>
    <label>Overall sofa depth <input id="depth" type="number" min="24" max="50" value="38" step="0.5" inputmode="decimal"></label>
    <label>Gap in front (to table or open floor) <input id="gap" type="number" min="0" max="48" value="16" step="1" inputmode="decimal"></label>
    <label>Extra walkway beyond that gap <input id="walk" type="number" min="0" max="48" value="36" step="1" inputmode="decimal"></label>
    <output id="out" aria-live="polite"></output>
  </div>
  <script>
  (function(){{
    function f(i){{var v=parseFloat(document.getElementById(i).value);return isNaN(v)?null:v}}
    function ft(x){{var a=Math.floor(x/12),b=Math.round(x-a*12);if(b===12){{a++;b=0}}return a+"' "+b+'"'}}
    function run(){{
      var d=f("depth"),g=f("gap"),w=f("walk");
      if(d===null||g===null||w===null){{document.getElementById("out").textContent="Enter depth, gap, and walkway.";return}}
      var claim=d+g, total=claim+w;
      document.getElementById("out").textContent=[
        "Sofa plus front gap claims about "+claim.toFixed(1)+'" ('+ft(claim)+') from the wall or back line to the far side of the gap.',
        "Add a "+w+'" walkway beyond that and plan about "+total.toFixed(1)+'" ('+ft(total)+') in that direction.',
        "If the walkway is the only path through the room, keep it at least 36\\" (ADA 403.5.1 / NKBA walkway)."
      ].join("\\n");
    }}
    ["depth","gap","walk"].forEach(function(i){{var e=document.getElementById(i);e.addEventListener("input",run);e.addEventListener("change",run)}});run();
  }})();
  </script>

  <h2>3. Before you order</h2>
  <ol>
    <li>Write down overall depth, seat depth, width, and height from the maker’s sheet.</li>
    <li>Measure clear doorway width (door open 90° to the stop) using the method in <a href="https://www.access-board.gov/ada/#ada-404_2_3" rel="noopener noreferrer" target="_blank">ADA §404.2.3</a>.</li>
    <li>Tape the footprint plus the front gap on the floor and walk the route past it.</li>
  </ol>
""",
        faqs=[
            (
                "What is standard sofa depth?",
                "US retailers often list overall sofa depth around 32 to 40 inches, with many three-seat sofas near 35 to 38 inches. That is a listing convention, not an NKBA or BIFMA residential standard. Always use the product sheet.",
            ),
            (
                "How is seat depth different from overall depth?",
                "Seat depth is the usable cushion from the front edge to the back cushion. Overall depth is the full front-to-back footprint including the back.",
            ),
            (
                "How much space in front of a sofa?",
                "Plan about 14 to 18 inches to a coffee table (common design rule of thumb). Keep main walkways at least 36 inches clear (ADA 403.5.1 / NKBA walkway).",
            ),
        ],
        sources=common_clearance_sources
        + [
            'U.S. Access Board, <a href="https://www.access-board.gov/ada/#ada-404_2_3" rel="noopener noreferrer" target="_blank">ADA Standards §404.2.3</a> (door clear width measurement)',
            'Wayfair, <a href="https://www.wayfair.com/sca/ideas-and-advice/guides/sofa-dimensions-how-to-choose-the-right-size-sofa-for-your-home-T5595" rel="noopener noreferrer" target="_blank">Sofa Dimensions guide</a> (retail listing bands for overall and seat depth — cited as merchandising convention only)',
        ],
        related=[
            ("/guides/accent-chair-loveseat-size-guide", "Loveseat and accent chair fit"),
            ("/guides/standard-loveseat-dimensions", "Loveseat dimensions"),
            ("/guides/coffee-table-side-table-size-guide", "Coffee table size"),
            ("/guides/living-room-layout", "Living room layout"),
        ],
        og_image="https://lastcallfurnishings.com/img/tufted-loveseat.jpg",
    )

    PAGES["standard-loveseat-dimensions"] = dict(
        slug="standard-loveseat-dimensions",
        title="Loveseat Dimensions: Width, Depth, and Door Fit",
        description="Typical loveseat width and depth bands, doorway clear-width checks, and walkway clearance using ADA figures.",
        h1="Loveseat dimensions",
        dek="A loveseat is two-seat upholstered seating. There is no single standards-body “loveseat size,” so this page separates listing conventions from doorway and walkway rules you can cite.",
        body="""
  <h2>1. Common listing sizes</h2>
  <table class="sizes">
    <thead><tr><th>Label</th><th>Common width × depth</th><th>Notes</th></tr></thead>
    <tbody>
      <tr><td>Compact loveseat</td><td>About 60&quot; × 35&quot;</td><td>Retail convention band</td></tr>
      <tr><td>Mid loveseat</td><td>About 66&quot; × 35&quot;–38&quot;</td><td>Our live tufted loveseat lists 66.1&quot;W × 31.9&quot;D × 34.8&quot;H</td></tr>
      <tr><td>Apartment sofa (for contrast)</td><td>About 72&quot; × 35&quot;</td><td>Often sold as a small sofa, not a loveseat</td></tr>
    </tbody>
  </table>
  <p>Use the maker’s sheet. For door and floor math with a calculator, open the <a href="/guides/accent-chair-loveseat-size-guide">loveseat and accent chair fit guide</a>.</p>

  <h2>2. Doorway and walkway</h2>
  <p><a href="https://www.access-board.gov/ada/#ada-404_2_3" rel="noopener noreferrer" target="_blank">ADA §404.2.3</a> defines clear opening width for a swinging door and sets 32&quot; as the accessible minimum. Many interior doors are narrower — measure yours. Main walkways should stay at least 36&quot; (<a href="https://www.access-board.gov/ada/#ada-403_5_1" rel="noopener noreferrer" target="_blank">ADA §403.5.1</a>).</p>
""",
        faqs=[
            (
                "How wide is a standard loveseat?",
                "Listings often fall near 60 to 66 inches wide. That is a retail convention. Confirm the product sheet and your wall length.",
            ),
            (
                "Will a loveseat fit through a 30 inch door?",
                "Only if the smaller of depth and height is under the clear opening. A 31.9 inch deep loveseat needs about a 32 inch clear opening when carried width-first. Measure clear width with the door open 90 degrees.",
            ),
        ],
        sources=common_clearance_sources
        + [
            'U.S. Access Board, <a href="https://www.access-board.gov/ada/#ada-404_2_3" rel="noopener noreferrer" target="_blank">ADA Standards §404.2.3</a>',
            "Live product dimensions on this site’s tufted loveseat listing (66.1&quot; × 31.9&quot; × 34.8&quot;).",
        ],
        related=[
            ("/guides/accent-chair-loveseat-size-guide", "Fit calculator"),
            ("/guides/standard-sofa-depth", "Sofa depth"),
            ("/guides/living-room-layout", "Living room layout"),
        ],
        og_image="https://lastcallfurnishings.com/img/tufted-loveseat.jpg",
    )

    def bed_page(slug, size_name, mattress_w, mattress_l, finished_note, title, description, h1):
        PAGES[slug] = dict(
            slug=slug,
            title=title,
            description=description,
            h1=h1,
            dek=f"Start from the ISPA mattress footprint, then add the frame’s rails and headboard overhang from the maker’s sheet. Clearance beside the bed is a planning choice; walkways still use the 36&quot; ADA/NKBA target.",
            body=f"""
  <h2>1. Mattress footprint (ISPA)</h2>
  <p>US mattress sizes follow the International Sleep Products Association dimensional guidelines. Serta publishes the finished-mattress column of that schedule as the “ISPA Dimension Standard,” with a ±½&quot; tolerance on finished size.</p>
  <table class="sizes">
    <thead><tr><th>Size</th><th>Finished mattress (ISPA via Serta)</th><th>Common foam-core listing</th></tr></thead>
    <tbody>
{mattress_table_rows()}
    </tbody>
  </table>
  <p>For this page the {size_name} mattress is <strong>{mattress_w}&quot; × {mattress_l}&quot;</strong> on the foam-core / common retail listing column{finished_note}.</p>

  <h2>2. Frame vs mattress</h2>
  <p>A platform or storage frame is usually a few inches larger than the mattress on width and length once you include side rails and the headboard or footboard. Listings sometimes publish only mattress size. Ask for outer width × length × height, under-bed clearance, and whether a box spring is required.</p>
  <table class="sizes">
    <thead><tr><th>What to record</th><th>Why</th></tr></thead>
    <tbody>
      <tr><td>Outer frame W × L × H</td><td>Floor claim and doorway path</td></tr>
      <tr><td>Mattress size the frame accepts</td><td>Must match the ISPA size you bought</td></tr>
      <tr><td>Headboard thickness / wall gap</td><td>Outlets, baseboards, and nightstand depth</td></tr>
      <tr><td>Drawer or lift clearance</td><td>Storage beds need open space on the drawer side</td></tr>
    </tbody>
  </table>

  <h2>3. Bedroom clearance</h2>
  <ul>
    <li><strong>Main path past the bed:</strong> at least 36&quot; where people walk through (<a href="https://www.access-board.gov/ada/#ada-403_5_1" rel="noopener noreferrer" target="_blank">ADA §403.5.1</a> / NKBA walkway).</li>
    <li><strong>Sides you get in from:</strong> leave enough to sit and stand; many planners use about 24&quot; as a tight minimum and prefer more — that side clearance is a comfort rule of thumb, not an ISPA figure.</li>
    <li><strong>Nightstand height:</strong> match the finished mattress top; see the <a href="/guides/nightstand-height-guide">nightstand height guide</a>.</li>
  </ul>

  <div class="calc" id="calculator">
    <h2>{size_name} bed floor-claim helper</h2>
    <p class="fine">Defaults to the {size_name} mattress footprint. Replace with outer frame size when you have it. Inches.</p>
    <label>Outer width <input id="w" type="number" min="30" max="120" value="{mattress_w}" step="0.5" inputmode="decimal"></label>
    <label>Outer length <input id="l" type="number" min="60" max="100" value="{mattress_l}" step="0.5" inputmode="decimal"></label>
    <label>Clearance each long side <input id="side" type="number" min="0" max="48" value="24" step="1" inputmode="decimal"></label>
    <label>Clearance at foot <input id="foot" type="number" min="0" max="48" value="36" step="1" inputmode="decimal"></label>
    <output id="out" aria-live="polite"></output>
  </div>
  <script>
  (function(){{
    function f(i){{var v=parseFloat(document.getElementById(i).value);return isNaN(v)?null:v}}
    function ft(x){{var a=Math.floor(x/12),b=Math.round(x-a*12);if(b===12){{a++;b=0}}return a+"' "+b+'"'}}
    function run(){{
      var w=f("w"),l=f("l"),s=f("side"),ftot=f("foot");
      if(w===null||l===null||s===null||ftot===null){{document.getElementById("out").textContent="Enter all four numbers.";return}}
      var rw=w+2*s, rl=l+ftot;
      document.getElementById("out").textContent=[
        "With "+s+'" on both long sides and '+ftot+'" at the foot, plan about "+rw.toFixed(0)+'" × '+rl.toFixed(0)+'" ('+ft(rw)+" × "+ft(rl)+').',
        "That ignores a headboard wall gap and any dresser opposite the bed. Keep the main walking path ≥36\\" where people pass."
      ].join("\\n");
    }}
    ["w","l","side","foot"].forEach(function(i){{var e=document.getElementById(i);e.addEventListener("input",run);e.addEventListener("change",run)}});run();
  }})();
  </script>
""",
            faqs=[
                (
                    f"What are {size_name.lower()} bed dimensions?",
                    f"The {size_name} mattress is {mattress_w} by {mattress_l} inches on the common ISPA-linked retail schedule (finished size may be listed a half inch shorter). The frame is larger — use the outer dimensions on the product sheet.",
                ),
                (
                    "How much space around a bed?",
                    "Keep main walkways at least 36 inches (ADA 403.5.1). Side clearances for getting in and out are planning choices; many people want about 24 inches or more on sides they use.",
                ),
            ],
            sources=[ispa_source] + common_clearance_sources,
            related=[
                ("/guides/nightstand-height-guide", "Nightstand height"),
                ("/guides/bedroom-layout", "Bedroom layout"),
                ("/guides/bedroom-furniture-safety-checklist", "Bedroom safety"),
                ("/guides/dresser-dimensions", "Dresser dimensions"),
            ],
            og_image="https://lastcallfurnishings.com/img/queen-oak-platform-bed.jpg",
        )

    bed_page(
        "queen-bed-frame-dimensions",
        "Queen",
        60,
        80,
        " (finished ISPA column: 60 × 79½)",
        "Queen Bed Frame Dimensions: Mattress, Frame, Clearance",
        "Queen mattress is 60 by 80 inches on the ISPA-linked schedule. Add frame overhang and bedroom walkway clearance.",
        "Queen bed frame dimensions",
    )
    bed_page(
        "full-bed-frame-dimensions",
        "Full",
        53,
        75,
        " (finished ISPA column: 53 × 74½; often called double)",
        "Full Bed Frame Dimensions: Mattress, Frame, Clearance",
        "Full mattress is 53 by 75 inches on the ISPA-linked schedule. Add frame overhang and bedroom clearance.",
        "Full bed frame dimensions",
    )
    bed_page(
        "king-bed-frame-dimensions",
        "King",
        76,
        80,
        " (finished ISPA column: 76 × 79½; Eastern king)",
        "King Bed Frame Dimensions: Mattress, Frame, Clearance",
        "King mattress is 76 by 80 inches on the ISPA-linked schedule. Add frame overhang and bedroom clearance.",
        "King bed frame dimensions",
    )
    bed_page(
        "twin-bed-frame-dimensions",
        "Twin",
        38,
        75,
        " (finished ISPA column: 38 × 74½)",
        "Twin Bed Frame Dimensions: Mattress, Frame, Clearance",
        "Twin mattress is 38 by 75 inches on the ISPA-linked schedule. Add frame overhang and bedroom clearance.",
        "Twin bed frame dimensions",
    )

    PAGES["dining-table-size-for-6"] = dict(
        slug="dining-table-size-for-6",
        title="Dining Table Size for 6: Seats and Room Clearance",
        description="NKBA 24-inch seating width and 32/36/44-inch clearances applied to a six-person dining table, with room-size table.",
        h1="Dining table size for 6",
        dek="NKBA plans 24 inches of table edge per diner at a 30-inch-high table. Clearance behind chairs is 32, 36, or 44 inches depending on traffic. This page applies those figures to six seats.",
        body="""
  <h2>1. Seats</h2>
  <p>At a 30&quot; table, NKBA recommends a knee space <strong>24&quot; wide × 18&quot; deep</strong> per diner. Six seats usually means two per long side and one per end on a rectangle, or a round top whose circumference ÷ 24 is at least 6.</p>
  <table class="sizes">
    <thead><tr><th>Table</th><th>Seat math at 24&quot;/person</th><th>Room at 36&quot; clearance</th><th>Room at 44&quot; clearance</th></tr></thead>
    <tbody>
      <tr><td>60&quot; × 36&quot; rectangle</td><td>6 (2+2+1+1)</td><td>132&quot; × 108&quot; (11′ × 9′)</td><td>148&quot; × 124&quot;</td></tr>
      <tr><td>48&quot; round</td><td>About 6 (π×48÷24)</td><td>120&quot; across</td><td>136&quot; across</td></tr>
      <tr><td>60&quot; round</td><td>About 7</td><td>132&quot; across</td><td>148&quot; across</td></tr>
    </tbody>
  </table>
  <p>Room sizes assume the same clearance on every side. Mix clearances if one side is against a wall (32&quot; with no traffic) and another is a walkway (44&quot;). Full calculator: <a href="/guides/dining-table-size-guide">dining table size guide</a>.</p>

  <h2>2. Clearance reminder</h2>
  <ul>
    <li>32&quot; — no traffic behind the diner (NKBA)</li>
    <li>36&quot; — edge past a seated diner (NKBA)</li>
    <li>44&quot; — walk past a seated diner (NKBA)</li>
    <li>60&quot; — wheelchair passage behind seating (NKBA access standard)</li>
  </ul>
""",
        faqs=[
            (
                "What size dining table seats 6?",
                "A 60 by 36 inch rectangle seats six at 24 inches per person (NKBA). A 48 inch round table also seats about six by circumference math.",
            ),
            (
                "What room size for a 6 person table?",
                "A 60 by 36 inch table with 36 inch clearance all around needs about 11 by 9 feet. Use 44 inches if people walk behind chairs.",
            ),
        ],
        sources=common_clearance_sources
        + [
            'NKBA seating clearance: 24&quot; wide × 18&quot; deep knee space at 30&quot; tables — <a href="https://kb.nkba.org/uploads/2022/05/Kitchen-Planning-Guidelines.pdf" rel="noopener noreferrer" target="_blank">Kitchen Planning Guidelines PDF</a>',
            'U.S. Access Board, <a href="https://www.access-board.gov/ada/#ada-902_3" rel="noopener noreferrer" target="_blank">ADA §902.3</a> (accessible dining surface height 28&quot;–34&quot;)',
        ],
        related=[
            ("/guides/dining-table-size-guide", "Full dining table calculator"),
            ("/guides/dining-table-size-for-8", "Table size for 8"),
            ("/guides/dining-room-layout", "Dining room layout"),
            ("/guides/counter-stool-height-guide", "Counter vs bar stool height"),
        ],
        og_image="https://lastcallfurnishings.com/img/live-edge-dining-table.jpg",
    )

    PAGES["dining-table-size-for-8"] = dict(
        slug="dining-table-size-for-8",
        title="Dining Table Size for 8: Seats and Room Clearance",
        description="NKBA 24-inch seating width applied to eight-person dining tables, with 36 and 44 inch clearance room sizes.",
        h1="Dining table size for 8",
        dek="Eight seats at 24 inches each need more table edge and more room behind chairs. Use NKBA’s 32/36/44 inch traffic clearances to size the room.",
        body="""
  <h2>1. Seats</h2>
  <table class="sizes">
    <thead><tr><th>Table</th><th>Seat math at 24&quot;/person</th><th>Room at 36&quot; clearance</th><th>Room at 44&quot; clearance</th></tr></thead>
    <tbody>
      <tr><td>72&quot; × 36&quot; rectangle</td><td>8</td><td>144&quot; × 108&quot; (12′ × 9′)</td><td>160&quot; × 124&quot;</td></tr>
      <tr><td>84&quot; × 40&quot; rectangle</td><td>8</td><td>156&quot; × 112&quot;</td><td>172&quot; × 128&quot;</td></tr>
      <tr><td>60&quot; round</td><td>About 7 — tight for 8</td><td>132&quot; across</td><td>148&quot; across</td></tr>
    </tbody>
  </table>
  <p>Legs, pedestals, and corner seats can reduce the count. Prefer a longer rectangle when eight adults need elbow room. Calculator: <a href="/guides/dining-table-size-guide">dining table size guide</a>.</p>
""",
        faqs=[
            (
                "What size table seats 8?",
                "A 72 by 36 inch rectangle seats eight at 24 inches per person (NKBA). An 84 by 40 inch table also seats eight with more elbow room.",
            ),
            (
                "What room for an 8 person dining table?",
                "A 72 by 36 inch table with 36 inch clearance needs about 12 by 9 feet. Use 44 inch clearance if the dining area is also a walkway.",
            ),
        ],
        sources=common_clearance_sources
        + [
            'NKBA <a href="https://kb.nkba.org/uploads/2022/05/Kitchen-Planning-Guidelines.pdf" rel="noopener noreferrer" target="_blank">Kitchen Planning Guidelines</a> (seating and traffic clearance)',
        ],
        related=[
            ("/guides/dining-table-size-for-6", "Table size for 6"),
            ("/guides/dining-table-size-guide", "Full calculator"),
            ("/guides/dining-room-layout", "Dining room layout"),
        ],
        og_image="https://lastcallfurnishings.com/img/live-edge-dining-table.jpg",
    )

    PAGES["dresser-dimensions"] = dict(
        slug="dresser-dimensions",
        title="Dresser Dimensions: Height, Depth, Drawer Clearance",
        description="Typical dresser height and depth bands, drawer swing clearance, walkways, and tip-over anchoring with CPSC cites.",
        h1="Dresser dimensions",
        dek="Dressers are not on an ISPA-style national size schedule. Record width, depth, height, and drawer travel from the maker, then leave walkway and tip-over space.",
        body="""
  <h2>1. What to measure</h2>
  <table class="sizes">
    <thead><tr><th>Measure</th><th>Why it matters</th></tr></thead>
    <tbody>
      <tr><td>Width × depth × height</td><td>Wall run and floor claim</td></tr>
      <tr><td>Drawer open depth</td><td>Standing room in front while drawers are open</td></tr>
      <tr><td>Weight / tip-over kit</td><td>Anchor to studs; see CPSC guidance below</td></tr>
    </tbody>
  </table>
  <p>Live examples on this site: the wide 7-drawer dresser and tall 4-drawer dresser pages list their footprints. Compare tall vs wide against your wall length, not against a generic “standard height.”</p>

  <h2>2. Clearance</h2>
  <ul>
    <li>Keep the path in front usable with drawers open — plan the cabinet depth plus drawer travel plus standing room.</li>
    <li>Main walkways elsewhere in the room: at least 36&quot; (<a href="https://www.access-board.gov/ada/#ada-403_5_1" rel="noopener noreferrer" target="_blank">ADA §403.5.1</a>).</li>
  </ul>

  <h2>3. Tip-over</h2>
  <p>The U.S. Consumer Product Safety Commission warns that clothing storage units can tip when children climb or pull drawers. Use the manufacturer’s anchoring kit into wall studs. Read our <a href="/guides/bedroom-furniture-safety-checklist">bedroom furniture safety checklist</a> and CPSC’s furniture tip-over pages before you place a tall unit.</p>
""",
        faqs=[
            (
                "How deep is a dresser?",
                "Depth varies by model. Use the product sheet. Plan extra space in front equal to drawer travel so drawers can open fully.",
            ),
            (
                "Do dressers need to be anchored?",
                "Yes when children are present or the unit is tall and tip-prone. Follow the manufacturer kit and CPSC tip-over guidance; anchor into studs.",
            ),
        ],
        sources=common_clearance_sources
        + [
            'U.S. CPSC, <a href="https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Tipover-Information-Center" rel="noopener noreferrer" target="_blank">Tip-Over Information Center</a>',
        ],
        related=[
            ("/guides/bedroom-layout", "Bedroom layout"),
            ("/guides/bedroom-furniture-safety-checklist", "Safety checklist"),
            ("/guides/nightstand-height-guide", "Nightstand height"),
        ],
        og_image="https://lastcallfurnishings.com/img/wide-7-drawer-dresser.jpg",
    )

    PAGES["coffee-table-height"] = dict(
        slug="coffee-table-height",
        title="Coffee Table Height vs Sofa Seat Height",
        description="Match coffee table height to sofa seat height, keep a 14–18 inch gap, and preserve 36 inch walkways.",
        h1="Coffee table height",
        dek="Height should sit near the sofa seat. Length and gap rules live on the full coffee and side table guide; this page answers the height question only.",
        body="""
  <h2>1. Height vs seat</h2>
  <p>A common planning rule is to keep coffee table height within about <strong>1–2 inches of sofa seat height</strong>. Many seats land near 16&quot;–18&quot;, so tables often sit in a similar band. That pairing is a design convention, not a building code.</p>
  <p>Our live rounded square coffee table lists about <strong>16.9&quot; high</strong>.</p>

  <h2>2. Gap and walkway</h2>
  <ul>
    <li>About 14&quot;–18&quot; from seat front to table (planning convention).</li>
    <li>Main walkways at least 36&quot; (<a href="https://www.access-board.gov/ada/#ada-403_5_1" rel="noopener noreferrer" target="_blank">ADA §403.5.1</a>).</li>
  </ul>
  <p>Length (~⅔ of sofa) and side-table arm height: <a href="/guides/coffee-table-side-table-size-guide">full coffee and side table size guide</a>.</p>
""",
        faqs=[
            (
                "How tall should a coffee table be?",
                "Aim within about 1 to 2 inches of the sofa seat height. Measure your seat; do not rely on a catalog “standard.”",
            ),
            (
                "How far from the sofa?",
                "About 14 to 18 inches is the usual planning gap. Keep main walkways 36 inches clear.",
            ),
        ],
        sources=common_clearance_sources
        + [
            "Product height from this site’s live coffee table listing (~16.9&quot;).",
        ],
        related=[
            ("/guides/coffee-table-side-table-size-guide", "Full table size guide"),
            ("/guides/standard-sofa-depth", "Sofa depth"),
            ("/guides/living-room-layout", "Living room layout"),
        ],
        og_image="https://lastcallfurnishings.com/img/teak-coffee-table.jpg",
    )

    PAGES["living-room-layout"] = dict(
        slug="living-room-layout",
        title="Living Room Layout: Walkways, Conversation, Clearances",
        description="Lay out a living room with 36 inch walkways, sofa-to-table gaps, and conversation distance — citing ADA and Hall.",
        h1="Living room layout",
        dek="One job: place seating so people can walk, reach a table, and talk. Use cited walkway rules and measured furniture depths — not a catalog room scene.",
        body="""
  <h2>1. Paths first</h2>
  <p>Mark the routes people already take: door to seating, seating to kitchen, seating to stairs. Keep those paths at least <strong>36&quot;</strong> clear (<a href="https://www.access-board.gov/ada/#ada-403_5_1" rel="noopener noreferrer" target="_blank">ADA §403.5.1</a> / NKBA walkway). Furniture gets what remains.</p>

  <h2>2. Seating group</h2>
  <ul>
    <li>Sofa or loveseat on the longest usable wall, with overall depth from the <a href="/guides/standard-sofa-depth">sofa depth</a> or <a href="/guides/standard-loveseat-dimensions">loveseat</a> sheets.</li>
    <li>Coffee table about 14&quot;–18&quot; from the seat front; height near the seat — <a href="/guides/coffee-table-height">coffee table height</a>.</li>
    <li>Facing seats roughly 4–7 feet apart seat-front to seat-front for casual talk (Edward T. Hall’s close social distance in proxemics; see Britannica’s summary of <a href="https://www.britannica.com/topic/proxemics" rel="noopener noreferrer" target="_blank">proxemics</a>).</li>
  </ul>

  <h2>3. Checklist</h2>
  <ol>
    <li>Tape footprints including sofa depth and table gap.</li>
    <li>Check doorway clear width for each piece (<a href="https://www.access-board.gov/ada/#ada-404_2_3" rel="noopener noreferrer" target="_blank">ADA §404.2.3</a>).</li>
    <li>Confirm TV stand width against the screen — <a href="/guides/tv-stand-size-guide">TV stand size guide</a>.</li>
  </ol>
""",
        faqs=[
            (
                "How wide should living room walkways be?",
                "At least 36 inches for main walking surfaces (ADA 403.5.1 and NKBA walkway guidance).",
            ),
            (
                "How far should seats face each other?",
                "About 4 to 7 feet seat front to seat front for casual conversation, following Hall’s close social distance.",
            ),
        ],
        sources=common_clearance_sources
        + [
            'Encyclopaedia Britannica, <a href="https://www.britannica.com/topic/proxemics" rel="noopener noreferrer" target="_blank">Proxemics</a> (Hall’s distance zones)',
            'U.S. Access Board, <a href="https://www.access-board.gov/ada/#ada-404_2_3" rel="noopener noreferrer" target="_blank">ADA §404.2.3</a>',
        ],
        related=[
            ("/guides/standard-sofa-depth", "Sofa depth"),
            ("/guides/coffee-table-side-table-size-guide", "Coffee table size"),
            ("/guides/accent-chair-loveseat-size-guide", "Loveseat fit calculator"),
            ("/guides/bedroom-layout", "Bedroom layout"),
        ],
        og_image="https://lastcallfurnishings.com/img/bundles/mid-century-living-room.jpg",
    )

    PAGES["bedroom-layout"] = dict(
        slug="bedroom-layout",
        title="Bedroom Layout: Bed Clearance, Nightstands, Dressers",
        description="Place a bed with ISPA mattress sizes, 36 inch paths, nightstand height match, and dresser tip-over anchoring.",
        h1="Bedroom layout",
        dek="Start with the mattress size you own, then the frame’s outer footprint, then nightstands and storage. Paths stay at least 36 inches where people walk.",
        body="""
  <h2>1. Bed first</h2>
  <p>Use the ISPA-linked mattress size, then outer frame dimensions. Lookups:</p>
  <ul>
    <li><a href="/guides/twin-bed-frame-dimensions">Twin</a></li>
    <li><a href="/guides/full-bed-frame-dimensions">Full</a></li>
    <li><a href="/guides/queen-bed-frame-dimensions">Queen</a></li>
    <li><a href="/guides/king-bed-frame-dimensions">King</a></li>
  </ul>

  <h2>2. Nightstands and dressers</h2>
  <ul>
    <li>Nightstand top within about 2&quot;–4&quot; of the finished mattress — <a href="/guides/nightstand-height-guide">nightstand height guide</a>.</li>
    <li>Dresser: plan drawer travel and anchor tip-prone units — <a href="/guides/dresser-dimensions">dresser dimensions</a> and the <a href="/guides/bedroom-furniture-safety-checklist">safety checklist</a>.</li>
  </ul>

  <h2>3. Paths</h2>
  <p>Keep the route from the door to the bed and closet at least 36&quot; where it is a walking surface (<a href="https://www.access-board.gov/ada/#ada-403_5_1" rel="noopener noreferrer" target="_blank">ADA §403.5.1</a>). Freight path tips: <a href="/guides/bedroom-furniture-freight-delivery">freight delivery guide</a>.</p>
""",
        faqs=[
            (
                "How much space around a bed?",
                "Keep main walkways at least 36 inches. Side clearances for getting in are planning choices; measure nightstand width and drawer swings too.",
            ),
            (
                "What size is a queen mattress?",
                "60 by 80 inches on the common ISPA-linked schedule (finished listings may show 60 by 79.5). See the queen bed frame dimensions page.",
            ),
        ],
        sources=[
            'International Sleep Products Association dimensional guidelines via Serta’s <a href="https://www.serta.com/pages/size-and-dimensions" rel="noopener noreferrer" target="_blank">ISPA Dimension Standard table</a>',
        ]
        + common_clearance_sources
        + [
            'U.S. CPSC <a href="https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Tipover-Information-Center" rel="noopener noreferrer" target="_blank">Tip-Over Information Center</a>',
        ],
        related=[
            ("/guides/queen-bed-frame-dimensions", "Queen bed dimensions"),
            ("/guides/nightstand-height-guide", "Nightstand height"),
            ("/guides/living-room-layout", "Living room layout"),
            ("/guides/dining-room-layout", "Dining room layout"),
        ],
        og_image="https://lastcallfurnishings.com/img/queen-oak-platform-bed.jpg",
    )

    PAGES["dining-room-layout"] = dict(
        slug="dining-room-layout",
        title="Dining Room Layout: Table Clearance and Seating",
        description="Lay out a dining room with NKBA 32/36/44 inch chair clearances and 24 inch seating width.",
        h1="Dining room layout",
        dek="The table size is the easy half. Clearance behind pulled-out chairs decides whether the room still works as a walkway.",
        body="""
  <h2>1. NKBA clearances</h2>
  <ul>
    <li>32&quot; — no traffic behind a seated diner</li>
    <li>36&quot; — edge past</li>
    <li>44&quot; — walk past</li>
    <li>60&quot; — wheelchair passage (NKBA access standard)</li>
  </ul>
  <p>Source: <a href="https://kb.nkba.org/uploads/2022/05/Kitchen-Planning-Guidelines.pdf" rel="noopener noreferrer" target="_blank">NKBA Kitchen Planning Guidelines PDF</a>.</p>

  <h2>2. Pick the table from the seats</h2>
  <ul>
    <li><a href="/guides/dining-table-size-for-6">Size for 6</a></li>
    <li><a href="/guides/dining-table-size-for-8">Size for 8</a></li>
    <li><a href="/guides/dining-table-size-guide">Full calculator</a></li>
  </ul>

  <h2>3. Lighting and stools</h2>
  <p>Pendant height over the table and hardwired fixture notes: <a href="/guides/pendant-light-height-hardwired-fixture-guide">pendant light height guide</a>. Counter vs bar seating: <a href="/guides/counter-stool-height-guide">counter stool height guide</a>.</p>
""",
        faqs=[
            (
                "How much space behind dining chairs?",
                "NKBA recommends 32 inches with no traffic, 36 inches to edge past, and 44 inches to walk past, measured from the table edge.",
            ),
            (
                "How much table edge per person?",
                "24 inches wide at a 30 inch high table (NKBA knee space guidance).",
            ),
        ],
        sources=common_clearance_sources
        + [
            'NKBA <a href="https://kb.nkba.org/uploads/2022/05/Kitchen-Planning-Guidelines.pdf" rel="noopener noreferrer" target="_blank">Kitchen Planning Guidelines with Access Standards</a>',
        ],
        related=[
            ("/guides/dining-table-size-guide", "Dining table calculator"),
            ("/guides/dining-table-size-for-6", "Table for 6"),
            ("/guides/living-room-layout", "Living room layout"),
            ("/guides/bedroom-layout", "Bedroom layout"),
        ],
        og_image="https://lastcallfurnishings.com/img/live-edge-dining-table.jpg",
    )


def write_pages():
    define_pages()
    out_dir = SITE / "guides"
    for slug, meta in PAGES.items():
        path = out_dir / f"{slug}.html"
        path.write_text(page(**meta), encoding="utf-8")
        print("wrote", path.relative_to(ROOT))


NEW_NAV_BLOCK = NAV


def update_nav_all():
    count = 0
    for path in SITE.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        if 'aria-label="Main"' not in text:
            continue
        new_text, n = OLD_NAV_RE.subn(NEW_NAV_BLOCK, text, count=1)
        if n:
            path.write_text(new_text, encoding="utf-8")
            count += 1
    print(f"updated nav on {count} files")


REDIRECTS = """# Forced 301s: thin shopping/seasonal pages → dimension lookups (rebrand)
# Format: from to status!
/guides/usb-nightstand-buying-guide /guides/nightstand-height-guide 301!
/guides/usb-nightstand-vs-traditional /guides/nightstand-height-guide 301!
/guides/full-storage-bed-buying-guide /guides/full-bed-frame-dimensions 301!
/guides/queen-platform-bed-buying-guide /guides/queen-bed-frame-dimensions 301!
/guides/clearance-dresser-buying-guide /guides/dresser-dimensions 301!
/guides/power-recliner-buying-guide /guides/how-to-measure-for-a-recliner 301!
/guides/power-recliner-vs-manual /guides/how-to-measure-for-a-recliner 301!
/guides/how-we-curate-clearance-furniture /about 301!
/guides/hottest-toys-2026 /guides/ 301!
/guides/boucle-furniture-care /guides/accent-chair-loveseat-size-guide 301!
/pokemon-30th-delta-reign / 301!
/white-elephant /guides/ 301!
/white-elephant-rules /guides/ 301!
/cozy-gifts-under-50 /guides/ 301!
/matching-family-christmas-pajamas /christmas-pajama-order-by-dates 301!
/hanukkah /guides/ 301!
/hubs/christmas-gifts /guides/ 301!
/hubs/hanukkah-gifts /guides/ 301!
/hubs/bundles /bundles/ 301!
/google4e121eec3fdeca39.html /google4e121eec3fdeca39 200
"""

THIN_DELETE = [
    "site/guides/usb-nightstand-buying-guide.html",
    "site/guides/usb-nightstand-vs-traditional.html",
    "site/guides/full-storage-bed-buying-guide.html",
    "site/guides/queen-platform-bed-buying-guide.html",
    "site/guides/clearance-dresser-buying-guide.html",
    "site/guides/power-recliner-buying-guide.html",
    "site/guides/power-recliner-vs-manual.html",
    "site/guides/how-we-curate-clearance-furniture.html",
    "site/guides/hottest-toys-2026.html",
    "site/guides/boucle-furniture-care.html",
    "site/pokemon-30th-delta-reign.html",
    "site/white-elephant.html",
    "site/white-elephant-rules.html",
    "site/cozy-gifts-under-50.html",
    "site/matching-family-christmas-pajamas.html",
    "site/hanukkah.html",
]


def write_redirects():
    path = SITE / "_redirects"
    path.write_text(REDIRECTS, encoding="utf-8")
    print("wrote", path)


def delete_thin():
    for rel in THIN_DELETE:
        p = ROOT / rel
        if p.exists():
            p.unlink()
            print("deleted", rel)


if __name__ == "__main__":
    write_pages()
    write_redirects()
    delete_thin()
    update_nav_all()
