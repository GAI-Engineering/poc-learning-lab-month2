# Run Evidence — What Seeing Agents Get Wrong (10)

Label: **ILLUSTRATIVE** — scripted demonstration: from `runs/run-01.txt` (executed 2026-11-01, deterministic stub, synthetic wound-care check-ins); the stated confidences and ground-truth labels are scripted for the worked example, so the figures illustrate the calibration pattern — against a live vision model this is where measured readings would land.

- Overall: 20 claims — mean stated confidence 0.79 against accuracy 0.60 (gap +0.19). The number, un-audited, was decoration.
- By bucket: 0.90–1.00 stated 0.92 vs accuracy 0.80 (n=5) · 0.80–0.89 stated 0.85 vs 0.67 (n=6) · 0.70–0.79 stated 0.74 vs 0.60 (n=5) · 0.50–0.69 stated 0.60 vs 0.25 (n=4). Every bucket overstates; the widest gap is in the lowest bucket (0.50–0.69, +0.35).
- Degraded input: 6 degraded claims scored accuracy 0.33, against 0.71 for the 14 clean claims — the input the output never names is where the error concentrates.
- Dispositions: 8 of 20 claims were ESCALATED_TO_NURSE (degraded, or the second reading disagreed); 12 stand. No degraded claim was auto-cleared.
- Input: `data/cases.json` — the claims the run reads. Results: `runs/calibration.csv` and `runs/claims.csv`, written by the run itself (ILLUSTRATIVE). Chart: drawn in the notebook from the run's own calibration table (ILLUSTRATIVE).
