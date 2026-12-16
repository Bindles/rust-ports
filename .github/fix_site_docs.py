from pathlib import Path

FILES = [
    "public/docs/omniauth.html",
    "public/blog/omniauth-how-and-why.html",
    "public/docs/vcr.html",
    "public/blog/vcr-how-and-why.html",
]

OMNI_OLD = 'let auth = registry.callback(&quot;mock&quot;, &amp;HashMap::new(), &amp;session).unwrap();'
OMNI_NEW = (
    'let mut params = HashMap::new();\n'
    'params.insert(&quot;state&quot;.to_string(), &quot;s-1&quot;.to_string());\n'
    'let auth = registry.callback(&quot;mock&quot;, &amp;params, &amp;session).unwrap();'
)
VCR_ALL_OLD = 'All</code> clears earlier interactions before the first new record.'
VCR_ALL_NEW = 'All</code> clears earlier interactions before each new record.'
VCR_FILTER_OLD = 'removes that header (case-insensitive) from stored requests and responses.'
VCR_FILTER_NEW = (
    'removes that header (case-insensitive) from stored requests and responses '
    'and from incoming request headers during matching.'
)

for name in FILES:
    p = Path(name)
    s = p.read_text(encoding="utf-8")
    original = s
    if "omniauth" in name:
        if OMNI_OLD not in s:
            raise SystemExit(f"{name}: omniauth callback pattern not found")
        s = s.replace(OMNI_OLD, OMNI_NEW, 1)
    else:
        if VCR_ALL_OLD not in s:
            raise SystemExit(f"{name}: vcr All pattern not found")
        if VCR_FILTER_OLD not in s:
            raise SystemExit(f"{name}: vcr filter pattern not found")
        s = s.replace(VCR_ALL_OLD, VCR_ALL_NEW, 1)
        s = s.replace(VCR_FILTER_OLD, VCR_FILTER_NEW, 1)
    if s != original:
        p.write_text(s, encoding="utf-8")
        print("patched", name)
