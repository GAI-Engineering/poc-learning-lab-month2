# 09 — Four Ways Conversations Break


**MODE: INTERIM (stub)** — scripted demonstration; figures ILLUSTRATIVE, never quoted as findings. FINAL = a complete end-to-end run (real model, recorded transcript, figures nobody typed in).
**The idea to steal:** Success Theatre

A fault-injection harness that breaks a scripted two-agent loop five ways, diagnoses each from its transcript, fixes it with one prevention rule, and re-runs: signal mismatch (6 turns to the cap → 1 turn on signal), context overflow (14 turns, 4 generic replies, no error → summarised at turn 8), infinite loop (8 turns → repeat detector at 3), executor down (6 retries → circuit breaker at 2) — and the fifth failure, success theatre: a run that ends cleanly on signal in 2 turns with a wrong answer (claimed 1050.00; the rows sum to 1100.00), caught only by a check outside the conversation. **ILLUSTRATIVE — scripted demonstration:** the faults are injected by construction; the turn counts show each failure's shape, not incident statistics.

- Runnable build: `poc/` — run receipt: `runs/run-01.txt` + one transcript per scenario per mode in `runs/` · Perturbation checks: `tests/test_perturbation.py` (correct the claimed total, watch the theatre check pass)
- Source pack: `sources/` (01-post · 02-poc-brief · 03-implementation · 04-run-evidence · 05-charts)
- Data: `data/` · Charts: `charts/` (PNG in this folder; the chart also renders inside the executed notebook below). All data synthetic; demonstration outputs labelled ILLUSTRATIVE.
- Study artifacts: NotebookLM notebook creation for this POC is part of the Day 3 batch — link recorded here when the notebook is verified. `study/` transfer follows the NotebookLM harvest. NotebookLM creation attempted again 2026-10-27 09:00 ET and BLOCKED: Google rejected the saved login for the NotebookLM account ('Wrong password') — no notebook was created; creation resumes once the founder updates the saved login.
- Status: built and staged locally 2026-10-27 — awaiting Sam 4's sign for the Day 3 batch under the preview → sign → push gate; not yet pushed.

**▸ GAI OBSERVE LLC · POC Learning Lab**

## Jupyter / Colab book

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/GAI-Engineering/poc-learning-lab/blob/main/notebooks/09-four-ways-conversations-break/09-four-ways-conversations-break.ipynb)

Runnable Jupyter book for this POC: `09-four-ways-conversations-break.ipynb` in this folder — self-contained, executed end-to-end locally with the recorded outputs in place (the Colab badge goes live when this batch is pushed after sign-off). Pipeline: NotebookLM notebook (knowledge + study materials) -> decks/video -> this Colab book, enriched from the NotebookLM harvest in the next stage.
