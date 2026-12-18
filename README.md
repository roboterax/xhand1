# XHAND1

XHAND1 is a fully direct-driven, five-finger dexterous hand by RobotEra, with 12 active degrees of freedom and 270° three-dimensional tactile sensing on every fingertip. This repository collects its specifications, URDF models, SDK manuals, application guides and research resources.

[Project page](https://roboterax.github.io/xhand1/) · [SDK manual](https://docs.cloud.robotera.com/en/manuals/XHAND-1/v4.0/) · **[Downloads](DOWNLOADS.md)** (SDK · URDF · datasheet · CAD) · **[Purchase inquiry](https://www.robotera.com/en/#/purchase)**

<p align="center"><img src="media/xhand1-front-hd.webp" alt="XHAND1 dexterous hand — front view" width="320"></p>

## Highlights

- **Fully direct drive.** 12 gear-driven, force-controlled joint modules; back-drive damping ≤ 0.1 Nm, so the hand can be moved by hand for kinesthetic teaching.
- **Three-dimensional tactile sensing.** A 12 × 10 tactile array wraps 270° around each fingertip and measures normal and tangential (X/Y) forces.
- **Built for learning.** MIT-licensed URDF, tactile point coordinates aligned to the URDF, and official teleoperation pipelines for Apple Vision Pro, Meta Quest and MANUS gloves.
- **Sim-to-real ready.** Open Isaac Gym environments and actuator parameters (DexScrew), a published fingertip material model, and current-to-torque calibration curves (DexManip) — see [Simulation & sim-to-real](#simulation--sim-to-real).

## Specifications

| Item | Value |
| --- | --- |
| Active DoF | 12 (thumb 3, index 3, middle 2, ring 2, little 2) |
| Passive DoF | 0 |
| Weight | 1100 g |
| Dimensions (L × W × T) | 191 × 94 × 47 mm — adult hand size |
| Max grip force | 15 N (fingertip) · 80 N (whole hand) |
| Max payload | 5 kg (single finger) · 25 kg (palm up) |
| Open / close repetition | > 2 Hz |
| Fingertip repeatability | ±0.20 mm (under load) |
| Index lateral swing | −10° to +10° |
| Back-drive damping | ≤ 0.1 Nm |
| Tactile sensing | 5 fingertips, 270° circumferential, 12 × 10 taxels each, 3-D force |
| Control modes | Position (low / high damping), current-loop force control, force-position control |
| Power (hand) | 24 V, 5 A, 120 W max |
| Power adapter | 48 V, 3.34 A, 180 W max |
| Communication | EtherCAT · RS485 (USB) |
| No-load grasp cycles | 1,000,000 |

<p class="note">From the XHAND1 datasheet (MH2.25). Dimensions measured with the hand placed flat; repeatability measured under load. Full parameters: <a href="documents/product-manual-en.md">Product User Manual</a>.</p>

## Simulation & sim-to-real

Policies for XHAND1 have been trained purely in simulation and deployed zero-shot on the real hand. What you can use today:

| Resource | What it gives you | Get it |
| --- | --- | --- |
| **URDF** (left / right, MIT) | Kinematics, inertias, meshes | [Downloads](DOWNLOADS.md) |
| **DexScrew environments** — UC Berkeley | Isaac Gym screwdriver and nut-bolt tasks, XHAND1 asset, actuator values (PD 3 / 0.01 with ±10% randomization), trained policies | [Code (MIT)](https://github.com/x-robotics-lab/dexscrew) |
| **Fingertip material model** | Mooney-Rivlin C10 −0.03215 · C01 0.148075 · C11 0.002175 MPa; ≈ 1.83 MPa linear in the contact range | [Curve data](documents/attachments/simulation/fingertip-rubber-mooney-rivlin.csv) |
| **Current-to-torque calibration** — DexManip, ByteDance Seed | Real current vs fingertip force and simulated torque vs force, digitized from the paper (no code released) | [Curves](documents/simulation-en.md#torque-current-force-and-torque-force-curves) |
| **Dedicated tactile simulator** | Tactile simulation for XHAND1, provided by the tactile sensor vendor | **Coming soon** |

<p align="center"><img src="documents/images/simulation/dexmanip-current-vs-force.svg" alt="XHAND1 motor current versus fingertip force, digitized from DexManip" width="420"> <img src="documents/images/simulation/fingertip-rubber-mooney-rivlin.svg" alt="XHAND1 fingertip rubber Mooney-Rivlin stress-strain curve" width="420"></p>

Full details, parameter tables and CSV data: [Simulation & Sim-to-Real](documents/simulation-en.md) ([中文](documents/simulation.md)).

## Documentation

| Document | English | 中文 |
| --- | --- | --- |
| **SDK & developer manual** — Python, C++, ROS 1 / ROS 2 APIs, protocols, firmware | [Web manual](https://docs.cloud.robotera.com/en/manuals/XHAND-1/v4.0/) | [网页版](https://docs.cloud.robotera.com/manuals/XHAND-1/v4.0/) |
| **Product user manual** — hardware, dimensions, joint ranges, wiring, safety | [Product User Manual](documents/product-manual-en.md) | [产品使用手册](documents/product-manual-cn.md) |
| **FAQ** — usage, tactile data, troubleshooting, maintenance | [FAQ](documents/faq-en.md) | [常见问题](documents/faq.md) |
| **Tactile sensor guide** — module specs, taxel layout and coordinates, readout | [Tactile Sensor Guide](documents/tactile-sensor-en.md) | [触觉传感器说明](documents/tactile-sensor.md) |
| **Tactile points → URDF** — visualizing taxels on the URDF model | [Guide](documents/tactile-points-to-urdf-en.md) | [说明文档](documents/tactile-points-to-urdf.md) |
| **Unitree G1 integration** — mounting, wiring and control on G1 | [Integration Guide](documents/g1-integration-en.md) | [联合调试说明](documents/g1-integration.md) |
| **Teleoperation** — Meta Quest · Apple Vision Pro · MANUS | [Quest](documents/teleop-meta-quest-en.md) · [AVP](documents/teleop-avp-en.md) · [MANUS](documents/teleop-manus-en.md) | [Quest](documents/teleop-meta-quest.md) · [AVP](documents/teleop-avp.md) · [MANUS](documents/teleop-manus.md) |
| **Simulation & sim-to-real** — environments, actuator parameters, tactile model, current-to-torque curves | [Simulation](documents/simulation-en.md) | [仿真与 Sim-to-Real](documents/simulation.md) |
| **Research guide** — capabilities, resources and published work | [Research Guide](documents/research-guide-en.md) | [研究使用指南](documents/research-guide.md) |
| **Open datasets** — public real-robot and simulation data for XHAND1 | [Open Datasets](documents/open-datasets-en.md) | [开源数据集](documents/open-datasets.md) |
| **Flange & mounting drawings** — robot-arm adapters (Franka, UR, xArm, Realman, Unitree G1), shared by XHAND1 and XHAND1 Pro | [Drawings](documents/flange-drawings-en.md) · [ZIP](downloads/XHAND_flange_drawings.zip) | [法兰图纸](documents/flange-drawings.md) |

## Research highlights

Published work using XHAND hands. See the [research guide](documents/research-guide-en.md) for the full list.

### DexManip — Closing the Reality Gap

<p><a href="https://dexmanip-seed.github.io/dexmanip/"><img src="media/research/dexmanip.webp" alt="DexManip: tactile and torque policies trained in simulation, deployed on XHAND for in-hand rotation and force-adaptive grasping" width="640"></a></p>

**ByteDance Seed.** Dense tactile sensing, current-to-torque calibration and fast tactile simulation; policies trained purely in simulation transfer zero-shot to XHAND for force-adaptive grasping and in-hand object rotation — no real-world fine-tuning.

[Project page](https://dexmanip-seed.github.io/dexmanip/) · [Paper (arXiv 2601.02778)](https://arxiv.org/abs/2601.02778)

### DexScrew — Learning Dexterous Manipulation Skills from Imperfect Simulations

<p><a href="https://dexscrew.github.io/"><img src="media/research/dexscrew.webp" alt="DexScrew: screwdriving, nut-bolt fastening and generalisation to unseen parts with XHAND" width="640"></a></p>

**UC Berkeley.** Finger gaits learned in a simplified simulator become teleoperation skill primitives for collecting real tactile data; outperforms direct sim-to-real on nut-bolt fastening and screwdriving, and generalises to unseen parts.

[Project page](https://dexscrew.github.io/) · [Paper (arXiv 2512.02011)](https://arxiv.org/abs/2512.02011) · [Code](https://github.com/x-robotics-lab/dexscrew)

### DexUMI — Using Human Hand as the Universal Manipulation Interface

<p><a href="https://dex-umi.github.io/"><img src="media/research/dexumi.webp" alt="DexUMI: exoskeleton demonstrations transferred to XHand and Inspire hand" width="640"></a></p>

**Stanford University · CoRL 2025.** A wearable exoskeleton turns the human hand into a universal demonstration interface; XHand is the fully actuated platform (86% average success across two hands). NVIDIA GEAR has built on this work — see [GR00T 2: DexUMI → XHAND1 Pro-U](https://research.nvidia.com/labs/gear/gr00t-2/#dexumi) and the [XHAND1 Pro-U repository](https://github.com/roboterax/xhand1-pro-u).

[Project page](https://dex-umi.github.io/) · [Paper (arXiv 2505.21864)](https://arxiv.org/abs/2505.21864) · [Code](https://github.com/real-stanford/DexUMI)

### KineDex — Tactile-Informed Visuomotor Policies via Kinesthetic Teaching

<p><a href="https://dinomini00.github.io/KineDex/"><img src="media/research/kinedex.webp" alt="KineDex: tactile-enriched demonstrations via kinesthetic teaching and nine dexterous tasks on XHAND" width="640"></a></p>

**Tsinghua University and partners · CoRL 2025.** Hand-over-hand kinesthetic teaching collects tactile-enriched demonstrations; adding force control at deployment raises the average success over nine contact-rich tasks to 74.4%.

[Project page](https://dinomini00.github.io/KineDex/) · [Paper (arXiv 2505.01974)](https://arxiv.org/abs/2505.01974) · [Code](https://github.com/DinoMini00/KineDex_code)

<p class="note">Figures are taken from each project's page or paper and remain the property of their authors.</p>

## Open datasets

Public datasets collected with XHAND1. The [full list](documents/open-datasets-en.md) ([中文](documents/open-datasets.md)) adds more real-robot sets, simulation data and usage notes.

| Dataset | Setup | Size | Touch | License |
| --- | --- | --- | --- | --- |
| **[Dexora](https://huggingface.co/datasets/Dexora/Dexora_Real-World_Dataset)** | Dual AIRBOT arms + two XHAND1 | 12.2K episodes · 40.5 h | — | MIT |
| **[VITRA-TeleData](https://huggingface.co/datasets/microsoft/VITRA-TeleData)** — Microsoft | Realman arm + XHand | 2,611 episodes | — | MIT |
| **[M7 pick-and-place](https://huggingface.co/datasets/roboterax/M7_pickplace_example)** — RobotEra | M7 dual-arm robot + two XHAND1 | 1,466 episodes | — | CC BY-NC-SA 4.0 |
| **[DexUMI](https://huggingface.co/datasets/real-stanford/DexUMI)** — Stanford | Exoskeleton demonstrations for XHAND1 | 904 demonstrations | FSR | MIT |
| **[FEEL_Xhand](https://huggingface.co/datasets/HSP-IIT/FEEL_Xhand)** — IIT | Franka Panda + XHand | 702 episodes · 9 tasks | 3-D, 120 taxels per finger | Apache-2.0 |
| **[TacDexterUCL](https://huggingface.co/datasets/RDLwicked/TacDexterUCL_OXT)** — UCL | Handheld XHAND1 | 266 trajectories · 6 tasks | Normal force, 120 taxels per finger | CC BY 4.0 |

## Gallery

<p align="center">
<img src="media/xhand1-holding-cube.webp" alt="XHAND1 on a robot arm holding a Rubik's cube" width="300">
<img src="media/xhand1-pointing.webp" alt="XHAND1 pointing gesture" width="340">
</p>

## Downloads

SDK packages (C++, Python, ROS 1 / ROS 2) with version notes, URDF models, datasheets and CAD drawings are on the **[Downloads page](DOWNLOADS.md)**.

## License

The URDF models, STL meshes and accompanying ROS package files are distributed under the MIT License — see the `LICENSE` file inside the URDF package. The SDK library is provided under the user agreement shipped with each package; example code and ROS wrapper code marked Apache-2.0 are open source. See [SDK licenses](DOWNLOADS.md#documentation-and-license). Documentation, product images and datasheets © Beijing Xingdongjiyuan Co. Ltd. (RobotEra); all rights reserved.

## Contact

**Sales:** [inquiry form](https://www.robotera.com/en/#/purchase) · **General inquiries:** [MKT@robotera.com](mailto:MKT@robotera.com) · **Technical support:** [support@robotera.com](mailto:support@robotera.com) · **Research collaboration:** [research@robotera.com](mailto:research@robotera.com)

[RobotEra on GitHub](https://github.com/roboterax) · [RobotEra website](https://www.robotera.com/) · Also see [XHAND1 Pro](https://github.com/roboterax/xhand1pro)
