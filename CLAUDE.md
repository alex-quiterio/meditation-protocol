# CLAUDE.md

## What this repo is

A standalone copy (no longer a GitHub fork) of the meditation book **"Meditation from Cold Start to Complete Mastery"** by meditationstuff, republished with our own reading theme. The upstream source of truth is:

**https://github.com/meditationstuff/protocol_1** (branch `master`, published by its author at https://meditationbook.page)

The mirror is served at https://alex-quiterio.github.io/meditation-protocol/, deployed by `.github/workflows/pages.yml` on every push to `master`.

## Layout

- `book/` is **upstream's repo, untouched**: the Markdown chapters, `header.html`, `m.sh`/`d.sh`, `misc/`, the generated `index.html`, and even upstream's one-line `README.md`, kept here so its edits merge cleanly.
- Everything else is ours: `README.md`, this `CLAUDE.md`, `site/` (build script and theme), and `.github/workflows/pages.yml`.

Never edit anything in `book/`. The book's content belongs upstream, and keeping `book/` identical to upstream is what keeps syncing conflict-free.

## Syncing with upstream

Because this is not a fork, GitHub will not offer "Sync fork". To pull in the author's latest changes, pull from the upstream repo explicitly, with the subtree strategy so everything lands in `book/`:

```sh
git remote add upstream https://github.com/meditationstuff/protocol_1.git   # once
git fetch upstream
git merge -X subtree=book upstream/master   # edits, new files and the regenerated index.html all go into book/
git push origin master                      # GitHub Pages redeploys on push
```

Do not run a plain `git merge upstream/master`: brand-new upstream files would land at the repo root instead of in `book/`. Because `book/` is never edited here, the merge should never conflict. If it does, something in `book/` was changed locally. Take upstream's version (`git checkout --theirs book/<file>`).

## Building and styling

Nothing to build for a sync: upstream commits the generated `book/index.html` (pandoc of the chapters, glued to `header.html` by `m.sh`). The Pages workflow runs `site/build.py`, which copies `book/` into `_site/` and changes only the published `index.html`:

1. strips the PayPal Donate button (`<div class="paypal-button">…</div>`); the build fails loudly if upstream changes that markup, so update the regex;
2. inlines `site/theme.css` after the book's own styles;
3. adds the top bar (`#mirror-bar`: title, Quick start, Contents). The book's own dark/light button is docked into it by the theme.

To restyle, edit `site/theme.css` only. Preview with `python3 site/build.py`, then open `_site/index.html`. The theme's rules: a single accent colour used only for hover/focus and the reading-progress line; links in text colour with a soft underline; section numbers (the `<span id>` at the start of each `h1`) shown as small "§" labels. Every section of the book is an `h1` (about 1,350 of them), so `h1` is styled as a section heading, not a page title.

## Heads-up

Upstream's `header.html` (and so the published page) still embeds the original author's Google Tag Manager ID, so visits to this mirror report to their analytics.
