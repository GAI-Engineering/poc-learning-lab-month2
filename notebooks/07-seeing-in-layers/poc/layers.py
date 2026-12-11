#!/usr/bin/env python3
"""POC 07 - Seeing in Layers.
A perception pipeline over one synthetic evidence-room scene, in three
layers: semantic (what class is each thing), instance (which individual
things, counted), panoptic/relations (how the pieces sit together - a
scene graph a talking agent can reason over). Layers review the layer
beneath: any reading under the confidence threshold goes to an appeal
pass (a second reading), and whatever the appeal cannot settle is
escalated to a human officer. Cross-checks against the custody log are
part of the run: a visible item with no log entry, and a log entry with
no visible item, are both findings - never silently reconciled.
Documentation only: no identification of people, no conclusions about
any case, every flag human-verified. Deterministic stub: no live model.
The scene is read from data/scenes.json - the data file is the single
source for the run; every figure below is computed from it.
"""
import csv
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))  # repo root for kit/
from kit.transcript import TranscriptStore


def load_scene(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


SCENE_FIELDS = ("threshold", "items", "log_entries")
ITEM_FIELDS = ("item_id", "label", "shelf", "item_class", "conf_semantic",
               "conf_instance", "appeal_confidence", "relations")


def check_scene(scene):
    """Name every missing field before the run starts (G8): an edited
    scene fails with a readable message, never a raw KeyError mid-run."""
    missing = [f for f in SCENE_FIELDS if f not in scene]
    for n, it in enumerate(scene.get("items", [])):
        missing += [f"items[{n}] ({it.get('item_id', '?')}).{f}"
                    for f in ITEM_FIELDS if f not in it]
    if missing:
        raise ValueError("scene is missing required field(s): " + ", ".join(missing))


def run_layers(scene):
    """Run the three layers plus the appeal pass over `scene`.
    Returns (transcript, rows, summary): one inventory row per item,
    computed from the scene data - nothing typed in after the fact."""
    check_scene(scene)
    t = TranscriptStore()
    threshold = scene["threshold"]
    items = scene["items"]
    log = set(scene["log_entries"])

    # Layer 1 - semantic: every region gets a class.
    class_counts = {}
    for it in items:
        class_counts[it["item_class"]] = class_counts.get(it["item_class"], 0) + 1
    t.append("Layer-1 semantic", "classes",
             "; ".join(f"{k} x{v}" for k, v in sorted(class_counts.items())))

    # Layer 2 - instance: individuals, counted and cross-checked
    # against the custody log in both directions.
    seen_ids = {it["item_id"] for it in items}
    visual_only = sorted(seen_ids - log)
    log_only = sorted(log - seen_ids)
    t.append("Layer-2 instance", "count",
             f"{len(items)} individual items counted across "
             f"{len({it['shelf'] for it in items})} shelves")
    for item_id in visual_only:
        t.append("Layer-2 instance", "flag",
                 f"{item_id}: visible in the scene but NOT in the custody log - officer to verify")
    for entry_id in log_only:
        t.append("Layer-2 instance", "flag",
                 f"{entry_id}: in the custody log but NOT visible in the scene - officer to verify")

    # Layer 3 - panoptic/relations, then the appeal pass: a reading
    # under threshold is re-read once; still under threshold, it is
    # escalated to a human - the layer does not guess harder.
    rows = []
    appeals = confirmed = escalated = 0
    for it in items:
        first = min(it["conf_semantic"], it["conf_instance"])
        t.append("Layer-3 relations", "scene-graph",
                 f"{it['item_id']} {it['label']}: " + ", ".join(it["relations"]))
        if first < threshold:
            appeals += 1
            second = it["appeal_confidence"]
            if second is not None and second >= threshold:
                final_conf, status = second, "CONFIRMED_ON_APPEAL"
                confirmed += 1
            else:
                final_conf, status = (second if second is not None else first), "ESCALATED_TO_HUMAN"
                escalated += 1
            t.append("Appeal pass", "re-check",
                     f"{it['item_id']}: first reading {first:.2f} < {threshold:.2f} -> "
                     f"second reading {final_conf:.2f} -> {status}")
        else:
            final_conf, status = first, "ACCEPTED"
        log_status = "in log" if it["item_id"] in log else "VISUAL ONLY - not in log"
        if log_status != "in log":
            status += " + LOG MISMATCH"
        rows.append({"item": it["item_id"], "label": it["label"], "shelf": it["shelf"],
                     "item_class": it["item_class"], "first_confidence": first,
                     "final_confidence": final_conf, "appeal": status,
                     "log_status": log_status})
    summary = {"items": len(items), "classes": class_counts, "appeals": appeals,
               "confirmed_on_appeal": confirmed, "escalated": escalated,
               "visual_only": visual_only, "log_only": log_only}
    return t, rows, summary


def main():
    base = Path(__file__).resolve().parents[1]
    scene = load_scene(base / "data" / "scenes.json")
    t, rows, s = run_layers(scene)
    t.save_jsonl(base / "runs" / "transcript-01.jsonl")
    with open(base / "runs" / "inventory.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["item", "label", "shelf", "class", "first_confidence",
                    "final_confidence", "appeal", "log_status"])
        for r in rows:
            w.writerow([r["item"], r["label"], r["shelf"], r["item_class"],
                        f"{r['first_confidence']:.2f}", f"{r['final_confidence']:.2f}",
                        r["appeal"], r["log_status"]])
    print(f"scene {scene['scene_id']}: {s['items']} items in classes "
          + ", ".join(f"{k} x{v}" for k, v in sorted(s["classes"].items())))
    print(f"appeals={s['appeals']} confirmed_on_appeal={s['confirmed_on_appeal']} "
          f"escalated_to_human={s['escalated']}")
    print(f"log cross-check: visual-only={s['visual_only']} log-only={s['log_only']} "
          "- both are flags for the officer, not conclusions")
    for r in rows:
        print(f"{r['item']} {r['label']}: {r['first_confidence']:.2f} -> "
              f"{r['final_confidence']:.2f} [{r['appeal']}] ({r['log_status']})")
    print("TERMINATION: SIGNAL (scene graph complete; escalations handed to a human)")


if __name__ == "__main__":
    main()
