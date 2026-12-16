# Top 20 Rails gems to port (wave 3)

Started on 2026-12-16. Checked against the crates.io API on 2026-12-16 (see [CRATES-IO-NAMES.md](CRATES-IO-NAMES.md)).

## Rule

Port a gem only when its crate name is available on crates.io. If the name is taken, do not build a crate now: keep it in the decision list for the owner.

## Selected 20 (all names available)

| # | Gem | Crate | Scope in the Rust core | Status |
|---|-----|-------|------------------------|--------|
| 1 | omniauth | `omniauth` | Strategy registry, AuthHash, state and nonce checks, callback handling over a Provider trait. | repo and CI pending |
| 2 | doorkeeper | `doorkeeper` | OAuth 2 provider: clients, scopes, authorization codes, access and refresh tokens, revocation. | repo and CI pending |
| 3 | jbuilder | `jbuilder` | JSON object builder with an in-memory JSON value and correct escaping. | repo and CI pending |
| 4 | httparty | `httparty` | HTTP client core: request building, headers, basic auth, redirects, JSON helpers over a Transport trait. | repo and CI pending |
| 5 | carrierwave | `carrierwave` | Uploader: filename sanitizing, store dir, URL, versions and a Storage trait. | repo and CI pending |
| 6 | public_activity | `public-activity` | Activity records and feed queries by owner, recipient and trackable. | repo and CI pending |
| 7 | enumerize | `enumerize` | Named enum values, labels, validation, predicates and value filters. | repo and CI pending |
| 8 | view_component | `view-component` | Server-side components: templates, attributes, content, slots, escaping and collections. | repo and CI pending |
| 9 | rack-cors | `rack-cors` | CORS policy: origins, paths, methods, headers, credentials, max age and preflight. | repo and CI pending |
| 10 | impressionist | `impressionist` | Impression records, unique views, per-user counts and resets. | repo and CI pending |
| 11 | useragent | `useragent` | User-agent parsing: browser, version, OS, device and bot detection. | repo and CI pending |
| 12 | noticed | `noticed` | Notification pipeline: recipients, params, channels, read state and grouping. | repo and CI pending |
| 13 | lograge | `lograge` | Single-line request logs, parameter filtering, custom fields and level mapping. | repo and CI pending |
| 14 | meta-tags | `meta-tags` | Title, description, canonical, Open Graph and Twitter tags with escaping and removal. | repo and CI pending |
| 15 | strong_migrations | `strong-migrations` | Migration operation checker with safe/dangerous findings, reasons, alternatives and allowlist. | repo and CI pending |
| 16 | counter_culture | `counter-cache` | Counter caches: configs, increment/decrement, conditional counts and rebuild. | repo and CI pending |
| 17 | dry-types | `dry-types` | Coercions and constraints for strings, integers, floats and booleans. | repo and CI pending |
| 18 | mobility | `mobility` | Translated attributes with per-locale storage and fallback chains. | repo and CI pending |
| 19 | dry-monads | `dry-monads` | Result and Maybe types with map, and_then, or_else and collection helpers. | repo and CI pending |
| 20 | vcr | `vcr` | HTTP record and replay: cassettes, request matchers, record modes and header filtering. | repo and CI pending |

## Available but left for a later wave

These names are free, but the gem is either already covered or too large for a focused core crate:

- `factory-bot` (covered by `fictory`), `nokogiri` (needs a full HTML5/XML parser), `rubocop`, `brakeman`, `bundler-audit`, `capybara` (developer tools), `sidekiq-cron`, `solid-queue`, `solid-cache`, `good-job`, `delayed-job` (job backends; `active-job` covers the job shape), `sanitize`, `loofah`, `kramdown`, `redcarpet`, `commonmarker` (text/markup), `administrate`, `activeadmin`, `rails-admin`, `stimulus-rails`, `importmap-rails`, `propshaft`, `sprockets` (asset/admin layers), `rack-mini-profiler`, `rack-timeout`, `validates-email`, `validates-url`, `validates-phone-number`, `paper-trail` (already done), `pundit` (already done), `pagy` (already done).

## Taken names — decision list for the owner

Do not build these until the owner decides. Full list with existing crate descriptions: [CRATES-IO-NAMES.md](CRATES-IO-NAMES.md).

Key taken gems from the top of the list: `devise`, `kaminari`, `shrine`, `geocoder`, `paranoia`, `merit`, `i18n`, `countries`, `sidekiq`, `rspec`, `faker`, `bullet`, `pry`, `puma`, `faraday`, `graphql`, `wicked`, `ahoy`, `split`, `inertia`, `votable`, `hashids`, `event-store`, `jsonapi`, `liquid`, `alba`, `rouge`, `phonelib`, `globalize`, `web-console`, `annotate`, `resque`, `connection-pool`, `bcrypt`, `argon2`, `oauth2`, `prawn`, `roo`, `haml`, `slim`, `mustache`, `tilt`, `jwt`, `rotp`, `money`, `mail`, `marcel`, `vcard`, `icalendar`, `fugit`, `interactor`, `double-entry`, `blueprinter`, `email-address`, `inflector`, `scientist`, `settings`, `state-machine`, `validation`.

Existing Bindles crates whose names are taken on crates.io and are therefore not published: `interactor-rs` (crate `interactor`), `wisper-rs` (crate `wisper`), `jwt-auth`, `lockbox`, `money`, `mail`, `marcel`, `vcard`, `icalendar`, `fugit`, `double-entry`, `blueprinter`, `email-address`, `inflector`, `scientist`, `settings`, `state-machine`, `validation`, `friendly-id`, `public-suffix`, `paper-trail`, `pundit`, `pagy`, `secure-headers`, `request-store`, `turbo-rails`, `html-pipeline` etc. — see the full list.

## Publishing

All 20 selected names are free, but no crate is published to crates.io yet. Publishing needs the crates.io API token for the owner account (bindlez@gmail.com). No token or trusted publisher is configured in this workspace.
