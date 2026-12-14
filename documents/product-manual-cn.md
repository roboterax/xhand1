# XHAND1 产品使用手册

## **零、版本概述** 

| 版本 | 日期 | 修订记录 |
|-|-|-|
| v1.0 | 9.6 | 第一个完整版本 |
| v1.1 | 10.15 | spec更新额定负载 |
| V2.0 | 2024/10/15 |  |
| V3.0 | 2025/12/03 |  |
| V4.0 | 2026/04/29 | 增加CANFD数据链路层、应用层协议内容 |
| V4.1 | 2026/12/10 | 增加 4.2.3 控制模式说明：位置模式与串级（串联）模式的控制结构、默认参数及与 MIT 模式的对应关系 |
| V4.2 | 2026/12/14 | 参数更新：最大电流改为 5A@24V, 120W，新增电源适配器 48V, 3.34A, 180W MAX；食指侧摆改为 -10°\~10°，大拇指关节 0 改为 0°\~105°、关节 1 改为 -40°\~90°，关节角度示意图同步；修正错别字 |


## **一、产品概要**

### **1.1 产品描述**

星动XHAND1是星动纪元自研全直驱仿人五指灵巧手，以其全直驱、快速遥操作、可反驱、强化学习原生设计的方案特性，重新定义了仿人五指灵巧手的行业标准。星动XHAND1配备12个主动自由度，拇指和食指各有3个自由度，其余三指各有2个自由度，支持食指的侧摆动作，能够模拟和复现人手的复杂动作。

星动XHAND1的每个手指都配备了一个高分辨率（超过100点）的触觉阵列传感器，能够提供精确的三维力触觉和温度信息。它能够感知切向力、物体边缘和形状、硬度以及温度，从而与外界环境进行更加精确的交互。同时，星动XHAND1还具备强大的抓握力，单手最大抓握力可达80N，最大负载可达25kg。这使得其能够胜任从精细化操作到重物搬运的多样化任务，适应多种复杂的应用场景。

![这张实拍图直观展示了星动XHAND1灵巧假手与真人手掌的同框对比效果，左侧的XHAND1机械假手以白黑撞色的简约造型呈现，手掌外壳印有醒目的"XHAND"标识，每根手指的关节部位都设置有黑色的传动活动结构，整体形态高度仿真人手，该图用于辅助产品概要内容的展示，清晰体现这款仿生灵巧手的外观设计与真人手掌的尺寸参照关系，直观呈现它贴近人手形态的产品特征。](images/product-manual-cn/GwpYbM0DpoqwcVxWrpWc24oHnrc.png)

### **1.2 产品特点**

- 五指关节全直驱:每个手指关节通过齿轮和电机驱动，实现每个关节的独立的运动控制。
- 高自由度:具有12个主动自由度(DoF)，其中拇指和食指各有3个自由度，其他三指各有2个自由度。支持食指侧摆，拇指具有大范围活动能力，可复现人手的多种高精度抓取操作。
- 高分辨率触觉传感器（可选）:每个手指可配备一个270度环绕指尖的高分辨率(>100点)触觉传感器提供精确的三维力触觉和温度信息;在传统的压力触觉之外可以感知切向力，高空间分辨率能精确感知物体边缘和形状。
- 强大的抓握力：最大抓握力为80N，最大负载（掌心向上）为25 Kg
- 高智能性:搭配机械臂与机器人通过强化学习、模仿学习全链路验证。

### **1.3 软件支持**

- 开发工具包(SDK):XHAND提供标准的Ubuntu系统的C++ 或Python SDK，也提供额外的ROS包。
- 远程遥操作: 免费提供Apple Vision Pro遥操作，收费提供Meta远程操作支持，以及Manus Pro手套。 
- 嵌入式系统开发: 配备标准的上位机评估应用程序，支持客户调试和嵌入式系统研发。


## **三、技术规格**

### **3.1 规格参数**


| 项目 | 参数 |
|-|-|
| 产品型号 | 2L32 (左手)<br>2R32 (右手) |
| 主动自由度 | 12 |
| 重量 | 1.1Kg |
| 尺寸 | 190.36*94*47mm |
| 最小抓握直径 | 16mm |
| 指尖重复定位精度 | ± 0.2mm |
| 指尖力 | 15N |
| 最大抓取重量（掌心向左，垂直抓握5cm直径矿泉水瓶） | 8Kg |
| 工作电压 | 24V-72V |
| 静态电流 | 0.15A @48V, 7W |
| 最大电流 | 5A@24V, 120W |
| 电源适配器 | 48V, 3.34A, 180W MAX |
| 通讯接口 | RS485(USB), EtherCAT |
| 重复开合速度 | ≥2Hz |


### **3.2 尺寸和动力学**

<table class="grid"><tr><td width="59%" valign="top"><img src="images/product-manual-cn/Jk9kbabMaoi95ixVzgEcOh1gnHh.png" alt="这是XHAND1仿生灵巧手的工程尺寸图纸，展示了该灵巧手的多个视角结构与关键外形参数。正视图中标注手掌主体宽度为93.61，手掌底部的安装孔标注为8×φ3.4、另有深度2的φ6沉孔结构，局部放大图标注该部位对应尺寸13、5。侧视图标注该灵巧手总高度为206.38，对应指段长度分别为42.86、55.80，手掌侧部厚度参数为47。局部细节图标注手掌接口部位的外径为φ50.00、内径为φ38.00，直观呈现该产品的结构与尺寸规格，和后续表格内的关节参数形成完整的技术规格说明。"></td><td width="41%" valign="top"><img src="../media/joint-range-cn.png" alt="XHAND1 各关节角度范围：四指 0°~110°，大拇指弯曲 -40°~90° 和 0°~90°，大拇指旋转 0°~105°，食指侧摆 -10°~10°"></td></tr></table>


| 关节/Joints | 角度/Degrees |   | 弧度/Radians |   | 备注/Notes |
|-|-|-|-|-|-|
|  | 小值/Min | 大值/Max | 小值/Min | 大值/Max |  |
| 0 | 0 | 105 | 0 | 1.83 |  |
| 1 | -40 | 90 | -0.70 | 1.57 |  |
| 2 | 0 | 90 | 0 | 1.57 |  |
| 3 | -10 | 10 | -0.175 | 0.175 |  |
| 4 | 0 | 110 | 0 | 1.92 |  |
| 5 | 0 | 110 | 0 | 1.92 |  |
| 6 | 0 | 110 | 0 | 1.92 |  |
| 7 | 0 | 110 | 0 | 1.92 |  |
| 8 | 0 | 110 | 0 | 1.92 |  |
| 9 | 0 | 110 | 0 | 1.92 |  |
| 10 | 0 | 110 | 0 | 1.92 |  |
| 11 | 0 | 110 | 0 | 1.92 |  |


### **3.3 电气接口和通讯**

灵巧手留有一个接口，使用DF62B-13EP-2.2C连接器；引脚定义分别如下（端子正面查看）

![图片展示的是灵巧手使用的DF62B-13EP-2.2C连接器引脚定义图。图中以数字序号标识了1至13的接触点，每个接触点旁标注有“CONTACT No. MARKING”。此外，图中还标注了CAV No.（连接器编号），以及部分接触点的名称，如CONTACT No. 1、CONTACT No. 3、CONTACT No. 7等。该图与文档中介绍灵巧手电气接口和通讯部分的内容相关，直观呈现了接口的引脚定义。](images/product-manual-cn/QEUmb9XDBo4VYex8P1mcChaCnCh.png)

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td vertical-align="middle">接口类型</td><td colspan="2" vertical-align="middle">引脚定义</td></tr><tr><td rowspan="3" vertical-align="middle">RS485</td><td vertical-align="middle">8 </td><td>485_SD_P</td></tr><tr><td vertical-align="middle">9 </td><td>485_SD_N</td></tr><tr><td>10</td><td>GND</td></tr><tr><td rowspan="2" vertical-align="middle">供电接口</td><td vertical-align="middle">6</td><td>POWER</td></tr><tr><td vertical-align="middle">7</td><td>GND</td></tr><tr><td rowspan="5" vertical-align="middle">EtherCAT</td><td vertical-align="middle">4 </td><td>RA_N</td></tr><tr><td vertical-align="middle">3 </td><td>TA_P</td></tr><tr><td vertical-align="middle">5 </td><td>RA_P</td></tr><tr><td vertical-align="middle">2 </td><td>TA_N</td></tr><tr><td vertical-align="middle">1 </td><td>SHELL1</td></tr><tr><td rowspan="3" vertical-align="middle">CANFD<br/>(需要配套线缆及固件)</td><td>11</td><td>FDCAN_L</td></tr><tr><td>12</td><td>FDCAN_H</td></tr><tr><td>13</td><td>FDCAN_T</td></tr></tbody></table>

### **3.4 机械连接**

灵巧手腕部接口通过8个M3螺钉周向固定连接，将灵巧手安装至安装座后，线束可从侧面引出。

![图片展示了灵巧手的结构图，包含灵巧手的正视图、侧视图和俯视图。正视图显示灵巧手的正面，有8个手指，手指末端有指节。侧视图呈现灵巧手的侧面，标注了各部分尺寸，如42.86mm、55.80mm、206.38mm等。俯视图展示了灵巧手的底部，标注了直径为50.00mm和38.00mm的孔径。该图与文档中“3.5摆放要求”部分相关，用于说明灵巧手的摆放要求，避免使用损坏线束。](images/product-manual-cn/LLLhbbKrloCjdDxUvbNc7M4XnTh.png)

### 3.5 摆放要求

为避免损坏线束，请按照如下方式摆放。

不要手背朝下摆放！

![图片展示了灵巧手的摆放要求示例。左侧为灵巧手正面，手背朝上，手指自然下垂，线束从侧面引出；右侧为灵巧手侧面，同样手背朝上，线束也从侧面引出。该图片与文档中“摆放要求”部分对应，直观呈现了正确摆放灵巧手的方式，以避免使用损坏线束。](images/product-manual-cn/C69VbTSFAoZd75xbsmCcd8qknjd.jpg)


## **四、 通讯协议**

### 4**.1** 通信协议概要

上位机与灵巧手使用RS485和EtherCat通信。通信的方式包括实时通信和非实时通信。

实时通信指的是上位机控制手动作的数据通信，整手通讯速率83Hz。其中RS485通讯中的控制指令，下行数据包括所有指关节的控制数据，上行数据包括所有指关节的状态信息和所有指尖传感器的数据，一次交互时间是12ms内完成。在Ethercat通讯中的控制指令使用PDO的通讯方式，每一个PDO数据通讯中下行数据包括1个关节的控制数据，上行数据包括1个关节（同下行数据的关节）的状态数据和1个指尖传感器的数据，一次交互时间是1ms，整手12个关节，总共需要12ms。

非实时通讯指的是上位机读写手参数的数据通信。采用问答的方式通信，上位机发送指令，手解析后回复应答帧。可以通过RS485通道和Ethercat sdo通道进行交互传输。

#### 4.1.1 RS485协议配置

| 起始位 | 字符长度 | 奇偶校验 | 停止位 | 流控 | 字节顺序 | 波特率 |
|-|-|-|-|-|-|-|
| 1 | 8bit | 无 | 1 | 无 | LSB优先 | 3Mbps |

#### 4.1.2 CANFD协议配置

帧格式：CANFD标准帧，CANFD ID 为11bit，其值为灵巧手ID。

通信速率： 仲裁段固定波特率1Mbps ; 数据段波特率默认5Mbps

数据段：CANFD 数据域最大64字节，传输通信协议中的所有数据

通信模式：协议帧整帧长度超过64字节，可分包发送。接收方组包，后根据协议中的CRC16校验字节，校验整帧数据，确保数据准确性。一问一答的机制。

#### 4.1.3 RS485、CANFD和ethercat SDO 帧格式如下：

<table><colgroup><col/><col/><col/><col/><col/><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>名称</td><td colspan="2">帧头<br/>2byte</td><td>源地址<br/>1byte</td><td>目标地址<br/>1byte</td><td>命令字<br/>1byte</td><td colspan="2">长度<br/>2byte</td><td>数据<br/>Nbyte</td><td colspan="2">CRC校验<br/>2byte</td></tr><tr><td>值</td><td>0x55</td><td>0xAA</td><td>0~255</td><td>0~255</td><td>0~255</td><td>L</td><td>H</td><td></td><td>L</td><td>H</td></tr></tbody></table>

系统中每一个节点都有一个ID，ID不重复且保持不变。0xFF为广播ID

源地址：数据帧的发出方

目的地址：数据帧的接收方，

长度：为数据段的长度

CRC校验：从帧头到数据段所有字节的校验，使用CRC16做校验，如下代码：

```C++
static const uint16_t crc16tab[256]= {
    0x0000,0x1021,0x2042,0x3063,0x4084,0x50a5,0x60c6,0x70e7,
    0x8108,0x9129,0xa14a,0xb16b,0xc18c,0xd1ad,0xe1ce,0xf1ef,
    0x1231,0x0210,0x3273,0x2252,0x52b5,0x4294,0x72f7,0x62d6,
    0x9339,0x8318,0xb37b,0xa35a,0xd3bd,0xc39c,0xf3ff,0xe3de,
    0x2462,0x3443,0x0420,0x1401,0x64e6,0x74c7,0x44a4,0x5485,
    0xa56a,0xb54b,0x8528,0x9509,0xe5ee,0xf5cf,0xc5ac,0xd58d,
    0x3653,0x2672,0x1611,0x0630,0x76d7,0x66f6,0x5695,0x46b4,
    0xb75b,0xa77a,0x9719,0x8738,0xf7df,0xe7fe,0xd79d,0xc7bc,
    0x48c4,0x58e5,0x6886,0x78a7,0x0840,0x1861,0x2802,0x3823,
    0xc9cc,0xd9ed,0xe98e,0xf9af,0x8948,0x9969,0xa90a,0xb92b,
    0x5af5,0x4ad4,0x7ab7,0x6a96,0x1a71,0x0a50,0x3a33,0x2a12,
    0xdbfd,0xcbdc,0xfbbf,0xeb9e,0x9b79,0x8b58,0xbb3b,0xab1a,
    0x6ca6,0x7c87,0x4ce4,0x5cc5,0x2c22,0x3c03,0x0c60,0x1c41,
    0xedae,0xfd8f,0xcdec,0xddcd,0xad2a,0xbd0b,0x8d68,0x9d49,
    0x7e97,0x6eb6,0x5ed5,0x4ef4,0x3e13,0x2e32,0x1e51,0x0e70,
    0xff9f,0xefbe,0xdfdd,0xcffc,0xbf1b,0xaf3a,0x9f59,0x8f78,
    0x9188,0x81a9,0xb1ca,0xa1eb,0xd10c,0xc12d,0xf14e,0xe16f,
    0x1080,0x00a1,0x30c2,0x20e3,0x5004,0x4025,0x7046,0x6067,
    0x83b9,0x9398,0xa3fb,0xb3da,0xc33d,0xd31c,0xe37f,0xf35e,
    0x02b1,0x1290,0x22f3,0x32d2,0x4235,0x5214,0x6277,0x7256,
    0xb5ea,0xa5cb,0x95a8,0x8589,0xf56e,0xe54f,0xd52c,0xc50d,
    0x34e2,0x24c3,0x14a0,0x0481,0x7466,0x6447,0x5424,0x4405,
    0xa7db,0xb7fa,0x8799,0x97b8,0xe75f,0xf77e,0xc71d,0xd73c,
    0x26d3,0x36f2,0x0691,0x16b0,0x6657,0x7676,0x4615,0x5634,
    0xd94c,0xc96d,0xf90e,0xe92f,0x99c8,0x89e9,0xb98a,0xa9ab,
    0x5844,0x4865,0x7806,0x6827,0x18c0,0x08e1,0x3882,0x28a3,
    0xcb7d,0xdb5c,0xeb3f,0xfb1e,0x8bf9,0x9bd8,0xabbb,0xbb9a,
    0x4a75,0x5a54,0x6a37,0x7a16,0x0af1,0x1ad0,0x2ab3,0x3a92,
    0xfd2e,0xed0f,0xdd6c,0xcd4d,0xbdaa,0xad8b,0x9de8,0x8dc9,
    0x7c26,0x6c07,0x5c64,0x4c45,0x3ca2,0x2c83,0x1ce0,0x0cc1,
    0xef1f,0xff3e,0xcf5d,0xdf7c,0xaf9b,0xbfba,0x8fd9,0x9ff8,
    0x6e17,0x7e36,0x4e55,0x5e74,0x2e93,0x3eb2,0x0ed1,0x1ef0
};

uint16_t crc16(const char *buf, int len) {
    int counter;
    uint16_t crc = 0;
    for (counter = 0; counter < len; counter++)
            crc = (crc<<8) ^ crc16tab[((crc>>8) ^ *buf++)&0x00FF];
    return crc;
}
```

#### 4.1.4 ID制定

整手ID默认为0，同一系统中接入多个手，需要将整手ID设置为不同的值。

手由1个通信板单元（负责数据传输）、12个指关节单元（负责抓握动作）和5个指尖压力传感器组成。每一个单元都有不同的ID作为通信的唯一标识。

上位机ID：固定值0xFE。

通信板ID：将整手ID的最高位值1作为通信板ID（即：整手ID | 0x80）。整手ID是存储在通信板中的。

指关节和压力传感器ID：

| 名称 | ID | 名称 | ID | 名称 | ID | 名称 | ID | 名称 | ID |
|-|-|-|-|-|-|-|-|-|-|
| 大拇指偏摆 | 0 | 食指偏摆 | 3 | 中指1关节 | 6 | 无名指1关节 | 8 | 小指1关节 | 10 |
| 大拇指1关节 | 1 | 食指1关节 | 4 | 中指2关节 | 7 | 无名指2关节 | 9 | 小指2关节 | 11 |
| 大拇指2关节 | 2 | 食指2关节 | 5 |  |  |  |  |  |  |
| 大拇指传感器 | 0x11 | 食指传感器 | 0x12 | 中指传感器 | 0x13 | 无名指传感器 | 0x14 | 小指传感器 | 0x15 |

### 4.2 实时通讯（控制手动作）

#### 4.2.1 EtherCAT PDO协议

 PDO 用于传输周期性数据（周期1ms），实时的数据更新，分为接收PDO（RxPDO）和发送PDO（TxPDO)

以下是PDO的数据表，需2字节对齐

<table><colgroup><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>方向</td><td>对象</td><td>数据</td><td>类型</td><td>名称</td></tr><tr><td rowspan="18">RxPDO</td><td rowspan="18">index: 0x6001<br/>Subindex: 0</td><td>Cur_id</td><td>uint8_t</td><td>指关节ID</td></tr><tr><td>sensor_id</td><td>uint8_t</td><td>指尖压力传感器ID</td></tr><tr><td>Current_pos</td><td>float</td><td>指关节当前位置，弧度</td></tr><tr><td>Cur_torq</td><td>uint16_t</td><td>指关节实时力矩（电流）</td></tr><tr><td>raw_position</td><td>uint16_t</td><td>高12bit存储原始位置(0~4096), 低4bit存储control_mode 高位在前低位在后 </td></tr><tr><td>temperature</td><td>uint16_t</td><td>高8bit存储掌板温度 低8bit存储关节板温度</td></tr><tr><td>commboard_err</td><td>uint16_t</td><td>通信板错误码 </td></tr><tr><td>jonitboard_err</td><td>uint16_t</td><td>关节板错误码</td></tr><tr><td>tipboard_err</td><td>uint16_t</td><td>指尖板错误码</td></tr><tr><td>default5</td><td>uint16_t</td><td>保留值</td></tr><tr><td>default6</td><td>uint16_t</td><td>保留值</td></tr><tr><td>default7</td><td>uint16_t</td><td>保留值</td></tr><tr><td>FX </td><td>int8_t</td><td>指尖传感器x方向的合力值</td></tr><tr><td>FY</td><td>int8_t</td><td>指尖传感器y方向的合力值</td></tr><tr><td>FZ</td><td>uint8_t</td><td>指尖传感器z方向的合力值</td></tr><tr><td>forces[3*120]</td><td>uint8_t[3*120]</td><td>指尖传感器120个阵列点的 x、y、z方向的力值</td></tr><tr><td>temp[20]</td><td>uint8_t[20]</td><td>指尖传感器20个温度点的温度值</td></tr><tr><td>tempture</td><td>uint8_t</td><td>指尖传感器温度合值</td></tr><tr><td rowspan="11">TxPDO</td><td rowspan="11">index: 0x7001<br/>Subindex: 0</td><td>id</td><td>uint16_t</td><td>指关节ID</td></tr><tr><td>kp</td><td>int16_t</td><td>比例增益参数</td></tr><tr><td>ki</td><td>int16_t</td><td>积分系数</td></tr><tr><td>kd</td><td>int16_t</td><td>微分增益参数</td></tr><tr><td>position</td><td>float</td><td>目标位置</td></tr><tr><td>tor_max</td><td>uint16_t</td><td>指关节力矩上限</td></tr><tr><td>mode</td><td>uint16_t</td><td>指关节运动模式：（默认为3）<br/>1：并联模式<br/>2：串级模式<br/>3：位置模式（详见 4.2.3 控制模式说明）</td></tr><tr><td>res0</td><td>uint16_t</td><td>保留值</td></tr><tr><td>res1</td><td>uint16_t</td><td>保留值</td></tr><tr><td>res2</td><td>uint16_t</td><td>保留值</td></tr><tr><td>res3</td><td>uint16_t</td><td>保留值</td></tr></tbody></table>

#### 4.2.2 RS485、CANFD实时控制协议

 实时传输，周期12ms ，上位机发送指关节期望参数，手返回当前实时位置和力矩  ，命令字：0x02

上位机发送到手的指令帧：

<table><colgroup><col/><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td colspan="2">帧字节</td><td>长度</td><td>数值</td><td>说明</td><td>类型</td><td></td></tr><tr><td colspan="2">帧头</td><td>2B</td><td>0x55AA</td><td>帧头</td><td>uint16_t</td><td></td></tr><tr><td colspan="2">源ID</td><td>1B</td><td>上位机ID</td><td>源ID</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">目的ID</td><td>1B</td><td>手ID | 0x80</td><td>目的ID</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">命令字</td><td>1B</td><td>0x02</td><td>命令字</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">数据段长度</td><td>2B</td><td></td><td>数据段长度</td><td>uint16_t</td><td></td></tr><tr><td rowspan="14" vertical-align="middle">数据段<br/>(24*12=288B)</td><td rowspan="11" vertical-align="middle">指关节0期望参数<br/>(24B)</td><td>2B</td><td></td><td>指关节id</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>kp比例增益参数</td><td>int16_t</td><td></td></tr><tr><td>2B</td><td></td><td>ki 积分系数</td><td>int16_t</td><td></td></tr><tr><td>2B</td><td></td><td>kd 微分增益参数</td><td>int16_t</td><td></td></tr><tr><td>4B</td><td></td><td>position 期望位置 （单位：弧度）</td><td>float</td><td></td></tr><tr><td>2B</td><td></td><td>力矩上限</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>指关节运动模式：（默认为3）<br/>1：并联模式<br/>2：串级模式<br/>3：位置模式（详见 4.2.3 控制模式说明）</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>res0 保留</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>res1 保留</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>res2 保留</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>res3 保留</td><td>uint16_t</td><td></td></tr><tr><td>指关节1期望参数(24B)</td><td colspan="5">同指关节0</td></tr><tr><td>...</td><td colspan="5">...</td></tr><tr><td>指关节11期望参数(24B)</td><td colspan="5">同指关节0</td></tr><tr><td colspan="2">CRC</td><td>2B</td><td></td><td>从帧头到数据段所有字节的CRC</td><td>uint16_t</td><td></td></tr></tbody></table>

手回复上位机的回复帧：

<table><colgroup><col/><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td colspan="2">帧字节</td><td>长度</td><td>数值</td><td>说明</td><td>类型</td><td></td></tr><tr><td colspan="2">帧头</td><td>2B</td><td>0x55AA</td><td>帧头</td><td>uint16_t</td><td></td></tr><tr><td colspan="2">源ID</td><td>1B</td><td>手ID | 0x80</td><td>源ID</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">目的ID</td><td>1B</td><td>上位机ID</td><td>目的ID</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">命令字</td><td>1B</td><td>0x02</td><td>命令字</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">数据段长度</td><td>2B</td><td></td><td>数据段长度</td><td>uint16_t</td><td></td></tr><tr><td rowspan="23" vertical-align="middle">数据段<br/>(24*12+384*5=2208B)</td><td rowspan="12" vertical-align="middle">指关节0当前状态<br/>(24B)</td><td>1B</td><td></td><td>指关节id</td><td>uint8_t</td><td></td></tr><tr><td>1B</td><td></td><td>Sensor id</td><td>uint8_t</td><td></td></tr><tr><td>4B</td><td></td><td>当前位置 （单位：弧度）</td><td>float</td><td></td></tr><tr><td>2B</td><td></td><td>当前力矩</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>原始位置、控制模式</td><td>uint16_t</td><td>/* 高12bit存储原始位置(0~4096), 低4bit存储control_mode 高位在前低位在后 */</td></tr><tr><td>2B</td><td></td><td>温度</td><td>uint16_t</td><td> 高8bit存储掌板温度 低8bit存储关节板温度</td></tr><tr><td>2B</td><td></td><td>通讯板错误码</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>关节板错误码</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>指尖板错误码</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>default5</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>default6</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>default7</td><td>uint16_t</td><td></td></tr><tr><td>指关节1当前状态(24B)</td><td colspan="5">同指关节0</td></tr><tr><td>...</td><td colspan="5">...</td></tr><tr><td>指关节11当前状态(24B)</td><td colspan="5">同指关节0</td></tr><tr><td rowspan="6" vertical-align="middle">指尖传感器0x11数据<br/>(384B)</td><td>1B</td><td></td><td>FX x方向的合力值</td><td>int8_t</td><td></td></tr><tr><td>1B</td><td></td><td>FY y方向的合力值</td><td>int8_t</td><td></td></tr><tr><td>1B</td><td></td><td>FZ z方向的合力值</td><td>uint8_t</td><td></td></tr><tr><td>3*120B</td><td></td><td>120个阵列点的 x、y、z方向的力值</td><td>uint8_t</td><td></td></tr><tr><td>20B</td><td></td><td>20个温度点的温度值</td><td>uint8_t</td><td></td></tr><tr><td>1B</td><td></td><td>温度合值</td><td>uint8_t</td><td></td></tr><tr><td>...</td><td colspan="5">...</td></tr><tr><td>指尖传感器0x15数据(384B)</td><td colspan="5">同 指尖传感器0x11数据</td></tr><tr><td colspan="2">CRC</td><td>2B</td><td></td><td>从帧头到数据段所有字节的CRC</td><td>uint16_t</td><td></td></tr></tbody></table>

#### 4.2.3 控制模式说明

XHAND1 对外交付提供位置模式和串级（串联）模式两种控制模式，协议字段中的模式编号对应关系如下。

| 模式编号 | 模式名称 | 控制结构 | 前馈力矩 | 说明 |
|-|-|-|-|-|
| 1 | 并联模式 | — | — | 底层模式，对外交付不提供 |
| 2 | 串级（串联）模式 | 位置环 + 电流闭环 | 支持 | 高速工况下力矩刚度稳定，控制效果更贴近 MIT 模式 |
| 3 | 位置模式（默认） | 定点 PD 位置环，输出直接作为 PWM | 不支持 | 默认参数下可近似视为仅含 Kp 项的 MIT 模式 |

**位置模式**

- 位置环为定点 PD 控制，出厂默认 Kp = 100、Kd = 0。
- 位置环输出经低通滤波后直接作为 PWM 占空比，不经过电流环。
- 积分项上限固定为 0，协议中的 Ki 字段不参与计算，下发无效。
- 不支持力矩前馈。
- 低速且 PWM 未饱和时，输出力矩大致随位置误差变化，可近似为不带阻尼、不带前馈的弹簧；高速时反电动势会降低同一位置误差对应的电流，PWM 饱和后该比例关系不再保持，力矩刚度随之改变。
- 因此默认参数下的位置模式可以近似为仅含 Kp 项的 MIT 模式，正常工况下与 MIT 控制效果接近。

**串级（串联）模式**

- 在位置环基础上增加电流闭环，支持前馈力矩。
- 可避免位置环在高速下产生力矩刚度偏差的情况，高速往复时的力矩一致性更好，控制效果可更贴近 MIT 控制模式。

**补充说明**

- 前馈力矩由单独的前馈模式提供，当前版本未开放；位置模式不支持前馈。
- 运控侧通用做法是根据位置偏差计算实际要控制的力矩，整机模组提供的 MIT 控制模式中前馈项同样赋零，因此位置模式在多数工况下可等效为简化的 MIT 模式。


### 4.3 非实时传输协议

#### 4.3.1 EtherCat SDO 用于传输非周期性数据

对象子字典 index : 0x8001

    subindex：  0x01     sdo读取索引， 长度：256Byte

    subindex：  0x02     sdo写入索引， 长度：4096+128Byte

传输数据兼容RS485协议，即（1.通信协议概要）中的帧格式。

#### 4.3.2 错误码上传  命令字： 0x00

手发送到上位机的回复帧：

| 帧字节 | 长度 | 数值 | 说明 | 类型 |  |
|-|-|-|-|-|-|
| 帧头 | 2B | 0x55AA | 帧头 | uint16_t |  |
| 源ID | 1B |  | 源ID | uint8_t |  |
| 目的ID | 1B | 上位机ID | 目的ID | uint8_t |  |
| 命令字 | 1B | 0x00 | 命令字 | uint8_t |  |
| 数据段长度 | 2B | 2 | 数据段长度 | uint16_t |  |
| 数据段 | 2B |  | 错误码 | uint16_t |  |
| CRC | 2B |  | 从帧头到数据段所有字节的CRC | uint16_t |  |

##### **错误码定义：**

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td vertical-align="middle"><b>错误码名称</b></td><td vertical-align="middle"><b>定义</b></td><td vertical-align="middle"><b>错误码解释</b></td><td>应对措施</td></tr><tr><td>ERROR_ID</td><td>300</td><td>通信ID错误码，与本地ID不匹配</td><td>请检查上位机下发的数据中的目的ID字节</td></tr><tr><td>ERROR_CMD</td><td>301</td><td>通信CMD错误，不存在的CMD</td><td>请检查上位机下发的数据中的指令字节</td></tr><tr><td>ERROR_COMMUNICATION</td><td>302</td><td>通信错误，协议异常或校验不通过</td><td>请检查上位机下发的数据中的帧头字节</td></tr><tr><td>ERROR_DATA_LEN</td><td>              303  </td><td>数据段长度错误</td><td>请检查上位机下发的实时数据中的关节期望数据的长度</td></tr><tr><td>ERROR_BOOT_CMD</td><td>306</td><td>运行在boot中CMD错误，不存在的CMD</td><td>在boot模式下，请检查上位机下发了除升级指令的其他指令</td></tr><tr><td>ERROR_CRC_ERROR</td><td>              307</td><td>通信数据CRC错误</td><td>请检查上位机下发的数据中的crc校验字节</td></tr><tr><td>ERROR_DEVICE_DISCONNECT</td><td>              308</td><td>关节或传感器板断连</td><td>请检查上位机下发的数据中的crc校验字节</td></tr><tr><td colspan="4">关节板错误码：</td></tr><tr><td>ERROR_PARAM_INIT</td><td>101</td><td>flash参数初始化失败</td><td>需重新烧录固件</td></tr><tr><td>ERROR_TEMP_PROCTCED</td><td>103</td><td>关节板过温，超过安全温度限制</td><td>需断电冷却</td></tr><tr><td>ERROR_MOTION_MODE</td><td>104</td><td>收到错误的运行模式</td><td>断电重启</td></tr><tr><td>ERROR_PARAM_OUTOF_RANGE</td><td>105</td><td>控制参数超过允许范围</td><td>检查下发的控制参数数值范围</td></tr><tr><td>ERROR_NOFLASHPARAM</td><td>106</td><td>Flash参数读异常，不存在预设参数</td><td>需重新烧录参数</td></tr><tr><td>ERROR_COMMUNICATION</td><td>107</td><td>通信断连（实际由通信板检测并上报）</td><td>通信线断联，需检查通信线缆</td></tr><tr><td>ERROR_CMD</td><td>108</td><td>通信CMD错误，收到不存在的CMD</td><td>请检查上位机下发的数据中的指令字节</td></tr><tr><td>ERROR_POSITION_RAW</td><td>109</td><td>读取的位置信号原始电压不在正常范围内</td><td>位置传感器损坏，需更换位置传感器</td></tr><tr><td>ERROR_CURRENT_PROCTED</td><td>110</td><td>电流超过设定阈值，触发过流警告（超过500ms）</td><td>电流过流，需检查关节是否卡死</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td colspan="4">传感器板（指尖）错误码：</td></tr><tr><td>ERROR_READ_TOTAL_FORCE</td><td>200</td><td>传感器读取合力失败</td><td>检查传感器线缆，或传感器损坏</td></tr><tr><td>ERROR_READ_FORCES</td><td>201</td><td>传感器读取分布力失败</td><td>检查传感器线缆，或传感器损坏</td></tr><tr><td>ERROR_READ_TEMP</td><td>202</td><td>传感器读取温度失败</td><td>检查传感器线缆，或传感器损坏</td></tr><tr><td>ERROR_CALIBRIATE</td><td>              203</td><td>传感器校准失败</td><td>检查传感器线缆，或传感器损坏</td></tr><tr><td>ERROR_CMD</td><td>205</td><td>通信CMD错误，不存在的CMD</td><td>请检查上位机下发的数据中的指令字节</td></tr><tr><td>ERROR_COMMUNICATION</td><td>207</td><td>通信断连（实际由通信板检测并上报）</td><td>检查传感器转接板线缆</td></tr></tbody></table>

#### 4.3.3 用户参数写入flash  命令字： 0x05

上位机发送到手的指令帧：

| 帧字节 | 长度 | 数值 | 说明 | 类型 |  |
|-|-|-|-|-|-|
| 帧头 | 2B | 0x55AA | 帧头 | uint16_t |  |
| 源ID | 1B | 上位机ID | 源ID | uint8_t |  |
| 目的ID | 1B | 手ID \| 0x80 | 目的ID | uint8_t |  |
| 命令字 | 1B | 0x05 | 命令字 | uint8_t |  |
| 数据段长度 | 2B | 0 | 数据段长度 | uint16_t |  |
| 数据段 | 0B | 无 |  |  |  |
| CRC | 2B |  | 从帧头到数据段所有字节的CRC | uint16_t |  |

手发送到上位机的回复帧：

| 帧字节 | 长度 | 数值 | 说明 | 类型 |  |
|-|-|-|-|-|-|
| 帧头 | 2B | 0x55AA | 帧头 | uint16_t |  |
| 源ID | 1B | 手ID \| 0x80 | 源ID | uint8_t |  |
| 目的ID | 1B | 上位机ID | 目的ID | uint8_t |  |
| 命令字 | 1B | 0x05 | 命令字 | uint8_t |  |
| 数据段长度 | 2B | 2 | 数据段长度 | uint16_t |  |
| 数据段 | 2B |  | 0x0010  成功  <br/>0x0000 失败 | uint16_t |  |
| CRC | 2B |  | 从帧头到数据段所有字节的CRC | uint16_t |  |

#### 4.3.4 指尖传感器清零  命令字： 0x12

上位机发送到手的指令帧：

| 帧字节 | 长度 | 数值 | 说明 | 类型 |  |
|-|-|-|-|-|-|
| 帧头 | 2B | 0x55AA | 帧头 | uint16_t |  |
| 源ID | 1B | 上位机ID | 源ID | uint8_t |  |
| 目的ID | 1B | 指尖传感器ID | 目的ID | uint8_t |  |
| 命令字 | 1B | 0x12 | 命令字 | uint8_t |  |
| 数据段长度 | 2B |  | 数据段长度 | uint16_t |  |
| 数据段 | 0B | 无 |  |  |  |
| CRC | 2B |  | 从帧头到数据段所有字节的CRC | uint16_t |  |

手发送到上位机的回复帧：

| 帧字节 | 长度 | 数值 | 说明 | 类型 |  |
|-|-|-|-|-|-|
| 帧头 | 2B | 0x55AA | 帧头 | uint16_t |  |
| 源ID | 1B | 指尖传感器ID | 源ID | uint8_t |  |
| 目的ID | 1B | 上位机ID | 目的ID | uint8_t |  |
| 命令字 | 1B | 0x12 | 命令字 | uint8_t |  |
| 数据段长度 | 2B | 0 | 数据段长度 | uint16_t |  |
| 数据段 | 0B | 无 |  |  |  |
| CRC | 2B |  | 从帧头到数据段所有字节的CRC | uint16_t |  |

#### 4.3.5 获取版本号 命令字： 0x13

上位机发送到手的指令帧：

| 帧字节 | 长度 | 数值 | 说明 | 类型 |  |
|-|-|-|-|-|-|
| 帧头 | 2B | 0x55AA | 帧头 | uint16_t |  |
| 源ID | 1B | 上位机ID | 源ID | uint8_t |  |
| 目的ID | 1B |  | 目的ID | uint8_t |  |
| 命令字 | 1B | 0x13 | 命令字 | uint8_t |  |
| 数据段长度 | 2B |  | 数据段长度 | uint16_t |  |
| 数据段 | 0B | 无 |  |  |  |
| CRC | 2B |  | 从帧头到数据段所有字节的CRC | uint16_t |  |

手发送到上位机的回复帧：

| 帧字节 | 长度 | 数值 | 说明 | 类型 |  |
|-|-|-|-|-|-|
| 帧头 | 2B | 0x55AA | 帧头 | uint16_t |  |
| 源ID | 1B |  | 源ID | uint8_t |  |
| 目的ID | 1B | 上位机ID | 目的ID | uint8_t |  |
| 命令字 | 1B | 0x13 | 命令字 | uint8_t |  |
| 数据段长度 | 2B | 8 | 数据段长度 | uint16_t |  |
| 数据段 | 8B |  | 前4字节表示软件版本号  <br/>后4字节表示硬件版本号  <br/>软、硬件版本号具体表示方法：  <br/>其中24\~31bit表示 major_ver  <br/>16\~23bit 表示 minor_ver  <br/>0\~15bit 表示 release_ver  <br/>版本号：major_ver.minor_ver.release_ver |  |  |
| CRC | 2B |  | 从帧头到数据段所有字节的CRC | uint16_t |  |

#### 4.3.6 固件复位重启  命令字： 0x14

上位机发送到手的指令帧：

| 帧字节 | 长度 | 数值 | 说明 | 类型 |  |
|-|-|-|-|-|-|
| 帧头 | 2B | 0x55AA | 帧头 | uint16_t |  |
| 源ID | 1B | 上位机ID | 源ID | uint8_t |  |
| 目的ID | 1B |  | 目的ID | uint8_t |  |
| 命令字 | 1B | 0x14 | 命令字 | uint8_t |  |
| 数据段长度 | 2B |  | 数据段长度 | uint16_t |  |
| 数据段 | 0B | 无 |  |  |  |
| CRC | 2B |  | 从帧头到数据段所有字节的CRC | uint16_t |  |

下位机固件复位，无回复

#### 4.3.7 读寄存器  命令字： 0x15

上位机发送到手的指令帧：

<table><colgroup><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>帧字节</td><td>长度</td><td>数值</td><td>说明</td><td>类型</td><td></td></tr><tr><td>帧头</td><td>2B</td><td>0x55AA</td><td>帧头</td><td>uint16_t</td><td></td></tr><tr><td>源ID</td><td>1B</td><td>上位机ID</td><td>源ID</td><td>uint8_t</td><td></td></tr><tr><td>目的ID</td><td>1B</td><td>手ID | 0x80</td><td>目的ID</td><td>uint8_t</td><td></td></tr><tr><td>命令字</td><td>1B</td><td>0x15</td><td>命令字</td><td>uint8_t</td><td></td></tr><tr><td>数据段长度</td><td>2B</td><td></td><td>数据段长度</td><td>uint16_t</td><td></td></tr><tr><td rowspan="2">数据段</td><td rowspan="2">4B</td><td></td><td>Index  起始寄存器索引</td><td>uint16_t</td><td></td></tr><tr><td></td><td>lengh  寄存器长度</td><td>uint16_t</td><td></td></tr><tr><td>CRC</td><td>2B</td><td></td><td>从帧头到数据段所有字节的CRC</td><td>uint16_t</td><td></td></tr></tbody></table>

手发送到上位机的回复帧：

<table><colgroup><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>帧字节</td><td>长度</td><td>数值</td><td>说明</td><td>类型</td><td></td></tr><tr><td>帧头</td><td>2B</td><td>0x55AA</td><td>帧头</td><td>uint16_t</td><td></td></tr><tr><td>源ID</td><td>1B</td><td>手ID | 0x80</td><td>源ID</td><td>uint8_t</td><td></td></tr><tr><td>目的ID</td><td>1B</td><td>上位机ID</td><td>目的ID</td><td>uint8_t</td><td></td></tr><tr><td>命令字</td><td>1B</td><td>0x15</td><td>命令字</td><td>uint8_t</td><td></td></tr><tr><td>数据段长度</td><td>2B</td><td>8</td><td>数据段长度</td><td>uint16_t</td><td></td></tr><tr><td rowspan="2">数据段</td><td rowspan="2">nB</td><td></td><td>Index  起始寄存器索引</td><td>uint16_t</td><td></td></tr><tr><td></td><td>data  寄存器数据</td><td>uint8_t[]</td><td></td></tr><tr><td>CRC</td><td>2B</td><td></td><td>从帧头到数据段所有字节的CRC</td><td>uint16_t</td><td></td></tr></tbody></table>

#### 4.3.8 写寄存器  命令字： 0x16

**写寄存器后，需要使用 “用户参数写入flash  命令字： 0x05” 指令，才能存储到flash中，否则重启后又回到写入前的数据。**

上位机发送到手的指令帧：

<table><colgroup><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>帧字节</td><td>长度</td><td>数值</td><td>说明</td><td>类型</td><td></td></tr><tr><td>帧头</td><td>2B</td><td>0x55AA</td><td>帧头</td><td>uint16_t</td><td></td></tr><tr><td>源ID</td><td>1B</td><td>上位机ID</td><td>源ID</td><td>uint8_t</td><td></td></tr><tr><td>目的ID</td><td>1B</td><td>手ID | 0x80</td><td>目的ID</td><td>uint8_t</td><td></td></tr><tr><td>命令字</td><td>1B</td><td>0x16</td><td>命令字</td><td>uint8_t</td><td></td></tr><tr><td>数据段长度</td><td>2B</td><td></td><td>数据段长度</td><td>uint16_t</td><td></td></tr><tr><td rowspan="2">数据段</td><td rowspan="2">nB</td><td></td><td>Index  起始寄存器索引</td><td>uint16_t</td><td></td></tr><tr><td></td><td>data  寄存器数据</td><td>uint8_t[]</td><td></td></tr><tr><td>CRC</td><td>2B</td><td></td><td>从帧头到数据段所有字节的CRC</td><td>uint16_t</td><td></td></tr></tbody></table>

手发送到上位机的回复帧：

| 帧字节 | 长度 | 数值 | 说明 | 类型 |  |
|-|-|-|-|-|-|
| 帧头 | 2B | 0x55AA | 帧头 | uint16_t |  |
| 源ID | 1B | 手ID \| 0x80 | 源ID | uint8_t |  |
| 目的ID | 1B | 上位机ID | 目的ID | uint8_t |  |
| 命令字 | 1B | 0x16 | 命令字 | uint8_t |  |
| 数据段长度 | 2B | 8 | 数据段长度 | uint16_t |  |
| 数据段 | 2B |  | 0x0010  成功  <br/>0x0000 失败 | uint16_t |  |
| CRC | 2B |  | 从帧头到数据段所有字节的CRC | uint16_t |  |

##### 寄存器列表如下：

| register（byte） | 内容 | 属性 | 备注 |
|-|-|-|-|
| 0\~19 | reserved |  |  |
| 20 | 左手 or 右手 | 只读 | 左手：‘L’ 或 ‘l’    右手：‘R’或 ‘r’ |
| 21\~52 | SN | 只读 |  |
| 53 | 手ID | 读写 |  |
| 54\~85 | 手名字 | 读写 |  |
| 86\~205 | 校准参数 | 读写 | typedef struct {  <br/>    int16_t position_stretching[12];  <br/>    int16_t position_closing[12];  <br/>    int16_t position_zero[12];  <br/>    int16_t position_init[12];  <br/>    int8_t  angle_stretching[12];  <br/>    int8_t  angle_closing[12];  <br/>}\_\_attribute\_\_((packed))  HandParam_t; |
| 206\~255 | reserved |  |  |


## **五、法律声明**

1.本产品手册及其介绍我司（北京星动纪元科技股份有限公司）产品的文字、图形、照片等作品和配套软件作品，其著作权归我司所有。未经我司许可，任何单位或个人不得行使该著作权，具体包括但不限于，不得行使下列行为：

（1）发表、登记、复制、传播、发行本产品手册或者其中的文字、图形、照片、软件；

（2）故意删除或改变本产品手册的内容、版式设计；

（3）知道或者应当知道本产品手册的内容、版式设计未经许可被删除或改变，仍然向公众提供。

2.本产品手册中未公开的产品实施细节和经营信息属于我司（北京星动纪元科技股份有限公司）的商业秘密，未经我司许可，任何单位或个人不得实施侵犯我司前述商业秘密的行为。

（1）以盗窃、贿赂、欺诈、胁迫、电子侵入或者其他不正当手段获取我司的上述商业秘密；

（2）披露、使用或者允许他人使用以前项手段获取的我司的上述商业秘密；

（3）违反保密义务或者违反我司有关保守商业秘密的要求，披露、使用或者允许他人使用其所掌握的我司的上述商业秘密；

（4）教唆、引诱、帮助他人违反保密义务或者违反我司有关保守商业秘密的要求，获取、披露、使用或者允许他人使用我司的上述商业秘密；

（5）明知或者应知我司的员工、前员工或者其他单位、个人实施（1）-（4）所列违法行为，仍获取、披露、使用或者允许他人使用我司的上述商业秘密。
