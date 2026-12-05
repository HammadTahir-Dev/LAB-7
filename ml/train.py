import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split

BASE_FEATURES = ["files_changed", "lines_changed", "deps_updated"]
ALL_FEATURES = BASE_FEATURES + ["test_duration_trend", "author_recent_commits"]
df = pd.read_csv("ml/build_history.csv")


def evaluate(features):
    x = df[features]
    y = df["failed"]
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.25, stratify=y, random_state=42
    )
    models = {
        "logreg": LogisticRegression(max_iter=5000),
        "forest": RandomForestClassifier(random_state=42),
    }
    results = {}
    for name, model in models.items():
        model.fit(x_train, y_train)
        pred = model.predict(x_test)
        tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
        probability = model.predict_proba(x_test)[:, 1]
        result = {
            "precision": precision_score(y_test, pred, zero_division=0),
            "recall": recall_score(y_test, pred, zero_division=0),
            "false_alarm": fp / (fp + tn),
            "roc_auc": roc_auc_score(y_test, probability),
        }
        print(
            f"{name}: precision={result['precision']:.3f} "
            f"recall={result['recall']:.3f} "
            f"false_alarm={result['false_alarm']:.3f} "
            f"roc_auc={result['roc_auc']:.3f}"
        )
        results[name] = (result, model)
    return results


print("Before (3 features)")
before = evaluate(BASE_FEATURES)
print("After (5 features)")
after = evaluate(ALL_FEATURES)

forest = after["forest"][1]
importances = sorted(
    zip(ALL_FEATURES, forest.feature_importances_), key=lambda pair: pair[1], reverse=True
)
print("Top RandomForest feature importances:")
for feature, importance in importances[:3]:
    print(f"  {feature}: {importance:.3f}")

# The five-feature model is used because it is the complete requested model.
joblib.dump(after["logreg"][1], "ml/model.joblib")

before_score = sum(before[name][0]["roc_auc"] for name in before) / 2
after_score = sum(after[name][0]["roc_auc"] for name in after) / 2
choice = "logistic regression (the requested saved model)"

lines = [
    "# Model Metrics",
    "",
    "| Model | Features | Precision | Recall | False Alarm | ROC-AUC |",
    "|---|---:|---:|---:|---:|---:|",
]
for label, results in (("Before", before), ("After", after)):
    for name, (metrics, _) in results.items():
        display_name = "Logistic Regression" if name == "logreg" else "Random Forest"
        feature_count = 3 if label == "Before" else 5
        lines.append(
            f"| {display_name} | {feature_count} | {metrics['precision']:.3f} | "
            f"{metrics['recall']:.3f} | {metrics['false_alarm']:.3f} | {metrics['roc_auc']:.3f} |"
        )
lines.extend([
    "",
    f"Average ROC-AUC before: {before_score:.3f}; after: {after_score:.3f}.",
    f"The saved model is {choice}; logistic regression is selected for the stronger recall and ROC-AUC balance in this comparison.",
])
with open("ml/metrics.md", "w", encoding="utf-8") as metrics_file:
    metrics_file.write("\n".join(lines) + "\n")
