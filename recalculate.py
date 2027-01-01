#!/usr/bin/env python3
"""Derive throughput ratios and approximate durations from the published summaries."""
import csv
from pathlib import Path
root = Path(__file__).parent
with (root / "BENCHMARKS.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 4
for r in rows:
    gain = (float(r["reference_ms"]) / float(r["long_75s_ms"]) - 1) * 100
    print(f"GPU {r['gpu']}, {r['kernel']}: {gain:+.2f}% (rounded input durations)")
with (root / "P2P.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 2
for r in rows:
    ms = int(r["bytes"]) / (float(r["median_GB_per_s"]) * 1e9) * 1e3
    print(f"GPU {r['reader_gpu']} reads GPU {r['remote_gpu']}: {r['median_GB_per_s']} GB/s; approximately {ms:.6f} ms")
