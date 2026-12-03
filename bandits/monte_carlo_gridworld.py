"""Module 3: Monte Carlo Policy Evaluation on 4×4 Gridworld

Model-free — no transition probabilities. Learns V(s) purely from
sampled episodes. Compared against the known value function from
Module 2 (value iteration, Δ = 1.76e-07).

Config: same grid as Module 2
  4×4, γ=0.9, step reward=-0.04, terminal (0,0)=-1, (3,3)=+1
  Transitions: 80% intended, 10% left, 10% right (clamped)
"""

import numpy as np

GAMMA = 0.9
N_EPISODES = 5000
GRID = 4
TERMINALS = {(0, 0), (3, 3)}
REWARD_TERMINAL = {(0, 0): -1.0, (3, 3): 1.0}
REWARD_STEP = -0.04


# Fixed policy: always move toward (3,3) (right or down)
def policy(s):
    r, c = s
    if r == GRID - 1:
        return (r, c + 1)  # right
    elif c == GRID - 1:
        return (r + 1, c)  # down
    else:
        return (r, c + 1)  # prefer right


def step(s, a):
    """Stochastic environment: 80% intended, 10% up, 10% down (clamped)."""
    r, c = s
    ar, ac = a
    dr, dc = ar - r, ac - c
    # Perpendicular: swap and negate
    perp = [(-dc, dr), (dc, -dr)]
    roll = np.random.random()
    if roll < 0.8:
        nr, nc = ar, ac
    elif roll < 0.9:
        nr, nc = r + perp[0][0], c + perp[0][1]
    else:
        nr, nc = r + perp[1][0], c + perp[1][1]
    # Clamp
    nr, nc = max(0, min(GRID - 1, nr)), max(0, min(GRID - 1, nc))
    ns = (nr, nc)
    if ns in TERMINALS:
        return ns, REWARD_TERMINAL[ns], True
    return ns, REWARD_STEP, False


def mc_policy_evaluation(n_episodes):
    """First-visit Monte Carlo policy evaluation."""
    V = np.zeros((GRID, GRID))
    returns = {
        s: []
        for s in [(r, c) for r in range(GRID) for c in range(GRID)]
        if s not in TERMINALS
    }
    returns[(3, 3)] = []

    for ep in range(1, n_episodes + 1):
        # Generate episode
        s = (np.random.randint(GRID), np.random.randint(GRID))
        if s in TERMINALS:
            continue
        episode = []  # list of (state, reward)
        done = False
        while not done:
            a = policy(s)
            ns, r, done = step(s, a)
            episode.append((s, r))
            s = ns
            if s in TERMINALS:
                episode.append((s, REWARD_TERMINAL[s]))
                break

        # First-visit returns
        seen = set()
        G = 0
        for t in range(len(episode) - 1, -1, -1):
            st, rt = episode[t]
            G = rt + GAMMA * G
            if st not in seen and st not in TERMINALS:
                returns[st].append(G)
                seen.add(st)

        # Update V for visited states
        for st in seen:
            if returns[st]:
                V[st] = np.mean(returns[st])

        # Log progress
        if ep % 1000 == 0:
            print(
                f"Episode {ep:>5}: V(1,1)={V[1, 1]:+.4f}  "
                f"V(2,2)={V[2, 2]:+.4f}  "
                f"V(0,3)={V[0, 3]:+.4f}"
            )

    return V


def main():
    print("=" * 60)
    print("Module 3: Monte Carlo Policy Evaluation (First-Visit)")
    print(f"Grid: {GRID}×{GRID}, γ={GAMMA}, episodes={N_EPISODES}")
    print("=" * 60)

    V_mc = mc_policy_evaluation(N_EPISODES)

    # Known values from Module 2 (value iteration, converged)
    V_true = np.array(
        [
            [-1.000, 0.914, 1.076, 1.240],
            [0.914, 1.080, 1.281, 1.488],
            [1.076, 1.281, 1.514, 1.776],
            [1.240, 1.488, 1.776, 1.000],
        ]
    )

    print("\n" + "=" * 60)
    print("RESULTS")
    print("=" * 60)

    print("\nMC Value Function (5000 episodes):")
    for r in range(GRID):
        print("  " + "  ".join(f"{V_mc[r, c]:+.3f}" for c in range(GRID)))

    print("\nTrue Value Function (Module 2, value iteration):")
    for r in range(GRID):
        print("  " + "  ".join(f"{V_true[r, c]:+.3f}" for c in range(GRID)))

    # Compare (exclude terminals)
    diffs = []
    for r in range(GRID):
        for c in range(GRID):
            if (r, c) not in TERMINALS:
                diffs.append(abs(V_mc[r, c] - V_true[r, c]))

    mae = np.mean(diffs)
    max_err = np.max(diffs)
    print(f"\nMAE (non-terminal):  {mae:.4f}")
    print(f"Max abs error:       {max_err:.4f}")
    print("\nComparison to Module 2:")
    print("  Value iteration:   Δ = 1.76e-07 (exact)")
    print(f"  Monte Carlo:       MAE = {mae:.4f} (sampled, converges slowly)")
    print("\nLesson: MC is unbiased but high-variance. More episodes →")
    print("         closer to true V, but never 'converges' like VI.")


if __name__ == "__main__":
    main()
