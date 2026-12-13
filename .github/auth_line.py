from pathlib import Path

path = Path("public/index.html")
text = path.read_text()
old = """        iron-auth is the Rust auth layer: <code>iron-auth-core</code> with
        adapters for Axum, Actix and iron. It is also ported to Go. That module
        is <code>net/http</code> code, not a crate, so it gets its own entry
        here instead of a place in the four."""
new = """        iron-auth is the Rust auth layer: <code>iron-auth-core</code> with
        adapters for iron and Axum, a native Actix bearer extractor and a
        passkey crate. Laravel Rust is a different stack, so the manual compares
        the two. It is also ported to Go: that module is <code>net/http</code>
        code, not a crate, so it gets its own entry here instead of a place in
        the four."""
assert text.count(old) == 1, f"anchor found {text.count(old)} times"
path.write_text(text.replace(old, new, 1))
print("patched")
