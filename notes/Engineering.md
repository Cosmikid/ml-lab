# Engineering

Applied math and science to build things that work.
The bridge between "this is true" (physics) and "this works" (a bridge, a chip, a rocket).

## The Major Disciplines

Field: Mechanical
What it builds: Machines, structures, thermal systems
Key math: Mechanics, thermodynamics, FEM
Field: Electrical
What it builds: Circuits, power systems, signals
Key math: Circuit theory, EM, control
Field: Computer
What it builds: Software, hardware, systems
Key math: CS theory, architecture
Field: Civil
What it builds: Buildings, roads, bridges, dams
Key math: Structural, fluid, geotech
Field: Chemical
What it builds: Processes, materials, pharmaceuticals
Key math: Reaction kinetics, thermodynamics
Field: Aerospace
What it builds: Aircraft, rockets, satellites
Key math: Aerodynamics, propulsion, guidance
Field: Biomedical
What it builds: Medical devices, prosthetics, imaging
Key math: Biomechanics, signal processing
Field: Materials
What it builds: New alloys, composites, semiconductors
Key math: Crystallography, DFT, phase diagrams

## Control Systems

The single most important engineering discipline for robotics, manufacturing, and automation.

Concept: Transfer function
What it is: G(s) = Output(s) / Input(s). Frequency domain.
Concept: Feedback
What it is: Measure output, compare to target, adjust input. The core loop.
Concept: Stability
What it is: Does the system settle or diverge? Routh-Hurwitz, Nyquist, Bode.
Concept: PID
What it is: Proportional + Integral + Derivative. The 90% solution.
Concept: State-space
What it is: x_dot = Ax + Bu, y = Cx + Du. Modern formulation. MIMO.
Concept: LQR / LQG
What it is: Optimal linear control. LQG = Kalman filter + LQR.
Concept: MPC
What it is: Solve a finite-horizon optimization at every step. Handles constraints.
Concept: RL control
What it is: The controller learns from reward. Your vault.

### Bode and Nyquist (Frequency Domain)

Tool: Bode plot
What it shows: Gain (dB) and phase (degrees) vs frequency.
Tool: Nyquist plot
What it shows: Encircles of -1 point. Stability criterion.
Tool: Gain margin
What it shows: How much gain can increase before instability.
Tool: Phase margin
What it shows: How much phase lag before instability.

## Signal Processing

Concept: Sampling theorem
What it is: Sample at > 2x the highest frequency (Nyquist).
Concept: FFT
What it is: Fast Fourier Transform. Time to frequency domain. O(n log n).
Concept: Filter
What it is: Pass certain frequencies, block others.
Concept: Kalman filter
What it is: Optimal state estimator for noisy measurements. GPS, IMU fusion.
Concept: Wavelet transform
What it is: Multi-resolution analysis. Better than FFT for non-stationary signals.
Concept: Compressed sensing
What it is: Reconstruct a signal from fewer samples than Nyquist requires.

## Structural Engineering

Concept: Stress
What it is: Force per unit area. Sigma = F/A.
Concept: Strain
What it is: Deformation per unit length.
Concept: Youngs modulus
What it is: E = stress / strain. Steel: 200 GPa. Aluminum: 70 GPa.
Concept: Yield strength
What it is: The stress at which a material permanently deforms.
Concept: Fatigue
What it is: Failure under cyclic loading. Cracks grow with each cycle.
Concept: FEM
What it is: Discretize a structure into elements. Solve for stress/strain.
Concept: Topology optimization
What it is: Remove material where stress is low. Lightest for load.

## Materials Science

Class: Metals
Examples: Steel, aluminum, titanium
Key property: Strong, conductive, malleable
Class: Ceramics
Examples: Silicon carbide, zirconia
Key property: Hard, brittle, heat-resistant
Class: Polymers
Examples: Nylon, PEEK, epoxy
Key property: Light, flexible, insulating
Class: Composites
Examples: Carbon fiber, glass fiber
Key property: Anisotropic. Strong in one direction.
Class: Semiconductors
Examples: Silicon, GaN, SiC
Key property: Controllable conductivity.
Class: Superconductors
Examples: YBCO, MgB2
Key property: Zero resistance below Tc.

## Manufacturing

Process: CNC machining
What it does: Remove material. Sub-micron accuracy.
Process: 3D printing (additive)
What it does: Add material. Complex geometries.
Process: Casting
What it does: Pour molten metal into a mold.
Process: Forging
What it does: Hammer metal while hot. Stronger grain structure.
Process: Etching
What it does: Remove material chemically. Chip fabrication.
Process: Lithography
What it does: Pattern a mask onto a wafer. Core of semiconductor manufacturing.

## Systems Engineering

Concept: Requirements
What it is: What the system must do. Traceable from user need to test case.
Concept: Architecture
What it is: How the system is decomposed into subsystems.
Concept: Verification
What it is: Did we build it right? (Testing, simulation.)
Concept: Validation
What it is: Did we build the right thing?
Concept: FMEA
What it is: Failure Mode and Effects Analysis.
Concept: Six Sigma
What it is: 3.4 defects per million opportunities.

## The Engineering Mindset

Principle: Constraints first
What it means: What are the limits? Design within them.
Principle: Iterate
What it means: Build, test, measure, fix. Repeat. Your A2C debugging log is this.
Principle: Margin
What it means: Design for 2x the expected load.
Principle: Simplicity
What it means: The best design works with the fewest parts.
Principle: Failure is data
What it means: Every failure tells you what the constraint is. Document it.

## See Also

- [[Mechanics]] (the physics)
- [[Robotics]] (the application)
- [[MathGuide]] (the math)
- [[Chemistry2026]] (the materials)
