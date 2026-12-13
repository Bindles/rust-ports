from pathlib import Path

index = Path("public/index.html")
html = index.read_text()

anchor = (
    '  <section class="band">\n'
    '    <div class="wrap">\n'
    '      <h2>What we keep, what we drop</h2>'
)
section = '''  <section class="band" id="go">
    <div class="wrap">
      <p class="eyebrow"><span class="dot"></span> Listed apart \u00b7 not a crate</p>
      <h2>The auth port that is not Rust</h2>
      <p class="sub">
        iron-auth is the Rust auth layer: <code>iron-auth-core</code> with
        adapters for Axum, Actix and iron. It is also ported to Go. That module
        is <code>net/http</code> code, not a crate, so it gets its own entry
        here instead of a place in the four.
      </p>

      <div class="cards">
        <article class="card">
          <div class="kicker">Auth \u00b7 Go module</div>
          <h3><a href="https://github.com/Bindles/ironauth">ironauth</a> <span class="badge">0.2.2</span></h3>
          <p>Devise-shaped auth for Go's <code>net/http</code>: Argon2id passwords, server-side sessions, CSRF, recovery, confirmation, lockout, throttling, remember-me, magic links, account editing, TOTP with recovery codes, and SMTP or queued mail. A Store and Mailer seam replaces the ORM. 39 tests, no framework dependency.</p>
          <div class="meta">
            <a href="https://ironauth-oa2pif.freebuff.site/">Site</a>
            <a href="https://github.com/Bindles/ironauth">GitHub</a>
            <a href="https://ironrails-vision-rhkd1q.freebuff.site/docs/auth">Rust auth manual</a>
          </div>
        </article>
      </div>
    </div>
  </section>

'''
assert html.count(anchor) == 1, "crates/keep section is not where expected"
index.write_text(html.replace(anchor, section + anchor, 1))

readme = Path("README.md")
text = readme.read_text()
old_intro = (
    "The public site for four Rust crates: `active-job`, `toggles`,\n"
    "`inbound-email` and `fictory`. Static HTML and CSS."
)
new_intro = (
    "The public site for four Rust crates: `active-job`, `toggles`,\n"
    "`inbound-email` and `fictory`, plus one port that is not a crate: the Go\n"
    "`ironauth` module. Static HTML and CSS."
)
assert text.count(old_intro) == 1, "README intro is not where expected"
text = text.replace(old_intro, new_intro, 1)

old_row = "| `/` | Landing page: the four crates, the shared choices, links. |"
new_row = "| `/` | Landing page: the four crates, the Go auth port, the shared choices, links. |"
assert text.count(old_row) == 1, "README page row is not where expected"
readme.write_text(text.replace(old_row, new_row, 1))
