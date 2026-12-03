#!/usr/bin/env python3 -I
"""Build public/feed.json, the one file every site reads (kamranzahid.me, leapcode.consulting, Purposelee, Scalewards).
Counts follow the public-catalogue rule (KZ, 25 Nov 2026): only items described publicly are counted; the headline
figures are the ones the catalogue page states. Usage: python3 -I tools/build_feed.py
Card fields (KZ, 02-12-26; card-spec.md): status, story, story_status, cover and accent come from content/cards.json
(tools/sync_status.py + hand-written stories) and public/covers/ (tools/build_covers.py; a .webp beats the .svg)."""
import datetime, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
STATUSES = ("Live", "In Build", "Concept")


def main():
    cat = json.loads((ROOT / "content/catalogue.json").read_text(encoding="utf-8"))
    ven = json.loads((ROOT / "content/ventures.json").read_text(encoding="utf-8"))
    cards = json.loads((ROOT / "content/cards.json").read_text(encoding="utf-8"))["items"]
    items = []
    # extra_items.json: public on kamranzahid.me, not on the LeapCode page; codeless items key on slug (KZ, 03-12-26).
    for i in cat["items"] + json.loads((ROOT / "content/extra_items.json").read_text(encoding="utf-8"))["items"]:
        key = i.get("code") or i["slug"]
        c = cards.get(key)
        assert c and c.get("status") in STATUSES, f"{key}: card status missing or unknown (run tools/sync_status.py)"
        assert c.get("story_status") in ("draft", "approved"), f"{key}: story_status must be draft or approved"
        assert 2 <= len(c.get("impacts", [])) <= 3 and all(isinstance(b, str) and b for b in c["impacts"]), f"{key}: impacts must be 2-3 strings"
        webp = ROOT / "public/covers" / f"{key}.webp"
        svg = ROOT / "public/covers" / f"{key}.svg"
        assert webp.exists() or svg.exists(), f"{key}: no cover (run tools/build_covers.py)"
        cover = f"covers/{key}.webp" if webp.exists() else f"covers/{key}.svg"
        items.append({**i, "status": c["status"], "story": c.get("story", ""), "impacts": c.get("impacts", []), "story_status": c["story_status"], "cover": cover, "accent": c["accent"]})
    kinds = {"operating_systems": "operating_system", "frameworks": "framework", "models": "model"}
    counts = {k: {"count": sum(1 for i in items if i["kind"] == v), "display": cat["stated"].get(k, "")} for k, v in kinds.items()}
    counts["building_blocks"] = {"count": None, "display": cat["stated"].get("building_blocks", "")}
    feed = {
        "schema": 1,
        "card_spec": "card-spec.md",
        "generated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "rule": "public catalogue: only items described publicly are counted",
        "source": cat["source"],
        "counts": counts,
        "catalogue": items,
        "ventures": ven["items"],
    }
    (ROOT / "public").mkdir(exist_ok=True)
    (ROOT / "public/feed.json").write_text(json.dumps(feed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("feed.json:", {k: v["display"] or v["count"] for k, v in counts.items()}, "| items", len(items), "| ventures", len(ven["items"]))


if __name__ == "__main__":
    main()
