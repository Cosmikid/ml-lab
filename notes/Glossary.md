# Glossary

Domain-specific definitions. How THIS vault uses each term.
Not a general dictionary — a precision reference for Z3PO's answers.

## RL Terms

Term: **Reward**
In this vault: Scalar signal (r) the agent receives. In CartPole: +1 per step, -1 on failure.
Term: **Policy (pi)**
In this vault: The agent's behavior. Maps state to action distribution.
Term: **Value function V(s)**
In this vault: Expected return from state s under policy pi.
Term: **Q-function Q(s,a)**
In this vault: Expected return from taking action a in state s, then following pi.
Term: **TD error**
In this vault: r + gamma*V(s') - V(s). The "surprise." Drives learning in A2C/PPO.
Term: **GAE**
In this vault: Generalized Advantage Estimation. Multi-step TD error with lambda weighting.
Term: **Exploration**
In this vault: Trying non-optimal actions to gather information. Epsilon-greedy, Thompson sampling.
Term: **Exploitation**
In this vault: Playing the current best-known action.
Term: **Regret**
In this vault: Cumulative loss vs optimal policy. O(K log T) is the target.
Term: **MAE**
In this vault: Mean Absolute Error. Average of
col2: estimate - true
col3: across all arms.
Term: **Episode**
In this vault: One complete run of the environment (start to terminal state).
Term: **Timestep**
In this vault: One (state, action, reward, next_state) transition.
Term: **On-policy**
In this vault: Learning from the current policy's data (A2C, REINFORCE).
Term: **Off-policy**
In this vault: Learning from a different policy's data (DQN, SAC, tabular Q).
Term: **Bootstrapping**
In this vault: Using your own current estimate to update itself. TD does this. MC does not.

## Crypto Terms

Term: **Constant-time**
In this vault: Every operation takes the same CPU cycles regardless of secret input. Prevents timing side-channels.
Term: **ECDLP**
In this vault: Elliptic Curve Discrete Logarithm Problem. Given k*G and G, find k. Hard. ~2^128 ops.
Term: **Scalar multiplication**
In this vault: k*G = G+G+...+G (k times). The one-way function in ECDSA.
Term: **Point at infinity**
In this vault: Identity element of the elliptic curve group. P + O = P.
Term: **Finite field**
In this vault: Integers mod a prime p. The "number system" elliptic curves live in.
Term: **Nonce**
In this vault: Random number r used in ECDSA signing. Must be unique per signature.
Term: **VRF**
In this vault: Verifiable Random Function. Ouroboros slot leader selection. Private until revealed.
Term: **KES**
In this vault: Key Evolving Signature. Block producer keys rotate. Compromise only affects forward signing.
Term: **LWE**
In this vault: Learning With Errors. Lattice problem. Foundation of ML-DSA/ML-KEM (post-quantum).
Term: **zk-SNARK**
In this vault: Zero-Knowledge Succinct Non-Interactive Argument of Knowledge. Prove without reveal.
Term: **Halo2**
In this vault: ADL-based proving system. Used by Zcash (Orchard) and Midnight.
Term: **BLS12-381**
In this vault: Pairing-friendly curve. Used in CIP-133 for multi-scalar multiplication (ZK).

## Blockchain Terms

Term: **UTxO**
In this vault: Unspent Transaction Output. Cardano/Bitcoin model. No account balances.
Term: **Plutus Core**
In this vault: The small functional language Cardano nodes execute. UPLC is the untyped form.
Term: **Plutarch**
In this vault: Haskell EDSL that compiles to Plutus Core. You write Haskell, get UPLC.
Term: **Cost model**
In this vault: CPU steps + memory budget for each Plutus script. Updated per hard fork.
Term: **Partner chain**
In this vault: Independent blockchain tied to L1 (Midnight to Cardano). Not an L2.
Term: **Canister**
In this vault: ICP smart contract. Stateful, Wasm, can hold GBs of data, serve HTTP.
Term: **Subnet**
In this vault: ICP group of 13-40 nodes. Independent consensus. ~50 subnets.
Term: **Chain-key**
In this vault: ICP threshold cryptography. One public key per subnet. No single node holds the private key.
Term: **Pentad**
In this vault: Cardano governance: IOG + Cardano Foundation + EMURGO + Midnight + Intersect.
Term: **Critical Integration**
In this vault: Protocol-level feature ratified by Cardano governance. Pyth is the first.

## ML Terms

Term: **RAG**
In this vault: Retrieval-Augmented Generation. Retrieve relevant chunks, inject into LLM context.
Term: **Embedding**
In this vault: A vector (768-dim for nomic-embed-text) representing a chunk's meaning.
Term: **Cosine similarity**
In this vault: Dot product of normalized vectors. 1.0 = identical, 0.0 = orthogonal.
Term: **Chunk**
In this vault: A piece of text (800 chars, paragraph-aware) fed to the embedding model.
Term: **Top-k**
In this vault: Number of most relevant chunks retrieved. k=5 in this vault.
Term: **Gradient descent**
In this vault: Update parameters in the direction that reduces loss. The engine of backprop.
Term: **Backprop**
In this vault: Chain rule applied to a computation graph. Computes gradients for all parameters.
Term: **Loss function**
In this vault: The number you minimize. Cross-entropy (classification), MSE (regression).
Term: **Overfitting**
In this vault: Model memorizes training data, fails on new data. DQN at 500k timesteps.

## See Also

- [[MathGuide]] (the math behind every term above)
- [[Thompson_Sampling]] (regret, MAE, exploration in practice)
- [[EllipticCurveMath]] (ECDLP, scalar mult, finite fields in practice)
- [[Cardano]] (UTxO, Plutus, cost model in practice)
- [[PyTorch]] (backprop, tensors, training loops in practice)
