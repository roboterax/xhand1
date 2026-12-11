# XHAND 研究使用指南

这份页面写给准备买一只手做研究的人：你想做的实验，XHAND 能不能支撑、随货能拿到哪些资料、别人已经用它做出过什么结果。所有结论都标了出处，方便你直接引用或复核。

范围覆盖 XHAND1、XHAND1 Pro，以及面向数据采集的 Pro-U。产品参数以对应型号的单页和手册为准，这里只讲和研究工作流相关的部分。

## 一、研究场景和能力对照

| 你要做的研究 | 用到的硬件能力 | XHAND 提供什么 | 已有公开先例 |
|-|-|-|-|
| 强化学习 + 接触密集型 sim2real | 全直驱、干净的力矩响应、可随机化的执行器模型 | 全直驱关节，力矩可由电流标定得到，不需要额外力矩传感器；交付含 MIT 许可的 URDF | DexManip（字节 Seed）：纯仿真训练零样本上真机，做抓握力跟踪和掌内转物 |
| 触觉表征与触觉策略 | 高空间分辨率、原始通道可读、测点坐标已知 | XHAND1 每指超过 100 个触觉测点，Pro 为全掌触觉；SDK 直出各通道读数，附三维力换算方法和测点坐标文件 | DexManip；Which Taxels（CoRL 2026 Workshop，触觉点选位研究） |
| 遥操作与人手示范数据采集 | 低延迟映射、动作可反解 | Apple Vision Pro、Meta Quest、MANUS Pro 三套官方遥操作说明；Pro-U 为 NVIDIA GEAR DexUMI 数据采集方案的官配手 | DexUMI（斯坦福，CoRL 2025，真机平台之一就是 XHand）；DexRoam 用 Quest 3S + MANUS Pro 采全身示范 |
| 动觉示教、力控与阻抗控制 | 可反驱、能外部拖动、支持 MIT 阻抗模式 | 直驱结构可反驱，配 MIT 阻抗控制模式解析文档，可直接做手把手示教 | KineDex（清华高阳组，CoRL 2025）：九项接触密集任务平均 74.4%，比无力控高 57.7% |
| 跨本体重定向与动作一致性基准 | 人手尺寸、关节范围、标准 URDF | 手型贴近人手，URDF 与触觉测点坐标系分开给出，便于做 retargeting | AnyDexRT（上海交大，七种手横向比较，XHand 全局一致性 89.7%）；DexMachina 仿真基准含 xhand 手型 |
| 与机械臂、人形整机联调 | 标准法兰、常见臂的通信与供电配套 | 提供机械臂转接法兰图纸；与宇树 G1 的联合调试说明已成文 | T(R,O) Grasp++（NUS 邵林团队，xArm7）；HiFun（港科大广州 + ETH，Franka FR3）；DexRoam（Astribot 移动双臂 + 两只 XHAND1） |

## 二、随货或随文档能拿到的科研资料

| 资料 | 里面有什么 | 用途 |
|-|-|-|
| URDF 模型 | XHAND1 与 XHAND1 Pro 各一份，MIT 许可 | 直接进 Isaac / MuJoCo 等仿真，做 RL 训练和可视化 |
| 触觉测点数据 | 传感器本体坐标系与 URDF 模型坐标系的变换关系、测点坐标文件（points.t30.json / points.t16.json，T30 与 T16 各 120 个测点） | 把仿真里的虚拟触点对齐到真实测点，做触觉驱动的策略和 sim2real |
| 触觉仿真参数 | 分布力空间分辨率、传感器弹性模型、触觉仿真支持三节 | 仿真里复现触觉信号，减少真机试错 |
| SDK 与接口文档 | Python、C++、ROS1、ROS2 四套使用与接口说明；含触觉通道读数格式、清零点位、固件升级 | 接入自己的策略代码和数据管线 |
| 控制模式解析 | MIT 阻抗控制模式的参数含义与调法 | 做柔顺控制、力控和示教采集 |
| 手册与快速上手 | 中英文产品手册（当前中文到 V4.0，含 CANFD 数据链路层与应用层协议）、用户快速使用说明 | 自己先跑通再上研究任务，减少调试时间 |

资料入口：[XHAND1 产品使用手册](product-manual-cn.md)、[英文版 Product User Manual](product-manual-en.md)、[XHAND1 触觉传感器说明文档](tactile-sensor.md)、[XHAND 1 Pro 触觉传感器说明文档](../../xhand1pro/documents/tactile-sensor.md)、[传感器点应用到 URDF 的说明文档](tactile-points-to-urdf.md)、MIT 阻抗控制模式解析、[Python SDK 使用文档](https://docs.cloud.robotera.com/manuals/XHAND-1/v4.0/)、[C++ SDK 使用文档](https://docs.cloud.robotera.com/manuals/XHAND-1/v4.0/)。

## 三、已发表的公开研究

以下每一条都能查到原文，可以直接当基线或引用来源。

| 论文 | 团队 | 用它做了什么 | 结果 | 链接 |
|-|-|-|-|-|
| T(R,O) Grasp++ | NUS 邵林团队、RoboScience、浙大 | xArm7 + XHAND 与 XHandPro，做杂乱环境跨本体抓取 | 真机抓取成功率 85%（XHAND）；单视角输入 90.6%（Pro），两组实验设置不同 | [arXiv 2610.25410](https://arxiv.org/abs/2610.25410) |
| DexRoam | 港科大、BAAI、北大、北航、中科院自动化所 | Astribot 移动双臂 + 两只 12 DoF XHAND1，用第一视角全身人类示范训 VLA | 完成倒水、扔垃圾、搬运水果、推椅子、合笔记本等整机任务 | [arXiv 2609.35761](https://arxiv.org/abs/2609.35761) |
| HiFun | 港科大（广州）Jie Song 组、港科大、ETH Zurich | Franka FR3 + XHand，跑两项跨本体在线 RL 验证任务 | 移液枪操作 90%、从泡沫中取出细柄工具 100%（这两项为 XHand 上结果） | [arXiv 2610.19518](https://arxiv.org/abs/2610.19518) |
| DexUMI | 斯坦福，Mengda Xu / Shuran Song | 穿戴外骨骼手套当通用接口，在欠驱动与全驱两款手上验证 | 两款手平均任务成功率 86%；XHand 作为全驱平台参与 | [arXiv 2505.21864](https://arxiv.org/abs/2505.21864) |
| KineDex | 清华高阳组、同济、上交、港大、期智 | 手把手动觉示教采触觉数据，部署时加力控 | 九项接触密集任务平均 74.4%，比无力控提升 57.7% | [arXiv 2505.01974](https://arxiv.org/abs/2505.01974) |
| DexManip（Closing the Reality Gap） | 字节 Seed | 稠密触觉 + 电流到力矩标定 + 快速触觉仿真，纯仿真训练零样本上真机 | 实现可控抓握力跟踪与掌内物体重定向，无需真机微调 | [arXiv 2601.02778](https://arxiv.org/abs/2601.02778) |
| DexScrew | UC Berkeley，Malik / Haozhi Qi 组 | 简化仿真学手指步态，再当遥操作技能原语采真机触觉数据 | 拧螺母与螺丝刀任务进度显著高于直接 sim2real，且能泛化到未见零件 | [arXiv 2512.02011](https://arxiv.org/abs/2512.02011) |
| AnyDexRT | 上海交大 Cewu Lu 团队、Noematrix | 七种灵巧手的跨本体运动重定向比较（仿真） | XHand 全局动作一致性 89.7%、局部 94.8% | [arXiv 2607.08341](https://arxiv.org/abs/2607.08341) |

## 四、型号怎么选

| 型号 | 自由度与触觉 | 更适合 | 说明 |
|-|-|-|-|
| XHAND1 | 12 主动自由度；每指超过 100 个触觉测点（触觉为选配） | 单臂精细操作、sim2real 入门、预算敏感的多手部署 | 最大抓握力 80N、最大负载 25kg，Ubuntu 下提供 C++/Python SDK 与 ROS 包；公开研究里使用最多的一代 |
| XHAND1 Pro | 21 自由度；全掌触觉 | 需要全掌触觉和更高自由度的策略研究、双手操作 | 全直驱、全手触觉，适合触觉表征、掌内操作和更复杂的手指协调任务 |
| XHAND1 Pro-U | 高自由度五指构型 | 以数据采集为主要目的，尤其对接 NVIDIA GEAR DexUMI | 与 GEAR DexUMI 外骨骼方案配合使用，GR00T 2 的早餐任务就是用这套方案采的数据 |

## 五、建议的上手顺序

1. 先读对应型号的快速使用说明，把供电、通信、上位机跑通，确认关节读数和触觉读数正常。
2. 用 SDK 做最小闭环：读关节、发目标、读触觉三件事各自跑通，再组合。
3. 把 URDF 和触觉测点坐标导进你的仿真环境，先验证零位和手型，再开始训策略。
4. 要采数据就先上遥操作：AVP 最简单，Meta 和 MANUS Pro 适合要手部姿态精度的场景。
5. 做触觉相关研究时，先按触觉说明文档完成清零和三维力换算，再去对齐仿真信号，能省掉大量对不上的时间。
