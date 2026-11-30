# Meditation Protocol

**Read it here → https://alex-quiterio.github.io/meditation-protocol/**

A mirror of *Meditation from Cold Start to Complete Mastery: a Manual of Global Wayfinding Meditation*, a free, living, book-length meditation manual by **meditationstuff**. The whole book is one long static page: open it, use the table of contents, or save it locally with Cmd/Ctrl+S.

## Credit

All the writing is the author's. The original lives at:

- Book: https://meditationbook.page
- Source: https://github.com/meditationstuff/protocol_1
- Author's blog: https://meditationstuff.wordpress.com

If the book helps you, support the author through the Donate button at the top of the page. Corrections and suggestions belong upstream, not here.

## About this mirror

This repo is a standalone copy kept in sync with the upstream source and published with GitHub Pages straight from `master`. Nothing is built here: upstream commits the generated `index.html` (the Markdown chapters run through pandoc by `m.sh`), and Pages serves it as-is.

To pull in the author's latest changes:

```sh
git remote add upstream https://github.com/meditationstuff/protocol_1.git   # once
git fetch upstream && git merge upstream/master && git push
```

See [CLAUDE.md](CLAUDE.md) for details.
