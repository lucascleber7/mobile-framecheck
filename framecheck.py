"""Analyze frame-duration CSV recordings without dependencies."""
import argparse
import csv
import json
import math
import statistics
import sys
from pathlib import Path


def valid(value):
    return math.isfinite(value) and value > 0


def parse_csv(stream):
    reader = csv.DictReader(stream)
    if not reader.fieldnames or "frame_ms" not in reader.fieldnames:
        raise ValueError("CSV must contain a frame_ms column (milliseconds)")
    result = []
    for line, row in enumerate(reader, 2):
        try:
            value = float(row["frame_ms"])
            if not valid(value):
                raise ValueError
        except (TypeError, ValueError):
            raise ValueError(f"Invalid frame_ms at CSV line {line}") from None
        result.append(value)
    if not result:
        raise ValueError("CSV has no frame samples")
    return result


def summarize(samples, target_fps=60):
    values = list(samples)
    if not valid(target_fps) or not values or any(not valid(x) for x in values):
        raise ValueError("Expected positive finite frame durations and target FPS")
    ordered = sorted(values)
    mean = statistics.fmean(values)
    budget = 1000 / target_fps
    def pct(p):
        return ordered[math.ceil(len(ordered)*p)-1]
    over = sum(x > budget + 1e-9 for x in values)
    return {
        "frames": len(values), "recording_seconds": sum(values) / 1000,
        "average_fps": 1000 / mean, "mean_ms": mean,
        "p50_ms": statistics.median(ordered), "p95_ms": pct(.95),
        "p99_ms": pct(.99), "worst_ms": ordered[-1],
        "target_fps": target_fps, "budget_ms": budget,
        "over_budget_frames": over, "over_budget_pct": 100 * over / len(values),
    }


def compare(before, after):
    if before["target_fps"] != after["target_fps"]:
        raise ValueError("Compare recordings against the same target FPS")
    return {
        "mean_ms_change_pct": 100 * (after["mean_ms"] / before["mean_ms"] - 1),
        "average_fps_change_pct": 100 * (after["average_fps"] / before["average_fps"] - 1),
        "p99_ms_change_pct": 100 * (after["p99_ms"] / before["p99_ms"] - 1),
        "over_budget_change_percentage_points": after["over_budget_pct"] - before["over_budget_pct"],
    }


def load(path, target):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        return summarize(parse_csv(stream), target)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="Frame duration CSV")
    parser.add_argument("--compare", metavar="AFTER_CSV", help="Compare a second recording")
    parser.add_argument("--target", type=float, default=60, help="Target frames per second")
    args = parser.parse_args(argv)
    try:
        before = load(args.csv, args.target)
        output = before
        if args.compare:
            after = load(args.compare, args.target)
            output = {"before": before, "after": after, "change": compare(before, after)}
        print(json.dumps(output, indent=2, allow_nan=False))
    except (ValueError, OSError) as error:
        parser.exit(2, f"error: {error}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
