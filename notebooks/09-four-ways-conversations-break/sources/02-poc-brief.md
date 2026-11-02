# POC Brief — Four Ways Conversations Break (09)

**Idea:** A lab exercise: deliberately break a two-agent loop in five ways, diagnose each failure from the transcript alone, fix it, and convert each fix into a prevention rule — with a written post-mortem per fault.
**Build steps:** (1) Inject each fault into a scripted loop: a stop phrase that never matches its contract, a conversation that runs past its context limit, two agents handing the same question back and forth, an executor that stays down while the analyst retries, and a clean-ending run whose answer is wrong. (2) Run every scenario twice — broken, then fixed by its prevention rule (exact signal contract, summarise before the limit, a repeat detector, a circuit breaker, an external verification step). (3) Record turns, the typed exit, and what detected the failure for all ten runs in one table.
**Guardrail:** Breaking things on purpose, in a sandbox, with a written post-mortem — never in production, never on real data.
**Win condition:** Every failure is found from the transcript — except success theatre, which is found only by checking the answer against something outside the conversation, and the harness says so on its face.
Data: synthetic only. Model: deterministic stub, no live model.
