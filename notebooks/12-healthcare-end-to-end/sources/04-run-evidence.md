# Run Evidence — Sector Build: Healthcare, End to End (12)

Label: **ILLUSTRATIVE** — scripted demonstration: from `runs/run-01.txt` (executed 2026-11-01, deterministic stub, synthetic letters); the letters and staff decisions are scripted for the worked example, so the outcomes illustrate the intake pattern — against live intake this is where measured time-to-appointment and error-rate figures would land.

- L1: 5/5 fields extracted with evidence → dermatology proposed at 2026-11-10 09:30 → staff CONFIRMED → CONFIRMED_FOR_BOOKING.
- L2: 4/5 fields — requested_action not found in the letter → no slot proposed → HELD_INCOMPLETE. The missing field was held, never guessed.
- L3: 5/5 fields extracted → orthopaedics proposed at 2026-11-13 11:15 → staff CORRECTED the specialty to sports medicine → CORRECTED_AND_CONFIRMED at 2026-11-14 09:00. The correction, not the proposal, is what the booking follows.
- Totals: 3 letters — 2 confirmed or corrected-and-confirmed, 1 held. The system booked nothing itself; every final status carries the human decision that produced it.
- Input: `data/letters.json` — the letters the run reads. Results: `runs/intake.csv`, written by the run itself (ILLUSTRATIVE). Chart: drawn in the notebook from the run's own intake table (ILLUSTRATIVE).
