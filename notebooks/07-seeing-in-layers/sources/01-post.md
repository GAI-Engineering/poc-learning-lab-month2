AGENTS THAT SEE - AGENTS THAT TALK - Post 7 of 15 - Patterns

A radiologist does not look at a scan once. There is the first pass - what kind of thing is this - then the careful pass - this structure, that one, measured separately - then the synthesis: how it all sits together. Computer vision grew the same layers, for the same reason. One look is never a reading.

THE 30-SECOND VERSION
Three depths of seeing. Semantic: every pixel gets a class - road, wall, person. Instance: this person and that person, counted as individuals. Panoptic: both at once, the fully labelled scene. Add relations - cup ON table, officer NEXT TO shelf - and the layers become a scene graph: the first form of a picture that a talking agent can actually reason over.

THE IDEA TO STEAL - PERCEPTION IS AN APPEALS COURT
Each layer reviews the layer beneath it: classes propose, instances correct, relations judge how the pieces sit together. So design the appeal, not just the reading. When layers disagree - the class says crowd, the count says three - that disagreement is a finding, not a glitch. Route it to a human the way a court routes a hard case upward.

BUYING DEPTH
- Layers turn pixels into countable, pointable facts
- Relations turn facts into a scene a language agent can use
- Each layer costs more than the one below it
- Buy only the depth the task genuinely needs

APPLIED POC - CRIMINAL JUSTICE
Idea: Document an evidence room: inventory what is stored, where, in what state.
Build: A seeing agent parses shelf photos into an inventory graph; a second agent flags mismatches against the log; an officer verifies each flag.
Guardrail: Documentation only. No identification of people, no conclusions about any case, every flag human-verified.
The win: Inventory time falls, and the custody record gains a checkable visual trail.

WHERE IT BREAKS
- Small and overlapping objects defeat all three layers
- Training-data bias skews what gets noticed
- A parsed scene is a claim, not a fact - verify before acting

TRY THIS WEEK
Take one scene from your own domain and ask: what is the cheapest layer that answers my actual question? If a class map suffices, do not buy the full graph. Depth is a budget line, not a virtue.

Community: where would a checkable visual inventory beat a handwritten log in your world?

The arc: Post 6 - The Debate Pattern. Next: Post 8 - Termination Is a Contract.