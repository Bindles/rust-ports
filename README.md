# Bindles Rust ports — website

[![CI](https://github.com/Bindles/rust-ports/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Bindles/rust-ports/actions/workflows/ci.yml)

The public site for four Rust crates: `active-job`, `toggles`,
`inbound-email` and `fictory`, plus one port that is not a crate: the Go
`ironauth` module. Static HTML and CSS. No build step, no JavaScript, no
tracking, no external assets.

Part of [#rustports](https://github.com/Bindles/bindles#rust-ports-rustports).

- [Live site](#live-site)
- [Pages](#pages)
- [Run it](#run-it)
- [Checks](#checks)
- [Deploy](#deploy)
- [Structure](#structure)
- [Editing rules](#editing-rules)
- [Adding a page](#adding-a-page)
- [Style](#style)
- [Limits](#limits)

## Live site

<https://rust-ports-bnb0zs.freebuff.site>

The earlier copy, <https://bindles-rust-ports-qr8ppo.freebuff.site>, is served
from another account and still shows the older pages. Both are listed for now
and the addresses are fixed later.

| Path | Page |
|---|---|
| `/` | Landing page: the four crates, the Go auth port, the shared choices, links. |
| `/active-job` | Product page: the five verbs, retry table, limits. |
| `/toggles` | Product page: gates, stores, guard, admin. |
| `/inbound-email` | Product page: flow, providers, status codes. |
| `/fictory` | Product page: factories, fixtures, fake values, adapters. |
| `/docs/` | Guide index, four cards. |
| `/docs/active-job` | Full guide: install to limits. |
| `/docs/toggles` | Full guide: install to limits. |
| `/docs/inbound-email` | Full guide: install to limits. |
| `/docs/fictory` | Full guide: install to limits. |
| `/blog/` | Post index. |
| `/blog/rust-ports-launch` | The first finished set, and its limits. |
| `/blog/why-rust-ports` | Why port Rails gems at all. |
| `/blog/sidekiq-wire-format` | The queue as Redis keys and JSON. |
| `/blog/flags-without-a-service` | The toggles design. |
| `/blog/webhook-to-inbox` | The inbound mail path. |

16 pages. Every page links to the docs index and the footer.

## Run it

There is no dev server and no build. Open a file, or serve the folder:

```sh
cd public
python -m http.server 8000
```

Then open <http://127.0.0.1:8000>. Absolute paths (`/style.css`) need a server;
a direct `file://` open will miss the stylesheet.

Any static server works. The only requirement is that `/style.css` resolves
from the site root.

## Checks

```sh
bun test
bun check-links.mjs
```

`bun test` loads all 16 pages and checks each one for:

- a `<title>`;
- the shared `/style.css`;
- a `site-footer`;
- a `/docs/` link;
- for the three guides, an “On this page” table of contents.

`check-links.mjs` walks `public/`, reads every `href` and `src`, and fails on a
missing internal page, anchor target or asset. External links are not fetched.

CI runs both on every push to `main` and on every pull request. It uses Bun and
`oven-sh/setup-bun`.

## Deploy

The site is hosted on Freebuff Sites. `deploy.json` names the entrypoint and the
asset directory:

```json
{
  "entrypoint": "worker.js",
  "compatibilityDate": "2026-12-11",
  "modules": [{ "name": "worker.js", "type": "esm", "path": "./worker.js" }],
  "assetsDirectory": "./public"
}
```

`worker.js` falls back to `index.html` for a page that is not in `public/`.

After a change:

1. Run `bun test` and `bun check-links.mjs`.
2. Commit and push `main`.
3. Deploy the same commit to production.
4. Open the changed page on the live URL and check it at 1280 px and 390 px.

The production URL stays the same across deploys. There is no staging URL.

## Structure

```text
site/
  public/
    index.html          landing
    active-job.html     product page
    toggles.html
    inbound-email.html
    fictory.html
    style.css           one stylesheet, all pages
    favicon.svg
    worker.js?          (not here; deploy entrypoint is at the root)
    blog/
      index.html
      *.html            one file per post
    docs/
      index.html
      *.html            one file per guide
  tests/site.test.mjs
  check-links.mjs
  deploy.json
  worker.js
  .github/workflows/ci.yml
```

Every page is a complete document. No includes, no templating, no client-side
routing. That keeps the deploy a copy and the diff readable.

## Editing rules

- **One change, one page.** Do not reformat another page in the same commit.
- **Match the head.** Copy the `<head>` from a sibling page, then change the
  title and description.
- **Escape code.** `<` is `&lt;`, `>` is `&gt;`, `&` is `&amp;`.
- **No external requests.** No CDN font, no analytics, no image host. A page
  must work offline after the first load.
- **No JavaScript.** If an interaction needs JS, it does not belong here yet.
- **Keep the footer.** It carries the license and the docs link.
- **Update the three lists.** A new page needs a link from the landing page, the
  section index (`/blog/` or `/docs/`) and the test page list.

## Adding a page

1. Copy the closest page. For a guide, copy `docs/toggles.html`; for a post,
   copy `blog/webhook-to-inbox.html`.
2. Change the `<title>`, the `<meta name="description">` and the `<h1>`.
3. Add the page to `tests/site.test.mjs` under `pages`.
4. Add it to the section index and, for a post, the landing page list.
5. Run `bun test` and `bun check-links.mjs`.
6. Commit, push, deploy.

The `docs` guides share this order: install, quick start, the main types, store
or provider choices, framework glue, limits. Keep it. A reader learns one
rhythm and can move between guides.

## Style

- One stylesheet, `public/style.css`. It defines the colours, the type scale,
  the cards, the tables and the dark theme.
- Dark by default, with `prefers-reduced-motion` respected. No animation is
  needed to read a page.
- Classes in use: `wrap`, `row`, `hero`, `lede`, `band`, `cards`, `card`,
  `kicker`, `badge`, `meta`, `post`, `post-list`, `sub`, `table-wrap`,
  `callout`, `btn`, `btn ghost`, `small`, `skip`, `site-header`, `site-footer`.
- Code blocks use `<pre><code>` and the `c-kw`, `c-com` spans for colour.
  Titles use a nested `<em>` for the emphasised second line.
- Target width is 72 characters for prose. Tables scroll inside
  `.table-wrap`; the page itself must not scroll sideways at 390 px.

## Limits

- Hand-written HTML. A shared header change touches every page.
- No RSS feed and no sitemap.
- No search.
- No comments.
- No translated pages.
- The site describes the crates; it does not serve their APIs.

## License

MIT. See [LICENSE](LICENSE). The content is © 2026 Bindles.
