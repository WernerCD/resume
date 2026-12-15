"""Resume site check v1 (adapted from TravelPlans check_site.py). CI runs it before every deploy:
    python tools/check_site.py
Checks the pages are a fresh build of data-src/*.json (build_site --check), then every site/*.html page:
<html lang>, one <h1>, a <title>, header bar, footer, theme one-liner; non-404 pages also need a description,
og:title, theme-color and version.js; every local src/href exists; header nav and footer match index.html;
no email address or phone number anywhere in site/. Exit code 1 on any failure.
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
errors = []

r = subprocess.run([sys.executable, str(ROOT / "tools" / "build_site.py"), "--check"], capture_output=True, text=True)
if r.returncode:
    errors.append((r.stdout + r.stderr).strip())


def block(html, rx):
    m = re.search(rx, html, re.S)
    return re.sub(r'\s*aria-current="page"', "", m.group(0)) if m else None


idx = (SITE / "index.html").read_text(encoding="utf-8")
NAV_RX, FOOT_RX = r'<nav class="hub-nav".*?</nav>', r'<ul class="wrap foot-links">.*?</ul>'
for f in sorted(SITE.glob("*.html")):
    name, html = f.name, f.read_text(encoding="utf-8")
    must = {"lang": r'<html lang="[a-z]', "title": r"<title>[^<]+</title>", "hub-bar": r'class="wrap hub-bar"',
            "footer": r'class="site-footer"', "theme": r"getItem\('resume\.theme'\)"}
    if name != "404.html":
        must.update({"description": r'<meta name="description"', "og:title": r'property="og:title"',
                     "theme-color": r'name="theme-color"', "version.js": r'src="[^"]*version\.js\?v='})
    for k, rx in must.items():
        if not re.search(rx, html):
            errors.append(f"{name}: no {k}")
    if len(re.findall(r"<h1[ >]", html)) != 1:
        errors.append(f"{name}: needs exactly one <h1>")
    for ref in re.findall(r'(?:src|href)="([^"#:?]+)(?:\?[^"]*)?"', html):
        if ref.startswith("//"):
            continue
        rel = ref.lstrip("/")
        if not rel or rel.endswith("/"):
            continue
        if not (SITE / rel).exists():
            errors.append(f"{name}: links missing file {ref}")
    for what, rx in (("header nav", NAV_RX), ("footer links", FOOT_RX)):
        if block(html, rx) != block(idx, rx):
            errors.append(f"{name}: {what} differ from index.html")
    if name != "404.html" and html.count('aria-current="page"') != 2:
        errors.append(f"{name}: aria-current must mark this page in the nav and the footer")

for f in SITE.rglob("*"):
    if f.suffix in (".html", ".js", ".css", ".json", ".svg"):
        t = f.read_text(encoding="utf-8")
        if re.search(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", t) or re.search(r"\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b", t):
            errors.append(f"{f.name}: contains an email address or phone number (public site)")

if errors:
    print("check_site FAILED:")
    for x in errors:
        print("  -", x)
    sys.exit(1)
print(f"check_site OK ({len(list(SITE.glob('*.html')))} pages)")
