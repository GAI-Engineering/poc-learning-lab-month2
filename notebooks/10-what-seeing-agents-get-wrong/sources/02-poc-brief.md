# POC Brief — What Seeing Agents Get Wrong (10)

**Idea:** Photo check-ins for wound care between clinic visits, audited as a calibration exercise: a seeing agent compares today's photo with the last, states a confidence for each claim, and that confidence is itself checked against labelled ground truth.
**Build steps:** (1) A synthetic set of 20 check-in claims, each with a region, a stated confidence, a ground-truth label, a degraded-input flag (low light / blur, named in the input) and a second, differently-worded reading. (2) Calibration: claims are grouped into confidence buckets and mean stated confidence is compared with actual accuracy per bucket, plus a degraded-vs-clean accuracy split. (3) The standing rule: a claim stands only if the input is not degraded AND the second reading agrees — otherwise it is escalated to a nurse.
**Guardrail:** The agent flags; the nurse decides. A degraded photo is escalated, never auto-cleared.
**Win condition:** A calibration table in which every confidence figure has produced its receipts — bucket accuracy, the degraded split, and a recorded disposition (stands / escalated) for every claim.
Data: synthetic only. Model: deterministic stub, no live model.
