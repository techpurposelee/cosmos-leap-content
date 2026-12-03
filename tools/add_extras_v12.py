"""One-off (KZ, 03-12-26: "proceed with your recommendations"): add 9 more kamranzahid.me-only systems to
content/extra_items.json and draft their card fields (impacts + flow) in content/cards.json.
Facts only from the site seed (seed/systems/*.md: one_line, problem_it_solves, lifecycle) and the live Registry v6.54
(Status, Steps / Phases, Inputs From). story_status stays "draft": bullets show on sites only after KZ approves.
Skipped: growth-readiness-score and operational-effectiveness-score (no status in seed or Registry; ask KZ).
Run: python3 -I tools/add_extras_v12.py   then sync_status.py, build_covers_v2.py, build_feed.py, check_registry.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEUTRAL = "#1E170D"
SRC = "kamranzahid.me seed one_line + problem_it_solves, Registry v6.54 Steps/Phases (Claude 03-12-26; KZ to approve)"

# code, slug, kind, name, what_it_does (seed one_line), status, impacts, flow(in, steps, out, sits)
D = [
 ("M-015", "adl-zone-scale", "model", "Adl Zone Scale",
  "Criterion-referenced 1–5 zone per role per cycle asking whether that role's dues were actually given, replacing a 1–10 band.", "Concept",
  ["Asks one question per role: were its dues given", "Places each role in 1 of 5 zones per cycle", "Replaces 1–10 bands that invite averaging"],
  (["Role dues", "Cycle evidence"], ["Gate 1: due", "Gate 2: size", "Zone 1–5"], ["Zone per role"], "")),
 ("F-008", "colour-constitution-framework", "framework", "Colour Constitution Framework",
  "Seven-slot semantic colour architecture for visual identity; the slots are universal, each brand binds its own hex values.", "Live",
  ["Gives every shade a fixed meaning across 7 slots", "Lets each brand bind its own hex values", "Ends decorative use with no meaning behind it"],
  (["Brand identity"], ["Primary", "Action", "Growth", "Anchor", "Energy", "Insight", "Ground"], ["Semantic palette"], "")),
 ("F-033", "niyyah-re-examination-gate", "framework", "Niyyah Re-examination Gate",
  "At every phase transition, compares the venture's current state with the founder's own intention charter so drift is named early.", "Concept",
  ["Compares the venture with the founder's intention charter", "Checks at every phase change, before the next phase", "Names drift early, on 5 axes"],
  (["Niyyah Charter", "Current state"], ["Charter", "Phase change", "5-axis diff", "Name drift"], ["Drift named"], "")),
 ("M-023", "knowledge-object-model", "model", "Knowledge Object Model",
  "Fixes knowledge-base object types, fields and the codes their labels bind to, so any system can read them.", "Concept",
  ["Fixes the object types and fields in your notes", "Binds each label to a shared code", "Lets any system read the same knowledge"],
  (["Notes and records"], ["Object types", "Fields", "Label codes"], ["Readable objects"], "")),
 ("F-002", "kit-then-merge-build-protocol", "framework", "Kit-then-Merge Build Protocol",
  "Build modular kits first, surface architectural calls, collect confirmations, then merge.", "Live",
  ["Builds modular kits before any integration", "Surfaces architecture calls and collects confirmations", "Ends monolith-first builds"],
  (["Build request"], ["Build kit", "Surface calls", "Confirm", "Merge"], ["Merged build"], "")),
 ("F-017", "growth-tree-standard", "framework", "Growth Tree Standard",
  "Criterion-referenced five-stage developmental scale, staged per dimension, domain and cycle, never per person, replacing numeric performance grading.", "Concept",
  ["Replaces number grades with 5 developmental stages", "Stages each dimension and cycle, never the person", "Separates capability from a person's worth"],
  (["Role evidence"], ["Seed", "Sprout", "Sapling", "Shade", "Seedbearer"], ["Stage per dimension"], "")),
 ("OS-017", "technology-adoption-learning-os", "operating_system", "Technology Adoption & Learning OS",
  "The human side of tool rollout: designation mapping, role-based learning paths, admin governance and an adoption scorecard.", "Concept",
  ["Maps who needs which tool by designation", "Gives each role its own learning path", "Measures real adoption, not just setup"],
  (["Rollout blueprint"], ["Designations", "Learning paths", "Governance", "Scorecard"], ["Adoption scorecard"], "After OS-014")),
 ("M-005", "stia-audit-model", "model", "STIA Audit Model",
  "Four-dimension quality gate (strategic, tactical, integrity, aesthetic); all four must pass before anything reaches a client.", "Live",
  ["Checks work on 4 dimensions before a client sees it", "Requires all 4 to pass to clear the gate", "Returns pass, revise or escalate per dimension"],
  (["Deliverable"], ["Strategic", "Tactical", "Integrity", "Aesthetic"], ["Cleared to ship"], "")),
 ("", "process-layers-model", "model", "Process Layers Model",
  "Altitudes at which work is defined — strategy, policy, workflow, SOP — applied to every function.", "Live",
  ["Defines work at 4 altitudes, from strategy to SOP", "Uses the same altitudes in every function", "Fixes a problem at the right altitude"],
  (["A function"], ["Strategy", "Policy", "Workflow", "SOP"], ["Right-level fix"], "Used by OS-008")),
]

ep, cp = ROOT / "content/extra_items.json", ROOT / "content/cards.json"
extra, cards = json.loads(ep.read_text()), json.loads(cp.read_text())
have = {i.get("code") or i["slug"] for i in extra["items"]}
for code, slug, kind, name, what, status, impacts, (fin, steps, fout, sits) in D:
    key = code or slug
    assert key not in have and key not in cards["items"], key
    assert 2 <= len(impacts) <= 3 and all(len(b.split()) <= 12 and name.lower() not in b.lower() for b in impacts), key
    assert len(steps) <= 8, key
    extra["items"].append({"code": code, "slug": slug, "kind": kind, "name": name, "icon": "", "building_blocks": None,
                           "what_it_does": what, "where_used": "", "works_with": [], "tags": [], "adapted_from": "", "url": ""})
    cards["items"][key] = {"status": status, "accent": NEUTRAL,
                           "accent_source": "neutral container tone" if code else "neutral; no Registry code (site lifecycle: live)",
                           "story": "", "story_status": "draft", "story_sources": SRC, "impacts": impacts,
                           "flow": {"in": fin, "steps": steps, "out": fout, "sits": sits}}
ep.write_text(json.dumps(extra, indent=1, ensure_ascii=False) + "\n")
cp.write_text(json.dumps(cards, indent=1, ensure_ascii=False) + "\n")
print("added", len(D))
