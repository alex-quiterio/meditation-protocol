# Meditation Protocol

**Read it here → https://alex-quiterio.github.io/meditation-protocol/**

A mirror of *Meditation from Cold Start to Complete Mastery: a Manual of Global Wayfinding Meditation*, a free, living, book-length meditation manual by **meditationstuff**, republished with a calmer, modern reading layout. The whole book is one long page: use **Contents** in the top bar, or save it for offline reading with Cmd/Ctrl+S.

## Credit

All the writing is the author's. The original lives at:

- Book: https://meditationbook.page
- Source: https://github.com/meditationstuff/protocol_1
- Author's blog: https://meditationstuff.wordpress.com

If the book helps you, support the author through the original site, https://meditationbook.page. Corrections and suggestions belong upstream, not here.

## Layout

```
book/                        the book, exactly as upstream has it (chapters, scripts, generated index.html)
site/build.py                assembles the published page from book/index.html
site/theme.css               our reading theme
.github/workflows/pages.yml  builds and deploys to GitHub Pages on every push to master
```

The published page is upstream's `book/index.html` with three changes made at deploy time: our theme is inlined, a slim top bar is added (title, Quick start, Contents), and the Donate button is left out. Preview locally with `python3 site/build.py`, then open `_site/index.html`.

## Syncing with the author's latest version

```sh
git remote add upstream https://github.com/meditationstuff/protocol_1.git   # once
git fetch upstream
git merge -X subtree=book upstream/master   # lands upstream's changes inside book/
git push                                    # redeploys the site
```

See [CLAUDE.md](CLAUDE.md) for details.
