# Rails gems to Rust — workload board (original GEM plan)

This was the first 42-card plan for the Rails-to-Rust site. The day-to-day
boards now live in the two workspaces:

- `Bindles/rails-ports/TASKS.md` — **61 Rails workspace crates** plus the
  earlier waves, backlog and delivery logs.
- `Bindles/python-ports/TASKS.md` — **39 Python catalog crates** with
  their contracts, card briefs and backlog.
- `Bindles/rust-ports/TOP20.md` — the top 20 Rails wave that supplied many of
  the original GEM crates.
- `docs/PUBLICATION.md` in `rails-ports` — every live and pending repository,
  guide and how-and-why post.

Current site totals (16 December 2026): **106 new port records**
(67 Rails gems including 22 extra Rails ports, and 39 Python
packages), plus the four earlier crates and the Go auth port; **110 guides**
(including the earlier guides), **112 posts**, **231 pages** and
**106 source archives**.

## Original GEM cards mapped to the current work

Of the 42 original cards, 24 are done, 2 are partial (GEM-38 and GEM-42), 1 is
blocked (GEM-40) and 15 remain planned. The six Wave 2 crates were published
first; the later crates landed in the `rails-ports` catalog under their final
crate names and have guides, how-and-why posts and source archives on this
site.

| Card | Original target | Status | Where it lives now |
|---|---|---|---|
| GEM-01 | `interactor_rs` | done | [Bindles/interactor](https://github.com/Bindles/interactor) — published separately; the workspace `interactor` crate is the core for the board |
| GEM-02 | `wisper_rs` | done | [Bindles/wisper](https://github.com/Bindles/wisper) — published separately; the workspace `wisper` crate is the core for the board |
| GEM-03 | `double-entry` | done | [Bindles/double-entry](https://github.com/Bindles/double-entry) |
| GEM-04 | `acts-as-list` | done | [Bindles/acts-as-list](https://github.com/Bindles/acts-as-list) |
| GEM-05 | `ancestry` | done | [Bindles/ancestry](https://github.com/Bindles/ancestry) |
| GEM-06 | `taggable` | done | [Bindles/taggable](https://github.com/Bindles/taggable) |
| GEM-07 | `event-store` | planned | Not on the current board. |
| GEM-08 | `blueprinter` | done | [crates/blueprinter](https://github.com/Bindles/rails-ports/tree/main/crates/blueprinter) |
| GEM-09 | `counter-cache` | done | [crates/counter-cache](https://github.com/Bindles/rails-ports/tree/main/crates/counter-cache) |
| GEM-10 | `strong-migrations` | done | [crates/strong-migrations](https://github.com/Bindles/rails-ports/tree/main/crates/strong-migrations) |
| GEM-11 | `votable` | planned | Not on the current board. |
| GEM-12 | `hashid` | done | [crates/hashid](https://github.com/Bindles/rails-ports/tree/main/crates/hashid) (renamed from `hashids`) |
| GEM-13 | `request-store` | done | [crates/request-store](https://github.com/Bindles/rails-ports/tree/main/crates/request-store) |
| GEM-14 | `lograge` | done | [crates/lograge](https://github.com/Bindles/rails-ports/tree/main/crates/lograge) |
| GEM-15 | `split` | planned | Not on the current board. |
| GEM-16 | `inertia` | planned | Not on the current board. |
| GEM-17 | `email-address` | done | [crates/email-address](https://github.com/Bindles/rails-ports/tree/main/crates/email-address) |
| GEM-18 | `meta-tags` | done | [crates/meta-tags](https://github.com/Bindles/rails-ports/tree/main/crates/meta-tags) |
| GEM-19 | `turbo-rails` | done | [crates/turbo-rails](https://github.com/Bindles/rails-ports/tree/main/crates/turbo-rails) |
| GEM-20 | `accept-language` | done | [crates/accept-language](https://github.com/Bindles/rails-ports/tree/main/crates/accept-language) |
| GEM-21 | `ahoy` | planned | Not on the current board. |
| GEM-22 | `noticed` | done | [crates/noticed](https://github.com/Bindles/rails-ports/tree/main/crates/noticed) |
| GEM-23 | `wizard` | done | [crates/wizard](https://github.com/Bindles/rails-ports/tree/main/crates/wizard) — Wave 7, ports `wicked` |
| GEM-24 | `cancan` | done | [crates/cancan](https://github.com/Bindles/rails-ports/tree/main/crates/cancan) |
| GEM-25 | `ice-cube` | done | [crates/ice-cube](https://github.com/Bindles/rails-ports/tree/main/crates/ice-cube) |
| GEM-26 | `fugit` | done | [crates/fugit](https://github.com/Bindles/rails-ports/tree/main/crates/fugit) |
| GEM-27 | `business-time` | planned | Not on the current board. |
| GEM-28 | `groupdate` | planned | Not on the current board. |
| GEM-29 | `timecop` | done | [crates/timecop](https://github.com/Bindles/rails-ports/tree/main/crates/timecop) |
| GEM-30 | `vcr` | done | [crates/vcr](https://github.com/Bindles/rails-ports/tree/main/crates/vcr) |
| GEM-31 | `liquid` | planned | Not on the current board. |
| GEM-32 | `sanitize` | planned | Rails HTML sanitizer is not on the current board. |
| GEM-33 | `jsonapi` | planned | Not on the current board. |
| GEM-34 | `html-pipeline` | planned | Not on the current board. |
| GEM-35 | `terminal-table` | planned | Not on the current board. |
| GEM-36 | `mime-types` | planned | Not on the current board. |
| GEM-37 | `rack-attack` fix + adapters | planned | Private repository; unchanged. |
| GEM-38 | Axum adapter batch | partial | Several workspace crates expose their own `axum` feature; a separate adapter batch is not tracked. |
| GEM-39 | Iron adapter shims | planned | Not tracked on the current board. |
| GEM-40 | `larevl-rs` adapters | blocked | `Bindles/larevl-rs` returns 404. |
| GEM-41 | Site pages and tests | done | The site now has 231 pages with tests and a link checker. |
| GEM-42 | Release and Bindles map | partial | Checklist, map README, scorecard and publication docs are updated; crates.io publish and new repositories wait for owner credentials and GitHub's rate limit. |

## Ground rules kept from this plan

1. Contracts first: types, operations, error cases and tests are written down
   before or with the code (`docs/CONTRACTS.md` in each workspace).
2. One card owns its exact paths; shared files are updated by the integrator.
3. Flat waves of at most six cards, each file-disjoint.
4. Definition of done: source, doc comments with a runnable doctest,
   integration tests, README with install and limits, and offline fmt, clippy
   (`-D warnings`), test and doc checks.
5. No silent weakening: failures are fixed, not hidden.

## What is not done

- No crate is published to crates.io. Standalone repository creation for the
  16 pending standalone repositories (16 Rails,
  0 Python) waits behind GitHub's repository creation limit;
  their source lives in `rails-ports` and all links point there until the
  repositories exist.
- Separate Axum, Iron and `larevl-rs` adapter crates are not part of the current
  board; web-aware crates expose their own optional `axum` feature.
- `Bindles/rack-attack` remains private and unchanged.
- The 15 planned GEM cards above are still open and can be scheduled later.
