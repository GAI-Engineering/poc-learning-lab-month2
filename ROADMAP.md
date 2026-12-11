▸ GAI OBSERVE LLC · POC LEARNING LAB
# Build Roadmap — POC Learning Lab, Month 2

The Lab runs on a monthly cadence: one batch of six proof-of-concept builds
per month. Month 1 (POCs 01–06) is at
[`GAI-Engineering/poc-learning-lab`](https://github.com/GAI-Engineering/poc-learning-lab).
This repository holds Month 2: POCs 07–12.

## Month 2 — POCs 07–12

| POC | Title | State |
|-----|-------|-------|
| 07 | Seeing in Layers | INTERIM · built 2026-10-27 · in this repository since 2026-11-02 · validated 2026-12-11 |
| 08 | Termination Is a Contract | INTERIM · built 2026-10-27 · in this repository since 2026-11-02 · validated 2026-12-11 |
| 09 | Four Ways Conversations Break | INTERIM · built 2026-10-27 · in this repository since 2026-11-02 · validated 2026-12-11 |
| 10 | What Seeing Agents Get Wrong | INTERIM · built 2026-11-01 · in this repository since 2026-11-20 · validated 2026-12-11 |
| 11 | Production Rules for Talking Systems | INTERIM · built 2026-11-01 · in this repository since 2026-11-20 · validated 2026-12-11 |
| 12 | Sector Build: Healthcare, End to End | INTERIM · built 2026-11-01 · in this repository since 2026-11-20 · validated 2026-12-11 |

**What "validated" means here:** for each POC, running its build from the
repository root reproduces `runs/run-01.txt` exactly, and its
`tests/test_perturbation.py` passes. The perturbation tests change the data
(a threshold, a field, a label, a cap) and check that the outcome moves with
it, so no outcome is typed in by hand. Validation is not evaluation: it shows
the scripted demonstration is reproducible and data-driven, not that a live
system would behave the same way.

Execution flows for all six POCs are in
[`diagrams/TECHNICAL-FLOWS.md`](diagrams/TECHNICAL-FLOWS.md).

**Modes:** every POC carries a mode — INTERIM (stub: scripted demonstration
on synthetic data, labelled INTERIM + ILLUSTRATIVE on its face, never quoted
as a finding) or FINAL (end to end: no hard-coded outcome table, a live or
real recorded run with its transcript stored, figures MEASURED because nobody
typed the outcome in, reproducible by a reviewer). All six Month 2 POCs are
INTERIM; each stays INTERIM until it passes independent evaluation. Only
FINAL figures are ever quoted as results.
