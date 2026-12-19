# Natural Science

The study of the physical world: biology, ecology, evolution, neuroscience,
and the patterns that connect them.

## Biology: The Core Principles

Principle: Cell theory
What it is: All living things are made of cells.
Principle: Evolution by natural selection
What it is: Variation + inheritance + differential survival = adaptation.
Principle: Central dogma
What it is: DNA -> RNA -> Protein.
Principle: Homeostasis
What it is: Living systems maintain internal stability.
Principle: Energy flow
What it is: Sun -> producers -> consumers -> decomposers. ~10% transfer per step.

## Genetics and Molecular Biology

Concept: DNA
What it is: Double helix. 4 bases. ~3 billion base pairs in humans.
Concept: Gene
What it is: A segment of DNA that codes for a protein or functional RNA.
Concept: Mutation
What it is: A change in the DNA sequence. Raw material of evolution.
Concept: CRISPR
What it is: Programmable gene editing. Cut DNA at a specific location.
Concept: Protein folding
What it is: A 1D chain folds into 3D. Structure determines function.
Concept: AlphaFold
What it is: Deep learning predicts protein 3D structure from sequence.

### AlphaFold and the ML Connection

Detail: Input
What: Amino acid sequence (1D string)
Detail: Output
What: 3D coordinates of every atom
Detail: Architecture
What: Evoformer (attention over MSA) + Structure Module
Detail: Training data
What: PDB: ~200,000 experimentally determined structures
Detail: Accuracy
What: ~90% near-experimental quality
Detail: Impact
What: 200 million+ predicted structures.

This is attention (TransformerAttention.md) applied to biology. The MSA is like a "context" of related sequences.

## Neuroscience

Concept: Neuron
What it is: Excitable cell. Receives, integrates, fires.
Concept: Synapse
What it is: The gap between neurons. Chemical or electrical.
Concept: Neurotransmitters
What it is: Dopamine (reward), serotonin (mood), glutamate (excitation), GABA (inhibition).
Concept: Plasticity
What it is: Synapses strengthen or weaken with use. Hebb: "fire together, wire together."
Concept: Cortex
What it is: ~86 billion neurons in the human brain.

### The Brain-ML Connection

Brain: Neuron
ML equivalent: Artificial neuron (weighted sum + activation)
Brain: Synapse weight
ML equivalent: Connection weight (w)
Brain: Hebbian learning
ML equivalent: Gradient descent
Brain: Cortical layers
ML equivalent: Network layers
Brain: Attention (prefrontal cortex)
ML equivalent: Attention mechanism
Brain: Dopamine prediction error
ML equivalent: TD error (your RL modules)
Brain: Sleep (memory consolidation)
ML equivalent: Weight decay / regularization

## Ecology

Concept: Ecosystem
What it is: A community of organisms + their physical environment.
Concept: Trophic levels
What it is: Producers -> primary consumers -> secondary consumers.
Concept: Carrying capacity (K)
What it is: The max population an environment can sustain.
Concept: Lotka-Volterra
What it is: Predator-prey dynamics. Two coupled ODEs.
Concept: Keystone species
What it is: A species whose removal collapses the ecosystem.
Concept: Feedback loops
What it is: Positive (amplifying) or negative (stabilizing).

### The ML Connection

Ecology concept: Population dynamics
ML / RL equivalent: Agent populations in multi-agent RL
Ecology concept: Carrying capacity
ML / RL equivalent: Resource constraints (compute, memory)
Ecology concept: Niche
ML / RL equivalent: Specialization
Ecology concept: Co-evolution
ML / RL equivalent: Adversarial training
Ecology concept: Extinction
ML / RL equivalent: Model collapse
Ecology concept: Symbiosis
ML / RL equivalent: Multi-agent cooperation

## Evolution

Concept: Natural selection
What it is: Differential survival. The "fitness function."
Concept: Genetic drift
What it is: Random changes in allele frequency.
Concept: Speciation
What it is: One species splits into two.
Concept: Convergent evolution
What it is: Unrelated species evolve similar traits.
Concept: Evolutionary algorithms
What it is: GA, NSGA-II. Evolution as optimization.

### Evolutionary Algorithms in ML

Algorithm: Genetic Algorithm (GA)
What it does: Population of solutions. Select, crossover, mutate.
Algorithm: Neuroevolution (NEAT)
What it does: Evolve neural network topology + weights. No gradient.
Algorithm: Evolutionary Strategy (ES)
What it does: Evolve policy parameters. Used by OpenAI for robotics.
Algorithm: CMA-ES
What it does: Covariance Matrix Adaptation. Workhorse of evolutionary optimization.

Your bandit algorithms are a simplified version of evolutionary dynamics. Explore = mutation. Exploit = selection.

## Earth Science

Field: Geology
What it studies: Rocks, minerals, plate tectonics, earthquakes.
Field: Atmospheric science
What it studies: Weather, climate, fluid dynamics.
Field: Oceanography
What it studies: Ocean currents, thermohaline circulation.
Field: Climate science
What it studies: Carbon cycle, feedback loops, tipping points.

### Climate as a Complex System

Feedback: Ice-albedo
Type: Positive (amplifying)
Effect: Less ice -> less reflection -> more heating
Feedback: Water vapor
Type: Positive
Effect: Warmer air holds more vapor -> more greenhouse
Feedback: Cloud feedback
Type: Uncertain
Effect: Low clouds cool, high clouds warm.
Feedback: Carbon cycle (ocean)
Type: Negative (stabilizing)
Effect: Warmer ocean absorbs more CO2.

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
