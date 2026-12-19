# Robotics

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

Concept: DOF (Degrees of Freedom)
What it is: Independent ways a robot can move. A 6-axis arm has 6 DOF.
Concept: Forward kinematics
What it is: Given joint angles, compute end-effector position.
Concept: Inverse kinematics
What it is: Given desired end-effector position, compute joint angles.
Concept: Jacobian
What it is: Maps joint velocities to end-effector velocity.
Concept: Singularities
What it is: Configurations where the Jacobian loses rank. The arm "locks up."

### Dynamics (Forces and Motion)

Concept: Rigid body dynamics
What it is: F = ma, tau = I*alpha. Extended to multi-body systems.
Concept: Center of mass
What it is: The point that moves as if all mass were concentrated there.
Concept: Zero Moment Point (ZMP)
What it is: For legged robots: the point where the robot will not tip over.
Concept: Inverse dynamics
What it is: Given a desired trajectory, compute the required torques.

### Control Theory (Making It Move)

Controller: PID
What it does: Proportional + Integral + Derivative. 90% of industrial robots.
When to use: Simple, well-understood systems.
Controller: LQR
What it does: Linear Quadratic Regulator. Optimal for linear systems.
When to use: CartPole, inverted pendulum, drones.
Controller: MPC
What it does: Model Predictive Control. Solves a short-horizon optimization every step.
When to use: Complex constraints, nonlinear systems.
Controller: RL (your vault)
What it does: Learn a policy from reward. No model needed.
When to use: High-DOF, hard-to-model systems.
Controller: Impedance control
What it does: Control the force/position relationship.
When to use: Robot-human interaction, assembly.

Your A2C/PPO on CartPole IS a controller. The policy is the control law.

### Perception (Seeing and Understanding)

Technology: Camera (RGB)
What it does: 2D image. Depth from stereo or learned.
Technology: LiDAR
What it does: 3D point cloud via laser ranging. Centimeter accuracy.
Technology: IMU
What it does: Acceleration + angular velocity. Drifts over time.
Technology: SLAM
What it does: Simultaneous Localization And Mapping.
Technology: Object detection
What it does: CNN or transformer. "Where is the cup?"
Technology: Semantic segmentation
What it does: Per-pixel classification.
Technology: NeRF / 3D Gaussian Splatting
What it does: Reconstruct 3D scenes from 2D images.

### Locomotion (Moving the Body)

Type: Wheeled
Examples: Cars, forklifts, Roomba
Key challenge: Slip, terrain, traction
Type: Legged (quadruped)
Examples: Spot, ANYmal
Key challenge: Dynamic balance, ZMP
Type: Legged (biped)
Examples: Atlas, Tesla Optimus
Key challenge: Unstable by default. Energy expensive.
Type: Aerial
Examples: Drones, quadrotors
Key challenge: 6-DOF, underactuated, wind
Type: Swimming
Examples: Underwater robots
Key challenge: Drag, buoyancy

### The RL Revolution in Robotics (2020s)

Milestone: 2018
What happened: DeepMind: RL for dexterous manipulation
Milestone: 2020
What happened: ETH Zurich: ANYmal runs RL on real hardware (sim-to-real)
Milestone: 2022
What happened: 1X Technologies: NEON humanoid, RL locomotion
Milestone: 2023
What happened: Boston Dynamics: Spot + RL for rough terrain
Milestone: 2024
What happened: Tesla Optimus: End-to-end RL for bipedal walking
Milestone: 2025
What happened: Unitree H1: Open-source humanoid, RL locomotion
Milestone: 2026
What happened: Multiple labs: RL for manipulation, navigation, multi-robot

The pattern: Train in simulation, transfer to real hardware (domain randomization).

## Sim-to-Real: The Core Problem

Challenge: Dynamics gap
Why it matters: Sim physics is approximate.
Fix: Domain randomization.
Challenge: Sensing gap
Why it matters: Sim cameras are perfect. Real cameras have noise.
Fix: Data augmentation.
Challenge: Actuation gap
Why it matters: Sim motors are instant. Real motors have delay.
Fix: Actuator modeling, MPC.
Challenge: Compute gap
Why it matters: Sim runs at 1000 Hz. Real controller at 100-500 Hz.
Fix: Distillation, compression.

## Hardware Stack

Layer: Sensors
Examples: Cameras (RealSense), LiDAR (Velodyne, Ouster), IMU, force/torque
Layer: Compute
Examples: NVIDIA Jetson (edge), x86 (server)
Layer: Actuators
Examples: DC motors, BLDC, hydraulic, pneumatic
Layer: Frame
Examples: Aluminum, carbon fiber, titanium. Topology-optimized.
Layer: Power
Examples: Li-ion, solid-state (Chemistry2026.md)

## Key Labs

Lab / Person: Boston Dynamics
Known for: Atlas, Spot, Handle.
Lab / Person: ETH Zurich (RPL)
Known for: ANYmal, Mini Cheetah. RL on real hardware.
Lab / Person: DeepMind / Google
Known for: End-to-end RL, manipulation, AlphaFold.
Lab / Person: 1X Technologies
Known for: Humanoid robots for homes.
Lab / Person: Unitree
Known for: Open-source quadrupeds and humanoids.
Lab / Person: Tesla
Known for: Optimus. End-to-end neural network driving.

## See Also

- [[Mechanics]] (the physics behind every robot)
- [[Physics2026]] (quantum sensors, new materials)
- [[PyTorch]] (the framework for RL control policies)
- [[Chemistry2026]] (battery tech for mobile robots)
