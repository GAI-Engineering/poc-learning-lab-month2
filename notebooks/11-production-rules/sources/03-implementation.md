# Implementation — Production Rules for Talking Systems (11)

Built: `poc/production_service.py` using `kit/transcript.py` (one transcript per session) and `kit/termination.py` (signal + cap).
Design: requests are read from `data/requests.json` — five synthetic analysis requests with scripted attempts (outcome, turns, duration, tokens). Durations and token counts are scripted per attempt so the session log is reproducible; in a live service those columns carry measured values, and a capped attempt logs only the turns, time and tokens it actually burned. A new `AnalystExecutorTeam` object is constructed per request and discarded after it. `tests/test_perturbation.py` lowers the cap to 2 (sessions that otherwise succeed must cap), raises an attempt's tokens (that session's logged cost must rise) and adds a request (the log must gain a row).
Run: `python3 poc/production_service.py` → `runs/run-01.txt` + `runs/transcript-<session>.jsonl` ×5 + `runs/sessions.csv`.
