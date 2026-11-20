# Implementation — Sector Build: Healthcare, End to End (12)

Built: `poc/intake.py` using `kit/transcript.py` (the audit trail — extraction, proposal and human decision in one record).
Design: letters are read from `data/letters.json` — three synthetic referrals, each field stored with its evidence region and quote, a slot table per specialty, and the staff decision scripted per letter so the run is reproducible (in a live intake the decision is the staff member's click, recorded the same way). A letter missing any required field proposes nothing and is held incomplete. A CORRECT decision replaces the proposed specialty and slot with the corrected ones before confirmation. `tests/test_perturbation.py` removes a required field from the complete letter (it must hold), changes the correction to a plain confirm (the original specialty must stand) and checks the held letter proposed no slot.
Run: `python3 poc/intake.py` → `runs/run-01.txt` + `runs/transcript-01.jsonl` + `runs/intake.csv`.
