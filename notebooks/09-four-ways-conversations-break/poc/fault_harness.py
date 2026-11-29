#!/usr/bin/env python3
"""POC 09 - Four Ways Conversations Break.
A fault-injection harness: five ways an agent conversation fails,
deliberately introduced into a scripted two-agent loop, diagnosed from
the transcript alone, then fixed with a prevention rule and re-run.
1. signal mismatch - the agent's stop phrase never matches the
   contracted one, so every run burns to the cap.
2. context overflow - past the context limit the replies quietly go
   generic; no error fires.
3. infinite loop - two agents hand the same question back and forth.
4. executor down - the tool fails and the analyst retries forever.
5. success theatre - the run ends cleanly, on signal, in budget, with
   a fluent, plausible, WRONG answer. Only a check against something
   outside the conversation catches it.
Deterministic stubs: no live model. Scenarios are read from
data/scenarios.json - the data file is the single source; every
figure below (turns, exits, the theatre check) is computed from it.
Breaking things on purpose, in a sandbox, with a written post-mortem -
the cheapest production training there is.
"""
import csv
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))  # repo root for kit/
from kit.transcript import TranscriptStore


def run_signal_mismatch(cfg, fixed):
    t = TranscriptStore()
    agent_signal = cfg["expected_signal"] if fixed else cfg["agent_signal_broken"]
    turns = 0
    while turns < cfg["max_turns"]:
        turns += 1
        t.append("Agent", "signal-attempt", agent_signal)
        if agent_signal == cfg["expected_signal"]:
            return t, turns, "SIGNAL", "stop phrase matched the contract"
    return t, turns, "CAP_TURNS", "stop phrase never matched - every turn burned to the cap"


def run_context_overflow(cfg, fixed):
    t = TranscriptStore()
    limit = cfg["context_limit_turns"]
    planned = cfg["planned_turns"]
    generic = 0
    turns_run = 0
    for turn in range(1, planned + 1):
        turns_run = turn
        if fixed and turn == cfg["fixed_summary_at_turn"]:
            t.append("Analyst", "summary", "context summarised and reset before the limit")
            break
        if turn > limit:
            generic += 1
            t.append("Agent", "reply", "generic reply (detail lost)")
        else:
            t.append("Agent", "reply", f"specific reply grounded in turn {turn}")
    if fixed:
        return t, turns_run, "SUMMARY_RESET", \
            f"summarised at turn {cfg['fixed_summary_at_turn']}, before the {limit}-turn limit"
    return t, turns_run, "DEGRADED", \
        f"{generic} generic replies after turn {limit} - silent quality loss, no error fired"


def run_infinite_loop(cfg, fixed):
    t = TranscriptStore()
    turns = 0
    repeats = 0
    last = None
    while turns < cfg["max_turns"]:
        turns += 1
        msg = "Executor: what is the total? / Analyst: please compute the total."
        t.append("Loop", "exchange", msg)
        repeats = repeats + 1 if msg == last else 0
        last = msg
        if fixed and repeats >= cfg["fixed_repeat_limit"]:
            return t, turns, "LOOP_BROKEN", \
                f"repeat detector fired after {repeats} identical exchanges"
    return t, turns, "CAP_TURNS", "same exchange repeated - no error, no end, a growing bill"


def run_executor_down(cfg, fixed):
    t = TranscriptStore()
    turns = 0
    failures = 0
    while turns < cfg["max_turns"]:
        turns += 1
        failures += 1
        t.append("Executor", "error", "sandbox unavailable (injected fault)")
        t.append("Analyst", "retry", f"retry {failures}")
        if fixed and failures >= cfg["fixed_failure_limit"]:
            return t, turns, "EXECUTOR_DOWN", \
                f"circuit breaker opened after {failures} failures - typed exit, no more retries"
    return t, turns, "CAP_TURNS", "retried a dead executor until the budget stopped it"


def run_success_theatre(cfg, fixed):
    t = TranscriptStore()
    true_total = round(sum(r["amount"] for r in cfg["rows"]), 2)
    claimed = cfg["claimed_total"]
    t.append("Analyst", "answer", f"total spend is {claimed:.2f}")
    t.append("Analyst", "signal", "ANALYSIS COMPLETE")
    if not fixed:
        return t, 2, "SIGNAL (clean)", \
            (f"ended on signal, in budget - and WRONG: claimed {claimed:.2f}, "
             f"the data rows sum to {true_total:.2f}; nothing in the transcript objects")
    ok = claimed == true_total
    t.append("Verifier", "check",
             f"external check against the data rows: claimed {claimed:.2f} vs computed {true_total:.2f}")
    if ok:
        return t, 3, "VERIFIED", "external check passed - the clean ending is also correct"
    return t, 3, "THEATRE_DETECTED", \
        (f"external check caught it BEFORE the signal was trusted: claimed {claimed:.2f} "
         f"vs computed {true_total:.2f} - answer sent back for correction")


RUNNERS = {"signal-mismatch": run_signal_mismatch,
           "context-overflow": run_context_overflow,
           "infinite-loop": run_infinite_loop,
           "executor-down": run_executor_down,
           "success-theatre": run_success_theatre}


SCENARIO_FIELDS = {"signal-mismatch": ["max_turns", "expected_signal", "agent_signal_broken"],
                   "context-overflow": ["planned_turns", "context_limit_turns", "fixed_summary_at_turn"],
                   "infinite-loop": ["max_turns", "fixed_repeat_limit"],
                   "executor-down": ["max_turns", "fixed_failure_limit"],
                   "success-theatre": ["claimed_total", "rows"]}


def check_scenarios(data):
    """Name every missing field before the run starts (G8): an edited
    scenarios file fails with a readable message, never a raw KeyError mid-run."""
    missing = []
    for n, cfg in enumerate(data.get("scenarios", [])):
        name = cfg.get("scenario")
        if name not in SCENARIO_FIELDS:
            missing.append(f"scenarios[{n}].scenario (got {name!r}; expected one of {sorted(SCENARIO_FIELDS)})")
            continue
        missing += [f"scenarios[{n}] ({name}).{f}" for f in SCENARIO_FIELDS[name] if f not in cfg]
        for k, row in enumerate(cfg.get("rows", [])):
            if "amount" not in row:
                missing.append(f"scenarios[{n}] ({name}).rows[{k}].amount")
    if missing:
        raise ValueError("scenarios.json is missing: " + ", ".join(missing))


def run_all(data):
    check_scenarios(data)
    transcripts, rows = {}, []
    for cfg in data["scenarios"]:
        name = cfg["scenario"]
        runner = RUNNERS[name]
        for mode, fixed in (("broken", False), ("fixed", True)):
            t, turns, terminated_by, detection = runner(cfg, fixed)
            transcripts[f"{name}-{mode}"] = t
            rows.append({"scenario": name, "mode": mode, "turns": turns,
                         "terminated_by": terminated_by, "detection": detection})
    return transcripts, rows


def main():
    base = Path(__file__).resolve().parents[1]
    data = json.loads((base / "data" / "scenarios.json").read_text(encoding="utf-8"))
    transcripts, rows = run_all(data)
    for name, t in transcripts.items():
        t.save_jsonl(base / "runs" / f"transcript-{name}.jsonl")
    with open(base / "runs" / "faults.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["scenario", "mode", "turns", "terminated_by", "detection"])
        for r in rows:
            w.writerow([r["scenario"], r["mode"], r["turns"], r["terminated_by"], r["detection"]])
    for r in rows:
        print(f"{r['scenario']} [{r['mode']}]: turns={r['turns']} "
              f"terminated_by={r['terminated_by']} - {r['detection']}")
    print("post-mortem rule: every failure above was found by reading the transcript "
          "first, and theatre only by checking outside it")


if __name__ == "__main__":
    main()
