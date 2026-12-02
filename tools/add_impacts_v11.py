"""One-off (KZ, 02-12-26): add v1.1 `impacts` (2-3 bullets, no system name) and `flow` (cover scene data) to
content/cards.json. Every fact is taken from the item's what_it_does line or its Registry row (Domain, What Problem
It Solves, Steps / Phases). Drafted by Claude 02-12-26; story_status stays "draft" until KZ approves.
Run: python3 -I tools/add_impacts_v11.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = {
 "OS-006": (["Sets up how the company is built before it grows", "Moves it through Setup, Pilot, Standardize and Optimize", "Prepares the company for the scale stage"], ["Founder's company", "Current setup"], ["Setup", "Pilot", "Standardize", "Optimize"], ["Company architecture", "Ready to scale"], "Entry gate · then F-004"),
 "OS-011": (["Watches your brand, market and competitors in one place", "Flags threats, sentiment shifts and audience-language drift", "Gives a quarterly brand-health review"], ["Brand mentions", "Competitors"], ["Monitor", "Compare", "Detect", "Review"], ["Threat alerts", "Brand-health review"], ""),
 "OS-003": (["Builds positioning from the founder's own story", "Gives the brand a voice and design that sound like you"], ["Founder story", "Discovery brief"], ["Story", "Positioning", "Voice", "Design"], ["Positioning", "Voice + design"], "Uses M-017 · M-001"),
 "OS-018": (["Runs the whole service on 1 repeatable path", "Takes each client from first intake to proof the work landed"], ["Client intake"], ["Intake", "Deliver", "Evidence"], ["Proof of results"], ""),
 "OS-012": (["Turns what your experts know into courses", "Gives the team training it can take"], ["Expert know-how"], ["Capture", "Course design", "Production"], ["Courses", "Team training"], ""),
 "OS-013": (["Plans your tools, systems and written procedures together", "Runs the digital side of the company by routine", "Keeps the tech stack governed by written procedures"], ["Tools", "Systems"], ["Plan", "Document", "Govern", "Routine"], ["SOPs", "Steady operations"], ""),
 "OS-005": (["Shapes an offer a customer can say yes to", "Builds the funnel that leads to the first sale"], ["Offer idea", "Audience"], ["Offer", "Funnel", "First sale"], ["Clear offer", "First sale"], "Uses M-012"),
 "OS-002": (["Turns your story into planned, written content", "Reuses each piece across channels", "Keeps marketing moving without relying on 1 person"], ["Your story"], ["Plan", "Write", "Distribute", "Reuse"], ["Planned content", "Distribution"], "Runs M-003 · M-016"),
 "OS-008": (["Turns plans into weekly sprints", "Gives every piece of work a named owner", "Moves work out of meetings and into delivery"], ["Plans", "Strategy"], ["Plan", "Sprint", "Owner", "Deliver"], ["Work landed", "Sprint evidence"], "Takes F-023 tasks"),
 "OS-009": (["Sets prices from what customers will pay and value", "Builds tiers and frames the value clearly", "Tests every price against 5 ethical gates"], ["Willingness to pay", "Customer value"], ["Calibrate", "Tier", "Frame", "Audit"], ["Price tiers", "Halal check"], "Uses M-004 · F-005"),
 "OS-014": (["Picks the right tool for each job", "Rolls tools out in steps your team can follow", "Sets tools up ready for AI agents"], ["Job to do", "Tool options"], ["Pick", "Design", "Roll out"], ["Rollout plan", "Team adoption"], "Uses F-016"),
 "OS-007": (["Grows a company that already runs on systems", "Scales revenue, distribution, team and brand", "Picks up where the foundation stages finish"], ["Graduated company"], ["Revenue", "Distribution", "Team", "Brand"], ["Scaled company"], "After OS-006 · gate F-004"),
 "OS-010": (["Turns books, notes and know-how into frameworks", "Makes your know-how usable by other people"], ["Books", "Notes"], ["Read", "Extract", "Synthesize", "Frame"], ["Frameworks"], ""),
 "F-011": (["Builds a brand strategy in 13 fixed steps", "Moves from foundation to positioning, identity and expression", "Draws on 9 source frameworks"], ["Discovery brief", "9 sources"], ["Foundation", "Positioning", "Identity", "Expression"], ["Brand story", "Naming scorecard"], "Uses M-017"),
 "F-005": (["Tests every price against 5 ethical gates", "Checks Riba first, a gate nothing overrides", "Gives a pass, fail or escalate verdict"], ["Proposed price"], ["Riba", "Gharar", "Adl", "Ihtikar", "Tayyab"], ["Pass / fail", "Escalate"], "Inside OS-009"),
 "F-024": (["Reads a company through 4 balanced viewports", "Stops one area growing at another's cost", "Covers people, capacity, finance and process"], ["Organisation", "Plan"], ["Legacy", "Evolution", "Abundance", "Process"], ["Balanced view"], ""),
 "F-027": (["Maps the path from first awareness to community", "Keeps the stages in order, each built on the last"], ["First awareness"], ["Awareness", "Learning", "Action", "Community"], ["Shared action"], ""),
 "F-009": (["Scores things with many parts, such as a company", "Stops one strong area hiding a weak one", "Weights facets into one composite with a floor"], ["Facets", "Evidence"], ["Facets", "Clusters", "Weights", "Composite", "Override"], ["Composite score"], "Fed by F-010 · M-007"),
 "F-006": (["Tests a claim in 11 steps before you repeat it", "Traces each claim to its origin and checks sources", "Gives a verdict with its chain of reasoning"], ["A claim"], ["Decompose", "Investigate", "Trace", "Verdict", "Explain"], ["Verdict", "Fact-check card"], ""),
 "F-026": (["Shows how 1 person handles work in 4 gears", "Moves work through capture, plan, do and review"], ["Incoming work"], ["Capture", "Plan", "Do", "Review"], ["Finished work"], ""),
 "F-004": (["Checks 5 areas before a company moves to scale", "Covers finance, brand, operations, founder health and Maqasid", "Stops one weak area hiding behind a strong total"], ["Foundation graduate"], ["Financial", "Brand", "Operations", "Founder health", "Maqasid"], ["Scale readiness"], "Gate OS-006 → OS-007"),
 "F-010": (["Uses results from other tests you have taken", "Adds them as inputs to facet scores", "Sharpens the starting picture"], ["Test results"], ["Catalog", "Map", "Apply"], ["Sharper baseline"], "Feeds F-009"),
 "F-012": (["Reads contracts and financing terms for Shariah exposure", "Flags Riba, Gharar and Maysir risks", "Flags exposure only; it issues no rulings"], ["Contracts", "Term sheets"], ["Intake", "Riba gate", "Maqasid filter", "Verdict"], ["Faith · Fiqh · Form"], ""),
 "F-025": (["Names the 7 stages a company matures through", "Sizes each kind of help to the stage"], ["Venture"], ["Setup", "Standardize", "Optimize", "Scale", "Integrate", "Ecosystem", "Transcend"], ["Stage-sized help"], ""),
 "F-023": (["Links every task to a strategic goal", "Breaks strategy into 5 levels, down to the task", "Ends busy work with no strategic purpose"], ["Strategic goal"], ["Objective", "KPI", "Program", "Project", "Task"], ["Traceable tasks"], "Feeds OS-008"),
 "F-016": (["Sets a tool up in 7 steps to fit your team", "Designs boards, dashboards and fields before rollout", "Checks what the tool can really do first"], ["Chosen tool"], ["Reconcile", "Boards", "OKR / KPI", "Dashboards", "Fields", "Portfolio", "PMO merge"], ["Tool instance"], "Inside OS-014"),
 "F-018": (["Takes an idea, offer or channel to evidence", "Turns missing customer proof into the next test", "Routes each venture to the right sister system"], ["Idea or offer"], ["Intake", "Fit check", "Modules", "Routing"], ["Evidence", "Next test"], ""),
 "F-031": (["Fixes your brand voice once", "Lets the tone shift by context, with set dials"], ["Brand"], ["Voice dimensions", "Tone dials"], ["Steady voice", "Context tone"], ""),
 "M-001": (["Links a brand's character to its sources and purpose", "Gives brand, content and pricing work one reference"], ["Archetype"], ["Archetype", "Operator sources", "Maqasid aim"], ["Mapping table"], "Used by OS-003 · OS-002 · OS-009"),
 "M-003": (["Turns 1 strong piece into many", "Feeds results back into the next piece", "Ends one-and-done content"], ["Pillar piece"], ["Create", "Extract", "Measure", "Double down", "Atomize", "Amplify", "Monetize", "Feed back"], ["Many pieces", "Feedback loop"], "Inside OS-002"),
 "M-012": (["Gives writers counted hooks, headlines and calls to action", "Sorts each by what it does for the reader", "Screens every item for ethical (Tayyab) persuasion"], ["Offer", "Audience"], ["Archetype", "Category", "Pick"], ["Hook", "Headline + CTA"], "Used by OS-002 · OS-005"),
 "M-007": (["Combines self-report with hard evidence per facet", "Weights your view by how well you read yourself"], ["Self-view", "Evidence"], ["Weigh", "Combine"], ["Composite score"], "Weights from M-008"),
 "M-016": (["Names every storytelling device in 8 classes", "Lets a writer pick a device on purpose", "Makes device use countable in audits"], ["Draft piece"], ["Category", "Form", "Pick"], ["Chosen device"], "Inside OS-002"),
 "M-008": (["Shows how closely your self-view matches the facts", "Asks 5 short questions, then checks after the audit", "Sets how much your self-rating counts"], ["5 questions"], ["Feedback", "Prediction", "Blind spots", "Reflection"], ["Calibration tier"], "Feeds M-007"),
 "M-010": (["Shows if you rate yourself high, low or about right", "Sorts the gap into 1 of 4 patterns"], ["Self-rating", "Evidence"], ["Gap", "Direction", "Magnitude"], ["1 of 4 patterns"], "Reads F-009 facets"),
 "M-017": (["Captures the founder's story and goals once", "Hands every later step the same starting brief", "Stops each system re-asking the founder"], ["Founder story", "Goals"], ["Capture", "Structure", "Hand off"], ["Discovery brief"], "Feeds F-011 · OS-003"),
 "M-009": (["Checks that the Desired Reality (Vision) is clear", "Tests if the jump from Now to Vision is realistic", "Sets targets on 4 horizons, quarter to 5 years"], ["Now", "Vision"], ["Now", "Where", "Horizon", "Reach check", "Floor check"], ["Calibrated target"], ""),
 "M-004": (["Finds the price band customers accept", "Marks the too-cheap and too-expensive edges", "Flags how confident each price reading is"], ["Customer answers"], ["Method", "Four bands", "Confidence"], ["Price band"], "Inside OS-009"),
}

p = ROOT / "content/cards.json"
data = json.loads(p.read_text())
items = data["items"]
assert set(D) == set(items), set(D) ^ set(items)
for code, (impacts, cin, steps, cout, sits) in D.items():
    assert 2 <= len(impacts) <= 3 and all(len(b.split()) <= 12 for b in impacts), code
    items[code]["impacts"] = impacts
    items[code]["flow"] = {"in": cin, "steps": steps, "out": cout, "sits": sits}
    items[code]["story_sources"] = items[code].get("story_sources", "") + " · v1.1 impacts + flow from what_it_does and Registry Domain/Problem/Steps (Claude 02-12-26; KZ to approve)"
p.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
print("ok", len(D))
