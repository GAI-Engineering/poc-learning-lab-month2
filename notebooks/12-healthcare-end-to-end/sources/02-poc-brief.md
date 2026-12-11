# POC Brief — Sector Build: Healthcare, End to End (12)

**Idea:** Clinic intake that turns a photographed referral letter into a prepared appointment — agents prepare and propose; staff confirm; systems of record stay human-gated.
**Build steps:** (1) Extraction: a seeing agent reads each synthetic letter's five required fields, every field carrying its evidence (region + quote). (2) Matching: for a complete letter the panel proposes the requested specialty and the first available slot. (3) Human gate: a staff member confirms, corrects or holds — the system books nothing itself. (4) Record: the extraction, the proposal and the human decision are written to one audit transcript.
**Guardrail:** No diagnosis, no triage decision, no record change by an agent. Urgency is carried exactly as the referrer stated it, never assessed by the system. A missing field holds the letter — it is never guessed.
**Win condition:** Every letter ends confirmed, corrected-and-confirmed, or held — with every extracted field traceable to its region and quote, and the human's decision on the record.
Data: synthetic only. Model: deterministic stub, no live model.
