#!/usr/bin/env python3 -I
"""Pull the public catalogue (operating systems, frameworks, models) from leapcode.consulting/frameworks/ into
content/catalogue.json. Only what the public page shows is kept: code, kind, name, icon, building blocks, what it
does, where it is used, works with, status tags, detail URL. Usage: python3 -I tools/sync_catalogue.py [html-file]"""
import json, pathlib, re, sys, urllib.request
from html.parser import HTMLParser

URL = "https://leapcode.consulting/frameworks/"
ROOT = pathlib.Path(__file__).resolve().parents[1]
KIND = {"os": "operating_system", "f": "framework", "m": "model"}


class Rows(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows, self.row, self.cell, self.label, self.href, self.depth = [], None, None, None, None, 0

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "tr" and re.match(r"^(os|f|m)-\d+", a.get("id", "")):
            self.row = {"id": a["id"], "cells": {}, "icon": "", "href": ""}
        elif self.row is not None and tag in ("td", "th"):
            self.cell, self.label = [], a.get("data-l", "") or a.get("class", "")
        elif self.row is not None and tag == "span" and "fw-ic" in a.get("class", ""):
            self.label_icon = True
        elif self.row is not None and tag == "a" and "fw-nm-a" in a.get("class", ""):
            self.row["href"] = a.get("href", "")
        if self.row is not None and tag == "span" and "fw-ic" in a.get("class", ""):
            self.row["_icon_next"] = True

    def handle_endtag(self, tag):
        if self.row is not None and tag in ("td", "th") and self.cell is not None:
            text = re.sub(r"\s+", " ", "".join(self.cell)).strip()
            self.row["cells"].setdefault(self.label, text)
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.rows.append(self.row)
            self.row = None

    def handle_data(self, data):
        if self.row is not None and self.row.pop("_icon_next", False) and data.strip():
            self.row["icon"] = data.strip()
        if self.cell is not None:
            self.cell.append(data)


def main():
    html = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8") if len(sys.argv) > 1 else urllib.request.urlopen(
        urllib.request.Request(URL, headers={"User-Agent": "cosmos-leap-content sync"}), timeout=30).read().decode("utf-8")
    p = Rows()
    p.feed(html)
    out = []
    for r in p.rows:
        c = r["cells"]
        prefix, num = re.match(r"^(os|f|m)-(\d+)", r["id"]).groups()
        name = c.get("Name", "")
        if r["icon"] and name.startswith(r["icon"]):
            name = name[len(r["icon"]):].strip()
        where = c.get("Where we use it", "")
        works = ""
        m = re.search(r"Works with: (.+)$", where)
        if m:
            works, where = m.group(1).strip(), where[: m.start()].strip()
        where = re.sub(r"\s*\S[^.]*→\s*$", "", where).strip()  # drop the trailing "… →" link label
        blocks = next((v for k, v in c.items() if "fw-bb" in k or (k == "" and re.fullmatch(r"\d+|None by design|—|-", v or ""))), "")
        credit = ""
        if ". " in name:  # "Name™. Brings together …" : the credit line sits in the name cell
            name, credit = name.split(". ", 1)
        tags = [t for t in ("In build", "Adapted", "In concept") if t in name or t in c.get("What it does", "")]
        for t in tags:
            name = name.replace(t, "").strip(" ·")
        out.append({
            "code": f"{prefix.upper()}-{int(num):03d}",
            "kind": KIND[prefix],
            "name": name,
            "icon": r["icon"],
            "building_blocks": int(blocks) if blocks.isdigit() else None,
            "what_it_does": c.get("What it does", ""),
            "where_used": where,
            "works_with": [w.strip() for w in works.split(",") if w.strip()],
            "tags": tags,
            "adapted_from": credit.strip(),
            "url": URL + r["href"] if r["href"] and not r["href"].startswith("http") else r["href"],
        })
    text = re.sub(r"<[^>]+>", " ", html)
    stated = {}
    for key, pat in (("operating_systems", r"(\d+\+?)\s*operating systems"), ("frameworks", r"(\d+\+?)\s*frameworks"),
                     ("models", r"(\d+\+?)\s*models"), ("building_blocks", r"(\d+\+?)\s*building blocks")):
        m = re.search(pat, text, re.I)
        stated[key] = m.group(1) if m else ""
    seen, uniq = set(), []
    for o in out:
        if o["code"] not in seen:
            seen.add(o["code"]); uniq.append(o)
    (ROOT / "content/catalogue.json").write_text(json.dumps({"source": URL, "stated": stated, "items": uniq}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    by = {k: sum(1 for o in uniq if o["kind"] == k) for k in KIND.values()}
    print("stated", stated, "| items", len(uniq), by, "blocks sum", sum(o["building_blocks"] or 0 for o in uniq))


if __name__ == "__main__":
    main()
