# XHAND1 Apple Vision Pro Teleoperation Guide v1.1.5

## 1 Product Overview

The XHAND1 AVP teleoperation software controls the motion of the dexterous hand. By connecting a headset, the dexterous hand and a computer, it maps the operator's wrist and finger movements to the hand.


*Note: the current version supports two communication protocols: EtherCAT (RJ45) and RS485 (USB).*

 *EtherCAT (RJ45): single-hand control.*

  *RS485 (USB): single-hand or dual-hand control.*

## 2 Hardware Environment

### 2.1 Overview

The XHAND1 AVP teleoperation hardware consists of a computer, the XHAND1 dexterous hand and Apple Vision Pro. Vision Pro and the computer must be on the same network.

### 2.2 Hardware Requirements

| No. | Hardware | Notes |
|-|-|-|
| 1 | XHAND1 dexterous hand |  |
| 2 | Apple Vision Pro |  |
| 3 | Computer | OS: Ubuntu 20.04  <br/>CPU: Intel i5-12400 or better  <br/>RAM: 8 GB or more  <br/>Disk: 128 GB SSD or more |
| 4 | Wi-Fi router | Optional |

## 3 Software Environment

### 3.1 Overview

The XHAND1 AVP teleoperation software environment includes Linux, Python and the Apple Vision Pro apps.

### 3.2 Software Requirements

| No. | Name | Notes |
|-|-|-|
| 1 | Tracking Streamer | Install on Apple Vision Pro (only V1.0 is currently supported) |
| 2 | Open Tele Vision | Install on Apple Vision Pro (optional) |
| 3 | auth_info.json and key.dat | Software license files |
| 4 | XHAND1 teleoperation package teleop_software_pkg\_\*.zip | Version V1.1.5 |
| 5 | Ubuntu Linux | Version 20.04 LTS |
| 6 | MiniConda | Conda version 25.1.1 |
| 7 | Python | Version 3.8.10 |
| 8 | Python dependencies | Versions listed in requirement.txt |

The contents of teleop_software_pkg\_\*.zip are described below:

| No. | Name | Notes |
|-|-|-|
| 1 | requirements_x86_64.txt | Python dependencies for x86 platforms |
| 2 | requirements_aarch64.txt | Python dependencies for ARM platforms |
| 3 | xhand_tele_ops-x.y.z-cp38-cp38-linux_x86_64.whl | Teleoperation software (x.y.z is the version number) |
| 4 | config.yaml | Configuration file |
| 5 | receiver_main_demo_vision_pro_teleop.py | VisionProTeleop example code |
| 6 | receiver_main_demo_open_tele_vision.py | Open Tele Vision example code |

 

## 4 Installation

### 4.1 Hardware Connection

Connect the XHAND1 USB cable (RS-485 communication) to the computer (RS-485 uses the USB port; EtherCAT uses the RJ45 port). Power the hand with the dedicated XHAND1 power adapter. Prepare a dedicated Wi-Fi network and connect both the computer and Vision Pro to it so they are on the same network. The hardware connection is shown below:

![](images/teleop-avp-en/UwfjbKotLodIObxgzWWcY8YunId.png)


### 4.2 Software Installation

#### 4.2.1 Prepare the Files

Obtain the following two files from after-sales support, download them to your home directory on Ubuntu 20.04, then go to the home directory and list them:

- Software package `teleop_software_pkg_*.zip`
- License archive `auth_files_*.zip`

```Bash
user@pc:~$ cd ~
user@pc:~$ ls
teleop_software_pkg_x86_64_20250428_v115.zip
auth_files_0000000001_20250315-110254.zip
```

#### 4.2.2 Install the Python Environment

1. Extract the software package `teleop_software_pkg_*.zip` and make sure it contains `xhand_tele_ops-*.whl`

```Bash
# Extract the package
user@pc:~$ unzip teleop_software_pkg_x86_64_20250428_v115.zip
user@pc:~$ ls teleop_software_pkg
xhand_tele_ops-1.1.5-cp38-cp38-linux_x86_64.whl
```

1. Install the SDK system dependencies

```Bash
sudo apt install -y libcrypto++-dev
sudo apt install -y nlohmann-json3-dev
```

1. Install MiniConda (Conda 25.1.1 or later)
2. Install the Python environment with the following commands

```Bash
# Create a Conda Python environment named xhand_tele_env:
conda create -n xhand_tele_env python=3.8.10 -y
# Activate it
conda activate xhand_tele_env

# Install Python dependencies; the command detects x86 or ARM automatically
pip install -r requirements_$(uname -m).txt
# Install the XHAND1 teleoperation package (use the actual .whl file name you received)
pip install xhand_tele_ops-*.whl
```

#### 4.2.3 Configure the License Files

1. Extract the license archive `auth_files_*.zip` and confirm it contains the following two files

- License description file `auth_info.json`
- License signature file `key.dat`

```Bash
user@pc:~$ unzip auth_files_0000000001_20250315-110254.zip
user@pc:~$ ls
auth_info.json
key.dat

# By default, move auth_info.json and key.dat into teleop_software_pkg/
mv auth_info.json teleop_software_pkg/
mv key.dat  teleop_software_pkg/
```

1. Configure the license file paths

- Set `auth_info_file_path` in `teleop_software_pkg/config.yml` to the absolute path of `auth_info.json`, as shown below
- Set `key_file_path` in `teleop_software_pkg/config.yml` to the absolute path of `key.dat`, as shown below
- If `auth_info.json` and `key.dat` are in the same directory as `config.yaml` (the default), no change is needed.

![](images/teleop-avp-en/EMVZbIrz4o2OuoxrGLFcNQKRnie.png)

#### 4.2.4 Configure hand_id

1. Connect the hand with the XHAND host application, click [Home] and note the `Hand ID`, as shown below

![](images/teleop-avp-en/SvVsbz65fokIgOx9PUMclpwhnNb.png)

1. Depending on how many hands you use, enter each `Hand ID` in the `hand_id` field of the configuration file, as shown below

![](images/teleop-avp-en/Y91WbLGX1oMW2OxrCo5cnj9nnKc.png)

#### 4.2.5 Install the Apple Vision Pro Apps

The Apple Vision Pro apps capture the tracking data. Two apps are supported: Tracking Streamer and Open Tele Vision. Tracking Streamer is used as the example below; Open Tele Vision works similarly.

On Apple Vision Pro, install the Tracking Streamer app while connected to the internet.

![](images/teleop-avp-en/CJY6babAfoKhsYxH9zjcWCmxnie.png)

Put Vision Pro and the computer on the same network as in 4.1, open Tracking Streamer and find "You're on IP address [xx.xx.xx.xx]" on the screen shown below. Write down this IP address; you will enter it in the configuration later.

Note:

- Do **not** click Start at this step. After the configuration file is complete, return to this screen, click Start, and then run the script on the computer.
- This step only records the IP. You can take Vision Pro off afterwards; once all configuration is done, put it back on, click Start, and then run the script on the computer.

![](images/teleop-avp-en/LDddbKrfmo8dCmxcCGlcdQJpnod.png)

#### 4.2.6 Check the Serial Port

> Skip this step if the package version is 1.1.5 or later.

When using the RS-485 (USB) interface, check the USB serial port on the computer and grant access:

```Bash
# List the serial ports
ls /dev/ | grep ttyUSB

# Grant access to the serial ports
sudo chmod 666 /dev/ttyUSB*
```

With one serial port, the output looks like this:

![](images/teleop-avp-en/BZumbDdxzoKqvSxFmGdcle0Unnd.png)

With several serial ports, the output looks like this:

![](images/teleop-avp-en/MgqrbFh15o2xZwxOU76cgMbUnub.png)

Note the port name highlighted in red; you will need it in the configuration file.

#### 4.2.7 Edit the Configuration File

- IP: open config.yml (in the teleop_software_pkg\_\* directory) and set `avp_ip` to the IP address recorded in 4.2.5.
- `scaling_factor`: the hand-size mapping ratio, default `1.2`; adjust it to your hand size.
- Single / dual hand: if only one of `use_hand_a` and `use_hand_b` is `true`, single-hand mode is used; if both are `true`, dual-hand mode is used.
- For serial communication set `use_rs485` to `true`; otherwise EtherCAT is used.

  - Then set `rs485_serial_port` to the port found in 4.2.6.
- License file paths

  - See section 4.2.3

A complete example config.yml is shown below; adjust it to your setup.

![](images/teleop-avp-en/OpBbbzqqcoUIN5xsWtsckF1Tnsf.png)

#### 4.2.8 Using EtherCAT

To use EtherCAT, grant permissions inside the Conda environment (one hand only for now). Skip this step when using RS-485.

```Bash
# Activate the conda environment
conda activate xhand_tele_env

# Grant the capability to the conda Python interpreter
sudo setcap cap_net_raw+ep $(readlink -f $(which python3))
```

## **5. Running**

Now put on Vision Pro, click "Start", and then run one of the examples below.

#### 5.1 Run the VisionProTeleop Example

```Bash
# In teleop_software_pkg/
python3 receiver_main_demo_vision_pro_teleop.py
```

#### 5.2 Run the Open Tele Vision Example

This example requires the OpenTeleVision project environment to be set up first.

```Bash
# In teleop_software_pkg/
python3 receiver_main_demo_open_tele_vision.py
```

#### 5.3 Reading Hand Data

1. The `XHandTeleOps` class reads all data from both hands with `get_hand_full_info("hand_a")` or `get_hand_full_info("hand_b")`, including position, current, tactile and temperature data.
2. Example code for reading and parsing hand data is in `receiver_main_demo_open_tele_vision.py` and `receiver_main_demo_vision_pro_teleop.py`. Reading one hand is enabled by default; to read both, uncomment the relevant lines and run again, as shown below:

![](images/teleop-avp-en/YN3Rbrcs9ohSKqxosBacv3munle.png)

1. Verify the demo: it reads all hand data, including joint positions, fingertip resultant forces and module temperatures. After starting it, bend the fingers and check that the joint-position values change.

## 6 Teleoperation Library API

> The library exposes one main class, **XHandTeleOps**

### **XHandTeleOps**

### **1. Class Description**

The `XHandTeleOps` class manages communication with and control of the dexterous hand (XHand). It initializes the connection from a configuration file and provides methods to read data, retarget data and send control commands.


### **2. Constructor**

```Python
__init__(self, config_path)
```

**Parameters**

- `config_path` (str): path to the YAML configuration file

**Description**

- Reads the YAML configuration
- Detects left / right hands automatically and initializes the devices


### **3. Public Methods**

#### **3.1 Read raw VisionProTeleop data**

```Python
def get_data_from_visionpro(self)
```

**Returns**

- `dict`: the latest `VisionProTeleop` data

**Description**

- Gets the raw data from `self.streamer.latest`


#### **3.2 Retarget the data**

```Python
def retarget_data(self, data, is_print=False)
```

**Parameters**

- `data` (dict): raw data
- `is_print` (bool, optional): whether to print the data; default `False`

**Returns**

- `dict`: retargeted data

**Description**

- Processes `VisionProTeleop` data and converts it into target hand-pose data


#### **3.3 Send data to move the hand**

```Python
def send_data_xhand(self, data, is_print=False)
```

**Parameters**

- `data` (dict): target hand-pose data
- `is_print` (bool, optional): whether to print the data; default `False`

**Description**

- Sends data to the XHand device to control its motion
- Supports single-hand and dual-hand modes


#### **3.4 Read XHand device data**

```Python
def get_hand_full_info(self, hand_i="hand_a", force_update=False)
```

**Parameters**

- `hand_i`: which hand to read; default `"hand_a"`. Supported values: `hand_a` and `hand_b`
- `force_update`: set to `True` if you only read hand data without sending commands (`send_data_xhand()`); set to `False` if you read and write at the same time

**Returns**

- `dict`: device state data

**Description**

- Reads all data from the specified XHand device
- State includes joint positions, torque, tactile data, temperatures, etc.
- Prints an error if `hand_i` is invalid


#### **3.5 Read the hand type (left / right)**

```Python
def get_hand_type(self, hand_i="hand_a")
```

**Parameters**

- `hand_i`: which hand to read; default `"hand_a"`. Supported values: `hand_a` and `hand_b`

**Returns**

- `dict`: left / right indicator

**Description**

- Reads whether the specified XHand is a left or right hand
- The returned `data` field is `L` for a left hand and `R` for a right hand
- Prints an error if `hand_i` is invalid


#### **3.6 Read the hand serial number (SN)**

```Python
def get_serial_number(self, hand_i="hand_a")
```

**Parameters**

- `hand_i`: target hand; default `"hand_a"`. Supported values: `hand_a` and `hand_b`

**Returns**

- `dict`: fields including the error code and the SN

**Description**

- Reads the serial number of the specified XHand
- The returned `data` field is the hand's SN, for example `012L3201B1010001`
- Prints an error if `hand_i` is invalid


#### **3.7 Reset the fingertip sensors**

```Python
def reset_all_sensors(self, hand_i="hand_a")
```

**Parameters**

- `hand_i`: target hand; default `"hand_a"`. Supported values: `hand_a` and `hand_b`

**Returns**

- `dict`: success if the `code` field is `200`, otherwise failure

**Description**

- Resets the five fingertip sensors of the specified hand
- Check the returned `code` field: `200` means success, anything else means failure
- Prints an error if `hand_i` is invalid


### **4. Example**

```Python
import time
from xhand_tele_ops import XHandTeleOps

if __name__ == "__main__":
    node = XHandTeleOps("config.yaml")

    # Get left / right hand
    resp_ht = node.get_hand_type("hand_a")
    if resp_ht and resp_ht["code"] == 0:
        hand_a_type = resp_ht['data']
        print(f"hand_a_type: {hand_a_type}")

    # Get SN
    resp_sn = node.get_serial_number("hand_a")
    if resp_sn and resp_sn["code"] == 0:
        hand_a_sn = resp_sn['data']
        print(f"hand_a_sn: {hand_a_sn}")

    # # Reset fingertip sensors
    # resp_rs = node.reset_all_sensors("hand_a")
    # if resp_rs and resp_rs["code"] == 200:
    #     print(f"Reset hand_a all sensors successfully")

    while True:
        # Read data from Vision Pro
        data = node.get_data_from_visionpro()

        # Retarget and send
        transform_data = node.retarget_data(data)
        node.send_data_xhand(transform_data)

        # Read hand data (example)
        print("\n\n")
        print("//================================")
        print("//Read various hand states")
        print("//================================")
        # When reading and writing at the same time set force_update=False; for read-only set force_update=True
        resp = node.get_hand_full_info("hand_a", force_update=False, is_print=False)
        if resp and resp["code"] == 200:
            result = resp['data']
            print(f"Joint positions result['joint_position_dic']: {result['joint_position_dic']}")
            print(f"Fingertip raw pressure result['raw_pressure_dic']: {result['raw_pressure_dic']}")
            print(f"Fingertip resultant force result['calc_pressure_dic']: {result['calc_pressure_dic']}")
            print(f"Fingertip sensor average temperature result['sensor_temperature_dic']: {result['sensor_temperature_dic']}")
            print(f"Joint driver board temperature result['temperature_joint_dic']: {result['temperature_joint_dic']}")
            print(f"Palm driver board temperature result['temperature_tipboard']: {result['temperature_tipboard']}")
        # resp_b = node.get_hand_full_info("hand_b", is_print=True)
        # if resp_b and resp_b["code"] == 200:
        #     result = resp_b['data']
        #     print(f"Joint positions result['joint_position_dic']: {result['joint_position_dic']}")
        #     print(f"Fingertip raw pressure result['raw_pressure_dic']: {result['raw_pressure_dic']}")
        #     print(f"Fingertip resultant force result['calc_pressure_dic']: {result['calc_pressure_dic']}")
        #     print(f"Fingertip sensor average temperature result['sensor_temperature_dic']: {result['sensor_temperature_dic']}")
        #     print(f"Joint driver board temperature result['temperature_joint_dic']: {result['temperature_joint_dic']}")
        #     print(f"Palm driver board temperature result['temperature_tipboard']: {result['temperature_tipboard']}")

        # Add a delay to make the hand data easier to read
        # time.sleep(1)
```


## 7 Troubleshooting

See: [XHAND1 MH2.25 FAQ (EN)](faq-en.md)


## 8 After-Sales Technical Support

Website: www.robotera.com

Technical support: support@robotera.com
