# Simulation & Sim-to-Real for XHAND1

This page gathers what you need to train XHAND1 policies in simulation and move them to the real hand: open simulation environments, actuator parameters used in published sim-to-real work, the fingertip tactile material model, and the current-to-torque calibration curves. Information checked on 2026-12-17.

| What | Where | Downloadable? |
| --- | --- | --- |
| URDF (left and right hand, MIT) | [Downloads](../DOWNLOADS.md) | Yes |
| Fingertip rubber material model (Mooney-Rivlin) | [Tactile sensor guide](tactile-sensor-en.md#sensor-elastic-model) and [below](#tactile-fingertip-material-model) | Yes — parameters and curve data |
| Isaac Gym environments, actuator parameters, trained policies | [DexScrew code](https://github.com/x-robotics-lab/dexscrew) (UC Berkeley, MIT) | Yes |
| Tactile simulation, current-to-torque calibration, actuator model | [DexManip paper](https://arxiv.org/abs/2601.02778) (ByteDance Seed) | Paper only — no code or data released; curves below are digitized from its figures |
| **Dedicated XHAND1 tactile simulator** | Provided by the tactile sensor vendor | **Coming soon** |

## DexScrew: open Isaac Gym environments

[DexScrew](https://dexscrew.github.io/) trains XHAND1 screwdriving and nut-bolt fastening in simulation, then uses the policy as a skill primitive for teleoperated data collection. The [code repository](https://github.com/x-robotics-lab/dexscrew) (MIT) contains:

- **Environments:** `XHandHoraScrewDriver` and `XHandHoraNutBolt` (Isaac Gym Preview 4, PPO teacher + proprioceptive-adaptation student), configs under `configs/task/`.
- **Hand asset:** XHAND1 **left-hand** URDF and meshes (`assets/xhand_left/`). For a right hand, use the RobotEra URDF from [Downloads](../DOWNLOADS.md).
- **Objects:** screwdriver and three nut shapes with point clouds.
- **Real-robot deployment:** trained checkpoints and `xhand_deploy.py` (`xhand-deploy/`), built on an older Python SDK (`xhand_controller` 1.1.7); current SDK packages are on the [Downloads](../DOWNLOADS.md) page.

The repository does **not** contain a separate system-identification dataset. The authors deliberately train in a simplified ("imperfect") simulator and rely on randomization plus real-world teleoperated data. The actuator values they use are below — a working starting point, not RobotEra-identified parameters.

| Parameter | Value in DexScrew | Source file |
| --- | --- | --- |
| Simulation step / policy rate | 200 Hz (dt 0.005 s) / 20 Hz | `configs/task/*.yaml` |
| Joint control | Torque mode, τ = Kp·(q_target − q) − Kd·q̇ | `dexscrew/tasks/xhand_hora.py` |
| Kp / Kd | 3 / 0.01, randomized per joint to 2.7–3.3 / 0.009–0.011 | `configs/task/*.yaml` |
| Joint friction / armature | 0.01 / 0.001 | `xhand_hora.py` |
| Effort limit | 0.4 or 1.1 N·m depending on joint | `xhand_hora.py` |
| Link angular damping | 0.01 | `xhand_hora.py` |
| Object friction / mass randomization | 0.5–8.0 / 40–60 g | `configs/task/*.yaml` |
| Observation / action noise | 0.01 (episode) + 0.005 (step) | `configs/task/*.yaml` |

## DexManip: tactile and torque sim-to-real recipe

[DexManip](https://dexmanip-seed.github.io/dexmanip/) trains force-adaptive grasping and in-hand rotation purely in simulation and deploys zero-shot on XHAND1. The paper describes three pieces; **no code, model parameters or data have been released**, so the numbers below are what can be read from the paper.

1. **Tactile simulation.** 120 virtual taxels per fingertip; a taxel is in contact when it is inside the object surface, and its force is computed from penetration depth. The paper uses the fingertip rubber's Mooney-Rivlin model and, for speed, a linear spring approximation in the operating range.
2. **Current-to-torque calibration.** XHAND1 has no joint torque sensors. Per joint, real motor current and simulated joint torque are each related to fingertip force (Fig. 2), then both are normalized to [0, 1] (I / I_max and τ / τ_max). The policy receives the normalized current in its "joint torque" observation.
3. **Actuator model randomization.** PD torque with randomized gains, a backlash dead zone (zero torque when |q_ref − q| < ε), torque–speed saturation τ₀·(1 − |q̇| / q̇_max), and a randomized efficiency factor η. The randomization ranges are not given in the paper.

### Tactile: fingertip material model

The fingertip rubber follows a three-parameter Mooney-Rivlin model: **C10 = −0.03215 MPa, C01 = 0.148075 MPa, C11 = 0.002175 MPa**, density 1100 kg/m³ (RobotEra data, same values as DexManip Fig. 3(b)). The curve below is computed from these parameters and matches the published figure. In the usual contact range (compression up to about 40%) DexManip approximates it as linear, about **1.83 MPa** per unit strain.

![Fingertip rubber Mooney-Rivlin stress-strain curve with linear approximation](images/simulation/fingertip-rubber-mooney-rivlin.svg)

Data: [fingertip-rubber-mooney-rivlin.csv](attachments/simulation/fingertip-rubber-mooney-rivlin.csv) (strain −0.70 to 0.50).

### Torque: current-force and torque-force curves

Digitized from DexManip Fig. 2. **The paper does not give axis units**, so values are as plotted (reading accuracy about ±1% of the axis range). Use them for shape and ratios, and calibrate your own hand for absolute values.

| Curve | Fitted curve read from the figure | Notes |
| --- | --- | --- |
| Real robot: motor current vs fingertip force | current ≈ −0.001661·F² + 2.162·F + 10.34 (F 3–239) | Current saturates around 400 above about 160 force units |
| Simulation: joint torque vs contact force | torque ≈ 0.3765·F + 14.54 (F 3–147) | Spread grows with force |

![Real robot motor current versus fingertip force, digitized from DexManip Fig. 2](images/simulation/dexmanip-current-vs-force.svg)

![Simulated joint torque versus contact force, digitized from DexManip Fig. 2](images/simulation/dexmanip-torque-vs-force.svg)

Data: [current vs force — points](attachments/simulation/dexmanip-current-vs-force-points.csv) · [fitted](attachments/simulation/dexmanip-current-vs-force-fitted.csv) · [torque vs force — points](attachments/simulation/dexmanip-torque-vs-force-points.csv) · [fitted](attachments/simulation/dexmanip-torque-vs-force-fitted.csv)

## Getting started

1. Load the URDF from [Downloads](../DOWNLOADS.md) and check joint zeros and limits against the [product manual](product-manual-en.md).
2. Start from the DexScrew environments and actuator values above; randomize PD gains, friction and object properties.
3. For tactile policies, place virtual taxels using the [taxel coordinates](tactile-points-to-urdf-en.md) and use the material model above.
4. For torque observations, calibrate current against fingertip force on your own hand and normalize as DexManip does.

<p class="note">Figures on this page are redrawn from published data. DexScrew and DexManip are third-party work; their code, data and figures remain the property of their authors. Please cite the original papers.</p>
