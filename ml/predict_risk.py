import os
import subprocess
import sys

import joblib
import pandas as pd

FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated",
    "test_duration_trend",
    "author_recent_commits",
]


def diff_features(base):
    result = subprocess.run(
        ["git", "diff", "--numstat", f"{base}...HEAD"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout

    files_changed = set()
    lines_changed = 0
    dependency_lines = 0
    for row in result.splitlines():
        parts = row.split("\t")
        if len(parts) != 3:
            continue
        added, deleted, path = parts
        files_changed.add(path)
        if added != "-":
            lines_changed += int(added)
        if deleted != "-":
            lines_changed += int(deleted)
        if path == "requirements.txt" or path.endswith("/requirements.txt"):
            if added != "-":
                dependency_lines += int(added)

    # Git provides no observed trend or author history in this local PR example.
    test_duration_trend = 0.0
    try:
        recent = subprocess.run(
            ["git", "rev-list", "--count", f"{base}..HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        author_recent_commits = int(recent or 0)
    except (subprocess.CalledProcessError, ValueError):
        author_recent_commits = 0

    return {
        "files_changed": len(files_changed),
        "lines_changed": lines_changed,
        "deps_updated": dependency_lines,
        "test_duration_trend": test_duration_trend,
        "author_recent_commits": author_recent_commits,
    }


base = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
feats = diff_features(base)
model = joblib.load("ml/model.joblib")
probability = float(model.predict_proba(pd.DataFrame([feats], columns=FEATURES))[0][1])

if probability < 0.30:
    level = "LOW"
elif probability < 0.60:
    level = "MEDIUM"
else:
    level = "HIGH"

reason_scores = model.coef_[0] * pd.Series(feats, dtype=float)
top_reasons = reason_scores.abs().sort_values(ascending=False).head(2).index.tolist()
print(f"Build risk: {level} ({probability:.4f})")
print("Top reasons: " + ", ".join(top_reasons))

comment = (
    f"## AI Build Risk: {level}\n\n"
    f"Failure probability: **{probability:.4f}**\n\n"
    f"Top signals: {', '.join(top_reasons)}\n"
)
with open("risk_comment.md", "w", encoding="utf-8") as report:
    report.write(comment)
with open("risk_level.txt", "w", encoding="utf-8") as risk_file:
    risk_file.write(level)

github_output = os.environ.get("GITHUB_OUTPUT")
if github_output:
    with open(github_output, "a", encoding="utf-8") as output:
        output.write(f"level={level}\n")
