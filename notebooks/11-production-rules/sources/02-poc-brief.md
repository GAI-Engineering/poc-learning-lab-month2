# POC Brief — Production Rules for Talking Systems (11)

**Idea:** Wrap the analyst–executor loop as a streaming service, run under promises written first, in numbers a stranger could audit.
**Build steps:** (1) A factory builds a fresh analyst–executor team per request — built, run, discarded, never shared between sessions. (2) Results stream turn by turn, one transcript per session. (3) A message cap on every team, every time (9 turns here — the budget circuit breaker). (4) Structured logging per session — turns, elapsed time, token cost and which termination fired — written to one session-log table an operator can price from.
**Guardrail:** The cap is the budget circuit breaker — sized at two to three times expected turns, never removed for a demo. Sharing agent instances between sessions is a correctness and security failure, so no instance is shared.
**Win condition:** Every session in the log ends by signal or by cap, with its turns, time and cost recorded — no unlogged session, no invisible loop.
Data: synthetic only. Model: deterministic stub, no live model.
