# Run Evidence — Seeing in Layers (07)

Label: **ILLUSTRATIVE** — scripted demonstration: from `runs/run-01.txt` (executed 2026-10-27, deterministic stub, synthetic evidence-room scene); the confidences and appeal readings are scripted for the worked example, so the outcomes illustrate the pattern — against a live perception model this is where measured readings would land.

- Scene: 8 items — 5 containers, 3 documents — across 3 shelves, each with relations forming the scene graph.
- Appeal pass: 2 readings fell under the 0.60 threshold — E3 (sealed envelope packet, 0.52) confirmed on appeal at 0.81; E5 (sample jar rack, 0.47) read 0.44 on appeal and was ESCALATED_TO_HUMAN.
- Log cross-check (computed both ways): E6 (unlabelled pouch) is visible but NOT in the custody log; E9 is in the log but NOT visible. Both are flags for the officer — the run draws no conclusion from either.
- Input: `data/scenes.json` — the scene the run reads. Results: `runs/inventory.csv`, written by the run itself (ILLUSTRATIVE). Chart: drawn in the notebook from the run's own results table (ILLUSTRATIVE).
