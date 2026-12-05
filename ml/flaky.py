import pandas as pd

df = pd.read_csv("ml/test_runs.csv").sort_values(["test", "run"])
df["fail"] = (df["result"] == "fail").astype(int)

flip_rates = {}
for test_name, group in df.groupby("test"):
    flips = int(group["fail"].diff().fillna(0).ne(0).sum())
    flip_rates[test_name] = flips / (len(group) - 1)

ranked = sorted(flip_rates.items(), key=lambda item: item[1], reverse=True)
print("Flaky test ranking:")
for test_name, rate in ranked:
    print(f"{test_name}: {rate:.3f}")

with open("quarantine.txt", "w", encoding="utf-8") as quarantine:
    quarantine.write("".join(f"{test_name}\n" for test_name, rate in ranked if rate >= 0.20))
