# Mechanics

The study of motion, forces, and energy. From a falling apple to a
quantum particle. The math behind your CartPole and Pendulum experiments.

## Classical Mechanics (Newton, 1687)

Law: 1st (Inertia)
Statement: An object stays at rest or in uniform motion unless acted on by a force.
Law: 2nd (F = ma)
Statement: Force equals mass times acceleration. The workhorse equation.
Law: 3rd (Action/Reaction)
Statement: For every action, an equal and opposite reaction.

### Key Concepts

Concept: **Kinematics**
What it is: Describes motion (position, velocity, acceleration) without forces.
Why it matters: The "what" of movement.
Concept: **Dynamics**
What it is: Explains motion via forces (F = ma, torque = I*alpha).
Why it matters: The "why" of movement.
Concept: **Momentum (p = mv)**
What it is: Conserved in isolated systems.
Why it matters: Collision analysis, rocket propulsion.
Concept: **Energy (KE + PE)**
What it is: Conserved in conservative systems.
Why it matters: The shortcut: skip forces, track energy.
Concept: **Lagrangian (L = T - V)**
What it is: A single function that encodes all dynamics.
Why it matters: The bridge to modern physics and ML (loss functions).
Concept: **Hamiltonian (H = T + V)**
What it is: Total energy as a generator of time evolution.
Why it matters: The bridge to quantum mechanics.

### Your Vault Connection

CartPole is a **dynamics** problem: torque on a cart, gravity on a pole.
Pendulum is a **conservative system**: energy swaps between KE and PE.
Your RL agents learn to apply the right torque at the right time.
That is control theory applied to classical mechanics.

## Lagrangian and Hamiltonian Mechanics (1788, 1835)

The modern formulations. Used in robotics, physics, and ML.

Formulation: **Lagrangian**
Key object: L = T - V (kinetic minus potential)
Equation of motion: Euler-Lagrange: d/dt(dL/dq) - dL/dq = 0
Formulation: **Hamiltonian**
Key object: H = sum of p_i * qdot_i - L
Equation of motion: Hamiltons equations: qdot = dH/dp, pdot = -dH/dq

Why these matter:
- They work in ANY coordinate system (not just x, y, z).
- They automatically handle constraints (a pendulum is constrained to a circle).
- The Lagrangian is the same structure as a loss function in ML: define the "action," minimize it, get the optimal path.
- Hamiltonian mechanics is the direct ancestor of quantum mechanics (Schrodinger equation).

## Thermodynamics (1824-1877)

Law: 0th
Statement: If A is in equilibrium with B, and B with C, then A is with C. (Defines temperature.)
Law: 1st
Statement: Energy is conserved. dU = dQ - dW.
Law: 2nd
Statement: Entropy of an isolated system never decreases.
Law: 3rd
Statement: Entropy approaches zero as temperature approaches absolute zero.

### Entropy: The Central Concept

Entropy (S) measures the number of microstates compatible with a macrostate.
S = k_B * ln(W). Boltzmann's equation. The arrow of time.

Field: Thermodynamics
What entropy means: Disorder. Energy spread. Irreversibility.
Field: Information theory (Shannon, 1948)
What entropy means: Uncertainty. Average surprise. H = -sum(p * log2(p)).
Field: ML (SAC, RL)
What entropy means: Exploration bonus. Max-entropy RL = explore more.
Field: Crypto
What entropy means: Randomness quality. A 256-bit key has 256 bits of entropy.
Field: Black holes (Bekenstein-Hawking)
What entropy means: S = A / (4 * l_P^2). Information is stored on the horizon.

Your vault connection: SAC maximizes reward PLUS entropy. That is the
2nd law of thermodynamics applied to policy optimization. "Explore more"
is "increase the number of accessible microstates."

## Fluid Mechanics (1753-present)

Concept: **Navier-Stokes**
What it is: The equations of fluid motion. Mass + momentum conservation.
Concept: **Reynolds number**
What it is: Re = rho*v*L/mu. Ratio of inertial to viscous forces. Low = laminar, high = turbulent.
Concept: **Turbulence**
What it is: Chaotic, multi-scale flow. The "last unsolved problem of classical physics."
Concept: **Bernoulli**
What it is: P + 0.5*rho*v^2 + rho*g*h = constant. Fast flow = low pressure.
Concept: **Boundary layer**
What it is: The thin region near a surface where viscosity matters.

Open problem: Do smooth solutions to Navier-Stokes always exist in 3D?
Clay Millennium Problem. 1 million dollars. Unproven since 1930s.

## Quantum Mechanics (1925-1926)

The mechanics of the very small. Replaces classical mechanics below ~1 nm.

Concept: **Wave function (psi)**
What it is: A complex-valued function.
col2: psi
col3: ^2 = probability density.
Concept: **Schrodinger equation**
What it is: i*hbar * d(psi)/dt = H * psi. The "F = ma" of quantum.
Concept: **Superposition**
What it is: A particle exists in all states at once until measured.
Concept: **Uncertainty principle**
What it is: Delta_x * Delta_p >= hbar/2. You cannot know both position and momentum exactly.
Concept: **Entanglement**
What it is: Two particles share a state. Measuring one instantly determines the other.
Concept: **Quantum tunneling**
What it is: A particle passes through a barrier it classically cannot cross.
Concept: **Spin**
What it is: Intrinsic angular momentum. Not literal spinning. A quantum property.

### Connection to Your Vault

- Quantum computing (Physics2026.md): Shor's algorithm breaks ECDLP.
- Post-quantum crypto (PostQuantumCardano.md): Lattice-based, resistant to quantum.
- Topology (MathGuide.md): Topological quantum computing uses entanglement.

## Relativity (1905, 1915)

Theory: **Special (1905)**
What it says: Speed of light is constant. Time dilates, lengths contract at high speed. E = mc^2.
Theory: **General (1915)**
What it says: Gravity is not a force. It is curved spacetime. Matter tells spacetime how to curve; spacetime tells matter how to move.

The math: differential geometry (tensors, manifolds, geodesics).
Your vault connection: MathGuide.md Section 3 (Geometry) and Section 9 (Topology).

## See Also

- [[MathGuide]] (Lagrangian mechanics, entropy, Navier-Stokes)
- [[Physics2026]] (quantum computing, new states of matter)
- [[Robotics]] (control theory applied to mechanics)
- [[PyTorch]] (gradient descent = minimizing a Lagrangian)
- [[Pendulum]] (conservative system, continuous actions, SAC)
