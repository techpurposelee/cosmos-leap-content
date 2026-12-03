#!/usr/bin/env python3 -I
"""Cross-check: every public catalogue code must exist in the Cosmos Leap Registry (read-only, stdlib only).
Usage: python3 -I tools/check_registry.py [path-to-Registry.xlsx]  (default: newest in the CL Dest 01_REGISTRY folder)
Also fails when a card status in content/cards.json differs from the Registry (KZ, 02-12-26): it runs
tools/sync_status.py --check with the system python3 (not isolated, because that needs openpyxl)."""
import glob, json, os, pathlib, re, subprocess, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
DEFAULT = os.path.expanduser("~/Claude/Projects/os CL Dest Cosmos Leap OS (7 June 2026)/01_REGISTRY/Cosmos_Leap_Registry_v*.xlsx")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else max(glob.glob(DEFAULT), key=os.path.getmtime)
    z = zipfile.ZipFile(path)
    text = " ".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist() if n.startswith("xl/") and n.endswith(".xml"))
    items = json.loads((ROOT / "content/catalogue.json").read_text(encoding="utf-8"))["items"]
    items += [i for i in json.loads((ROOT / "content/extra_items.json").read_text(encoding="utf-8"))["items"] if i.get("code")]
    missing = [i["code"] for i in items if not re.search(r"(?<![\w-])" + re.escape(i["code"]) + r"(?![\w])", text)]
    print(os.path.basename(path), "| public codes", len(items), "| missing in Registry:", missing or "none")
    status = subprocess.run(["python3", str(ROOT / "tools/sync_status.py"), "--check", path]).returncode
    return 1 if missing or status else 0


if __name__ == "__main__":
    sys.exit(main())
