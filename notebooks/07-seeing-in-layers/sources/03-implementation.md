# Implementation — Seeing in Layers (07)

Built: `poc/layers.py` using `kit/transcript.py` (the layered reading, recorded as a transcript).
Design: the scene is read from `data/scenes.json` — items with per-layer confidences, an appeal (second) reading, relations, and the custody log. Layer 1 assigns classes and counts them; Layer 2 counts individuals and cross-checks the log both ways; Layer 3 writes the relations scene graph, then the appeal pass re-reads any item whose weaker layer reading falls under the 0.60 threshold: a second reading at or above threshold confirms it, anything else escalates to a human. No layer guesses harder — depth is bought only where the first reading is weak.
Run: `python3 poc/layers.py` → `runs/run-01.txt` + `runs/transcript-01.jsonl` + `runs/inventory.csv`.
