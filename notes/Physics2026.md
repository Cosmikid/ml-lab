# Physics: State of the Field (2026)

The frontier as of December 2026. Connected to your vault via
quantum computing (post-quantum crypto), condensed matter (topology),
and the math that underpins it all.

## Quantum Computing: The Threshold Is Crossed

The single biggest shift: quantum computers became MORE accurate as
qubits increased, not less. The error-correction threshold is real.

System: **Google Willow**
Qubits: 105 (superconducting)
Key Metric: Crossed fault-tolerance threshold. Errors corrected faster than introduced.
Date: Oct 2025
System: **Quantinuum Helios**
Qubits: 98 (trapped ion)
Key Metric: 99.9995% logical memory fidelity. 5 uncorrectable errors per 1M ops.
Date: Oct 2026
System: **IBM Heron**
Qubits: 133-156 (superconducting)
Key Metric: 0.05-0.1% 2-qubit gate error. 5-10 reliable logical qubits.
Date: Jul 2026
System: **QuEra**
Qubits: Neutral atom arrays
Key Metric: Rydberg arrays, competitive with trapped ions.
Date: 2026

### Why This Matters for Your Vault

Google published a more efficient implementation of **Shor's algorithm**
in 2026 that requires far fewer qubits to break elliptic curve encryption.
They published it as a zero-knowledge proof (feasibility without details).

This directly connects to:
- [[EllipticCurveMath]] (ECDLP is what Shor breaks)
- [[PostQuantumCardano]] (the migration is no longer theoretical)
- [[Silverfire]] (ECDSA is the target)
- [[Jasmin]] (constant-time is irrelevant once quantum arrives)

The timeline is no longer "20-30 years." With 10,000-qubit estimates
(Caltech/Oratomic, 2026) and Willow already at fault tolerance,
the window is narrowing.

### What Quantum Computers Are Actually Doing Now

Not breaking crypto yet. Simulating physics:

Experiment: Quantinuum + GE Vernova (Oct 2026)
What it simulates: Fermi-Hubbard model (superconductivity)
Why: Find room-temperature superconductors
Experiment: Quantinuum H2 (56 qubits)
What it simulates: Ising ferromagnets near phase transition
Why: Quantum magnetism beyond classical reach
Experiment: Caltech (Sep 2026)
What it simulates: Conformal field theory energy ladders (Ising, tricritical Ising)
Why: First direct measurement of 40-year-old prediction
Experiment: Rice + Vienna (Jan 2026)
What it simulates: Heavy fermion topological quantum state
Why: New state of matter, potential tech applications

## New States of Matter

Discovery: **Topological semimetal** (CeRu4Sn6, Jan 2026)
What it is: Quantum criticality + electronic topology. Electrons behave as waves, not particles. Hall effect observed.
Why it matters: New class of materials for spintronics, quantum devices
Discovery: **Floquet-engineered states** (Dec 2026)
What it is: Time-dependent magnetic fields create quantum states that CANNOT exist in static materials.
Why it matters: "Design" matter properties by driving them with light/fields
Discovery: **Bilayer nickelates** (2026)
What it is: Superconducting pairing in a new material family (not cuprates).
Why it matters: Second path to high-Tc superconductivity

## Condensed Matter: The Grand Challenge

Room-temperature superconductivity remains "arguably the greatest
challenge in condensed matter physics." Quantum computers are now
the tool being used to solve it:

- Simulate electron pairing in the Fermi-Hubbard model
- Test candidate materials (nickelates, hydrides) before synthesis
- Quantinuum + GE Vernova plan to run these simulations on Helios

## The Math Connection

Physics concept: Quantum error correction
Math behind it: Coding theory, tensor networks
Your vault note: [[MathGuide]] (Section 8: Abstract Algebra)
Physics concept: Topological phases
Math behind it: K-theory, characteristic classes
Your vault note: [[MathGuide]] (Section 9: Topology)
Physics concept: Conformal field theory
Math behind it: Representation theory, modular forms
Your vault note: [[MathGuide]] (Section 12: Langlands)
Physics concept: Shor's algorithm
Math behind it: Quantum Fourier transform, number theory
Your vault note: [[EllipticCurveMath]], [[PostQuantumCardano]]
Physics concept: Fermi-Hubbard model
Math behind it: Many-body quantum mechanics
Your vault note: [[MathGuide]] (Section 4: Calculus)

## See Also

- [[PostQuantumCardano]] (Shor's algorithm makes this urgent)
- [[EllipticCurveMath]] (what quantum breaks)
- [[MathGuide]] (the math behind every concept above)
- [[Silverfire]] (current ECDSA, pre-quantum)
- [[Jasmin]] (constant-time, irrelevant post-quantum)
