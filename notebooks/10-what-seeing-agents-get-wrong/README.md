# 10 — What Seeing Agents Get Wrong


**MODE: INTERIM (stub)** — scripted demonstration; figures ILLUSTRATIVE, never quoted as findings. FINAL = a complete end-to-end run (real model, recorded transcript, figures nobody typed in).
**The idea to steal:** Confidence Is a Claim, Not a Feeling

A calibration run over 20 synthetic wound-care photo check-ins: each claim carries a stated confidence, and the run audits that confidence against labelled ground truth. **ILLUSTRATIVE — scripted demonstration:** mean stated confidence 0.79 against accuracy 0.60; degraded inputs scored 0.33 against 0.71 for clean inputs; 8 of 20 claims were escalated to a nurse under the rule that a claim stands only if the input is not degraded AND a differently-worded second reading agrees.

- Runnable build: `poc/` — run receipt: `runs/run-01.txt` + `runs/transcript-01.jsonl` · Perturbation checks: `tests/test_perturbation.py` (flip a label, watch a bucket's accuracy move)
- Source pack: `sources/` (01-post · 02-poc-brief · 03-implementation · 04-run-evidence · 05-charts)
- Data: `data/` · Charts: `charts/` (PNG in this folder; the chart also renders inside the executed notebook below). All data synthetic; demonstration outputs labelled ILLUSTRATIVE.
- Study artifacts: NotebookLM notebook verified 2026-11-01 in the re-pointed account — "What Seeing Agents Get Wrong" (5 sources: the five-part pack in `sources/`; sharing set to anyone-with-link, view-only): https://notebook.google.com/notebook/cef88413-165b-47ab-96ff-a134a96d8bc2 (a Google sign-in is required to view it). All three Studio artifacts were generated — Briefing Doc "Executive Briefing: Discipline in Vision AI Systems – Calibration, Failure Modes, and Operational Guardrails" · Study Guide "Comprehensive Study Guide: Calibration, Failure Modes, and Audit Practices for Seeing Agents" · FAQ "Frequently Asked Questions: Reliability, Calibration, and Auditability in Vision AI Agents" (via the Studio's custom report route). `study/` holds the harvested content digests for the three artifacts; their verbatim texts of record are in the notebook itself (the browser harvest returned digests, not full texts, for this notebook).
- Status: built and staged locally 2026-11-01 — awaiting Sam 4's sign for the Batch 2 (10–12) batch under the preview → sign → push gate; not yet pushed.

**▸ GAI OBSERVE LLC · POC Learning Lab**

## Jupyter / Colab book

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/GAI-Engineering/poc-learning-lab/blob/main/notebooks/10-what-seeing-agents-get-wrong/10-what-seeing-agents-get-wrong.ipynb)

Runnable Jupyter book for this POC: `10-what-seeing-agents-get-wrong.ipynb` in this folder — self-contained, executed end-to-end locally with the recorded outputs in place (the Colab badge goes live when this batch is pushed after sign-off). Pipeline: NotebookLM notebook (knowledge + study materials) -> decks/video -> this Colab book, enriched from the NotebookLM harvest in the next stage.
