# XHAND1触觉传感器说明文档

<blockquote><p>参考：《Xhand 触觉传感器支持材料》</p></blockquote>

> 👍 效果预览：https://tactile3d-uhjpkez7.manus.space/

## 模组介绍

XHAND1 触觉传感器模组是一款高度集成的三维触觉感知单元，旨在为灵巧手提供精细、全面的触觉信息。通过集成该模组，灵巧手能够感知并响应与环境和物体的物理交互，从而实现更高级的操控智能。

### 主要功能

传感器的核心功能在于实现对触觉信号的实时采样与读取。这使得灵巧手能够在执行接触和操控任务时，获得关于物体表面特征、接触力分布等关键信息。基于这些数据，灵巧手可以更深入地理解其操作环境，并采取更精确、适应性更强的交互策略。无论是精细装配还是人机协作，触觉传感器模组都能显著提升灵巧手的灵活性与智能化水平。


### 工作原理

XHAND1 触觉传感器采用半柔性结构设计,利用霍尔效应进行精确的力分布测量和多维力数据获取。传感器的多层结构包括弹性层和硬质传感层,以实现高精度的力觉信息捕捉。柔性形变层在接触物体后产生形变,进而改变磁性测点位置;刚性传感层负责将磁性测点位置改变激发的信号进行记录,并通过集成算法处理数据。内置的硬件和算法能保障获取的多维力数据最大限度地不受外部杂散磁场、强光等干扰。

> 重要提示: 由于传感器的工作原理基于磁场检测，使用过程中应严格避免传感器直接接触或靠近强磁性材料，以免干扰测量精度或造成永久性损坏。


## 模组规格

XHAND1 使用两种规格的触觉传感器模组，以适应灵巧手不同指节的需求。

| 参数 | T30 (大拇指) | T16 (其他四指) |
|-|-|-|
| 测量输出 | 三轴阵列触觉信号 | 三轴阵列触觉信号 |
| 通信接口 | 8 线 SPI, 时钟频率 5MHz | 8 线 SPI, 时钟频率 5MHz |
| 结构尺寸 (mm) | 30.3 × 35.3 × 15.1 | 16.7 × 27.0 × 13.0 |
| 灵敏度 | 10 LSB/N | 10 LSB/N |
| 工作电压 | 3.3V | 3.3V |
| 最大工作电流 | 300mA | 300mA |
| 工作温度 | 0 \~ 50°C | 0 \~ 50°C |
| 设计使用寿命 | 不低于 300 万次 | 不低于 300 万次 |
| 固件在线升级 | 支持 | 支持 |


## 结构、电气与测点分布

### 尺寸

![图片展示了XHAND1触觉传感器T30和T16的尺寸图。T30尺寸为4.8mm x 13mm x 30.3mm，T16尺寸为3.6mm x 17.6mm x 16.7mm。图中还标注了各边长尺寸，如T30的4 - M1.4垂直3等。此外，图中还呈现了T30和T16的侧面和顶部视图，以及T30的内部结构图。该图与文档中“尺寸”部分上下文对应，直观呈现了传感器的尺寸参数。](images/tactile-sensor/Sth1bWdAXo7poQxO9bMcrrB7n6f.png)

### 电气连接

具体的连接器型号如下表所示。

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td>部位</td><td>T30触觉模组</td><td>T16触觉模组</td></tr><tr><td>板端连接器型号</td><td>DF52-8S-0.8H</td><td>X0600WRS-06-LPV01HF</td></tr><tr><td>线端连接器型号</td><td>DF52-8P-0.8C</td><td>X0600HI-06G-LPHF</td></tr><tr><td>接口定义</td><td><img src="images/tactile-sensor/W1PqbB5YYouEw8xantmcDtKjnKf.png" alt="图片展示了XHAND1触觉传感器T30触觉模组的接口定义。左侧标注箭头方向为输入端，端子规格为8P_0.8mm间距。右侧是8个端子的排列及对应定义，从上至下依次为GND、CS_FPC、CS_M2、CS_M1、MISO、3V3、MOSI、GND、SCLK。该图与文档中“尺寸”部分的接口定义内容相关，直观呈现了触觉模组的端子连接情况。"></td><td><img src="images/tactile-sensor/UkAMbz1EloOn19xIcsycxHRcnjc.png" alt="图片展示了T30触觉模组的线端连接器接口定义。箭头方向为输入端，端子规格为6P_0.6mm间距。接口编号及对应功能分别为：1P为CS，2P为MISO，3P为3V3，4P为MOSI，5P为GND，6P为SCLK。连接器两侧各有一个绿色的GND标识。该图与文档中“尺寸”部分的线端连接器型号内容相关，直观呈现了T30触觉模组线端连接器的接口信息。"></td></tr></tbody></table>

### 测点分布与坐标系统

#### 传感器本体坐标系

为了精确定位每个测点的空间位置，我们在传感器硅胶尾部的底面中心定义了全局坐标系的原点 (0, 0, 0)。T30 和 T16 传感器均包含 120 个 独立的测量点，其3.3.1 传感器本体坐标系在本体坐标系下的三维坐标由 `points.t30.json` 和 `points.t16.json` 文件提供（附件见4.2）。

<table class="grid"><tr><td width="50%" valign="top"><img src="images/tactile-sensor/WuDIbF1qfoULlLxcQGsczkuLnqb.png" alt="T16"><img src="images/tactile-sensor/DmkpbJYvaoA5fUxg8SecJZ6Qnjh.png" alt="图片为触觉传感器点云图 - T16，展示了T16触觉传感器包含的120个独立测量点在三维空间中的分布情况。图中以蓝色点表示各测量点，坐标系原点位于左下角，X轴水平向右，Y轴水平向前，Z轴垂直向上。各点在X、Y、Z轴上的坐标值在图中均有标注，直观呈现了传感器测点在空间中的位置关系，与文档中介绍的传感器测点分布与坐标系统内容相呼应。"></td><td width="50%" valign="top"><img src="images/tactile-sensor/OH1rbbLqModQ18xFHA9c5APNnPg.png" alt="T30"><img src="images/tactile-sensor/So9YbL7xJoSd3jxKqPkcgE28nWh.png" alt="图片为触觉传感器点云图 - T30，展示了T30触觉传感器在传感器本体坐标系下的三维坐标分布。图中以红色点表示120个独立测量点，坐标系原点位于传感器硅胶尾部底面中心。X轴范围为-20至20mm，Y轴范围为0至35mm，Z轴范围为-15至5mm。该图与文档中“传感器本体坐标系”部分内容对应，直观呈现了传感器测点在空间中的位置关系。"></td></tr></table>


#### URDF 模型坐标系

机器人操作系统（ROS）等仿真环境中，通常需要将传感器的坐标与机器人的统一描述格式（URDF）模型对齐。为此，我们提供了经过坐标转换的测点数据，存储在带有 transformed 标签的 JSON 文件中（例如 points.t16.transformed.json）。其坐标原点为link2原点。

<table class="grid"><tr><td width="45%" valign="top"><img src="images/tactile-sensor/DSfxbCyy0oN1X3xkpXaczwu6nle.png" alt="图片展示了经过坐标转换的T16传感器测点数据，坐标原点为link2原点。图中以三维坐标系呈现，x轴为黄色，y轴为蓝色，z轴为绿色，原点处有“Origin”标识。测点以黄色“X”形标识，分布于坐标系中。上方文字标注“Transformed T16 (x'=z+5.35, y'=x, z'=y+15.86)”，表明测点坐标转换公式。该图与文档中介绍URDF模型坐标系时提到的经过坐标转换的测点数据相关，直观呈现了转换后的测点位置。"></td><td width="55%" valign="top"><img src="images/tactile-sensor/UzY1bNC9XoYsXkxAyK8cydWynJe.png" alt="图片展示了经过坐标转换后的T30传感器测点数据，坐标原点为link2原点。图中以三维坐标系呈现，X轴、Y轴、Z轴分别用橙色、蓝色、绿色箭头标识，原点位于坐标系中心。测点以黄色星形标识，分布在X轴0至40、Y轴0至40、Z轴0至20的范围内。图上方标注了坐标转换公式：x'=x、y'=y+16.42、z'=z+9.41，直观呈现了传感器测点在统一坐标系下的位置关系。"></td></tr></table>


## 传感器读写与数据格式

### 读写示例

我们提供基于 Arduino C++ 的封装接口和基于 ESP32 的测试示例，以帮助开发者快速集成和测试传感器。

C++ 驱动库: 

📎 [tactile_sensor_driver.zip](<attachments/tactile-sensor/tactile_sensor_driver.zip>)（0.0 MB）

•ESP32 测试 Demo:  (IDE： VSCode + PlatformIO)

📎 [tactile_sensor_arduino_esp.zip](<attachments/tactile-sensor/tactile_sensor_arduino_esp.zip>)（0.0 MB）


### 点位坐标数据

所有测点坐标数据均以 JSON 格式提供，便于解析和使用。

**文件列表:**

- points.t16.json: T16 传感器本体坐标
- points.t16.transformed.json: T16 传感器 URDF 坐标
- points.t30.json: T30 传感器本体坐标
- points.t30.transformed.json: T30 传感器 URDF 坐标


**JSON 文件格式:**

```JSON
{
  "sensor_model": "T16",
  "measurement_points": [
    { "point": 1, "x": -8.32, "y": 2.23, "z": -4.95 },
    { "point": 2, "x": -8.32, "y": 4.27, "z": -5.11 },
    // ... 其余 118 个点
  ]
}
```

  
**传感器本体坐标**

> 传感器本体坐标系

<table class="grid"><tr><td width="50%" valign="top"><p>📎 [points.t16.json](<attachments/tactile-sensor/points.t16.json>)（0.0 MB）</p></td><td width="50%" valign="top"><p>📎 [points.t30.json](<attachments/tactile-sensor/points.t30.json>)（0.0 MB）</p></td></tr></table>


**URDF 坐标**

> 各自手指的link2坐标系（转轴中心点）

添加触觉点到URDF的方法：[传感器点应用到URDF的说明文档](tactile-points-to-urdf.md)

<table class="grid"><tr><td width="50%" valign="top"><p><b>右手：</b></p>📎 [points_t16_transformed.json](<attachments/tactile-sensor/points_t16_transformed.json>)（0.0 MB）📎 [points_t30_right_hand_transformed.json](<attachments/tactile-sensor/points_t30_right_hand_transformed.json>)（0.0 MB）<p></p></td><td width="50%" valign="top"><img src="images/tactile-sensor/P7USbIHVQog5gnxpD3JcpU0innb.png" alt="这是XHAND1触觉传感器的左手机械结构三维渲染图，主体为深灰底色的机械掌体，掌面带有细密防滑纹理。四根并排的直立手指指尖区域覆盖醒目的红色点阵触觉感应单元，旁侧平放的独立指体指尖则带有蓝色点阵触觉感应单元，该图对应文档中左手触觉传感器的硬件形态说明，直观呈现了该传感器的指部触觉感应区域布局与外观结构特征。"></td></tr></table>


<table class="grid"><tr><td width="50%" valign="top"><p><b>左手：</b></p>📎 [points_t16_transformed.json](<attachments/tactile-sensor/points_t16_transformed.json>)（0.0 MB）📎 [points_t30_left_hand_transformed.json](<attachments/tactile-sensor/points_t30_left_hand_transformed.json>)（0.0 MB）<p></p></td><td width="50%" valign="top"><img src="images/tactile-sensor/QkXAbZdyEou8y2xjzW0cHyYYnWg.png" alt="这张图展示了XHAND1触觉传感器对应的仿真三维模型，置于黑色背景的白色网格参考平面上。模型呈现为仿人手结构，四根直立手指的指尖区域带有醒目的蓝色点阵标识，侧置的拇指指尖则带有红色点阵标识，清晰标示出触觉感知的功能区域，其余主体结构以黑、白配色呈现。该可视化模型直观呈现了XHAND1 URDF模型的外观形态与触觉传感区域的分布特征，方便用户直观了解这款触觉传感器的仿真结构样式。"></td></tr></table>

### **URDF 模型**

为方便在仿真环境中使用，我们提供了彩色的 XHAND1 URDF 模型。

🔗下载链接：[XHAND1_URDF_MH2.25_20261118_MIT.zip](../downloads/XHAND1_URDF_MH2.25_20261118_MIT.zip)（MH2.25 版，2026-11-18，MIT 许可；也可在 GitHub 项目页 [https://github.com/roboterax/xhand1](https://github.com/roboterax/xhand1) 的 Downloads 页面获取）


## 物理与仿真特性

### 分布力空间分辨率

空间分辨率是衡量传感器区分两个相邻接触点能力的关键指标。它由测点之间的平均最近邻距离决定。

| 分辨率指标 | T30 传感器 | T16 传感器 |
|-|-|-|
| 平均最近邻距离 | 2.714 mm | 2.203 mm |
| 最小最近邻距离 | 1.720 mm | 1.396 mm |
| 最大最近邻距离 | 3.436 mm | 2.585 mm |


### 传感器弹性模型

传感器的弹性外层由超弹性材料制成。在进行高精度物理仿真（如有限元分析）时，可采用以下材料模型和参数。

- 应力-应变关系: Mooney-Rivlin 模型
- 模型参数:

  - C1 = -0.03215 MPa
  - C2 = 0.148075 MPa
  - C3 = 0.002175 MPa
- 密度: 1100 kg/m³

![图片展示了Mooney-Rivlin模型下的应力-应变曲线，横轴为工程应变ε，纵轴为Cauchy应力σ（MPa）。图中曲线从原点出发，随应变增加而逐渐上升。图左上角标注了模型参数：C1 = -0.03215 MPa，C2 = 0.14808 MPa，C3 = 0.00217 MPa。该图与文档中“分布力空间分辨率”部分的应力-应变关系内容相关，直观呈现了Mooney-Rivlin模型下的应力变化情况。](images/tactile-sensor/J0ysbO9yHofr3oxohzzcrqpQnWh.png)


### 触觉仿真支持

我们正在积极与主流仿真平台合作，以提供开箱即用的触觉仿真功能。预计将在 NVIDIA Isaac Sim 5.2 版本中正式发布对 XHAND1 触觉传感器的官方支持。


## Q&A

### Q: “urdf模型中的坐标”是对应tip还是link2？

**A:“urdf模型中的坐标”对应的是 link2 的坐标系。**

- 也就是：

  - 食指：`right_hand_index_rota_link2`
  - 拇指：`right_hand_thumb_rota_link2`
  - 其它手指同理。

**以食指为例（T16 用的那一节）**

```XML
<joint name="right_hand_index_rota_joint3" type="fixed">
  <origin xyz="0 0 0.0422482924089424" rpy="0 0 0" />
  <parent link="right_hand_index_rota_link2" />
  <child  link="right_hand_index_rota_tip" />
</joint>
```

- tip 相对于 link2 平移 0.042248 m → 42.248 mm（沿 z 轴）。
- 也就是说：

  - link2 原点 = 指节的关节轴中心
  - tip 原点 = 从 link2 出发，沿着 +Z 方向走 42.25 mm 的位置

  ```Plain Text
  (link2 坐标原点，关节轴中心)
            ●  ← 这是 link2 的原点 (0,0,0)
            |
            |  （沿着 link2 坐标系的 +Z 方向）
            |
            |  42.25 mm
            |
            ●  ← 这里是 tip 的原点 (0,0,0) in tip frame
  ```

### Q: 另外“传感器本体坐标”和“urdf模型中的坐标”的变换关系是怎样的？

**A:“传感器本体坐标” → “urdf模型中的坐标”** 的变换关系是一个固定刚体变换：

- 已经将坐标变换应用到 `transformed` 文件中，因此 transformed 文件本身就是 URDF 模型坐标，无需再次转换。 👉 如果您想在 URDF 模型中直接可视化或使用触觉点云，只需使用 *transformed* JSON 文件即可。

  - `points.t16.json / points.t30.json`：传感器本体坐标系  
  - `points.t16.transformed.xz5p35_yx_zy15p86.json / points.t30.transformed.y16p42_z7p63.json`：转换后的 URDF 模型坐标系

**T16 坐标变换**

变换公式

```Plain Text
x' = z + 5.35
y' = x
z' = y + 15.86
```

 矩阵形式

```Plain Text
T = | 0   0   1   5.35  |
    | 1   0   0   0     |
    | 0   1   0   15.86 |
    | 0   0   0   1     |
```


**T30 坐标变换**

变换公式

```Plain Text
x'=x
y'=y+16.42
z'=z+9.41
```

 矩阵形式

```Plain Text
T = | 1   0   0   0     |
    | 0   1   0   16.42 |
    | 0   0   1   9.41  |
    | 0   0   0   1     |
```
