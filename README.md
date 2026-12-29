# lastcallfurnishings.com

Source for the evergreen furniture buying-guide and deal-finder at https://lastcallfurnishings.com, operated by Joshua Israel Ventures LLC.

- `site/` holds the static site (plain HTML/CSS/JS).
- `functions/_middleware.js` 301s www to the apex host.
- `wrangler.toml` sets `pages_build_output_dir = "site"`.
- Clearance notes live in `site/clearance-updates.json`. Refresh that file when retailer pages are rechecked. Do not invent SKU prices.

Last Call Furnishings does not sell furniture, add a markup, or take payment. Purchases happen on the retailer's own site.

Deploy from the repo root:

```
npx wrangler pages deploy --project-name last-call-furnishings --branch main
```
