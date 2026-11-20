# Run Evidence — Production Rules for Talking Systems (11)

Label: **ILLUSTRATIVE** — scripted demonstration: from `runs/run-01.txt` (executed 2026-11-01, deterministic stub, synthetic requests); attempts, durations and token counts are scripted for the worked example, so the log illustrates the production pattern — against a live service this is where measured session logs would land.

- R1: 4 turns, 2.50 s, cost 0.876 → SIGNAL (one ERROR attempt, then success).
- R2: 2 turns, 0.90 s, cost 0.306 → SIGNAL (first attempt).
- R3: 6 turns, 3.50 s, cost 1.176 → SIGNAL (ERROR, then EMPTY, then success).
- R4: 9 turns, 5.40 s, cost 1.890 → CAP_TURNS — the question this export cannot answer (no date column) retried the same error until the budget circuit breaker fired; the cap, not the loop, ended it.
- R5: 4 turns, 2.10 s, cost 0.678 → SIGNAL.
- Totals: 5 sessions, 4 by signal and 1 by cap, total logged cost 4.926 units. Every session is in the log with turns, time, cost and its typed exit; no session shared an instance.
- Input: `data/requests.json` — the requests the run reads. Results: `runs/sessions.csv`, written by the run itself (ILLUSTRATIVE). Chart: drawn in the notebook from the run's own session log (ILLUSTRATIVE).
