# Run Evidence — Termination Is a Contract (08)

Label: **ILLUSTRATIVE** — scripted demonstration: from `runs/run-01.txt` (executed 2026-10-27, deterministic stub, synthetic cases); the applicant scripts are written for the lesson, so the turn counts illustrate each exit type — against live sessions this is where measured turn counts would land.

- S1: 3 turns → SIGNAL. All required fields collected, typed completion signal fired — completed, decision stays with the agency.
- S2: 8 turns → CAP_TURNS. One field answered, then repeat questions; the budget closed the session with fields still missing.
- S3: 2 turns → HANDOFF_TO_HUMAN. The applicant asked for a caseworker; the OR gate fired at once, collected fields travelling with the handoff.
- S4: 0 turns → STALE_REQUEST_REFUSED. The request was 74 days old against a 30-day limit — refused before the first question, never worked from stale data.
- All four sessions ended in a typed exit: completed, capped, handed to a human, or refused. None was abandoned.
- Input: `data/cases.json` — the cases the run reads. Results: `runs/sessions.csv`, written by the run itself (ILLUSTRATIVE). Chart: drawn in the notebook from the run's own results table (ILLUSTRATIVE).
