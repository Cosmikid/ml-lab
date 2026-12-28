# Physics: State of the Field (2026)

> TL;DR: Physics study notes. 2026 curriculum.

The frontier as of December 2026. Connected to your vault via
quantum computing (post-quantum crypto), condensed matter (topology),
and the math that underpins it all.

## Quantum Computing: The Threshold Is Crossed

The single biggest shift: quantum computers became MORE accurate as
qubits increased, not less. The error-correction threshold is real.

| System | Qubits | Key Metric | Date |
|--------|--------|-----------|------|
| **Google Willow** | 105 (superconducting) | Crossed fault-tolerance threshold. Errors corrected faster than introduced. | Oct 2025 |
| **Quantinuum Helios** | 98 (trapped ion) | 99.9995% logical memory fidelity. 5 uncorrectable errors per 1M ops. | Oct 2026 |
| **IBM Heron** | 133-156 (superconducting) | 0.05-0.1% 2-qubit gate error. 5-10 reliable logical qubits. | Jul 2026 |
| **QuEra** | Neutral atom arrays | Rydberg arrays, competitive with trapped ions. | 2026 |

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

| Experiment | What it simulates | Why |
|-----------|-------------------|-----|
| Quantinuum + GE Vernova (Oct 2026) | Fermi-Hubbard model (superconductivity) | Find room-temperature superconductors |
| Quantinuum H2 (56 qubits) | Ising ferromagnets near phase transition | Quantum magnetism beyond classical reach |
| Caltech (Sep 2026) | Conformal field theory energy ladders (Ising, tricritical Ising) | First direct measurement of 40-year-old prediction |
| Rice + Vienna (Jan 2026) | Heavy fermion topological quantum state | New state of matter, potential tech applications |

## New States of Matter

| Discovery | What it is | Why it matters |
|-----------|-----------|---------------|
| **Topological semimetal** (CeRu4Sn6, Jan 2026) | Quantum criticality + electronic topology. Electrons behave as waves, not particles. Hall effect observed. | New class of materials for spintronics, quantum devices |
| **Floquet-engineered states** (Dec 2026) | Time-dependent magnetic fields create quantum states that CANNOT exist in static materials. | "Design" matter properties by driving them with light/fields |
| **Bilayer nickelates** (2026) | Superconducting pairing in a new material family (not cuprates). | Second path to high-Tc superconductivity |

## Condensed Matter: The Grand Challenge

Room-temperature superconductivity remains "arguably the greatest
challenge in condensed matter physics." Quantum computers are now
the tool being used to solve it:

- Simulate electron pairing in the Fermi-Hubbard model
- Test candidate materials (nickelates, hydrides) before synthesis
- Quantinuum + GE Vernova plan to run these simulations on Helios

## The Math Connection

| Physics concept | Math behind it | Your vault note |
|----------------|---------------|-----------------|
| Quantum error correction | Coding theory, tensor networks | [[MathGuide]] (Section 8: Abstract Algebra) |
| Topological phases | K-theory, characteristic classes | [[MathGuide]] (Section 9: Topology) |
| Conformal field theory | Representation theory, modular forms | [[MathGuide]] (Section 12: Langlands) |
| Shor's algorithm | Quantum Fourier transform, number theory | [[EllipticCurveMath]], [[PostQuantumCardano]] |
| Fermi-Hubbard model | Many-body quantum mechanics | [[MathGuide]] (Section 4: Calculus) |

## See Also

- [[PostQuantumCardano]] (Shor's algorithm makes this urgent)
- [[EllipticCurveMath]] (what quantum breaks)
- [[MathGuide]] (the math behind every concept above)
- [[Silverfire]] (current ECDSA, pre-quantum)
- [[Jasmin]] (constant-time, irrelevant post-quantum)
