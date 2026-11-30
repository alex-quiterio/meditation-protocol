"""Assemble the published site in _site/: the book exactly as upstream builds it, plus our two tweaks.

1. Leave out the PayPal Donate button.
2. Inline site/theme.css (a modern reading layout) after the book's own styles.

Both happen here, at deploy time, so index.html and header.html stay identical to upstream and syncing
with meditationstuff/protocol_1 never conflicts. Run locally with: python3 site/build.py
"""
import pathlib
import re
import shutil

root = pathlib.Path(__file__).resolve().parent.parent
out = root / "_site"
if out.exists():
    shutil.rmtree(out)
shutil.copytree(root, out, ignore=shutil.ignore_patterns(".git", ".github", "_site", "site"))

page = out / "index.html"
html = page.read_text(encoding="utf-8")

html, removed = re.subn(r'<div class="paypal-button">.*?</form>\s*</div>', "", html, flags=re.S)
print(f"removed {removed} donate button(s)")
if removed == 0 and "paypal.com/donate" in html:
    raise SystemExit("donate markup changed upstream: update the pattern in site/build.py")

theme = (root / "site" / "theme.css").read_text(encoding="utf-8")
head_end = html.find("</head>")
if head_end < 0:
    raise SystemExit("no </head> in index.html: cannot inject the theme")
html = html[:head_end] + f'<style id="mirror-theme">\n{theme}\n</style>\n' + html[head_end:]
print("injected theme.css")

page.write_text(html, encoding="utf-8")
