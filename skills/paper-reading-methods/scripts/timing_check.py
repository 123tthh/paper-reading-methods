"""Paired synthetic timing experiment. No robot, model, files or network required."""

import argparse
import csv
import json
import sys
from statistics import median

FRAME = 100
BATCH = 4 * FRAME
PROCESSING = 40
TICK = 20
MODES = ("batch", "stream")
GATES = ("boundary", "next_tick")


def next_tick(t, period):
    """First tick at or after t, including a simultaneous event."""
    return ((t + period - 1) // period) * period


def trial(phase, mode, gate, deadline):
    # The event persists. Detection is perfect on the first relevant frame.
    captured = next_tick(phase, FRAME)
    seen = next_tick(captured, BATCH) if mode == "batch" else captured
    ready = seen + PROCESSING
    # The slow consumer accepts commands only at 440, 840, ... ms.
    if gate == "boundary":
        adopted = next_tick(ready - PROCESSING, BATCH) + PROCESSING
    else:
        adopted = next_tick(ready, TICK)
    cutoff = phase + deadline
    return dict(phase_ms=phase, delivery=mode, gate=gate, capture_ms=captured,
                seen_ms=seen, ready_ms=ready, adopted_ms=adopted,
                cutoff_ms=cutoff, in_time=adopted < cutoff)


def summarize(rows, deadline):
    groups = {}
    for gate in GATES:
        for mode in MODES:
            group = [r for r in rows if (r["delivery"], r["gate"]) == (mode, gate)]
            groups[mode, gate] = {r["phase_ms"]: r for r in group}
    result = {"source": "synthetic", "deadline_ms": deadline, "paired_phases": BATCH,
              "frame_ms": FRAME, "batch_ms": BATCH, "processing_ms": PROCESSING,
              "tick_ms": TICK, "conditions": [], "stream_vs_batch": {}}
    for (mode, gate), grp in groups.items():
        result["conditions"].append(dict(
            delivery=mode, gate=gate,
            median_seen_lag_ms=median(r["seen_ms"] - t for t, r in grp.items()),
            median_adopted_lag_ms=median(r["adopted_ms"] - t for t, r in grp.items()),
            in_time=sum(r["in_time"] for r in grp.values()), total=len(grp)))
    for gate in GATES:
        a, b = groups["batch", gate], groups["stream", gate]
        differences = [int(b[t]["in_time"]) - int(a[t]["in_time"]) for t in a]
        result["stream_vs_batch"][gate] = dict(
            gained=differences.count(1), lost=differences.count(-1),
            tied=differences.count(0))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deadline-ms", type=int, default=180,
                        help="Adoption must be strictly earlier than event + this delay.")
    parser.add_argument("--rows", action="store_true", help="Print paired event logs as CSV.")
    args = parser.parse_args()
    if args.deadline_ms <= 0:
        parser.error("--deadline-ms must be positive")
    rows = [trial(phase, mode, gate, args.deadline_ms)
            for phase in range(1, BATCH + 1) for gate in GATES for mode in MODES]
    if args.rows:
        writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    else:
        print(json.dumps(summarize(rows, args.deadline_ms), indent=2))


if __name__ == "__main__":
    main()
