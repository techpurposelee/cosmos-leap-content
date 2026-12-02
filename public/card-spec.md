# System card: field and layout contract v1.0 (KZ, 02-12-26)

One card for every operating system, framework and model, on every KZ site (leapcode.consulting, Purposelee,
Scalewards, kamranzahid.me). Sites change the look only through the five CSS custom properties below; the fields,
their order and the status language are fixed here. Data: `feed.json` → `catalogue[]`.

## Fields, top to bottom

| # | Part | Feed field | Rule |
|---|---|---|---|
| 1 | Cover | `cover` (path next to feed.json) | 16:9. `covers/<code>.webp` if a hand-made one exists, else the generated `covers/<code>.svg`. Decorative: `alt=""`. Sites bundle the covers; never hot-link. |
| 2 | Status (top right, over the cover) | `status` | Icon + word, colour on the icon only, never colour alone. |
| 3 | Kind | `kind` | `operating_system` → **OS** · `framework` → **Framework** · `model` → **Model** |
| 4 | Name (heading, links to the page) | `name`, `url` | As written in the feed (keep ™). |
| 5 | Story | `story` | 2–3 lines: problem → what it does → result. Show it while `story_status` is `draft` only on staging; live sites show it once KZ sets `approved`. Fallback: `what_it_does`. |
| 6 | Building blocks | `building_blocks` | "120 building blocks"; "1 building block"; hide the line when null. |

## Status language (Registry 20_Colour_Philosophy R11, the {ps} register)

| Status | Icon | Colour (icon only) |
|---|---|---|
| Live | ● | `#1B4332` |
| In Build | ◐ | `#40916C` |
| Concept | ○ | `#28518C` |

Status never borrows a viewport (brand) colour, and a brand colour never signals status (P6).

## Markup (server-side renders and the web component output the same)

```html
<article class="cl-card" data-code="OS-006" data-status="live">
  <div class="cl-card__cover"><img src="covers/OS-006.svg" alt="" width="640" height="360" loading="lazy"></div>
  <p class="cl-card__status"><span class="cl-card__mark" aria-hidden="true">●</span> Live</p>
  <p class="cl-card__kind">OS</p>
  <h3 class="cl-card__name"><a href="…">321 Leap OS™</a></h3>
  <p class="cl-card__story">…</p>
  <p class="cl-card__blocks">120 building blocks</p>
</article>
```

The whole card is clickable through the name link (stretched link); there is only one link per card. The heading level
may change to fit the page outline.

## Theming: five custom properties

| Property | Meaning | Default |
|---|---|---|
| `--cl-accent` | edge and hover colour | the item's `accent` |
| `--cl-ink` | text | `#111` |
| `--cl-surface` | card background | `#fff` |
| `--cl-radius` | corner radius | `0` |
| `--cl-font` | font stack | `inherit` |

## Drop-in web component (sites without a server render)

```html
<link rel="stylesheet" href="cl-card.css">
<script type="module" src="cl-card.js"></script>
<cl-system-card code="OS-006" feed="https://<pages-host>/feed.json"></cl-system-card>
```

It renders the same markup in light DOM, using text nodes only (no HTML from the feed). One fetch per page, shared by
every card. If the feed or code is missing, the element stays empty.

## Source of each field

`status`, `accent`: Registry, `tools/sync_status.py` (build fails on a mismatch: `tools/check_registry.py`).
`story`, `story_status`: hand-written in `content/cards.json`, only from Registry text and `what_it_does`.
`cover`: `tools/build_covers.py`. Everything else: `content/catalogue.json`.
