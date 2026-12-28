"""Retrain router.pkl from routing_log.csv. Run when 100+ samples accumulated.

Usage: python bandits/retrain_router.py
"""
import os
import pickle
import shutil
import sys

import pandas as pd
from sklearn.ensemble import RandomForestClassifier

sys.path.insert(0, os.path.dirname(__file__))
from router_features import extract_features
from routing_log import LOG_PATH, log_count

ROUTER_PATH = os.path.join(os.path.dirname(__file__), "router.pkl")
MIN_SAMPLES = 100


def retrain():
    n = log_count()
    if n < MIN_SAMPLES:
        print(f"Only {n} samples. Need {MIN_SAMPLES}+. Keep logging.")
        return

    df = pd.read_csv(LOG_PATH)
    print(f"Loaded {len(df)} samples from routing_log.csv")

    # Label: 1 = R1 (reasoning), 0 = 4B (lookup)
    df["label"] = (df["model"] == "deepseek-r1:8b").astype(int)
    print(f"Class distribution: 4B={sum(df['label']==0)}, R1={sum(df['label']==1)}")

    # Extract features
    X = df["query"].apply(lambda q: pd.Series(extract_features(q)))
    y = df["label"]

    # Train
    rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
    weights = pd.Series(3.0 if g == "FLAG" else 1.0 for g in df["guard"])
    rf.fit(X, y, sample_weight=weights.values)
    train_acc = rf.score(X, y)
    print(f"Training accuracy: {train_acc:.2f}")

    # Feature importances
    print("\nFeature importances:")
    names = ["word_count", "vault_hits", "reasoning_hits", "comparison_hits",
             "has_number", "query_length", "has_question", "multi_clause",
             "imperative", "avg_word_len"]
    for name, imp in sorted(zip(names, rf.feature_importances_), key=lambda x: -x[1]):
        print(f"  {name:20s} {imp:.3f}")

    # Backup + save
    if os.path.exists(ROUTER_PATH):
        shutil.copy(ROUTER_PATH, ROUTER_PATH + ".bak")
        print("\nOld router backed up to router.pkl.bak")

    with open(ROUTER_PATH, "wb") as f:
        pickle.dump(rf, f)
    print(f"router.pkl updated ({n} samples, acc={train_acc:.2f})")


if __name__ == "__main__":
    retrain()
