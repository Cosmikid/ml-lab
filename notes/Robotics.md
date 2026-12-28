# Robotics

> TL;DR: Robotics study notes. Control systems, kinematics, actuation.

The study of building machines that perceive, decide, and act in the physical world.
The intersection of mechanics, control theory, computer vision, and AI.

## The Core Loop

Sense (cameras, LiDAR, IMU, force sensors)
  -> Perceive (localize, segment, track)
    -> Plan (path, trajectory, action)
      -> Act (motors, grippers, wheels)
        -> Sense (repeat)

This is the same loop as your RL agent: state -> policy -> action -> reward -> state.

## Key Subfields

### Kinematics (Geometry of Motion)

| Concept | What it is |
|---------|-----------|
| DOF (Degrees of Freedom) | Independent ways a robot can move. A 6-axis arm has 6 DOF. |
| Forward kinematics | Given joint angles, compute end-effector position. |
| Inverse kinematics | Given desired end-effector position, compute joint angles. |
| Jacobian | Maps joint velocities to end-effector velocity. |
| Singularities | Configurations where the Jacobian loses rank. The arm "locks up." |

### Dynamics (Forces and Motion)

| Concept | What it is |
|---------|-----------|
| Rigid body dynamics | F = ma, tau = I*alpha. Extended to multi-body systems. |
| Center of mass | The point that moves as if all mass were concentrated there. |
| Zero Moment Point (ZMP) | For legged robots: the point where the robot will not tip over. |
| Inverse dynamics | Given a desired trajectory, compute the required torques. |

### Control Theory (Making It Move)

| Controller | What it does | When to use |
|-----------|-------------|-------------|
| PID | Proportional + Integral + Derivative. 90% of industrial robots. | Simple, well-understood systems. |
| LQR | Linear Quadratic Regulator. Optimal for linear systems. | CartPole, inverted pendulum, drones. |
| MPC | Model Predictive Control. Solves a short-horizon optimization every step. | Complex constraints, nonlinear systems. |
| RL (your vault) | Learn a policy from reward. No model needed. | High-DOF, hard-to-model systems. |
| Impedance control | Control the force/position relationship. | Robot-human interaction, assembly. |

Your A2C/PPO on CartPole IS a controller. The policy is the control law.

### Perception (Seeing and Understanding)

| Technology | What it does |
|-----------|-------------|
| Camera (RGB) | 2D image. Depth from stereo or learned. |
| LiDAR | 3D point cloud via laser ranging. Centimeter accuracy. |
| IMU | Acceleration + angular velocity. Drifts over time. |
| SLAM | Simultaneous Localization And Mapping. |
| Object detection | CNN or transformer. "Where is the cup?" |
| Semantic segmentation | Per-pixel classification. |
| NeRF / 3D Gaussian Splatting | Reconstruct 3D scenes from 2D images. |

### Locomotion (Moving the Body)

| Type | Examples | Key challenge |
|------|----------|---------------|
| Wheeled | Cars, forklifts, Roomba | Slip, terrain, traction |
| Legged (quadruped) | Spot, ANYmal | Dynamic balance, ZMP |
| Legged (biped) | Atlas, Tesla Optimus | Unstable by default. Energy expensive. |
| Aerial | Drones, quadrotors | 6-DOF, underactuated, wind |
| Swimming | Underwater robots | Drag, buoyancy |

### The RL Revolution in Robotics (2020s)

| Milestone | What happened |
|-----------|---------------|
| 2018 | DeepMind: RL for dexterous manipulation |
| 2020 | ETH Zurich: ANYmal runs RL on real hardware (sim-to-real) |
| 2022 | 1X Technologies: NEON humanoid, RL locomotion |
| 2023 | Boston Dynamics: Spot + RL for rough terrain |
| 2024 | Tesla Optimus: End-to-end RL for bipedal walking |
| 2025 | Unitree H1: Open-source humanoid, RL locomotion |
| 2026 | Multiple labs: RL for manipulation, navigation, multi-robot |

The pattern: Train in simulation, transfer to real hardware (domain randomization).

## Sim-to-Real: The Core Problem

| Challenge | Why it matters | Fix |
|-----------|---------------|-----|
| Dynamics gap | Sim physics is approximate. | Domain randomization. |
| Sensing gap | Sim cameras are perfect. Real cameras have noise. | Data augmentation. |
| Actuation gap | Sim motors are instant. Real motors have delay. | Actuator modeling, MPC. |
| Compute gap | Sim runs at 1000 Hz. Real controller at 100-500 Hz. | Distillation, compression. |

## Hardware Stack

| Layer | Examples |
|-------|----------|
| Sensors | Cameras (RealSense), LiDAR (Velodyne, Ouster), IMU, force/torque |
| Compute | NVIDIA Jetson (edge), x86 (server) |
| Actuators | DC motors, BLDC, hydraulic, pneumatic |
| Frame | Aluminum, carbon fiber, titanium. Topology-optimized. |
| Power | Li-ion, solid-state (Chemistry2026.md) |

## Key Labs

| Lab / Person | Known for |
|-------------|-----------|
| Boston Dynamics | Atlas, Spot, Handle. |
| ETH Zurich (RPL) | ANYmal, Mini Cheetah. RL on real hardware. |
| DeepMind / Google | End-to-end RL, manipulation, AlphaFold. |
| 1X Technologies | Humanoid robots for homes. |
| Unitree | Open-source quadrupeds and humanoids. |
| Tesla | Optimus. End-to-end neural network driving. |

## See Also

- [[Mechanics]] (the physics behind every robot)
- [[Physics2026]] (quantum sensors, new materials)
- [[PyTorch]] (the framework for RL control policies)
- [[Chemistry2026]] (battery tech for mobile robots)
