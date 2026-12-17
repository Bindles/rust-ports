# Top 20 Rails gems to port (wave 3)

Started on 2026-12-16. Checked against the crates.io API on 2026-12-16 (see [CRATES-IO-NAMES.md](CRATES-IO-NAMES.md)). Live site audit and polish on 2026-12-17.

## Rule

Port a gem only when its crate name is available on crates.io. If the name is taken, do not build a crate now: keep it in the decision list for the owner.

## Selected 20 (all names available)

All 20 crates are delivered in the [Bindles/rails-ports](https://github.com/Bindles/rails-ports) workspace under `crates/<crate>`, and each has a live standalone repository. Each crate has a `Cargo.toml`, `src/lib.rs` (with a runnable doctest), `tests/basic.rs` and `README.md`. Each is on the site: a full guide at `/docs/<crate>`, a how-and-why post at `/blog/<crate>-how-and-why`, a source archive under `/packages/`, plus the site map, docs index, blog index, the site landing page and the Bindles map README.

| # | Gem | Crate | Scope in the Rust core | Status |
|---|-----|-------|------------------------|--------|
| 1 | [omniauth](https://github.com/omniauth/omniauth) | `omniauth` | Strategy registry, AuthHash, state and nonce checks, callback handling over a Provider trait. | Live — [Bindles/omniauth](https://github.com/Bindles/omniauth) |
| 2 | [doorkeeper](https://github.com/doorkeeper-gem/doorkeeper) | `doorkeeper` | OAuth 2 provider: clients, scopes, authorization codes, access and refresh tokens, revocation. | Live — [Bindles/doorkeeper](https://github.com/Bindles/doorkeeper) |
| 3 | [jbuilder](https://github.com/rails/jbuilder) | `jbuilder` | JSON object builder with an in-memory JSON value and correct escaping. | Live — [Bindles/jbuilder-rs](https://github.com/Bindles/jbuilder-rs) |
| 4 | [httparty](https://github.com/jnunemaker/httparty) | `httparty` | HTTP client core: request building, headers, basic auth, redirects, JSON helpers over a Transport trait. | Live — [Bindles/httparty](https://github.com/Bindles/httparty) |
| 5 | [carrierwave](https://github.com/carrierwaveuploader/carrierwave) | `carrierwave` | Uploader: filename sanitizing, store dir, URL, versions and a Storage trait. | Live — [Bindles/carrierwave](https://github.com/Bindles/carrierwave) |
| 6 | [public_activity](https://github.com/public-activity/public_activity) | `public-activity` | Activity records and feed queries by owner, recipient and trackable. | Live — [Bindles/public-activity](https://github.com/Bindles/public-activity) |
| 7 | [enumerize](https://github.com/brainspec/enumerize) | `enumerize` | Named enum values, labels, validation, predicates and value filters. | Live — [Bindles/enumerize](https://github.com/Bindles/enumerize) |
| 8 | [view_component](https://github.com/ViewComponent/view_component) | `view-component` | Server-side components: templates, attributes, content, slots, escaping and collections. | Live — [Bindles/view-component](https://github.com/Bindles/view-component) |
| 9 | [rack-cors](https://github.com/cyu/rack-cors) | `rack-cors` | CORS policy: origins, paths, methods, headers, credentials, max age and preflight. | Live — [Bindles/rack-cors](https://github.com/Bindles/rack-cors) |
| 10 | [impressionist](https://github.com/charlotte-ruby/impressionist) | `impressionist` | Impression records, unique views, per-user counts and resets. | Live — [Bindles/impressionist](https://github.com/Bindles/impressionist) |
| 11 | [useragent](https://github.com/gshutler/useragent) | `useragent` | User-agent parsing: browser, version, OS, device and bot detection. | Live — [Bindles/useragent](https://github.com/Bindles/useragent) |
| 12 | [noticed](https://github.com/excid3/noticed) | `noticed` | Notification pipeline: recipients, params, channels, read state and grouping. | Live — [Bindles/noticed](https://github.com/Bindles/noticed) |
| 13 | [lograge](https://github.com/roidrage/lograge) | `lograge` | Single-line request logs, parameter filtering, custom fields and level mapping. | Live — [Bindles/lograge](https://github.com/Bindles/lograge) |
| 14 | [meta-tags](https://github.com/kpumuk/meta-tags) | `meta-tags` | Title, description, canonical, Open Graph and Twitter tags with escaping and removal. | Live — [Bindles/meta-tags](https://github.com/Bindles/meta-tags) |
| 15 | [strong_migrations](https://github.com/ankane/strong_migrations) | `strong-migrations` | Migration operation checker with safe/dangerous findings, reasons, alternatives and allowlist. | Live — [Bindles/strong-migrations](https://github.com/Bindles/strong-migrations) |
| 16 | [counter_culture](https://github.com/magnusvk/counter_culture) | `counter-cache` | Counter caches: configs, increment/decrement, conditional counts and rebuild. | Live — [Bindles/counter-cache](https://github.com/Bindles/counter-cache) |
| 17 | [dry-types](https://github.com/dry-rb/dry-types) | `dry-types` | Coercions and constraints for strings, integers, floats and booleans. | Live — [Bindles/dry-types](https://github.com/Bindles/dry-types) |
| 18 | [mobility](https://github.com/shioyama/mobility) | `mobility` | Translated attributes with per-locale storage and fallback chains. | Live — [Bindles/mobility](https://github.com/Bindles/mobility) |
| 19 | [dry-monads](https://github.com/dry-rb/dry-monads) | `dry-monads` | Result and Maybe types with map, and_then, or_else and collection helpers. | Live — [Bindles/dry-monads](https://github.com/Bindles/dry-monads) |
| 20 | [vcr](https://github.com/vcr/vcr) | `vcr` | HTTP record and replay: cassettes, request matchers, record modes and header filtering. | Live — [Bindles/vcr](https://github.com/Bindles/vcr) |

## Site audit and polish (2026-12-17)

- Checked all 20 live maps, guide pages, posts and external links: all 100 external URLs returned HTTP 200 (standalone repos, source archives, original gem repos, guide and blog pages).
- Fixed six map rows that showed `Live` in the Original package column (`acts-as-list`, `ancestry`, `double-entry`, `interactor-hooks`, `taggable`, `wisper-listeners`).
- Removed the duplicate `rails-gems` heading on the docs index and made map blog links relative (`/blog/...`).
- Linked each original gem from the map, guide header, guide Ports line and post, and added explicit original-gem links to the how-and-why posts.
- Added a prose test summary to the 10 guides that only had the cargo test command (`useragent`, `noticed`, `lograge`, `meta-tags`, `strong-migrations`, `counter-cache`, `dry-types`, `mobility`, `dry-monads`, `vcr`).
- Replaced the generic "Why it exists" paragraph on all 20 posts with package-specific copy.
- Patched the generator in `rails-ports` (`tools/port_catalog.py`, `tools/build_release.py`) so the next rebuild keeps these fixes.

## Next wave

The next 20 candidates for the JavaScript ecosystem are in [TOP20-JS.md](TOP20-JS.md).

## Available but left for a later wave

These names are free, but the gem is either already covered or too large for a focused core crate:

- `factory-bot` (covered by `fictory`), `nokogiri` (needs a full HTML5/XML parser), `rubocop`, `brakeman`, `bundler-audit`, `capybara` (developer tools), `sidekiq-cron`, `solid-queue`, `solid-cache`, `good-job`, `delayed-job` (job backends; `active-job` covers the job shape), `sanitize`, `loofah`, `kramdown`, `redcarpet`, `commonmarker` (text/markup), `administrate`, `activeadmin`, `rails-admin`, `stimulus-rails`, `importmap-rails`, `propshaft`, `sprockets` (asset/admin layers), `rack-mini-profiler`, `rack-timeout`, `validates-email`, `validates-url`, `validates-phone-number`, `paper-trail` (already done), `pundit` (already done), `pagy` (already done).

## Taken names — decision list for the owner

Do not build these until the owner decides. Full list with existing crate descriptions: [CRATES-IO-NAMES.md](CRATES-IO-NAMES.md).

Key taken gems from the top of the list: `devise`, `kaminari`, `shrine`, `geocoder`, `paranoia`, `merit`, `i18n`, `countries`, `sidekiq`, `rspec`, `faker`, `bullet`, `pry`, `puma`, `faraday`, `graphql`, `wicked`, `ahoy`, `split`, `inertia`, `votable`, `hashids`, `event-store`, `jsonapi`, `liquid`, `alba`, `rouge`, `phonelib`, `globalize`, `web-console`, `annotate`, `resque`, `connection-pool`, `bcrypt`, `argon2`, `oauth2`, `prawn`, `roo`, `haml`, `slim`, `mustache`, `tilt`, `jwt`, `rotp`, `money`, `mail`, `marcel`, `vcard`, `icalendar`, `fugit`, `interactor`, `double-entry`, `blueprinter`, `email-address`, `inflector`, `scientist`, `settings`, `state-machine`, `validation`.

Existing Bindles crates whose names are taken on crates.io and are therefore not published: `interactor-rs` (crate `interactor`), `wisper-rs` (crate `wisper`), `jwt-auth`, `lockbox`, `money`, `mail`, `marcel`, `vcard`, `icalendar`, `fugit`, `double-entry`, `blueprinter`, `email-address`, `inflector`, `scientist`, `settings`, `state-machine`, `validation`, `friendly-id`, `public-suffix`, `paper-trail`, `pundit`, `pagy`, `secure-headers`, `request-store`, `turbo-rails`, `html-pipeline` etc. — see the full list.

## Publishing

All 20 selected names are free. The crates are 0.1.0, have no runtime dependencies and include MSRV 1.85, MIT license, README and tests. None is published to crates.io yet. Publishing needs a crates.io API token or trusted publisher for the owner account (bindlez@gmail.com). No token or trusted publisher is configured in this workspace. To publish, configure the token, then run `cargo publish -p <crate>` from the `rails-ports` workspace for each of the 20 crates.
