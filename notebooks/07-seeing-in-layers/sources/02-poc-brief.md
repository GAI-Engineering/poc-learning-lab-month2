# POC Brief — Seeing in Layers (07)

**Idea:** Document an evidence room — inventory what is stored, where, in what state — with a seeing agent that reads in layers and a second check against the custody log.
**Build steps:** (1) Semantic layer: every region gets a class (container / document). (2) Instance layer: individuals counted and cross-checked against the custody log in both directions — visible-but-unlogged and logged-but-unseen are both flags. (3) Panoptic/relations layer: each item's relations (ON, NEXT TO, UNDER, BEHIND) form the scene graph. (4) Appeal pass: any reading under the confidence threshold is re-read once; confirmed on appeal it stands, still under threshold it escalates to a human officer.
**Guardrail:** Documentation only. No identification of people, no conclusions about any case, every flag human-verified.
**Win condition:** A checkable visual inventory in which every low-confidence reading has a recorded disposition (accepted, confirmed on appeal, or escalated) and every log disagreement is a named flag — not a silently reconciled record.
Data: synthetic only. Model: deterministic stub, no live model.
