#!/usr/bin/env python3 -I
"""Build public/feed.json, the one file every site reads (kamranzahid.me, leapcode.consulting, Purposelee, Scalewards).
Counts follow the public-catalogue rule (KZ, 25 Nov 2026): only items described publicly are counted; the headline
figures are the ones the catalogue page states. Usage: python3 -I tools/build_feed.py"""
import datetime, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main():
    cat = json.loads((ROOT / "content/catalogue.json").read_text(encoding="utf-8"))
    ven = json.loads((ROOT / "content/ventures.json").read_text(encoding="utf-8"))
    items = cat["items"]
    kinds = {"operating_systems": "operating_system", "frameworks": "framework", "models": "model"}
    counts = {k: {"count": sum(1 for i in items if i["kind"] == v), "display": cat["stated"].get(k, "")} for k, v in kinds.items()}
    counts["building_blocks"] = {"count": None, "display": cat["stated"].get("building_blocks", "")}
    feed = {
        "schema": 1,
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
