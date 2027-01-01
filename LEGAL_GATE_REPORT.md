# Legal gate report — lastcallfurnishings.com

**Repo:** joshuaofisrael/lastcallfurnishings  
**Branch:** `legal-gate-2027-01` (draft PR only; do not merge/deploy)  
**Operator:** Joshua Israel Ventures LLC  
**Report date:** 2027-01-01  

## Overlapping open PRs (do not merge this gate over them blindly)

| PR | Title | Overlap with this gate |
| --- | --- | --- |
| [#3](https://github.com/joshuaofisrael/lastcallfurnishings/pull/3) (pending) | Rebrand to furniture dimension lookups | Touches `wall-shelf-mounting-load-guide`, `tv-stand-size-guide`, `pendant-light-…`, `disclaimer`, `image-policy` |
| [#2](https://github.com/joshuaofisrael/lastcallfurnishings/pull/2) | Improve furniture-guide quality… | Same guide/legal files among many |
| [#1](https://github.com/joshuaofisrael/lastcallfurnishings/pull/1) | Convert into furniture guide / deal-finder | Same guide/legal files among many |

Live Cloudflare Pages can be ahead of `main`; consent and mounting holds in this branch are **repo-side** until an approved deploy.

## Issue table

| domain | exact URL | observed issue | priority | current evidence | fix made | test results | unresolved / owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lastcallfurnishings.com | https://lastcallfurnishings.com/guides/wall-shelf-mounting-load-guide | P0 harm: guide published numeric wall-load ratings (e.g. 90 lb / 45 lb), drywall-anchor capacity advice, and a stud/load calculator that compared planned load to those ratings | P0 | Live + repo quotes: “up to **90 lb when mounted to studs**”; calculator `rating:90` / `rating:45`; FAQ “It can be” reassurance for kids’ rooms | Reversible hold via `LEGAL_HOLD_MOUNTING_LOAD` in `site/legal-holds.js`; prior HTML copied to `_legal_hold/mounting-load-guide/wall-shelf-mounting-load-guide.html.held.html`; public URL kept at 200 with manufacturer / studs / CPSC+STURDY / qualified-installer text; no numeric load tables; no reassurance | Local page serves held copy (200); link map of held page → live apex paths all 200; axe-core: 0 violations on held page | Qualified engineer review before clearing hold — **Joshua + qualified installer/engineer**; deploy approval — **Joshua** |
| lastcallfurnishings.com | https://lastcallfurnishings.com/guides/tv-stand-size-guide | TV/stand numeric weight comparison in calculator could green-light pairings; CTA repeated “130 lb weight limit”; mounting/tip-over is in P0 scope | P0 | Calculator: “TV weight is within the stand's stated limit.”; CTA “130 lb weight limit” | Weight inputs/comparison withheld; STURDY Act + CPSC Anchor It! + qualified installer for wall mounts; manufacturer ratings only; prior copy preserved as `.held.html` | Local 200; live URL currently still old content until deploy; axe not re-run on TV page (mounting + privacy covered) | Clear hold after review — **Joshua / qualified reviewer**; live port after approve — **Joshua** |
| lastcallfurnishings.com | https://lastcallfurnishings.com/guides/pendant-light-height-hardwired-fixture-guide | Ceiling / junction-box load DIY language (“supporting the fixture's weight on the box”, “mounted solidly enough for the new fixture's weight”) | P0 | Repo section 4 hardwired paragraph (pre-hold `.held.html`) | DIY box-capacity advice withheld; licensed electrician + manufacturer ratings; hold notice; prior copy preserved as `.held.html` | Local 200 | Electrical/structural clearance — **Joshua + licensed electrician** before restoring DIY detail |
| lastcallfurnishings.com | Product pages e.g. `/bf-modular-floating-wall-shelf`, `/hk-floating-wall-shelf-black-oak` | Manufacturer-stated “Holds up to 90 lb” remains on SKUs | monitor | Product bullets still list supplier ratings | Left as listing text; mounting guide no longer interprets capacities. Hold README notes product pages ≠ install approval | Spot grep confirms ratings only on product HTML, not held guide | Confirm supplier docs / whether SKU claims need soft hold — **Joshua** |
| lastcallfurnishings.com | Sitewide (live) | GA4 `G-HP5ZX5CRZ7` + Cloudflare beacon loaded with no consent banner; privacy claimed analytics behavior incompletely | P1 | Live first-load requests: `googletagmanager.com/gtag/js`, `google-analytics.com/g/collect`, `cloudflareinsights.com/beacon` before any click (Playwright US + EEA-like) | `site/consent.js`: Consent Mode defaults denied; no gtag/beacon fetch until Accept; equal Accept/Reject; footer Cookie settings withdraw; GPC via `navigator.globalPrivacyControl` + `Sec-GPC`→meta in `functions/_middleware.js`; `page_location` without query; privacy policy updated 2027-01-01; IDs preserved | **Local branch:** before / after Reject / after withdraw: **0** tracking requests; after Accept: gtag + beacon + collect. Accept≈Reject size (≈90×34 vs ≈88×34). **Live:** still ungated (expected pre-deploy). Sec-GPC header alone on static `python -m http.server` does not inject meta (no Functions); navigator GPC simulation rejects | Deploy Functions+assets together — **Joshua**. Google-certified CMP if personalized ads ever added — **Joshua**. EEA/UK/CH: no personalized ads now |
| lastcallfurnishings.com | https://lastcallfurnishings.com/privacy (and ad/sales claims) | Privacy said GA4 may set cookies but did not describe consent-gated loading; “no advertising networks” vs reality | P1 | Pre-change privacy “loads Google Analytics 4…”; live ungated GA; no `ads.txt` (404); no AdSense scripts found in repo | Privacy rewritten to match consent gate; disclaimer “no paid advertising / no affiliate links / earn from own sales” left (matches shop+Stripe, no AdSense) | Legal-pages check: privacy/terms/disclaimer/image-policy/editorial/contact/returns/shipping **200** local+live with operator contact signals | Counsel review of privacy/terms — **counsel / Joshua** |
| lastcallfurnishings.com | Pokémon / White Elephant / Advent pages | “We do not sell these” / “no ads or affiliate tags” scoped to those pages | monitor | e.g. pokemon page FAQ; white-elephant “no affiliate tags”; advent “we do not sell these calendars” | **no finding** against reality for those product categories; furniture sales elsewhere are disclosed on shop/terms | Manual text review | Re-check if affiliate params added later — **Joshua** |
| lastcallfurnishings.com | Product/guide images under `/img/` | Product photos lack written license proof in repo; AI guide images lacked clear in-context labels | P1 | `license-manifest.csv`: most product JPGs `proof found = none found`; `ai-*.webp` used on guides | Manifest added; AI illustrations labeled in boucle + nightstand guides; image-policy updated to point at manifest and AI labeling | Manifest row count 51 assets | Obtain supplier licenses or replace assets — **Joshua / counsel**. Do not treat image-policy as permission |
| lastcallfurnishings.com | Accessibility (home) | Automated contrast issue on home | monitor | axe-core wcag22aa: `color-contrast` 1 violation on `/` | No visual redesign in this gate (avoid unrelated UI churn) | axe: home 1 violation; mounting guide 0; privacy 0 | Fix contrast in a follow-up — **Joshua** |
| lastcallfurnishings.com | Legal inventory | Need crawl of legal/contact surfaces | P1 | Footer links terms/privacy/disclaimer/contact/editorial/image-policy | **no finding** that pages are missing: all return 200 locally (`.html`/dirs) and on live pretty URLs | Legal-pages check passed | Ongoing counsel review of terms caps / consumer rights — **counsel** |
| lastcallfurnishings.com | COPPA / child-directed | Not an “animal site”; classroom games not the product | monitor | Privacy: not directed at children under 13 | **no finding** of child-directed games/classroom materials on this domain in this pass | Spot review | Revisit if kids’ gift tooling expands — **Joshua** |

## Tests actually run

1. **Static build/serve:** `python3 -m http.server 8765 --directory site` (Pages static output dir). No wrangler publish.
2. **Consent (Playwright, Chromium):** fresh contexts; US `en-US`/`America/New_York` and EEA-like `de-DE`/`Europe/Berlin` (**geo-IP not simulated**). Local branch: before / Reject / withdraw / Accept + GPC navigator simulation. Live domain: before-only baseline (ungated). Artifacts: `/tmp/lcf-legal-tests/results.json`.
3. **axe-core:** home, mounting guide, privacy (local branch).
4. **Legal pages:** privacy, terms, disclaimer, image-policy, editorial, contact, returns, shipping — local + live.
5. **Link check:** held mounting guide internal links remapped to `https://lastcallfurnishings.com…` → all **200**; CPSC Anchor It! **200**. Pretty paths 404 on bare `http.server` (no Functions/`_redirects` engine) — not a production break. Some `.gov`/Congress URLs return 403 to automated clients.

## What remains unverified

- Written commercial rights for supplier product photographs (manifest: none found).
- Whether live-only regenerated pages (if any outside this snapshot) still embed old mounting copy after a future non-repo deploy script run.
- Full WCAG 2.2 AA conformance (automation only; one home contrast hit).
- Counsel sign-off on privacy/terms and STURDY Act consumer-facing wording.
- End-to-end GPC header injection until Pages Functions from this branch are deployed.

**Not claimed:** zero risk, legal compliance, or accessibility conformance.
