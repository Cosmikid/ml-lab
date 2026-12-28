# Engineering

> TL;DR: Engineering study notes. 2026 curriculum.

Applied math and science to build things that work.
The bridge between "this is true" (physics) and "this works" (a bridge, a chip, a rocket).

## The Major Disciplines

| Field | What it builds | Key math |
|-------|---------------|----------|
| Mechanical | Machines, structures, thermal systems | Mechanics, thermodynamics, FEM |
| Electrical | Circuits, power systems, signals | Circuit theory, EM, control |
| Computer | Software, hardware, systems | CS theory, architecture |
| Civil | Buildings, roads, bridges, dams | Structural, fluid, geotech |
| Chemical | Processes, materials, pharmaceuticals | Reaction kinetics, thermodynamics |
| Aerospace | Aircraft, rockets, satellites | Aerodynamics, propulsion, guidance |
| Biomedical | Medical devices, prosthetics, imaging | Biomechanics, signal processing |
| Materials | New alloys, composites, semiconductors | Crystallography, DFT, phase diagrams |

## Control Systems

The single most important engineering discipline for robotics, manufacturing, and automation.

| Concept | What it is |
|---------|-----------|
| Transfer function | G(s) = Output(s) / Input(s). Frequency domain. |
| Feedback | Measure output, compare to target, adjust input. The core loop. |
| Stability | Does the system settle or diverge? Routh-Hurwitz, Nyquist, Bode. |
| PID | Proportional + Integral + Derivative. The 90% solution. |
| State-space | x_dot = Ax + Bu, y = Cx + Du. Modern formulation. MIMO. |
| LQR / LQG | Optimal linear control. LQG = Kalman filter + LQR. |
| MPC | Solve a finite-horizon optimization at every step. Handles constraints. |
| RL control | The controller learns from reward. Your vault. |

### Bode and Nyquist (Frequency Domain)

| Tool | What it shows |
|------|---------------|
| Bode plot | Gain (dB) and phase (degrees) vs frequency. |
| Nyquist plot | Encircles of -1 point. Stability criterion. |
| Gain margin | How much gain can increase before instability. |
| Phase margin | How much phase lag before instability. |

## Signal Processing

| Concept | What it is |
|---------|-----------|
| Sampling theorem | Sample at > 2x the highest frequency (Nyquist). |
| FFT | Fast Fourier Transform. Time to frequency domain. O(n log n). |
| Filter | Pass certain frequencies, block others. |
| Kalman filter | Optimal state estimator for noisy measurements. GPS, IMU fusion. |
| Wavelet transform | Multi-resolution analysis. Better than FFT for non-stationary signals. |
| Compressed sensing | Reconstruct a signal from fewer samples than Nyquist requires. |

## Structural Engineering

| Concept | What it is |
|---------|-----------|
| Stress | Force per unit area. Sigma = F/A. |
| Strain | Deformation per unit length. |
| Youngs modulus | E = stress / strain. Steel: 200 GPa. Aluminum: 70 GPa. |
| Yield strength | The stress at which a material permanently deforms. |
| Fatigue | Failure under cyclic loading. Cracks grow with each cycle. |
| FEM | Discretize a structure into elements. Solve for stress/strain. |
| Topology optimization | Remove material where stress is low. Lightest for load. |

## Materials Science

| Class | Examples | Key property |
|-------|----------|-------------|
| Metals | Steel, aluminum, titanium | Strong, conductive, malleable |
| Ceramics | Silicon carbide, zirconia | Hard, brittle, heat-resistant |
| Polymers | Nylon, PEEK, epoxy | Light, flexible, insulating |
| Composites | Carbon fiber, glass fiber | Anisotropic. Strong in one direction. |
| Semiconductors | Silicon, GaN, SiC | Controllable conductivity. |
| Superconductors | YBCO, MgB2 | Zero resistance below Tc. |

## Manufacturing

| Process | What it does |
|---------|-------------|
| CNC machining | Remove material. Sub-micron accuracy. |
| 3D printing (additive) | Add material. Complex geometries. |
| Casting | Pour molten metal into a mold. |
| Forging | Hammer metal while hot. Stronger grain structure. |
| Etching | Remove material chemically. Chip fabrication. |
| Lithography | Pattern a mask onto a wafer. Core of semiconductor manufacturing. |

## Systems Engineering

| Concept | What it is |
|---------|-----------|
| Requirements | What the system must do. Traceable from user need to test case. |
| Architecture | How the system is decomposed into subsystems. |
| Verification | Did we build it right? (Testing, simulation.) |
| Validation | Did we build the right thing? |
| FMEA | Failure Mode and Effects Analysis. |
| Six Sigma | 3.4 defects per million opportunities. |

## The Engineering Mindset

| Principle | What it means |
|-----------|---------------|
| Constraints first | What are the limits? Design within them. |
| Iterate | Build, test, measure, fix. Repeat. Your A2C debugging log is this. |
| Margin | Design for 2x the expected load. |
| Simplicity | The best design works with the fewest parts. |
| Failure is data | Every failure tells you what the constraint is. Document it. |

## See Also

- [[Mechanics]] (the physics)
- [[Robotics]] (the application)
- [[MathGuide]] (the math)
- [[Chemistry2026]] (the materials)
