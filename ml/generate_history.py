import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600
df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
    "test_duration_trend": rng.uniform(-1.0, 3.0, n).round(3),
    "author_recent_commits": rng.integers(0, 20, n),
})

score = (
    0.04 * df["files_changed"]
    + 0.0015 * df["lines_changed"]
    + 0.25 * df["deps_updated"]
    + 0.18 * df["test_duration_trend"]
    + 0.02 * df["author_recent_commits"]
    - 3.2
)
probability = 1 / (1 + np.exp(-score))
df["failed"] = (rng.random(n) < probability).astype(int)
df.to_csv("ml/build_history.csv", index=False)

fail_rates = [0.0, 0.15, 0.30, 0.45, 0.40]
test_rows = []
for test_index, test_name in enumerate([f"test_{i}" for i in range(1, 6)]):
    for run in range(1, 21):
        result = "fail" if rng.random() < fail_rates[test_index] else "pass"
        test_rows.append({"test": test_name, "run": run, "result": result})

pd.DataFrame(test_rows).to_csv("ml/test_runs.csv", index=False)
