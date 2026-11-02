#!/usr/bin/env python3
"""Perturbation tests for POC 08 - the cases file is the source.

Run: python3 tests/test_perturbation.py  (exit 0 = all checks pass)

1. Budget: lowering max_turns to 2 must turn S1's SIGNAL completion
   into CAP_TURNS - the cap is enforced inside the loop, not asserted.
2. Stale gate: raising stale_after_days above S4's age must let S4 run
   (and complete) instead of being refused - the refusal is computed
   from the case data, not typed in.
3. AND gate: removing one required answer from S1's script must stop
   it completing - all fields AND the signal, never the signal alone.
"""
import copy
import sys
from pathlib import Path

NB = Path(__file__).resolve().parents[1]
REPO = NB.parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(NB / "poc"))
import navigator

fails = []
data = navigator.json.loads((NB / "data" / "cases.json").read_text(encoding="utf-8"))

_, rows = navigator.run_all(data)
base = {r["session"]: r["terminated_by"] for r in rows}
print("base exits:", base)
if base != {"S1": "SIGNAL", "S2": "CAP_TURNS", "S3": "HANDOFF_TO_HUMAN",
            "S4": "STALE_REQUEST_REFUSED"}:
    fails.append(f"base exits changed: {base}")

low = copy.deepcopy(data)
low["max_turns"] = 2
_, rows_low = navigator.run_all(low)
low_map = {r["session"]: r["terminated_by"] for r in rows_low}
print("max_turns=2 exits:", low_map)
if low_map.get("S1") != "CAP_TURNS":
    fails.append("lowering the budget does not cap S1 - the cap is not enforced in-loop")

fresh = copy.deepcopy(data)
fresh["stale_after_days"] = 90
_, rows_fresh = navigator.run_all(fresh)
fresh_map = {r["session"]: r["terminated_by"] for r in rows_fresh}
print("stale_after=90 exits:", fresh_map)
if fresh_map.get("S4") != "SIGNAL":
    fails.append("raising the stale limit does not un-refuse S4 - the gate is not computed")

short = copy.deepcopy(data)
for case in short["sessions"]:
    if case["session_id"] == "S1":
        case["script"] = case["script"][:2]  # housing_status never answered
_, rows_short = navigator.run_all(short)
short_map = {r["session"]: r["terminated_by"] for r in rows_short}
print("S1 missing a field:", short_map.get("S1"))
if short_map.get("S1") == "SIGNAL":
    fails.append("S1 completed without all required fields - the AND gate is not real")

if fails:
    print("FAIL:", *fails, sep="\n  ")
    sys.exit(1)
print("PASS: budget caps in-loop; stale gate computed; AND gate requires every field")
