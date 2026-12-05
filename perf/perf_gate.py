import json
import os
import sys

P95_LIMIT = float(os.environ.get("P95_LIMIT", "0.10"))
P99_LIMIT = float(os.environ.get("P99_LIMIT", "0.20"))
MEMORY_LIMIT = float(os.environ.get("MEMORY_LIMIT", "0.15"))

with open("perf/baseline.json", encoding="utf-8") as baseline_file:
    baseline = json.load(baseline_file)
with open("perf/current.json", encoding="utf-8") as current_file:
    current = json.load(current_file)

failures = []
p95_ratio = (current["p95_ms"] - baseline["p95_ms"]) / baseline["p95_ms"]
p99_ratio = (current["p99_ms"] - baseline["p99_ms"]) / baseline["p99_ms"]
memory_ratio = (
    (current["peak_memory_bytes"] - baseline["peak_memory_bytes"])
    / baseline["peak_memory_bytes"]
)

mean_ratio = (current.get("mean_ms", current["p95_ms"])
              - baseline.get("mean_ms", baseline["p95_ms"])) / baseline.get("mean_ms", baseline["p95_ms"])

if p95_ratio > P95_LIMIT:
    failures.append(f"p95: {baseline['p95_ms']:.3f} ms -> {current['p95_ms']:.3f} ms")
if mean_ratio > float(os.environ.get("MEAN_LIMIT", "0.20")):
    failures.append(f"mean: {baseline.get('mean_ms', baseline['p95_ms']):.3f} ms -> {current.get('mean_ms', current['p95_ms']):.3f} ms")
if p99_ratio > P99_LIMIT:
    failures.append(f"p99: {baseline['p99_ms']:.3f} ms -> {current['p99_ms']:.3f} ms")
if memory_ratio > MEMORY_LIMIT:
    failures.append(
        f"peak memory: {baseline['peak_memory_bytes']} -> {current['peak_memory_bytes']} bytes"
    )

if failures:
    print("Performance gate failed:")
    print("\n".join(failures))
    sys.exit(1)
print("Performance OK")
