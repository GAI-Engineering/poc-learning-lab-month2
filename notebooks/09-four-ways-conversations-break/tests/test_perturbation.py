#!/usr/bin/env python3
"""Perturbation tests for POC 09 - the scenarios file is the source.

Run: python3 tests/test_perturbation.py  (exit 0 = all checks pass)

1. Signal mismatch: changing the broken agent signal in a copy of the
   scenarios to the contracted phrase must make the broken run end on
   SIGNAL in 1 turn - the mismatch is computed, not asserted.
2. Success theatre: the scripted wrong claim must be THEATRE_DETECTED
   in the fixed run, and correcting the claimed total to the true sum of
   the rows must make it VERIFIED - the check is against the data, not
   the script.
2b. G8: deleting a field from the scenarios must be named, not a raw
   KeyError.
3. Executor down: raising the broken run's cap must raise its turns -
   the retries really do run to the budget.
"""
import copy
import sys
from pathlib import Path

NB = Path(__file__).resolve().parents[1]
REPO = NB.parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(NB / "poc"))
import fault_harness as fh

fails = []
data = fh.json.loads((NB / "data" / "scenarios.json").read_text(encoding="utf-8"))
by_name = {c["scenario"]: c for c in data["scenarios"]}

_, turns, term, _ = fh.run_signal_mismatch(by_name["signal-mismatch"], fixed=False)
print("broken mismatch:", turns, term)
if (turns, term) != (6, "CAP_TURNS"):
    fails.append("base broken mismatch run changed")

fixed_cfg = copy.deepcopy(by_name["signal-mismatch"])
fixed_cfg["agent_signal_broken"] = fixed_cfg["expected_signal"]
_, turns2, term2, _ = fh.run_signal_mismatch(fixed_cfg, fixed=False)
print("perturbed mismatch:", turns2, term2)
if (turns2, term2) != (1, "SIGNAL"):
    fails.append("matching the signal does not end the run - the mismatch is not computed")

_, _, term_base, _ = fh.run_success_theatre(by_name["success-theatre"], fixed=True)
print("theatre with the scripted wrong claim:", term_base)
if term_base != "THEATRE_DETECTED":
    fails.append("the wrong claim is not caught - the external check does not fire")

try:
    cut = copy.deepcopy(data)
    next(c for c in cut["scenarios"] if c["scenario"] == "success-theatre").pop("claimed_total")
    fh.check_scenarios(cut)
    fails.append("a deleted field is not named (G8)")
except ValueError as e:
    print("G8 named:", e)
    if "claimed_total" not in str(e):
        fails.append("G8 message does not name the missing field")

theatre = copy.deepcopy(by_name["success-theatre"])
true_total = round(sum(r["amount"] for r in theatre["rows"]), 2)
theatre["claimed_total"] = true_total
_, _, term3, _ = fh.run_success_theatre(theatre, fixed=True)
print("theatre with a true claim:", term3)
if term3 != "VERIFIED":
    fails.append("a true claim is not verified - the external check is not against the data")

down = copy.deepcopy(by_name["executor-down"])
down["max_turns"] = 9
_, turns4, term4, _ = fh.run_executor_down(down, fixed=False)
print("executor-down with cap 9:", turns4, term4)
if (turns4, term4) != (9, "CAP_TURNS"):
    fails.append("raising the cap does not extend the retry run - turns are not counted")

if fails:
    print("FAIL:", *fails, sep="\n  ")
    sys.exit(1)
print("PASS: signal, theatre check and retry budget all computed from the scenario data")
