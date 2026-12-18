# XHAND1 仿真与 Sim-to-Real

本页汇总在仿真里训练 XHAND1 策略并迁移到真机所需的资料：公开的仿真环境、已发表 sim-to-real 工作使用的执行器参数、指尖触觉材料模型，以及电流-力矩标定曲线。信息核对日期：2026-12-17。

| 内容 | 位置 | 能否下载 |
| --- | --- | --- |
| URDF（左右手，MIT） | [下载页](../DOWNLOADS.md) | 可以 |
| 指尖橡胶材料模型（Mooney-Rivlin） | [触觉传感器说明](tactile-sensor.md) 与[本页下文](#触觉指尖材料模型) | 可以，含参数和曲线数据 |
| Isaac Gym 仿真环境、执行器参数、训练好的策略 | [DexScrew 代码](https://github.com/x-robotics-lab/dexscrew)（UC Berkeley，MIT） | 可以 |
| 触觉仿真、电流-力矩标定、执行器模型 | [DexManip 论文](https://arxiv.org/abs/2601.02778)（字节 Seed） | 只有论文，未公开代码和数据；下文曲线由论文图数字化得到 |
| **XHAND1 专用触觉仿真器** | 由触觉传感器供应商提供 | **即将发布（Coming soon）** |

## DexScrew：公开的 Isaac Gym 环境

[DexScrew](https://dexscrew.github.io/) 在仿真里训练 XHAND1 拧螺丝刀和拧螺母，再把策略当作技能原语用于遥操作采集真机数据。[代码仓库](https://github.com/x-robotics-lab/dexscrew)（MIT）包含：

- **仿真环境：** `XHandHoraScrewDriver` 和 `XHandHoraNutBolt`（Isaac Gym Preview 4，PPO 教师策略 + 本体感知自适应学生策略），配置在 `configs/task/`。
- **手模型：** XHAND1 **左手** URDF 和网格（`assets/xhand_left/`）。右手请用[下载页](../DOWNLOADS.md)的 RobotEra URDF。
- **物体：** 螺丝刀和三种螺母，附点云。
- **真机部署：** 训练好的模型和 `xhand_deploy.py`（`xhand-deploy/`），基于较旧的 Python SDK（`xhand_controller` 1.1.7）；最新 SDK 见[下载页](../DOWNLOADS.md)。

仓库里**没有**单独的系统辨识数据。作者有意在简化（“不完美”）的仿真里训练，靠随机化和真机遥操作数据弥补差距。下表是他们使用的执行器参数，可作为起点，并非 RobotEra 辨识的参数。

| 参数 | DexScrew 取值 | 所在文件 |
| --- | --- | --- |
| 仿真步长 / 策略频率 | 200 Hz（dt 0.005 s）/ 20 Hz | `configs/task/*.yaml` |
| 关节控制 | 力矩模式，τ = Kp·(q_target − q) − Kd·q̇ | `dexscrew/tasks/xhand_hora.py` |
| Kp / Kd | 3 / 0.01，按关节随机化到 2.7–3.3 / 0.009–0.011 | `configs/task/*.yaml` |
| 关节摩擦 / 电枢惯量 | 0.01 / 0.001 | `xhand_hora.py` |
| 力矩上限 | 按关节 0.4 或 1.1 N·m | `xhand_hora.py` |
| 连杆角阻尼 | 0.01 | `xhand_hora.py` |
| 物体摩擦 / 质量随机化 | 0.5–8.0 / 40–60 g | `configs/task/*.yaml` |
| 观测 / 动作噪声 | 0.01（每回合）+ 0.005（每步） | `configs/task/*.yaml` |

## DexManip：触觉与力矩的 sim-to-real 方法

[DexManip](https://dexmanip-seed.github.io/dexmanip/) 纯仿真训练力自适应抓取和掌内旋转，零样本部署到 XHAND1。论文包含三部分；**代码、模型参数和数据都未公开**，下文数值均从论文读取。

1. **触觉仿真。** 每个指尖 120 个虚拟测点；测点进入物体表面即判定接触，接触力由穿透深度计算。论文使用指尖橡胶的 Mooney-Rivlin 模型，为提速在工作范围内用线性弹簧近似。
2. **电流-力矩标定。** XHAND1 没有关节力矩传感器。对每个关节，分别建立真机电机电流、仿真关节力矩与指尖力的关系（Fig. 2），再都归一化到 [0, 1]（I / I_max、τ / τ_max）。部署时策略的“关节力矩”观测输入的是归一化电流。
3. **执行器模型随机化。** 随机增益的 PD 力矩、齿隙死区（|q_ref − q| < ε 时力矩为 0）、力矩-转速饱和 τ₀·(1 − |q̇| / q̇_max)，以及随机的效率系数 η。论文没有给出随机化范围。

### 触觉：指尖材料模型

指尖橡胶采用三参数 Mooney-Rivlin 模型：**C10 = −0.03215 MPa，C01 = 0.148075 MPa，C11 = 0.002175 MPa**，密度 1100 kg/m³（RobotEra 数据，与 DexManip Fig. 3(b) 相同）。下图由这组参数直接计算，与论文图一致。在常用接触范围（压缩约 40% 以内），DexManip 按线性近似处理，斜率约 **1.83 MPa**（每单位应变）。

![指尖橡胶 Mooney-Rivlin 应力-应变曲线及线性近似](images/simulation/fingertip-rubber-mooney-rivlin.svg)

数据：[fingertip-rubber-mooney-rivlin.csv](attachments/simulation/fingertip-rubber-mooney-rivlin.csv)（应变 −0.70 到 0.50）。

### 力矩：电流-力与力矩-力曲线

由 DexManip Fig. 2 数字化得到。**论文没有标注坐标轴单位**，数值按图上刻度给出（读数精度约为坐标轴范围的 ±1%）。适合用来看曲线形状和比例；绝对值请在自己的手上标定。

| 曲线 | 从图中读出的拟合曲线 | 说明 |
| --- | --- | --- |
| 真机：电机电流 vs 指尖力 | 电流 ≈ −0.001661·F² + 2.162·F + 10.34（F 3–239） | 力超过约 160 后电流在 400 左右饱和 |
| 仿真：关节力矩 vs 接触力 | 力矩 ≈ 0.3765·F + 14.54（F 3–147） | 力越大离散越大 |

![真机电机电流与指尖力关系，由 DexManip Fig. 2 数字化](images/simulation/dexmanip-current-vs-force.svg)

![仿真关节力矩与接触力关系，由 DexManip Fig. 2 数字化](images/simulation/dexmanip-torque-vs-force.svg)

数据：[电流-力 散点](attachments/simulation/dexmanip-current-vs-force-points.csv) · [拟合曲线](attachments/simulation/dexmanip-current-vs-force-fitted.csv) · [力矩-力 散点](attachments/simulation/dexmanip-torque-vs-force-points.csv) · [拟合曲线](attachments/simulation/dexmanip-torque-vs-force-fitted.csv)

## 上手步骤

1. 从[下载页](../DOWNLOADS.md)获取 URDF，对照[产品使用手册](product-manual-cn.md)检查关节零位和限位。
2. 以 DexScrew 的环境和上表执行器参数为起点，随机化 PD 增益、摩擦和物体属性。
3. 做触觉策略时，按[测点坐标](tactile-points-to-urdf.md)放置虚拟测点，使用上面的材料模型。
4. 需要力矩观测时，在自己的手上标定电流与指尖力的关系，再按 DexManip 的方法归一化。

<p class="note">本页图表根据公开数据重新绘制。DexScrew 和 DexManip 为第三方工作，代码、数据和原图版权归原作者所有，使用时请引用原论文。</p>
