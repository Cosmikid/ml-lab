"""Feature extraction for the random forest model router.

10 features per query. Used by both the initial training set (42 samples)
and the retrain script (100+ samples from routing_log.csv).
"""
import re

VAULT_KEYWORDS = [
    "bellman", "ppo", "a2c", "reinforce", "dqn", "sac", "q-learning",
    "thompson", "epsilon", "ucb", "gridworld", "monte carlo", "td",
    "sarsa", "cartpole", "pendulum", "rag", "react", "pocketflow",
    "chroma", "ollama", "vulkan", "nomic", "z3po", "vault", "module",
    "reranker", "guard", "router", "flipping", "flip", "perturbation",
    "converged", "diverged", "tok/s", "gpu", "igpu", "gfx1035",
]

REASONING_WORDS = ["why", "explain", "prove", "derive", "compare", "difference", "vs", "tradeoff", "trade-off", "intuition", "reason", "hypothesis"]

def extract_features(query: str) -> list:
    """Extract 10 features from a query string. Returns a flat list."""
    q = query.lower().strip()
    words = q.split()

    # 1. Word count
    word_count = len(words)

    # 2. Vault keyword presence (count of distinct vault keywords found)
    vault_hits = sum(1 for kw in VAULT_KEYWORDS if re.search(r"\b" + re.escape(kw) + r"\b", q))

    # 3. Reasoning word presence
    reasoning_hits = sum(1 for w in REASONING_WORDS if re.search(r"\b" + re.escape(w) + r"\b", q))

    # 4. Comparison words (vs, difference, compare, between)
    comparison_hits = sum(1 for w in ["vs", "difference", "compare", "between", "versus"] if re.search(r"\b" + re.escape(w) + r"\b", q))

    # 5. Number presence (any digit in query)
    has_number = 1 if re.search(r'\d', q) else 0

    # 6. Query length (chars)
    query_length = len(q)

    # 7. Question mark present
    has_question = 1 if "?" in q else 0

    # 8. Multi-clause (comma or "and" or "then" or "also")
    multi_clause = 1 if any(w in q for w in [",", " and ", " then ", " also "]) else 0

    # 9. Imperative (starts with verb: what, how, why, explain, list, show, tell, describe, compare, explain)
    imperative = 1 if words and words[0] in ["what", "how", "why", "explain", "list", "show", "tell", "describe", "compare", "prove", "derive", "intuition"] else 0

    # 10. Average word length (proxy for technical density)
    avg_word_len = sum(len(w) for w in words) / max(word_count, 1)

    return [word_count, vault_hits, reasoning_hits, comparison_hits,
            has_number, query_length, has_question, multi_clause,
            imperative, avg_word_len]


if __name__ == "__main__":
    # Quick test
    test_queries = [
        "What was the empirical MAE for Thompson Sampling?",
        "What is the capital of France?",
        "Why does SAC use twin Q-networks? Explain the difference from A2C.",
        "What is the boiling point of water in Fahrenheit?",
    ]
    for q in test_queries:
        feats = extract_features(q)
        print(f"{q[:50]:50s} → {feats}")
