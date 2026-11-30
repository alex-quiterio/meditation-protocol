"""Assemble the published site in _site/ from book/ (the book exactly as upstream builds it), plus our tweaks.

1. Leave out the PayPal Donate button.
2. Inline site/theme.css (a calm, modern reading layout) after the book's own styles.
3. Add a slim top bar: the title, links to the Quick Start Guide and the Full Table of Contents.

All happen here, at deploy time, so book/index.html and book/header.html stay identical to upstream and syncing
with meditationstuff/protocol_1 never conflicts. Run locally with: python3 site/build.py
"""
import pathlib
import re
import shutil

root = pathlib.Path(__file__).resolve().parent.parent
out = root / "_site"
if out.exists():
    shutil.rmtree(out)
shutil.copytree(root / "book", out, ignore=shutil.ignore_patterns(".gitignore", "scripts", "README.md"))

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

BAR = """<header id="mirror-bar">
  <a class="title" href="#working-title">Meditation <span>from Cold Start to Complete Mastery</span></a>
  <nav><a href="#quick-start-guide">Quick start</a><a href="#full-table-of-contents">Contents</a></nav>
</header>
"""
body = re.search(r"<body[^>]*>", html)
if not body:
    raise SystemExit("no <body> in index.html: cannot add the top bar")
html = html[: body.end()] + "\n" + BAR + html[body.end() :]
print("added top bar")

page.write_text(html, encoding="utf-8")
