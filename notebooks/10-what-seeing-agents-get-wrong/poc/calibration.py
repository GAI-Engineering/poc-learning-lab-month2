#!/usr/bin/env python3
"""POC 10 - What Seeing Agents Get Wrong (calibration).
A seeing agent's stated confidence is treated as a claim and audited
against labelled ground truth on a synthetic set of wound-care photo
check-ins. The run groups claims into confidence buckets and compares
mean stated confidence with actual accuracy in each bucket, splits
accuracy by whether the input was degraded (low light / blur, named in
the input), and applies the standing rule: a claim stands only if the
input is not degraded AND a differently-worded second reading agrees -
otherwise it is escalated to a nurse. The agent flags; the nurse
decides; a degraded photo is escalated, never auto-cleared.
Deterministic stub: no live model. The case file is the single source;
every figure below is computed from it.
"""
import csv
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))  # repo root for kit/
from kit.transcript import TranscriptStore

BUCKETS = [(0.90, 1.01, "0.90-1.00"), (0.80, 0.90, "0.80-0.89"),
           (0.70, 0.80, "0.70-0.79"), (0.50, 0.70, "0.50-0.69")]

def bucket_of(conf):
    for lo, hi, label in BUCKETS:
        if lo <= conf < hi:
            return label
    return "below-0.50"

CLAIM_FIELDS = ["claim_id", "region", "stated_confidence", "correct", "degraded", "second_agrees"]

def check_claims(data):
    """Name every missing field before the run starts (G8): an edited
    case file fails with a readable message, never a raw KeyError mid-run."""
    if "claims" not in data:
        raise ValueError("cases.json is missing: claims")
    missing = [f"claims[{n}] ({c.get('claim_id', '?')}).{f}"
               for n, c in enumerate(data["claims"]) for f in CLAIM_FIELDS if f not in c]
    if missing:
        raise ValueError("cases.json is missing: " + ", ".join(missing))

def run_calibration(data):
    """Returns (transcript, claim_rows, bucket_rows, summary)."""
    check_claims(data)
    t = TranscriptStore()
    rows = []
    for c in data["claims"]:
        if c["degraded"]:
            disp = "ESCALATED_TO_NURSE"
            why = "degraded input named - never auto-cleared"
        elif not c["second_agrees"]:
            disp = "ESCALATED_TO_NURSE"
            why = "second reading disagreed - disagreement is the map of weak ground"
        else:
            disp = "STANDS"
            why = "not degraded; second reading agreed"
        rows.append({**c, "bucket": bucket_of(c["stated_confidence"]),
                     "disposition": disp})
        t.append("Calibration", "claim",
                 f"{c['claim_id']} {c['region']}: stated {c['stated_confidence']:.2f} "
                 f"correct={c['correct']} degraded={c['degraded']} -> {disp} ({why})")
    buckets = []
    for _, _, label in BUCKETS:
        members = [r for r in rows if r["bucket"] == label]
        if not members:
            continue
        mean_conf = sum(r["stated_confidence"] for r in members) / len(members)
        acc = sum(1 for r in members if r["correct"]) / len(members)
        buckets.append({"bucket": label, "n": len(members),
                        "mean_confidence": round(mean_conf, 2),
                        "accuracy": round(acc, 2),
                        "gap": round(mean_conf - acc, 2)})
        t.append("Calibration", "bucket",
                 f"{label}: n={len(members)} mean stated {mean_conf:.2f} "
                 f"vs accuracy {acc:.2f} (gap {mean_conf-acc:+.2f})")
    deg = [r for r in rows if r["degraded"]]
    clean = [r for r in rows if not r["degraded"]]
    summary = {
        "n": len(rows),
        "mean_confidence": round(sum(r["stated_confidence"] for r in rows) / len(rows), 2),
        "accuracy": round(sum(1 for r in rows if r["correct"]) / len(rows), 2),
        "degraded_n": len(deg),
        "degraded_accuracy": round(sum(1 for r in deg if r["correct"]) / len(deg), 2) if deg else None,
        "clean_n": len(clean),
        "clean_accuracy": round(sum(1 for r in clean if r["correct"]) / len(clean), 2) if clean else None,
        "escalated": sum(1 for r in rows if r["disposition"] == "ESCALATED_TO_NURSE"),
    }
    return t, rows, buckets, summary

def main():
    base = Path(__file__).resolve().parents[1]
    data = json.loads((base / "data" / "cases.json").read_text(encoding="utf-8"))
    t, rows, buckets, s = run_calibration(data)
    t.save_jsonl(base / "runs" / "transcript-01.jsonl")
    with open(base / "runs" / "claims.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["claim_id", "region", "bucket", "stated_confidence", "correct", "degraded", "second_agrees", "disposition"])
        for r in rows:
            wr.writerow([r["claim_id"], r["region"], r["bucket"], f"{r['stated_confidence']:.2f}", r["correct"], r["degraded"], r["second_agrees"], r["disposition"]])
    with open(base / "runs" / "calibration.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["bucket", "n", "mean_confidence", "accuracy", "gap"])
        for b in buckets:
            wr.writerow([b["bucket"], b["n"], f"{b['mean_confidence']:.2f}", f"{b['accuracy']:.2f}", f"{b['gap']:.2f}"])
    print(f"claims={s['n']} mean stated confidence={s['mean_confidence']:.2f} accuracy={s['accuracy']:.2f} gap={s['mean_confidence']-s['accuracy']:+.2f}")
    for b in buckets:
        print(f"bucket {b['bucket']}: n={b['n']} stated {b['mean_confidence']:.2f} vs accuracy {b['accuracy']:.2f}")
    print(f"degraded inputs: n={s['degraded_n']} accuracy={s['degraded_accuracy']:.2f} | clean inputs: n={s['clean_n']} accuracy={s['clean_accuracy']:.2f}")
    print(f"escalated to a nurse={s['escalated']} of {s['n']} (degraded or second reading disagreed)")
    print("TERMINATION: SIGNAL (calibration table complete; escalations handed to a nurse)")

if __name__ == "__main__":
    main()
