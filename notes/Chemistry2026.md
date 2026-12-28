# Chemistry: State of the Field (2026)

> TL;DR: Chemistry study notes. 2026 curriculum.

The frontier as of December 2026. Dominated by battery chemistry
and the convergence of AI + materials science.

## Battery Chemistry: The Post-Lithium Race

### Solid-State Lithium (the "holy grail")

| Metric | Current Li-ion | Solid-State (2026 target) |
|--------|---------------|--------------------------|
| Energy density | 200-300 Wh/kg | 400-500 Wh/kg (commercial), 500-600 (lab) |
| Anode | Graphite | Lithium metal (suppressed dendrites) |
| Electrolyte | Liquid (flammable) | Solid (sulfide, oxide, or polymer) |
| Safety | Thermal runaway risk | Non-flammable |

Key breakthroughs in 2026:
- **Silver coating** (Nature Materials, Jan 2026): Heat-treated Ag layer on solid electrolyte. 5x more crack-resistant. Prevents lithium intrusion during fast charging.
- **Silicon-carbon composite anodes**: Pure silicon expands 300% when lithiated. The fix: blend Si nanoparticles into a carbon matrix that buffers the volume change. Already shipping (Mercedes-AMG, 298 Wh/kg, 600 kW charging).
- **AI-designed electrolytes** (Cornell, Aug 2026): IonNet framework identified 87 fast-ion conductor candidates from 4,500 compounds. 13 confirmed by simulation. AI + chemistry is now the primary discovery method.

### Sodium-Ion (the commercial tipping point)

| Metric | Sodium-Ion (2026) | LFP Lithium-Ion |
|--------|-------------------|-----------------|
| Energy density | 160-200 Wh/kg | 175-200 Wh/kg |
| Cycle life | Up to 20,000 cycles | ~8,000 cycles |
| Efficiency | ~96% | ~93-94% |
| Operating temp | -40C to 60C (passive cooling) | Requires active cooling above 25C |
| Critical minerals | No cobalt, nickel, or lithium | Lithium essential |
| Abundance | Sodium: 23,600 ppm in crust | Lithium: ~20 ppm |

Commercial status: CATL (Naxtra, Tener Sodium), BYD, HiNa, Faradion
all shipping or scaling in 2026. CATL expects 10,000-20,000 EVs
with sodium-ion cells this year.

### Beyond Lithium and Sodium

| Chemistry | What it is | Status |
|-----------|-----------|--------|
| **Iron-air** (Form Energy) | Reversible rusting of iron. Multi-day storage. Non-toxic. | Manufacturing at scale (2025+) |
| **Fluoride-ion** (Politecnico di Milano) | Lithium-free, non-flammable. 2x cycle life of Li-ion. | Lab stage |
| **Zinc-ion** | Safer, cheaper than Li-ion. | Emerging |
| **Magnesium-ion** | Nearly 2x volumetric capacity of Li-ion. | Early |
| **Vitamin B-12 catalyst** (U. Cordoba) | Rechargeable battery using B-12 as redox catalyst. 250 cycles. | Lab stage |
| **Iodine 4-electron** (UCL, Nature, Nov 2026) | Water-based battery. Iodine transfers 4 electrons (vs 1-2 typical). | Lab stage |

## AI + Chemistry: The New Discovery Method

The biggest shift in 2026 is not a new material. It is a new METHOD.

| Project | What it does | Result |
|---------|-------------|--------|
| **IonNet** (Cornell, Aug 2026) | Predicts Li-ion mobility in solids from chemical composition alone | 87 candidates from 4,500 compounds. 13 confirmed. |
| **AI electrolyte design** | Generates candidate electrolyte formulations, ranks by predicted performance | Replaces years of trial-and-error |
| **AlphaFold-style for materials** | Predict crystal structures from composition | Accelerates solid-state electrolyte discovery |

This is the same pattern as your RL curriculum: the AI does not
"understand" chemistry. It learns the mapping from composition to
property, then proposes candidates that humans verify.

## The Math Connection

| Chemistry concept | Math behind it | Your vault note |
|------------------|---------------|-----------------|
| Crystal structure prediction | Group theory, symmetry operations | [[MathGuide]] (Section 8: Abstract Algebra) |
| Band structure (semiconductors) | Linear algebra, eigenvalue problems | [[MathGuide]] (Section 5: Linear Algebra) |
| Reaction kinetics | Differential equations, probability | [[MathGuide]] (Section 4: Calculus) |
| DFT (density functional theory) | Variational calculus, functional optimization | [[MathGuide]] (Section 4: Calculus) |
| AI materials discovery | Neural networks, gradient descent | [[PyTorch]], [[MathGuide]] (Section 5) |

## See Also

- [[MathGuide]] (the math behind every concept above)
- [[PyTorch]] (AI + chemistry uses the same ML stack)
- [[Physics2026]] (quantum computing will solve battery design problems)
- [[SingularityNET]] (decentralized AI could run materials discovery)
