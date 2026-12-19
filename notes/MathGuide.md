# Math Guide: 1+1 to the Frontier

The full progression from counting to the open problems that
define modern mathematics. Each section builds on the one before.

## 1. Arithmetic (Counting)

1 + 1 = 2. You have one apple, you get another, you have two.

Operation: Addition
What it is: Combine quantities
Example: 3 + 4 = 7
Operation: Subtraction
What it is: Remove quantity
Example: 7 - 3 = 4
Operation: Multiplication
What it is: Repeated addition
Example: 3 x 4 = 12
Operation: Division
What it is: Inverse of multiplication
Example: 12 / 3 = 4

The Peano Axioms (1889) formalize what "1, 2, 3, ..." actually means. Five axioms. That is all you need to build all of math.

## 2. Algebra (Generalizing)

Replace numbers with letters. Solve for the unknown.

Concept: Variable
What it is: A placeholder for an unknown value (x, y, n)
Concept: Equation
What it is: A statement that two expressions are equal
Concept: Polynomial
What it is: A sum of terms: ax^n + bx^(n-1) + ... + c
Concept: Quadratic formula
What it is: x = (-b + sqrt(b^2 - 4ac)) / 2a
Concept: Matrix
What it is: A grid of numbers. Represents linear transformations

Algebra is not "solving for x." It is the study of structure. What properties do operations have? Commutative? Associative? Does every element have an inverse? These questions lead to abstract algebra.

## 3. Geometry (Space)

Era: Euclidean (300 BC)
What it added: Flat space. Parallel lines never meet. Triangle angles = 180 deg.
Era: Non-Euclidean (1800s)
What it added: Curved space. Parallel lines CAN meet (sphere) or never diverge (saddle).
Era: Differential geometry (1900s)
What it added: Curves and surfaces described by calculus. The math of general relativity.

Euclidean geometry assumed space was flat. Einstein proved it is curved. The math that describes gravity IS differential geometry.

## 4. Calculus (Change)

Concept: Limit
What it is: What value does f(x) approach as x gets close to a?
Concept: Derivative
What it is: Instantaneous rate of change. Slope of the tangent line.
Concept: Integral
What it is: Accumulated area under a curve. Inverse of derivative.
Concept: Fundamental Theorem
What it is: Differentiation and integration are inverses.

Calculus turned geometry into algebra. Newton and Leibniz invented it independently in the 1660s. It is the engine behind physics, engineering, and (via gradient descent) all of modern ML.

## 5. Linear Algebra (Vectors and Transformations)

Concept: Vector
What it is: A direction and magnitude. A point in space. A feature in ML.
Concept: Dot product
What it is: How "aligned" two vectors are. The work formula. The attention mechanism.
Concept: Matrix
What it is: A linear transformation. Rotates, scales, shears space.
Concept: Eigenvalue/eigenvector
What it is: The directions a matrix does NOT rotate. Only stretches.
Concept: Tensor
What it is: A generalization of matrices to N dimensions. PyTorch basic unit.

Everything in ML is linear algebra. A neural network layer is a matrix multiply + a nonlinearity. Attention is a dot product. Backprop is the chain rule applied to a computation graph of matrix mults.

## 6. Probability and Statistics (Uncertainty)

Concept: Probability
What it is: A number between 0 and 1. How likely is this event?
Concept: Expected value
What it is: The long-run average. E[X] = sum of (value x probability).
Concept: Bayes theorem
What it is: P(A given B) = P(B given A) x P(A) / P(B). Update beliefs with evidence.
Concept: Distribution
What it is: A function describing how probability is spread. Normal, Beta, Poisson.
Concept: MLE
What it is: Pick the parameter that makes the observed data most likely.

This is the foundation of your RL curriculum. Thompson Sampling is Bayesian. Epsilon-greedy is a heuristic approximation of optimal exploration. Monte Carlo is "sample from the distribution and average." The bandit problem IS a probability problem.

## 7. Number Theory (Primes and Patterns)

Concept: Prime
What it is: A number divisible only by 1 and itself. The atoms of arithmetic.
Concept: Prime Number Theorem
What it is: pi(x) ~ x / ln(x). Predicts how many primes below x.
Concept: Riemann Hypothesis
What it is: ALL non-trivial zeros of zeta(s) have real part = 1/2. UNPROVEN.
Concept: Modular arithmetic
What it is: "Clock math." 7 mod 5 = 2. The foundation of all crypto.
Concept: Quadratic reciprocity
What it is: A deep pattern in which numbers are quadratic residues mod p.

The Riemann Hypothesis is the single most important open problem in pure math. If true, it tells us exactly how primes are distributed. If false, it breaks the foundation of analytic number theory. Unproven since 1859. Clay Institute offers 1M dollars for a proof.

## 8. Abstract Algebra (Structure)

Structure: Group
What it is: A set + one operation. Closed, associative, identity, inverses.
Example: Integers under addition. Symmetries of a square.
Structure: Ring
What it is: A set + two operations (+ and x). Like integers.
Example: Polynomials. Modular arithmetic.
Structure: Field
What it is: A ring where division works (except by 0).
Example: Rational numbers. Finite fields GF(p).
Structure: Module
What it is: A group + a ring acting on it. Generalizes vector spaces.
Example: Lattices (post-quantum crypto).

This is the language of crypto. Elliptic curves are groups. Finite fields are the number system for modular arithmetic. Lattice-based crypto (ML-DSA, ML-KEM) is module theory. The post-quantum migration in your PostQuantumCardano.md note is abstract algebra in action.

## 9. Topology (Shape Without Distance)

Concept: Topological space
What it is: A set + a collection of open sets. Captures continuity, not distance.
Concept: Homotopy
What it is: A continuous deformation. A coffee mug is "the same" as a donut (one hole).
Concept: Fundamental group
What it is: The set of all loops on a surface, up to deformation.
Concept: Manifold
What it is: A space that looks like R^n up close. The surface of a sphere is a 2-manifold.

Topology studies what properties survive when you stretch but not tear. It connects to physics (topological insulators), data science (topological data analysis), and cryptography (topological quantum computing).

## 10. Cryptography Math (Applied Number Theory)

Problem: Integer factorization
Math: Given N = p x q, find p and q.
Status: Broken by quantum (Shor).
Problem: Discrete log
Math: Given g and g^x mod p, find x.
Status: Broken by quantum.
Problem: Elliptic Curve DLP
Math: Given G and k x G, find k.
Status: Broken by quantum.
Problem: Lattice problems (LWE, SVP)
Math: Find the shortest vector in a lattice.
Status: Resistant to quantum.
Problem: Code-based crypto
Math: Decode a linear code.
Status: Resistant to quantum.

This is the exact math behind your EllipticCurveMath.md and PostQuantumCardano.md notes. The one-way function that makes ECDSA work is ECDLP. The post-quantum replacement is lattice-based (LWE).

## 11. Category Theory (Math of Math)

Concept: Object
What it is: A "thing" (a set, a space, a program)
Concept: Morphism
What it is: An arrow between objects (a function, a continuous map)
Concept: Functor
What it is: A mapping between categories. Preserves structure.
Concept: Natural transformation
What it is: A mapping between functors. "The same transformation, everywhere."
Concept: Universal property
What it is: "The best possible thing with this property." Limits, colimits, adjoints.

Category theory unifies all of math. A group, a topological space, and a database schema are all objects with morphisms between them. Haskell type system is built on category theory (functors, monads, natural transformations). If you understand monads in Haskell.md, you already understand category theory at a working level.

## 12. The Frontier (Open Problems)

Open Problem: Riemann Hypothesis
What it asks: Are all non-trivial zeros of zeta(s) on the critical line?
Prize: 1M (Clay)
Open Problem: P vs NP
What it asks: Can every problem with a verifiable solution be SOLVED quickly?
Prize: 1M (Clay)
Open Problem: Langlands Program
What it asks: A Rosetta Stone connecting number theory and representation theory.
Prize: 1M (Clay)
Open Problem: Navier-Stokes existence
What it asks: Do smooth solutions always exist for fluid flow?
Prize: 1M (Clay)
Open Problem: Hodge Conjecture
What it asks: Do certain algebraic cycles generate cohomology?
Prize: 1M (Clay)
Open Problem: Yang-Mills existence
What it asks: Do the equations of particle physics have a mass gap?
Prize: 1M (Clay)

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
