#!/usr/bin/env python3
"""Card fields from the live Cosmos Leap Registry (read only): status and accent colour for every public item.
Writes content/cards.json and keeps the hand-written fields (story, story_status, story_sources) untouched.
Run WITHOUT -I (it needs openpyxl): python3 tools/sync_status.py [path-to-Registry.xlsx]   (KZ, 02-12-26)
--check: change nothing; exit 1 when any card status differs from the Registry (check_registry.py calls this).

Status = the entity's Status column in 02_Operating_Systems / 03_Models / 04_Frameworks.
Accent = the Hex of the 12_Node_Sets row whose Registry ID is the item's code; items without their own node set
get the framework container tone (N · Unbound neutral, #1E170D)."""
import glob, json, os, pathlib, sys

import openpyxl

ROOT = pathlib.Path(__file__).resolve().parents[1]
DEFAULT = os.path.expanduser("~/Claude/Projects/os CL Dest Cosmos Leap OS (7 June 2026)/01_REGISTRY/Cosmos_Leap_Registry_v*.xlsx")
NEUTRAL = "#1E170D"
SHEETS = ("02_Operating_Systems", "03_Models", "04_Frameworks")


CHECK = "--check" in sys.argv
ARGS = [a for a in sys.argv[1:] if a != "--check"]


def registry_path():
    return ARGS[0] if ARGS else max(glob.glob(DEFAULT), key=os.path.getmtime)


def read_registry(path):
    """{code: status}, {code: accent hex} from the Registry, read only."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    status = {}
    for s in SHEETS:
        rows = list(wb[s].iter_rows(values_only=True))
        hdr = list(rows[1])
        st = hdr.index("Status")
        for r in rows[2:]:
            if r[0]:
                status[str(r[0]).strip()] = str(r[st] or "").strip()
    rows = list(wb["12_Node_Sets"].iter_rows(values_only=True))
    hdr = list(rows[1])
    rid, hexc = hdr.index("Registry ID"), hdr.index("Hex")
    accent = {}
    for r in rows[2:]:
        code = str(r[rid] or "").strip()
        if code and code not in accent and str(r[hexc] or "").startswith("#"):
            accent[code] = str(r[hexc]).strip()
    wb.close()
    return status, accent


def main():
    path = registry_path()
    status, accent = read_registry(path)
    items = json.loads((ROOT / "content/catalogue.json").read_text(encoding="utf-8"))["items"]
    items += [i for i in json.loads((ROOT / "content/extra_items.json").read_text(encoding="utf-8"))["items"] if i.get("code")]  # codeless extras keep their cards.json status
    cards_path = ROOT / "content/cards.json"
    cards = json.loads(cards_path.read_text(encoding="utf-8")) if cards_path.exists() else {"items": {}}
    if CHECK:
        bad = [(i["code"], cards["items"].get(i["code"], {}).get("status"), status.get(i["code"])) for i in items
               if cards["items"].get(i["code"], {}).get("status") != status.get(i["code"])]
        print(os.path.basename(path), "| card status mismatches (code, card, Registry):", bad or "none")
        return 1 if bad else 0
    for i in items:
        c = cards["items"].setdefault(i["code"], {})
        c["status"] = status.get(i["code"], "")
        c["accent"] = accent.get(i["code"], NEUTRAL)
        c["accent_source"] = "12_Node_Sets" if i["code"] in accent else "neutral container tone"
        c.setdefault("story", "")
        c.setdefault("story_status", "draft")
        c.setdefault("story_sources", "")
    cards["registry"] = os.path.basename(path)
    cards_path.write_text(json.dumps(cards, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    by = {}
    for i in items:
        by[cards["items"][i["code"]]["status"]] = by.get(cards["items"][i["code"]]["status"], 0) + 1
    print(cards["registry"], "| statuses", by, "| own colour", sum(1 for i in items if i["code"] in accent), "of", len(items))


if __name__ == "__main__":
    sys.exit(main())
