#!/usr/bin/env python3
"""POC 08 - Termination Is a Contract.
A benefits-eligibility navigator whose stopping rules are designed
before its first question. Four stop conditions, all typed:
- STALE_REQUEST_REFUSED: the request is older than the data it would
  be worked from - refused at turn zero, never looped over.
- HANDOFF_TO_HUMAN: the applicant asks for a human - an OR gate, the
  first condition to fire wins, available at every turn.
- SIGNAL: completion requires an AND gate - every required field
  collected AND the navigator's typed completion signal.
- CAP_TURNS: a hard turn budget that always fires, no matter what.
Every session ends in exactly one typed exit; which condition fired is
logged per session - it is diagnostic gold. The navigator explains
options and paperwork; eligibility decisions stay with the agency.
Deterministic stub: no live model. Cases are read from data/cases.json
- the data file is the single source; every figure is computed from it.
"""
import csv
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))  # repo root for kit/
from kit.transcript import TranscriptStore
from kit.termination import Termination

SIGNAL = "NAVIGATION COMPLETE"


def run_session(case, required, max_turns, stale_after):
    """Run one scripted session. The budget is enforced inside the
    loop. Returns (transcript, row) with the typed exit that fired."""
    t = TranscriptStore()
    sid = case["session_id"]
    # OR gate, checked before the first question: stale data refuses.
    if case["request_age_days"] > stale_after:
        t.append("Navigator", "exit",
                 f"request is {case['request_age_days']} days old (limit {stale_after}) - "
                 "refused as stale; a fresh request must be opened")
        return t, {"session": sid, "turns": 0, "terminated_by": "STALE_REQUEST_REFUSED",
                   "outcome": "refused - stale request, no session held"}
    term = Termination(max_turns=max_turns, signal=SIGNAL)
    collected = {}
    turns = 0
    terminated_by = None
    for event in case["script"]:
        turns += 1
        if term.check(f"turn-{turns}") == "CAP_TURNS":
            terminated_by = "CAP_TURNS"
            t.append("Navigator", "exit",
                     f"turn budget {max_turns} reached with fields "
                     f"{sorted(set(required) - set(collected))} still missing")
            break
        if event.get("request") == "human":
            terminated_by = "HANDOFF_TO_HUMAN"
            t.append("Applicant", "request", "please connect me to a caseworker")
            t.append("Navigator", "exit", "handing to a human caseworker now - "
                     "the collected fields travel with the handoff")
            break
        if event.get("request") == "repeat":
            t.append("Applicant", "message", "can you explain that again?")
            t.append("Navigator", "message",
                     "of course - I still need: " +
                     ", ".join(sorted(set(required) - set(collected))))
            continue
        for field, value in event.get("answer", {}).items():
            collected[field] = value
            t.append("Applicant", "answer", f"{field} = {value}")
    if terminated_by is None:
        # AND gate: ALL required fields AND the typed signal - either
        # one alone does not complete a session.
        if all(f in collected for f in required):
            t.append("Navigator", "signal", SIGNAL)
            terminated_by = term.check(SIGNAL) or "SIGNAL"
        else:
            terminated_by = "INCOMPLETE"
            t.append("Navigator", "exit",
                     "script ended with fields missing: " +
                     ", ".join(sorted(set(required) - set(collected))))
    outcome = {"SIGNAL": "completed - summary offered, decision stays with the agency",
               "CAP_TURNS": "capped - session closed by the budget, fields missing",
               "HANDOFF_TO_HUMAN": "handed to a human caseworker at the applicant's request",
               "INCOMPLETE": "ended without completing - fields missing"}[terminated_by]
    return t, {"session": sid, "turns": turns, "terminated_by": terminated_by,
               "outcome": outcome}


def run_all(data):
    transcripts, rows = {}, []
    for case in data["sessions"]:
        t, row = run_session(case, data["required_fields"], data["max_turns"],
                             data["stale_after_days"])
        transcripts[case["session_id"]] = t
        rows.append(row)
    return transcripts, rows


def main():
    base = Path(__file__).resolve().parents[1]
    data = json.loads((base / "data" / "cases.json").read_text(encoding="utf-8"))
    transcripts, rows = run_all(data)
    for sid, t in transcripts.items():
        t.save_jsonl(base / "runs" / f"transcript-{sid}.jsonl")
    with open(base / "runs" / "sessions.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["session", "turns", "terminated_by", "outcome"])
        for r in rows:
            w.writerow([r["session"], r["turns"], r["terminated_by"], r["outcome"]])
    for r in rows:
        print(f"{r['session']}: turns={r['turns']} terminated_by={r['terminated_by']} - {r['outcome']}")
    ended = sum(1 for r in rows if r["terminated_by"] != "INCOMPLETE")
    print(f"sessions={len(rows)} every session ended in a typed exit: {ended == len(rows)} "
          "- completed, capped, handed to a human, or refused. Never abandoned.")


if __name__ == "__main__":
    main()
