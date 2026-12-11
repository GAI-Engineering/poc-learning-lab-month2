AGENTS THAT SEE - AGENTS THAT TALK - Post 11 of 15 - Production

A demo conversation is a dinner party: charming, unrepeatable, and over by ten. A production conversation is a restaurant service: the same quality at table forty as at table one, on a Friday, with a new cook, while someone is watching the till. The gap between the two is not a better model. It is four rules nobody finds glamorous.

THE 30-SECOND VERSION
Conversations break ordinary servers three ways: they outlive web requests that time out in under ninety seconds, they leak history between users when instances are shared, and they cost ten to fifty times more than a pipeline because every turn re-reads everything. The fixes are architectural, and they are non-negotiable.

THE IDEA TO STEAL - PRODUCTION IS PROMISE-KEEPING
Write the promises first, in numbers a stranger could audit: a verdict within this latency, a session under this cost ceiling, a log complete enough to replay any decision. Then let the architecture be whatever keeps those promises. Teams that start from the architecture end up promising whatever it happens to do. Teams that start from the promises build systems they can defend - to users, to auditors, to themselves at 2 a.m.

FOUR NON-NEGOTIABLE RULES
- Fresh team per request - build it, run it, discard it
- Stream over WebSocket, or run as a background job
- A message cap on every team, every time
- Structured logging per session: turns, time, cost, outcome

APPLIED POC - SOFTWARE ENGINEERING
Idea: Wrap the analyst-executor loop as a streaming service.
Build: A factory builds a fresh team per request; results stream turn by turn; every session logs its turns, elapsed time, and which termination fired.
Guardrail: The cap is the budget circuit breaker - sized at two to three times expected turns, never removed for a demo.
The win: A user watches the analysis think, and an operator can price every session.

WHERE IT BREAKS
- Sharing agent instances is a correctness AND security failure
- HTTP-only stacks force polling hacks around long work
- Unlogged sessions make loops and costs invisible until the invoice

TRY THIS WEEK
Take one prototype and add a single line of discipline: per-session logging of turns, elapsed time, cost, and which stop fired. You will learn more from that one table in a week than from a month of demos.

Community: which of the four rules did you learn the expensive way?

The arc: Post 10 - What Seeing Agents Get Wrong. Next: Post 12 - Sector Build: Healthcare, End to End.
