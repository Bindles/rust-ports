from pathlib import Path


def edit(path, old, new):
    file = Path(path)
    text = file.read_text()
    assert text.count(old) == 1, f"{path}: anchor found {text.count(old)} times"
    file.write_text(text.replace(old, new, 1))


# The section card gets the post link the other port cards have.
edit(
    "public/index.html",
    '            <a href="https://github.com/Bindles/ironauth">GitHub</a>\n'
    '            <a href="https://ironrails-vision-rhkd1q.freebuff.site/docs/auth">Rust auth manual</a>\n',
    '            <a href="https://github.com/Bindles/ironauth">GitHub</a>\n'
    '            <a href="https://ironrails-vision-rhkd1q.freebuff.site/docs/auth">Rust auth manual</a>\n'
    '            <a href="/blog/go-auth-port">How and why</a>\n',
)

# The landing page lists every post; the new one goes first.
entry = (
    '        <li>\n'
    '          <time datetime="2026-12-13">2026-12-13</time><br>\n'
    '          <a class="title" href="/blog/go-auth-port">The auth port that is not Rust</a>\n'
    '          <p>A second implementation of the same auth contract, in net/http.</p>\n'
    '        </li>\n'
)
edit(
    "public/index.html",
    '      <ul class="post-list">\n        <li>\n          <time datetime="2026-12-12">',
    '      <ul class="post-list">\n' + entry + '        <li>\n          <time datetime="2026-12-12">',
)

edit(
    "public/blog/index.html",
    '      <p class="lede">Five posts about the work: the first finished set, the reason for the ports, the details of Sidekiq\'s queue, flags that need no service, and the path from an email webhook to a method call.</p>\n',
    '      <p class="lede">Six posts about the work: the first finished set, the reason for the ports, Sidekiq\'s queue, flags without a service, an email webhook turned into a method call, and the Go twin of the auth layer.</p>\n',
)

edit(
    "public/blog/index.html",
    'content="Notes on porting Rails gems to Rust: why the ports exist, how Sidekiq\'s wire format works, feature flags without a service, and inbound email."',
    'content="Notes on porting Rails gems to Rust: why the ports exist, how Sidekiq\'s wire format works, feature flags without a service, inbound email, and the Go auth port."',
)

edit(
    "public/blog/index.html",
    '      <ul class="post-list">\n        <li>\n          <time datetime="2026-12-12">',
    '      <ul class="post-list">\n' + entry + '        <li>\n          <time datetime="2026-12-12">',
)

edit(
    "tests/site.test.mjs",
    '  "/blog/webhook-to-inbox",\n',
    '  "/blog/webhook-to-inbox",\n  "/blog/go-auth-port",\n',
)
