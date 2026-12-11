#!/usr/bin/env python3
"""POC 11 - Production Rules for Talking Systems.
The analyst-executor loop (POC 04) wrapped as a streaming service under
four non-negotiable rules: (1) a fresh team per request - built, run,
discarded, never shared between sessions; (2) results stream turn by
turn (here: one transcript per session, appended as the loop runs);
(3) a message cap on every team, every time - the cap is the budget
circuit breaker; (4) structured logging per session: turns, elapsed
time, cost and which termination fired, written to runs/sessions.csv.
Promises first, in numbers: a session ends by signal or by cap, and an
operator can price every session from the log alone.
Deterministic stub: no live model. Durations and token counts are
scripted per attempt in data/requests.json so the log is reproducible;
in a live service those columns carry measured values.
"""
import csv
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))  # repo root for kit/
from kit.transcript import TranscriptStore
from kit.termination import Termination

class AnalystExecutorTeam:
    """One team instance serves exactly one request, then is discarded."""
    def __init__(self, request, max_turns):
        self.request = request
        self.term = Termination(max_turns=max_turns, signal="ANALYSIS COMPLETE")
        self.transcript = TranscriptStore()
    def run(self):
        turns = elapsed = tokens = 0
        outcome = None
        for a in self.request["attempts"]:
            per_turn_s = a["duration_s"] / a["turns"]
            per_turn_tokens = a["tokens"] / a["turns"]
            for _ in range(a["turns"]):
                fired = self.term.check("ANALYSIS COMPLETE" if a["outcome"] == "SUCCESS" else "attempt")
                turns += 1; elapsed += per_turn_s; tokens += per_turn_tokens
                if fired == "CAP_TURNS":
                    outcome = "CAP_TURNS"; break
            self.transcript.append("Analyst-Executor", a["outcome"], a["detail"])
            if outcome == "CAP_TURNS":
                break
            if a["outcome"] == "SUCCESS":
                outcome = "SIGNAL"; break
        if outcome is None:
            outcome = "CAP_TURNS"
        return {"session": self.request["request_id"], "turns": turns,
                "elapsed_s": round(elapsed, 2), "tokens": int(round(tokens)),
                "terminated_by": outcome}, self.transcript

def run_service(data):
    """A fresh team per request; returns (session_rows, transcripts)."""
    rows, transcripts = [], {}
    price = data["price_per_1k_tokens"]
    for req in data["requests"]:
        team = AnalystExecutorTeam(req, data["max_turns"])
        row, transcript = team.run()
        row["cost_units"] = round(row["tokens"] / 1000 * price, 3)
        rows.append(row); transcripts[req["request_id"]] = transcript
    return rows, transcripts

def main():
    base = Path(__file__).resolve().parents[1]
    data = json.loads((base / "data" / "requests.json").read_text(encoding="utf-8"))
    rows, transcripts = run_service(data)
    for r in rows:
        transcripts[r["session"]].save_jsonl(base / "runs" / f"transcript-{r['session']}.jsonl")
    with open(base / "runs" / "sessions.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["session", "turns", "elapsed_s", "tokens", "cost_units", "terminated_by"])
        for r in rows:
            wr.writerow([r["session"], r["turns"], f"{r['elapsed_s']:.2f}", r["tokens"], f"{r['cost_units']:.3f}", r["terminated_by"]])
    for r in rows:
        print(f"{r['session']}: turns={r['turns']} elapsed={r['elapsed_s']:.2f}s tokens={r['tokens']} cost={r['cost_units']:.3f} -> {r['terminated_by']}")
    capped = [r["session"] for r in rows if r["terminated_by"] == "CAP_TURNS"]
    print(f"sessions={len(rows)} capped={capped} total_cost={sum(r['cost_units'] for r in rows):.3f} units - every session logged, none shared an instance")
    print("TERMINATION: SIGNAL (service run complete; each session ended by signal or by cap)")

if __name__ == "__main__":
    main()
