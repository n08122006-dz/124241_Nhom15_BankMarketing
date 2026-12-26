"""Hai baseline, đánh giá trên validation. Không đọc test."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, average_precision_score, f1_score, precision_score, recall_score

ROOT = Path(__file__).resolve().parents[1]
METRICS = ["accuracy", "precision", "recall", "f1", "pr_auc"]

def score(y, pred, prob):
    return [accuracy_score(y, pred), precision_score(y, pred, zero_division=0),
            recall_score(y, pred), f1_score(y, pred), average_precision_score(y, prob)]

def main():
    y = pd.read_csv(ROOT / "data" / "val.csv").y.eq("yes").astype(int).to_numpy()
    n = len(y)
    rows = [["all_negative", 0.0, *score(y, np.zeros(n), np.zeros(n)), 0.0]]
    for k in (0.1, 0.2, 0.3):
        runs = []
        for seed in range(100):
            prob = np.random.default_rng(seed).random(n)
            pred = np.zeros(n)
            pred[np.argsort(-prob)[: round(k * n)]] = 1
            runs.append(score(y, pred, prob))
        runs = np.array(runs)
        rows.append(["random", k, *runs.mean(0), runs[:, 1].std()])
    res = pd.DataFrame(rows, columns=["baseline", "call_rate", *METRICS, "precision_std"])
    (ROOT / "reports").mkdir(exist_ok=True)
    res.round(4).to_csv(ROOT / "reports" / "baseline_val.csv", index=False)
    print(f"Tỷ lệ lớp dương trên validation: {y.mean():.2%}")
    print(res.round(4).to_string(index=False))

if __name__ == "__main__":
    main()
