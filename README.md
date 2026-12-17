# Bindles Rust ports — website

[![CI](https://github.com/Bindles/rust-ports/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Bindles/rust-ports/actions/workflows/ci.yml)

The public site for 111 Rust ports: 67 Rails gems, 39 Python packages, 5
earlier crates (`active-job`, `toggles`, `inbound-email`, `fictory`, `iron`) and one
Go authentication port (`ironauth`). Static HTML and CSS only. No build step,
no JavaScript, no tracking, no external assets, no client-side routing.

Part of [#rustports](https://github.com/Bindles/bindles#rust-ports-rustports).

The original GEM workload plan and its mapping to the current boards live in
[WORKLOAD.md](WORKLOAD.md). The single detailed list of every port is the unified catalog: <https://bindles-rust-ports-7k5h3q.freebuff.site/catalog>
(also linked from the map, docs index and blog index).

The next wave plan for the JavaScript ecosystem (20 candidate packages with free crate names) is in [TOP20-JS.md](TOP20-JS.md).

## Live site

<https://bindles-rust-ports-7k5h3q.freebuff.site>

The earlier copies, <https://rust-ports-bnb0zs.freebuff.site> and
<https://bindles-rust-ports-qr8ppo.freebuff.site>, remain online with the
older pages. The current site includes all earlier pages plus the new map,
111 guides, 112 how-and-why posts and 106 source archives.
All 67 Rails ports and 39 Python ports have live
standalone repositories. Every crate has a README, guide, how-and-why post and
source archive, and links go to the standalone GitHub repositories.

## Pages

| Path | Page |
|---|---|
| `/` | Landing page: the full set, count cards, all 106 new crates, earlier ports, choices, install. |
| `/map` | Port map: 111 crates and ironauth with status and links to source, guide and post. |
| `/catalog` | Unified catalog: all 112 ports on one list with detailed records, manifest metadata, tests and docs. |
| `/docs/` | Guide index: 111 guides, grouped by Rails, Python and earlier ports. |
| `/docs/<crate>` | Full guide generated from the crate README: install to tests. 106 new pages. |
| `/docs/active-job`, `/docs/toggles`, `/docs/inbound-email`, `/docs/fictory`, `/docs/iron` | Earlier guides, including the framework guide for iron. |
| `/blog/` | Post index: 112 posts. |
| `/blog/<crate>-how-and-why` | How-and-why post for each new crate. 106 new pages. |
| `/blog/rust-ports-launch` and the other five earlier posts | Earlier writing, kept as written. |
| `/active-job`, `/toggles`, `/inbound-email`, `/fictory` | Earlier product pages. |
| `/packages/<repo>.tar.gz.base64.txt` | Base64 source archive for each of the 106 new crate ports (standalone repositories and workspace crates in `rails-ports`; used by GitHub sync workflows). |
| `/packages/site-repo.tar.gz.base64.txt` | Archive used to sync this repository after publication. |
| `/packages/bindles-repo.tar.gz.base64.txt` | Archive used to sync the map README, release checklist and scorecard. |

232 HTML pages. Every page links to the docs index, the map and the footer.
Every guide has an “On this page” table of contents. Every page is static and
self-contained.

## Run it

There is no dev server and no build. Open a file, or serve the folder:

```sh
cd public
python -m http.server 8000
```

Then open <http://127.0.0.1:8000>. Absolute paths (`/style.css`) need a server;
a direct `file://` open will miss the stylesheet.

## Checks

```sh
bun test
bun check-links.mjs
```

`bun test` walks every HTML page and checks each one for:

- a `<title>`;
- the shared `/style.css`;
- a `site-footer`;
- a `/docs/` link and a `/map` link;
- no `<script>` tag and no external stylesheet or image;
- guides include an “On this page” table of contents (111 guides);
- the map and docs index link every guide, and the blog index links every post;
- the site has all 232 expected pages.

`check-links.mjs` walks `public/`, reads every `href` and `src`, and fails on a
missing internal page, anchor target or asset. External links are not fetched.
CI runs both on every push to `main` and on every pull request.

## Deploy

The site is hosted on Freebuff Sites. Site name `bindles-rust-ports`, site ID
`d7a8e6a1-4b5c-4d2e-9f10-2a3b4c5d6e7f`. `deploy.json` names the entrypoint and the asset directory:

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

## Structure

```text
public/
  index.html              landing
  map.html                full map
  active-job.html         earlier product pages
  toggles.html
  inbound-email.html
  fictory.html
  style.css               one stylesheet, all pages
  favicon.svg
  packages/               base64 source archives (.tar.gz.base64.txt)
  blog/
    index.html
    *.html                one file per post
  docs/
    index.html
    *.html                one file per guide
tests/site.test.mjs
check-links.mjs
deploy.json
worker.js
.github/workflows/ci.yml
```

## Editing rules

- **One change, one page.** Do not reformat another page in the same commit.
- **Match the head.** Copy the `<head>` from a sibling page, then change the
  title and description.
- **Escape code.** `<` is `&lt;`, `>` is `&gt;`, `&` is `&amp;`.
- **No external requests.** No CDN font, no analytics, no image host. A page
  must work offline after the first load.
- **No JavaScript.** If an interaction needs JS, it does not belong here yet.
- **Keep the footer.** It carries the license and the docs link.
- **Update the lists.** A new page needs a link from `/map`, the section index
  (`/blog/` or `/docs/`) and the page tests.

## Limits

- Hand-written HTML. A shared header change touches every page.
- No RSS feed and no sitemap.
- No search, comments or translated pages.
- The site describes the crates; it does not serve their APIs.
- Nothing is published on crates.io yet; the text archives under `/packages/`
  are base64-encoded tarballs of the exact standalone repository trees.

## License

MIT. See [LICENSE](LICENSE). The content is © 2026 Bindles.
