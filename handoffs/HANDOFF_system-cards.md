# Handoff: system cards on every KZ site (v1.0, 02-12-26)

For the leapcode.consulting, Purposelee and Scalewards site sessions. kamranzahid.me already has them (server-rendered,
theme `inc/system-cards.php`), so use it as the worked example.

**Decision (KZ, 02-12-26):** one card for every operating system, framework and model, fed from this repo so no site
redesigns it. Each site changes only colours, corners and font through 5 CSS custom properties. KZ approved this repo
as a PUBLIC GitHub repo for GitHub Pages (02-12-26). It holds only public catalogue text. The push needs KZ's "deploy".

## What the feed now carries (schema 1, new fields per `catalogue[]` item)
`status` (Live / In Build / Concept, from the Registry) · `story` (2–3 lines) · `story_status` (`draft` until KZ
approves) · `cover` (`covers/<code>.svg`, or `.webp` when hand-made) · `accent` (Registry colour). Contract:
`public/card-spec.md`.

## Tasks for each site
1. Read `public/card-spec.md`. Field order, status icons and colours are fixed; never show status by colour alone.
2. Either render the card on the server from `feed.json` using the markup in the spec, or drop in the web component:
   `<link rel="stylesheet" href="cl-card.css"><script type="module" src="cl-card.js"></script>`
   `<cl-system-card code="OS-006" feed="…/feed.json"></cl-system-card>`. Demo: `public/card-demo.html`.
3. Bundle `public/covers/` into the site; never hot-link.
4. Theme it through `--cl-accent`, `--cl-ink`, `--cl-surface`, `--cl-radius`, `--cl-font` only.
5. Show `story` only when `story_status` is `approved` (fallback: `what_it_does`). Use the web component's `drafts`
   attribute on staging only.
6. Apply the site's own voice rules on top. kamranzahid.me, for example, drops feed text containing growth multiples,
   "Leap" names or "-lee" names, and falls back to its own post text. LeapCode keeps those names.

## Keeping it current (this repo)
```
python3 tools/sync_status.py        # status + accent from the live Registry (needs openpyxl, so no -I)
python3 -I tools/build_covers.py    # covers, each under 6 KB
python3 -I tools/build_feed.py      # merges cards.json into public/feed.json
python3 -I tools/check_registry.py  # fails on a missing code OR a status that differs from the Registry
```
Stories live in `content/cards.json`. Write them only from Registry text and `what_it_does`, with no new claims or
numbers. KZ flips `story_status` to `approved`.

**Checks:** every card shows icon + word for status; covers load from the site's own domain; no layout change at
390/820/1440; the site's voice and exclusion scans pass.
