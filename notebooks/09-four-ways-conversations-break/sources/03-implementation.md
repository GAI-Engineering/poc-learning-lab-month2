# Implementation — Four Ways Conversations Break (09)

Built: `poc/fault_harness.py` using `kit/transcript.py` (one transcript per scenario per mode — the diagnosis surface).
Design: scenarios are read from `data/scenarios.json`. Each runner computes its outcome from the scenario definition: the mismatch run compares the agent's phrase to the contracted signal every turn; the overflow run counts replies past the context limit that go generic; the loop run counts identical exchanges; the executor run counts retries against the cap; the theatre run sums the data rows itself and compares the claimed total against that sum — the one check that lives outside the conversation. Fixed variants apply exactly one prevention rule each and are otherwise the same code.
Run: `python3 poc/fault_harness.py` → `runs/run-01.txt` + `runs/transcript-<scenario>-<mode>.jsonl` ×10 + `runs/faults.csv`.
