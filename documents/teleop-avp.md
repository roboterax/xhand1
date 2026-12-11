# AVP v1.1.5

## 1 产品概述

XHAND1 AVP遥操作软件系统是一个用于灵巧手运动控制的软件系统，通过连接头显设备、灵巧手、终端等硬件，实现将人体手腕、手指等肢体动作映射到灵巧手的运动，实现对灵巧手动作的控制。


*声明：当前版本支持两种通讯协议：EtherCAT（RJ45）和RS485(USB)。*

 *EtherCAT（RJ45）:支持对单手的控制。*

  *RS485(USB)：支持对单手或双手的控制。*

## 2 硬件环境

### 2.1 硬件环境说明

XHAND1 AVP遥操作硬件环境包含电脑、XHAND1灵巧手、Apple Vision Pro等设备。XHAND1 AVP遥操作需要将Vision Pro与电脑设置在同一网络下。

### 2.2 硬件需求清单

| 序号 | 硬件设备名称 | 备注 |
|-|-|-|
| 1 | XHAND1灵巧手 |  |
| 2 | Apple Vision Pro |  |
| 3 | 电脑 | 操作系统：Ubuntu20.04  <br/>CPU: Intel i5-12400 及以上  <br/>内存:8GB及以上  <br/>硬盘:128GBSSD及以上 |
| 4 | 无线WIFI路由器 | 可选 |

## 3 软件环境

### 3.1 软件环境说明

 XHAND1 AVP遥操作软件环境包含Linux环境、Python环境、Apple Vision Pro软件环境等。

### 3.2 软件需求清单

| 序号 | 名称 | 备注 |
|-|-|-|
| 1 | Tracking Streamer | 在Apple Vision Pro上下载安装（当前只适配V1.0） |
| 2 | Open Tele Vision | 在Apple Vision Pro上下载安装（可选） |
| 3 | auth_info.json和key.dat | 软件授权文件 |
| 4 | XHAND1遥操作软件安装包teleop_software_pkg\_\*.zip | 版本V1.1.5 |
| 5 | Ubuntu Linux操作系统 | 版本20.04 LTS |
| 6 | MiniConda | Conda 版本25.1.1 |
| 7 | Python | 版本V3.8.10 |
| 8 | Python环境依赖 | 版本在requirement.txt中查看 |

其中， teleop_software_pkg\_\*.zip 软件包文件详细说明见下表：

| 序号 | 名称 | 备注 |
|-|-|-|
| 1 | requirements_x86_64.txt | X86平台的Python环境依赖库 |
| 2 | requirements_aarch64.txt | ARM平台的Python环境依赖库 |
| 3 | xhand_tele_ops-x.y.z-cp38-cp38-linux_x86_64.whl | 遥操作软件(x.y.z 为版本号) |
| 4 | config.yaml | 配置文件 |
| 5 | receiver_main_demo_vision_pro_teleop.py | VisionProTeleop 使用示例代码 |
| 6 | receiver_main_demo_open_tele_vision.py | Open Tele Vision 使用示例代码 |

 

## 4 产品安装步骤

### 4.1 硬件连接

将XHAND1灵巧手的USB线（RS-485通信）连接电脑（RS-485协议使用USB接口，EtherCAT协议使用RJ45接口）。用XHAND1专用电源适配器给灵巧手供电，准备好独享的WIFI，将电脑连接到WIFI，将Vision Pro连接到同一个WIFI，使得Vision Pro与电脑在同一个网络中，硬件连接如下如所示：

![图片展示了XHAND1灵巧手、电脑、Vision Pro及WIFI（或其他网络）的连接关系。XHAND1灵巧手通过RS485和EtherCAT协议与电脑连接，电脑与Vision Pro也通过连接。同时，电脑和Vision Pro均连接到WIFI（或其他网络）。该图与文档中“4.1硬件连接”部分内容对应，直观呈现了硬件连接的布局，帮助用户理解各设备间的连接方式及网络环境要求。](images/teleop-avp/H2KcbcYHkozCYpxVYARcfwlvnMd.png)


### 4.2 软件安装

#### 4.2.1 文件准备

用户从售后获取以下两个文件，下载到 Ubuntu20.04 操作系统用户主目录，进入用户主目录下，查看文件：

- 软件安装包 `teleop_software_pkg_*.zip`
- 授权压缩包 `auth_files_*.zip`

```Bash
user@pc:~$ cd ~
user@pc:~$ ls
teleop_software_pkg_x86_64_20250428_v115.zip
auth_files_0000000001_20250315-110254.zip
```

#### 4.2.2 安装Python环境

1. 解压缩 软件安装包 `teleop_software_pkg_*.zip`，确保目录中有安装包`xhand_tele_ops-*.whl`

```Bash
# 解压文件
user@pc:~$ unzip teleop_software_pkg_x86_64_20250428_v115.zip
user@pc:~$ ls teleop_software_pkg
xhand_tele_ops-1.1.5-cp38-cp38-linux_x86_64.whl
```

1. 安装SDK系统依赖

```Bash
sudo apt install -y libcrypto++-dev
sudo apt install -y nlohmann-json3-dev
```

1. 安装 MiniConda，要求 Conda 版本 25.1.1 以上
2. 按照以下脚本流程，安装python环境

```Bash
# 创建名称为xhand_tele_env的Conda Python虚拟环境：
conda create -n xhand_tele_env python=3.8.10 -y
# 激活环境
conda activate xhand_tele_env

# 安装环境Python环境依赖，命令自动识别 x86 或 arm 平台
pip install -r requirements_$(uname -m).txt
# 安装XHAND1遥操作软件安装包： xhand_tele_ops-*.whl名称以实际拿到的安装包为准，安装包后缀为.whl。
pip install xhand_tele_ops-*.whl
```

#### 4.2.3 配置授权文件

1. 解压压缩 `授权压缩包(auth_files_*.zip)`，确认解压缩后得到以下两个文件

- 授权描述文件 `auth_info.json`
- 授权签名文件 `key.dat`

```Bash
user@pc:~$ unzip auth_files_0000000001_20250315-110254.zip
user@pc:~$ ls
auth_info.json
key.dat

# 默认将 auth_info.json 和 key.dat 移动到 teleop_software_pkg/ 目录里
mv auth_info.json teleop_software_pkg/
mv key.dat  teleop_software_pkg/
```

1. 配置授权文件路径

- 获取 `auth_info.json `文件的绝对路径，配置到文件` teleop_software_pkg/config.yml `中的配置项 `auth_info_file_path`，如下图
- 获取` key.dat `文件的绝对路径，配置到文件` teleop_software_pkg/config.yml `中的配置项`key_file_path` ，如下图
- 如果  `auth_info.json ` 和 ` key.dat ` 默认放到 `config.yaml `文件同级目录，则不需要修改此配置项。

![图片展示了XHAND1 AVP遥操作软件中配置授权文件路径的代码示例。代码中用红色框突出显示了两处关于`auth_info.json`和`key.dat`文件路径的配置项，分别为`auth_info_file_path`和`key_file_path`。获取`auth_info.json`文件的绝对路径，配置到`auth_info_file_path`，获取`key.dat`文件的绝对路径，配置到`key_file_path`。若`auth_info.json`](images/teleop-avp/PCJUbiSgOoOk5lxjhLicXWOXnLe.png)

#### 4.2.4 配置 hand_id

1. 使用灵巧手上位机，连接灵巧手，点击【主页】，查看`灵巧手ID`，如下图

![图片展示的是灵巧手上位机主页界面。左侧导航栏中“主页”选项被红色框突出显示。右侧主界面显示了右手各手指的指尖压力热力图，各手指对应区域以不同颜色呈现压力值。下方有“指尖压力多维合力值”折线图。右侧“灵巧手信息”区域中，“灵巧手ID：0”也被红色框突出显示。该图片与文档中“配置hand_id”步骤相关，用于说明在使用灵巧手上位机查看灵巧手ID时的界面情况。](images/teleop-avp/StOvbpkiwoNbTexpWCfcb15sn9c.png)

1. 根据使用灵巧手的个数，将`灵巧手ID`，填入配置文件的 `hand_id` 配置项，如下图

![图片展示的是配置文件config.yaml的部分，其中关键信息为“hand_id: 0”重复出现两次，分别 自动生成](images/teleop-avp/Ox2gbByXVoVM17xcsk9c7yaonjc.png)

#### 4.2.5 安装Apple Vison Pro 软件环境

使用Apple Vison Pro 软件环境采集视频影像数据，本产品支持Tracking Streamer和Open Tele Vision两种方式进行数据采集。下面以AppleTracking Streamer为例讲解如何使用，Open Tele Vision的使用类似。

打开Apple Vision Pro，在互联网环境下安装Tracking Streamer APP。

![图片展示的是Tracking Streamer应用的界面。左侧是一个蓝色渐变背景的圆形图标，图标内有白色三角形图案。右侧文字显示应用名称“Tracking Streamer”，版本为4.0，开发者为YOUNGHYO PARK，标注为免费应用。该图片与文档中“4.2.4配置hand_id”步骤相关，用于说明在将Vision Pro与电脑设置在同一网络下后，点击Tracking Streamer进入的界面情况，记录该界面中显示的IP地址，后续在配置文件修改完毕后，进入此界面点击Start进行启动，再](images/teleop-avp/HkvRbdLLAoxSzNxfGA1czMiznNc.png)

按照4.1将Vision Pro与电脑设置在同一网络下，点击Tracking Streamer，进入如下图所示界面，找到You’re on IP address [xx.xx.xx.xx]，记录该IP地址，在后续的步骤需要修改程序中的IP地址。

注意：

- 本步骤**不需要**点击Start启动，在配置文件修改完毕后，进入这个界面点击Start进行启动后，再执行电脑上的脚本启动程序。
- 此步骤只是为了记录IP，记录后，可摘下VisionPro，在配置文件参数全部配置完毕，再带上VisionPro，然后点击Start进行启动后，再执行电脑上的脚本启动程序。

![图片展示 addCriterion<qa:image></qa>](images/teleop-avp/Kwd7bBOm4oqbt7x083lcnOEfnbe.png)

#### 4.2.6 查看串口信息

> 如果 软件包版本 >=1.1.5, 可忽略此步骤

使用RS-485（USB)通信接口时，在电脑上查看USB串口信息，并且添加串口权限：

```Bash
# 查看 当前串口号
ls /dev/ | grep ttyUSB

# 添加串口权限
sudo chmod 666 /dev/ttyUSB*
```

若单个串口，输出结果类似如下图：

![图片展示了在电脑上查看USB串口信息的命令执行结果。命令“ls /dev/ | grep ttyUSB 用于查找 /dev 目录下以 ttyUSB 开头的串口设备。结果中，红色部分突出显示了“ttyUSB0”，即第一个USB串口设备。该图片与文档中“使用RS-485（USB)通信接口时，在电脑上查看USB串口信息，并且添加串口权限”的内容相关，用于说明若单个串口，输出结果类似此图，需记录红色部分的串口号名称用于后续配置。](images/teleop-avp/XyWabOmeUodYJ8x7uhmcSzqNn8f.png)

若多个串口，输出结果类似如下图：

![图片展示的是在电脑上查看USB串口信息的命令执行结果。命令为“ls /dev/ | grep ttyUSB，输出结果为“ttyUSB0”和“ttyUSB1”，显示了两个串口名称。该图片与文档中“使用RS-485（USB)通信接口时，在电脑上查看USB串口信息，并且添加串口权限”的内容相关，用于说明若多个串口时，查看USB串口信息的示例，帮助用户记录红色部分的串口号名称，用于后续步骤的配置文件修改。](images/teleop-avp/RwNvb4uZMoOqXDx4x4Ac4axGn5z.png)

记录红色部分的串口号名称，用于修改后面步骤的配置文件。

#### 4.2.7 配置文件修改

- 配置IP，找到config.yml 文件(位于 teleop_software_pkg\_\* 目录下)，修改`avp_ip`为第4.2.2章节记录的IP地址。
- 配置 `scaling_factor` 参数，调整手大小的映射比例，默认取值 `1.2`，可根据自身手大小调整。
- 单双手开关设置，如果`use_hand_a`与`use_hand_b`只配置一个为`tr``ue`，则为单手模式，如果两个同时为`t``rue`，则为双手模式。
- 如果使用串口通信，则配置`use_rs485`配置为`true`，否则使用 EtherCAT 通信。

  - 继续配置：`rs485_serial_port`配置为4.2.3中查看到的串口信息。
- 配置授权文件路径

  - 参考 4.2.3 小结

以下是config.yml的完整示例配置，根据实际情况修改config.yml文件。

![图片展示的是XHAND1 AVP遥操作软件配置文件config.yml的完整示例配置。文件中包含版本信息、手部比例调节、RS-485串口设置、使用手A和手B的配置等。其中，`use_hand_a`和`use_hand_b`均设置为true，`rs485_serial_port`分别指向/dev/ttyUSB0和/dev/ttyUSB1，`rs485_baud_rate`均为3000000。该图片与文档中4.2.7配置文件修改部分对应，用于指导用户根据实际情况修改config.yml文件。](images/teleop-avp/O01Ybm9uJoUJ3KxF25lcxQOlngb.png)

#### 4.2.8 使用 EtherCAT

如果使用 EtherCAT，需要在Conda 环境中添加权限(目前只支持单手)，使用RS-485跳过此步。

```Bash
# 激活conda环境
conda activate xhand_tele_env

# 设置conda解释器中的权限
sudo setcap cap_net_raw+ep $(readlink -f $(which python3))
```

## **5. 运行**

至此，需要带上VisionPro，然后点击“Start”进行启动后，再执行以下的示例代码

#### 5.1 运行 VisionProTeleop 示例代码

```Bash
# 在目录 teleop_software_pkg/ 下
python3 receiver_main_demo_vision_pro_teleop.py
```

#### 5.2 运行 Open Tele Vision 示例代码

使用此示例，需要提前配置好OpenTeleVision项目环境。

```Bash
# 在目录 teleop_software_pkg/ 下
python3 receiver_main_demo_open_tele_vision.py
```

#### 5.3 读取灵巧手数据接口

1. 支持在类 `XHandTeleOps` 中通过 `get_hand_full_info("hand_a")` 或 `get_hand_full_info("hand_b")` 方法读取两只手的 所有数据，包括 位置信息，电流数据，帕悉尼数据，温度数据等。
2. 读取解析灵巧手数据的示例代码，在文件 `receiver_main_demo_open_tele_vision.py` 和 `receiver_main_demo_vision_pro_teleop.py `中，默认开启一只手的数据读取测试，如果需要两只手的数据只需要全部解注释，再重新运行即可，如下图所示：

![图片展示的是`receiver_main_demo_vision_pro_teleop.py`文件中验证demo代码的部分内容。代码中定义了`node`为`XHandTeleOps`对象，通过`node.get_hand_type()`获取灵巧手类型，`node.get_serial_number()`获取灵巧手序列号。循环中调用`node.get_data_from_visionpro()`获取数据，再通过`node.retarget_data()`和`node.send_data_manipulator()`处理数据。最后打印各模块数据，如关节位置、指尖合力、模块温度等。该图片与文档中验证demo代码的上下文对应，直观呈现了代码实现。](images/teleop-avp/OQ8Zbjdhwo4R5fxVBIjc3y05nZe.png)

1. 验证demo代码：此段示例demo读取的是 灵巧手的所有数据，包括关节位置，指尖合力，各个模块的温度等数据，运行程序后，可通过弯曲手指，查看关节位置数据是否有变化。

## 6 遥操作库接口

> 遥操作对外提供一个主类 **XHandTeleOps**

### **XHandTeleOps 说明**

### **1. 类说明**

`XHandTeleOps` 类用于管理与灵巧手（XHand）的通信和控制。它通过读取配置文件初始化连接，并提供接口用于获取数据、重定向数据以及发送控制命令。


### **2. 构造函数**

```Python
__init__(self, config_path)
```

**参数**

- `config_path` (str): YAML 配置文件路径

**描述**

- 读取 YAML 配置
- 自动识别左/右手，初始化设备


### **3. 公共接口**

#### **3.1 读取 VisionProTeleop 原始数据**

```Python
def get_data_from_visionpro(self)
```

**返回**

- `dict`: 最新的 `VisionProTeleop` 数据

**描述**

- 通过 `self.streamer.latest` 获取原始数据


#### **3.2 调用 retargeting 转换数据**

```Python
def retarget_data(self, data, is_print=False)
```

**参数**

- `data` (dict): 原始数据
- `is_print` (bool, 可选): 是否打印数据，默认为 `False`

**返回**

- `dict`: 经过 retargeting 处理的数据

**描述**

- 处理 `VisionProTeleop` 的数据，将其转换为目标手势数据


#### **3.3 发送数据控制灵巧手移动**

```Python
def send_data_xhand(self, data, is_print=False)
```

**参数**

- `data` (dict): 目标手势数据
- `is_print` (bool, 可选): 是否打印数据，默认为 `False`

**描述**

- 发送数据至 XHand 设备，控制其运动
- 支持单手和双手模式


#### **3.4 读取 XHand 设备数据**

```Python
def get_hand_full_info(self, hand_i="hand_a", force_update=False)
```

**参数**

- `hand_i` : 读取哪个手的状态，默认为 `"hand_a"`，目前支持取值两个 `hand_a` 和 `hand_b`
- `force_update` : 如果只是 读手的数据，不会发送 写数据（对应函数 `send_data_xhand()`），则设为 `True`；如果会同时调用 读写，需要设置为 `False`

**返回**

- `dict`: 设备状态数据

**描述**

- 读取指定 XHand 设备的所有数据
- 设备状态信息包括：关节位置信息，扭矩数据，帕悉尼数据，温度数据 等。
- 若 `hand_i` 无效，则打印错误信息


#### **3.5 读取 XHand 手类型，区分左右手**

```Python
def get_hand_type(self, hand_i="hand_a")
```

**参数**

- `hand_i` : 读取哪个手的状态，默认为 `"hand_a"`，目前支持取值两个 `hand_a` 和 `hand_b`

**返回**

- `dict`: 左右手表示

**描述**

- 读取指定 XHand 是左手还是右手
- 返回的 `data` 字段取值若为 `L` 则为左手，若取值为 `R` 则为右手
- 若 `hand_i` 无效，则打印错误信息


#### **3.6 读取 XHand 手的 序列号SN码**

```Python
def get_serial_number(self, hand_i="hand_a")
```

**参数**

- `hand_i` : 指定手，默认为 `"hand_a"`，目前支持取值两个 `hand_a` 和 `hand_b`

**返回**

- `dict`: 返回字段，包括错误码，实际的数据SN码

**描述**

- 读取指定 XHand 的序列号SN码
- 返回的 `data` 字段取值为当前手的SN码，例如 `012L3201B1010001`
- 若 `hand_i` 无效，则打印错误信息


#### **3.7 重置指尖传感器**

```Python
def reset_all_sensors(self, hand_i="hand_a")
```

**参数**

- `hand_i` : 指定手，默认为 `"hand_a"`，目前支持取值两个 `hand_a` 和 `hand_b`

**返回**

- `dict`: 根据 `code` 字段取值，判断是否成功，如果是 `200` 则成功，否则失败

**描述**

- 重置指定手的五个指尖传感器
- 返回的 `code` 字段取值，判断是否成功，如果是 `200` 则成功，否则失败
- 若 `hand_i` 无效，则打印错误信息


### **4. 示例**

```Python
import time
from xhand_tele_ops import XHandTeleOps

if __name__ == "__main__":
    node = XHandTeleOps("config.yaml")

    # 获取 左右手
    resp_ht = node.get_hand_type("hand_a")
    if resp_ht and resp_ht["code"] == 0:
        hand_a_type = resp_ht['data']
        print(f"hand_a_type: {hand_a_type}")

    # 获取 SN 码
    resp_sn = node.get_serial_number("hand_a")
    if resp_sn and resp_sn["code"] == 0:
        hand_a_sn = resp_sn['data']
        print(f"hand_a_sn: {hand_a_sn}")

    # # 重置指尖传感器
    # resp_rs = node.reset_all_sensors("hand_a")
    # if resp_rs and resp_rs["code"] == 200:
    #     print(f"Reset hand_a all sensors successfully")

    while True:
        # 从 versionpro 读数据
        data = node.get_data_from_visionpro()

        # 转换数据，发送数据
        transform_data = node.retarget_data(data)
        node.send_data_xhand(transform_data)

        # 读取手部数据，示例代码
        print("\n\n")
        print("//================================")
        print("//Read various hand states")
        print("//================================")
        # 如果 同时 读写，需要 设置 force_update=False；如果只读不写，需要 设置 force_update=True
        resp = node.get_hand_full_info("hand_a", force_update=False, is_print=False)
        if resp and resp["code"] == 200:
            result = resp['data']
            print(f"关节位置 result['joint_position_dic']: {result['joint_position_dic']}")
            print(f"指尖原始压力 result['raw_pressure_dic']: {result['raw_pressure_dic']}")
            print(f"指尖合力值 result['calc_pressure_dic']: {result['calc_pressure_dic']}")
            print(f"指尖传感器平均温度值 result['sensor_temperature_dic']: {result['sensor_temperature_dic']}")
            print(f"关节驱动板温度 result['temperature_joint_dic']: {result['temperature_joint_dic']}")
            print(f"掌心板驱动板温度 result['temperature_tipboard']: {result['temperature_tipboard']}")
        # resp_b = node.get_hand_full_info("hand_b", is_print=True)
        # if resp_b and resp_b["code"] == 200:
        #     result = resp_b['data']
        #     print(f"关节位置 result['joint_position_dic']: {result['joint_position_dic']}")
        #     print(f"指尖原始压力 result['raw_pressure_dic']: {result['raw_pressure_dic']}")
        #     print(f"指尖合力值 result['calc_pressure_dic']: {result['calc_pressure_dic']}")
        #     print(f"指尖传感器平均温度值 result['sensor_temperature_dic']: {result['sensor_temperature_dic']}")
        #     print(f"关节驱动板温度 result['temperature_joint_dic']: {result['temperature_joint_dic']}")
        #     print(f"掌心板驱动板温度 result['temperature_tipboard']: {result['temperature_tipboard']}")

        # 便于查看 手部读取数据，可添加 延时函数
        # time.sleep(1)
```


## 7 常见错误分析

参考文档：[XHand FAQ](faq.md)


## 8 售后技术支持

官网链接：www.robotera.com

技术支持邮箱：support@robotera.com
