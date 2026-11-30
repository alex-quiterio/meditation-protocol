# CLAUDE.md

## What this repo is

A standalone copy (no longer a GitHub fork) of the meditation book **"Meditation from Cold Start to Complete Mastery"** by meditationstuff. The upstream source of truth is:

**https://github.com/meditationstuff/protocol_1** (branch `master`, published by its author at https://meditationbook.page)

This repo exists to publish a mirror on GitHub Pages: https://alex-quiterio.github.io/meditation-protocol/, deployed by `.github/workflows/pages.yml` on every push to `master`.

## Syncing with upstream

Because this is not a fork, GitHub will not offer "Sync fork". To pull in the author's latest changes, pull from the upstream repo explicitly:

```sh
git remote add upstream https://github.com/meditationstuff/protocol_1.git   # once
git fetch upstream
git merge upstream/master             # brings in the author's commits on top of ours
git push origin master                 # GitHub Pages redeploys on push
```

This repo carries only three things of its own on top of upstream: `README.md` (ours replaces the author's one-line README), this `CLAUDE.md`, and `.github/workflows/pages.yml`. Everything else must stay identical to upstream. If the merge conflicts, it will be on `README.md`: keep ours (`git checkout --ours README.md && git add README.md`) and finish the merge. Never edit the book's content here; changes belong upstream.

## Building

Nothing to build for a sync: upstream commits the generated `index.html` (pandoc of the `*.md` chapters, glued to `header.html` by `m.sh`). The Pages workflow publishes that file as-is, except that it strips the PayPal Donate button (`<div class="paypal-button">…</div>`). That happens at deploy time, so `index.html` and `header.html` stay identical to upstream and never conflict. If upstream changes the button's markup, the workflow fails loudly; update its regex. Only run `./m.sh` (needs a local `./pandoc`) when editing the Markdown here, and commit the regenerated `index.html` with it.

## Heads-up

`header.html` (and so `index.html`) still embeds the original author's Google Tag Manager ID, so visits to this mirror report to their analytics.
