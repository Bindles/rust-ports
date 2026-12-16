# Rails gems to Rust — workload board

Task board for porting Rails ecosystem gems into the Bindles Rust ecosystem:
standalone core crates plus adapters for Axum, Iron and the planned
`larevl-rs` layer.

This board follows the `parallel-delivery` skill in `Bindles/skills`: contracts
first, small cards with one owner, file-disjoint parallel waves of at most six
cards, an integrator check after each wave, and proof by observed behaviour
(build, tests, CI).

- **Scope:** 42 cards in Waves 2-8, about **281 hours** of work, plus the
  audit and contract waves.
- **Delivered today (2026-12-16):** six crates in Wave 2 (about 25 hours), plus
  their site pages, map entries, archives and docs (GEM-41, 8 hours).
- **Open:** 35 cards in Waves 3-8, about **248 hours**.

Status values: `done` means the code is merged and CI is observed green;
`planned` means not started; `blocked` means it waits on an owner decision or
an outside repository.

## Ground rules (parallel-delivery adaptation)

1. **Contracts first.** Each card starts with a short contract: types,
   operations, error cases and the test list. No code before the contract.
2. **One card, one owner.** A card owns exact paths. No two cards in a wave
   touch the same file. Shared files (workspace manifests, lockfiles, CI
   workflows, `public/**` site pages) are serial: one card per wave owns them.
3. **Flat waves of at most six cards.** Cards in a wave are file-disjoint, so
   branches can land in any order.
4. **Definition of done for a crate card:**
   - public repository `Bindles/<name>` with MIT license;
   - zero third-party runtime dependencies unless the card says otherwise;
   - `src/lib.rs` with doc comments and a doc example;
   - integration tests under `tests/` covering every contract case;
   - `README.md` with scope, example and limits;
   - GitHub Actions CI green (`fmt`, `clippy -D warnings`, `test`);
   - topics `rustports`, `rails`, `rust` and one domain topic.
5. **Integrator check after every wave.** One integrator reads each card,
   checks CI conclusions, updates this board, and only then starts the next
   wave. A red CI run gets a fix card that runs alone.
6. **Adapters are separate cards.** Core crate cards never touch Axum, Iron or
   `larevl-rs` adapter code.
7. **No silent weakening.** `fmt`, `clippy -D warnings` and tests stay strict.
   CI prints failure details as check annotations for fast diagnosis.

## Wave plan

| Wave | Theme | Cards | Hours | Status |
|---|---|---|---:|---|
| W0 | Existing coverage audit | - | 2 | done |
| W1 | Contracts for Wave 2 | 6 | 3 | done |
| W2 | Core domain crates | GEM-01..06 | 25 | done |
| W3 | Domain core, part 2 | GEM-07..12 | 37 | planned |
| W4 | Request and presentation | GEM-13..18 | 29 | planned |
| W5 | Web features | GEM-19..24 | 35 | planned |
| W6 | Time and scheduling | GEM-25..30 | 50 | planned |
| W7 | Documents and data formats | GEM-31..36 | 59 | planned |
| W8 | Adapters, fixes, release | GEM-37..42 | 46 | 1 done, 5 open |
| **Total** | | **42 cards** | **281** | **7 done, 35 open** |

## Verification channel and audit

The local development machine was unreachable during Wave 2, so checks ran
only on GitHub Actions (stable Rust: `cargo fmt --check`,
`cargo clippy --all-targets --all-features -- -D warnings`,
`cargo test --all-features`). Results below were read from check runs.

Existing work checked in W0:

| Item | State |
|---|---|
| `Bindles/active-job` | CI green at last check. |
| `Bindles/toggles`, `Bindles/inbound-email`, `Bindles/fictory` | Existing crates, no change needed in this workload. |
| `Bindles/rack-attack` (private) | Core present; CI red at last check (run 49455826410, exit 101). Card GEM-37. |
| `Bindles/iron` batteries | `iron-pagination`, `iron-policy`, `iron-audit`, `iron-money`, `iron-state`, `iron-soft-delete`, `iron-slug` exist. Adapter work is GEM-39. |
| `Bindles/larevl-rs` | Not found: HTTP 404 on 2026-12-16. Treated as a pending adapter target. Card GEM-40 is blocked. |

## Wave 2 — delivered crates
All six repos: public under `Bindles`, MIT `LICENSE`, `.gitignore`,
`Cargo.toml`, `README.md`, `src/lib.rs`, `tests/`, topics, and CI workflow
(`fmt / clippy / test`). Zero third-party runtime dependencies.

| Card | Gem | Repo | Hours | Contract in one line | CI (run) |
|---|---|---|---:|---|---|
| GEM-01 | `interactor` | [Bindles/interactor](https://github.com/Bindles/interactor) | 3 | `Context`, `Failure`, `Interactor` with around/before/call/after hooks; `Organizer` rolls back completed steps in reverse; failing step is not rolled back. | green (49736044046) |
| GEM-02 | `wisper` | [Bindles/wisper](https://github.com/Bindles/wisper) | 4 | `Event`, `Registry`, `Publisher`; `on`/`subscribe`/`unsubscribe`; local then global delivery; `with_listeners` temporary listeners. | green (49735470936) |
| GEM-03 | `double_entry` | [Bindles/double-entry](https://github.com/Bindles/double-entry) | 6 | `Config` of account types and allowed transfers; `Ledger::transfer` writes two lines and running balances; guards for amount, same account, unknown account, currency, positive-only, overflow; errors leave the ledger unchanged. | green (49735830607) |
| GEM-04 | `acts_as_list` | [Bindles/acts-as-list](https://github.com/Bindles/acts-as-list) | 3 | `List` with dense 1-based positions; push/insert/remove, move higher/lower/top/bottom, higher/lower/above/below; `ScopedLists` per scope. | green (49735508309) |
| GEM-05 | `ancestry` | [Bindles/ancestry](https://github.com/Bindles/ancestry) | 5 | `Tree` navigation (parent, root, ancestors, path, children, descendants, subtree, siblings, depth, is_leaf, is_ancestor_of); reparent cycle check; `OrphanStrategy` Destroy/Rootify/Restrict; `materialized_path2` encode/decode. | green (49735508250) |
| GEM-06 | `acts-as-taggable-on` | [Bindles/taggable](https://github.com/Bindles/taggable) | 4 | `TagOptions` delimiters/case; `TagList` parse/add/remove/contains; `Taggings` set/add/remove/tags/counts/most_used/least_used and `tagged_with` Any/All/exclude. | green (49735983315) |

### Fixes found during Wave 2 integration

- rustfmt wrapping rules: long `assert_eq!` argument lists wrap at 60 columns;
  long single-line struct patterns split at 18 body columns.
- wisper: `Default` impls for `Registry` and `Publisher` need the same
  `E: 'static` bound as their `new` methods; test blocks must return the
  closure, not `()`.
- interactor: `run_step` takes `I: Interactor + ?Sized` so `Organizer` can call
  it through `&dyn Interactor`; the `around` callback has a `Next` type alias
  to satisfy `clippy::type_complexity`.
- ancestry: `is_ancestor_of` uses `contains` (clippy).
- taggable: `tokenize` names its lifetime; two long assertions wrap.
- double-entry: `Display` arms wrap; bool assert uses `assert!`; several long
  assertions wrap; one struct pattern splits and one chain joins.
- CI now prints each failing step as one multi-line check annotation (instance
  of the rule in section 7); before this, log tails were not readable from the
  API output.

## Wave 3 — domain core, part 2 (37 h, planned)
### GEM-07 — `rails_event_store` → `event-store` (8 h) — planned
- **Repo:** `Bindles/event-store` (new, MIT).
- **Owns:** `event-store/**`.
- **Reads:** `rails_event_store` README and API docs; card contract.
- **Deliverable:** `EventData` (id, event type, data map, metadata map); `Stream` (global, type, per-id); `Store` trait (append, read, read_all, link_to_stream); `InMemoryStore`; optimistic concurrency error on expected version; subscriber registry by event type and stream; linking without duplicate events.
- **Acceptance:** tests for per-stream append/read, global order, version conflict leaves store unchanged, link stream does not duplicate, subscriber filter; doc example; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-08 — `blueprinter` → `blueprinter` (8 h) — planned
- **Repo:** `Bindles/blueprinter` (new, MIT).
- **Owns:** `blueprinter/**`.
- **Reads:** `blueprinter` README and view/field options.
- **Deliverable:** `Blueprint` trait (identifier, fields, views), named views (default plus extras), field options (rename, exclude, include), nested blueprints, collection rendering; small built-in JSON value type with optional serde feature.
- **Acceptance:** tests for views, rename/include/exclude, nested and array blueprints, identifier; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-09 — `counter_culture` → `counter-cache` (5 h) — planned
- **Repo:** `Bindles/counter-cache` (new, MIT).
- **Owns:** `counter-cache/**`.
- **Reads:** `counter_culture` README (columns, conditions, delta updates).
- **Deliverable:** counter configs (target, column, foreign key, condition), increment and decrement on add/remove, delta updates, rebuild from records, unknown-target errors.
- **Acceptance:** tests for increment/decrement, conditional counters, rebuild idempotence, error cases; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-10 — `strong_migrations` → `strong-migrations` (6 h) — planned
- **Repo:** `Bindles/strong-migrations` (new, MIT).
- **Owns:** `strong-migrations/**`.
- **Reads:** `strong_migrations` README and list of dangerous operations.
- **Deliverable:** operation model (add/remove/rename/change column, add/remove index, add reference, execute); checker with `Safe`/`Dangerous` levels, reasons and safer alternatives (concurrent index, separate default, etc.); allowlist and `safety_assured` config.
- **Acceptance:** tests classify each operation, allowlist passes, error text includes hint; no database driver; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-11 — `acts_as_votable` → `votable` (4 h) — planned
- **Repo:** `Bindles/votable` (new, MIT).
- **Owns:** `votable/**`.
- **Reads:** `acts_as_votable` README (voter, votable, cache, scopes).
- **Deliverable:** in-memory vote store: upvote, downvote, unvote, score, upvotes, downvotes, per-voter cache, scopes upvoted_by/downvoted_by/voted_by, duplicate and change-vote rules.
- **Acceptance:** tests for all operations, duplicate rule, vote change updates counts, ordering; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-12 — `hashid-rails` → `hashids` (6 h) — planned
- **Repo:** `Bindles/hashids` (new, MIT).
- **Owns:** `hashids/**`.
- **Reads:** `hashid-rails` README and Hashids algorithm notes.
- **Deliverable:** config (salt, min length, alphabet), `encode`/`decode` for integer lists, hex encode/decode, find/find_by over a keyed collection, list encode, collision error.
- **Acceptance:** tests for round trip, salt sensitivity, min length, invalid decode returns `None`, find overloads; CI green.
- **Do-not-touch:** adapter crates, other repos.

## Wave 4 — request and presentation (29 h, planned)

### GEM-13 — `request_store` → `request-store` (6 h) — planned
- **Repo:** `Bindles/request-store` (new, MIT).
- **Owns:** `request-store/**`.
- **Reads:** `request_store` README.
- **Deliverable:** scoped store (set, get, delete, exist, clear), nested scopes with restore, panic-safe `Drop` cleanup, thread isolation, framework-neutral middleware hook trait.
- **Acceptance:** tests for nested scopes, thread isolation, panic cleanup (`catch_unwind`), missing key; CI green.
- **Do-not-touch:** adapter crates, other repos.
### GEM-14 — `lograge` → `lograge` (4 h) — planned
- **Repo:** `Bindles/lograge` (new, MIT).
- **Owns:** `lograge/**`.
- **Reads:** `lograge` README (options, custom options, formatters).
- **Deliverable:** request log record (method, path, status, duration, remote ip, request id), config with base fields, custom fields, param filtering keys, custom formatter trait, key=value output, level mapping.
- **Acceptance:** tests for default line, filtered params, custom formatter, level mapping, escaping; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-15 — `split` → `split` (5 h) — planned
- **Repo:** `Bindles/split` (new, MIT).
- **Owns:** `split/**`.
- **Reads:** `split` README (experiments, alternatives, goals, metrics).
- **Deliverable:** experiment registry, weighted alternatives, deterministic assignment by participant key, start/participant tracking, convert/complete, metrics summary, cleanup, validation errors.
- **Acceptance:** tests for weights, deterministic assignment, double start rejected, conversion counted once, metrics totals; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-16 — `inertia_rails` → `inertia` (8 h) — planned
- **Repo:** `Bindles/inertia` (new, MIT).
- **Owns:** `inertia/**`.
- **Reads:** `inertia_rails` README and Inertia protocol page.
- **Deliverable:** page object (component, props, url, version), response builder, shared props, partial reloads (only/include/except), asset version mismatch (409 data), redirect response, prop resolution hooks, XHR header helpers.
- **Acceptance:** tests for full page, partial reload filters, version conflict, shared prop merge order, nested props; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-17 — `email_address` → `email-address` (3 h) — planned
- **Repo:** `Bindles/email-address` (new, MIT).
- **Owns:** `email-address/**`.
- **Reads:** `email_address` README (validation, normalization, providers).
- **Deliverable:** parse address into local and domain, validation, canonical normalization, provider rules (Gmail dots/plus, Yahoo), redact, host, display text.
- **Acceptance:** tests for valid/invalid addresses, normalization rules, redaction; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-18 — `meta-tags` → `meta-tags` (3 h) — planned
- **Repo:** `Bindles/meta-tags` (new, MIT).
- **Owns:** `meta-tags/**`.
- **Reads:** `meta-tags` README (title, description, Open Graph, Twitter, canonical).
- **Deliverable:** meta builder: title with site suffix, description, canonical URL, keywords, robots, Open Graph fields, Twitter card fields, set/remove, HTML rendering with escaping.
- **Acceptance:** tests for each tag group, defaults, escaping, removal; CI green.
- **Do-not-touch:** adapter crates, other repos.
## Wave 5 — web features (35 h, planned)

### GEM-19 — `turbo-rails` → `turbo` (6 h) — planned
- **Repo:** `Bindles/turbo` (new, MIT).
- **Owns:** `turbo/**`.
- **Reads:** `turbo-rails` helpers and Turbo stream/frame reference.
- **Deliverable:** `turbo_frame_tag` and stream element builders (append, prepend, replace, update, remove, before, after), `<template>` wrapping, frame request detection header, redirect/visit helpers, HTML escaping.
- **Acceptance:** tests for frame tag, each stream action, content type constant, frame header parse; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-20 — `http_accept_language` → `http-accept-language` (3 h) — planned
- **Repo:** `Bindles/http-accept-language` (new, MIT).
- **Owns:** `http-accept-language/**`.
- **Reads:** `http_accept_language` README.
- **Deliverable:** parse `Accept-Language` with q-values, quality ordering, compatible languages against available list, user preferred locales from preferences header, fallback locale, malformed input handling.
- **Acceptance:** tests for ordering, wildcard, region fallback, q=0, case folding; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-21 — `ahoy` → `ahoy` (8 h) — planned
- **Repo:** `Bindles/ahoy` (new, MIT).
- **Owns:** `ahoy/**`.
- **Reads:** `ahoy` README (visits, events, UTM, properties, bot detection).
- **Deliverable:** visitor, visit and event records; store trait with in-memory store; track visit and event; token generation; UTM and referrer parsing; landing page attribution; property merge; simple bot user-agent hook; per-day visit/event aggregates.
- **Acceptance:** tests for new visit, returning visitor, UTM capture, event properties, first-touch landing page, aggregates; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-22 — `noticed` → `noticed` (8 h) — planned
- **Repo:** `Bindles/noticed` (new, MIT).
- **Owns:** `noticed/**`.
- **Reads:** `noticed` README (notifier, delivery methods, params, read state, grouping).
- **Deliverable:** notifier trait, delivery method trait with in-app and email adapter traits, params, delivery pipeline with before/after hooks, read/unread store, mark read, grouping key, enqueue/delay hook, in-memory store.
- **Acceptance:** tests for delivery to multiple methods, read state, grouping, failed delivery isolation, params; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-23 — `wicked` → `wicked` (4 h) — planned
- **Repo:** `Bindles/wicked` (new, MIT).
- **Owns:** `wicked/**`.
- **Reads:** `wicked` README (steps, guards, jump, finish).
- **Deliverable:** step definitions with index, guards per step, wizard state: current step, next/previous/jump, finish, incomplete steps, steps remaining; errors for unknown or blocked steps.
- **Acceptance:** tests for ordered flow, jump to valid/invalid step, guard blocks advance, finish and remaining count; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-24 — `cancancan` → `cancan` (6 h) — planned
- **Repo:** `Bindles/cancan` (new, MIT).
- **Owns:** `cancan/**`.
- **Reads:** `cancancan` README (abilities, rules, conditions, aliases, authorize).
- **Deliverable:** ability rules (action list, subject, conditions), evaluation order with last rule wins, `can?`, `cannot?`, `authorize!` with error type, aliases, accessible-by list, condition matcher trait, class nesting.
- **Acceptance:** tests for allow/deny precedence, condition matching, aliases, authorize error, accessible_by filter; CI green.
- **Do-not-touch:** adapter crates, other repos.

## Wave 6 — time and scheduling (50 h, planned)

### GEM-25 — `ice_cube` → `ice-cube` (14 h) — planned
- **Repo:** `Bindles/ice-cube` (new, MIT).
- **Owns:** `ice-cube/**`.
- **Reads:** `ice_cube` README (rule types, counts, until, exceptions).
- **Deliverable:** civil date/time type (UTC math, zero deps) or an agreed time crate in the contract; `Schedule` and recurrence rules: hourly, daily, weekly, monthly, yearly, minutely, secondly; interval, weekdays, month days (negative and last), count, until, exception dates/times, occurrences between, next/previous occurrence.
- **Acceptance:** tests for monthly end-of-month, leap year, weekdays, count/until, exceptions, interval, next/previous; CI green. Split into GEM-25a/GEM-25b if it exceeds two days.
- **Do-not-touch:** adapter crates, other repos.

### GEM-26 — `fugit` → `fugit` (8 h) — planned
- **Repo:** `Bindles/fugit` (new, MIT).
- **Owns:** `fugit/**`.
- **Reads:** `fugit` README (cron parsing, natural parsing, next/previous time).
- **Deliverable:** cron expression parser (5 and 6 fields, names, lists, ranges, steps, last-day extension), duration/natural parsing for common forms (every N seconds/minutes/hours/days), next/previous time, iteration over a range, parse errors with position.
- **Acceptance:** tests for field grammar, invalid expressions, next/previous across month and year boundaries, iterator limits; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-27 — `business_time` → `business-time` (8 h) — planned
- **Repo:** `Bindles/business-time` (new, MIT).
- **Owns:** `business-time/**`.
- **Reads:** `business_time` README (business hours, holidays, calculations).
- **Deliverable:** business hours per weekday (multiple intervals), holiday set, within-business-hours check, roll forward/backward, add/subtract business seconds, business seconds and days between, rounding rule, config validation.
- **Acceptance:** tests for start before open, crossing weekend and holiday, exact boundary, zero length, rounding; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-28 — `groupdate` → `groupdate` (7 h) — planned
- **Repo:** `Bindles/groupdate` (new, MIT).
- **Owns:** `groupdate/**`.
- **Reads:** `groupdate` README (series, time zones, formats, ranges).
- **Deliverable:** bucket sizes minute/hour/day/week/month/quarter/year, range + bucket series with zero fill, fixed-offset time zone support, week start option, custom label format, aggregations count/sum/avg/min/max over in-memory records.
- **Acceptance:** tests for each bucket, zero-filled gaps, offset shifts, week start, aggregates; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-29 — `timecop` → `timecop` (5 h) — planned
- **Repo:** `Bindles/timecop` (new, MIT).
- **Owns:** `timecop/**`.
- **Reads:** `timecop` README (freeze, travel, scale, nested blocks).
- **Deliverable:** clock trait plus system clock, `Timecop` freezes/travels/scales time, nested guards restore the previous setting on drop, return-to-baseline, errors for invalid scale; docs state that async code should prefer passing a clock.
- **Acceptance:** tests for freeze, travel, scale, nesting, drop restore, invalid scale; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-30 — `vcr` → `vcr` (8 h) — planned
- **Repo:** `Bindles/vcr` (new, MIT).
- **Owns:** `vcr/**`.
- **Reads:** `vcr` README (cassettes, matchers, record modes, hooks).
- **Deliverable:** request and response records, cassette text format, matchers (method, uri, body, headers), record modes once/new-episodes/none/all, replay order and exhaustion errors, allow repeated playback, sensitive-data filters, transport trait with in-memory client.
- **Acceptance:** tests for each matcher, each record mode, cassette round trip, redaction, unmatched request error; CI green.
- **Do-not-touch:** adapter crates, other repos.

## Wave 7 — documents and data formats (59 h, planned)

### GEM-31 — `liquid` → `liquid` (20 h) — planned
- **Repo:** `Bindles/liquid` (new, MIT).
- **Owns:** `liquid/**`.
- **Reads:** `liquid` Ruby gem README and Liquid template docs.
- **Deliverable:** lexer, parser and renderer; value model; variable lookup; whitespace control; tags assign, capture, if/elsif/else/unless, case/when, for (limit, offset, reversed, forloop, break, continue, else), cycle, tablerow, raw, comment, increment/decrement, include and render with a partial registry; core filters; error messages with line
  and column; strict and lax modes; custom filters and tags.
- **Acceptance:** tests per tag family and filter family, golden template cases, error positions, custom filter/tag, unknown tag/filter behaviour in strict and lax modes; CI green. Split the filter set into a second card if the contract grows past two days.
- **Do-not-touch:** adapter crates, other repos.

### GEM-32 — `rails-html-sanitizer` → `sanitize` (14 h) — planned
- **Repo:** `Bindles/sanitize` (new, MIT).
- **Owns:** `sanitize/**`.
- **Reads:** `rails-html-sanitizer` and Loofah allowlist docs.
- **Deliverable:** HTML tokenizer and tree builder; allowlist for tags, attributes per tag, URL protocols; drop disallowed tags but keep text, except script/style content; strip comments; rel=nofollow option; custom scrubber trait; safe-string wrapper; malformed input handling; entity handling.
- **Acceptance:** tests with XSS vectors (script, event handlers, javascript: URLs, data: URLs, malformed tags), allowlist options, custom scrubber; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-33 — `jsonapi-serializer` → `jsonapi` (8 h) — planned
- **Repo:** `Bindles/jsonapi` (new, MIT).
- **Owns:** `jsonapi/**`.
- **Reads:** `jsonapi-serializer` README and JSON:API spec.
- **Deliverable:** serializer contract (type, id, attributes, relationships, links, meta); document builder for data, errors, meta; linkage and included resources with deduplication; sparse fieldsets; include paths; pagination link builder; key transform (dash, camel, underscore).
- **Acceptance:** tests for single and collection documents, include paths, sparse fieldsets, error objects, links; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-34 — `html-pipeline` → `html-pipeline` (8 h) — planned
- **Repo:** `Bindles/html-pipeline` (new, MIT).
- **Owns:** `html-pipeline/**`.
- **Reads:** `html-pipeline` README (filters, pipeline).
- **Deliverable:** pipeline builder and filter trait; filters: plain text input (newlines, escaping), sanitization (uses agreed sanitizer contract), autolink URLs and emails, linkify, emoji shortcodes with custom map, @mention handler, table-of-contents anchors; result metadata.
- **Acceptance:** tests per filter and chained pipeline, escaping, mention and emoji options; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-35 — `terminal-table` → `terminal-table` (6 h) — planned
- **Repo:** `Bindles/terminal-table` (new, MIT).
- **Owns:** `terminal-table/**`.
- **Reads:** `terminal-table` README (rows, headings, alignment, styles).
- **Deliverable:** table model (rows, headings, title, alignment per column, style, separators), display width table for wide and zero-width characters, column width computation, rendering with borders; errors for mismatched column counts.
- **Acceptance:** tests for alignment, headings, separators, CJK/emoji width, title; CI green.
- **Do-not-touch:** adapter crates, other repos.

### GEM-36 — `mime-types` → `mime-types` (3 h) — planned
- **Repo:** `Bindles/mime-types` (new, MIT).
- **Owns:** `mime-types/**`.
- **Reads:** `mime-types` README.
- **Deliverable:** static registry of common MIME types, lookup by extension, lookup by short type name, extensions for a type, add and lookup custom types, MIME parser (type/subtype and parameters), case-insensitive keys.
- **Acceptance:** tests for built-in lookups, custom entries, parser errors, extension lists; CI green.
- **Do-not-touch:** adapter crates, other repos.

## Wave 8 — adapters, fixes, release (46 h, 1 done / 5 open)

### GEM-37 — `rack-attack` fix CI and adapters (6 h) — planned
- **Repo:** `Bindles/rack-attack` (currently private).
- **Owns:** `rack-attack/**` only.
- **Reads:** current CI logs (last observed failure: run 49455826410, job 152240460048, exit 101); README; existing core.
- **Deliverable:** root cause fixed with strict checks kept; framework-neutral core confirmed (safelist, blocklist, throttle, tracker); Axum layer with tests; Iron middleware with tests.
- **Acceptance:** CI green; tests cover allowed, blocked and throttled requests; README updated with the adapters.
- **Do-not-touch:** other repositories; do not weaken `fmt`, `clippy` or tests.

### GEM-38 — Axum adapters batch (8 h) — planned (blocked by W3-W7 crates)
- **Repo:** `Bindles/axum-mods` (new, MIT).
- **Owns:** `axum-mods/**`.
- **Reads:** `Bindles/axum` APIs; contracts of request-store, lograge, rack-attack, inertia, turbo, sanitize, taggable.
- **Deliverable:** layer/extractor for request-store; request logging layer for lograge; layered adapters for rack-attack; response and extractor helpers for inertia and turbo; HTML sanitize helper; tests using `tower::ServiceExt::oneshot`.
- **Acceptance:** tests per adapter; CI green; core crates untouched (bug fixes go in separate cards).
- **Do-not-touch:** core crate files, Iron, `larevl-rs`.

### GEM-39 — Iron adapter shims (8 h) — planned (blocked by W3-W7 crates)
- **Repo:** `Bindles/iron-mods` (new, MIT), or modules approved by the integrator inside `Bindles/iron`.
- **Owns:** `iron-mods/**`.
- **Reads:** `Bindles/iron` APIs first; contracts of request-store, rack-attack, lograge, inertia, turbo.
- **Deliverable:** Iron middleware for request-store, rack-attack and lograge; response helpers for inertia and turbo; example handler chain; tests for each shim.
- **Acceptance:** tests run against real Iron chains; CI green; no edits to other iron crates without an integrator-owned manifest card.
- **Do-not-touch:** existing `Bindles/iron` crates except by separate integrator card.

### GEM-40 — `larevl-rs` adapters (12 h) — blocked
- **Repo:** `Bindles/larevl-rs` does not exist (HTTP 404 on 2026-12-16).
- **Owns:** nothing until the owner confirms the repository name or creates it.
- **Reads:** once available, the `larevl-rs` service provider and facade APIs.
- **Deliverable (when unblocked):** Laravel-shaped Rust bindings: service providers and facades for request-store, lograge, inertia, turbo, sanitize, liquid and event-store; config file conventions; request/response bridge helpers; tests.
- **Acceptance:** adapter tests for each provider/facade; CI green in the confirmed repository.
- **Do-not-touch:** everything until the repository question is resolved. Decision needed: create `Bindles/larevl-rs`, or give the correct URL.

### GEM-41 — site pages and tests in `rust-ports` (8 h) — done
- **Repo:** `Bindles/rust-ports`.
- **Owns:** `public/**`, `tests/site.test.mjs`, `check-links.mjs`, `README.md`, `WORKLOAD.md`.
- **Reads:** site editing rules in `README.md`; crate READMEs for GEM-01..06 (and each later crate as it lands).
- **Deliverable:** one docs guide and one how-and-why post per new crate; links from `/map`, `/docs/`, `/blog/`; base64 package archives under `public/packages/`; updated expected page counts; every page static, self-contained, no script, no external asset, with footer, docs link and map link.
- **Result (2026-12-16):** six guides and six how-and-why posts added (`acts-as-list`, `ancestry`, `double-entry`, `interactor-hooks`, `taggable`, `wisper-listeners`); landing page, map, docs index, blog index, README and tests updated to 174 HTML pages, 82 guides and 84 posts; six base64 source archives added under `public/packages/`; six crate READMEs link online pages. Site CI green (runs 49739458653 and 49739522520); archive workflow run 49739541591.
- **Acceptance:** `bun test` and `bun check-links.mjs` pass (run by CI or locally); no HTML page outside the list.
- **Do-not-touch:** crate repositories; site styling beyond what a page needs.

### GEM-42 — release and bindles map (4 h) — planned (needs owner credentials)
- **Repos:** `Bindles/rust-ports`, `Bindles/bindles`, the six crate repos.
- **Owns:** release checklist, version bumps, git tags, crates.io publish, scorecard and map README updates.
- **Reads:** existing release checklist and scorecard in `Bindles/bindles`.
- **Deliverable:** `cargo publish --dry-run` clean for each crate; published versions in dependency order with owner-provided
crates.io token; git tags; crate list and scorecard updated with live links.
- **Acceptance:** dry runs pass; publish confirmed on crates.io; docs links point to live versions.
- **Do-not-touch:** crate source except manifest fixes needed for publish (separate fix card if code changes).

## Integrator checklist (run after every wave)

1.
Read each card's changed paths; confirm no card touched another card's files.
2. For each repo, read the latest check run for `main`; confirm `conclusion: success`.
3. If a run is red, read the annotations, open one fix card, and do not start
   the next wave until the fix is green.
4.
Confirm README, tests, LICENSE and topics exist for every new repo.
5. Update this board: status, CI run id, date, and any contract changes.
6. Only then open the next wave.

## Execution log

- **2026-12-16, 02:35-02:47Z:** created six public repos (`interactor`,
  `wisper`, `double-entry`, `acts-as-list`, `ancestry`, `taggable`) and pushed
first implementations, tests, READMEs and CI workflows.
- **02:40-02:50Z:** first CI runs red: rustfmt, a lifetime bound, compile errors
  and clippy findings. Added failure annotations to CI to see exact errors.
- **06:24-06:31Z:** wave 2 fix pass. wisper, acts-as-list and ancestry green;
  interactor needed
`?Sized` and a `Next` alias; double-entry and taggable
  needed compile, rustfmt and lifetime fixes.
- **06:33-06:35Z:** double-entry and taggable green; interactor test formatting
  fixed; interactor green at 06:35Z (run 49736044046).
- **All six repos green:**
  - interactor — run 49736044046 (head `947e034`)
- wisper — run 49735470936 (head `533560b`)
  - double-entry — run 49735830607 (head `aa525f0`)
  - acts-as-list — run 49735508309 (head `5119d9e`)
  - ancestry — run 49735508250 (head `f3be3ba`)
  - taggable — run 49735983315 (head `fd80f2f`)
- **Topics set on all six:** `rustports`, `rails`, `rust`, plus one domain
  topic each.
- **06:30-06:46Z:** added Online lines (GitHub, Docs, How and why, Map) to the
  six crate READMEs; README CI green: interactor 49737738526, wisper
  49737739513, double-entry 49737738724, acts-as-list 49737739779, ancestry
  49737739140, taggable 49737739801.
- **06:35-06:59Z:** GEM-41. Added six docs guides and six how-and-why posts;
  updated docs index, blog index, landing page, map, README and site tests
  (174 pages, 82 guides, 84 posts). Temporary archive workflow built six
  source archives (run 49739541591) and was then removed. Site CI green at
  runs 49739458653 and 49739522520.

## What is not done (honest limits)

- No crate is published to crates.io. No git tags or GitHub releases exist.
- No Axum, Iron or `larevl-rs` adapter code yet (GEM-38..40 open; GEM-40 is
  blocked because `Bindles/larevl-rs` returns 404).
- `Bindles/rack-attack` is unchanged and its CI status was not rechecked in
  this pass; GEM-37 covers it.
- The six crates are in-memory cores. They do not include database drivers,
  HTTP servers, background job queues or persistence layers.
- Checks ran on GitHub Actions only; the local machine was unreachable.
  Nothing was built, tested or viewed locally.
