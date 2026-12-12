# Bindles Rust ports — website

[![CI](https://github.com/Bindles/rust-ports/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Bindles/rust-ports/actions/workflows/ci.yml)

The public site for three Rust crates: `active-job`, `toggles` and
`inbound-email`. Static HTML and CSS, no build step, no JavaScript.

Part of [#rustports](https://github.com/Bindles/bindles#rust-ports-rustports).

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
bun test
bun check-links.mjs
```

`bun test` reads every page and checks for a title, the stylesheet, a footer and
an active docs link. `check-links.mjs` fails on a missing page or asset. CI runs
both on every push.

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
