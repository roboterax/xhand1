# XHAND1 Meta Quest Teleoperation Guide V2.0.7

> **Meta**: in this document, "Meta" always refers to **Meta Quest 3**.

## Product Overview

### Features

The XHAND1 Meta teleoperation software controls the motion of the dexterous hand. It maps the user's hand movements captured by **Meta** to the **XHAND1 dexterous hand** in real time for precise remote control.


| Software | Feature | Description |
|-|-|-|
| XHAND1 Meta Quest Teleoperation Software | Real-time motion mapping | Maps the user's hand motion captured by Meta Quest 3 to the XHAND1 dexterous hand in real time for precise remote control |
|  | Single / dual hand mode | Switch modes with use_hand_a / use_hand_b in config.yml: one set to true for single-hand mode, both true for dual-hand mode |
|  | XHAND1 hand support | Supports one or two hands; power with the dedicated XHAND1 power adapter; enter the Hand ID shown under "Home - Hand information" in the host application into the configuration file |
|  | Ubuntu computer support | Ubuntu 20.04 / 22.04 / 24.04 LTS only; hardware must meet CPU ≥ i5-12400, RAM ≥ 8 GB, disk ≥ 128 GB SSD; must be on the same Wi-Fi LAN as Meta |
|  | Meta Quest 3 support | Controller operation (Meta logo button returns to Home, B button selects);<br>must be on the same Wi-Fi as the Ubuntu computer;<br>open the teleoperation page in the browser at the computer's IPv4 address (format: computer-IP:8010) |
|  | RS485 (USB) communication | Supported by default for single-hand or dual-hand control;<br>connect the hand to the Ubuntu computer with the USB cable;<br>baud rate fixed at 3000000 |
|  | EtherCAT (Ethernet) communication | Disabled by default; enable it by running bash auto_auth_EtherCAT.sh; single hand only |
|  | System and dependencies | Requires Ubuntu 20.04 / 22.04 / 24.04 LTS;<br>install MiniConda (Conda ≥ 25.5.1) and Python 3.10 (preferably in a Conda environment to avoid conflicts);<br>x86 dependency list provided in requirements_x86_64.txt |
|  | One-click environment setup | auto_install_meta_env.sh installs the Conda environment (default name: xhand_tele_env_310) and Python dependencies automatically |
|  | Mirror for faster installation | pip.conf can be pointed at the Tsinghua PyPI mirror (https://pypi.tuna.tsinghua.edu.cn/simple) when the network is slow |
|  | Central configuration file | config.yml (in the extracted teleop_software_pkg_*.zip directory) manages the number of hands, communication mode, license file paths, Hand IDs and other key parameters |
|  | License file setup | Place auth_info.json (license description) and key.dat (license signature) from after-sales support next to config.yml; if they are elsewhere, set auth_info_file_path and key_file_path in config.yml |
|  | Hand parameter setup | Get the Hand ID from the host application and enter it in the hand_id field of the hand_a / hand_b sections of config.yml;<br>choose the communication mode with use_rs485 (true = RS485, false = EtherCAT, which must be enabled first) |
|  | Running on the computer | Find the computer's Wi-Fi IPv4 address (Wi-Fi icon → Wi-Fi settings → Details → IPv4 Address) for the Meta connection;<br>activate the Conda environment and run python3 receiver_main_demo_meta_quest.py; the computer side is ready when the hand SN is shown; stop with Ctrl+C |
|  | Running on Meta | Use the controller to return to Home and select;<br>after confirming Wi-Fi, enter "computer-IPv4:8010" in the browser to open the teleoperation page;<br>click "Enter VR" in the top-right corner to start (allow browser permissions the first time; the exoskeleton view means it has started) |
|  | Reading raw Meta data | get_orign_data_from_meta_quest() returns the latest raw Meta hand-motion data as a dict |
|  | Reading all hand data | get_hand_full_info(hand_i="hand_a", force_update=False) reads joint positions, torque, fingertip pressure (raw / resultant) and sensor temperatures (fingertip / joint / palm board) of the specified hand (hand_a / hand_b); force_update=True for read-only, False for simultaneous read and write |
|  | Hand type detection | get_hand_type(hand_i="hand_a") reads whether the specified hand is left or right; the data field is L (left) or R (right); prints an error if hand_i is invalid |
|  | Reading the hand SN | get_serial_number(hand_i="hand_a") reads the serial number of the specified hand (e.g. 012L3201B1010001); returns the error code and SN; prints an error if hand_i is invalid |
|  | Data retargeting | retarget_data_meta_quest(hand_data, is_print=False) converts raw Meta data (hand_data) into target hand-pose data for XHAND1;<br>is_print (optional, default False) controls conversion logging |
|  | Sending control data | send_data_xhand(data, control_paras=None, is_print=False) sends the retargeted pose data (data) to the hand to control its motion; supports single and dual hands;<br>control_paras (optional, default None) sets custom PID parameters for every joint; is_print (optional, default False) controls send logging |
|  | Fingertip sensor reset | reset_all_sensors(hand_i="hand_a") resets the five fingertip sensors of the specified hand; code 200 means success, anything else failure; prints an error if hand_i is invalid |
|  | Temporary file cleanup | delete_temp_files(verbose=True) deletes temporary files matching jit_tmp*.c, tmp_casadi_compiler_shell*.o and tmp_casadi_compiler_shell*.so in the current directory; called automatically on exit; verbose (optional, default True) controls logging |
|  | License management | One license per machine: auth_info.json and key.dat from after-sales support verify authorized use; the software reads and verifies them at start-up and will not run if the license is invalid or missing |


### Supported Communication Protocols

RS485 (USB): single-hand or dual-hand control.

EtherCAT (Ethernet port): one hand only. (Disabled by default; to enable it, see section 4.2.7.)


## Hardware Environment

### Overview

The system consists of the **XHAND1 dexterous hand**, an **Ubuntu computer** and **Meta**. Meta and the computer must be on the same Wi-Fi network.


### Hardware List

| No. | Device | Notes |
|-|-|-|
| 1 | XHAND1 dexterous hand | One or two hands |
| 2 | Meta Quest 3 | Must be on the same Wi-Fi network as the computer |
| 3 | Computer | Ubuntu 20.04 / 22.04 / 24.04 LTS  <br/>CPU ≥ i5-12400  <br/>RAM ≥ 8 GB  <br/>Disk ≥ 128 GB SSD |
| 4 | Wireless router | A dedicated router is recommended |

## Software Environment

### Overview

The XHAND1 Meta teleoperation software requires the **operating system, Python environment, dependencies and license files** to work together. The following system and base environment are required:

| No. | Component | Version | Notes |
|-|-|-|-|
| 1 | **Ubuntu Linux** | 20.04 / 22.04 / 24.04 LTS | Operating system |
| 2 | **MiniConda** | Conda Version ≥ 25.5.1 | Python virtual-environment manager |
| 3 | **Python** | 3.10 | Install inside a Conda environment to avoid conflicts with the system |

### Software List

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td vertical-align="top">No.</td><td vertical-align="top">Software / file</td><td vertical-align="top">Purpose</td><td vertical-align="top">Notes</td></tr><tr><td vertical-align="top">1</td><td vertical-align="top"><b>teleop_software_pkg_*.zip</b></td><td vertical-align="top">Main installation package: programs, example code and dependency information</td><td vertical-align="top"><ul><li>Put the license files <code>auth_info.json</code> and <code>key.dat</code> in it after extracting</li><li>The version must match this document</li></ul></td></tr><tr><td vertical-align="top">2</td><td vertical-align="top"><b>auth_info.json</b> &amp; <b>key.dat</b></td><td vertical-align="top">Software license files that verify authorized use</td><td vertical-align="top"><ul><li>Provided by after-sales support, bound to one machine</li><li>Must be placed in the <code>teleop_software_pkg_*</code> directory, next to <code>config.yml</code></li></ul></td></tr></tbody></table>

The contents of teleop_software_pkg\_\*.zip are described below:

 

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td vertical-align="top">No.</td><td vertical-align="top">File / folder</td><td vertical-align="top">Notes</td></tr><tr><td vertical-align="top">1</td><td vertical-align="top"><b>auth_info.json</b> &amp; <b>key.dat</b></td><td vertical-align="top"><ul><li>Provided by after-sales support, bound to one machine</li><li>Must be placed in the <code>teleop_software_pkg_*</code> directory, next to <code>config.yml</code></li></ul></td></tr><tr><td vertical-align="top">2</td><td vertical-align="top">requirements_x86_64.txt</td><td vertical-align="top">Python dependencies for x86 platforms</td></tr><tr><td vertical-align="top">3</td><td vertical-align="top">xhand_tele_ops-x.y.z-cp310-cp310-linux_x86_64.whl</td><td vertical-align="top">Teleoperation server (x.y.z is the version number)</td></tr><tr><td vertical-align="top">4</td><td vertical-align="top">webxr-x.y.z-cp310-cp310-linux_x86_64.whl</td><td vertical-align="top">Teleoperation web client (x.y.z is the version number)</td></tr><tr><td vertical-align="top">5</td><td vertical-align="top">config.yaml</td><td vertical-align="top">Configuration file</td></tr><tr><td vertical-align="top">6</td><td vertical-align="top">receiver_main_demo_meta_quest_teleop.py</td><td vertical-align="top">Meta example code</td></tr><tr><td vertical-align="top">7</td><td vertical-align="top">conda_install</td><td vertical-align="top">Conda installation files</td></tr><tr><td vertical-align="top">8</td><td vertical-align="top">auto_install_meta_env.sh</td><td vertical-align="top">One-click installer for the Meta environment</td></tr></tbody></table>


## Installation

### Hardware Connection

Connect the **XHAND1 dexterous hand** to the **Ubuntu computer** with the **USB cable (RS-485 communication)**.

Power the hand with the **dedicated XHAND1 power adapter**.

Connect the **Ubuntu computer** to the Wi-Fi network.

Connect Meta to the same Wi-Fi network so that Meta and the computer are on the same LAN.


![](images/teleop-meta-quest-en/VlmmbMWFrobasTxcMPycxTxRnbh.png)


### Software Installation

#### Prepare the Files

Obtain the following two files from after-sales support, download them to your home directory on Ubuntu, then go to the home directory and list them:

- Software package `teleop_software_pkg_*.zip`
- License archive `auth_files_*.zip`

```Bash
user@pc:~$ cd ~
user@pc:~$ ls
teleop_software_pkg_meta_quest_x86_64_v2071.zip
auth_files_0000000001_20250315-110254.zip
```

#### Install the Python Environment

1. Extract the software package `teleop_software_pkg_*.zip` and make sure the one-click installer `auto_install_meta_env.sh` is in the directory

```Bash
# Extract the package
user@pc:~$ unzip teleop_software_pkg_meta_quest_x86_64_v2071.zip
user@pc:~$ ls teleop_software_pkg
auto_install_meta_env.sh
```

1. Run the one-click installer to install Conda and the Python environment automatically

```Bash
cd teleop_software_pkg/

# One-click install; creates a conda environment named xhand_tele_env_310 by default
bash auto_install_meta_env.sh

```

- Note: if the network is slow, the following commands switch to a mirror in mainland China to speed up installation

```Plain Text
mkdir ~/.pip
vim ~/.pip/pip.conf

[global]
index-url = https://pypi.tuna.tsinghua.edu.cn/simple
trusted-host = pypi.tuna.tsinghua.edu.cn
timeout = 600
```

#### Configure the License Files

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

![](images/teleop-meta-quest-en/Q1C0bYyqOowtDuxbd6QczJt5nuc.png)

#### Configure hand_id

1. Connect the hand with the XHAND host application, click [Home] and note the `Hand ID`, as shown below

![](images/teleop-meta-quest-en/ZrzJb3zmZok2ZhxHnfucqnsrnRe.png)

1. Depending on how many hands you use, enter each `Hand ID` in the `hand_id` field of the configuration file, as shown below

![](images/teleop-meta-quest-en/MTCLbR3C7oQ3GVxx6aycAviknHb.png)

#### Other Configuration Parameters

- Configuration file: config.yml (in teleop_software_pkg/)
- Single / dual hand: if only one of `use_hand_a` and `use_hand_b` is `true`, single-hand mode is used; if both are `true`, dual-hand mode is used.
- For serial communication set `use_rs485` to `true`; otherwise EtherCAT is used.

  - EtherCAT currently supports one hand only
- License file paths

  - See section 4.2.3

See the complete example config.yml below and adjust it to your setup.

#### Enabling EtherCAT

- The Ethernet port is not enabled by default. To enable one hand over EtherCAT, try the script below

```Bash
bash auto_auth_EtherCAT.sh
```


## **Running**

### On the Computer

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td vertical-align="top">1</td><td vertical-align="top">Check the Wi-Fi connection and IP address.<br/>Click the <code>Wi-Fi icon</code> in the top-right corner, then open <code>Wi-Fi settings</code> for the connected network.<br/>Under Details, the <code>IPv4 Address</code> field is the <code>IP address</code>. Write it down; you will need it to connect Meta.<br/></td><td vertical-align="top"><img src="images/teleop-meta-quest-en/Mg4Xbta2podfuixBDRAcDYUVnZg" alt=""><img src="images/teleop-meta-quest-en/BF7nbduDCoHv9fxkfHZcFRqYnUg" alt=""></td></tr><tr><td vertical-align="top">2</td><td vertical-align="top">Open the <code>teleop_software_pkg</code> folder on the desktop (right-click the folder and choose <code>Open in terminal</code>).</td><td vertical-align="top"><img src="images/teleop-meta-quest-en/ODSibcbpco1VG1xV6HCcCcfKnWh.png" alt=""></td></tr><tr><td vertical-align="top">3</td><td vertical-align="top">In the terminal:<br/>run <code>conda activate xhand_tele_env_310</code>, then <code>python3 receiver_main_demo_meta_quest.py</code><br/>When the hand's serial number is displayed, the computer side is ready.<br/>(To stop teleoperation, press <code>Ctrl+C</code> in the terminal.)</td><td vertical-align="top"><img src="images/teleop-meta-quest-en/CSgGbOmIeo8wKaxRVtZclqdGnvh.jpg" alt=""><img src="images/teleop-meta-quest-en/E9jibohRBoUpshxMKu1cx8CmnHc.png" alt=""></td></tr></tbody></table>

### On Meta Quest

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td vertical-align="top">0</td><td vertical-align="top">Press the Meta logo button on the controller to return to Home.<br/>The B button selects.</td><td vertical-align="top"><img src="images/teleop-meta-quest-en/TEDJbGn57og6YZxH7jkcD84qnCc.png" alt=""></td></tr><tr><td vertical-align="top">1</td><td vertical-align="top">Open Settings and make sure the headset is on the same Wi-Fi as the computer.</td><td vertical-align="top"><img src="images/teleop-meta-quest-en/YyH7b1YMxoLeOnxJufGcePJTn6d.png" alt=""></td></tr><tr><td vertical-align="top">2</td><td vertical-align="top">Open the browser, go to <code>https://</code><code>IP address</code><code>:8010</code> and click Enter.<br/>Replace <code>IP address</code> with the address noted in <code>step 1</code> on the computer.</td><td vertical-align="top"><img src="images/teleop-meta-quest-en/CKkIb5IGrorXGTxN2cZcxGEvnRf.png" alt=""></td></tr><tr><td vertical-align="top">3</td><td vertical-align="top">Click <code>Enter VR</code> in the top-right corner of the page. Once the exoskeleton appears, teleoperation can begin. (The first time, the Quest browser asks for permission; click <code>Allow</code>.)</td><td vertical-align="top"><img src="images/teleop-meta-quest-en/K5pnbapwioCHRFxdaSBc2Zlbnpe.jpg" alt=""></td></tr></tbody></table>

## Teleoperation Library API

> The library exposes one main class, **XHandTeleOps**

### **XHandTeleOps**

### **Class Description**

The `XHandTeleOps` class manages communication with and control of the dexterous hand (XHand). It initializes the connection from a configuration file and provides methods to read data, retarget data and send control commands.


### **Constructor**

```Python
__init__(self, config_path)
```

**Parameters**

- `config_path` (str): path to the YAML configuration file

**Description**

- Reads the YAML configuration


### **Public Methods**

#### **Read raw Meta Quest data**

```Python
def get_orign_data_from_meta_quest(self)
```

**Returns**

- `dict`: the latest Meta Quest data


#### **Retarget the data**

```Python
def retarget_data_meta_quest(self, hand_data, is_print=False)
```

**Parameters**

- `hand_data` (dict): raw data
- `is_print` (bool, optional): whether to print the data; default `False`

**Returns**

- `dict`: retargeted data

**Description**

- Processes Meta Quest data and converts it into target hand-pose data


#### **Send data to move the hand**

```Python
def send_data_xhand(self, data, control_paras=None, is_print=False)
```

**Parameters**

- `data` (dict): target hand-pose data
- `control_paras`: PID parameters for every joint of both hands; if None, default parameters are used
- `is_print` (bool, optional): whether to print the data; default `False`

**Description**

- Sends data to the XHand device to control its motion
- Supports single-hand and dual-hand modes


#### **Read XHand device data**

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


#### **Read the hand type (left / right)**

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


#### **Read the hand serial number (SN)**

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


#### **Reset the fingertip sensors**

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


### **Example**

```Python

# Typical usage:
#   1. import XHandTeleOps
#   2. create an XHandTeleOps instance
#   3. call the methods:
#           1. read raw data from meta_quest: get_orign_data_from_meta_quest()
#           2. call retarget_data_meta_quest() to convert it into XHand control data
#           3. call send_data_xhand() to move the hand
#           4. call get_hand_full_info("hand_a") or get_hand_full_info("hand_b") to read position, torque and other data

# """Demo test code for receiver_main"""


import os
import glob
# Utility: delete temporary files
def delete_temp_files(verbose=True):
"""
    Delete temporary files in the current directory that match specific patterns
    """
    # File patterns to delete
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
                    print(f"Deleted: {file_path}")
            except OSError as e:
                if verbose:
                    print(f"Failed to delete {file_path}: {e}")

    if verbose:
        if deleted_files:
            print(f"\nDeleted {len(deleted_files)} files:")
            for f in deleted_files:
                print(f" - {f}")
        else:
            print("No matching files to delete")

    return deleted_files


import time
from xhand_tele_ops import XHandTeleOps

if __name__ == "__main__":
    try:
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
            # Read data from meta_quest
            data = node.get_orign_data_from_meta_quest(is_print=False)

            # Retarget
            transform_data = node.retarget_data_meta_quest(data, is_print=False)

            # Send
            node.send_data_xhand(transform_data, control_paras=None, is_print=False)

            # # Read hand data (example; uncomment to view)
            # print("\n\n")
            # print("//================================")
            # print("//Read various hand states")
            # print("//================================")
            # # When reading and writing at the same time set force_update=False; for read-only set force_update=True
            # resp = node.get_hand_full_info("hand_a", force_update=False, is_print=False)
            # if resp and resp["code"] == 200:
            #     result = resp['data']
            #     print(f"Joint positions result['joint_position_dic']: {result['joint_position_dic']}")
            #     # print(f"Fingertip raw pressure result['raw_pressure_dic']: {result['raw_pressure_dic']}")
            #     print(f"Fingertip resultant force result['calc_pressure_dic']: {result['calc_pressure_dic']}")
            #     print(f"Fingertip sensor average temperature result['sensor_temperature_dic']: {result['sensor_temperature_dic']}")
            #     print(f"Joint driver board temperature result['temperature_joint_dic']: {result['temperature_joint_dic']}")
            #     print(f"Palm driver board temperature result['temperature_tipboard']: {result['temperature_tipboard']}")
            # # resp_b = node.get_hand_full_info("hand_b", is_print=True)
            # # if resp_b and resp_b["code"] == 200:
            # #     result = resp_b['data']
            # #     print(f"Joint positions result['joint_position_dic']: {result['joint_position_dic']}")
            # #     print(f"Fingertip raw pressure result['raw_pressure_dic']: {result['raw_pressure_dic']}")
            # #     print(f"Fingertip resultant force result['calc_pressure_dic']: {result['calc_pressure_dic']}")
            # #     print(f"Fingertip sensor average temperature result['sensor_temperature_dic']: {result['sensor_temperature_dic']}")
            # #     print(f"Joint driver board temperature result['temperature_joint_dic']: {result['temperature_joint_dic']}")
            # #     print(f"Palm driver board temperature result['temperature_tipboard']: {result['temperature_tipboard']}")

            # # Add a delay to make the hand data easier to read
            # # time.sleep(1)
    except KeyboardInterrupt:
        print("\nCtrl+C received. Shutting down...")
    except Exception as e:
        import traceback
        error_msg = traceback.format_exc()
        print(f"receive main error: {error_msg}")
    finally:
        # Delete generated temporary files
        delete_temp_files(verbose=False)
```


## Troubleshooting

See: [XHAND1 MH2.25 FAQ (EN)](faq-en.md)


## After-Sales Technical Support

Website: www.robotera.com

Technical support: support@robotera.com
