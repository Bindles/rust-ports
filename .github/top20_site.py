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
      <a href="/blog/"{' aria-current="page"' if current == 'blog' else ''}>Docs</a>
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
