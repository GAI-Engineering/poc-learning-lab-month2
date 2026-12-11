# Implementation — What Seeing Agents Get Wrong (10)

Built: `poc/calibration.py` using `kit/transcript.py` (the claim-by-claim audit, recorded as a transcript).
Design: the claims are read from `data/cases.json` — the data file is the single source; every figure is computed from it. Bucket boundaries are 0.90–1.00, 0.80–0.89, 0.70–0.79 and 0.50–0.69. The escalation rule is applied per claim before any summary is drawn: degraded input escalates on its own, a disagreeing second reading escalates on its own, and only a clean claim with an agreeing second reading stands. `tests/test_perturbation.py` flips a ground-truth label (bucket accuracy must move), marks a standing claim degraded (it must escalate) and lowers a stated confidence (the claim must change bucket).
Run: `python3 poc/calibration.py` → `runs/run-01.txt` + `runs/transcript-01.jsonl` + `runs/claims.csv` + `runs/calibration.csv`.
