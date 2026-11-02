# Implementation — Termination Is a Contract (08)

Built: `poc/navigator.py` using `kit/transcript.py` (one transcript per session) and `kit/termination.py` (signal + cap).
Design: cases are read from `data/cases.json` — scripted applicant turns, a request age, the required fields, the turn budget (8) and the stale limit (30 days). The stale check runs before turn one (S4, 74 days old, is refused at turn 0). Inside the session, a human request fires the handoff immediately (S3, turn 2); unanswered repeat questions burn turns until the budget fires (S2, CAP_TURNS at 8); completion requires all three required fields AND the typed signal NAVIGATION COMPLETE (S1, SIGNAL at turn 3). The budget is enforced inside the loop — `tests/test_perturbation.py` lowers it to 2 and watches S1 cap instead of completing.
Run: `python3 poc/navigator.py` → `runs/run-01.txt` + `runs/transcript-<session>.jsonl` ×4 + `runs/sessions.csv`.
