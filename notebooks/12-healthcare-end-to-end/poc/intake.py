#!/usr/bin/env python3
"""POC 12 - Sector Build: Healthcare, End to End.
Referral-intake pipeline over synthetic letters. A seeing/extraction
step reads each letter's fields WITH their evidence (region + quote);
a matching step proposes a specialty and the first available slot;
a human staff member confirms, corrects or holds before anything is
booked. The frame plus the conversation is the audit trail: every step
is written to one transcript. Guardrail: no diagnosis, no triage
decision, no record change by an agent - urgency is carried exactly
as the referrer stated it, never assessed by the system. The human
is not the fallback; the clinician's minute is the product.
Deterministic stub: no live model. The letter file is the source.
"""
import csv
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))  # repo root for kit/
from kit.transcript import TranscriptStore

def run_intake(data):
    """Returns (transcript, rows). One row per letter, computed."""
    t = TranscriptStore()
    rows = []
    required = data["required_fields"]
    for letter in data["letters"]:
        lid = letter["letter_id"]
        found, missing = [], []
        for name in required:
            f = letter["fields"].get(name)
            if f:
                found.append(name)
                t.append("Extractor", "field",
                         f"{lid} {name} = {f['value']} [evidence: {f['region']} - \"{f['quote']}\"]")
            else:
                missing.append(name)
                t.append("Extractor", "missing", f"{lid} {name}: NOT FOUND in the letter - held, never guessed")
        if missing:
            proposed_specialty, slot, status = "", "", "HELD_INCOMPLETE"
            t.append("Matcher", "hold", f"{lid}: no slot proposed - missing {', '.join(missing)}")
        else:
            proposed_specialty = letter["fields"]["specialty_requested"]["value"]
            slot = data["slots"][proposed_specialty][0]
            status = "PROPOSED_AWAITING_HUMAN"
            t.append("Matcher", "proposal", f"{lid}: proposed {proposed_specialty} at {slot} - awaiting human confirm")
        decision = letter["human_decision"]
        final_specialty, final_slot = proposed_specialty, slot
        if status == "HELD_INCOMPLETE":
            final_status = "HELD_INCOMPLETE"
        elif decision == "CONFIRM":
            final_status = "CONFIRMED_FOR_BOOKING"
        elif decision == "CORRECT":
            final_specialty = letter["corrected_specialty"]
            final_slot = data["slots"][final_specialty][0]
            final_status = "CORRECTED_AND_CONFIRMED"
        else:
            final_status = "HELD_BY_HUMAN"
        t.append("Human staff", "decision",
                 f"{lid}: {decision} -> {final_status} (specialty {final_specialty or 'none'}, slot {final_slot or 'none'}) - the system books nothing itself")
        rows.append({"letter": lid, "fields_required": len(required),
                     "fields_found": len(found), "missing": ";".join(missing),
                     "proposed_specialty": proposed_specialty, "proposed_slot": slot,
                     "human_decision": decision, "final_specialty": final_specialty,
                     "final_slot": final_slot, "final_status": final_status})
    return t, rows

def main():
    base = Path(__file__).resolve().parents[1]
    data = json.loads((base / "data" / "letters.json").read_text(encoding="utf-8"))
    t, rows = run_intake(data)
    t.save_jsonl(base / "runs" / "transcript-01.jsonl")
    with open(base / "runs" / "intake.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["letter", "fields_required", "fields_found", "missing", "proposed_specialty", "proposed_slot", "human_decision", "final_specialty", "final_slot", "final_status"])
        for r in rows:
            wr.writerow([r["letter"], r["fields_required"], r["fields_found"], r["missing"], r["proposed_specialty"], r["proposed_slot"], r["human_decision"], r["final_specialty"], r["final_slot"], r["final_status"]])
    for r in rows:
        print(f"{r['letter']}: fields {r['fields_found']}/{r['fields_required']} missing={r['missing'] or 'none'} -> {r['final_status']} ({r['final_specialty'] or 'no specialty'}, {r['final_slot'] or 'no slot'})")
    print(f"letters={len(rows)} confirmed_or_corrected={sum(1 for r in rows if r['final_status'] in ('CONFIRMED_FOR_BOOKING','CORRECTED_AND_CONFIRMED'))} held={sum(1 for r in rows if r['final_status'].startswith('HELD'))}")
    print("TERMINATION: SIGNAL (intake complete; every letter confirmed, corrected or held by a human)")

if __name__ == "__main__":
    main()
