AGENTS THAT SEE - AGENTS THAT TALK - Post 9 of 15 - Discipline

Every senior engineer has the same scar tissue: the 2 a.m. incident that turned out, on inspection, to have been visible in the logs all along. Agent systems are kinder than most - their failures happen in plain language, in a transcript, in order. The discipline is simply this: read it before you reach for anything else.

THE 30-SECOND VERSION
Four failure modes explain most broken agent conversations. Signal mismatch: the stop phrase never matches, so every run hits the cap. Context overflow: after ten to fifteen turns the replies quietly go generic. The infinite loop: no error, no end, a growing bill. Executor down: the sandbox fails and the analyst retries forever. And there is a fifth, worse than all of them - below.

THE IDEA TO STEAL - THE FIFTH FAILURE: SUCCESS THEATRE
The first four failures announce themselves. The fifth performs: a run that ends cleanly, on signal, in budget, with a fluent, plausible, wrong answer. Nothing in the transcript objects, because the transcript is the performance. The only detector is verification against something outside the conversation - a row in the data, a region in the frame, a human who checks. Build that check before you need it.

THE DEBUGGING DISCIPLINE
- Read the conversation first - most bugs are visible there
- Find where the Signal first appears - and where it should
- Cap large outputs; every agent re-reads everything
- Post-mortem every failure: symptom / cause / fix / prevention

APPLIED POC - SOFTWARE ENGINEERING
Idea: A lab exercise: deliberately break a two-agent loop, then fix it.
Build: Introduce a signal mismatch and a 10,000-character output flood; diagnose from the transcript alone; fix; verify clean termination.
Guardrail: Breaking things on purpose, in a sandbox, with a written post-mortem - the cheapest production training there is.
The win: Both bugs found from the transcript, fixed, and converted into prevention rules.

WHERE IT BREAKS
- Debugging is reading, not dashboard-watching
- Context overflow degrades quality silently - no error fires
- A loop with no cap is a budget emergency, not a bug

TRY THIS WEEK
Break one loop on purpose - yours, sandboxed, this week rather than production's, at 2 a.m., later. Write the four-line post-mortem. That page is worth more than a monitoring dashboard you never open.

Community: what is the strangest failure a transcript ever showed you?

The arc: Post 8 - Termination Is a Contract. Next: Post 10 - What Seeing Agents Get Wrong.