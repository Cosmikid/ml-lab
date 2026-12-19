# Chemistry: State of the Field (2026)

The frontier as of December 2026. Dominated by battery chemistry
and the convergence of AI + materials science.

## Battery Chemistry: The Post-Lithium Race

### Solid-State Lithium (the "holy grail")

Metric: Energy density
Current Li-ion: 200-300 Wh/kg
Solid-State (2026 target): 400-500 Wh/kg (commercial), 500-600 (lab)
Metric: Anode
Current Li-ion: Graphite
Solid-State (2026 target): Lithium metal (suppressed dendrites)
Metric: Electrolyte
Current Li-ion: Liquid (flammable)
Solid-State (2026 target): Solid (sulfide, oxide, or polymer)
Metric: Safety
Current Li-ion: Thermal runaway risk
Solid-State (2026 target): Non-flammable

Key breakthroughs in 2026:
- **Silver coating** (Nature Materials, Jan 2026): Heat-treated Ag layer on solid electrolyte. 5x more crack-resistant. Prevents lithium intrusion during fast charging.
- **Silicon-carbon composite anodes**: Pure silicon expands 300% when lithiated. The fix: blend Si nanoparticles into a carbon matrix that buffers the volume change. Already shipping (Mercedes-AMG, 298 Wh/kg, 600 kW charging).
- **AI-designed electrolytes** (Cornell, Aug 2026): IonNet framework identified 87 fast-ion conductor candidates from 4,500 compounds. 13 confirmed by simulation. AI + chemistry is now the primary discovery method.

### Sodium-Ion (the commercial tipping point)

Metric: Energy density
Sodium-Ion (2026): 160-200 Wh/kg
LFP Lithium-Ion: 175-200 Wh/kg
Metric: Cycle life
Sodium-Ion (2026): Up to 20,000 cycles
LFP Lithium-Ion: ~8,000 cycles
Metric: Efficiency
Sodium-Ion (2026): ~96%
LFP Lithium-Ion: ~93-94%
Metric: Operating temp
Sodium-Ion (2026): -40C to 60C (passive cooling)
LFP Lithium-Ion: Requires active cooling above 25C
Metric: Critical minerals
Sodium-Ion (2026): No cobalt, nickel, or lithium
LFP Lithium-Ion: Lithium essential
Metric: Abundance
Sodium-Ion (2026): Sodium: 23,600 ppm in crust
LFP Lithium-Ion: Lithium: ~20 ppm

Commercial status: CATL (Naxtra, Tener Sodium), BYD, HiNa, Faradion
all shipping or scaling in 2026. CATL expects 10,000-20,000 EVs
with sodium-ion cells this year.

### Beyond Lithium and Sodium

Chemistry: **Iron-air** (Form Energy)
What it is: Reversible rusting of iron. Multi-day storage. Non-toxic.
Status: Manufacturing at scale (2025+)
Chemistry: **Fluoride-ion** (Politecnico di Milano)
What it is: Lithium-free, non-flammable. 2x cycle life of Li-ion.
Status: Lab stage
Chemistry: **Zinc-ion**
What it is: Safer, cheaper than Li-ion.
Status: Emerging
Chemistry: **Magnesium-ion**
What it is: Nearly 2x volumetric capacity of Li-ion.
Status: Early
Chemistry: **Vitamin B-12 catalyst** (U. Cordoba)
What it is: Rechargeable battery using B-12 as redox catalyst. 250 cycles.
Status: Lab stage
Chemistry: **Iodine 4-electron** (UCL, Nature, Nov 2026)
What it is: Water-based battery. Iodine transfers 4 electrons (vs 1-2 typical).
Status: Lab stage

## AI + Chemistry: The New Discovery Method

The biggest shift in 2026 is not a new material. It is a new METHOD.

Project: **IonNet** (Cornell, Aug 2026)
What it does: Predicts Li-ion mobility in solids from chemical composition alone
Result: 87 candidates from 4,500 compounds. 13 confirmed.
Project: **AI electrolyte design**
What it does: Generates candidate electrolyte formulations, ranks by predicted performance
Result: Replaces years of trial-and-error
Project: **AlphaFold-style for materials**
What it does: Predict crystal structures from composition
Result: Accelerates solid-state electrolyte discovery

This is the same pattern as your RL curriculum: the AI does not
"understand" chemistry. It learns the mapping from composition to
property, then proposes candidates that humans verify.

## The Math Connection

Chemistry concept: Crystal structure prediction
Math behind it: Group theory, symmetry operations
Your vault note: [[MathGuide]] (Section 8: Abstract Algebra)
Chemistry concept: Band structure (semiconductors)
Math behind it: Linear algebra, eigenvalue problems
Your vault note: [[MathGuide]] (Section 5: Linear Algebra)
Chemistry concept: Reaction kinetics
Math behind it: Differential equations, probability
Your vault note: [[MathGuide]] (Section 4: Calculus)
Chemistry concept: DFT (density functional theory)
Math behind it: Variational calculus, functional optimization
Your vault note: [[MathGuide]] (Section 4: Calculus)
Chemistry concept: AI materials discovery
Math behind it: Neural networks, gradient descent
Your vault note: [[PyTorch]], [[MathGuide]] (Section 5)

## See Also

- [[MathGuide]] (the math behind every concept above)
- [[PyTorch]] (AI + chemistry uses the same ML stack)
- [[Physics2026]] (quantum computing will solve battery design problems)
- [[SingularityNET]] (decentralized AI could run materials discovery)
