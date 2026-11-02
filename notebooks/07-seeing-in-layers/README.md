# 07 — Seeing in Layers


**MODE: INTERIM (stub)** — scripted demonstration; figures ILLUSTRATIVE, never quoted as findings. FINAL = a complete end-to-end run (real model, recorded transcript, figures nobody typed in).
**The idea to steal:** Perception Is an Appeals Court

A three-layer perception pipeline over one synthetic evidence-room scene: semantic classes, counted instances cross-checked against the custody log, and a relations scene graph — with an appeal pass for weak readings. **ILLUSTRATIVE — scripted demonstration:** of 8 items, 2 readings fell under the 0.60 threshold; the appeal confirmed one (E3, 0.52 → 0.81) and escalated the other to a human (E5, 0.47 → 0.44). The log cross-check flags both directions: E6 visible but unlogged, E9 logged but unseen — flags for an officer, not conclusions.

- Runnable build: `poc/` — run receipt: `runs/run-01.txt` + `runs/transcript-01.jsonl` · Perturbation checks: `tests/test_perturbation.py` (lower an appeal reading, watch an item escalate)
- Source pack: `sources/` (01-post · 02-poc-brief · 03-implementation · 04-run-evidence · 05-charts)
- Data: `data/` · Charts: `charts/` (PNG in this folder; the chart also renders inside the executed notebook below). All data synthetic; demonstration outputs labelled ILLUSTRATIVE.
- Study artifacts: NotebookLM notebook creation for this POC is part of the Day 3 batch — link recorded here when the notebook is verified. `study/` transfer follows the NotebookLM harvest. NotebookLM creation attempted again 2026-10-27 09:00 ET and BLOCKED: Google rejected the saved login for the NotebookLM account ('Wrong password') — no notebook was created; creation resumes once the founder updates the saved login.
- Status: built and staged locally 2026-10-27 — awaiting Sam 4's sign for the Day 3 batch under the preview → sign → push gate; not yet pushed.

**▸ GAI OBSERVE LLC · POC Learning Lab**

## Jupyter / Colab book

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/GAI-Engineering/poc-learning-lab/blob/main/notebooks/07-seeing-in-layers/07-seeing-in-layers.ipynb)

Runnable Jupyter book for this POC: `07-seeing-in-layers.ipynb` in this folder — self-contained, executed end-to-end locally with the recorded outputs in place (the Colab badge goes live when this batch is pushed after sign-off). Pipeline: NotebookLM notebook (knowledge + study materials) -> decks/video -> this Colab book, enriched from the NotebookLM harvest in the next stage.
