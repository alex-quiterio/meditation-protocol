"""Assemble the published site in _site/ from book/ (the book exactly as upstream builds it), plus our tweaks.

1. Leave out the PayPal Donate button.
2. Inline site/theme.css (a calm, modern reading layout) after the book's own styles.
3. Add a slim top bar (contents toggle, title, Quick start) and a sidebar table of contents built from the
   book's own Full Table of Contents, driven by site/sidebar.js.
4. Give links whose text is a raw URL a short, readable label (the full URL stays in href and on hover).

All happen here, at deploy time, so book/index.html and book/header.html stay identical to upstream and syncing
with meditationstuff/protocol_1 never conflicts. Run locally with: python3 site/build.py
"""
import html as htmllib
import pathlib
import re
import shutil
from urllib.parse import unquote, urlparse

root = pathlib.Path(__file__).resolve().parent.parent
site = root / "site"
out = root / "_site"
if out.exists():
    shutil.rmtree(out)
shutil.copytree(root / "book", out, ignore=shutil.ignore_patterns(".gitignore", "scripts", "README.md"))

page = out / "index.html"
html = page.read_text(encoding="utf-8")

# 1. no Donate button
html, removed = re.subn(r'<div class="paypal-button">.*?</form>\s*</div>', "", html, flags=re.S)
print(f"removed {removed} donate button(s)")
if removed == 0 and "paypal.com/donate" in html:
    raise SystemExit("donate markup changed upstream: update the pattern in site/build.py")


# 4. raw-URL links get a short label
def label(url: str) -> str:
    u = urlparse(url)
    host = u.netloc.lower().removeprefix("www.").removeprefix("m.")
    segs = [unquote(s) for s in u.path.split("/") if s]
    if host.endswith("wikipedia.org") and len(segs) >= 2 and segs[0] == "wiki":
        return "Wikipedia: " + segs[1].replace("_", " ")
    if host == "doi.org" and segs:
        return "doi:" + "/".join(segs)
    if host in ("x.com", "twitter.com") and segs:
        return f"@{segs[0]} on {host}"
    if not segs:
        return host
    last = re.sub(r"\.(html?|php|aspx?)$", "", segs[-1])
    if (last.isdigit() or len(last) < 3) and len(segs) > 1:
        last = segs[-2]
    words = re.sub(r"[-_+]+", " ", last).strip()
    if len(words) > 46:
        words = words[:44].rstrip() + "…"
    return f"{host} › {words}" if words else host


def compact(m: re.Match) -> str:
    href, text = m.group(1), m.group(2).strip()
    url = htmllib.unescape(href)
    plain = htmllib.unescape(re.sub(r"<[^>]+>", "", text)).strip()
    if plain not in (url, re.sub(r"^https?://", "", url)) or not re.match(r"https?://", url):
        return m.group(0)
    return f'<a class="ext" href="{href}" title="{htmllib.escape(url)}">{htmllib.escape(label(url))}</a>'


html, compacted = re.subn(r'<a href="([^"]+)">(.*?)</a>', compact, html, flags=re.S)
compacted = html.count('class="ext"')
print(f"gave {compacted} raw-URL links a readable label")

# 3. sidebar from the book's Full Table of Contents (its first <ul> after the heading, matched by nesting)
start = html.find('id="full-table-of-contents"')
ul_start = html.find("<ul>", start)
if start < 0 or ul_start < 0:
    raise SystemExit("can't find the Full Table of Contents: update site/build.py")
depth = 0
for m in re.finditer(r"<(/?)ul\b[^>]*>", html[ul_start:]):
    depth += -1 if m.group(1) else 1
    if depth == 0:
        ul_end = ul_start + m.end()
        break
toc = re.sub(r'\sid="[^"]*"', "", html[ul_start:ul_end])  # the copy must not duplicate the page's ids
print(f"sidebar: {toc.count('<li')} entries")

CHROME = f"""<header id="mirror-bar">
  <button id="toc-toggle" type="button" aria-controls="mirror-toc" aria-expanded="false" title="Table of contents">
    <svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path d="M3 5h14M3 10h14M3 15h9" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" fill="none"/></svg>
    <span>Contents</span>
  </button>
  <a class="title" href="#working-title">Meditation <span>from Cold Start to Complete Mastery</span></a>
  <nav><a href="#quick-start-guide">Quick start</a></nav>
</header>
<nav id="mirror-toc" aria-label="Table of contents">{toc}</nav>
<div id="toc-scrim" aria-hidden="true"></div>
"""
body = re.search(r"<body[^>]*>", html)
if not body:
    raise SystemExit("no <body> in index.html: cannot add the top bar")
html = html[: body.end()] + "\n" + CHROME + html[body.end() :]

# 2. theme, and the sidebar script
head_end = html.find("</head>")
if head_end < 0:
    raise SystemExit("no </head> in index.html: cannot inject the theme")
theme = (site / "theme.css").read_text(encoding="utf-8")
html = html[:head_end] + f'<style id="mirror-theme">\n{theme}\n</style>\n' + html[head_end:]
script = (site / "sidebar.js").read_text(encoding="utf-8")
body_end = html.rfind("</body>")
html = html[:body_end] + f"<script>\n{script}\n</script>\n" + html[body_end:] if body_end >= 0 else html + f"<script>\n{script}\n</script>\n"
print("injected theme.css and sidebar.js")

page.write_text(html, encoding="utf-8")
