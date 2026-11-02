# Run Evidence — Four Ways Conversations Break (09)

Label: **ILLUSTRATIVE** — scripted demonstration: from `runs/run-01.txt` (executed 2026-10-27, deterministic stubs, synthetic scenarios); the faults are injected by construction, so the turn counts illustrate each failure's shape — against live systems this is where measured incident data would land.

- Signal mismatch: broken 6 turns → CAP_TURNS (the phrase "TASK COMPLETE" never equals the contracted "TASK_COMPLETE"); fixed 1 turn → SIGNAL.
- Context overflow: broken 14 turns → DEGRADED, 4 generic replies after the 10-turn limit and no error fired; fixed 8 turns → SUMMARY_RESET, summarised before the limit.
- Infinite loop: broken 8 turns → CAP_TURNS, the same exchange repeated; fixed 3 turns → LOOP_BROKEN, the repeat detector fired after 2 identical exchanges.
- Executor down: broken 6 turns → CAP_TURNS, retrying a dead tool; fixed 2 turns → EXECUTOR_DOWN, the circuit breaker opened after 2 failures.
- Success theatre: broken 2 turns → SIGNAL (clean) — and wrong: the claimed total 1050.00 against rows that sum to 1100.00, with nothing in the transcript objecting; fixed 3 turns → THEATRE_DETECTED, the external check caught the claim before the signal was trusted.
- Post-mortem rule the run demonstrates: read the conversation first — and for the failure that performs success, check outside it.
- Input: `data/scenarios.json` — the scenarios the run reads. Results: `runs/faults.csv`, written by the run itself (ILLUSTRATIVE). Chart: drawn in the notebook from the run's own results table (ILLUSTRATIVE).
