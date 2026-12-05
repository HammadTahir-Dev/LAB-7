import json
import sys
import time
import tracemalloc

from app.orders import parse_orders

SAMPLE = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(5000)]

tracemalloc.start()
times = []
peak_memory = 0
for _ in range(200):
    start = time.perf_counter()
    parse_orders(SAMPLE)
    elapsed_ms = (time.perf_counter() - start) * 1000
    times.append(elapsed_ms)
    _, peak = tracemalloc.get_traced_memory()
    peak_memory = max(peak_memory, peak)
tracemalloc.stop()

times.sort()
p95 = times[int(0.95 * 200) - 1]
p99 = times[int(0.99 * 200) - 1]
output = {
    "p95_ms": p95,
    "p99_ms": p99,
    "mean_ms": sum(times) / len(times),
    "peak_memory_bytes": peak_memory,
}
with open(sys.argv[1], "w", encoding="utf-8") as result_file:
    json.dump(output, result_file)
