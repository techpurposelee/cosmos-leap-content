"""One-off (KZ, 03-12-26 21:30 PKT, "for the rest please go with your recommendations"): approve the 9 bullets from
add_extras_v12.py as written, and add growth-readiness-score + operational-effectiveness-score with status Live
(KZ took the recommendation "Live"). Their bullets are new drafts from the seed one_line/problem_it_solves: KZ to approve.
Run: python3 -I tools/add_extras_v12b.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEUTRAL = "#1E170D"
APPROVE = ["M-015", "F-008", "F-033", "M-023", "F-002", "F-017", "OS-017", "M-005", "process-layers-model"]
SRC = "kamranzahid.me seed one_line + problem_it_solves; status Live per KZ 03-12-26 (Claude 03-12-26; KZ to approve bullets)"
D = [
 ("growth-readiness-score", "Growth Readiness Score",
  "Baseline of how systemised each function is at engagement start, frozen and never re-based.",
  ["Records how systemised each function is at the start", "Freezes that baseline so it is never re-based", "Stops goalposts moving as the business grows"],
  (["Each function"], ["Assess", "Score", "Freeze"], ["Fixed baseline"], "Feeds OES")),
 ("operational-effectiveness-score", "Operational Effectiveness Score",
  "Quarterly scoreboard of improvement against the frozen GRS baseline, using the same functions and dimensions.",
  ["Scores improvement every quarter against a frozen baseline", "Uses the same functions and dimensions each time", "Gives progress claims a stable scoreboard"],
  (["GRS baseline", "Quarter results"], ["Re-score", "Compare", "Report"], ["Quarterly scoreboard"], "Reads GRS")),
]
ep, cp = ROOT / "content/extra_items.json", ROOT / "content/cards.json"
extra, cards = json.loads(ep.read_text()), json.loads(cp.read_text())
for k in APPROVE:
    assert cards["items"][k]["story_status"] == "draft", k
    cards["items"][k]["story_status"] = "approved"
    cards["items"][k]["story_sources"] = cards["items"][k]["story_sources"].replace("KZ to approve", "KZ approved 03-12-26")
for slug, name, what, impacts, (fin, steps, fout, sits) in D:
    assert slug not in cards["items"]
    assert all(len(b.split()) <= 12 and name.lower() not in b.lower() for b in impacts)
    extra["items"].append({"code": "", "slug": slug, "kind": "model", "name": name, "icon": "", "building_blocks": None,
                           "what_it_does": what, "where_used": "", "works_with": [], "tags": [], "adapted_from": "", "url": ""})
    cards["items"][slug] = {"status": "Live", "accent": NEUTRAL, "accent_source": "neutral; no Registry code (KZ: Live 03-12-26)",
                            "story": "", "story_status": "draft", "story_sources": SRC, "impacts": impacts,
                            "flow": {"in": fin, "steps": steps, "out": fout, "sits": sits}}
ep.write_text(json.dumps(extra, indent=1, ensure_ascii=False) + "\n")
cp.write_text(json.dumps(cards, indent=1, ensure_ascii=False) + "\n")
print("approved", len(APPROVE), "added", len(D))
