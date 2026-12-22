#!/usr/bin/env python3
"""Z3PO Optimization Suite"""
import sys, os, pickle
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))

def optimize_router():
    from sklearn.ensemble import RandomForestClassifier
    import pandas as pd

    ROUTER_PATH = os.path.join(os.path.dirname(__file__), "router.pkl")
    LOG_PATH = os.path.join(os.path.dirname(__file__), "routing_log.csv")

    if not os.path.exists(LOG_PATH):
        print("No routing_log.csv found.")
        return

    df = pd.read_csv(LOG_PATH)
    print(f"Router samples: {len(df)}")

    if len(df) < 20:
        print(f"Need 20+ samples. Current: {len(df)}")
        return

    from retrain_router import extract_features
    X = df["query"].apply(lambda q: extract_features(q)).apply(pd.Series).values
    df["model"] = df["model"].str.lower()
    y = (df["model"].str.contains("r1")).astype(int).values

    source_col = "real"
    if "source" in df.columns:
        source_col = df["source"]
    cost_w = np.where(y == 1, 1.0, 0.3)
    source_w = np.where(source_col == "synthetic", 0.3, 1.0)
    sample_weight = cost_w * source_w

    clf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
    clf.fit(X, y, sample_weight=sample_weight)

    acc = clf.score(X, y)
    p_r1 = y.mean()
    expected_latency = p_r1 * 35 + (1 - p_r1) * 7
    print(f"Router accuracy: {acc:.2f}")
    print(f"R1 fraction: {p_r1:.2f}")
    print(f"Expected latency: {expected_latency:.1f}s")
    print(f"  (4B-only: 7.0s, R1-only: 35.0s)")

    with open(ROUTER_PATH, "wb") as f:
        pickle.dump(clf, f)
    print(f"Saved to {ROUTER_PATH}")

if __name__ == "__main__":
    optimize_router()
