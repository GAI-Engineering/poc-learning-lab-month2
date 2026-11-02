# POC Brief — Termination Is a Contract (08)

**Idea:** A benefits-eligibility navigator that cannot trap a vulnerable user in a loop — because its stopping rules were designed before its first question.
**Build steps:** (1) Four typed stop conditions: a stale-request refusal checked before the session opens, a human-handoff OR gate available at every turn, an AND gate for completion (every required field collected AND the typed completion signal), and a hard turn budget that always fires. (2) Four synthetic cases exercise one exit each. (3) Every session records which condition fired — the exit type is part of the evidence, not an afterthought.
**Guardrail:** The agent explains options and paperwork. Eligibility decisions stay with the agency; a request older than the data it would be worked from is refused, not worked.
**Win condition:** Every session ends — completed, capped, handed to a human, or refused as stale — and the run can name the typed exit and turn count for each. Never abandoned.
Data: synthetic only. Model: deterministic stub, no live model.
