#!/usr/bin/env python3
"""Perturbation tests for POC 07 - the scene file is the source.

Run: python3 tests/test_perturbation.py  (exit 0 = all checks pass)

1. Perturbation: lowering E3's appeal reading in a copy of the scene
   (0.81 -> 0.50) must move E3 from CONFIRMED_ON_APPEAL to
   ESCALATED_TO_HUMAN and raise the escalation count. If outcomes were
   typed in anywhere, they would not move.
2. Count: adding a ninth item must make the inventory carry 9 rows.
3. Log cross-check: marking E6 as logged must clear the visual-only
   flag list - the mismatch is computed, not asserted.
"""
import copy
import sys
from pathlib import Path

NB = Path(__file__).resolve().parents[1]
REPO = NB.parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(NB / "poc"))
import layers

fails = []
scene = layers.load_scene(NB / "data" / "scenes.json")

_, rows_base, s_base = layers.run_layers(scene)
base = {r["item"]: r["appeal"] for r in rows_base}
print("base appeals:", {k: v for k, v in base.items() if "APPEAL" in v or "ESCALATED" in v},
      "escalated:", s_base["escalated"])
if base.get("E3") != "CONFIRMED_ON_APPEAL" or s_base["escalated"] != 1:
    fails.append("base run changed: E3 appeal outcome or escalation count")

perturbed = copy.deepcopy(scene)
for it in perturbed["items"]:
    if it["item_id"] == "E3":
        it["appeal_confidence"] = 0.50
_, rows_p, s_p = layers.run_layers(perturbed)
pert = {r["item"]: r["appeal"] for r in rows_p}
print("perturbed E3:", pert.get("E3"), "escalated:", s_p["escalated"])
if pert.get("E3") != "ESCALATED_TO_HUMAN" or s_p["escalated"] != 2:
    fails.append("lowering an appeal reading does not escalate - the scene file is not the source")

nine = copy.deepcopy(scene)
nine["items"].append({"item_id": "E10", "label": "second intake tray", "shelf": "shelf-c",
                      "item_class": "container", "relations": ["ON shelf-c"],
                      "conf_semantic": 0.9, "conf_instance": 0.9,
                      "appeal_confidence": None, "in_log": True})
nine["log_entries"].append("E10")
_, rows_nine, _ = layers.run_layers(nine)
print("nine-item run rows:", len(rows_nine))
if len(rows_nine) != 9:
    fails.append("adding an item does not change the inventory count")

logged = copy.deepcopy(scene)
logged["log_entries"].append("E6")
_, _, s_logged = layers.run_layers(logged)
print("visual-only after logging E6:", s_logged["visual_only"])
if s_logged["visual_only"] != []:
    fails.append("the log cross-check is not computed from the scene + log data")

# 4. G8 guard: deleting a learner-editable field names the field, not a raw KeyError.
broken = copy.deepcopy(scene)
del broken["items"][2]["appeal_confidence"]
try:
    layers.run_layers(broken)
    fails.append("a scene with a deleted field ran without complaint")
except ValueError as e:
    print("deleted field ->", e)
    if "appeal_confidence" not in str(e):
        fails.append("the missing-field message does not name the field")
except KeyError:
    fails.append("a deleted field still raises a raw KeyError (G8)")

if fails:
    print("FAIL:", *fails, sep="\n  ")
    sys.exit(1)
print("PASS: appeal perturbation escalates; item count computed; log cross-check computed; "
      "missing fields named")
