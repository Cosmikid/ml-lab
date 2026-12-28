# Glossary

> TL;DR: Glossary of terms used across the vault. Cross-references for Z3PO and human readers.

Domain-specific definitions. How THIS vault uses each term.
Not a general dictionary — a precision reference for Z3PO's answers.

## RL Terms

| Term | In this vault |
|------|---------------|
| **Reward** | Scalar signal (r) the agent receives. In CartPole: +1 per step, -1 on failure. |
| **Policy (pi)** | The agent's behavior. Maps state to action distribution. |
| **Value function V(s)** | Expected return from state s under policy pi. |
| **Q-function Q(s,a)** | Expected return from taking action a in state s, then following pi. |
| **TD error** | r + gamma*V(s') - V(s). The "surprise." Drives learning in A2C/PPO. |
| **GAE** | Generalized Advantage Estimation. Multi-step TD error with lambda weighting. |
| **Exploration** | Trying non-optimal actions to gather information. Epsilon-greedy, Thompson sampling. |
| **Exploitation** | Playing the current best-known action. |
| **Regret** | Cumulative loss vs optimal policy. O(K log T) is the target. |
| **MAE** | Mean Absolute Error. Average of |estimate - true| across all arms. |
| **Episode** | One complete run of the environment (start to terminal state). |
| **Timestep** | One (state, action, reward, next_state) transition. |
| **On-policy** | Learning from the current policy's data (A2C, REINFORCE). |
| **Off-policy** | Learning from a different policy's data (DQN, SAC, tabular Q). |
| **Bootstrapping** | Using your own current estimate to update itself. TD does this. MC does not. |

## Crypto Terms

| Term | In this vault |
|------|---------------|
| **Constant-time** | Every operation takes the same CPU cycles regardless of secret input. Prevents timing side-channels. |
| **ECDLP** | Elliptic Curve Discrete Logarithm Problem. Given k*G and G, find k. Hard. ~2^128 ops. |
| **Scalar multiplication** | k*G = G+G+...+G (k times). The one-way function in ECDSA. |
| **Point at infinity** | Identity element of the elliptic curve group. P + O = P. |
| **Finite field** | Integers mod a prime p. The "number system" elliptic curves live in. |
| **Nonce** | Random number r used in ECDSA signing. Must be unique per signature. |
| **VRF** | Verifiable Random Function. Ouroboros slot leader selection. Private until revealed. |
| **KES** | Key Evolving Signature. Block producer keys rotate. Compromise only affects forward signing. |
| **LWE** | Learning With Errors. Lattice problem. Foundation of ML-DSA/ML-KEM (post-quantum). |
| **zk-SNARK** | Zero-Knowledge Succinct Non-Interactive Argument of Knowledge. Prove without reveal. |
| **Halo2** | ADL-based proving system. Used by Zcash (Orchard) and Midnight. |
| **BLS12-381** | Pairing-friendly curve. Used in CIP-133 for multi-scalar multiplication (ZK). |

## Blockchain Terms

| Term | In this vault |
|------|---------------|
| **UTxO** | Unspent Transaction Output. Cardano/Bitcoin model. No account balances. |
| **Plutus Core** | The small functional language Cardano nodes execute. UPLC is the untyped form. |
| **Plutarch** | Haskell EDSL that compiles to Plutus Core. You write Haskell, get UPLC. |
| **Cost model** | CPU steps + memory budget for each Plutus script. Updated per hard fork. |
| **Partner chain** | Independent blockchain tied to L1 (Midnight to Cardano). Not an L2. |
| **Canister** | ICP smart contract. Stateful, Wasm, can hold GBs of data, serve HTTP. |
| **Subnet** | ICP group of 13-40 nodes. Independent consensus. ~50 subnets. |
| **Chain-key** | ICP threshold cryptography. One public key per subnet. No single node holds the private key. |
| **Pentad** | Cardano governance: IOG + Cardano Foundation + EMURGO + Midnight + Intersect. |
| **Critical Integration** | Protocol-level feature ratified by Cardano governance. Pyth is the first. |

## ML Terms

| Term | In this vault |
|------|---------------|
| **RAG** | Retrieval-Augmented Generation. Retrieve relevant chunks, inject into LLM context. |
| **Embedding** | A vector (768-dim for nomic-embed-text) representing a chunk's meaning. |
| **Cosine similarity** | Dot product of normalized vectors. 1.0 = identical, 0.0 = orthogonal. |
| **Chunk** | A piece of text (800 chars, paragraph-aware) fed to the embedding model. |
| **Top-k** | Number of most relevant chunks retrieved. k=5 in this vault. |
| **Gradient descent** | Update parameters in the direction that reduces loss. The engine of backprop. |
| **Backprop** | Chain rule applied to a computation graph. Computes gradients for all parameters. |
| **Loss function** | The number you minimize. Cross-entropy (classification), MSE (regression). |
| **Overfitting** | Model memorizes training data, fails on new data. DQN at 500k timesteps. |

## See Also

- [[MathGuide]] (the math behind every term above)
- [[Thompson_Sampling]] (regret, MAE, exploration in practice)
- [[EllipticCurveMath]] (ECDLP, scalar mult, finite fields in practice)
- [[Cardano]] (UTxO, Plutus, cost model in practice)
- [[PyTorch]] (backprop, tensors, training loops in practice)
