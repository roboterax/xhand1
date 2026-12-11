# XHAND 1/1 Lite + G1 联合调试说明文档

> 产品型号：XHAND1 以及 XHAND 1 Lite
> 
> 适配平台：Unitree G1

## 连接概要

双手 XHAND 1 需分别连接至 G1 本体的电源和通信接口。

具体的接线方式和接口说明，请参阅「第 2 章：硬件配置与装配教程」。

![图片展示了双手XHAND 1与Unitree G1本体连接的场景。画面中，XHAND 1双手分别用红色框标注，其连接线从XHAND 1主体延伸至G1本体的电源和通信接口处。背景为办公室环境，有办公桌椅、电脑等物品，还有人站立观察。该图片与文档中“连接概要”部分对应，直观呈现了双手XHAND 1需分别连接至G1本体的电源和通信接口这一内容。](images/g1-integration/Pc22bYPkVoXqdLx7DUiccvN5n1c.png)


## 硬件配置与装配教程

### 所需组件

<table><colgroup><col/><col/><col/><col/><col/><col/></colgroup><thead><tr><th>编号</th><th>名称</th><th>数量</th><th>规格/说明</th><th>示意图</th><th>附件</th></tr></thead><tbody><tr><td>1</td><td>转接线束</td><td>1 套</td><td>根据使用场景不同，XHand 支持多种控制模式，对应不同接线方式，详见安装步骤。</td><td><table class="grid"><tr><td width="50%" valign="top"><p>线束1</p><img src="images/g1-integration/Yde5bJmOsoM2hox51UycZYsYnPf.png" alt="图片展示了XHAND 1/1 Lite+G1机器人与调试线束的连接示意图。左侧有两组接口标识，分别标注“OR”和“OR”，下方配有插头示意图。右侧有两组机器人手部模型，每组手部模型通过蓝色线条连接到左侧的接口。该图与文档中“所需组件”部分相关，直观呈现了可选配件XH07调试线束与机器人手部的连接方式，辅助理解硬件装配。"></td><td width="50%" valign="top"><p>线束2</p><img src="images/g1-integration/EAZQbQmWmoL0aSxUeFXcTwV3noc.png" alt="图片展示了XHAND 1/1 Lite+G1机器人手部的调试线束连接示意图。左侧有RJ45和USB接口，分别用蓝色线条指向右侧的机器人手部。RJ45接口连接线束为加长版调试线，不易被拉扯，方便调试，需另行购买。该图与文档中“所需组件”部分的可选配件“XH07调试线束”内容相关，直观呈现了调试线束与机器人手部的连接方式。"><p></p></td></tr></table></td><td><blockquote class="callout">⚠️ <p>鉴于3D打印件在结构强度方面可能存在不足，存在XHand与G1连接部件发生松脱的风险，建议优先采用金属加工件以确保连接的稳定性与使用安全性。</p></blockquote></td></tr><tr><td>2</td><td>XHAND 1–G1 法兰</td><td>2 件</td><td>用于连接 G1 手腕与 XHAND 1 法兰盘。建议优先使用金属加工件以确保连接稳定性与使用安全性，避免3D打印件在受力下松脱。</td><td><img src="images/g1-integration/Gq8Nbbu7fo8EAOxIKQEchnwyn4f.png" alt="图片展示的是XHAND 1/1 Lite+G1联合调试所需的可选配件——XH07调试线束。线束为黑色，由两部分组成，上部为半圆形结构，下部为底座，底座上有两个孔洞。该配件为加长版调试线，不易被拉扯，方便调试，需另行购买。此配件与文档中所需组件部分相关，是调试时可选的辅助工具。"></td><td><blockquote class="callout">⚠️ <p>鉴于3D打印件在结构强度方面可能存在不足，存在连接部件发生松脱的风险，建议优先采用成品加工件以确保连接的稳定性与使用安全性。</p></blockquote>📎 [MH2.25转接.STL](<attachments/g1-integration/MH2.25转接.STL>)（0.4 MB）</td></tr><tr><td>3</td><td>捆扎带&amp;卡扣</td><td>若干</td><td>用于线缆整理与固定，防止在机器人运动中发生拉扯或干涉。<ul><li>卡扣：推荐4个（左右臂各2个）</li><li>捆扎带：若干。</li></ul></td><td><table class="grid"><tr><td width="35%" valign="top"><img src="images/g1-integration/O29PbqeuIorlSlxIPyIcK75cnlK.png" alt="图片展示了XHAND 1/1 Lite+G1机器人调试时的线缆连接情况。画面中，机器人主体部分的线缆被红色框线和箭头突出显示，其中两个白色螺丝处被红色方框标注，表明这些位置是关键连接点。线缆从机器人主体延伸至下方，连接处有黑色和红色线。该图片与文档中“硬件配置与装配教程”部分相关，用于辅助说明调试线束的连接位置，帮助用户正确进行调试线的安装。"></td><td width="65%" valign="top"><img src="images/g1-integration/HcRZbszgXoRPeexhYpDcVFvUnuc.png" alt="图片展示了XHAND 1/1 Lite+G1联合调试时的硬件装配细节。画面中有一根银色金属杆，其一端通过螺丝固定在黑色物体上，另一端连接着一根白色线缆。该金属杆上有一个红色边框突出显示的白色塑料卡扣，卡扣内有黑色螺丝。此图与文档中“所需组件”部分相关，直观呈现了可选配件XH07调试线束中金属杆及卡扣的装配情况，帮助用户了解装配时的细节。"></td></tr></table></td><td>📎 [线束固定环.STL](<attachments/g1-integration/线束固定环.STL>)（0.6 MB）📎 [线束固定卡扣.STL](<attachments/g1-integration/线束固定卡扣.STL>)（0.2 MB）</td></tr><tr><td>4</td><td>螺钉（XHAND 1 与 G1 安装用）</td><td>若干</td><td><ol><li seq="1">法兰与XHAND 1连接：M3*14</li><li>卡扣与G1固定：M4*8</li></ol></td><td><table class="grid"><tr><td width="50%" valign="top"><p>M3*14</p><img src="images/g1-integration/SmVHb6ucKoAWfJxssxDcdLXBnMc.png" alt="图片展示了XHAND 1/1 Lite+G1机器人的机械臂部分。机械臂主体为白色，连接处有黑色金属部件。机械臂上部有红色箭头指向的两个黑色孔洞，孔洞周围有红色边框突出显示。该图片与文档中“硬件配置与装配教程”相关，可能是用于说明机器人机械臂上特定孔洞的位置，以便在后续装配或调试时准确找到这些孔洞。"></td><td width="50%" valign="top"><p>M4*8</p><img src="images/g1-integration/EtKzbYCGCoVfnOxKvbOcPzxwnfe.png" alt="图片展示的是XHAND 1/1 Lite+G1联合调试中的硬件配置相关内容，是编号5的可选配件XH07调试线束的安装示意图。画面近处有一只手，手指指向一个白色线卡，线卡上有一颗螺丝，被红色框突出标识。线卡固定在设备银色的圆柱形部件上，黑色的调试线束穿过线卡进行固定，背景中还能看到设备的其他部分和一些架子。此图片对应文档中所需组件部分对XH07调试线束的说明。"></td></tr></table></td><td></td></tr><tr><td>5</td><td>可选配件：XH07调试线束</td><td>1 根</td><td>加长版调试线，不易被拉扯，方便调试（需另行购买）</td><td><img src="images/g1-integration/RtE4bO07Coo8ECxRjoKcKqyCnvf.png" alt="图片展示了可选配件XH07调试线束的连接示意图。画面左侧有两个接口图标，分别为网口和USB接口，右侧是XHAND机械手，中间以蓝色线条连接，表示这两种接口均可通过调试线束与机械手相连。该图与文档中介绍XH07调试线束“加长版调试线，不易被拉扯，方便调试（需另行购买）”的内容对应，直观呈现其连接方式。"></td><td></td></tr></tbody></table>


### 安装步骤

#### 拆除G1原装末端部件，安装XHand（需法兰适配）

> ⚠️ 鉴于3D打印件在结构强度方面可能存在不足，存在XHand与G1连接部件发生松脱的风险，建议优先采用金属加工件以确保连接的稳定性与使用安全性。

STEP：

📎 [G1+XHAND.zip](<attachments/g1-integration/G1+XHAND.zip>)（0.3 MB）

STL:

📎 [MH2.25转接.STL](<attachments/g1-integration/MH2.25转接.STL>)（0.4 MB）


![这张图片展示了XHAND 1/1 Lite+G1机器人联合调试的现场场景，画面右侧是银色的机器人手臂，左侧有一个人正将放置了金属物件的纸箱举到机器人手臂附近。图中有两个红色方框，分别标注在机器人手腕和机身的对应位置，用于指示需要进行法兰适配的关键安装部位，对应文档中拆除G1原装末端部件、安装XHand的操作要求，辅助说明安装步骤的重点适配位置。](images/g1-integration/VRYubI3sxo8pE4xa8glcq71znae.png)


1. 拆除原来的末端装置。
2. 使用8颗M4\*8螺丝，将两只XHAND 1与法兰安装。
3. 使用M3\*14螺丝，用于G1转接接口与 XHand 法兰盘结合


#### 接线

XHAND 1的左右手接线按照如下所示与G1进行连接。

> 🚧 **重要注意事项**  
>  请在**接通电源之前**，务必**先完成所有线路连接**。  
>  由于 G1 **不具备电源保护机制**，**在电源开启状态下禁止对手部设备进行热插拔**，否则可能造成设备损坏或安全隐患。

> ⚠️ **供电要求（单手）：**  
> 单手推荐电压范围为 **DC 24V \~ 70V**。请确保所使用的电源模块稳定输出，并具备适当的过压、过流保护能力，以保障 XHand 在各负载工况下的稳定运行。


| 模式 | 示意图 | 线束选择 | 线束示意图 | 控制方式 | 电源 | 通讯 | 备注 |
|-|-|-|-|-|-|-|-|
| 模式1-a |  | 线束1 |  | G1 | G1 | RS485 |  |
| 模式1-b |  | 线束1 |  | G1 | G1 | EthercatCAT | G1的有2个网口，但是能用的只有1个若要同时控制2个XHAND，需要连hub。 |
| 模式2-a |  | 线束1 |  | 外部 PC | G1 | RS485 |  |
| 模式2-b |  | 线束1 |  | 外部 PC | G1 | EthercatCAT |  |
| 模式3-a |  | 线束2 |  | 外部 PC | XHAND1电源适配器 | RS485 |  |
| 模式3-b |  | 线束2 |  | 外部 PC | XHAND1电源适配器 | EthercatCAT |  |


#### 接口说明

以下是XHAND 1和G1的接口说明。

<table><colgroup><col/><col/></colgroup><tbody><tr><td><b>Xhand接口说明</b></td><td><b>G1接口说明</b></td></tr><tr><td><blockquote><p>详见文档中心：<br/><a href="https://www.robotera.com/download.html"><u>https://www.robotera.com/download.html</u></a></p></blockquote><img src="images/g1-integration/MunEbgOZXoQwfYxfQ6BcNE7KnYt.png" alt="图片为Xhand接口说明，展示了接口引脚定义。上方是接口示意图，标注了CONTACT No.1至No.13。下方表格中，RS485接口引脚8对应485_SD_P，9对应485_SD_N；供电接口6为POWER，7为GND；EthercatAT接口引脚4对应RA_N，3对应TA_P，5对应RA_P，2对应TA_N，1对应SHELL1。该"></td><td><blockquote><p>G1接口说明来源：https://support.unitree.com/home/zh/G1_developer/about_G1</p></blockquote><img src="images/g1-integration/NU1ib40s9oYtP9xWjaYcPwaInRf.png" alt="图片展示了G1机器人的电气接口，位于其顶部。图中标注了10个接口，包括VBAT、24V、12V、RJ45、Type-C等，还列出了序号、接口类型、接口简称及接口说明。其中，VBAT为5V/5A电池电源输出，24V为24V/5A电源输出，12V为12V/5A电源输出，RJ45为千兆以太网接口，Type-C支持USB3.0 host、5V/1.5A电源输出等。该图与文档中“Xhand接口说明”部分相关，为软件配置前确认接口牢固并供电正常提供接口信息参考。"></td></tr></tbody></table>


#### 确认接口牢固并供电正常后进行软件配置

✅ 请在开始软件配置前，务必确认所有连接接口已牢固固定，供电稳定且设备通电正常。


## 软件配置与部署

### 模式 1：G1 控制 XHAND 1

> [G1 机载计算机](https://support.unitree.com/home/zh/G1_developer/about_G1)
> 
> 计算平台：Jetson Orin NX
> 
> CPU 架构：Arm® Cortex®-A78AE

控制软件：使用arm版本的SDK

**💻 如您尚未获得该版本 SDK，请联系星动纪元售前工程师获取下载与部署指导文档。**

1. c++ ✅ 支持
2. python ❌ 暂不支持


### 模式 2：外部 PC 控制XHAND 1

控制软件：使用x86版本的SDK 

**💻 如您尚未获得该版本 SDK，请联系星动纪元售前工程师获取下载与部署指导文档。**

1. c++ ✅ 支持
2. python ✅ 支持


## 参考信息

### 🦾【重要】负载能力说明（建议务必阅读）

> ⚠️ **注意事项：**  
> 下述负载能力仅为理论参考值，实际表现将受到**电机性能、关节姿态、PID 参数设定及具体应用场景**等多种因素影响。  
> 在执行高负载任务前，请务必检查并监控机器各部件的状态，确保设备运行稳定，必要时通过逐步调试验证安全性与性能边界。

在我们的实际测试中，G1 在手臂屈肘状态下，能够通过一对XHAND 1 持握**约 2kg 重量**达 **1 分钟左右**。  
 为了保障人形机器人的结构安全与伺服系统稳定性，我们强烈建议您在实际使用中：

- **从轻到重逐步加载测试**，避免瞬间加载过大重量；
- **持续监控电机温度、电流与关节状态**，防止过载；
- 若需长时间举持较重负载，建议间歇操作并避开极限位姿。
