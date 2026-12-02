# cosmos-leap-content

One source for the public facts every KZ site shows: the catalogue of operating systems, frameworks and models (name, code, icon, building blocks, what it does, where it is used, works with), the headline counts, and the ventures. The websites (kamranzahid.me, leapcode.consulting, Purposelee, Scalewards) only add their own design layer on top. Decided by KZ, 25 Nov 2026: Registry + public copy is the master, delivered as a public JSON feed, counted by the public-catalogue rule.

## Where each fact comes from
| Fact | Master | Here |
|---|---|---|
| Codes, kinds, names | Cosmos Leap Registry (`os CL Dest …/01_REGISTRY`) | checked by `tools/check_registry.py` |
| Public copy, icons, building blocks, counts | the catalogue page on leapcode.consulting/frameworks/ | `content/catalogue.json` (`tools/sync_catalogue.py`) |
| Ventures | edited here | `content/ventures.json` |

Only public facts live in this repo. Internal Registry rows (held, internal or client-linked) never enter it.

## Update
```
python3 -I tools/sync_catalogue.py      # pull the live catalogue
python3 -I tools/check_registry.py      # every public code exists in the Registry
python3 tools/sync_status.py            # card status + colour from the Registry (needs openpyxl, no -I)
python3 -I tools/build_covers.py        # card covers, public/covers/
python3 -I tools/build_feed.py          # write public/feed.json
```
Commit and push; GitHub Pages serves `public/feed.json`. Sites cache it (kamranzahid.me: 6 hours) and keep a bundled copy as a fallback, so a feed outage never breaks a page.

## Feed shape (schema 1)
`counts.{operating_systems,frameworks,models}.{count,display}`, `counts.building_blocks.display`, `catalogue[]`, `ventures[]`, `generated`, `rule`, `source`.

## System cards (KZ, 02-12-26)
Every catalogue item also carries `status`, `story`, `story_status`, `cover` and `accent` (from `content/cards.json` and `public/covers/`). Contract: `public/card-spec.md`. Drop-in: `public/cl-card.js` + `cl-card.css`. Handoff: `handoffs/HANDOFF_system-cards.md`.
