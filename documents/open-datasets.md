# XHAND1 开源数据集

这里汇总公开可下载、使用 XHAND1 采集或生成的数据集，可用于模仿学习、VLA 微调、触觉策略和仿真研究。数据由各团队发布和维护，本页只提供链接。信息核对日期：2026-12-10。

## 怎么选

- **训练双臂 VLA：** Dexora，1.22 万条真机数据，许可证宽松（MIT）。
- **需要触觉：** FEEL_Xhand（三维力）和 TacDexterUCL_OXT（法向力）都包含每个指尖 120 个测点的原始数据。
- **单臂 + 灵巧手：** VITRA-TeleData（睿尔曼）、LeFranX 和 FEEL_Xhand（Franka）。
- **没有机械臂，想用人手示范：** DexUMI。

## 真机与人手示范数据

| 数据集 | 硬件与采集方式 | 规模与内容 | 触觉 | 许可证 |
| --- | --- | --- | --- | --- |
| **[Dexora Real-World Dataset](https://huggingface.co/datasets/Dexora/Dexora_Real-World_Dataset)**<br>Dexora 团队 · ICRA 2026<br>[论文](https://arxiv.org/abs/2605.18722) · [代码](https://github.com/dexoravla/Dexora) | 双 AIRBOT 6 自由度臂 + 两只 XHAND1（共 36 自由度）；外骨骼 + Vision Pro 遥操作 | 1.22 万条 · 40.5 小时 · 347 种物体；抓放、装配、铰接物体、灵巧操作；四路相机 | — | MIT |
| **[RoboCOIN — AIRBOT MMK2 subset](https://huggingface.co/RoboCOIN)**<br>RoboCOIN<br>[论文](https://arxiv.org/abs/2511.17441) · [代码](https://github.com/FlagOpen/RoboCOIN) | AIRBOT MMK2 双臂机器人 + 两只 12 自由度灵巧手 [1] | 约 1.6 万条 · 35.6 小时，212 个任务集 | — | Apache-2.0 |
| **[VITRA-TeleData](https://huggingface.co/datasets/microsoft/VITRA-TeleData)**<br>微软<br>[论文](https://arxiv.org/abs/2510.21571) · [项目页](https://microsoft.github.io/VITRA/) | 睿尔曼 7 自由度臂 + 右手 XHand（12 自由度）；头部 RealSense D455 | 2,611 条；用于 VITRA VLA 模型微调 | — | MIT |
| **[M7 pick-and-place example](https://huggingface.co/datasets/roboterax/M7_pickplace_example)**<br>星动纪元（官方） | 星动 M7 双臂机器人 + 两只 XHAND1 | 1,466 条 · 28.6 万帧（20 Hz）；桌面抓放，LeRobot v2.0 | — | CC BY-NC-SA 4.0 |
| **[DexUMI (XHand part)](https://huggingface.co/datasets/real-stanford/DexUMI)**<br>斯坦福 · CoRL 2025<br>[论文](https://arxiv.org/abs/2505.21864) · [代码](https://github.com/real-stanford/DexUMI) | 穿戴外骨骼采集的人手示范，图像和动作已转换为 XHAND1 | 904 条示范 [2]：工具使用 440 条、厨房任务 464 条 | 指尖力传感器（FSR） | MIT |
| **[FEEL_Xhand](https://huggingface.co/datasets/HSP-IIT/FEEL_Xhand)**<br>意大利技术研究院（IIT）<br>[重新切分版，993 条](https://huggingface.co/datasets/mfincato/taptic_trex_style_midtrain_v1) | Franka Panda + 右手 XHand，遥操作 | 702 条 · 23.6 万帧（10 Hz）；9 项接触密集任务（移液、插卡、拧瓶盖等） | **三维力，5 指 × 120 测点** | Apache-2.0 |
| **[LeFranX](https://huggingface.co/collections/wengmister/lefranx-dataset-68b4684269dbb97fd3061be0)**<br>LeVR 项目<br>[论文](https://arxiv.org/abs/2509.14349) · [代码](https://github.com/wengmister/LeFranX) | Franka FER + XHand，VR 遥操作 | 300 条 · 8.5 万帧（30 Hz）；方块、盒子、烤面包机三项任务，LeRobot v2.1 | — | Apache-2.0 |
| **[TacDexterUCL_OXT](https://huggingface.co/datasets/RDLwicked/TacDexterUCL_OXT)**<br>伦敦大学学院（UCL） | 左手 XHAND1 装在手持支架上（UMI 方式，无机械臂）；腕部 RealSense D405 | 266 条 · 56 分钟（30 Hz）；6 项任务（堆叠、倒水、插插头等） | **法向力，5 指 × 120 测点** | CC BY 4.0 |
| **[EgoEngine Aria Mustard](https://huggingface.co/datasets/Randle/EgoEngine_OXT)**<br>EgoEngine<br>[项目页](https://egoengine.github.io/) | XHAND1 + Aria 第一视角相机 | 55 条示范 · 7,247 帧；拿起瓶子 | **三轴测点数据 + 指尖合力** | 未声明 |
| **[DexRoam Real-World Data](https://huggingface.co/datasets/zhourui9813/DexRoam_Realworld_Data)**<br>DexRoam（港科大、BAAI、北大等）<br>[论文](https://arxiv.org/abs/2609.35761) · [项目页](https://dexroam.github.io/) | Astribot 移动双臂机器人 + 两只 XHand | 50 条 · 20.7 分钟；单任务（推椅子、合笔记本）；为示例数据，不是完整训练集 | — | 未声明 |

[1] RoboCOIN 没有写明灵巧手型号。XHAND1 是 [TouchWAM](https://huggingface.co/datasets/PHANES-AI/TouchWAM-RoboCOIN) 团队根据机器人、场景和数据特征与 Dexora 一致推断的。两者可能有重叠，合并训练前请先去重。  
[2] 数量来自 [UMI 社区数据页](https://umi-data.github.io/)。

## 二次加工版本

- **[TouchWAM-Dexora](https://huggingface.co/datasets/PHANES-AI/TouchWAM-Dexora)**（MIT）：从 Dexora 真机数据中筛选出 11,490 条（41.4 小时），统一了末端位姿坐标系和手部关节映射。
- **[TouchWAM-RoboCOIN](https://huggingface.co/datasets/PHANES-AI/TouchWAM-RoboCOIN)**（Apache-2.0）：对 RoboCOIN 做同样处理，包含上面的 AIRBOT MMK2 子集和其他机器人。

## 仿真数据

| 数据集 | 内容 | 许可证 | 相关链接 |
| --- | --- | --- | --- |
| **[Dexora Simulation Dataset](https://huggingface.co/datasets/Dexora/Simulation_asset_dataset)** | Dexora 的仿真部分，同一套 36 自由度双臂双 XHAND1。论文称共 10 万条轨迹；仓库没有说明文档，使用前请先核对内容 | 未声明 | [论文](https://arxiv.org/abs/2605.18722) |
| **[Dexify (`xhand/`)](https://huggingface.co/datasets/sanbens/Dexify)** | 11,575 段 · 13.3 小时；把公开的人手操作数据转换为 XHAND1 物理仿真轨迹 | 各子集不同，部分禁止商用 | [论文](https://arxiv.org/abs/2611.41056) · [项目页](https://sanbens.github.io/dexify/) |
| **[SPIDER retarget_full](https://huggingface.co/datasets/retarget/retarget_full)** | MuJoCo 中 7,876 条右手轨迹，覆盖 XHand、Allegro、Inspire、Sharpa 四种手 | Apache-2.0；上游数据集仍按各自条款 | [代码](https://github.com/facebookresearch/spider) |
| **[DexJoCo-X](https://huggingface.co/datasets/darenrenjian/DexJoCo-X)** | 七种手 × 6 项任务 × 50 条示范的基准；2,100 条中 XHand 占 300 条 | CC BY-NC-SA 4.0 | [论文](https://arxiv.org/abs/2610.03278) · [代码](https://github.com/dexjoco-x/DexJoCo-X-public) |

## 使用前请注意

- **许可证以各数据集页面为准。** 标“未声明”的数据集，公开可下载不等于可以随意使用，请先联系作者。带 NC 的许可证禁止商用。
- **关节顺序和单位可能不同。** 有的数据用弧度，有的用角度。训练或在真机上回放前，请先与 [URDF](../DOWNLOADS.md) 的关节定义和限位核对。
- **触觉数据的单位和坐标系也不统一。** 可参考[触觉传感器说明](tactile-sensor.md)。

## 补充你的数据集

用 XHAND 采集并公开了数据？欢迎发邮件到 [research@robotera.com](mailto:research@robotera.com)，附上数据链接、硬件配置和许可证，我们会加到这里。
