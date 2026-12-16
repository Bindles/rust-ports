import base64
import html
import io
import re
import sys
import tarfile
from pathlib import Path

import markdown

SITE = "https://bindles-rust-ports-7k5h3q.freebuff.site"
SOURCE_PREFIX = "https://github.com/Bindles/rails-ports/tree/main/crates"
DATE = "2026-12-16"
SLUGS = [
    "omniauth",
    "doorkeeper",
    "jbuilder",
    "httparty",
    "carrierwave",
    "public-activity",
    "enumerize",
    "view-component",
    "rack-cors",
    "impressionist",
    "useragent",
    "noticed",
    "lograge",
    "meta-tags",
    "strong-migrations",
    "counter-cache",
    "dry-types",
    "mobility",
    "dry-monads",
    "vcr",
]
GEMS = {
    "public-activity": "public_activity",
    "view-component": "view_component",
    "strong-migrations": "strong_migrations",
    "counter-cache": "counter_culture",
}
RAILS_SRC = Path(sys.argv[1])


def read(path):
    return Path(path).read_text(encoding="utf-8")


def write(path, text):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(text, encoding="utf-8")


def description(slug):
    cargo = read(RAILS_SRC / "crates" / slug / "Cargo.toml")
    match = re.search(r'^description\s*=\s*"([^"]*)"', cargo, re.M)
    if not match:
        raise SystemExit(f"missing description for {slug}")
    return match.group(1)


def md_to_html(text):
    converter = markdown.Markdown(extensions=["tables", "fenced_code", "toc"])
    return converter.convert(text)


def head(title, desc, current):
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc, quote=True)}">
  <meta name="theme-color" content="#0b0d10">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap row">
    <a class="wordmark" href="/" aria-label="Bindles Rust home">
      <svg viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2">
        <path d="M5 9c4-3 8-3 11 0s7 3 11 0M5 16c4-3 8-3 11 0s7 3 11 0M5 23c4-3 8-3 11 0s7 3 11 0"/>
      </svg>
      <span>Bindles&nbsp;Rust</span>
    </a>
    <nav class="top" aria-label="Main">
      <a href="/map">Map</a>
      <a href="/docs/"{' aria-current="page"' if current == 'docs' else ''}>Docs</a>
      <a href="/blog/"{' aria-current="page"' if current == 'blog' else ''}>Blog</a>
      <a class="btn small" href="https://github.com/Bindles">GitHub</a>
    </nav>
  </div>
</header>
'''


FOOTER = '''
<footer class="site-footer">
  <div class="wrap row">
    <p>© 2026 Bindles. MIT licensed. <a href="/map">Map</a> · <a href="/docs/">Docs</a> · <a href="/blog/">Blog</a></p>
    <p><a href="https://github.com/Bindles/rust-ports">Source</a> · <a href="https://github.com/Bindles/bindles#rust-ports-rustports">Bindles map</a></p>
  </div>
</footer>
</body>
</html>
'''


def strip_online(raw):
    return "\n".join(line for line in raw.splitlines() if not line.startswith("**Online:**"))


def make_guide(slug, desc):
    raw = strip_online(read(RAILS_SRC / "crates" / slug / "README.md"))
    raw = "\n".join(line for line in raw.splitlines() if not line.startswith("# ")).strip() + "\n"
    body = md_to_html(raw)
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    if not toc:
        raise SystemExit(f"no headings in README for {slug}")
    toc_links = " · ".join(
        f'<a href="#{anchor}">{re.sub(r"<[^>]+>", "", label)}</a>' for anchor, label in toc
    )
    source = f"{SOURCE_PREFIX}/{slug}"
    archive = f"/packages/{slug}.tar.gz.base64.txt"
    esc_desc = html.escape(desc)
    page = head(f"{slug} guide — rails gem port — Bindles Rust", desc, "docs")
    page += f'''
<main id="main">
  <article class="post">
    <p class="meta">Guide · {slug} 0.1.0 · MIT · MSRV 1.85 · Rails gem port</p>
    <h1>{slug}</h1>
    <p class="sub">{esc_desc}</p>
    <p class="sub" style="font-size:.95rem">
      <a href="{source}">GitHub</a> ·
      <a href="{source}/README.md">README</a> ·
      <a href="{SITE}/blog/{slug}-how-and-why">How and why</a> ·
      <a href="{archive}">Source archive</a> ·
      <a href="/map">Map</a>
    </p>
    <p class="toc"><strong>On this page:</strong> {toc_links}</p>
{body}
    <p class="back"><a href="/docs/">← All guides</a> · <a href="/map">Port map</a> · <a href="{source}">Source on GitHub</a> · <a href="{archive}">Source archive</a></p>
  </article>
</main>
'''
    page += FOOTER
    write(f"public/docs/{slug}.html", page)


def split_sections(raw):
    sections = {}
    current = None
    buf = []
    for line in raw.splitlines():
        if line.startswith("## "):
            if current is not None:
                sections[current] = "\n".join(buf).strip()
            current = line[3:].strip()
            buf = []
        elif current is not None:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf).strip()
    return sections


def make_post(slug, desc):
    raw = read(RAILS_SRC / "crates" / slug / "README.md")
    head_part = raw.split("\n## ", 1)[0]
    intro = "\n".join(
        line
        for line in head_part.splitlines()
        if not line.startswith("# ") and not line.startswith("**Online:**")
    ).strip()
    sections = split_sections(strip_online(raw))
    for required in ["Quick start", "Behaviour notes", "Divergences and limits"]:
        if required not in sections:
            raise SystemExit(f"missing section {required} for {slug}")
    intro_html = md_to_html(intro)
    quick_html = md_to_html(sections["Quick start"])
    notes_html = md_to_html(sections["Behaviour notes"])
    limits_html = md_to_html(sections["Divergences and limits"])
    esc_desc = html.escape(desc)
    source = f"{SOURCE_PREFIX}/{slug}"
    archive = f"/packages/{slug}.tar.gz.base64.txt"
    page = head(f"{slug}: how it works, and why — Bindles Rust", desc, "blog")
    page += f'''
<main id="main">
  <article class="post">
    <p class="meta">{DATE} · 2 min read · Rails gem port</p>
    <h1>{slug}: how it works, and why</h1>
    <p class="sub">{esc_desc}</p>
{intro_html}
<h2 id="why-it-exists">Why it exists</h2>
<p>{esc_desc} This port follows the original package's shape in Rust, keeps the API typed, and writes every divergence in the full guide.</p>
<h2 id="quick-start">Quick start</h2>
{quick_html}
<h2 id="why">Why</h2>
<p>{slug} keeps the original workflow in one small crate with no runtime dependencies. Errors are values, not exceptions, and every public item has a test.</p>
<h2 id="behaviour-notes">Behaviour notes</h2>
{notes_html}
<h2 id="divergences-and-limits">Divergences and limits</h2>
{limits_html}
<h2 id="where-to-go-next">Where to go next</h2>
<p>Read the <a href="{SITE}/docs/{slug}">{slug} guide</a> for install steps, the API table and tests. Browse the <a href="{SITE}/map">port map</a>, the <a href="{source}">source on GitHub</a>, or the <a href="{archive}">source archive</a>.</p>
    <p class="back"><a href="/blog/">← All posts</a> · <a href="/docs/{slug}">Read the {slug} guide</a> · <a href="{source}">Source on GitHub</a></p>
  </article>
</main>
'''
    page += FOOTER
    write(f"public/blog/{slug}-how-and-why.html", page)


def make_archive(slug):
    out = Path(f"public/packages/{slug}.tar.gz.base64.txt")
    if out.exists():
        return False
    src = RAILS_SRC / "crates" / slug
    buf = io.BytesIO()

    def reset(info):
        info.uid = 0
        info.gid = 0
        info.uname = ""
        info.gname = ""
        info.mtime = 0
        return info

    with tarfile.open(fileobj=buf, mode="w:gz", format=tarfile.GNU_FORMAT) as tar:
        tar.add(src, arcname=slug, filter=reset)
    write(out, base64.encodebytes(buf.getvalue()).decode("ascii"))
    return True


def insert_before_first_tbody(html_text, rows, name):
    if not rows:
        return html_text
    start = html_text.find("<tbody>")
    end = html_text.find("</tbody>", start)
    if start == -1 or end == -1:
        raise SystemExit(f"no tbody in {name}")
    return html_text[:end] + "".join(rows) + html_text[end:]


def update_docs_index():
    path = "public/docs/index.html"
    s = read(path)
    rows = []
    for slug in SLUGS:
        if f'href="/docs/{slug}"' in s:
            continue
        desc = html.escape(description(slug))
        rows.append(
            f'<tr><td><a href="/docs/{slug}"><code>{slug}</code></a></td><td>{desc}</td>'
            f'<td><a href="/docs/{slug}">Guide</a> · <a href="/blog/{slug}-how-and-why">How and why</a> · '
            f'<a href="{SOURCE_PREFIX}/{slug}">GitHub</a></td></tr>'
        )
    s = s.replace("Guides for 82 Rust ports", "Guides for 102 Rust ports")
    s = s.replace("Docs · 82 guides · 78 new guides", "Docs · 102 guides · 98 new guides")
    s = s.replace('<h2 id="rails-gems">Rails gems · 43</h2>', '<h2 id="rails-gems">Rails gems · 63</h2>')
    s = insert_before_first_tbody(s, rows, path)
    write(path, s)
    return s


def update_blog_index():
    path = "public/blog/index.html"
    s = read(path)
    rows = []
    for slug in SLUGS:
        if f"/blog/{slug}-how-and-why" in s:
            continue
        desc = html.escape(description(slug))
        rows.append(
            f'<li><time datetime="{DATE}">{DATE}</time><p><a class="title" href="/blog/{slug}-how-and-why">{slug}: how it works, and why</a></p>'
            f'<p>{desc} <a href="/docs/{slug}">Guide</a> · <a href="{SOURCE_PREFIX}/{slug}">GitHub</a></p></li>'
        )
    s = s.replace("84 posts on the design of the Rust ports: 43 Rails gems", "104 posts on the design of the Rust ports: 63 Rails gems")
    s = s.replace("Blog · 84 posts · 78 new how-and-why posts", "Blog · 104 posts · 98 new how-and-why posts")
    s = s.replace('<h2 id="rails-gems">Rails gems · 43 new posts</h2>', '<h2 id="rails-gems">Rails gems · 63 new posts</h2>')
    if rows:
        marker = s.find('<h2 id="rails-gems">')
        if marker == -1:
            raise SystemExit("rails-gems heading missing in blog index")
        end = s.find("</ul>", marker)
        if end == -1:
            raise SystemExit("rails-gems list missing in blog index")
        s = s[:end] + "".join(rows) + s[end:]
    write(path, s)
    return s


def update_map():
    path = "public/map.html"
    s = read(path)
    rows = []
    for slug in SLUGS:
        if f'href="/docs/{slug}"' in s:
            continue
        desc = html.escape(description(slug))
        gem = GEMS.get(slug, slug)
        rows.append(
            f'<tr><td><a href="/docs/{slug}"><code>{slug}</code></a></td>'
            f'<td>the <a href="https://rubygems.org/gems/{gem}"><code>{gem}</code></a> gem.</td>'
            f'<td>{desc}</td>'
            f'<td><a href="{SOURCE_PREFIX}/{slug}">GitHub</a> · <a href="/docs/{slug}">docs</a> · '
            f'<a href="{SITE}/blog/{slug}-how-and-why">how and why</a></td></tr>'
        )
    s = s.replace("Map of all 82 Rust ports: 43 Rails gems", "Map of all 102 Rust ports: 63 Rails gems")
    s = s.replace("Port map · 2026-12-16 · 82 crates · 43 Rails gems", "Port map · 2026-12-16 · 102 crates · 63 Rails gems")
    s = s.replace("<strong>43 crates</strong>", "<strong>63 crates</strong>")
    s, n = re.subn(
        r"43 ports of Ruby and Rails gems\.\s*Each repository is standalone; the only cross-crate dependencies are",
        "63 ports of Ruby and Rails gems. The 20 newest ports live in the Bindles/rails-ports workspace; earlier ports are standalone. The only cross-crate dependency is",
        s,
        count=1,
    )
    if n != 1:
        print("WARN: map paragraph pattern did not match")
    s = insert_before_first_tbody(s, rows, path)
    write(path, s)
    return s


def update_landing():
    path = "public/index.html"
    s = read(path)
    rows = []
    for slug in SLUGS:
        if f'href="/docs/{slug}"' in s:
            continue
        desc = html.escape(description(slug))
        rows.append(
            f'<tr><td><a href="/docs/{slug}"><code>{slug}</code></a></td><td>{desc}</td>'
            f'<td><a href="{SITE}/blog/{slug}-how-and-why">how and why</a> · '
            f'<a href="{SOURCE_PREFIX}/{slug}">GitHub</a></td></tr>'
        )
    s = s.replace("82 small Rust ports of Rails gems and Python packages", "102 small Rust ports of Rails gems and Python packages")
    s = s.replace("<p class=\"kicker\">82 Rust ports · 78 new crates · MIT</p>", "<p class=\"kicker\">102 Rust ports · 98 new crates · MIT</p>")
    s = s.replace("<strong>82 crates · 1 Go port</strong>", "<strong>102 crates · 1 Go port</strong>")
    s = s.replace("<strong>82 full guides</strong>", "<strong>102 full guides</strong>")
    s = s.replace("<strong>84 how-and-why posts</strong>", "<strong>104 how-and-why posts</strong>")
    s = s.replace(
        "43 Rails gems and 35 Python packages now live in standalone GitHub repositories.",
        "63 Rails gems and 35 Python packages are mapped. The 20 newest Rails ports live in the Bindles/rails-ports workspace.",
    )
    s = s.replace("43 Rails gems, rebuilt", "63 Rails gems, rebuilt")
    s = insert_before_first_tbody(s, rows, path)
    write(path, s)
    return s


def update_readme():
    path = "README.md"
    s = read(path)
    pairs = [
        ("The public site for 82 Rust ports: 43 Rails gems", "The public site for 102 Rust ports: 63 Rails gems"),
        ("82 guides, 84 how-and-why posts and 78 source archives", "102 guides, 104 how-and-why posts and 98 source archives"),
        ("all 78 new crates", "all 98 new crates"),
        ("Port map: 82 crates and ironauth", "Port map: 102 crates and ironauth"),
        ("Guide index: 82 guides", "Guide index: 102 guides"),
        ("78 new pages.", "98 new pages."),
        ("Post index: 84 posts.", "Post index: 104 posts."),
        (
            "Base64 source archive for each of the 78 standalone crate repositories (used by GitHub sync workflows).",
            "Base64 source archive for each of the 102 crates: earlier standalone repositories and the 20 new ports in the rails-ports workspace.",
        ),
        ("174 HTML pages.", "214 HTML pages."),
        ("(82 guides)", "(102 guides)"),
        ("all 174 expected pages", "all 214 expected pages"),
    ]
    for old, new in pairs:
        if old not in s:
            print(f"WARN: README pattern missing: {old}")
        s = s.replace(old, new)
    write(path, s)
    return s


def update_tests():
    path = "tests/site.test.mjs"
    s = read(path)
    s = s.replace("expect(pages.length).toBe(174);", "expect(pages.length).toBe(214);")
    s = s.replace("expect(guides.length).toBe(82);", "expect(guides.length).toBe(102);")
    s = s.replace("expect(posts.length).toBe(84);", "expect(posts.length).toBe(104);")
    write(path, s)


def report_leftovers(name, text):
    hits = re.findall(r".{0,45}\b(?:43|82|78|84|174)\b.{0,45}", text)
    hits = [h for h in hits if "python" not in h]
    if hits:
        print(f"LEFTOVERS in {name}:")
        for hit in hits[:25]:
            print("  " + hit.replace("\n", " "))


def main():
    for slug in SLUGS:
        desc = description(slug)
        make_guide(slug, desc)
        make_post(slug, desc)
        make_archive(slug)
    docs = update_docs_index()
    blog = update_blog_index()
    map_html = update_map()
    landing = update_landing()
    readme = update_readme()
    update_tests()
    for name, text in [("docs/index.html", docs), ("blog/index.html", blog), ("map.html", map_html), ("index.html", landing), ("README.md", readme)]:
        report_leftovers(name, text)
    print("site update done")


main()
