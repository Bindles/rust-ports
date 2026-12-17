from pathlib import Path
import html, re

ROOT = Path.cwd()
SITE = 'https://bindles-rust-ports-7k5h3q.freebuff.site'

ORIGINAL_GEMS = {
    'omniauth': ('omniauth', 'https://github.com/omniauth/omniauth'),
    'doorkeeper': ('doorkeeper', 'https://github.com/doorkeeper-gem/doorkeeper'),
    'jbuilder': ('jbuilder', 'https://github.com/rails/jbuilder'),
    'httparty': ('httparty', 'https://github.com/jnunemaker/httparty'),
    'carrierwave': ('carrierwave', 'https://github.com/carrierwaveuploader/carrierwave'),
    'public-activity': ('public_activity', 'https://github.com/public-activity/public_activity'),
    'enumerize': ('enumerize', 'https://github.com/brainspec/enumerize'),
    'view-component': ('view_component', 'https://github.com/ViewComponent/view_component'),
    'rack-cors': ('rack-cors', 'https://github.com/cyu/rack-cors'),
    'impressionist': ('impressionist', 'https://github.com/charlotte-ruby/impressionist'),
    'useragent': ('useragent', 'https://github.com/gshutler/useragent'),
    'noticed': ('noticed', 'https://github.com/excid3/noticed'),
    'lograge': ('lograge', 'https://github.com/roidrage/lograge'),
    'meta-tags': ('meta-tags', 'https://github.com/kpumuk/meta-tags'),
    'strong-migrations': ('strong_migrations', 'https://github.com/ankane/strong_migrations'),
    'counter-cache': ('counter_culture', 'https://github.com/magnusvk/counter_culture'),
    'dry-types': ('dry-types', 'https://github.com/dry-rb/dry-types'),
    'mobility': ('mobility', 'https://github.com/shioyama/mobility'),
    'dry-monads': ('dry-monads', 'https://github.com/dry-rb/dry-monads'),
    'vcr': ('vcr', 'https://github.com/vcr/vcr'),
}

WHY = {
    'omniauth': "Rails apps plug many identity providers into one callback contract, so this crate ports that contract as a Provider trait with a strategy registry. It keeps state and nonce checks explicit and leaves HTTP redirects, sessions and token exchanges to the caller.",
    'doorkeeper': "OAuth 2 provider logic is mostly token and client state rules, so this crate isolates the grant flows from Rails controllers and ActiveRecord. It gives Rust services a typed provider core for clients, scopes, authorization codes, access and refresh tokens and revocation.",
    'jbuilder': "Rails uses jbuilder to build JSON views with a small DSL instead of hand-written maps. This crate keeps that builder shape over an in-memory JSON value, with deterministic ordering and correct string escaping, without pulling in a template engine.",
    'httparty': "httparty makes small HTTP integrations pleasant by bundling request options, headers, basic auth, redirects and JSON handling. This crate keeps that request-building core over a Transport trait so real network clients stay swappable and tests stay deterministic.",
    'carrierwave': "Upload flows need consistent filename handling, storage paths, URLs and version variants long before a file reaches object storage. This crate ports those rules with a Storage trait so filesystem, memory or cloud adapters can sit behind the same uploader core.",
    'public-activity': "Activity feeds record who did what to which object, and Rails apps often need that timeline without coupling it to a specific database. This crate models activity records and feed queries by owner, recipient and trackable with a simple in-memory store.",
    'enumerize': "Rails enums often need labels, validation, predicates and filtering beyond a raw string column. This crate ports that enumerize pattern with named values, labels and typed checks that fit naturally into Rust APIs.",
    'view-component': "Server-rendered UI becomes easier to test when components own their template, attributes, slots and escaping. This crate ports the view_component shape as a small server-side builder that renders HTML strings without a browser or JavaScript runtime.",
    'rack-cors': "CORS mistakes come from subtle rules for origins, paths, methods, headers and preflight, not from HTTP transport. This crate isolates those policy checks and returns the headers to attach, leaving request handling and middleware to the host framework.",
    'impressionist': "Product analytics often only needs view counts, unique visitors and a per-user has_seen check, not a full analytics pipeline. This crate ports impressionist's record and counter rules with resettable in-memory state.",
    'useragent': "User-agent parsing is messy but many apps only need browser, version, OS, device and bot signals. This crate provides a rule-driven parser with custom-rule support so routing, feature flags and logging can branch on stable fields.",
    'noticed': "Notifications cross recipients, channels, read state and grouping, and Rails apps often grow a tangle of callbacks around them. This crate ports the noticed pipeline into an in-memory notifier with explicit channels and an email outbox for deterministic tests.",
    'lograge': "Default multi-line request logs are hard to search, so lograge turns each request into one structured line. This crate ports that formatter with ordered base fields, parameter filtering, custom fields and status-to-level mapping.",
    'meta-tags': "Page titles, descriptions, canonicals and social cards should be consistent and escaped everywhere they are rendered. This crate ports meta-tags as a typed builder with fixed ordering, deterministic full_title rules and explicit removal.",
    'strong-migrations': "Database migrations that lock large tables or break deploys are easy to write and hard to spot in review. This crate ports strong_migrations' rules as a checker that classifies operations, explains dangerous ones, suggests alternatives and supports an allowlist.",
    'counter-cache': "Denormalized counters remove expensive joins but drift unless increment, decrement and rebuild rules are consistent. This crate ports counter_culture's configs, conditional counters and atomic rebuilds with checked underflow errors.",
    'dry-types': "Inputs from forms, query strings and config files arrive as text and need predictable coercion. This crate ports dry-types' core coercions and constraints for strings, integers, floats and booleans with typed errors.",
    'mobility': "Multilingual records need translated attributes per locale plus fallback chains when a translation is missing. This crate ports mobility's storage and fallback model over an injectable backend with explicit locale listing and deletion.",
    'dry-monads': "Result and Maybe chains keep error handling explicit, but Rust callers still want monadic helpers that match the dry-monads flow. This crate provides lightweight Result and Maybe types with map, and_then, or_else, unwrap, collection and lift helpers.",
    'vcr': "Tests that hit live HTTP services are slow and flaky, while hand-written mocks drift from real traffic. This crate ports vcr's cassette, matcher, record-mode and header-filtering rules so recordings can be replayed deterministically.",
}

TESTS = {
    'useragent': 'Tests cover Chrome, Edge, Safari and Firefox detection, iOS and Android devices, bot detection, unknown user agents and custom rules.',
    'noticed': 'Tests cover in-app and email delivery, read state, grouping, recipient isolation, email validation and rejection before state changes.',
    'lograge': 'Tests cover base field order, parameter filtering, status level mapping, custom fields, quoting and disabling base fields.',
    'meta-tags': 'Tests cover all tag groups, full title fallback rules, escaping, Open Graph updates, removal and empty output.',
    'strong-migrations': 'Tests cover column, index, reference and raw SQL checks, safer alternatives, allowlists and batch checks.',
    'counter-cache': 'Tests cover increment and decrement, underflow and unknown-column errors, conditional configs, orphan handling and atomic rebuilds.',
    'dry-types': 'Tests cover integer, float and boolean coercion, filled strings, length limits, integer bounds and error display.',
    'mobility': 'Tests cover per-locale storage, fallback order, deletion, locale listing, key validation and a custom memory backend.',
    'dry-monads': 'Tests cover Maybe and Result chaining, error mapping, fallbacks, collection of results and lifting standard results.',
    'vcr': 'Tests cover recording, replay, record modes, request matchers, header filtering and exhaustion errors.',
}

EXTRA_PORTS = {
    'acts-as-list': '<a href="https://github.com/brendon/acts_as_list"><code>acts_as_list</code></a> gem (dense 1-based positions, move operations, scopes).',
    'ancestry': '<a href="https://github.com/stefankroes/ancestry"><code>ancestry</code></a> gem: materialized paths, tree navigation, reparenting and orphan strategies.',
    'double-entry': '<a href="https://github.com/envato/double_entry"><code>double_entry</code></a> gem: accounts, transfers, two-line postings and running balances.',
    'interactor-hooks': '<code>interactor</code> gem: typed state, hooks, organizers and rollback. A second crate for the same gem, next to <code>interactor-rs</code> above.',
    'taggable': '<a href="https://github.com/mbleigh/acts-as-taggable-on"><code>acts-as-taggable-on</code></a> gem: tag lists, counts, queries and options.',
    'wisper-listeners': '<a href="https://github.com/krisleech/wisper"><code>wisper</code></a> gem: local, global and temporary listeners. A second crate for the same gem, next to <code>wisper-rs</code> above.',
}

# ---------- map.html ----------
map_path = ROOT / 'public' / 'map.html'
map_html = map_path.read_text()
for slug, cell in EXTRA_PORTS.items():
    pat = re.compile(
        r'(<tr><td><a href="/docs/' + re.escape(slug) + r'"><code>.*?</code></a></td><td>Live</td><td>)Live(</td>)'
    )
    map_html, n = pat.subn(lambda m, c=cell: m.group(1) + c + m.group(2), map_html, count=1)
    assert n == 1, f'extra map row {slug}'

for slug, (gem, upstream) in ORIGINAL_GEMS.items():
    pat = re.compile(
        r'(<tr><td><a href="/docs/' + re.escape(slug) + r'"><code>[^<]*</code></a></td><td>Live</td><td>)(.*?)(</td>)',
        re.S,
    )
    def repl(m, gem=gem, upstream=upstream, slug=slug):
        inner = m.group(2)
        code = f'<code>{gem}</code>'
        old = f'the {code} gem.'
        assert old in inner, f'map original cell {slug}: {inner!r}'
        inner = inner.replace(old, f'the <a href="{upstream}">{code}</a> gem.', 1)
        return m.group(1) + inner + m.group(3)
    map_html, n = pat.subn(repl, map_html, count=1)
    assert n == 1, f'top20 map row {slug}'

map_html, n = re.subn(
    r'href="https://bindles-rust-ports-7k5h3q\.freebuff\.site/blog/', 'href="/blog/', map_html
)
assert n == 106, f'map absolute blog links {n}'
map_path.write_text(map_html)
print('map.html: fixed 6 extra rows, linked 20 gems, relative blog links:', n)

# ---------- docs/index.html ----------
docs_index = ROOT / 'public' / 'docs' / 'index.html'
text = docs_index.read_text()
pat = re.compile(r'(<h2 id="rails-gems">[^<]*</h2>\s*)<h2 id="rails-gems">Rails gems</h2>\s*')
text, n = pat.subn(lambda m: m.group(1), text, count=1)
assert n == 1, 'docs index duplicate heading'
assert text.count('id="rails-gems"') == 1
docs_index.write_text(text)
print('docs/index.html: removed duplicate Rails heading')

# ---------- 20 docs pages and 20 blog posts ----------
for slug, (gem, upstream) in ORIGINAL_GEMS.items():
    # Guide page
    p = ROOT / 'public' / 'docs' / f'{slug}.html'
    t = p.read_text()
    if '>Original gem</a>' not in t:
        pat = re.compile(r'(      <a href="https://github\.com/Bindles/[^"]+#readme">README</a> ·\n)')
        t, n = pat.subn(
            lambda m: m.group(1) + f'      <a href="{upstream}">Original gem</a> ·\n', t, count=1
        )
        assert n == 1, f'docs header {slug}'
    old_ports = f'the <code>{gem}</code> gem.'
    new_ports = f'the <a href="{upstream}"><code>{gem}</code></a> gem.'
    assert t.count(old_ports) == 1, f'docs ports line {slug}'
    t = t.replace(old_ports, new_ports, 1)
    t = t.replace(f'href="{SITE}/blog/', 'href="/blog/')
    if slug in TESTS:
        summary = html.escape(TESTS[slug])
        if summary not in t:
            pat = re.compile(r'(<h2 id="tests">.*?</pre>)(\s*<h2 id="license">)', re.S)
            t, n = pat.subn(
                lambda m: m.group(1) + '\n<p>' + summary + '</p>' + m.group(2), t, count=1
            )
            assert n == 1, f'docs tests summary {slug}'
    p.write_text(t)

    # Blog post
    p = ROOT / 'public' / 'blog' / f'{slug}-how-and-why.html'
    t = p.read_text()
    pat = re.compile(r'(<h2 id="why-it-exists">Why it exists</h2>\s*<p>)(.*?)(</p>)', re.S)
    t, n = pat.subn(
        lambda m: m.group(1) + html.escape(WHY[slug]) + m.group(3), t, count=1
    )
    assert n == 1, f'blog why {slug}'
    assert t.count(old_ports) == 1, f'blog ports line {slug}'
    t = t.replace(old_ports, new_ports, 1)
    pat = re.compile(r'(<h2 id="where-to-go-next">[^<]*</h2>\s*<p>)(.*?)(</p>)', re.S)
    def where_repl(m, gem=gem, upstream=upstream):
        inner = m.group(2)
        if f'href="{upstream}"' not in inner:
            if inner.endswith('.'):
                inner = inner[:-1] + '.'
            inner = inner + f' The original <a href="{upstream}">{gem} gem</a> is on GitHub.'
        return m.group(1) + inner + m.group(3)
    t, n = pat.subn(where_repl, t, count=1)
    assert n == 1, f'blog where next {slug}'
    t, n = re.subn(r'href="' + re.escape(SITE), 'href="', t)
    assert n >= 2, f'blog relative links {slug}: {n}'
    assert 'This port follows the original package' not in t, f'blog generic why {slug}'
    p.write_text(t)

print('updated 20 guides and 20 blog posts')

# ---------- final sanity checks ----------
map_html = map_path.read_text()
assert '<td>Live</td><td>Live</td>' not in map_html
assert map_html.count('href="/blog/') >= 106
for slug, (gem, upstream) in ORIGINAL_GEMS.items():
    assert f'<a href="{upstream}"><code>{gem}</code></a> gem.' in map_html, f'map link {slug}'
    d = (ROOT / 'public' / 'docs' / f'{slug}.html').read_text()
    b = (ROOT / 'public' / 'blog' / f'{slug}-how-and-why.html').read_text()
    assert f'href="{upstream}"' in d and f'href="{upstream}"' in b
    assert SITE not in d and SITE not in b
    if slug in TESTS:
        assert TESTS[slug] in d, f'test summary missing {slug}'
print('all polish checks passed')
