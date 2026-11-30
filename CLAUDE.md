# CLAUDE.md

## What this repo is

A standalone copy (no longer a GitHub fork) of the meditation book **"Meditation from Cold Start to Complete Mastery"** by meditationstuff, republished with our own reading theme. The upstream source of truth is:

**https://github.com/meditationstuff/protocol_1** (branch `master`, published by its author at https://meditationbook.page)

The mirror is served at https://alex-quiterio.github.io/meditation-protocol/, deployed by `.github/workflows/pages.yml` on every push to `master`.

## Layout

- `book/` is **upstream's content, never edited here**, just tidied into folders: `book/chapters/` (all the Markdown), `book/scripts/` (upstream's `m.sh`, `d.sh`, `number_toc.rb`), `book/misc/`, and at `book/`'s top only `index.html` (the generated book), `header.html` and upstream's one-line `README.md` (kept so its edits merge cleanly).
- Everything else is ours: `README.md`, this `CLAUDE.md`, `site/` (`build.py`, `theme.css`, `sync.py`), and `.github/workflows/pages.yml`.

Never edit file contents in `book/`: the book belongs upstream, and keeping the contents identical is what keeps syncing conflict-free. The scripts in `book/scripts/` are upstream's, kept for reference. They assume upstream's flat layout, so they won't run from here, and they don't need to, since upstream commits `index.html` prebuilt.

## Syncing with upstream

Because this is not a fork, GitHub will not offer "Sync fork". To pull in the author's latest changes from https://github.com/meditationstuff/protocol_1:

```sh
python3 site/sync.py   # needs a clean working tree
git push origin master # GitHub Pages redeploys on push
```

`sync.py` fetches upstream (adding the `upstream` remote if missing), merges with `git merge -X subtree=book upstream/master` so every change lands inside `book/`, and Git follows our renames, so edits reach the files in `book/chapters/` and `book/scripts/`. Brand-new upstream files arrive at `book/`'s top level, so `sync.py` files them (`.md` into `chapters/`, `.sh`/`.rb` into `scripts/`) in a follow-up commit. Never run a plain `git merge upstream/master`: it would spill upstream's files into the repo root. If the merge ever conflicts, something in `book/` was edited locally. Take upstream's side (`git checkout --theirs book/<file>`).

## Building and styling

Nothing to build for a sync: upstream commits the generated `book/index.html` (pandoc of the chapters, glued to `header.html` by `m.sh`). The Pages workflow runs `site/build.py`, which copies `book/` into `_site/` (minus `scripts/` and upstream's README) and changes only the published `index.html`:

1. strips the PayPal Donate button (`<div class="paypal-button">…</div>`); the build fails loudly if upstream changes that markup, so update the regex;
2. inlines `site/theme.css` after the book's own styles;
3. adds the top bar (`#mirror-bar`: title, Quick start, Contents). The book's own dark/light button is docked into it by the theme.

To restyle, edit `site/theme.css` only. Preview with `python3 site/build.py`, then open `_site/index.html`. The theme's rules: a single accent colour used only for hover/focus and the reading-progress line; links in text colour with a soft underline; section numbers (the `<span id>` at the start of each `h1`) shown as small "§" labels. Every section of the book is an `h1` (about 1,350 of them), so `h1` is styled as a section heading, not a page title.

## Heads-up

Upstream's `header.html` (and so the published page) still embeds the original author's Google Tag Manager ID, so visits to this mirror report to their analytics.
