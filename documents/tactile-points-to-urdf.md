# 传感器点应用到URDF的说明文档

> 🏖️ 效果预览：https://tactile3d-uhjpkez7.manus.space/

### 概述

<table class="grid"><tr><td width="61%" valign="top"><p>本文档说明如何将JSON格式的传感器测量点数据应用到URDF模型中，实现传感器点的可视化显示。</p></td><td width="39%" valign="top"><img src="images/tactile-points-to-urdf/N8rsbjrNLoFlzyxm6QScPtGenbh.png" alt="图片展示了一只机械手模型，手指部分安装有传感器。每个手指末端有红色的点状传感器，手指中间部分为黑色，手部底部有蓝色和银色的结构。该图片与文档中“传感器点应用到URDF的说明文档”上下文相关，直观呈现了T16传感器安装在手指上的应用场景，帮助理解传感器在机械手上的分布情况。"></td></tr></table>

#### 应用场景

- **T16传感器**：安装在食指、中指、无名指、小指上，每个手指120个测量点
- **T30传感器**：安装在拇指上，120个测量点
- 所有传感器点都相对于各自手指的link2坐标系（转轴中心点）

---

### 快速开始（3步）

#### 步骤1：准备文件

将以下文件放在同一目录：

- `distribute_sensor_points.py` - Python处理脚本

  📎 [distribute_sensor_points.py](<attachments/tactile-points-to-urdf/distribute_sensor_points.py>)（0.0 MB）
- `points.t16.transformed.xz5p35_yx_zy15p86.json` - T16传感器点数据

  📎 [points_t16_transformed.json](<attachments/tactile-points-to-urdf/points_t16_transformed.json>)（0.0 MB）
- `points_t30_transformed.json` - T30传感器点数据

  📎 [points_t30_transformed.json](<attachments/tactile-points-to-urdf/points_t30_transformed.json>)（0.0 MB）
- `xhand_right.urdf` - URDF模型文件🔗下载链接：[XHAND1_URDF_MH2.25_20261118_MIT.zip](../downloads/XHAND1_URDF_MH2.25_20261118_MIT.zip)（MH2.25 版，2026-11-18）

#### 步骤2：运行脚本

打开终端，进入文件所在目录，运行：

```Bash
python3 distribute_sensor_points.py
```

**输出示例**：

```Plaintext
已删除 right_hand_thumb_rota_link2 中的 120 个旧传感器点
已添加 120 个T16点到 right_hand_index_rota_link2 (index)
已添加 120 个T16点到 right_hand_mid_link2 (middle)
已添加 120 个T16点到 right_hand_ring_link2 (ring)
已添加 120 个T16点到 right_hand_pinky_link2 (pinky)
已添加 120 个T30点到 right_hand_thumb_rota_link2 (thumb)
已成功更新 xhand_right.urdf
```

#### 步骤3：使用更新后的URDF

- `xhand_right.urdf` - 可直接用于web URDF加载器（https://gkjohnson.github.io/urdf-loaders/javascript/example/bundle/）
- `urdf/xhand_right.urdf` - 原始文件备份

---

### 工作原理

#### 处理流程

```Plaintext
JSON文件（毫米单位）
    ↓
Python脚本处理
    ├─ 读取JSON数据
    ├─ 坐标转换（毫米→米）
    └─ 创建可视化点
    ↓
URDF文件（米单位，包含传感器点）
```

#### 传感器点分配

| 传感器 | 手指 | 点数 | 颜色 |
|-|-|-|-|
| T16 | 食指、中指、无名指、小指 | 每个120点 | 红色 |
| T30 | 拇指 | 120点 | 蓝色 |

**总计**：600个传感器点（480个T16 + 120个T30）

---

### 修改传感器点文件

编辑 `distribute_sensor_points.py` 文件：

```Python
# 第48-49行，修改文件名
t16_data = load_points('你的T16文件名.json')
t30_data = load_points('你的T30文件名.json')
```

然后重新运行脚本。

---

### JSON文件格式要求

```JSON
{
  "sensor_model": "T30",
  "coordinate_system": "transformed (x'=x, y'=y+16.42, z'=z+9.41)",
  "measurement_points": [
    {
      "point": 1,
      "x": -14.88,
      "y": 19.84,
      "z": -1.34
    }
  ]
}
```

**重要说明**：

- 坐标单位：**毫米（mm）**
- 坐标系统：相对于link2转轴中心点
- 脚本会自动转换为米（URDF标准单位）

---

### 验证结果

#### 检查点数量

```Bash
# T30点数量（应该是120）
grep -c "sensor_point_T30" xhand_right.urdf

# T16点数量（应该是480，4个手指×120）
grep -c "sensor_point_T16" xhand_right.urdf
```

#### 查看第一个点的坐标

```Bash
grep -A 2 "sensor_point_T30_1" xhand_right.urdf | grep "origin"
```

---

### 常见问题

**Q: 如何更新传感器点？**  
A: 替换JSON文件，修改脚本中的文件名，重新运行脚本。

**Q: 坐标单位是什么？**  
A: JSON文件使用毫米，URDF自动转换为米。

**Q: 如何修改点的颜色？**  
A: 编辑 `distribute_sensor_points.py` 中的 `rgba` 值。

**Q: 如何修改点的大小？**  
A: 编辑脚本中的 `sphere.set('radius', '0.001')` 值。
