#!/usr/bin/env python3
"""Perturbation tests for POC 12 - the letter file is the source.
1. Removing a required field from a complete letter must hold it.
2. Changing a CORRECT decision to CONFIRM must keep the original specialty.
3. A held letter must propose no slot.
"""
import copy, sys, json
from pathlib import Path
NB = Path(__file__).resolve().parents[1]; REPO = NB.parents[1]
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(NB / "poc"))
import intake
fails = []
data = json.loads((NB / "data" / "letters.json").read_text(encoding="utf-8"))
_, rows = intake.run_intake(data)
base = {r["letter"]: r for r in rows}
print("base statuses:", {k: v["final_status"] for k, v in base.items()})
p = copy.deepcopy(data); p["letters"][0]["fields"]["requested_action"] = None
_, rows_p = intake.run_intake(p)
pert = {r["letter"]: r for r in rows_p}
print("L1 without requested_action:", pert["L1"]["final_status"])
if pert["L1"]["final_status"] != "HELD_INCOMPLETE":
    fails.append("removing a required field does not hold the letter")
p2 = copy.deepcopy(data); p2["letters"][2]["human_decision"] = "CONFIRM"
_, rows2 = intake.run_intake(p2)
r2 = {r["letter"]: r for r in rows2}["L3"]
print("L3 with CONFIRM instead of CORRECT:", r2["final_status"], r2["final_specialty"])
if r2["final_specialty"] != "orthopaedics" or r2["final_status"] != "CONFIRMED_FOR_BOOKING":
    fails.append("the human correction is not what moves the final specialty")
if base["L2"]["proposed_slot"] != "" or base["L2"]["final_status"] != "HELD_INCOMPLETE":
    fails.append("the held letter proposed a slot or was not held")
if fails:
    print("FAIL:", *fails, sep="\n  "); sys.exit(1)
print("PASS: missing field holds; human correction moves specialty; held letters propose nothing")
