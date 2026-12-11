#!/usr/bin/env python3
"""Perturbation tests for POC 10 - the case file is the source.
1. Flipping one claim's ground-truth label must move its bucket accuracy.
2. Marking a standing claim degraded must escalate it to a nurse.
3. Lowering a claim's stated confidence must move it to a lower bucket.
4. G8: deleting a field from a claim must be named, not a raw KeyError.
"""
import copy, sys
from pathlib import Path
NB = Path(__file__).resolve().parents[1]; REPO = NB.parents[1]
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(NB / "poc"))
import calibration, json
fails = []
data = json.loads((NB / "data" / "cases.json").read_text(encoding="utf-8"))
_, _, buckets, s = calibration.run_calibration(data)
base = {b["bucket"]: b["accuracy"] for b in buckets}
print("base bucket accuracy:", base, "escalated:", s["escalated"])
p = copy.deepcopy(data)
for c in p["claims"]:
    if c["claim_id"] == "W01":
        c["correct"] = False
_, _, pb, _ = calibration.run_calibration(p)
pert = {b["bucket"]: b["accuracy"] for b in pb}
print("perturbed 0.90-1.00 accuracy:", pert.get("0.90-1.00"))
if pert.get("0.90-1.00") == base.get("0.90-1.00"):
    fails.append("flipping a ground-truth label does not move bucket accuracy")
p2 = copy.deepcopy(data)
for c in p2["claims"]:
    if c["claim_id"] == "W01":
        c["degraded"] = True
_, rows2, _, s2 = calibration.run_calibration(p2)
d2 = {r["claim_id"]: r["disposition"] for r in rows2}
print("W01 degraded disposition:", d2.get("W01"), "escalated:", s2["escalated"])
if d2.get("W01") != "ESCALATED_TO_NURSE" or s2["escalated"] != s["escalated"] + 1:
    fails.append("marking a claim degraded does not escalate it")
p3 = copy.deepcopy(data)
for c in p3["claims"]:
    if c["claim_id"] == "W01":
        c["stated_confidence"] = 0.55
_, rows3, _, _ = calibration.run_calibration(p3)
b3 = {r["claim_id"]: r["bucket"] for r in rows3}
print("W01 lowered-confidence bucket:", b3.get("W01"))
if b3.get("W01") != "0.50-0.69":
    fails.append("lowering stated confidence does not move the claim's bucket")
cut = copy.deepcopy(data); cut["claims"][0].pop("degraded")
try:
    calibration.check_claims(cut)
    fails.append("a deleted field is not named (G8)")
except ValueError as e:
    print("G8 named:", e)
    if "degraded" not in str(e):
        fails.append("G8 message does not name the missing field")
if fails:
    print("FAIL:", *fails, sep="\n  "); sys.exit(1)
print("PASS: label flip moves accuracy; degraded escalates; confidence moves bucket; a missing field is named")
