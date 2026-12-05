# Model Metrics

| Model | Features | Precision | Recall | False Alarm | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 3 | 0.682 | 0.763 | 0.365 | 0.741 |
| Random Forest | 3 | 0.680 | 0.671 | 0.324 | 0.720 |
| Logistic Regression | 5 | 0.659 | 0.711 | 0.378 | 0.730 |
| Random Forest | 5 | 0.676 | 0.632 | 0.311 | 0.679 |

Average ROC-AUC before: 0.730; after: 0.704.
The saved model is logistic regression (the requested saved model); logistic regression is selected for the stronger recall and ROC-AUC balance in this comparison.
