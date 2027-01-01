# ML Lab — Index

| File | Topic | Links to |
|------|-------|----------|
| EpsilonGreedy | Module 1: ε-greedy bandit | → Thompson Sampling, MDP |   
| Thompson_Sampling | Module 1: Bandits | → MDP |
| Markov Decision Process | Module 2: MDPs | → Monte Carlo |
| MonteCarlo | Module 3: MC Learning | → TD Learning |
| TD_Learning | Module 4: TD / Q-Learning | → MC, Policy Gradients |
| PolicyGradients | Module 5: PG / PPO | → TD Learning |
| PyTorch | Module 6: Implementation | → TD, PG |
| a2c_cartpole | A2C experiment | → Policy Gradients |
| Q_Learning | Q-Learning / DQN | → TD Learning |
| Pendulum | Continuous control (A2C vs SAC) | → PolicyGradients, TD_Learning |
| z3po-api | FastAPI endpoint reference (POST /ask) | → Z3PO RAG |
| z3po-api-startup | Uvicorn startup + venv activation | → z3po-api |   
| z3po-api-session | Session log: API setup + GBrain decision | → z3po-api, z3po-api-startup |   
| ppo_cartpole | PPO experiment (clipped surrogate + GAE) | → PolicyGradients, a2c_cartpole |   
| gridworld_value_iteration | Module 2: Value Iteration | → MDP, Thompson Sampling, TD_Learning |
| Corrections | User corrections (override vault) | → all notes |
| GPU-Issue | gfx1035 diagnostic log | → (standalone) |
| TransformerAttention | Multi-head attention explainer | → PolicyGradients, PyTorch |   
| Cardano | Smart contracts, Plutus, UTxO, governance | → Midnight, Silverfire |
| Midnight | Privacy partner chain, Compact, ZK proofs | → Cardano, Silverfire |
| Haskell | Functional language, Plutus/Plutarch, type system | → Cardano, Midnight, Silverfire |
| Jasmin | Verified compiler → constant-time assembly, Coq proofs | → Silverfire, Cardano, Haskell |
| Rust | Ownership, memory safety, no GC, Solana/Polkadot | → Haskell, Silverfire, Cardano, Jasmin |
| EllipticCurveMath | Point addition, scalar mult, ECDLP, ECDSA, secp256k1 | → Silverfire, Jasmin, Cardano, Rust |
| Ouroboros | Cardano PoS consensus, VRF, KES, provable security | → Cardano, Midnight, EllipticCurveMath |
| ICP | Internet Computer, subnets, canisters, chain-key crypto, NNS | → Cardano, Ouroboros, Rust, Haskell |
| PostQuantumCardano | ML-DSA, SLH-DSA, CIP-0206, verify-old-sign-new | → EllipticCurveMath, Silverfire, Cardano, Jasmin |
| Pyth | Decentralized oracle, US Commerce GDP data, Cardano Critical Integration | → Cardano, Ouroboros, EllipticCurveMath, Midnight |
| SingularityNET | Decentralized AI marketplace, Ben Goertzel, ASI Alliance, Cardano migration | → Cardano, Haskell, Midnight, Pyth |
| MathGuide | Full progression: arithmetic to open problems (Riemann, P vs NP, Langlands) | → EllipticCurveMath, Silverfire, Haskell, Thompson_Sampling, PyTorch |
| Glossary | Domain-specific term definitions (RL, crypto, blockchain, ML) | → MathGuide, Thompson_Sampling, EllipticCurveMath, Cardano, PyTorch |
| Physics2026 | Quantum computing threshold, new states of matter, Shor optimization, Fermi-Hubbard | → PostQuantumCardano, EllipticCurveMath, MathGuide, Silverfire |
| Chemistry2026 | Battery chemistry (solid-state, sodium-ion, iron-air), AI + materials discovery | → MathGuide, PyTorch, Physics2026, SingularityNET |
| Mechanics | Newton, Lagrangian, thermodynamics, entropy, quantum, relativity, fluids | → MathGuide, Physics2026, Robotics, Pendulum |
| Robotics | Kinematics, dynamics, control, perception, SLAM, sim-to-real, RL | → Mechanics, PyTorch, Physics2026, Chemistry2026 |
| Engineering | Control systems, signal processing, structural, materials, manufacturing | → Mechanics, Robotics, MathGuide, Chemistry2026 |
| NaturalScience | Biology, genetics, neuroscience, ecology, evolution, earth science | → MathGuide, Physics2026, Chemistry2026, TransformerAttention |

| [[LLM_Agents]] | Module 7: LLM Agents & Tool Use — ReAct, PocketFlow, tool calling | [[PolicyGradients]] [[PyTorch]] |
| Memory_Management.md | Module 8: rolling summary, session store, cross-session memory | [[LLM_Agents]], [[z3po-api]] |
| Self_Correction.md | Module 9: detect, auto-log, confirm, feedback loop | [[Memory_Management]], [[z3po-api]], [[Corrections]] |
| Fivetran_Credit.md | Independent implementation credit + comparison | [[Agents_Schema]] |
| Open_Book_Experiment.md | 4B general knowledge test + correction loop | [[Self_Correction]], [[Memory_Management]] |

| test_memory.py | Module 8 integration test (31-turn, summarization, cross-session) | [[Memory_Management]] |
| GPU-Issue.md | Vulkan GPU path resolved (Dec 13). 100% GPU confirmed. | [[z3po-api-startup]] |
| Sophontic_Geometric_Reasoning.md | Geometry > size. Perturbation eval. 124M matches frontier. | [[LLM_Agents]], [[Self_Correction]] |
| Why_This_Matters.md | The thesis. One box, one agent, no cloud. Proof of concept. | [[STORY]], [[Self_AI_Business]] |
| 20turn_recall.md | 20-turn memory test results |
| 20turn_test.md | 20-turn memory test (planted decisions) |

- **Decisions.md** — Auto-logged constraints and decisions (Module 10). Newest first.
- **UPDATES.md** — Dated project changelog (newest first).
- **README.md** — Original Contributions section: 5 novel findings (vault-as-memory, Module 10, output-vocabulary rule, runner discovery, conditional-edge principle)
- **DuckDB_Comparison.md** — Cross-algorithm RL comparison (CSV to SQL to table).

- Pinned.md — Pinned facts (always-injected constraints, Module 10b)

-  — 9B A/B test: 14/18 vs 17/18. Bigger model is worse at RAG.

-  — FLIP/HOLD/TRANSFER: 24/30. HOLD 12/12, TRANSFER 6/6. System generalizes.

- [[Confidence_Guard]] — 0.50 threshold, 3-layer design (skip / gray zone / inject). Dec 20.
- [[Embed_Config]] — 800-char paragraph-aware chunks, nomic-embed-text 768-dim, ChromaDB. Dec 20.
- [9B_vs_4B_Benchmark](9B_vs_4B_Benchmark.md) — A/B test: 9B=14/18 vs 4B=17/18. 5x slower, 3 worse. Model size is not the fix. Links: [[Perturbation_Eval]]
- [Perturbation_Eval](Perturbation_Eval.md) — 30-pair FLIP/HOLD/TRANSFER eval. 26/30 (±4 variance), 3-4/5 FLIP. Stable failures = parametric override. Links: [[9B_vs_4B_Benchmark]]
EOF   
| Chunk_Size_Experiment | Chunk size A/B test (400/600/800/1000) | [[Embed_Config]] |
| KVBits | 2KB int4 KV cache compression (parked, NVIDIA-only) | [[GPU-Issue]] |
| Feynman | Open-source research agent (parked, different domain) | [[LLM_Agents]] |
| Attention_Is_All_You_Need | Attention Is All You Need | [[LLM_Agents]] |
- [ValueBonusesUsingEnsembleErrorsForExplor](ValueBonusesUsingEnsembleErrorsForExplor.md) — RL, ensemble exploration (arXiv)
- [TheOpenAntARobotPlatformForReinforcement](TheOpenAntARobotPlatformForReinforcement.md) — RL, robotics platform (arXiv)
- [SwsSelfAwareWeaknessDrivenProblemSynthes](SwsSelfAwareWeaknessDrivenProblemSynthes.md) — LLM, self-awareness (arXiv)
- [MeganeuraPortableGpuTrainingAndInference](MeganeuraPortableGpuTrainingAndInference.md) — iGPU, portable inference (arXiv)
- [BridgehammerDnnBackdoorAttackViaCpuIgpuS](BridgehammerDnnBackdoorAttackViaCpuIgpuS.md) — iGPU, security (arXiv)
- [DoubleRobustSemiSupervisedInferenceForTh](DoubleRobustSemiSupervisedInferenceForTh.md) — ML, semi-supervised (arXiv)
- [RagSystemForSupportingJapaneseLitigation](RagSystemForSupportingJapaneseLitigation.md) — RAG, domain-specific (arXiv)
- [FromRagToAgenticRagForFaithfulIslamicQue](FromRagToAgenticRagForFaithfulIslamicQue.md) — RAG, agentic (arXiv)
- [MultihopRagBenchmarkingRetrievalAugmente](MultihopRagBenchmarkingRetrievalAugmente.md) — RAG, benchmarking (arXiv)
- [Weekly](Weekly.md) — Weekly digest (auto-generated)
EOF   
- [Z3PO Self-Description](Z3PO_Self_Description.md) — Agent self-description, vault-grounded (Dec 28)
| LinUCB | Contextual bandit (Module 1 extension) | → Thompson_Sampling, Markov Decision Process |
| EXP3 | Adversarial bandit (Module 1 extension) | → Thompson_Sampling, UCB1 |
| Name | Topic | → Links |
| Proximal_Policy_Optimization_Algorithms | Proximal Policy Optimization Algorithms | [[LLM_Agents]] |

- what_is_the.md — what is the (auto-stub)
