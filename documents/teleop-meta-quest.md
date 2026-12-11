# Meta Quest V2.0.7

> **Meta**：本文档中出现的“Meta”均为 **Meta Quest 3** 的简称。

## 产品概述

### 产品功能介绍

XHAND 1 Meta 遥操作软件系统是一套用于灵巧手运动控制的软件，可将用户在 **Meta**  中的手部动作实时映射到 **XHAND 1 灵巧手**，实现精准的远程控制。


| 软件名称 | 功能特性 | 功能描述 |
|-|-|-|
| XHAND1 系列 Meta Quest 遥操作软件 | 实时动作映射 | 将用户在 Meta Quest 3中的手部动作实时映射到 XHAND1 灵巧手，实现精准远程控制 |
|  | 单双手模式支持 | 可通过配置文件config.yml中use_hand_a/use_hand_b参数切换模式：仅一个设为true为单手模式，均设为true为双手模式 |
|  | XHAND1 灵巧手适配 | 支持单手或双手硬件配置，需使用 XHAND1 专用电源适配器供电；需在配置文件中填入通过灵巧手上位机 “主页 - 灵巧手信息” 获取的灵巧手 ID |
|  | Ubuntu 电脑适配 | 仅支持 Ubuntu 20.04 / 22.04 / 24.04 LTS 系统；电脑硬件需满足 “CPU ≥ i5-12400、内存 ≥ 8GB、硬盘 ≥ 128GB SSD”；需与 Meta 处于同一 Wi-Fi 局域网 |
|  | Meta Quest 3 适配 | 支持通过手柄操作（Meta logo 键返回 home 界面、B 键实现选中）；<br>需与 Ubuntu 电脑连接同一 Wi-Fi；<br>通过浏览器访问电脑 IPv4 地址（格式：电脑IP:8010）进入遥操作界面 |
|  | RS485（USB）通信 | 默认支持该通信方式，可实现单手或双手控制；<br>需通过 USB 数据线连接灵巧手与 Ubuntu 电脑；<br>通信波特率固定为 3000000 |
|  | EtherCAT（网口）通信 | 默认不支持，需执行脚本bash auto_auth_EtherCAT.sh授权开启；仅支持单只手控制 |
|  | 系统与依赖环境适配 | 依赖 Ubuntu 20.04 / 22.04 / 24.04 LTS 系统；<br>需安装 MiniConda（Conda版本≥25.5.1）与 Python 3.10（建议在 Conda 虚拟环境安装，避免系统冲突）；<br>提供 X86 平台专属依赖清单requirements_x86_64.txt |
|  | 一键环境安装 | 提供脚本auto_install_meta_env.sh，可自动安装 Conda 虚拟环境（默认环境名：xhand_tele_env_310）与 Python 依赖，简化环境配置流程 |
|  | 国内源加速安装 | 支持通过修改pip.conf配置清华 PyPI 源（地址：https://pypi.tuna.tsinghua.edu.cn/simple），解决网络缓慢导致的依赖安装卡顿问题 |
|  | 核心配置文件管理 | 以config.yml（位于主安装包teleop_software_pkg_*.zip解压目录）为核心配置文件，统一管理灵巧手数量、通信方式、授权文件路径、灵巧手 ID 等关键参数 |
|  | 授权文件配置 | 需将售后提供的auth_info.json（授权描述文件）与key.dat（授权签名文件）放入config.yml同级目录；若文件路径不同，需在config.yml中手动配置auth_info_file_path（认证文件路径）与key_file_path（加密密钥文件路径） |
|  | 灵巧手参数配置 | 支持通过灵巧手上位机获取灵巧手 ID 并填入config.yml的hand_a/hand_b模块hand_id字段；<br>支持通过use_rs485参数选择通信方式（true为 RS485 通信，false为 EtherCAT 通信，需先授权） |
|  | 电脑端运行控制 | 支持查看电脑 Wi-Fi 的 IPv4 地址（路径：Wi-Fi 图标→Wi-Fi settings→Details→IPv4 Address，用于 Meta 端连接）；<br>支持激活 Conda 虚拟环境后运行命令python3 receiver_main_demo_meta_quest.py启动软件，显示灵巧手 SN 码即表示电脑端准备就绪；支持通过Ctrl+C停止遥操作进程 |
|  | Meta 端运行控制 | 支持通过手柄操作返回 home 界面与选中功能；<br>支持确认 Wi-Fi 连接后，在浏览器输入 “电脑 IPv4 地址：8010” 进入遥操作网页；<br>支持点击网页右上角 “进入 VR” 启动遥操作（首次使用需允许浏览器权限，显示外骨骼界面即启动成功） |
|  | Meta 原始数据读取 | 提供接口get_orign_data_from_meta_quest()，可获取最新的 Meta 手部动作原始数据，返回格式为字典 |
|  | 灵巧手全量数据读取 | 提供接口get_hand_full_info(hand_i="hand_a", force_update=False)，支持读取指定灵巧手（hand_a/hand_b）的关节位置、扭矩、指尖压力（原始值 / 合力值）、传感器温度（指尖 / 关节 / 掌心板）等数据；force_update设为True时仅读不写，设为False时支持读写同步 |
|  | 灵巧手类型识别 | 提供接口get_hand_type(hand_i="hand_a")，可读取指定灵巧手的左右手属性；返回字典中data字段取值为L（左手）或R（右手）；若hand_i参数无效，自动打印错误信息 |
|  | 灵巧手 SN 码读取 | 提供接口get_serial_number(hand_i="hand_a")，可读取指定灵巧手的序列号（示例：012L3201B1010001）；返回字典包含错误码与 SN 码数据；若hand_i参数无效，自动打印错误信息 |
|  | 数据转换处理 | 提供接口retarget_data_meta_quest(hand_data, is_print=False)，可将 Meta 原始数据（hand_data参数）转换为 XHAND1 灵巧手可识别的目标手势数据；<br>is_print参数可选（默认False），用于控制是否打印转换日志 |
|  | 灵巧手控制数据发送 | 提供接口send_data_xhand(data, control_paras=None, is_print=False)，可将转换后的目标手势数据（data参数）发送至灵巧手，控制其运动；支持单双手模式；<br>control_paras参数可选（默认None），用于自定义双手各关节 PID 控制参数；is_print参数可选（默认False），用于控制是否打印发送日志 |
|  | 指尖传感器重置 | 提供接口reset_all_sensors(hand_i="hand_a")，可重置指定灵巧手的五个指尖传感器；返回字典中code字段取值为200表示重置成功，其他值表示失败；若hand_i参数无效，自动打印错误信息 |
|  | 临时文件管理 | 提供工具函数delete_temp_files(verbose=True)，可自动删除当前目录下匹配jit_tmp*.c、tmp_casadi_compiler_shell*.o、tmp_casadi_compiler_shell*.so模式的临时文件；软件退出时会自动调用该函数；verbose参数可选（默认True），用于控制是否打印文件清理日志 |
|  | 授权管理 | 采用 “一机一码” 授权机制，需使用售后提供的auth_info.json与key.dat验证软件合法使用；软件启动时自动读取授权文件路径并完成验证，授权失效或文件缺失时软件无法正常运行 |


### 支持的通讯协议

RS485（USB）：支持单手或双手控制。

EtherCAT（网口）：仅支持一只手控制。（默认不支持，如需开启，参考 4.2.7 小结）


## 硬件环境

### 硬件环境说明

系统由 **XHAND 1 灵巧手**、**Ubuntu 电脑**、**Meta** 组成，需保证 Meta 与电脑在同一 Wi-Fi 网络下。


### 硬件清单

| 序号 | 设备 | 说明 |
|-|-|-|
| 1 | XHAND 1 灵巧手 | 单手或双手 |
| 2 | Meta Quest 3 | 需与电脑同一 Wi-Fi 网络 |
| 3 | 电脑 | Ubuntu 20.04 / 22.04 / 24.04 LTS  <br/>CPU ≥ i5-12400  <br/>内存 ≥ 8GB  <br/>硬盘 ≥ 128GB SSD |
| 4 | 无线路由器 | 建议独立使用 |

## 软件环境

### 软件环境说明

XHAND1 Meta 遥操作软件运行需要**操作系统、Python 环境、依赖文件和授权文件**共同配合。运行 XHAND1 Meta 遥操作软件需要以下系统与基础环境：

| 序号 | 环境名称 | 版本要求 | 说明 |
|-|-|-|-|
| 1 | **Ubuntu Linux** | 20.04 / 22.04 / 24.04 LTS | 系统平台 |
| 2 | **MiniConda** | Conda Version ≥ 25.5.1 | Python 虚拟环境管理工具 |
| 3 | **Python** | 3.10 | 建议在 Conda 环境中安装，避免与系统冲突 |

### 软件清单

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td>序号</td><td>软件/文件</td><td>用途说明</td><td>注意事项</td></tr><tr><td>1</td><td><b>teleop_software_pkg_*.zip</b></td><td>主安装包，包含程序文件、示例代码和依赖说明</td><td><ul><li>解压后存放授权文件 <code>auth_info.json</code> 和 <code>key.dat</code></li><li>版本需与文档版本一致</li></ul></td></tr><tr><td>2</td><td><b>auth_info.json</b> &amp; <b>key.dat</b></td><td>软件授权文件，用于验证合法使用</td><td><ul><li>由售后提供，一机一码绑定</li><li>必须放入 <code>teleop_software_pkg_*</code> 目录，与 <code>config.yml</code> 同级</li></ul></td></tr></tbody></table>

其中， teleop_software_pkg\_\*.zip 软件包文件详细说明见下表：

 

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td>序号</td><td>文件/文件夹</td><td>备注</td></tr><tr><td>1</td><td><b>auth_info.json</b> &amp; <b>key.dat</b></td><td><ul><li>由售后提供，一机一码绑定</li><li>必须放入 <code>teleop_software_pkg_*</code> 目录，与 <code>config.yml</code> 同级</li></ul></td></tr><tr><td>2</td><td>requirements_x86_64.txt</td><td>X86平台的Python环境依赖库</td></tr><tr><td>3</td><td>xhand_tele_ops-x.y.z-cp310-cp310-linux_x86_64.whl</td><td>遥操作软件server端(x.y.z 为版本号)</td></tr><tr><td>4</td><td>webxr-x.y.z-cp310-cp310-linux_x86_64.whl</td><td>遥操作软件web端(x.y.z 为版本号)</td></tr><tr><td>5</td><td>config.yaml</td><td>配置文件</td></tr><tr><td>6</td><td>receiver_main_demo_meta_quest_teleop.py</td><td>Meta  使用示例代码</td></tr><tr><td>7</td><td>conda_install</td><td>conda 相关依赖文件</td></tr><tr><td>8</td><td>auto_install_meta_env.sh</td><td>Meta 环境的一键安装脚本</td></tr></tbody></table>


## 产品安装步骤

### 硬件连接

使用 **USB 数据线（RS-485 通信）** 将 **XHAND1 灵巧手** 连接至 **Ubuntu 电脑**。

使用 **XHAND 1 专用电源适配器** 为灵巧手供电。

将 **Ubuntu 电脑** 连接到该 Wi-Fi。

将 Meta 连接到相同的 Wi-Fi 网络，确保  Meta  与电脑处于同一局域网内。


![图片展示了XHAND1灵巧手、Meta Quest头戴式显示器、Ubuntu电脑及路由器的连接关系。灵巧手通过USB数据线连接至电脑，电脑连接到路由器，路由器再连接到Wi-Fi，Meta Quest也连接到相同Wi-Fi。这与文档中硬件连接步骤相呼应，直观呈现了各设备的连接方式，确保Meta与电脑处于同一图片和上下文的关系。](images/teleop-meta-quest/FzIDb708LoIKFYx9cfXcinvGn9g.png)


### 软件安装

#### 文件准备

用户从售后获取以下两个文件，下载到 Ubuntu 操作系统用户主目录，进入用户主目录下，查看文件：

- 软件安装包 `teleop_software_pkg_*.zip`
- 授权压缩包 `auth_files_*.zip`

```Bash
user@pc:~$ cd ~
user@pc:~$ ls
teleop_software_pkg_meta_quest_x86_64_v2071.zip
auth_files_0000000001_20250315-110254.zip
```

#### 安装Python环境

1. 解压缩 软件安装包 `teleop_software_pkg_*.zip`，确保目录中有一键安装脚本文件 `auto_install_meta_env.sh`

```Bash
# 解压文件
user@pc:~$ unzip teleop_software_pkg_meta_quest_x86_64_v2071.zip
user@pc:~$ ls teleop_software_pkg
auto_install_meta_env.sh
```

1. 使用一键安装脚本，自动安装 conda, python 环境

```Bash
cd teleop_software_pkg/

# 一键安装，默认创建的 conda 环境名字 xhand_tele_env_310
bash auto_install_meta_env.sh

```

- 注：如果网络很慢，可以使用以下命令 换国内源，可以加快安装速度

```Plain Text
mkdir ~/.pip
vim ~/.pip/pip.conf

[global]
index-url = https://pypi.tuna.tsinghua.edu.cn/simple
trusted-host = pypi.tuna.tsinghua.edu.cn
timeout = 600
```

#### 配置授权文件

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

![图片展示了配置授权文件时，将`auth_info.json`文件放入`config`同级目录或输入其绝对路径的示例代码。代码中用红色框突出显示了两条配置指令，分别为将`auth_info.json`文件放入`config`同级目录的指令，以及输入其绝对路径的指令，示例路径为“/home/robotera/auth_info.json”。该图片与上文配置授权文件路径的内容相关，直观呈现了配置项`auth_info_file_path`的设置方式。](images/teleop-meta-quest/DbsCbpELsoBeGJxzZYDclkoFncg.png)

#### 配置 hand_id

1. 使用灵巧手上位机，连接灵巧手，点击【主页】，查看`灵巧手ID`，如下图

![图片展示了灵巧手上位机主页界面。左侧有“主页”等功能选项，右侧显示右手各手指指尖压力热力图，均为0°C。页面右侧“灵巧手信息”区域中，红框突出显示了灵巧手ID为8。该图片与上文“使用灵巧手上位机，连接灵巧手，点击【主页】，查看‘灵巧手ID’”的内容对应，直观呈现了查看灵巧手ID的操作结果，帮助用户明确如何通过上位机获取灵巧手ID这一关键信息，以便后续将其填入配置文件的相应配置项。](images/teleop-meta-quest/OHPZb1RRIoM4BtxIdkMckvwbnEc.png)

1. 根据使用灵巧手的个数，将`灵巧手ID`，填入配置文件的 `hand_id` 配置项，如下图

![图片展示的是XHAND1系列Meta Quest遥操作软件配置文件config.yml中关于`hand_id`配置项的内容。图中`hand_id`配置项有两处被框出，值均为0。上下文提到需根据使用灵巧手的个数，将从灵巧手上位机获取的`灵巧手ID`，填入配置文件的`hand_id`配置项，此图片即展示了具体配置位置和示例值，辅助用户完成软件安装过程中配置`hand_id`这一步骤。](images/teleop-meta-quest/Huv9bcWQ0okyoCxjPwYcP8GQnNb.png)

#### 其他配置参数修改

- 配置文件位置：config.yml 文件(位于 teleop_software_pkg/ 目录下)
- 单双手开关设置，如果`use_hand_a`与`use_hand_b`只配置一个为`tr``ue`，则为单手模式，如果两个同时为`t``rue`，则为双手模式。
- 如果使用串口通信，则配置`use_rs485`配置为`true`，否则使用 EtherCAT 通信。

  - 当前 EtherCAT 仅支持一只手
- 配置授权文件路径

  - 参考 4.2.3 小结

查看config.yml的完整示例配置，根据实际情况修改config.yml文件。

#### 授权网口EtherCAT

- 默认不支持 网口，如果需要授权使用 一只手 通过 EtherCAT 通信，可以尝试以下脚本

```Bash
bash auto_auth_EtherCAT.sh
```


## **运行**

### 电脑端操作

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td>1</td><td>确认Wi-Fi连接，以及ip地址。<br/>右上角点击<code>Wi-Fi图标</code>，再点击查看已经连接Wi-Fi的<code>Wi-Fi settings</code>。<br/>Details里查看Wi-Fi ip地址<code>IPv4 Address</code>栏内信息为<code>ip</code><code>地址</code>。<code>ip</code><code>地址</code>先记录后续meta连接时需要使用。<br/></td><td><img src="images/teleop-meta-quest/HhdWb48Ogo4swwxkxg8cLfN7nnd" alt="图片展示了XHAND1系列Meta Quest遥操作软件运行时的电脑界面。屏幕右上角有一个下拉菜单，红色箭头指向其中的“Mirroring”选项，表明这是操作中的关键部分。界面左侧还有其他操作选项和信息显示区域。该图片与文档中电脑端操作步骤相关，可能是在说明电脑端软件运行时的某项设置操作，帮助用户了解在电脑上进行遥操作软件运行时的具体界面操作内容。"><img src="images/teleop-meta-quest/H4BnblYRRoH1xfxeBdJcDCPpnXe" alt="图片展示了"></td></tr><tr><td>2</td><td>在桌面打开文件夹<code>teleop_software_pkg</code>（右键文件夹后选择<code>Open in terminal</code>）<br/>发</td><td><img src="images/teleop-meta-quest/X4RibBfbtormirxcNVjci1vWnZd.png" alt="图片展示了Ubuntu桌面环境，背景为紫色几何图案。画面右下角有一个图标，右键点击后弹出菜单，其中“Open in Terminal”选项被红色箭头突出显示。该图片对应文档中“在桌面打开文件夹`teleop_software_pkg`（右键文件夹后选择`Open in terminal`）”的操作步骤，直观呈现了右键菜单中“Open in Terminal”的位置，帮助用户明确操作位置。"></td></tr><tr><td>3</td><td>终端内进行以下操作：<br/>输入 <code>conda activate xhand_tele_env_310 </code>, 然后输入<code>python3 receiver_main_demo_meta_quest.py</code><br/>显示手的SN码后既表示电脑侧准备完毕。<br/>（如果需要停止遥操作，在终端直接<code>ctrl+c</code>即可）</td><td><img src="images/teleop-meta-quest/W920bFzBUoTYTVxixqHcaC42n8c.jpg" alt="图片"><img src="images/teleop-meta-quest/OboVb2VWEoaFK5x9RPfc2Ssanoe.png" alt="图片展示的是在电脑端操作XHAND1系列Meta Quest遥操作软件时，终端显示的运行信息界面。界面上方显示“/bin/bash 80x24”，下方以时间戳记录了软件运行过程中的信息，如SSL证书加载成功、WebRTC /offer端点启用等0、应用配置完成等，还显示了手的SN码“012R3201C0430063”。该图片与文档中电脑端操作步骤对应，直观呈现了电脑侧准备完毕后的运行状态。"></td></tr></tbody></table>

### Meta Quest 端操作

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td>0</td><td>手柄操作 点击 meta logo按钮回到home界面。<br/>B按钮为选中。</td><td><img src="images/teleop-meta-quest/DBXlbqiESoQLtexNlUUcALxfnBb.png" alt="图片展示的是XHAND1系列Meta Quest手柄。手柄主体为白色，前端黑色部分有红色圈出的“8”字标识，以及“B”“A”按钮。该图片位于文档中“手柄操作”步骤的图片位置，对应手柄操作中点击meta logo按钮回到home界面的操作说明，直观呈现了手柄的外观及关键标识，帮助用户明确操作位置。"></td></tr><tr><td>1</td><td>打开设置确保和电脑连接上同一Wi-Fi</td><td><img src="images/teleop-meta-quest/ZD7bbyr8UovNHbxNBVxcegD6njh.png" alt="图片展示了Meta Quest设备的设置界面。图片位于文档中，对应“打开设置确保和电脑连接上同一Wi-Fi”步骤。界面中“Wi-Fi”选项被红色框突出显示，其下方有Wi-Fi名称“wlan0000-1-8g”等信息，旁边有红色箭头指向“wlan0000-1-8g”处。界面右下角有绿色的“+”号按钮，也有红色箭头指向。"></td></tr><tr><td>2</td><td>打开浏览器，输入<code>http</code><code>s</code><code>://</code><code>ip</code><code>地址</code><code>:8010</code>，进入网页。点击进入。<br/>上文中<code>ip</code><code>地址</code>部分，填写上述 电脑端操作 <code>步骤1</code> 确认的<code>ip</code><code>地址</code>。</td><td><img src="images/teleop-meta-quest/R82Rb2GkUoQfzVxUY9ycEAeZnNb.png" alt="图片展示了电脑端浏览器页面中进入VR操作界面的场景。页面左上角显示“Meta Quest”，右上角有“进入”按钮，被红色箭头指向。页面底部有“允许”按钮。该图片对应文档中“电脑端操作”部分，是步骤2“打开浏览器，输入`https://ip地址:8010`，进入网页。点击进入”的操作指引，上文提到的`ip地址`部分需填写步骤1确认的ip地址，此图直观呈现了点击“进入”按钮的操作位置。"></td></tr><tr><td>3</td><td>点击浏览器页面中右上角的 <code>进入VR</code> 进入要操作界面。显示外骨骼后即可以进行遥操作。（首次遥操作quest浏览器会弹出提示，点击<code>允许</code>即可）</td><td><img src="images/teleop-meta-quest/IAMQbLyqBoDxTDxUwbycXZYln3d.jpg" alt="图片展示了Meta Quest头显中的遥操作界面。画面位于文档中“电脑端操作”部分，用于说明点击浏览器页面右上角“进入VR”后进入的要操作界面。画面中显示了外骨骼，手部有橙色球体标记，手指间有白色线条连接，背景为电脑屏幕，画面右上角有“进入VR”的按钮。此图直观呈现了遥操作的视觉效果，与上文操作步骤相呼应。"></td></tr></tbody></table>

## 遥操作库接口

> 遥操作对外提供一个主类 **XHandTeleOps**

### **XHandTeleOps 说明**

### **类说明**

`XHandTeleOps` 类用于管理与灵巧手（XHand）的通信和控制。它通过读取配置文件初始化连接，并提供接口用于获取数据、重定向数据以及发送控制命令。


### **构造函数**

```Python
__init__(self, config_path)
```

**参数**

- `config_path` (str): YAML 配置文件路径

**描述**

- 读取 YAML 配置


### **公共接口**

#### **读取 Meta Quest 原始数据**

```Python
def get_orign_data_from_meta_quest(self)
```

**返回**

- `dict`: 最新的 Meta Quest 数据


#### **调用 retargeting 转换数据**

```Python
def retarget_data_meta_quest(self, hand_data, is_print=False)
```

**参数**

- `hand_d``ata` (dict): 原始数据
- `is_print` (bool, 可选): 是否打印数据，默认为 `False`

**返回**

- `dict`: 经过 retargeting 处理的数据

**描述**

- 处理 Meta Quest 的数据，将其转换为目标手势数据


#### **发送数据控制灵巧手移动**

```Python
def send_data_xhand(self, data, control_paras=None, is_print=False)
```

**参数**

- `data` (dict): 目标手势数据
- `control_paras`: 双手各个关节的PID控制参数，如果取 None,则使用默认参数控制
- `is_print` (bool, 可选): 是否打印数据，默认为 `False`

**描述**

- 发送数据至 XHand 设备，控制其运动
- 支持单手和双手模式


#### **读取 XHand 设备数据**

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


#### **读取 XHand 手类型，区分左右手**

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


#### **读取 XHand 手的 序列号SN码**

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


#### **重置指尖传感器**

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


### **示例**

```Python

# 用户的使用流程： 
#   1. import XHandTeleOps
#   2. 实例化 XHandTeleOps
#   3. 调用相关的方法：
#           1. 从 meta_quest 读取原始数据 get_orign_data_from_meta_quest()
#           2. 调用 retarget_data_meta_quest() 转化数据为最终控制 Xhand 灵巧手的数据
#           3. 调用 send_data_xhand() 发送控制灵巧手移动
#           4. 调用 get_hand_full_info("hand_a") 或者 get_hand_full_info("hand_b") 读取手的位置，力矩等信息

# """以下是 receiver_main 的 demo 测试代码"""


import os
import glob
# 工具函数：用于删除 临时文件
def delete_temp_files(verbose=True):
    """
    删除当前目录下匹配特定模式的临时文件
    """
    # 定义要删除的文件模式
    patterns = [
        'jit_tmp*.c',
        'tmp_casadi_compiler_shell*.o', 
        'tmp_casadi_compiler_shell*.so'
    ]
    
    deleted_files = []
    current_dir = os.getcwd()
    
    for pattern in patterns:
        for file_path in glob.glob(os.path.join(current_dir, pattern)):
            try:
                os.remove(file_path)
                deleted_files.append(file_path)
                if verbose:
                    print(f"已删除: {file_path}")
            except OSError as e:
                if verbose:
                    print(f"删除失败 {file_path}: {e}")
    
    if verbose:
        if deleted_files:
            print(f"\n已成功删除 {len(deleted_files)} 个文件:")
            for f in deleted_files:
                print(f" - {f}")
        else:
            print("没有找到匹配的文件可删除")
    
    return deleted_files


import time
from xhand_tele_ops import XHandTeleOps

if __name__ == "__main__":
    try:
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
            # 从 meta_quest 读取数据
            data = node.get_orign_data_from_meta_quest(is_print=False)
                        
            # 转换数据
            transform_data = node.retarget_data_meta_quest(data, is_print=False)

            # 发送数据
            node.send_data_xhand(transform_data, control_paras=None, is_print=False)

            # # 读取手部数据，示例代码，解除注释可查看手部数据
            # print("\n\n")
            # print("//================================")
            # print("//Read various hand states")
            # print("//================================")
            # # 如果 同时 读写，需要 设置 force_update=False；如果只读不写，需要 设置 force_update=True
            # resp = node.get_hand_full_info("hand_a", force_update=False, is_print=False)
            # if resp and resp["code"] == 200:
            #     result = resp['data']
            #     print(f"关节位置 result['joint_position_dic']: {result['joint_position_dic']}")
            #     # print(f"指尖原始压力 result['raw_pressure_dic']: {result['raw_pressure_dic']}")
            #     print(f"指尖合力值 result['calc_pressure_dic']: {result['calc_pressure_dic']}")
            #     print(f"指尖传感器平均温度值 result['sensor_temperature_dic']: {result['sensor_temperature_dic']}")
            #     print(f"关节驱动板温度 result['temperature_joint_dic']: {result['temperature_joint_dic']}")
            #     print(f"掌心板驱动板温度 result['temperature_tipboard']: {result['temperature_tipboard']}")
            # # resp_b = node.get_hand_full_info("hand_b", is_print=True)
            # # if resp_b and resp_b["code"] == 200:
            # #     result = resp_b['data']
            # #     print(f"关节位置 result['joint_position_dic']: {result['joint_position_dic']}")
            # #     print(f"指尖原始压力 result['raw_pressure_dic']: {result['raw_pressure_dic']}")
            # #     print(f"指尖合力值 result['calc_pressure_dic']: {result['calc_pressure_dic']}")
            # #     print(f"指尖传感器平均温度值 result['sensor_temperature_dic']: {result['sensor_temperature_dic']}")
            # #     print(f"关节驱动板温度 result['temperature_joint_dic']: {result['temperature_joint_dic']}")
            # #     print(f"掌心板驱动板温度 result['temperature_tipboard']: {result['temperature_tipboard']}")

            # # 便于查看 手部读取数据，可添加 延时函数
            # # time.sleep(1)
    except KeyboardInterrupt:
        print("\nCtrl+C received. Shutting down...")
    except Exception as e:
        import traceback
        error_msg = traceback.format_exc()
        print(f"receive main error: {error_msg}")
    finally:
        # 删除 产生的临时文件
        delete_temp_files(verbose=False)
```


## 常见错误分析

参考文档：[XHand FAQ](faq.md)


## 售后技术支持

官网链接：www.robotera.com

技术支持邮箱：support@robotera.com
