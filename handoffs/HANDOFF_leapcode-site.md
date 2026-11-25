# Handoff: leapcode.consulting reads the shared content feed (KZ, 25 Nov 2026)

For the LeapCode site session (`tlc - LeapCode Master/{fn82}📣Marketing/leapcode-site`).

**Decision (KZ, 25 Nov 2026):** one source for public facts, the repo `cosmos-leap-content`. Master = Cosmos Leap Registry (codes, names) + public copy. Delivery = public JSON feed. Counts = public-catalogue rule. Sites only add their design.

**What changes for this site.** Today `/frameworks/` is the source the feed is pulled FROM (`tools/sync_catalogue.py`). Target: the site's build reads `public/feed.json` instead of holding the copy in its own HTML, so an edit happens once in `content/catalogue.json`.

**Tasks**
1. Add a build step that reads `feed.json` (`catalogue[]`: code, kind, name, icon, building_blocks, what_it_does, where_used, works_with, tags, adapted_from, url) and renders the `/frameworks/` tables and the home/frameworks headline counts (`counts.*.display`).
2. Keep `<tr id="os-013">` style anchors and current URLs unchanged (other sites deep-link to them).
3. Until step 1 ships, keep `/frameworks/` as is; after it ships, edit copy in `cosmos-leap-content/content/catalogue.json` and stop running `sync_catalogue.py` against the live page.
4. Add Scalewards (feed `ventures[]`) wherever ventures are listed.

**Flag for KZ:** framework F-011's public name contains "11x", while rule C3 (MO Voice Template) bans growth multiples on every public surface. kamranzahid.me does not show the catalogue text for this reason. KZ to rule: rename F-011's public name, or confirm LeapCode is exempt.

**Checks:** the rendered counts equal `counts.*.display`; every code in the page exists in the feed; no layout change at 320/390/768/1440.
