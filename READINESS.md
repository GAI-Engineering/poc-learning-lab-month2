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

## Gaps that remain (not fixed here)

| Gap | Month 1 has | Month 2 state | Owner |
|---|---|---|---|
| Notebooks 10, 11, 12 | — | not in this repo; 59-file batch staged on Sam 2's local copy (R: PREVIEW-PACK-2026-11-01-batch-10-12, hashes listed) | Sam 2 to file the batch; Sam 4 sign |
| `study/` per POC | briefing, study guide, FAQ | absent for 07, 08, 09 (V); 10 digests, 11 verbatim, 12 not generated (R) | Sam 2 |
| POC 11 study-guide figure | — | 13.9 s vs 14.40 s, uncorrected (R: RECONCILIATION-2026-11-18) | Sam 2 |
| `business/` | case, key data, deck, infographics | absent (V); infographics for 07/08/09 said to exist (R: DECEMBER-BASIS) | Sam 2 |
| `diagrams/` | concept + technical flows | absent (V); flows for 10–12 staged locally (R) | Sam 2 |
| `reviews/` | CTO review record | absent (V) | Sam 4 |
| `ROADMAP.md`, `RELEASES.md` | yes | absent (V) | Sam 2 |
| G7 CI + pinning | sync check only by hand | no workflow; `requirements.txt` is `>=` ranges, not pins (V) | Sam 2 (needs a token with workflow scope) |
| G8 in POC 08 / 09 | — | not reviewed in this pass | Sam 5, next pass |
| Evaluation | — | every POC INTERIM; no Sam 4 sign (R) | Sam 4 |

Nothing here is public. Public release waits for all six POCs and the founder's word.
