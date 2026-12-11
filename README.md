# Bindles Rust ports — website

The public site for three Rust crates: `active-job`, `toggles` and
`inbound-email`. Static HTML and CSS, no build step, no JavaScript.

Live: <https://bindles-rust-ports-qr8ppo.freebuff.site>

## Files

```
public/
  index.html                  landing page
  active-job.html             job queue product page
  toggles.html                feature flag product page
  inbound-email.html          inbound email product page
  docs/                       guide index, toggles and inbound-email guides
  blog/                       index and four posts
  style.css                   shared styles
  favicon.svg
worker.js                     serves public/ from Workers assets
deploy.json                   deploy manifest
check-links.mjs               internal link check
```

## Checks

```sh
bun check-links.mjs
```

Serves nothing and needs no install. It fails on a missing page or asset.

## Deploy

Deploy `deploy.json` to the Sites project `Bindles Rust Ports`. The production
URL is above. Missing paths return 404; there is no SPA fallback.

## Editing

- Every page is standalone HTML. Shared head, header and footer are copied on
  purpose, so a page works from `file://` as well as the site.
- The docs guides explain the same API as each README. When they disagree, the
  README and the code win.
- The two blog posts named `flags-without-a-service` and `webhook-to-inbox`
  keep their URLs, because the crate READMEs link to them. The titles say
  "how it works, and why".
- Links to crate docs go to the local guides; source links go to GitHub.
- No analytics, no fonts to fetch, no scripts. The page is complete without
  JavaScript.

MIT.
