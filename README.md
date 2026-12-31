# lastcallfurnishings.com

Current live source of https://lastcallfurnishings.com (Cloudflare Pages project `last-call-furnishings`), snapshotted 21 Dec 2026.

Primary content is evergreen furniture **dimension and clearance lookups** (one page per size question), plus optional shop pages.

- `site/` holds the static site (plain HTML/CSS/JS).
- `site/_redirects` lists forced 301s from thin shopping/seasonal pages to dimension lookups.
- `functions/` holds Pages Functions: `_middleware.js` (www to apex 301) and `api/buy-click.js` (buy-click notice endpoint).
- `wrangler.toml` sets `pages_build_output_dir = "site"`.
- Deploy from the repo root:
  `npx wrangler pages deploy --project-name last-call-furnishings --branch main`
- Note: on the box, /workspace/dropship/scripts/deploy.sh regenerates parts of site/ with several Python scripts before deploying. Those scripts are not in this repo, so edit `site/` directly here. Do not merge or deploy from this PR without an explicit request.
