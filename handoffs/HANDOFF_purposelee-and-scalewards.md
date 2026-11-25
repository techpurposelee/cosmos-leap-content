# Handoff: Purposelee and Scalewards sites read the shared content feed (KZ, 25 Nov 2026)

For the Purposelee site session and the Scalewards (scale.leapcode.consulting) session.

**Decision (KZ, 25 Nov 2026):** public facts come from `cosmos-leap-content/public/feed.json` (GitHub Pages once published). Sites only add their design layer.

**Tasks**
1. Wherever the site shows counts of operating systems, frameworks, models or building blocks, read `counts.*.display` from the feed (cache it; keep a bundled fallback copy so an outage never breaks a page).
2. Wherever it lists ventures, read `ventures[]` (slug, name, url, line). Scalewards' line and URL are in the feed.
3. Where it describes a framework, model or operating system, use the matching `catalogue[]` entry by `code` rather than local copy.
4. Respect each site's own voice rules: drop or adapt any catalogue wording that the site's rules ban (for example growth multiples).

**Checks:** displayed counts equal the feed; no hard-coded counts left (grep for the old numbers); fallback copy present.
