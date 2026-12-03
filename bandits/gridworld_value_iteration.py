"""Module 2: MDP — Gridworld Value Iteration.

4x4 grid, stochastic transitions, value iteration to convergence.
"""

import numpy as np

# ─── Gridworld Setup ───────────────────────────────────────────────
GRID = 4  # 4x4 grid
GAMMA = 0.9
EPSILON = 1e-6  # convergence threshold
ACTION_PROBS = {
    "up": {"up": 0.8, "left": 0.1, "right": 0.1},
    "down": {"down": 0.8, "left": 0.1, "right": 0.1},
    "left": {"left": 0.8, "up": 0.1, "down": 0.1},
    "right": {"right": 0.8, "up": 0.1, "down": 0.1},
}

# Terminal states: (0,0) = -1 (pit), (3,3) = +1 (goal)
TERMINAL = {(0, 0): -1.0, (3, 3): 1.0}
REWARD = -0.04  # per-step penalty (encourages shorter paths)

# Directions: (row_delta, col_delta)
DIRS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}


def in_bounds(r, c):
    return 0 <= r < GRID and 0 <= c < GRID


def step(r, c, action):
    """Stochastic transition: 80% intended, 10% each perpendicular."""
    probs = ACTION_PROBS[action]
    outcomes = []
    for actual, p in probs.items():
        dr, dc = DIRS[actual]
        nr, nc = r + dr, c + dc
        if not in_bounds(nr, nc):
            nr, nc = r, c  # bump into wall, stay
        outcomes.append((p, nr, nc))
    return outcomes


def bellman_backup(V, r, c):
    """Single Bellman optimality backup for state (r, c)."""
    if (r, c) in TERMINAL:
        return TERMINAL[(r, c)]
    best = float("-inf")
    for action in ACTION_PROBS:
        total = 0.0
        for p, nr, nc in step(r, c, action):
            reward = REWARD
            if (nr, nc) in TERMINAL:
                reward += TERMINAL[(nr, nc)]
            total += p * (reward + GAMMA * V[nr, nc])
        best = max(best, total)
    return best


def value_iteration(max_iter=1000):
    V = np.zeros((GRID, GRID))
    for (r, c), val in TERMINAL.items():
        V[r, c] = val

    for it in range(max_iter):
        V_new = V.copy()
        for r in range(GRID):
            for c in range(GRID):
                if (r, c) not in TERMINAL:
                    V_new[r, c] = bellman_backup(V, r, c)
        delta = np.max(np.abs(V_new - V))
        V = V_new
        if delta < EPSILON:
            print(f"Converged at iteration {it + 1} (max Δ = {delta:.2e})")
            break
    return V, it + 1


def extract_policy(V):
    """Greedy policy from value function."""
    policy = {}
    for r in range(GRID):
        for c in range(GRID):
            if (r, c) in TERMINAL:
                policy[(r, c)] = "·"
                continue
            best_action, best_val = None, float("-inf")
            for action in ACTION_PROBS:
                total = 0.0
                for p, nr, nc in step(r, c, action):
                    reward = REWARD
                    if (nr, nc) in TERMINAL:
                        reward += TERMINAL[(nr, nc)]
                    total += p * (reward + GAMMA * V[nr, nc])
                if total > best_val:
                    best_val = total
                    best_action = action
            policy[(r, c)] = best_action
    return policy


def print_grid(V, policy=None):
    arrows = {"up": "↑", "down": "↓", "left": "←", "right": "→", "·": "·"}
    print("\n" + "─" * 30)
    for r in range(GRID):
        row = ""
        for c in range(GRID):
            if (r, c) in TERMINAL:
                row += f" {TERMINAL[(r, c)]:+.0f} "
            else:
                val = f"{V[r, c]:+.3f}"
                if policy:
                    arrow = arrows[policy[(r, c)]]
                    row += f"{val} {arrow}"
                else:
                    row += f" {val}  "
        print(row)
    print("─" * 30)


def main():
    print("Module 2: Gridworld Value Iteration")
    print(f"Grid: {GRID}x{GRID}, γ={GAMMA}, step reward={REWARD}")
    print(f"Terminal: (0,0)=-1 (pit), ({GRID - 1},{GRID - 1})=+1 (goal)")
    print("Transitions: 80% intended, 10% each perpendicular")
    print()

    V, iterations = value_iteration()
    policy = extract_policy(V)

    print(f"\nValue Function (after {iterations} iterations):")
    print_grid(V)

    print("\nOptimal Policy (arrows):")
    print_grid(V, policy)

    # ─── Bellman equation verification ───
    print("\n── Bellman Equation Check ──")
    r, c = 1, 1  # pick a non-terminal state
    V_expected = V[r, c]
    V_backup = bellman_backup(V, r, c)
    diff = abs(V_expected - V_backup)
    print(f"V({r},{c}) = {V_expected:.6f}")
    print(f"Bellman backup = {V_backup:.6f}")
    print(f"Δ = {diff:.2e} {'✅' if diff < 1e-6 else '❌'}")

    # ─── Bandit → MDP connection ───
    print("\n── Connection to Module 1 ──")
    print("A bandit is a degenerate MDP: one state, no transitions.")
    print("Bellman equation collapses to: V(s₀) = max_a R(s₀, a)")
    print("Our gridworld adds: multiple states, transitions, discounting.")


if __name__ == "__main__":
    main()
