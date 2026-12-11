# XHAND Research Guide

This page is for researchers considering an XHAND hand: whether XHAND can support the experiments you plan, what resources ship with it, and what others have already achieved with it. Every claim is sourced so you can cite or verify it directly.

It covers XHAND1, XHAND1 Pro and the data-collection-oriented Pro-U. Product specifications are defined by each model's datasheet and manual; this page only covers what matters for research workflows.

## 1. Research Scenarios and Capabilities

| Your research | Hardware capability needed | What XHAND provides | Published precedents |
|-|-|-|-|
| Reinforcement learning + contact-rich sim2real | Direct drive, clean torque response, randomizable actuator model | Fully direct-driven joints; torque can be calibrated from motor current without extra torque sensors; MIT-licensed URDF included | DexManip (ByteDance Seed): trained purely in simulation, deployed zero-shot for grasp-force tracking and in-hand rotation |
| Tactile representation and tactile policies | High spatial resolution, readable raw channels, known taxel coordinates | XHAND1 has more than 100 taxels per finger; Pro has full-palm tactile sensing. The SDK outputs every channel, with a 3-D force conversion method and taxel coordinate files | DexManip; Which Taxels (CoRL 2026 Workshop, taxel-placement study) |
| Teleoperation and human demonstration collection | Low-latency mapping, invertible motion | Official teleoperation guides for Apple Vision Pro, Meta Quest and MANUS Pro; Pro-U is the reference hand for the NVIDIA GEAR DexUMI data-collection solution | DexUMI (Stanford, CoRL 2025; XHand is one of its real-robot platforms); DexRoam collects whole-body demonstrations with Quest 3S + MANUS Pro |
| Kinesthetic teaching, force and impedance control | Backdrivable, can be moved by hand, MIT impedance mode | Direct-drive structure is backdrivable; documentation of the MIT impedance control mode supports hand-over-hand teaching | KineDex (Tsinghua, Yang Gao's group, CoRL 2025): 74.4% average over nine contact-rich tasks, 57.7% higher than without force control |
| Cross-embodiment retargeting and motion-consistency benchmarks | Human-hand size, joint ranges, standard URDF | Human-like hand shape; URDF and taxel coordinate frames provided separately for retargeting | AnyDexRT (SJTU; seven hands compared, XHand global consistency 89.7%); the DexMachina simulation benchmark includes the XHand model |
| Integration with robot arms and humanoids | Standard flanges, communication and power for common arms | Arm adapter flange drawings provided; documented integration guide for Unitree G1 | T(R,O) Grasp++ (NUS, Lin Shao's group, xArm7); HiFun (HKUST-GZ + ETH, Franka FR3); DexRoam (Astribot mobile dual-arm + two XHAND1) |

## 2. Research Resources Shipped with the Hand or Documentation

| Resource | Contents | Use |
|-|-|-|
| URDF models | One each for XHAND1 and XHAND1 Pro, MIT license | Load directly into Isaac, MuJoCo and other simulators for RL training and visualization |
| Taxel data | Transform between the sensor body frame and the URDF frame, plus taxel coordinate files (points.t30.json / points.t16.json, 120 taxels each for T30 and T16) | Align virtual contacts in simulation with real taxels for tactile-driven policies and sim2real |
| Tactile simulation parameters | Spatial resolution of distributed force, sensor elastic model, tactile simulation support | Reproduce tactile signals in simulation and reduce real-world trial and error |
| SDK and API documentation | Python, C++, ROS 1 and ROS 2 usage and API guides, including tactile channel format, sensor zeroing and firmware upgrade | Connect your own policy code and data pipeline |
| Control-mode guide | Meaning and tuning of MIT impedance-mode parameters | Compliant control, force control and teaching-based data collection |
| Manuals and quick start | Chinese and English product manuals (Chinese currently V4.0, including the CAN FD data-link and application-layer protocols) and a quick-start guide | Get the basics running before your research tasks to save debugging time |

Resources: [XHAND1 Product User Manual](product-manual-en.md), [XHAND1 Tactile Sensor Guide](tactile-sensor-en.md), [XHAND 1 Pro Tactile Sensor Guide](../../xhand1pro/documents/tactile-sensor-en.md), [Applying Tactile Points to the URDF](tactile-points-to-urdf-en.md), [SDK manual (Python / C++ / ROS)](https://docs.cloud.robotera.com/en/manuals/XHAND-1/v4.0/).

## 3. Published Research

Every entry below links to the original paper and can be used as a baseline or citation.

| Paper | Team | How XHAND was used | Results | Link |
|-|-|-|-|-|
| T(R,O) Grasp++ | NUS (Lin Shao's group), RoboScience, Zhejiang University | xArm7 + XHAND and XHand Pro for cross-embodiment grasping in clutter | 85% real-world grasp success (XHAND); 90.6% with single-view input (Pro); the two experiments use different settings | [arXiv 2610.25410](https://arxiv.org/abs/2610.25410) |
| DexRoam | HKUST, BAAI, PKU, Beihang, CASIA | Astribot mobile dual-arm + two 12-DoF XHAND1; VLA trained on egocentric whole-body human demonstrations | Whole-body tasks such as pouring water, throwing away trash, carrying fruit, pushing a chair and closing a laptop | [arXiv 2609.35761](https://arxiv.org/abs/2609.35761) |
| HiFun | HKUST (Guangzhou), Jie Song's group; HKUST; ETH Zurich | Franka FR3 + XHand for two cross-embodiment online-RL tasks | Pipette operation 90%; extracting a thin-handled tool from foam 100% (both on XHand) | [arXiv 2610.19518](https://arxiv.org/abs/2610.19518) |
| DexUMI | Stanford, Mengda Xu / Shuran Song | Wearable exoskeleton as a universal interface, validated on an underactuated and a fully actuated hand | 86% average task success across the two hands; XHand is the fully actuated platform | [arXiv 2505.21864](https://arxiv.org/abs/2505.21864) |
| KineDex | Tsinghua (Yang Gao's group), Tongji, SJTU, HKU, Shanghai Qi Zhi Institute | Hand-over-hand kinesthetic teaching to collect tactile data, with force control at deployment | 74.4% average over nine contact-rich tasks, 57.7% higher than without force control | [arXiv 2505.01974](https://arxiv.org/abs/2505.01974) |
| DexManip (Closing the Reality Gap) | ByteDance Seed | Dense tactile sensing + current-to-torque calibration + fast tactile simulation; trained purely in simulation and deployed zero-shot | Controllable grasp-force tracking and in-hand reorientation without real-world fine-tuning | [arXiv 2601.02778](https://arxiv.org/abs/2601.02778) |
| DexScrew | UC Berkeley, Jitendra Malik / Haozhi Qi | Finger gaits learned in simplified simulation, used as teleoperation skill primitives to collect real tactile data | Significantly higher task progress than direct sim2real on nut and screwdriver tasks, with generalization to unseen parts | [arXiv 2512.02011](https://arxiv.org/abs/2512.02011) |
| AnyDexRT | SJTU (Cewu Lu's team), Noematrix | Cross-embodiment motion retargeting compared across seven dexterous hands (simulation) | XHand global motion consistency 89.7%, local 94.8% | [arXiv 2607.08341](https://arxiv.org/abs/2607.08341) |

## 4. Choosing a Model

| Model | DoF and tactile | Best for | Notes |
|-|-|-|-|
| XHAND1 | 12 active DoF; more than 100 taxels per finger (tactile optional) | Single-arm fine manipulation, getting started with sim2real, budget-sensitive multi-hand deployments | 80 N max grip force, 25 kg max payload; C++/Python SDK and ROS packages on Ubuntu; the most widely used generation in published research |
| XHAND1 Pro | 21 DoF; full-palm tactile sensing | Policy research needing full-palm touch and more DoF; bimanual manipulation | Fully direct-driven with whole-hand touch; suited to tactile representation, in-hand manipulation and complex finger coordination |
| XHAND1 Pro-U | High-DoF five-finger configuration | Data collection, especially with NVIDIA GEAR DexUMI | Used with the GEAR DexUMI exoskeleton solution; the GR00T 2 breakfast task data was collected this way |

## 5. Suggested Getting-Started Order

1. Read the quick-start guide for your model; get power, communication and the host application running, and confirm joint and tactile readings are normal.
2. Build a minimal loop with the SDK: get reading joints, sending targets and reading touch working separately, then combine them.
3. Import the URDF and taxel coordinates into your simulator; verify the zero pose and hand shape before training policies.
4. To collect data, start with teleoperation: AVP is the simplest; Meta and MANUS Pro suit scenarios that need accurate hand poses.
5. For tactile research, first zero the sensors and apply the 3-D force conversion described in the tactile guide, then align with simulated signals. This saves a lot of time otherwise spent on mismatches.
