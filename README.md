# lastcallfurnishings.com

Source for https://lastcallfurnishings.com (Cloudflare Pages project `last-call-furnishings`).

Last Call Furnishings is an evergreen furniture-buying guide and deal-finder operated by Joshua Israel Ventures LLC. The site does not sell furniture, add a markup, or process payments. Clearance and outlet links go to retailers' own sites.

- `site/` holds the static site.
- `site/clearance-updates.json` is the refreshable clearance-updates feed.
- `functions/_middleware.js` redirects www to the apex host.
- `wrangler.toml` sets `pages_build_output_dir = "site"`.
