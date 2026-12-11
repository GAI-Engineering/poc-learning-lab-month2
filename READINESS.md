# Month 2 repo readiness — 2026-11-19

> PRIVATE. INTERIM. Working record for the Month 2 readiness review (Sam 5).
> V = read or run by Sam 5 on 2026-11-19. R = another seat's record.

## What this branch fixes

| Item | Before | After | Evidence |
|---|---|---|---|
| `kit/` missing | POCs 07, 08, 09 failed on import: `ModuleNotFoundError: kit` (V) | `kit/` copied byte-exact from Month 1 at eeb5733 (0 blob mismatches) | `git hash-object` vs `git rev-parse eeb5733:<file>` |
| Repo tooling missing | no `tools/`, no `.gitattributes`, `.gitignore`, `requirements.txt` | copied byte-exact from Month 1 eeb5733 | same check |
| G1 reproduction | not runnable in this repo | stdout equals `runs/run-01.txt`; every `runs/` file byte-identical after a rerun, ×3 (V) | rerun each `poc/*.py`, then `git status runs/` is clean |
| G3 notebook code sync | 3 DRIFT (notebooks inline the pre-F-2 `save_jsonl`, which writes CRLF on Windows) | `tools/notebook_code_sync.py --check` exit 0 | tool self-test ALL PASS |
| Notebook cells | not checked | `tools/run_notebook_cells.py`: 5 code cells OK ×3, stored stdout matches | |
| G8 (POC 07) | raw `KeyError` when a learner deletes a scene field | `check_scene()` names every missing field; test 4 added | negative control: old `layers.py` FAILS test 4 |
| Notebooks 10, 11, 12 (added 2026-11-20) | only on Sam 2's machine | migrated from the Nov 1 batch zip (Drive, sha256 221af3a8…); all 59 manifest lines verified by exact path; 52 of 56 blobs byte-identical, the 4 `runs/*.csv` LF-normalised only | G1 stdout identical and `runs/` byte-identical after rerun ×3; perturbation PASS ×3; sync and cells OK ×6 |

## Gaps that remain (not fixed here)

| Gap | Month 1 has | Month 2 state | Owner |
|---|---|---|---|
| Sam 4 sign on 10–12 | — | the Nov 1 batch is unsigned (R: PREVIEW-PACK-2026-11-01) | Sam 4 |
| `study/` per POC | briefing, study guide, FAQ | absent for 07, 08, 09, 12; present for 10 and 11 (V). 10 holds digests only and 11 the verbatim texts (R: PREVIEW-PACK-2026-11-01). 11's study guide carries the 13.9 s vs 14.40 s error (R) | Sam 2 |
| POC 11 study-guide figure | — | 13.9 s vs 14.40 s, uncorrected (R: RECONCILIATION-2026-11-18) | Sam 2 |
| `business/` | case, key data, deck, infographics | absent (V); infographics for 07/08/09 said to exist (R: DECEMBER-BASIS) | Sam 2 |
| `diagrams/` | concept + technical flows | absent (V); the batch's TECHNICAL-FLOWS.md is the public-repo file and was not brought in | Sam 2 |
| G8 in POC 08–12 | — | not reviewed in this pass | Sam 5, next pass |
| `reviews/` | CTO review record | absent (V) | Sam 4 |
| `ROADMAP.md`, `RELEASES.md` | yes | absent (V) | Sam 2 |
| G7 CI + pinning | sync check only by hand | no workflow; `requirements.txt` is `>=` ranges, not pins (V) | Sam 2 (needs a token with workflow scope) |
| Evaluation | — | every POC INTERIM; no Sam 4 sign (R) | Sam 4 |

Nothing here is public. Public release waits for all six POCs and the founder's word.
