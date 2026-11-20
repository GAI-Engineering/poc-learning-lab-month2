#!/usr/bin/env python3
"""Perturbation tests for POC 11 - the request file is the source.
1. Lowering the cap must cap a session that otherwise succeeds.
2. Raising an attempt's token count must raise that session's logged cost.
3. Session count follows the request file - add a request, get a row.
"""
import copy, sys, json
from pathlib import Path
NB = Path(__file__).resolve().parents[1]; REPO = NB.parents[1]
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(NB / "poc"))
import production_service
fails = []
data = json.loads((NB / "data" / "requests.json").read_text(encoding="utf-8"))
rows, _ = production_service.run_service(data)
base = {r["session"]: r for r in rows}
print("base terminations:", {k: v["terminated_by"] for k, v in base.items()})
p = copy.deepcopy(data); p["max_turns"] = 2
rows_p, _ = production_service.run_service(p)
pert = {r["session"]: r for r in rows_p}
print("cap=2 R1:", pert["R1"]["terminated_by"], "R3:", pert["R3"]["terminated_by"])
if pert["R1"]["terminated_by"] != "CAP_TURNS" or pert["R3"]["terminated_by"] != "CAP_TURNS":
    fails.append("lowering the cap does not cap sessions that otherwise succeed")
p2 = copy.deepcopy(data); p2["requests"][0]["attempts"][0]["tokens"] += 1000
rows2, _ = production_service.run_service(p2)
c2 = {r["session"]: r for r in rows2}["R1"]["cost_units"]
print("R1 cost after +1000 tokens:", c2, "base:", base["R1"]["cost_units"])
if not c2 > base["R1"]["cost_units"]:
    fails.append("raising token count does not move the logged cost")
p3 = copy.deepcopy(data); p3["requests"].append({"request_id":"R6","question":"row count","attempts":[{"outcome":"SUCCESS","turns":2,"duration_s":0.8,"tokens":400,"detail":"answered"}]})
rows3, _ = production_service.run_service(p3)
print("sessions after adding a request:", len(rows3))
if len(rows3) != len(rows) + 1:
    fails.append("adding a request does not add a session-log row")
if fails:
    print("FAIL:", *fails, sep="\n  "); sys.exit(1)
print("PASS: cap perturbation caps; token perturbation reprices; request count drives the log")
