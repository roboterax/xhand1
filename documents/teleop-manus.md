# MANUS V1.2.4.4

## 1 产品概述 

XHAND1 Manus 遥操作软件系统是一个用于灵巧手运动控制的软件系统，通过连接动捕手套、灵巧手等硬件，实现将人体手指等肢体动作映射到灵巧手的运动，实现对灵巧手动作的控制。


*声明：当前版本支持两种通讯协议：EtherCAT（RJ45）和RS485(USB)。*

 *EtherCAT（RJ45）:支持对单手的控制。*

  *RS485(USB)：支持对单手或双手的控制。*


## 2 硬件环境

### 2.1 硬件环境说明

XHAND1 Manus 遥操作硬件环境包含电脑、XHAND1 灵巧手、Manus Pro 手套等设备。


### 2.2 硬件需求清单

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td>序号</td><td>硬件设备名称</td><td>备注</td></tr><tr><td>1</td><td>XHAND1 灵巧手</td><td></td></tr><tr><td>2</td><td>Manus Pro 手套包</td><td>包含 Manus Pro 手套、密钥、接收器</td></tr><tr><td vertical-align="middle">3</td><td vertical-align="middle">两台电脑</td><td><ol><li seq="1">一台电脑装 Windows 操作系统；</li><li>一台电脑装 Ubuntu 操作系统：Ubuntu20.04，Ubuntu22.04<p>CPU: Intel i5-12400 及以上</p><p>内存:8GB及以上</p><p>硬盘:128GBSSD及以上</p></li></ol></td></tr><tr><td></td><td></td><td></td></tr></tbody></table>


## 3 软件环境 

### 3.1 软件环境说明

 XHAND1 Manus 遥操作软件环境包含 Linux 环境、Windows 环境（仅初次使用）、Python 环境、Manus Core 安装软件安装环境等。


### 3.2 软件需求清单

| 序号 | 名称 | 备注 |
|-|-|-|
| 1 | auth_info.json和key.dat | 软件授权文件 |
| 2 | XHAND1遥操作软件安装包teleop_software_pkg\_\*.zip | 版本V1.2.4.4 |
| 3 | Ubuntu Linux操作系统 | 版本20.04 LTS，Ubuntu22.04 |
| 4 | MiniConda | Conda 版本25.5.0 |
| 5 | Python | 版本V3.8.10 |
| 6 | Python环境依赖 | 版本在requirement.txt中查看 |
| 7 | LeftMetaglovePro.mcal和RightMetaglovePro.mcal | 左右手的标定文件（需要使用者自己生成,名字不能更改） |

其中， teleop_software_pkg\_\*.zip 软件包文件详细说明见下表：

| 序号 | 名称 | 备注 |
|-|-|-|
| 1 | ManusSDK | Manus SDK Server的依赖文件夹 |
| 2 | requirements_x86_64.txt | x86_64平台的Python环境依赖库 |
| 3 | xhand_tele_ops-x.y.z-cp38-cp38-linux_x86_64.whl | 遥操作软件(x.y.z 为版本号) |
| 4 | config.yaml | 遥操作配置文件 |
| 5 | receiver_main_demo_manus_pro.py | Manus 使用示例代码 |
| 6 | manus-sdk-x86_64-49500-v3.0.4 | Manus SDK Server |
| 7 | LeftMetaglovePro.mcal | 左手的标定文件（需要使用者自己生成） |
| 8 | RightMetaglovePro.mcal | 右手的标定文件（需要使用者自己生成） |


## 4 Manus 手套佩戴正确演示

1. 手指尖与手套对齐

![图片展示了佩戴Manus手套时，手指尖与手套对齐的状态。画面中可以看到一只戴着手套的手，手套由深色和浅色部分组成，手指尖部分贴合良好。此图位于“Manus手套佩戴正确演示”内容中，对应“手指尖与手套对齐”这一步骤说明，直观呈现了该步骤中手套佩戴的正确形态，帮助使用者明确在佩戴Manus手套时，应确保手指尖与手套准确对齐，为后续正确使用手套提供基础。](images/teleop-manus/BdMQbSMs2og6DEx3LFLcDJ2anug.jpg)


1. 绑紧

![图片展示了XHAND1 MANUS PRO遥操作软件产品中Manus手套佩戴正确演示的场景。画面中一只手戴着灰色手套，手套上有白色圆点，手背处有黑色带子，带子上有白色数字标识。该图片与上下文紧密相关，直观呈现了手套佩戴后的外观，辅助说明了手指尖与手套对齐、绑紧等佩戴步骤，帮助用户正确佩戴手套，确保后续遥操作的准确性。](images/teleop-manus/HvxHbZdL6oVXHdxhzLScOU1Bndc.jpg)


## 5 Manus 初始步骤（单人仅需在初次使用时操作一次校准动作，若精准校准，后续无需重复）

### 5.1 Manus 手套校准说明

为确保 Manus 传感器与用户手部结构的高精度匹配，系统在正式启用遥操作前需进行一次自校准流程。该校准操作针对个体差异设计，一旦完成，即可长期适用，无需重复执行。


### 5.2 Manus 手套校准硬件连接

将 Manus 密钥连接电脑（Windows 环境），将 Manus 接收器连接电脑（Windows 环境），如所示：

![图片展示了Manus手套硬件连接示意图。Manus密钥通过USB连接到电脑（Windows环境），Manus接收器也通过USB连接到电脑，Manus手套（人手佩戴）连接在接收器上。该图与文档中“5.2 Manus手套校准硬件连接”部分内容对应，直观呈现了将Manus密钥、接收器连接电脑，以及Manus手套连接接收器的操作步骤，帮助用户清晰了解硬件连接关系。](images/teleop-manus/GoTnbzuUmoyHryxuNgBcNKkUnef.png)


### 5.3 Manus 手套校准软件操作

按照第 4 章正确佩戴完 Manus 手套，硬件连接后，在 Windows 电脑下执行以下步骤以完成 Manus 手套的初始校准及获取到校准文件。

1. 在 Windows 电脑上下载并打开 Manus Core 软件；

访问Manus Knowledge Center下载对应校准软件：https://docs.manus-meta.com/3.0.0/Resources/

![图片展示的是Manus Core v3.0.0软件的用户添加界面。界面背景为黑色，上方显示软件名称及版本号。中间有“Welcome”字样，提示用户选择用户名，下方有“Please choose a username.”的输入框，以及“Or choose an existing available user”选项，下方有“None”选项。该图片与文档中在Windows电脑上下载并打开Manus Core软件的步骤相关，是打开软件后进行用户添加操作的界面展示。](images/teleop-manus/GSYbbb69Lo3u7xxzUy3cCOFwn8b.png)

![图片展示的是XHAND1 MANUS PRO遥操作软件中进行校准操作时的界面。界面顶部显示“Calibration”及“WST”标识，中间以白色字体呈现“你想要校准什么？”的问题。下方有三个选项卡，分别为“Gloves”（手套）、“Trackers”（追踪器）和“Both”（两者），其中“Gloves”选项被红色框线突出显示。该图片与上下文关系紧密，是校准操作中选择校准对象的界面，用户需根据实际需求选择相应的校准类型。](images/teleop-manus/S9bBblDEzoMFccx9T9vc7qMQnKb.png)


1. 打开手套，未连接状态下显示黄灯，将手套侧面的开关移动至中间；

![图片展示的是XHAND1 MANUS PRO手套佩戴状态。画面中手套佩戴在人手上，手套侧面有一个开关，开关处于中间位置。手套上还贴有黄色标签，标签上有黑色文字。手套下方垫着一本打开的笔记本，笔记本上写有“请不要打开此文件”。图片与上下文的关系是，在介绍手套佩戴正确演示时，此图直观呈现了手套佩戴及开关位置，辅助说明手套未连接状态下的外观情况。](images/teleop-manus/Vjiybh3Q9o2mnoxlhdycciywngh.jpg)

1. 等待手套上显示蓝灯且常亮，且 Manus Core 界面显示已连接，如下所示：

![图片展示的是Manus Core软件界面中连接硬件的提示窗口。窗口标题为“Connecting Hardware”，提示用户确保手套已佩戴且处于配对模式。窗口中央有绿色手套图标，下方文字显示“Looking for another connection”。窗口底部有两个按钮，分别是绿色的“Connect”和蓝色的“Skip”。该图片与文档中“等待手套上显示蓝灯且常亮，且Manus Core界面显示已连接”的内容相关，是连接硬件成功后的提示界面。](images/teleop-manus/Ln7dbWFT6o4WtdxSf9kcvHLRnEb.png)

1. 跟随 Manus core 步骤进行校准；

![图片展示的是Manus Core软件界面中的校准提示窗口。窗口背景为黑色，上方显示“Calibration”字样，中间文字为“Let's calibrate the right glove. If you haven't already, put on your glove and get ready.”，下方有一个绿色的“Start Calibrating”按钮。该图片与上下文关系紧密，上下文提到在完成手套佩戴正确演示后，需跟随Manus core步骤进行校准，此图正是校准开始前的提示界面，提示用户准备校准右手手套。](images/teleop-manus/KO0IbBVmuo74mIxo8ZucVOOOnDd.png)

![图片展示的是Manus Core软件进行校准的界面。界面背景为黑色，上方显示“Calibration”字样，中间有提示“Place your hand on a horizontal non-metal surface”，并说明“Point your thumb outwards and close your fingers”，下方有一个绿色的“Ready”按钮，按钮下方有一个带有网格的灰色手掌图标，图标下方有数字“1”。该图片与上下文关系紧密，是进行手套校准操作步骤中的一个环节，指导用户在非金属水平面上放置手并准备进行校准。](images/teleop-manus/II1AbjXbjo5ORLx8FPqc9bernKe.png)

![图片展示的是Manus Core软件中的校准界面。界面背景为黑色，上方显示“Calibration”及序号“1”。中间文字提示“Make a fist”，并说明“Lift up your hand and make a fist. Rest your thumb on its side”，下方有一个手的图标，图标内有数字“2”。该图片与文档中“跟随Manus core步骤进行校准”内容对应，是校准步骤中的一个操作指导画面。](images/teleop-manus/HY3CboGJKoJ6pbxzTHDcPdDtnyh.png)

![图片展示的是Manus Core软件中的校准界面。界面背景为黑色，上方显示“Calibration”字样，中间有提示“Open and close your fingers continually”，并说明用指尖反复触碰手掌底部。下方有一个绿色的圆形指示器，内有手势图标，底部有数字“3”。该图片与文档中“跟随Manus core步骤进行校准”内容对应，是校准过程中用户需按照指示操作的手势提示画面。](images/teleop-manus/KRBpboY9Foaal1xjW6Uc8btznkg.png)

![图片展示的是Manus Core软件界面中的校准步骤。画面中央弹出“Calibration”窗口，提示“Touch your knuckles with your thumb”，并说明“Move your thumb to the base of your little finger and extend it outwards repeatedly”，下方有手势示例图。该图片与文档中“跟随Manus core步骤进行校准”内容对应，是校准过程中的一环，指导用户进行拇指触碰小指基部并向外伸展的动作。](images/teleop-manus/PuGabjPC3ownnIxF74RcXAken5e.png)

![图片展示的是Manus Core软件界面，左侧显示一个3D手模型，手处于张开状态。右侧界面中，Profiles栏下有Gloves选项，其下有L和R标识的手套信息，如L手的RMS为0.014，R手的RMS为0.018等。该图片与文档中“跟随Manus core步骤进行校准”内容相关，可能是校准过程中软件显示的手套状态界面，用于辅助用户了解校准情况。](images/teleop-manus/C7H1b7gdPoBirxxzFj6cinoEnld.png)

1. 完成后，保存校准文件至 U 盘；

![图片展示的是Manus Core软件界面，左侧显示一个3D手模型，右侧为Profile settings栏。该栏中“Gloves”部分显示“Right Glove”为“MANUS MetaGlove Pro”，且有“Load”和“Save”按钮。界面右下角有绿色进度条。该图片与文档中“将U盘中的校准文件转移至Ubuntu电脑用户主目录”步骤相关，可能是用于说明在完成校准后，将校准文件保存至U盘时的软件界面参考。](images/teleop-manus/JirCbb1fCoplaKxhtYCcsLIinnf.png)

1. 将 U 盘中的较准文件转移至 Ubuntu 电脑用户主目录。


## **6 安装运行** 

### 6.1 Manus 手套运行硬件连接

将 Manus 密钥连接电脑（Ubuntu 环境），将 Manus 接收器连接电脑（Ubuntu 环境），如所示：

![图片展示了Manus手套运行硬件连接示意图。左侧为Manus手套（人手佩戴），中间上方是Manus密钥，下方是Manus接收器，右侧是电脑（Ubuntu环境）。Manus密钥和电脑通过USB连接，Manus接收器也通过USB与电脑连接。该图与文档中“6.1 Manus手套运行硬件连接”部分内容对应，直观呈现了将Manus密钥、接收器连接电脑的操作要求。](images/teleop-manus/ZZ63bzla0oObPOx8bWxcjaMNnSe.png)


### 6.2 文件准备

1. 用户从售后获取以下两个文件，下载到 Ubuntu20.04 操作系统用户主目录，进入用户主目录下，查看文件：

- 软件安装包： `teleop_software_pkg_*.zip`
- 授权压缩包： `auth_files_*.zip`
- 左右手的标定文件（不能改名字）：` LeftMetaglovePro.mcal `和 `RightMetaglovePro.mcal`

```Bash
user@pc:~$ cd ~
user@pc:~$ ls
teleop_software_pkg_manus_pro_x86_64_v1244.zip
auth_files_0000000001_20250315-110254.zip
LeftMetaglovePro.mcal
RightMetaglovePro.mcal
```

1. 解压缩 软件安装包 `teleop_software_pkg_*.zip`，得到文件夹 `teleop_software_pkg`，将 授权文件 和 标定文件 移到 目录`teleop_software_pkg`。

```Bash
# 解压文件
user@pc:~$ unzip teleop_software_pkg_manus_pro_x86_64_v1244.zip
user@pc:~$ unzip auth_files_0000000001_20250315-110254.zip -d auth_files
user@pc:~$ mv auth_files/* teleop_software_pkg/
user@pc:~$ mv LeftMetaglovePro.mcal teleop_software_pkg/
user@pc:~$ mv RightMetaglovePro.mcal teleop_software_pkg/
```

1. 确保文件夹 `teleop_software_pkg` 下有以下文件：

```Plain Text
user@pc:~$ cd teleop_software_pkg/ && ls
auth_info.json
key.dat
LeftMetaglovePro.mcal
RightMetaglovePro.mcal
config.yaml
xhand_tele_ops-1.2.4.3-cp38-cp38-linux_x86_64.whl
manus-sdk-x86_64-49500-v3.0.4
ManusSDK
requirements_x86_64.txt
receiver_main_demo_manus_pro.py
```

### 6.3 安装软件环境

1. 安装灵巧手 SDK 系统依赖

```Bash
sudo apt update && sudo apt install -y \
    libcurl4-openssl-dev \
    libssl-dev \
    nlohmann-json3-dev
```

1. 安装 Manus SDK 系统依赖

```Bash
sudo apt-get update && sudo apt-get install -y build-essential git libtool libzmq3-dev libusb-1.0-0-dev zlib1g-dev libudev-dev gdb libncurses5-dev && sudo apt-get clean
```

1. 安装 MiniConda，要求版本 Conda 版本 25.5.0 以上

📎 `miniconda_25.sh`（152.1 MB，文件过大未随仓库提供）

```Plain Text
# 安装 miniconda 命令参考
bash conda_install/miniconda_25.sh -b -p $HOME/miniconda3
$HOME/miniconda3/bin/conda init
# 重新打开终端
```

1. 按照以下脚本流程，安装 python 环境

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


### 6.4 在 Ubuntu系统上运行 Manus 标定文件（只需要运行一次）

1. 在 `~/teleop_software_pkg` 目录下打开终端，运行 `sudo ./manus-sdk-x86_64-49500-``v3.0.4`，会显示以下画面：

![图片展示的是在Ubuntu系统上运行Manus标定文件时，终端显示的初始选择画面。画面中提示用户选择启动模式，有三个选项：\[1\] Core Integrated - 不需要Manus Core连接即可独立运行；\[2\] Core Local - 连接到本地运行的Manus Core；\[3\] Core Remote - 在网络上搜索本地运行的Manus Core。用户需输入相应的数字并按回车键提交选择。该画面是文档中在Ubuntu系统上运行Manus标定文件步骤中的第一步，后续根据选择的不同模式，会有相应的后续操作。](images/teleop-manus/OmembbsU8oqdGQxvhnccVCCNnOd.png)

1. 输入：1 ，即 [1] Core Integrated - This will run standalone without the need for a Manus Core connection 后并运行，出现以下画面：

![图片展示的是在Ubuntu系统上运行Manus标定文件时，输入“1”后出现的画面。画面中显示“<<Main Menu>> \[ESC\] quit”等菜单选项，如“\[G\] Go To Gloves & Dongle Menu”等，还有“Received System data: / code:0”等系统信息。该图片与上下文紧密相关，是用户在终端输入“1”后，进入“Core Integrated - This will run standalone without the need for a Manus Core connection”模式后的界面呈现，为后续操作提供参考。](images/teleop-manus/UPj8bGzwpomw6FxVkPZciMZZnKf.png)

1. 输入：G，即 [G] Go To Gloves & Dongle Menu 后确认手套连接到 SDK，出现以下画面：

![图片展示的是在Ubuntu系统上运行Manus标定文件时，输入“G”后确认手套连接到SDK后出现的画面。画面中以红色框突出显示了“Angles in degrees”及相关角度数值，如“Left Thumb”角度为2.19度等。此外，还显示了“Dongle”相关信息，如类型、License、Datarate等。该画面与上下文紧密相关，是进行手套标定操作中确认手套连接状态及查看角度数据的关键步骤展示。](images/teleop-manus/FZvQbCBvaoUiyOxopXGcS5wbn0c.png)

1. 输入：Q，返回主菜单
2. 输入：C，进入标定页面（默认先标定左右）

   1. 页面显示 “Calibration: Left”
3. 输入：L，加载标定文件，等待打印 Message: Calibration file loaded successfully 字样，标定成功

![图片展示的是在Ubuntu系统上运行Manus标定文件时，输入“L”加载标定文件后的画面。画面中显示“Calibrating: Left - Step 0”，表明正在进行左手标定，当前处于第0步。下方有“Glove: 14fc300410n”等信息，以及“Message: Calibration file loaded successfully”字样，表明标定文件加载成功。该图片与上文操作步骤对应，直观呈现了标定成功后的画面情况。](images/teleop-manus/TYufb6NKVoFYjuxU72xcUnOsn7b.png)

1. 输入：H，切换 右手 标定

   1. 页面显示 “Calibration: Right”
2. 输入：L，加载标定文件，等待打印 Message: Calibration file loaded successfully 字样，标定成功

![图片展示的是在Ubuntu系统上运行Manus标定文件时，手套标定成功后的画面。画面中显示“Calibration:Right”，表明当前处于右手标定状态。输入“L”加载标定文件后，等待打印“Message:Calibration file loaded successfully”字样，标定成功。画面底部还显示了系统数据信息，如“code:0”。该图片与文档中在Ubuntu系统上运行Manus标定文件的操作步骤相关，是标定成功后的确认画面。](images/teleop-manus/JWunbyRBHojJfqxzOm2cB7lsnCh.png)

### 6.5 修改配置文件 config.yaml

1. 配置 Manus Pro 手套 SN

   1. 根据步骤 6.4 节的c图：确认 左右手的 SN，配置到文件里，SN 号是 0x 后面的字符串

   ![图片展示的是XHAND1 MANUS PRO遥操作软件中配置灵巧手信息时的系统数据界面。界面中显示了左右手套的SN号，分别为0x14fc3080和0x32d5343f，以及灵巧手的类型、License等信息。此外，还呈现了左右手套各手指的cnc spread、mcp stretch、pip stretch、dip stretch等角度数据。该图片与上文“配置灵巧手信息”步骤相关，直观呈现了配置完成后系统获取到的数据情况。](images/teleop-manus/YNXDb7mKKokypMxXnUmc4FtCnkg.png)

   ![图片展示了XHAND1 MANUS PRO遥操作软件中config.yaml配置文件的部分内容。其中，用红色框突出显示了设备序列号配置部分，包括左手手套序列号为“66866edb”，右手手套序列号为“4e09a7e3”。该图片与文档中“6.5修改配置文件config.yaml”部分内容相关，对应步骤1.1，用于说明在确认左右手的SN后，需将SN号配置到文件里，且强调SN号是0x后面的字符串。](images/teleop-manus/M70obmyrGo5FnJxwdKCcN6nfnLg.png)
2. 配置灵巧手信息

   1. 设置单双手模式：如果`use_hand_a` 与`use_hand_b`只配置一个为`true`，则为单手模式，如果两个同时为`true`，则为双手模式。
   2. 设置 hand_id：使用灵巧手上位机，连接灵巧手，点击【主页】，查看`灵巧手ID`，并将`灵巧手ID`，填入配置文件的 `hand_id` 

   ![图片展示的是XHAND1 MANUS PRO遥操作软件的主页界面。左侧导航栏中“主页”选项被红色框突出显示。右侧主界面显示了右手各手指的指尖压力热力图，以及3Hz的指尖压力多维合力值。右侧还呈现了灵巧手信息，其中“灵巧手ID：0”被红色框突出显示。该图片与文档中“6.5修改配置文件config.yaml”部分内容相关，用于说明在设置hand_id时，使用灵巧手上位机连接灵巧手后，可在主页查看“灵巧手ID”，并将其填入配置文件的“hand_id”中。](images/teleop-manus/JpBjbyGbEoq1YPxLGaRcWjBBnEg.png)

   1. 配置模块如下图：使用双手，且 hand_id 都为 0 
   
      ![图片展示的是XHAND1 MANUS PRO遥操作软件配置文件config.yaml的部分内容。其中，关键信息是“use_hand_a: true”和“use_hand_b: true”，分别表示使用左手和右手。该图片与文档中“6.5修改配置文件config.yaml”部分内容相关，用于说明在配置模块时，使用双手且hand_id都为0的情况下，需在配置文件中设置“use_hand_a”和“use_hand_b”为true，以确保手套连接到manus sdk服务。](images/teleop-manus/AUVEbmYYnop6xuxe5igcjgm7nub.png)


### 6.6 运行

#### 6.6.1 运行 manus sdk 服务，并确保手套连接到 manus sdk 

1. 在 `~/teleop_software_pkg` 目录下打开终端，运行 `sudo ./manus-sdk-x86_64-49500-v3.0.4`，会显示以下画面：

![图片展示的是在`~/teleop_software_pkg`目录下运行`sudo./manus-sdk-x86_64-49500-v3.0.4`后显示的画面。画面中有文字提示“Select what mode you would like to start in (and press enter to submit)”，并列出三种运行模式选项：\[1\]Core Integrated - This will run standalone without the need for a MANUS Core connection；\[2\]Core Local - This will connect to a MANUS Core running locally on your machine；\[3\]Core Remote - This will search for a MANUS Core running locally on your network。该画面是运行manus sdk服务步骤中的一个显示界面。](images/teleop-manus/VUY6bVLejogbblxcPvicKfqcnFt.png)

1. 输入：1 ，即 [1] Core Integrated - This will run standalone without the need for a Manus Core connection 后并运行，出现以下画面：

![图片展示的是在终端运行`manus-sdk-x86_64-49500-v3.0.4`后，输入`1`并运行的画面。画面中显示了`<<Main Menu>>`，包含多个选项，如`\[G\] Go To Gloves & Dongle Menu`、`\[S\] Go To Skeleton Menu`等，当前选中`\[G\] Go To Gloves & Dongle Menu`。画面底部有`Received System data: / code:0`提示信息。该图片与文档中运行`manus-sdk-x86_64-49500-v3.0.4`并输入`1`后出现的画面内容对应，直观呈现了运行结果。](images/teleop-manus/UcGibipfdoGyo3xlRf0ctBT1nne.png)

1. 输入：G，即 [G] Go To Gloves & Dongle Menu 后，出现以下画面，看到有数据刷新和手套的SN,代表连接手套成功：

![图片展示的是在运行manus sdk服务后，输入G指令后出现的画面。画面中显示了左、右手的SN，分别是0x14fc3080和0x32d5343f，代表连接手套成功。此外，还列出了左右手各手指的cnc spread、mcp stretch、pip stretch、dip stretch等角度数据。该画面与文档中“运行manus sdk服务，并确保手套连接到manus sdk”部分内容对应，直观呈现了手套连接状态及数据情况。](images/teleop-manus/NLnVbaVrYo8ZcSxxuZQcVHoJnXf.png)


#### 6.6.2 运行 Manus Pro 手套示例代码

1. 在 `~/teleop_software_pkg` 目录下打开新终端，并运行 `python3 receiver_main_demo_manus_pro.py`，开启遥操作

```Plain Text
conda activate xhand_tele_env
python3 receiver_main_demo_manus_pro.py
```

## 7 遥操作库接口

> 遥操作对外提供一个主类 **XHandTeleOps**

### **XHandTeleOps 说明**

### **7.1. 类说明**

`XHandTeleOps` 类用于管理与灵巧手（XHand）的通信和控制。它通过读取配置文件初始化连接，并提供接口用于获取数据、重定向数据以及发送控制命令。


### **7.2. 构造函数**

```Python
__init__(self, config_path)
```

**参数**

- `config_path` (str): YAML 配置文件路径

**描述**

- 读取 YAML 配置
- 自动识别左/右手，初始化设备


### **7.3. 公共接口**

#### **7.3.1 读取 Manus Pro 手套的原始数据，并预处理**

```Python
def get_preprocessed_data_from_manus(self)
```

**返回**

- `dict`: 最新的 `Manus Pro` 手套数据

**描述**

- 读取 Manus Pro 手套原始数据，初步处理，得到 xopenr 格式数据 转换到 灵巧手坐标系下 格式


#### **7.3.2 转换数据为灵巧手控制格式**

```Python
def retarget_data_manus(self, data, is_print=False)
```

**参数**

- `data` (dict): 手套的预处理数据
- `is_print` (bool, 可选): 是否打印数据，默认为 `False`

**返回**

- `dict`: 经过 retargeting 处理的数据

**描述**

- 对 `get_preprocessed_data_from_manus()` 返回的数据进行 最终转换得到 灵巧手 控制数据


#### **7.3.3 发送数据控制灵巧手移动**

```Python
def send_data_xhand(self, data, is_print=False)
```

**参数**

- `data` (dict): 目标手势数据
- `is_print` (bool, 可选): 是否打印数据，默认为 `False`

**描述**

- 发送数据至 XHand 设备，控制其运动
- 支持单手和双手模式


#### **7.3.4 读取 XHand 设备数据**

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
- 设备状态信息包括：关节位置信息，扭矩数据，触觉传感器数据，温度数据 等。
- 若 `hand_i` 无效，则打印错误信息


#### **7.3.5 读取 XHand 手类型，区分左右手**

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


#### **7.3.6 读取 XHand 手的 序列号SN码**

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


#### **7.3.7 重置指尖传感器**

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


### **7.4. 示例**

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

    try:
        while True:
            # 从 manus_pro 读取预处理数据
            data = node.get_preprocessed_data_from_manus()
                        
            # 转换数据
            transform_data = node.retarget_data_manus(data)

            # 发送数据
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
                # print(f"指尖原始压力 result['raw_pressure_dic']: {result['raw_pressure_dic']}")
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
    except KeyboardInterrupt:
        print("\nCtrl+C received. Shutting down...")
    except Exception as e:
        print(f"receive main error: {e}")
    finally:
        node.shuntdown()
```


## 8 常见错误分析

参考文档：[XHand FAQ](faq.md)


## 9 售后技术支持

官网链接：www.robotera.com

技术支持邮箱：support@robotera.com
