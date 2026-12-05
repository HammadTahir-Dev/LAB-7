# Optional helper: overwrite current measurements with a deliberately failing result.
import json

with open("perf/current.json", "w", encoding="utf-8") as output:
    json.dump({"p95_ms": 25.0, "p99_ms": 35.0, "peak_memory_bytes": 1300000}, output)
