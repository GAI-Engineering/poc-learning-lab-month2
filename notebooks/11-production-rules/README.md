# 11 — Production Rules for Talking Systems


**MODE: INTERIM (stub)** — scripted demonstration; figures ILLUSTRATIVE, never quoted as findings. FINAL = a complete end-to-end run (real model, recorded transcript, figures nobody typed in).
**The idea to steal:** Production Is Promise-Keeping

The analyst–executor loop wrapped as a streaming service: a fresh team per request, results streamed turn by turn, a message cap on every team, and structured per-session logging of turns, time, cost and the termination that fired. **ILLUSTRATIVE — scripted demonstration:** five sessions — four end on signal (2–6 turns) and one, an unanswerable question retrying the same error, is stopped by the 9-turn cap; the log prices all five at 4.926 units in total.

- Runnable build: `poc/` — run receipt: `runs/run-01.txt` + one transcript per session in `runs/` · Perturbation checks: `tests/test_perturbation.py` (lower the cap, watch a succeeding session cap)
- Source pack: `sources/` (01-post · 02-poc-brief · 03-implementation · 04-run-evidence · 05-charts)
- Data: `data/` · Charts: `charts/` (PNG in this folder; the chart also renders inside the executed notebook below). All data synthetic; demonstration outputs labelled ILLUSTRATIVE.
- Study artifacts: NotebookLM notebook verified 2026-11-01 in the re-pointed account — "Production Rules for Talking Systems" (5 sources: the five-part pack in `sources/`; sharing set to anyone-with-link, view-only): https://notebook.google.com/notebook/df48e9d9-f54a-4c21-bab2-db83847cd951 (a Google sign-in is required to view it). All three Studio artifacts were generated and harvested verbatim into `study/` — Briefing Doc "Executive Summary: Production Rules for Talking AI Systems" · "Study Guide: Production Rules for Talking Systems" · FAQ "Enterprise Production Engineering for Agentic Systems: Frequently Asked Questions & Operational Reference" (via the Studio's custom report route). Note: the generated Study Guide is internally inconsistent on one figure (its answer key totals the run at 13.9 s; its appendix totals 14.40 s) — reproduced as generated and flagged in study/study-guide.md; the run's own evidence (2.50+0.90+3.50+5.40+2.10) sums to 14.40 s.
- Status: built and staged locally 2026-11-01 — awaiting Sam 4's sign for the Batch 2 (10–12) batch under the preview → sign → push gate; not yet pushed.

**▸ GAI OBSERVE LLC · POC Learning Lab**

## Jupyter / Colab book

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/GAI-Engineering/poc-learning-lab/blob/main/notebooks/11-production-rules/11-production-rules.ipynb)

Runnable Jupyter book for this POC: `11-production-rules.ipynb` in this folder — self-contained, executed end-to-end locally with the recorded outputs in place (the Colab badge goes live when this batch is pushed after sign-off). Pipeline: NotebookLM notebook (knowledge + study materials) -> decks/video -> this Colab book, enriched from the NotebookLM harvest in the next stage.
