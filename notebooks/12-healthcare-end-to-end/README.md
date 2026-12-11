# 12 — Sector Build: Healthcare, End to End


**MODE: INTERIM (stub)** — scripted demonstration; figures ILLUSTRATIVE, never quoted as findings. FINAL = a complete end-to-end run (real model, recorded transcript, figures nobody typed in).
**The idea to steal:** The Human Is Not the Fallback

A referral-intake pipeline over three synthetic letters: fields extracted with their evidence regions, a specialty and slot proposed, and a human staff member confirming, correcting or holding before anything is booked. **ILLUSTRATIVE — scripted demonstration:** one letter confirmed as proposed, one held incomplete (a missing field, never guessed), and one corrected by staff from orthopaedics to sports medicine — the correction, not the proposal, is what the booking follows. No diagnosis, no triage decision, no record change by an agent.

- Runnable build: `poc/` — run receipt: `runs/run-01.txt` + `runs/transcript-01.jsonl` · Perturbation checks: `tests/test_perturbation.py` (remove a required field, watch the complete letter hold)
- Source pack: `sources/` (01-post · 02-poc-brief · 03-implementation · 04-run-evidence · 05-charts)
- Data: `data/` · Charts: `charts/` (PNG in this folder; the chart also renders inside the executed notebook below). All data synthetic; demonstration outputs labelled ILLUSTRATIVE.
- Study artifacts: NotebookLM notebook verified 2026-11-01 in the re-pointed account — "Sector Build: Healthcare, End to End" (5 sources: the five-part pack in `sources/`; sharing set to anyone-with-link, view-only): https://notebook.google.com/notebook/9a11da9f-0540-43c4-b4c3-ab2c16c6026c (a Google sign-in is required to view it). Studio artifacts were NOT generated for this notebook in the batch run (skipped under Sam 2's wrap-up instruction to the browser task) — generating the Briefing Doc, Study Guide and FAQ and harvesting them into `study/` remains outstanding; `study/` is empty for this POC.
- Status: built and staged locally 2026-11-01 — awaiting Sam 4's sign for the Batch 2 (10–12) batch under the preview → sign → push gate; not yet pushed.

**▸ GAI OBSERVE LLC · POC Learning Lab**

## Jupyter / Colab book

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/GAI-Engineering/poc-learning-lab/blob/main/notebooks/12-healthcare-end-to-end/12-healthcare-end-to-end.ipynb)

Runnable Jupyter book for this POC: `12-healthcare-end-to-end.ipynb` in this folder — self-contained, executed end-to-end locally with the recorded outputs in place (the Colab badge goes live when this batch is pushed after sign-off). Pipeline: NotebookLM notebook (knowledge + study materials) -> decks/video -> this Colab book, enriched from the NotebookLM harvest in the next stage.
