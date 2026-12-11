# Open Datasets for XHAND1

Publicly downloadable datasets collected with, or generated for, XHAND1 — for imitation learning, VLA fine-tuning, tactile policies and simulation. Each dataset is published and maintained by its own authors; this page only links to them. Last checked: 2026-12-10.

## Where to start

- **Bimanual VLA training:** Dexora — 12.2K real-robot episodes under the permissive MIT license.
- **Tactile policies:** FEEL_Xhand (3-D force) and TacDexterUCL_OXT (normal force) both include raw data from 120 taxels per fingertip.
- **Single arm + hand:** VITRA-TeleData (Realman), LeFranX and FEEL_Xhand (Franka).
- **Human demonstrations without a robot arm:** DexUMI.

## Real-robot and human-demonstration data

| Dataset | Hardware and collection | Size and content | Touch | License |
| --- | --- | --- | --- | --- |
| **[Dexora Real-World Dataset](https://huggingface.co/datasets/Dexora/Dexora_Real-World_Dataset)**<br>Dexora team · ICRA 2026<br>[Paper](https://arxiv.org/abs/2605.18722) · [Code](https://github.com/dexoravla/Dexora) | Two AIRBOT 6-DoF arms + two XHAND1 (36 DoF); exoskeleton + Vision Pro teleoperation | 12.2K episodes · 40.5 h · 347 objects; pick-and-place, assembly, articulated objects, dexterous manipulation; four camera views | — | MIT |
| **[RoboCOIN — AIRBOT MMK2 subset](https://huggingface.co/RoboCOIN)**<br>RoboCOIN<br>[Paper](https://arxiv.org/abs/2511.17441) · [Code](https://github.com/FlagOpen/RoboCOIN) | AIRBOT MMK2 dual-arm robot + two 12-DoF hands [1] | About 16K episodes · 35.6 h across 212 task sets | — | Apache-2.0 |
| **[VITRA-TeleData](https://huggingface.co/datasets/microsoft/VITRA-TeleData)**<br>Microsoft<br>[Paper](https://arxiv.org/abs/2510.21571) · [Project](https://microsoft.github.io/VITRA/) | Realman 7-DoF arm + right XHand (12 DoF); head-mounted RealSense D455 | 2,611 episodes; used to fine-tune the VITRA VLA model | — | MIT |
| **[M7 pick-and-place example](https://huggingface.co/datasets/roboterax/M7_pickplace_example)**<br>RobotEra (official) | RobotEra M7 dual-arm robot + two XHAND1 | 1,466 episodes · 286K frames at 20 Hz; tabletop pick-and-place, LeRobot v2.0 | — | CC BY-NC-SA 4.0 |
| **[DexUMI (XHand part)](https://huggingface.co/datasets/real-stanford/DexUMI)**<br>Stanford · CoRL 2025<br>[Paper](https://arxiv.org/abs/2505.21864) · [Code](https://github.com/real-stanford/DexUMI) | Wearable exoskeleton demonstrations, rendered as and replayed on XHAND1 | 904 demonstrations [2]: tool use (440) and kitchen (464) | Fingertip force sensors (FSR) | MIT |
| **[FEEL_Xhand](https://huggingface.co/datasets/HSP-IIT/FEEL_Xhand)**<br>Istituto Italiano di Tecnologia (IIT)<br>[Re-cut version, 993 episodes](https://huggingface.co/datasets/mfincato/taptic_trex_style_midtrain_v1) | Franka Panda + right XHand, teleoperated | 702 episodes · 236K frames at 10 Hz; 9 contact-rich tasks (pipette, card insertion, bottle cap…) | **3-D force, 120 taxels × 5 fingertips** | Apache-2.0 |
| **[LeFranX](https://huggingface.co/collections/wengmister/lefranx-dataset-68b4684269dbb97fd3061be0)**<br>LeVR project<br>[Paper](https://arxiv.org/abs/2509.14349) · [Code](https://github.com/wengmister/LeFranX) | Franka FER + XHand, VR teleoperation | 300 episodes · 85K frames at 30 Hz; cube, box and toaster tasks, LeRobot v2.1 | — | Apache-2.0 |
| **[TacDexterUCL_OXT](https://huggingface.co/datasets/RDLwicked/TacDexterUCL_OXT)**<br>University College London | Left XHAND1 on a handheld rig (UMI-style, no robot arm); wrist RealSense D405 | 266 trajectories · 56 min at 30 Hz; 6 tasks (stacking, pouring, plug insertion…) | **Normal force, 120 taxels × 5 fingertips** | CC BY 4.0 |
| **[EgoEngine Aria Mustard](https://huggingface.co/datasets/Randle/EgoEngine_OXT)**<br>EgoEngine<br>[Project](https://egoengine.github.io/) | XHAND1 with an Aria egocentric camera | 55 demonstrations · 7,247 frames; picking up a bottle | **3-axis taxel data + fingertip force** | Not stated |
| **[DexRoam Real-World Data](https://huggingface.co/datasets/zhourui9813/DexRoam_Realworld_Data)**<br>DexRoam (HKUST, BAAI, PKU and others)<br>[Paper](https://arxiv.org/abs/2609.35761) · [Project](https://dexroam.github.io/) | Astribot mobile dual-arm robot + two XHand | 50 episodes · 20.7 min; one task (push a chair, close a laptop); example subset, not the full training data | — | Not stated |

[1] RoboCOIN does not name the hand model. XHAND1 was inferred by the [TouchWAM](https://huggingface.co/datasets/PHANES-AI/TouchWAM-RoboCOIN) authors because the robot, scenes and data match Dexora. The two sets may overlap; de-duplicate before combining them.  
[2] Counts from the [UMI community data page](https://umi-data.github.io/).

## Processed versions

- **[TouchWAM-Dexora](https://huggingface.co/datasets/PHANES-AI/TouchWAM-Dexora)** (MIT): 11,490 curated episodes (41.4 h) from the Dexora real-world set, with a unified end-effector frame and hand-joint mapping.
- **[TouchWAM-RoboCOIN](https://huggingface.co/datasets/PHANES-AI/TouchWAM-RoboCOIN)** (Apache-2.0): the same processing for RoboCOIN, covering the AIRBOT MMK2 subset above and other robots.

## Simulation data

| Dataset | Content | License | Links |
| --- | --- | --- | --- |
| **[Dexora Simulation Dataset](https://huggingface.co/datasets/Dexora/Simulation_asset_dataset)** | Simulation counterpart of Dexora, same 36-DoF dual-arm, dual-XHAND1 robot. The paper reports 100K trajectories; the repository has no dataset card, so check the contents before use | Not stated | [Paper](https://arxiv.org/abs/2605.18722) |
| **[Dexify (`xhand/`)](https://huggingface.co/datasets/sanbens/Dexify)** | 11,575 clips · 13.3 h; human hand–object recordings converted to physically simulated XHAND1 trajectories | Varies by subset; some non-commercial | [Paper](https://arxiv.org/abs/2611.41056) · [Project](https://sanbens.github.io/dexify/) |
| **[SPIDER retarget_full](https://huggingface.co/datasets/retarget/retarget_full)** | 7,876 right-hand trajectories in MuJoCo across four hands (XHand, Allegro, Inspire, Sharpa) | Apache-2.0; source datasets keep their own terms | [Code](https://github.com/facebookresearch/spider) |
| **[DexJoCo-X](https://huggingface.co/datasets/darenrenjian/DexJoCo-X)** | Benchmark with 7 hands × 6 tasks × 50 demonstrations; 300 of the 2,100 demonstrations use XHand | CC BY-NC-SA 4.0 | [Paper](https://arxiv.org/abs/2610.03278) · [Code](https://github.com/dexjoco-x/DexJoCo-X-public) |

## Before you use the data

- **The license on each dataset page is authoritative.** Where it says “Not stated”, being downloadable does not mean free to reuse — contact the authors first. NC licenses do not allow commercial use.
- **Joint order and units may differ.** Some sets use radians, others degrees. Check them against the joint definitions and limits in the [URDF](../DOWNLOADS.md) before training or replaying on hardware.
- **Tactile units and frames are not uniform either.** See the [Tactile Sensor Guide](tactile-sensor-en.md).

## Add your dataset

Have you released data collected with an XHAND hand? Email [research@robotera.com](mailto:research@robotera.com) with the link, hardware setup and license, and we will add it here.
