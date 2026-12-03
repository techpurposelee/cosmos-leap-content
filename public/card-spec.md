# System card: field and layout contract v1.1 (KZ, 02-12-26)

v1.1 (KZ feedback 02-12-26): impact bullets instead of a paragraph, never repeating the name; kind label moves to the
bottom right with a pictogram; building-blocks line gets a brick icon and a plain explanation; covers show the flow
(in → steps → out, and where it sits) instead of an abstract graph (`tools/build_covers_v2.py`).

One card for every operating system, framework and model, on every KZ site (leapcode.consulting, Purposelee,
Scalewards, kamranzahid.me). Sites change the look only through the five CSS custom properties below; the fields,
their order and the status language are fixed here. Data: `feed.json` → `catalogue[]`.

## Fields, top to bottom

| # | Part | Feed field | Rule |
|---|---|---|---|
| 1 | Cover | `cover` (path next to feed.json) | 16:9. `covers/<code>.webp` if a hand-made one exists, else the generated `covers/<code>.svg`. Decorative: `alt=""`. Sites bundle the covers; never hot-link. |
| 2 | Status (top right, over the cover) | `status` | Icon + word, colour on the icon only, never colour alone. |
| 3 | Name (heading, links to the page) | `name`, `url` | As written in the feed (keep ™). |
| 4 | Impacts | `impacts` | 2–3 bullets, each the result it creates; verb first, ≤ 12 words, never the system's name. Same draft/approved rule as `story`. Fallback: `story`, then `what_it_does`. |
| 5 | Building blocks (bottom left) | `building_blocks` | Brick pictogram + "120 building blocks"; hide when null. (v1.2: the "the parts it is built from" line was dropped, KZ 03-12-26.) |
| 6 | Kind (bottom right) | `kind` | Pictogram + word: `operating_system` → layers + **OS** · `framework` → frame + **Framework** · `model` → linked nodes + **Model**. Pictograms: `cl-card.js` ICON. Registry v6.54: {sk1}💽 Operating System · {sk2}🔲 Framework · {sk3}🖇️ Model (set {sk}🎴 System Kinds, KZ 03-12-26). |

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
  <h3 class="cl-card__name"><a href="…">321 Leap OS™</a></h3>
  <ul class="cl-card__impacts"><li>Sets up how the company is built before it grows</li>…</ul>
  <div class="cl-card__foot">
    <p class="cl-card__blocks"><svg class="cl-card__icon" aria-hidden="true">…bricks…</svg>
      <strong>120 building blocks</strong></p>
    <p class="cl-card__kind"><svg class="cl-card__icon" aria-hidden="true">…layers…</svg>OS</p>
  </div>
</article>
```

The whole card is clickable through the name link (stretched link); there is only one link per card. The heading level
may change to fit the page outline.

## Look v1.2 (KZ 03-12-26)
Light grey edges and rules (`--cl-line`, default #DAD5CC) so the text leads; rounded card (`--cl-radius`, default 16px); status and kind labels are pills.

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
