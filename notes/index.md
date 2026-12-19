# ML Lab — Index

File: EpsilonGreedy
Topic: Module 1: ε-greedy bandit
Links to: → Thompson Sampling, MDP
File: Thompson_Sampling
Topic: Module 1: Bandits
Links to: → MDP
File: Markov Decision Process
Topic: Module 2: MDPs
Links to: → Monte Carlo
File: MonteCarlo
Topic: Module 3: MC Learning
Links to: → TD Learning
File: TD_Learning
Topic: Module 4: TD / Q-Learning
Links to: → MC, Policy Gradients
File: PolicyGradients
Topic: Module 5: PG / PPO
Links to: → TD Learning
File: PyTorch
Topic: Module 6: Implementation
Links to: → TD, PG
File: a2c_cartpole
Topic: A2C experiment
Links to: → Policy Gradients
File: Q_Learning
Topic: Q-Learning / DQN
Links to: → TD Learning
File: Pendulum
Topic: Continuous control (A2C vs SAC)
Links to: → PolicyGradients, TD_Learning
File: z3po-api
Topic: FastAPI endpoint reference (POST /ask)
Links to: → Z3PO RAG
File: z3po-api-startup
Topic: Uvicorn startup + venv activation
Links to: → z3po-api
File: z3po-api-session
Topic: Session log: API setup + GBrain decision
Links to: → z3po-api, z3po-api-startup
File: ppo_cartpole
Topic: PPO experiment (clipped surrogate + GAE)
Links to: → PolicyGradients, a2c_cartpole
File: gridworld_value_iteration
Topic: Module 2: Value Iteration
Links to: → MDP, Thompson Sampling, TD_Learning
File: Corrections
Topic: User corrections (override vault)
Links to: → all notes
File: GPU-Issue
Topic: gfx1035 diagnostic log
Links to: → (standalone)
File: TransformerAttention
Topic: Multi-head attention explainer
Links to: → PolicyGradients, PyTorch
File: Cardano
Topic: Smart contracts, Plutus, UTxO, governance
Links to: → Midnight, Silverfire
File: Midnight
Topic: Privacy partner chain, Compact, ZK proofs
Links to: → Cardano, Silverfire
File: Haskell
Topic: Functional language, Plutus/Plutarch, type system
Links to: → Cardano, Midnight, Silverfire
File: Jasmin
Topic: Verified compiler → constant-time assembly, Coq proofs
Links to: → Silverfire, Cardano, Haskell
File: Rust
Topic: Ownership, memory safety, no GC, Solana/Polkadot
Links to: → Haskell, Silverfire, Cardano, Jasmin
File: EllipticCurveMath
Topic: Point addition, scalar mult, ECDLP, ECDSA, secp256k1
Links to: → Silverfire, Jasmin, Cardano, Rust
File: Ouroboros
Topic: Cardano PoS consensus, VRF, KES, provable security
Links to: → Cardano, Midnight, EllipticCurveMath
File: ICP
Topic: Internet Computer, subnets, canisters, chain-key crypto, NNS
Links to: → Cardano, Ouroboros, Rust, Haskell
File: PostQuantumCardano
Topic: ML-DSA, SLH-DSA, CIP-0206, verify-old-sign-new
Links to: → EllipticCurveMath, Silverfire, Cardano, Jasmin
File: Pyth
Topic: Decentralized oracle, US Commerce GDP data, Cardano Critical Integration
Links to: → Cardano, Ouroboros, EllipticCurveMath, Midnight
File: SingularityNET
Topic: Decentralized AI marketplace, Ben Goertzel, ASI Alliance, Cardano migration
Links to: → Cardano, Haskell, Midnight, Pyth
File: MathGuide
Topic: Full progression: arithmetic to open problems (Riemann, P vs NP, Langlands)
Links to: → EllipticCurveMath, Silverfire, Haskell, Thompson_Sampling, PyTorch
File: Glossary
Topic: Domain-specific term definitions (RL, crypto, blockchain, ML)
Links to: → MathGuide, Thompson_Sampling, EllipticCurveMath, Cardano, PyTorch
File: Physics2026
Topic: Quantum computing threshold, new states of matter, Shor optimization, Fermi-Hubbard
Links to: → PostQuantumCardano, EllipticCurveMath, MathGuide, Silverfire
File: Chemistry2026
Topic: Battery chemistry (solid-state, sodium-ion, iron-air), AI + materials discovery
Links to: → MathGuide, PyTorch, Physics2026, SingularityNET
File: Mechanics
Topic: Newton, Lagrangian, thermodynamics, entropy, quantum, relativity, fluids
Links to: → MathGuide, Physics2026, Robotics, Pendulum
File: Robotics
Topic: Kinematics, dynamics, control, perception, SLAM, sim-to-real, RL
Links to: → Mechanics, PyTorch, Physics2026, Chemistry2026
File: Engineering
Topic: Control systems, signal processing, structural, materials, manufacturing
Links to: → Mechanics, Robotics, MathGuide, Chemistry2026
File: NaturalScience
Topic: Biology, genetics, neuroscience, ecology, evolution, earth science
Links to: → MathGuide, Physics2026, Chemistry2026, TransformerAttention

[[LLM_Agents]]: Memory_Management.md
Module 7: LLM Agents & Tool Use — ReAct, PocketFlow, tool calling: Module 8: rolling summary, session store, cross-session memory
[[PolicyGradients]] [[PyTorch]]: [[LLM_Agents]], [[z3po-api]]
[[LLM_Agents]]: Self_Correction.md
Module 7: LLM Agents & Tool Use — ReAct, PocketFlow, tool calling: Module 9: detect, auto-log, confirm, feedback loop
[[PolicyGradients]] [[PyTorch]]: [[Memory_Management]], [[z3po-api]], [[Corrections]]
[[LLM_Agents]]: Fivetran_Credit.md
Module 7: LLM Agents & Tool Use — ReAct, PocketFlow, tool calling: Independent implementation credit + comparison
[[PolicyGradients]] [[PyTorch]]: [[Agents_Schema]]
[[LLM_Agents]]: Open_Book_Experiment.md
Module 7: LLM Agents & Tool Use — ReAct, PocketFlow, tool calling: 4B general knowledge test + correction loop
[[PolicyGradients]] [[PyTorch]]: [[Self_Correction]], [[Memory_Management]]

test_memory.py: GPU-Issue.md
Module 8 integration test (31-turn, summarization, cross-session): Vulkan GPU path resolved (Dec 13). 100% GPU confirmed.
[[Memory_Management]]: [[z3po-api-startup]]
test_memory.py: Sophontic_Geometric_Reasoning.md
Module 8 integration test (31-turn, summarization, cross-session): Geometry > size. Perturbation eval. 124M matches frontier.
[[Memory_Management]]: [[LLM_Agents]], [[Self_Correction]]
test_memory.py: Why_This_Matters.md
Module 8 integration test (31-turn, summarization, cross-session): The thesis. One box, one agent, no cloud. Proof of concept.
[[Memory_Management]]: [[STORY]], [[Self_AI_Business]]
test_memory.py: 20turn_recall.md
Module 8 integration test (31-turn, summarization, cross-session): 20-turn memory test results
test_memory.py: 20turn_test.md
Module 8 integration test (31-turn, summarization, cross-session): 20-turn memory test (planted decisions)

- **Decisions.md** — Auto-logged constraints and decisions (Module 10). Newest first.
- **UPDATES.md** — Dated project changelog (newest first).
- **README.md** — Original Contributions section: 5 novel findings (vault-as-memory, Module 10, output-vocabulary rule, runner discovery, conditional-edge principle)
- **DuckDB_Comparison.md** — Cross-algorithm RL comparison (CSV to SQL to table).

- Pinned.md — Pinned facts (always-injected constraints, Module 10b)

-  — cross-encoder reranker (ms-marco-MiniLM-L6-v2, 62ms CPU)
