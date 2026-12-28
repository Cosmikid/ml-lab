# Mechanics

> TL;DR: Classical mechanics. Newton, Lagrangian, Hamiltonian formulations. 2026 curriculum.

The study of motion, forces, and energy. From a falling apple to a
quantum particle. The math behind your CartPole and Pendulum experiments.

## Classical Mechanics (Newton, 1687)

| Law | Statement |
|-----|-----------|
| 1st (Inertia) | An object stays at rest or in uniform motion unless acted on by a force. |
| 2nd (F = ma) | Force equals mass times acceleration. The workhorse equation. |
| 3rd (Action/Reaction) | For every action, an equal and opposite reaction. |

### Key Concepts

| Concept | What it is | Why it matters |
|---------|-----------|----------------|
| **Kinematics** | Describes motion (position, velocity, acceleration) without forces. | The "what" of movement. |
| **Dynamics** | Explains motion via forces (F = ma, torque = I*alpha). | The "why" of movement. |
| **Momentum (p = mv)** | Conserved in isolated systems. | Collision analysis, rocket propulsion. |
| **Energy (KE + PE)** | Conserved in conservative systems. | The shortcut: skip forces, track energy. |
| **Lagrangian (L = T - V)** | A single function that encodes all dynamics. | The bridge to modern physics and ML (loss functions). |
| **Hamiltonian (H = T + V)** | Total energy as a generator of time evolution. | The bridge to quantum mechanics. |

### Your Vault Connection

CartPole is a **dynamics** problem: torque on a cart, gravity on a pole.
Pendulum is a **conservative system**: energy swaps between KE and PE.
Your RL agents learn to apply the right torque at the right time.
That is control theory applied to classical mechanics.

## Lagrangian and Hamiltonian Mechanics (1788, 1835)

The modern formulations. Used in robotics, physics, and ML.

| Formulation | Key object | Equation of motion |
|-------------|-----------|-------------------|
| **Lagrangian** | L = T - V (kinetic minus potential) | Euler-Lagrange: d/dt(dL/dq) - dL/dq = 0 |
| **Hamiltonian** | H = sum of p_i * qdot_i - L | Hamiltons equations: qdot = dH/dp, pdot = -dH/dq |

Why these matter:
- They work in ANY coordinate system (not just x, y, z).
- They automatically handle constraints (a pendulum is constrained to a circle).
- The Lagrangian is the same structure as a loss function in ML: define the "action," minimize it, get the optimal path.
- Hamiltonian mechanics is the direct ancestor of quantum mechanics (Schrodinger equation).

## Thermodynamics (1824-1877)

| Law | Statement |
|-----|-----------|
| 0th | If A is in equilibrium with B, and B with C, then A is with C. (Defines temperature.) |
| 1st | Energy is conserved. dU = dQ - dW. |
| 2nd | Entropy of an isolated system never decreases. |
| 3rd | Entropy approaches zero as temperature approaches absolute zero. |

### Entropy: The Central Concept

Entropy (S) measures the number of microstates compatible with a macrostate.
S = k_B * ln(W). Boltzmann's equation. The arrow of time.

| Field | What entropy means |
|-------|-------------------|
| Thermodynamics | Disorder. Energy spread. Irreversibility. |
| Information theory (Shannon, 1948) | Uncertainty. Average surprise. H = -sum(p * log2(p)). |
| ML (SAC, RL) | Exploration bonus. Max-entropy RL = explore more. |
| Crypto | Randomness quality. A 256-bit key has 256 bits of entropy. |
| Black holes (Bekenstein-Hawking) | S = A / (4 * l_P^2). Information is stored on the horizon. |

Your vault connection: SAC maximizes reward PLUS entropy. That is the
2nd law of thermodynamics applied to policy optimization. "Explore more"
is "increase the number of accessible microstates."

## Fluid Mechanics (1753-present)

| Concept | What it is |
|---------|-----------|
| **Navier-Stokes** | The equations of fluid motion. Mass + momentum conservation. |
| **Reynolds number** | Re = rho*v*L/mu. Ratio of inertial to viscous forces. Low = laminar, high = turbulent. |
| **Turbulence** | Chaotic, multi-scale flow. The "last unsolved problem of classical physics." |
| **Bernoulli** | P + 0.5*rho*v^2 + rho*g*h = constant. Fast flow = low pressure. |
| **Boundary layer** | The thin region near a surface where viscosity matters. |

Open problem: Do smooth solutions to Navier-Stokes always exist in 3D?
Clay Millennium Problem. 1 million dollars. Unproven since 1930s.

## Quantum Mechanics (1925-1926)

The mechanics of the very small. Replaces classical mechanics below ~1 nm.

| Concept | What it is |
|---------|-----------|
| **Wave function (psi)** | A complex-valued function. |psi|^2 = probability density. |
| **Schrodinger equation** | i*hbar * d(psi)/dt = H * psi. The "F = ma" of quantum. |
| **Superposition** | A particle exists in all states at once until measured. |
| **Uncertainty principle** | Delta_x * Delta_p >= hbar/2. You cannot know both position and momentum exactly. |
| **Entanglement** | Two particles share a state. Measuring one instantly determines the other. |
| **Quantum tunneling** | A particle passes through a barrier it classically cannot cross. |
| **Spin** | Intrinsic angular momentum. Not literal spinning. A quantum property. |

### Connection to Your Vault

- Quantum computing (Physics2026.md): Shor's algorithm breaks ECDLP.
- Post-quantum crypto (PostQuantumCardano.md): Lattice-based, resistant to quantum.
- Topology (MathGuide.md): Topological quantum computing uses entanglement.

## Relativity (1905, 1915)

| Theory | What it says |
|--------|-------------|
| **Special (1905)** | Speed of light is constant. Time dilates, lengths contract at high speed. E = mc^2. |
| **General (1915)** | Gravity is not a force. It is curved spacetime. Matter tells spacetime how to curve; spacetime tells matter how to move. |

The math: differential geometry (tensors, manifolds, geodesics).
Your vault connection: MathGuide.md Section 3 (Geometry) and Section 9 (Topology).

## See Also

- [[MathGuide]] (Lagrangian mechanics, entropy, Navier-Stokes)
- [[Physics2026]] (quantum computing, new states of matter)
- [[Robotics]] (control theory applied to mechanics)
- [[PyTorch]] (gradient descent = minimizing a Lagrangian)
- [[Pendulum]] (conservative system, continuous actions, SAC)
