# Natural Science

> TL;DR: Natural science study notes. 2026 curriculum.

The study of the physical world: biology, ecology, evolution, neuroscience,
and the patterns that connect them.

## Biology: The Core Principles

| Principle | What it is |
|-----------|-----------|
| Cell theory | All living things are made of cells. |
| Evolution by natural selection | Variation + inheritance + differential survival = adaptation. |
| Central dogma | DNA -> RNA -> Protein. |
| Homeostasis | Living systems maintain internal stability. |
| Energy flow | Sun -> producers -> consumers -> decomposers. ~10% transfer per step. |

## Genetics and Molecular Biology

| Concept | What it is |
|---------|-----------|
| DNA | Double helix. 4 bases. ~3 billion base pairs in humans. |
| Gene | A segment of DNA that codes for a protein or functional RNA. |
| Mutation | A change in the DNA sequence. Raw material of evolution. |
| CRISPR | Programmable gene editing. Cut DNA at a specific location. |
| Protein folding | A 1D chain folds into 3D. Structure determines function. |
| AlphaFold | Deep learning predicts protein 3D structure from sequence. |

### AlphaFold and the ML Connection

| Detail | What |
|--------|------|
| Input | Amino acid sequence (1D string) |
| Output | 3D coordinates of every atom |
| Architecture | Evoformer (attention over MSA) + Structure Module |
| Training data | PDB: ~200,000 experimentally determined structures |
| Accuracy | ~90% near-experimental quality |
| Impact | 200 million+ predicted structures. |

This is attention (TransformerAttention.md) applied to biology. The MSA is like a "context" of related sequences.

## Neuroscience

| Concept | What it is |
|---------|-----------|
| Neuron | Excitable cell. Receives, integrates, fires. |
| Synapse | The gap between neurons. Chemical or electrical. |
| Neurotransmitters | Dopamine (reward), serotonin (mood), glutamate (excitation), GABA (inhibition). |
| Plasticity | Synapses strengthen or weaken with use. Hebb: "fire together, wire together." |
| Cortex | ~86 billion neurons in the human brain. |

### The Brain-ML Connection

| Brain | ML equivalent |
|-------|---------------|
| Neuron | Artificial neuron (weighted sum + activation) |
| Synapse weight | Connection weight (w) |
| Hebbian learning | Gradient descent |
| Cortical layers | Network layers |
| Attention (prefrontal cortex) | Attention mechanism |
| Dopamine prediction error | TD error (your RL modules) |
| Sleep (memory consolidation) | Weight decay / regularization |

## Ecology

| Concept | What it is |
|---------|-----------|
| Ecosystem | A community of organisms + their physical environment. |
| Trophic levels | Producers -> primary consumers -> secondary consumers. |
| Carrying capacity (K) | The max population an environment can sustain. |
| Lotka-Volterra | Predator-prey dynamics. Two coupled ODEs. |
| Keystone species | A species whose removal collapses the ecosystem. |
| Feedback loops | Positive (amplifying) or negative (stabilizing). |

### The ML Connection

| Ecology concept | ML / RL equivalent |
|----------------|-------------------|
| Population dynamics | Agent populations in multi-agent RL |
| Carrying capacity | Resource constraints (compute, memory) |
| Niche | Specialization |
| Co-evolution | Adversarial training |
| Extinction | Model collapse |
| Symbiosis | Multi-agent cooperation |

## Evolution

| Concept | What it is |
|---------|-----------|
| Natural selection | Differential survival. The "fitness function." |
| Genetic drift | Random changes in allele frequency. |
| Speciation | One species splits into two. |
| Convergent evolution | Unrelated species evolve similar traits. |
| Evolutionary algorithms | GA, NSGA-II. Evolution as optimization. |

### Evolutionary Algorithms in ML

| Algorithm | What it does |
|-----------|-------------|
| Genetic Algorithm (GA) | Population of solutions. Select, crossover, mutate. |
| Neuroevolution (NEAT) | Evolve neural network topology + weights. No gradient. |
| Evolutionary Strategy (ES) | Evolve policy parameters. Used by OpenAI for robotics. |
| CMA-ES | Covariance Matrix Adaptation. Workhorse of evolutionary optimization. |

Your bandit algorithms are a simplified version of evolutionary dynamics. Explore = mutation. Exploit = selection.

## Earth Science

| Field | What it studies |
|-------|----------------|
| Geology | Rocks, minerals, plate tectonics, earthquakes. |
| Atmospheric science | Weather, climate, fluid dynamics. |
| Oceanography | Ocean currents, thermohaline circulation. |
| Climate science | Carbon cycle, feedback loops, tipping points. |

### Climate as a Complex System

| Feedback | Type | Effect |
|----------|------|--------|
| Ice-albedo | Positive (amplifying) | Less ice -> less reflection -> more heating |
| Water vapor | Positive | Warmer air holds more vapor -> more greenhouse |
| Cloud feedback | Uncertain | Low clouds cool, high clouds warm. |
| Carbon cycle (ocean) | Negative (stabilizing) | Warmer ocean absorbs more CO2. |

The math: coupled differential equations, chaos theory, sensitivity analysis.

## The Big Picture

Physics (Mechanics, Quantum, Thermodynamics)
  -> Chemistry (bonds, reactions, materials)
    -> Biology (molecules, cells, organisms)
      -> Ecology (populations, ecosystems)
        -> Evolution (adaptation over time)

Math (MathGuide)
  -> Engineering (applied physics)
    -> Robotics (engineering + AI)
      -> AI / ML (your RL curriculum)
        -> Applied to biology (AlphaFold)
        -> Applied to ecology (population modeling)
        -> Applied to climate (coupled ODEs)

Every discipline is a node in the same graph. The math is the connective tissue.

## See Also

- [[MathGuide]] (the math behind every concept above)
- [[Physics2026]] (quantum computing, new states of matter)
- [[Chemistry2026]] (molecular biology, battery chemistry)
- [[Mechanics]] (the physics of living systems)
- [[Robotics]] (AI applied to the physical world)
- [[TransformerAttention]] (AlphaFold, the brain-ML connection)
- [[Thompson_Sampling]] (evolutionary dynamics, exploration)
