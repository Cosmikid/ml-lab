# Math Guide: 1+1 to the Frontier

> TL;DR: Math study guide. Core concepts and references.

The full progression from counting to the open problems that
define modern mathematics. Each section builds on the one before.

## 1. Arithmetic (Counting)

1 + 1 = 2. You have one apple, you get another, you have two.

| Operation | What it is | Example |
|-----------|-----------|---------|
| Addition | Combine quantities | 3 + 4 = 7 |
| Subtraction | Remove quantity | 7 - 3 = 4 |
| Multiplication | Repeated addition | 3 x 4 = 12 |
| Division | Inverse of multiplication | 12 / 3 = 4 |

The Peano Axioms (1889) formalize what "1, 2, 3, ..." actually means. Five axioms. That is all you need to build all of math.

## 2. Algebra (Generalizing)

Replace numbers with letters. Solve for the unknown.

| Concept | What it is |
|---------|-----------|
| Variable | A placeholder for an unknown value (x, y, n) |
| Equation | A statement that two expressions are equal |
| Polynomial | A sum of terms: ax^n + bx^(n-1) + ... + c |
| Quadratic formula | x = (-b + sqrt(b^2 - 4ac)) / 2a |
| Matrix | A grid of numbers. Represents linear transformations |

Algebra is not "solving for x." It is the study of structure. What properties do operations have? Commutative? Associative? Does every element have an inverse? These questions lead to abstract algebra.

## 3. Geometry (Space)

| Era | What it added |
|-----|---------------|
| Euclidean (300 BC) | Flat space. Parallel lines never meet. Triangle angles = 180 deg. |
| Non-Euclidean (1800s) | Curved space. Parallel lines CAN meet (sphere) or never diverge (saddle). |
| Differential geometry (1900s) | Curves and surfaces described by calculus. The math of general relativity. |

Euclidean geometry assumed space was flat. Einstein proved it is curved. The math that describes gravity IS differential geometry.

## 4. Calculus (Change)

| Concept | What it is |
|---------|-----------|
| Limit | What value does f(x) approach as x gets close to a? |
| Derivative | Instantaneous rate of change. Slope of the tangent line. |
| Integral | Accumulated area under a curve. Inverse of derivative. |
| Fundamental Theorem | Differentiation and integration are inverses. |

Calculus turned geometry into algebra. Newton and Leibniz invented it independently in the 1660s. It is the engine behind physics, engineering, and (via gradient descent) all of modern ML.

## 5. Linear Algebra (Vectors and Transformations)

| Concept | What it is |
|---------|-----------|
| Vector | A direction and magnitude. A point in space. A feature in ML. |
| Dot product | How "aligned" two vectors are. The work formula. The attention mechanism. |
| Matrix | A linear transformation. Rotates, scales, shears space. |
| Eigenvalue/eigenvector | The directions a matrix does NOT rotate. Only stretches. |
| Tensor | A generalization of matrices to N dimensions. PyTorch basic unit. |

Everything in ML is linear algebra. A neural network layer is a matrix multiply + a nonlinearity. Attention is a dot product. Backprop is the chain rule applied to a computation graph of matrix mults.

## 6. Probability and Statistics (Uncertainty)

| Concept | What it is |
|---------|-----------|
| Probability | A number between 0 and 1. How likely is this event? |
| Expected value | The long-run average. E[X] = sum of (value x probability). |
| Bayes theorem | P(A given B) = P(B given A) x P(A) / P(B). Update beliefs with evidence. |
| Distribution | A function describing how probability is spread. Normal, Beta, Poisson. |
| MLE | Pick the parameter that makes the observed data most likely. |

This is the foundation of your RL curriculum. Thompson Sampling is Bayesian. Epsilon-greedy is a heuristic approximation of optimal exploration. Monte Carlo is "sample from the distribution and average." The bandit problem IS a probability problem.

## 7. Number Theory (Primes and Patterns)

| Concept | What it is |
|---------|-----------|
| Prime | A number divisible only by 1 and itself. The atoms of arithmetic. |
| Prime Number Theorem | pi(x) ~ x / ln(x). Predicts how many primes below x. |
| Riemann Hypothesis | ALL non-trivial zeros of zeta(s) have real part = 1/2. UNPROVEN. |
| Modular arithmetic | "Clock math." 7 mod 5 = 2. The foundation of all crypto. |
| Quadratic reciprocity | A deep pattern in which numbers are quadratic residues mod p. |

The Riemann Hypothesis is the single most important open problem in pure math. If true, it tells us exactly how primes are distributed. If false, it breaks the foundation of analytic number theory. Unproven since 1859. Clay Institute offers 1M dollars for a proof.

## 8. Abstract Algebra (Structure)

| Structure | What it is | Example |
|-----------|-----------|---------|
| Group | A set + one operation. Closed, associative, identity, inverses. | Integers under addition. Symmetries of a square. |
| Ring | A set + two operations (+ and x). Like integers. | Polynomials. Modular arithmetic. |
| Field | A ring where division works (except by 0). | Rational numbers. Finite fields GF(p). |
| Module | A group + a ring acting on it. Generalizes vector spaces. | Lattices (post-quantum crypto). |

This is the language of crypto. Elliptic curves are groups. Finite fields are the number system for modular arithmetic. Lattice-based crypto (ML-DSA, ML-KEM) is module theory. The post-quantum migration in your PostQuantumCardano.md note is abstract algebra in action.

## 9. Topology (Shape Without Distance)

| Concept | What it is |
|---------|-----------|
| Topological space | A set + a collection of open sets. Captures continuity, not distance. |
| Homotopy | A continuous deformation. A coffee mug is "the same" as a donut (one hole). |
| Fundamental group | The set of all loops on a surface, up to deformation. |
| Manifold | A space that looks like R^n up close. The surface of a sphere is a 2-manifold. |

Topology studies what properties survive when you stretch but not tear. It connects to physics (topological insulators), data science (topological data analysis), and cryptography (topological quantum computing).

## 10. Cryptography Math (Applied Number Theory)

| Problem | Math | Status |
|---------|------|--------|
| Integer factorization | Given N = p x q, find p and q. | Broken by quantum (Shor). |
| Discrete log | Given g and g^x mod p, find x. | Broken by quantum. |
| Elliptic Curve DLP | Given G and k x G, find k. | Broken by quantum. |
| Lattice problems (LWE, SVP) | Find the shortest vector in a lattice. | Resistant to quantum. |
| Code-based crypto | Decode a linear code. | Resistant to quantum. |

This is the exact math behind your EllipticCurveMath.md and PostQuantumCardano.md notes. The one-way function that makes ECDSA work is ECDLP. The post-quantum replacement is lattice-based (LWE).

## 11. Category Theory (Math of Math)

| Concept | What it is |
|---------|-----------|
| Object | A "thing" (a set, a space, a program) |
| Morphism | An arrow between objects (a function, a continuous map) |
| Functor | A mapping between categories. Preserves structure. |
| Natural transformation | A mapping between functors. "The same transformation, everywhere." |
| Universal property | "The best possible thing with this property." Limits, colimits, adjoints. |

Category theory unifies all of math. A group, a topological space, and a database schema are all objects with morphisms between them. Haskell type system is built on category theory (functors, monads, natural transformations). If you understand monads in Haskell.md, you already understand category theory at a working level.

## 12. The Frontier (Open Problems)

| Open Problem | What it asks | Prize |
|-------------|-------------|-------|
| Riemann Hypothesis | Are all non-trivial zeros of zeta(s) on the critical line? | 1M (Clay) |
| P vs NP | Can every problem with a verifiable solution be SOLVED quickly? | 1M (Clay) |
| Langlands Program | A Rosetta Stone connecting number theory and representation theory. | 1M (Clay) |
| Navier-Stokes existence | Do smooth solutions always exist for fluid flow? | 1M (Clay) |
| Hodge Conjecture | Do certain algebraic cycles generate cohomology? | 1M (Clay) |
| Yang-Mills existence | Do the equations of particle physics have a mass gap? | 1M (Clay) |

P vs NP is the one that matters most for your work:

P: Problems solvable in polynomial time (fast).
NP: Problems where a solution can be VERIFIED in polynomial time.
P vs NP: Is P = NP? Can you always find the solution as fast as you can check it?

If P = NP: every optimization problem is easy. Crypto breaks. AI becomes trivial.
If P != NP: some problems are fundamentally hard. Crypto works. The universe has irreducible complexity.

Nobody knows. Open since 1971.

## The Thread (How It All Connects)

Arithmetic (1+1)
  to Algebra (generalize)
    to Abstract Algebra (structure: groups, rings, fields)
      to Number Theory (primes, modular arithmetic)
        to Cryptography (ECDLP, lattices, post-quantum)
          to your vault: Silverfire, Jasmin, EllipticCurveMath, PostQuantumCardano

Calculus (change)
  to Linear Algebra (vectors, matrices, tensors)
    to ML (gradients, attention, backprop)
      to your vault: PyTorch, TransformerAttention, RL modules

Probability (uncertainty)
  to Statistics (distributions, MLE, Bayes)
    to RL (bandits, MC, TD, policy gradients)
      to your vault: EpsilonGreedy, Thompson_Sampling, MonteCarlo, A2C, PPO

Geometry (space)
  to Topology (shape without distance)
    to Category Theory (math of math)
      to Haskell (monads, functors, type classes)
        to your vault: Haskell, Cardano (Plutus)

Every note in your vault is a node in this graph. The math is the connective tissue. You do not need to prove the Riemann Hypothesis. You need to know that it is about primes, that primes are about modular arithmetic, that modular arithmetic is about finite fields, that finite fields are about elliptic curves, that elliptic curves are about ECDSA, that ECDSA is what Silverfire implements, and that post-quantum is the next step.

That is the thread. One string, from 1+1 to the frontier.

## See Also

- [[EllipticCurveMath]] (Section 10 in action)
- [[Silverfire]] (applied crypto)
- [[Jasmin]] (constant-time verification)
- [[PostQuantumCardano]] (the frontier, applied)
- [[Haskell]] (category theory in practice)
- [[Thompson_Sampling]] (Bayes theorem in action)
- [[PyTorch]] (linear algebra in action)
