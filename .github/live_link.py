from pathlib import Path

path = Path("README.md")
text = path.read_text()
old = """## Live site

<https://bindles-rust-ports-qr8ppo.freebuff.site>
"""
new = """## Live site

<https://rust-ports-bnb0zs.freebuff.site>

The earlier copy, <https://bindles-rust-ports-qr8ppo.freebuff.site>, is served
from another account and still shows the older pages. Both are listed for now
and the addresses are fixed later.
"""
assert text.count(old) == 1, f"anchor found {text.count(old)} times"
path.write_text(text.replace(old, new, 1))
print("patched")
