# XHAND1 Product User Manual

## **0. Revision History**

| Version | Date | Changes |
|-|-|-|
| v1.0 | 9.6 | First complete version |
| v1.1 | 10.15 | Updated the rated load in the specifications |
| V2.0 | 2024/10/15 |  |
| V3.0 | 2025/12/03 |  |
| V4.0 | 2026/04/29 | Added the CANFD data link layer and application layer protocols |
| V4.1 | 2026/12/10 | Added 4.2.3 Control modes: control structure and default parameters of position mode and cascade (series) mode, and how they relate to MIT mode |
| V4.2 | 2026/12/14 | Updated specifications: maximum current 5A@24V, 120W; added the power adapter (48V, 3.34A, 180W MAX); index finger swing -10° to 10°; thumb joint 0 range 0° to 105° and joint 1 range -40° to 90°, with the joint range figure updated; fixed typos |


## **1. Product Overview**

### **1.1 Product description**

XHAND1 is a fully direct-drive, humanoid five-finger dexterous hand developed in-house by RobotEra. Full direct drive, fast teleoperation, backdrivable joints and a design made for reinforcement learning set a new industry standard for humanoid five-finger hands. XHAND1 has 12 active degrees of freedom: 3 each in the thumb and index finger, and 2 in each of the other three fingers. The index finger can also swing sideways, so the hand can reproduce complex human hand movements.

Each XHAND1 finger has a high-resolution tactile array sensor (more than 100 points) that provides accurate three-axis force and temperature data. It senses tangential force, object edges and shape, hardness and temperature, for more precise interaction with the environment. XHAND1 also has a strong grip: up to 80 N of grip force and a maximum load of up to 25 kg with one hand. It can handle tasks from fine manipulation to carrying heavy objects, in many complex applications.

![XHAND1 next to a human hand](images/product-manual-en/F0aBbg0rwoaSEzxig8ac2p2Un0O.png)

### **1.2 Product features**

- **Fully direct-drive joints:** every finger joint is driven by its own motor and gears, so each joint is controlled independently.
- **High degrees of freedom:** 12 active degrees of freedom (DoF), with 3 each in the thumb and index finger and 2 in each of the other three fingers. With index finger swing and a wide thumb range of motion, the hand can reproduce many precise human grasps.
- **High-resolution tactile sensors (optional):** each finger can be fitted with a high-resolution tactile sensor (more than 100 points) that wraps 270° around the fingertip and provides accurate three-axis force and temperature data. It senses tangential force as well as pressure, and its high spatial resolution captures object edges and shape.
- **Strong grip:** maximum grip force of 80 N and maximum load of 25 kg (palm up).
- **Ready for robot learning:** the full reinforcement learning and imitation learning workflow has been validated with robot arms and robots.

### **1.3 Software support**

- **Software development kit (SDK):** C++ and Python SDKs for Ubuntu, plus ROS packages.
- **Teleoperation:** Apple Vision Pro teleoperation is free of charge. Meta Quest teleoperation and MANUS Pro gloves are available for a fee.
- **Embedded development:** a standard evaluation application for the host computer supports debugging and embedded system development.


## **3. Technical Specifications**

### **3.1 Specifications**


| Item | Value |
|-|-|
| Model | 2L32 (left hand)<br>2R32 (right hand) |
| Active degrees of freedom | 12 |
| Weight | 1.1 kg |
| Dimensions | 190.36 × 94 × 47 mm |
| Minimum grasp diameter | 16 mm |
| Fingertip repeat positioning accuracy | ±0.2 mm |
| Fingertip force | 15 N |
| Maximum grasp weight (palm facing left, gripping an upright 5 cm diameter water bottle) | 8 kg |
| Operating voltage | 24–72 V |
| Quiescent current | 0.15 A @ 48 V, 7 W |
| Maximum current | 5 A @ 24 V, 120 W max |
| Power adapter | 48 V, 3.34 A, 180 W max |
| Communication interfaces | RS485 (USB), EtherCAT |
| Open/close repetition rate | ≥2 Hz |


### **3.2 Dimensions and joint ranges**

<table class="grid"><tr><td width="59%" valign="top"><img src="images/product-manual-en/ZyzDbHmW6o29STxjppLct7jZnvg.png" alt="XHAND1 dimension drawing: front, side and wrist flange views, in millimetres"></td><td width="41%" valign="top"><img src="../media/joint-range-en.png" alt="XHAND1 joint ranges: four fingers 0° to 110°, thumb bend -40° to 90° and 0° to 90°, thumb rotation 0° to 105°, index finger swing -10° to 10°"></td></tr></table>


| Joint | Degrees |  | Radians |  | Notes |
|-|-|-|-|-|-|
|  | Min | Max | Min | Max |  |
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


### **3.3 Electrical interface and communication**

The hand has one connector, type DF62B-13EP-2.2C. The pins are defined as follows (viewed from the front of the terminals).

![DF62B-13EP-2.2C connector with contacts 1 to 13](images/product-manual-en/SCmFbSryeoK5LAxkDfZcEqJensc.png)

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td vertical-align="middle">Interface</td><td colspan="2" vertical-align="middle">Pin definition</td></tr><tr><td rowspan="3" vertical-align="middle">RS485</td><td vertical-align="middle">8</td><td>485_SD_P</td></tr><tr><td vertical-align="middle">9</td><td>485_SD_N</td></tr><tr><td>10</td><td>GND</td></tr><tr><td rowspan="2" vertical-align="middle">Power supply</td><td vertical-align="middle">6</td><td>POWER</td></tr><tr><td vertical-align="middle">7</td><td>GND</td></tr><tr><td rowspan="5" vertical-align="middle">EtherCAT</td><td vertical-align="middle">4</td><td>RA_N</td></tr><tr><td vertical-align="middle">3</td><td>TA_P</td></tr><tr><td vertical-align="middle">5</td><td>RA_P</td></tr><tr><td vertical-align="middle">2</td><td>TA_N</td></tr><tr><td vertical-align="middle">1</td><td>SHELL1</td></tr><tr><td rowspan="3" vertical-align="middle">CANFD<br/>(needs the matching cable and firmware)</td><td>11</td><td>FDCAN_L</td></tr><tr><td>12</td><td>FDCAN_H</td></tr><tr><td>13</td><td>FDCAN_T</td></tr></tbody></table>

### **3.4 Mechanical mounting**

The wrist is fastened with 8 M3 screws arranged in a circle. After the hand is mounted on its base, the cable can be routed out from the side.

![Wrist flange drawing showing the mounting holes and dimensions](images/product-manual-en/JDvybEQ07o8SATx1niWcfTpEnyb.png)

### 3.5 Placement

To avoid damaging the cable, place the hand as shown below.

**Do not place the hand with its back facing down.**

![How to put down the hand so that the cable is not damaged](images/product-manual-cn/C69VbTSFAoZd75xbsmCcd8qknjd.jpg)


## **4. Communication Protocol**

### 4.1 Protocol overview

The host computer communicates with the hand over RS485 and EtherCAT. Communication is either real-time or non-real-time.

Real-time communication carries the data with which the host computer controls hand motion. The whole hand is updated at 83 Hz. Over RS485, the downlink data contains the control data for all finger joints, and the uplink data contains the state of all finger joints and the data of all fingertip sensors. One exchange completes within 12 ms. Over EtherCAT, control commands use PDO. In each PDO exchange, the downlink data contains the control data for one joint, and the uplink data contains the state of that same joint and the data of one fingertip sensor. One exchange takes 1 ms, so the 12 joints of the hand take 12 ms in total.

Non-real-time communication is used by the host computer to read and write the parameters of the hand. It is request and response: the host computer sends a command, and the hand parses it and returns a reply frame. It can use either the RS485 channel or the EtherCAT SDO channel.

#### 4.1.1 RS485 configuration

| Start bit | Character length | Parity | Stop bit | Flow control | Byte order | Baud rate |
|-|-|-|-|-|-|-|
| 1 | 8 bits | None | 1 | None | LSB first | 3 Mbps |

#### 4.1.2 CANFD configuration

Frame format: CANFD standard frame. The CANFD ID is 11 bits long and its value is the hand ID.

Bit rate: fixed at 1 Mbps in the arbitration phase; 5 Mbps by default in the data phase.

Data field: up to 64 bytes per CANFD frame. It carries all data of the communication protocol.

Communication mode: a protocol frame longer than 64 bytes can be sent in several packets. The receiver reassembles the packets, then checks the whole frame against the CRC16 bytes in the protocol to make sure the data is correct. Communication is request and response.

#### 4.1.3 Frame format for RS485, CANFD and EtherCAT SDO

<table><colgroup><col/><col/><col/><col/><col/><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>Name</td><td colspan="2">Frame header<br/>2 bytes</td><td>Source address<br/>1 byte</td><td>Destination address<br/>1 byte</td><td>Command word<br/>1 byte</td><td colspan="2">Length<br/>2 bytes</td><td>Data<br/>N bytes</td><td colspan="2">CRC<br/>2 bytes</td></tr><tr><td>Value</td><td>0x55</td><td>0xAA</td><td>0~255</td><td>0~255</td><td>0~255</td><td>L</td><td>H</td><td></td><td>L</td><td>H</td></tr></tbody></table>

Every node in the system has its own ID, which is unique and does not change. 0xFF is the broadcast ID.

Source address: the sender of the data frame.

Destination address: the receiver of the data frame.

Length: the length of the data segment.

CRC: calculated with CRC16 over all bytes from the frame header to the end of the data segment, as in this code:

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

#### 4.1.4 ID assignment

The hand ID is 0 by default. If several hands are connected to one system, give each hand a different ID.

A hand consists of 1 communication board (data transfer), 12 finger joint units (grasping motion) and 5 fingertip pressure sensors. Each unit has a different ID that identifies it in communication.

Host ID: fixed at 0xFE.

Communication board ID: the hand ID with its highest bit set to 1 (hand ID | 0x80). The hand ID is stored in the communication board.

Finger joint and pressure sensor IDs:

| Name | ID | Name | ID | Name | ID | Name | ID | Name | ID |
|-|-|-|-|-|-|-|-|-|-|
| Thumb rotation | 0 | Index swing | 3 | Middle joint 1 | 6 | Ring joint 1 | 8 | Little joint 1 | 10 |
| Thumb joint 1 | 1 | Index joint 1 | 4 | Middle joint 2 | 7 | Ring joint 2 | 9 | Little joint 2 | 11 |
| Thumb joint 2 | 2 | Index joint 2 | 5 |  |  |  |  |  |  |
| Thumb sensor | 0x11 | Index sensor | 0x12 | Middle sensor | 0x13 | Ring sensor | 0x14 | Little sensor | 0x15 |

### 4.2 Real-time communication (hand motion control)

#### 4.2.1 EtherCAT PDO protocol

PDOs carry periodic data (1 ms cycle) that is updated in real time. There are receive PDOs (RxPDO) and transmit PDOs (TxPDO).

The PDO data is listed below. It must be aligned to 2 bytes.

<table><colgroup><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>Direction</td><td>Object</td><td>Data</td><td>Type</td><td>Name</td></tr><tr><td rowspan="18">RxPDO</td><td rowspan="18">index: 0x6001<br/>Subindex: 0</td><td>Cur_id</td><td>uint8_t</td><td>Finger joint ID</td></tr><tr><td>sensor_id</td><td>uint8_t</td><td>Fingertip pressure sensor ID</td></tr><tr><td>Current_pos</td><td>float</td><td>Current joint position, in radians</td></tr><tr><td>Cur_torq</td><td>uint16_t</td><td>Real-time joint torque (current)</td></tr><tr><td>raw_position</td><td>uint16_t</td><td>High 12 bits: raw position (0~4096); low 4 bits: control_mode. Most significant bits first</td></tr><tr><td>temperature</td><td>uint16_t</td><td>High 8 bits: palm board temperature; low 8 bits: joint board temperature</td></tr><tr><td>commboard_err</td><td>uint16_t</td><td>Communication board error code</td></tr><tr><td>jonitboard_err</td><td>uint16_t</td><td>Joint board error code</td></tr><tr><td>tipboard_err</td><td>uint16_t</td><td>Fingertip board error code</td></tr><tr><td>default5</td><td>uint16_t</td><td>Reserved</td></tr><tr><td>default6</td><td>uint16_t</td><td>Reserved</td></tr><tr><td>default7</td><td>uint16_t</td><td>Reserved</td></tr><tr><td>FX</td><td>int8_t</td><td>Resultant force of the fingertip sensor in the x direction</td></tr><tr><td>FY</td><td>int8_t</td><td>Resultant force of the fingertip sensor in the y direction</td></tr><tr><td>FZ</td><td>uint8_t</td><td>Resultant force of the fingertip sensor in the z direction</td></tr><tr><td>forces[3*120]</td><td>uint8_t[3*120]</td><td>Forces in the x, y and z directions at the 120 taxels of the fingertip sensor</td></tr><tr><td>temp[20]</td><td>uint8_t[20]</td><td>Temperatures at the 20 temperature points of the fingertip sensor</td></tr><tr><td>tempture</td><td>uint8_t</td><td>Combined temperature of the fingertip sensor</td></tr><tr><td rowspan="11">TxPDO</td><td rowspan="11">index: 0x7001<br/>Subindex: 0</td><td>id</td><td>uint16_t</td><td>Finger joint ID</td></tr><tr><td>kp</td><td>int16_t</td><td>Proportional gain</td></tr><tr><td>ki</td><td>int16_t</td><td>Integral gain</td></tr><tr><td>kd</td><td>int16_t</td><td>Derivative gain</td></tr><tr><td>position</td><td>float</td><td>Target position</td></tr><tr><td>tor_max</td><td>uint16_t</td><td>Joint torque limit</td></tr><tr><td>mode</td><td>uint16_t</td><td>Joint motion mode (default: 3)<br/>1: parallel mode<br/>2: cascade mode<br/>3: position mode (see 4.2.3 Control modes)</td></tr><tr><td>res0</td><td>uint16_t</td><td>Reserved</td></tr><tr><td>res1</td><td>uint16_t</td><td>Reserved</td></tr><tr><td>res2</td><td>uint16_t</td><td>Reserved</td></tr><tr><td>res3</td><td>uint16_t</td><td>Reserved</td></tr></tbody></table>

#### 4.2.2 RS485 and CANFD real-time control protocol

Real-time transfer with a 12 ms cycle. The host computer sends the target parameters of the finger joints, and the hand returns the current position and torque. Command word: 0x02.

Command frame, host to hand:

<table><colgroup><col/><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td colspan="2">Field</td><td>Length</td><td>Value</td><td>Description</td><td>Type</td><td></td></tr><tr><td colspan="2">Frame header</td><td>2B</td><td>0x55AA</td><td>Frame header</td><td>uint16_t</td><td></td></tr><tr><td colspan="2">Source ID</td><td>1B</td><td>Host ID</td><td>Source ID</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">Destination ID</td><td>1B</td><td>Hand ID | 0x80</td><td>Destination ID</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">Command word</td><td>1B</td><td>0x02</td><td>Command word</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">Data segment length</td><td>2B</td><td></td><td>Data segment length</td><td>uint16_t</td><td></td></tr><tr><td rowspan="14" vertical-align="middle">Data segment<br/>(24*12 = 288B)</td><td rowspan="11" vertical-align="middle">Joint 0 target parameters<br/>(24B)</td><td>2B</td><td></td><td>Joint ID</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>kp: proportional gain</td><td>int16_t</td><td></td></tr><tr><td>2B</td><td></td><td>ki: integral gain</td><td>int16_t</td><td></td></tr><tr><td>2B</td><td></td><td>kd: derivative gain</td><td>int16_t</td><td></td></tr><tr><td>4B</td><td></td><td>position: target position (in radians)</td><td>float</td><td></td></tr><tr><td>2B</td><td></td><td>Torque limit</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>Joint motion mode (default: 3)<br/>1: parallel mode<br/>2: cascade mode<br/>3: position mode (see 4.2.3 Control modes)</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>res0: reserved</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>res1: reserved</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>res2: reserved</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>res3: reserved</td><td>uint16_t</td><td></td></tr><tr><td>Joint 1 target parameters (24B)</td><td colspan="5">Same as joint 0</td></tr><tr><td>...</td><td colspan="5">...</td></tr><tr><td>Joint 11 target parameters (24B)</td><td colspan="5">Same as joint 0</td></tr><tr><td colspan="2">CRC</td><td>2B</td><td></td><td>CRC of all bytes from the frame header to the end of the data segment</td><td>uint16_t</td><td></td></tr></tbody></table>

Reply frame, hand to host:

<table><colgroup><col/><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td colspan="2">Field</td><td>Length</td><td>Value</td><td>Description</td><td>Type</td><td></td></tr><tr><td colspan="2">Frame header</td><td>2B</td><td>0x55AA</td><td>Frame header</td><td>uint16_t</td><td></td></tr><tr><td colspan="2">Source ID</td><td>1B</td><td>Hand ID | 0x80</td><td>Source ID</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">Destination ID</td><td>1B</td><td>Host ID</td><td>Destination ID</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">Command word</td><td>1B</td><td>0x02</td><td>Command word</td><td>uint8_t</td><td></td></tr><tr><td colspan="2">Data segment length</td><td>2B</td><td></td><td>Data segment length</td><td>uint16_t</td><td></td></tr><tr><td rowspan="23" vertical-align="middle">Data segment<br/>(24*12 + 384*5 = 2208B)</td><td rowspan="12" vertical-align="middle">Joint 0 current state<br/>(24B)</td><td>1B</td><td></td><td>Joint ID</td><td>uint8_t</td><td></td></tr><tr><td>1B</td><td></td><td>Sensor ID</td><td>uint8_t</td><td></td></tr><tr><td>4B</td><td></td><td>Current position (in radians)</td><td>float</td><td></td></tr><tr><td>2B</td><td></td><td>Current torque</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>Raw position and control mode</td><td>uint16_t</td><td>High 12 bits: raw position (0~4096); low 4 bits: control_mode. Most significant bits first</td></tr><tr><td>2B</td><td></td><td>Temperature</td><td>uint16_t</td><td>High 8 bits: palm board temperature; low 8 bits: joint board temperature</td></tr><tr><td>2B</td><td></td><td>Communication board error code</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>Joint board error code</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>Fingertip board error code</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>default5</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>default6</td><td>uint16_t</td><td></td></tr><tr><td>2B</td><td></td><td>default7</td><td>uint16_t</td><td></td></tr><tr><td>Joint 1 current state (24B)</td><td colspan="5">Same as joint 0</td></tr><tr><td>...</td><td colspan="5">...</td></tr><tr><td>Joint 11 current state (24B)</td><td colspan="5">Same as joint 0</td></tr><tr><td rowspan="6" vertical-align="middle">Fingertip sensor 0x11 data<br/>(384B)</td><td>1B</td><td></td><td>FX: resultant force in the x direction</td><td>int8_t</td><td></td></tr><tr><td>1B</td><td></td><td>FY: resultant force in the y direction</td><td>int8_t</td><td></td></tr><tr><td>1B</td><td></td><td>FZ: resultant force in the z direction</td><td>uint8_t</td><td></td></tr><tr><td>3*120B</td><td></td><td>Forces in the x, y and z directions at the 120 taxels</td><td>uint8_t</td><td></td></tr><tr><td>20B</td><td></td><td>Temperatures at the 20 temperature points</td><td>uint8_t</td><td></td></tr><tr><td>1B</td><td></td><td>Combined temperature</td><td>uint8_t</td><td></td></tr><tr><td>...</td><td colspan="5">...</td></tr><tr><td>Fingertip sensor 0x15 data (384B)</td><td colspan="5">Same as fingertip sensor 0x11</td></tr><tr><td colspan="2">CRC</td><td>2B</td><td></td><td>CRC of all bytes from the frame header to the end of the data segment</td><td>uint16_t</td><td></td></tr></tbody></table>

#### 4.2.3 Control modes

XHAND1 as delivered provides two control modes: position mode and cascade (series) mode. The mode numbers used in the protocol fields are as follows.

| Mode number | Mode | Control structure | Feed-forward torque | Description |
|-|-|-|-|-|
| 1 | Parallel mode | — | — | Low-level mode, not available in delivered hands |
| 2 | Cascade (series) mode | Position loop + closed current loop | Supported | Stable torque stiffness at high speed; behaves closer to MIT mode |
| 3 | Position mode (default) | Fixed-point PD position loop; output used directly as PWM | Not supported | With default parameters, roughly an MIT mode with only the Kp term |

**Position mode**

- The position loop is a fixed-point PD controller. Factory defaults: Kp = 100, Kd = 0.
- The position-loop output is low-pass filtered and used directly as the PWM duty cycle. There is no current loop.
- The integral term is limited to 0, so the Ki field in the protocol is not used. Values sent in it have no effect.
- Feed-forward torque is not supported.
- At low speed and while the PWM is not saturated, the output torque roughly follows the position error, so the joint behaves approximately like a spring with no damping and no feed-forward. At high speed, back-EMF reduces the current for the same position error, and once the PWM saturates this proportional relationship no longer holds, so the torque stiffness changes.
- With the default parameters, position mode can therefore be treated as an MIT mode with only the Kp term. Under normal conditions it behaves close to MIT control.

**Cascade (series) mode**

- Adds a closed current loop to the position loop and supports feed-forward torque.
- It avoids the torque-stiffness deviation of the position loop at high speed, gives more consistent torque during fast back-and-forth motion, and can behave closer to MIT control.

**Notes**

- Feed-forward torque is provided by a separate feed-forward mode, which is not available in the current version. Position mode does not support feed-forward.
- In motion control, the usual practice is to compute the torque to apply from the position error, and the MIT control mode of the robot modules also sets the feed-forward term to zero. Position mode can therefore be treated as a simplified MIT mode in most conditions.


### 4.3 Non-real-time protocol

#### 4.3.1 EtherCAT SDO for non-periodic data

Object dictionary index: 0x8001

Subindex 0x01: SDO read index, length 256 bytes

Subindex 0x02: SDO write index, length 4096 + 128 bytes

The transferred data is compatible with the RS485 protocol, that is, the frame format in section 4.1.

#### 4.3.2 Error code report (command word 0x00)

Reply frame, hand to host:

| Field | Length | Value | Description | Type |  |
|-|-|-|-|-|-|
| Frame header | 2B | 0x55AA | Frame header | uint16_t |  |
| Source ID | 1B |  | Source ID | uint8_t |  |
| Destination ID | 1B | Host ID | Destination ID | uint8_t |  |
| Command word | 1B | 0x00 | Command word | uint8_t |  |
| Data segment length | 2B | 2 | Data segment length | uint16_t |  |
| Data segment | 2B |  | Error code | uint16_t |  |
| CRC | 2B |  | CRC of all bytes from the frame header to the end of the data segment | uint16_t |  |

##### **Error codes**

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td vertical-align="middle"><b>Name</b></td><td vertical-align="middle"><b>Code</b></td><td vertical-align="middle"><b>Meaning</b></td><td><b>What to do</b></td></tr><tr><td>ERROR_ID</td><td>300</td><td>Wrong communication ID: it does not match the local ID</td><td>Check the destination ID byte in the data sent by the host computer</td></tr><tr><td>ERROR_CMD</td><td>301</td><td>Wrong command: the command does not exist</td><td>Check the command byte in the data sent by the host computer</td></tr><tr><td>ERROR_COMMUNICATION</td><td>302</td><td>Communication error: protocol error or failed check</td><td>Check the frame header bytes in the data sent by the host computer</td></tr><tr><td>ERROR_DATA_LEN</td><td>303</td><td>Wrong data segment length</td><td>Check the length of the joint target data in the real-time data sent by the host computer</td></tr><tr><td>ERROR_BOOT_CMD</td><td>306</td><td>Wrong command in boot mode: the command does not exist</td><td>In boot mode, check whether the host computer sent any command other than the update commands</td></tr><tr><td>ERROR_CRC_ERROR</td><td>307</td><td>CRC error in the communication data</td><td>Check the CRC bytes in the data sent by the host computer</td></tr><tr><td>ERROR_DEVICE_DISCONNECT</td><td>308</td><td>A joint board or sensor board is disconnected</td><td>Check the CRC bytes in the data sent by the host computer</td></tr><tr><td colspan="4">Joint board error codes</td></tr><tr><td>ERROR_PARAM_INIT</td><td>101</td><td>Flash parameters could not be initialized</td><td>Flash the firmware again</td></tr><tr><td>ERROR_TEMP_PROCTCED</td><td>103</td><td>Joint board over temperature: above the safe limit</td><td>Turn off the power and let the hand cool down</td></tr><tr><td>ERROR_MOTION_MODE</td><td>104</td><td>Received a wrong operating mode</td><td>Turn the power off and on again</td></tr><tr><td>ERROR_PARAM_OUTOF_RANGE</td><td>105</td><td>Control parameters are outside the allowed range</td><td>Check the range of the control parameters you send</td></tr><tr><td>ERROR_NOFLASHPARAM</td><td>106</td><td>Flash parameters could not be read: there are no preset parameters</td><td>Flash the parameters again</td></tr><tr><td>ERROR_COMMUNICATION</td><td>107</td><td>Communication lost (detected and reported by the communication board)</td><td>The communication cable is disconnected. Check the cable</td></tr><tr><td>ERROR_CMD</td><td>108</td><td>Wrong command: received a command that does not exist</td><td>Check the command byte in the data sent by the host computer</td></tr><tr><td>ERROR_POSITION_RAW</td><td>109</td><td>The raw voltage of the position signal is outside the normal range</td><td>The position sensor is damaged. Replace it</td></tr><tr><td>ERROR_CURRENT_PROCTED</td><td>110</td><td>The current was above the set threshold for more than 500 ms (overcurrent warning)</td><td>Overcurrent. Check whether the joint is jammed</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td colspan="4">Sensor board (fingertip) error codes</td></tr><tr><td>ERROR_READ_TOTAL_FORCE</td><td>200</td><td>Could not read the resultant force from the sensor</td><td>Check the sensor cable. If the cable is fine, the sensor is damaged</td></tr><tr><td>ERROR_READ_FORCES</td><td>201</td><td>Could not read the distributed forces from the sensor</td><td>Check the sensor cable. If the cable is fine, the sensor is damaged</td></tr><tr><td>ERROR_READ_TEMP</td><td>202</td><td>Could not read the temperature from the sensor</td><td>Check the sensor cable. If the cable is fine, the sensor is damaged</td></tr><tr><td>ERROR_CALIBRIATE</td><td>203</td><td>Sensor calibration failed</td><td>Check the sensor cable. If the cable is fine, the sensor is damaged</td></tr><tr><td>ERROR_CMD</td><td>205</td><td>Wrong command: the command does not exist</td><td>Check the command byte in the data sent by the host computer</td></tr><tr><td>ERROR_COMMUNICATION</td><td>207</td><td>Communication lost (detected and reported by the communication board)</td><td>Check the cable of the sensor adapter board</td></tr></tbody></table>

#### 4.3.3 Save user parameters to flash (command word 0x05)

Command frame, host to hand:

| Field | Length | Value | Description | Type |  |
|-|-|-|-|-|-|
| Frame header | 2B | 0x55AA | Frame header | uint16_t |  |
| Source ID | 1B | Host ID | Source ID | uint8_t |  |
| Destination ID | 1B | Hand ID \| 0x80 | Destination ID | uint8_t |  |
| Command word | 1B | 0x05 | Command word | uint8_t |  |
| Data segment length | 2B | 0 | Data segment length | uint16_t |  |
| Data segment | 0B | None |  |  |  |
| CRC | 2B |  | CRC of all bytes from the frame header to the end of the data segment | uint16_t |  |

Reply frame, hand to host:

| Field | Length | Value | Description | Type |  |
|-|-|-|-|-|-|
| Frame header | 2B | 0x55AA | Frame header | uint16_t |  |
| Source ID | 1B | Hand ID \| 0x80 | Source ID | uint8_t |  |
| Destination ID | 1B | Host ID | Destination ID | uint8_t |  |
| Command word | 1B | 0x05 | Command word | uint8_t |  |
| Data segment length | 2B | 2 | Data segment length | uint16_t |  |
| Data segment | 2B |  | 0x0010: success  <br/>0x0000: failure | uint16_t |  |
| CRC | 2B |  | CRC of all bytes from the frame header to the end of the data segment | uint16_t |  |

#### 4.3.4 Zero a fingertip sensor (command word 0x12)

Command frame, host to hand:

| Field | Length | Value | Description | Type |  |
|-|-|-|-|-|-|
| Frame header | 2B | 0x55AA | Frame header | uint16_t |  |
| Source ID | 1B | Host ID | Source ID | uint8_t |  |
| Destination ID | 1B | Fingertip sensor ID | Destination ID | uint8_t |  |
| Command word | 1B | 0x12 | Command word | uint8_t |  |
| Data segment length | 2B |  | Data segment length | uint16_t |  |
| Data segment | 0B | None |  |  |  |
| CRC | 2B |  | CRC of all bytes from the frame header to the end of the data segment | uint16_t |  |

Reply frame, hand to host:

| Field | Length | Value | Description | Type |  |
|-|-|-|-|-|-|
| Frame header | 2B | 0x55AA | Frame header | uint16_t |  |
| Source ID | 1B | Fingertip sensor ID | Source ID | uint8_t |  |
| Destination ID | 1B | Host ID | Destination ID | uint8_t |  |
| Command word | 1B | 0x12 | Command word | uint8_t |  |
| Data segment length | 2B | 0 | Data segment length | uint16_t |  |
| Data segment | 0B | None |  |  |  |
| CRC | 2B |  | CRC of all bytes from the frame header to the end of the data segment | uint16_t |  |

#### 4.3.5 Read version numbers (command word 0x13)

Command frame, host to hand:

| Field | Length | Value | Description | Type |  |
|-|-|-|-|-|-|
| Frame header | 2B | 0x55AA | Frame header | uint16_t |  |
| Source ID | 1B | Host ID | Source ID | uint8_t |  |
| Destination ID | 1B |  | Destination ID | uint8_t |  |
| Command word | 1B | 0x13 | Command word | uint8_t |  |
| Data segment length | 2B |  | Data segment length | uint16_t |  |
| Data segment | 0B | None |  |  |  |
| CRC | 2B |  | CRC of all bytes from the frame header to the end of the data segment | uint16_t |  |

Reply frame, hand to host:

| Field | Length | Value | Description | Type |  |
|-|-|-|-|-|-|
| Frame header | 2B | 0x55AA | Frame header | uint16_t |  |
| Source ID | 1B |  | Source ID | uint8_t |  |
| Destination ID | 1B | Host ID | Destination ID | uint8_t |  |
| Command word | 1B | 0x13 | Command word | uint8_t |  |
| Data segment length | 2B | 8 | Data segment length | uint16_t |  |
| Data segment | 8B |  | First 4 bytes: software version  <br/>Last 4 bytes: hardware version  <br/>Both versions are encoded as follows:  <br/>bits 24\~31: major_ver  <br/>bits 16\~23: minor_ver  <br/>bits 0\~15: release_ver  <br/>Version number: major_ver.minor_ver.release_ver |  |  |
| CRC | 2B |  | CRC of all bytes from the frame header to the end of the data segment | uint16_t |  |

#### 4.3.6 Reset and restart the firmware (command word 0x14)

Command frame, host to hand:

| Field | Length | Value | Description | Type |  |
|-|-|-|-|-|-|
| Frame header | 2B | 0x55AA | Frame header | uint16_t |  |
| Source ID | 1B | Host ID | Source ID | uint8_t |  |
| Destination ID | 1B |  | Destination ID | uint8_t |  |
| Command word | 1B | 0x14 | Command word | uint8_t |  |
| Data segment length | 2B |  | Data segment length | uint16_t |  |
| Data segment | 0B | None |  |  |  |
| CRC | 2B |  | CRC of all bytes from the frame header to the end of the data segment | uint16_t |  |

The hand resets its firmware and sends no reply.

#### 4.3.7 Read registers (command word 0x15)

Command frame, host to hand:

<table><colgroup><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>Field</td><td>Length</td><td>Value</td><td>Description</td><td>Type</td><td></td></tr><tr><td>Frame header</td><td>2B</td><td>0x55AA</td><td>Frame header</td><td>uint16_t</td><td></td></tr><tr><td>Source ID</td><td>1B</td><td>Host ID</td><td>Source ID</td><td>uint8_t</td><td></td></tr><tr><td>Destination ID</td><td>1B</td><td>Hand ID | 0x80</td><td>Destination ID</td><td>uint8_t</td><td></td></tr><tr><td>Command word</td><td>1B</td><td>0x15</td><td>Command word</td><td>uint8_t</td><td></td></tr><tr><td>Data segment length</td><td>2B</td><td></td><td>Data segment length</td><td>uint16_t</td><td></td></tr><tr><td rowspan="2">Data segment</td><td rowspan="2">4B</td><td></td><td>Index: first register index</td><td>uint16_t</td><td></td></tr><tr><td></td><td>Length: number of registers</td><td>uint16_t</td><td></td></tr><tr><td>CRC</td><td>2B</td><td></td><td>CRC of all bytes from the frame header to the end of the data segment</td><td>uint16_t</td><td></td></tr></tbody></table>

Reply frame, hand to host:

<table><colgroup><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>Field</td><td>Length</td><td>Value</td><td>Description</td><td>Type</td><td></td></tr><tr><td>Frame header</td><td>2B</td><td>0x55AA</td><td>Frame header</td><td>uint16_t</td><td></td></tr><tr><td>Source ID</td><td>1B</td><td>Hand ID | 0x80</td><td>Source ID</td><td>uint8_t</td><td></td></tr><tr><td>Destination ID</td><td>1B</td><td>Host ID</td><td>Destination ID</td><td>uint8_t</td><td></td></tr><tr><td>Command word</td><td>1B</td><td>0x15</td><td>Command word</td><td>uint8_t</td><td></td></tr><tr><td>Data segment length</td><td>2B</td><td>8</td><td>Data segment length</td><td>uint16_t</td><td></td></tr><tr><td rowspan="2">Data segment</td><td rowspan="2">nB</td><td></td><td>Index: first register index</td><td>uint16_t</td><td></td></tr><tr><td></td><td>Data: register data</td><td>uint8_t[]</td><td></td></tr><tr><td>CRC</td><td>2B</td><td></td><td>CRC of all bytes from the frame header to the end of the data segment</td><td>uint16_t</td><td></td></tr></tbody></table>

#### 4.3.8 Write registers (command word 0x16)

**After writing registers, send the “Save user parameters to flash” command (command word 0x05) to store them in flash. Otherwise the previous values return after a restart.**

Command frame, host to hand:

<table><colgroup><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>Field</td><td>Length</td><td>Value</td><td>Description</td><td>Type</td><td></td></tr><tr><td>Frame header</td><td>2B</td><td>0x55AA</td><td>Frame header</td><td>uint16_t</td><td></td></tr><tr><td>Source ID</td><td>1B</td><td>Host ID</td><td>Source ID</td><td>uint8_t</td><td></td></tr><tr><td>Destination ID</td><td>1B</td><td>Hand ID | 0x80</td><td>Destination ID</td><td>uint8_t</td><td></td></tr><tr><td>Command word</td><td>1B</td><td>0x16</td><td>Command word</td><td>uint8_t</td><td></td></tr><tr><td>Data segment length</td><td>2B</td><td></td><td>Data segment length</td><td>uint16_t</td><td></td></tr><tr><td rowspan="2">Data segment</td><td rowspan="2">nB</td><td></td><td>Index: first register index</td><td>uint16_t</td><td></td></tr><tr><td></td><td>Data: register data</td><td>uint8_t[]</td><td></td></tr><tr><td>CRC</td><td>2B</td><td></td><td>CRC of all bytes from the frame header to the end of the data segment</td><td>uint16_t</td><td></td></tr></tbody></table>

Reply frame, hand to host:

| Field | Length | Value | Description | Type |  |
|-|-|-|-|-|-|
| Frame header | 2B | 0x55AA | Frame header | uint16_t |  |
| Source ID | 1B | Hand ID \| 0x80 | Source ID | uint8_t |  |
| Destination ID | 1B | Host ID | Destination ID | uint8_t |  |
| Command word | 1B | 0x16 | Command word | uint8_t |  |
| Data segment length | 2B | 8 | Data segment length | uint16_t |  |
| Data segment | 2B |  | 0x0010: success  <br/>0x0000: failure | uint16_t |  |
| CRC | 2B |  | CRC of all bytes from the frame header to the end of the data segment | uint16_t |  |

##### Register list

| Register (byte) | Content | Access | Notes |
|-|-|-|-|
| 0\~19 | reserved |  |  |
| 20 | Left or right hand | Read only | Left hand: 'L' or 'l'; right hand: 'R' or 'r' |
| 21\~52 | SN | Read only |  |
| 53 | Hand ID | Read/write |  |
| 54\~85 | Hand name | Read/write |  |
| 86\~205 | Calibration parameters | Read/write | typedef struct {  <br/>    int16_t position_stretching[12];  <br/>    int16_t position_closing[12];  <br/>    int16_t position_zero[12];  <br/>    int16_t position_init[12];  <br/>    int8_t  angle_stretching[12];  <br/>    int8_t  angle_closing[12];  <br/>}\_\_attribute\_\_((packed))  HandParam_t; |
| 206\~255 | reserved |  |  |


## **5. Legal Notice**

1\. The copyright in this product manual, in the text, graphics, photographs and other works that present the products of our company (Beijing Xingdongjiyuan Co. Ltd.), and in the accompanying software belongs to our company. Without our permission, no organization or individual may exercise this copyright. In particular, but without limitation, the following acts are not allowed:

(1) publishing, registering, copying, disseminating or distributing this product manual or the text, graphics, photographs or software in it;

(2) intentionally deleting or changing the content or layout of this product manual;

(3) making this product manual available to the public while knowing, or when one should have known, that its content or layout has been deleted or changed without permission.

2\. Product implementation details and business information that are not disclosed in this product manual are trade secrets of our company (Beijing Xingdongjiyuan Co. Ltd.). Without our permission, no organization or individual may infringe these trade secrets by:

(1) obtaining them by theft, bribery, fraud, coercion, electronic intrusion or other improper means;

(2) disclosing, using or allowing others to use trade secrets obtained by the means in item (1);

(3) disclosing, using or allowing others to use trade secrets in one's possession, in breach of a confidentiality obligation or of our requirements for keeping trade secrets;

(4) instigating, inducing or helping others to obtain, disclose, use or allow others to use them in breach of a confidentiality obligation or of our requirements for keeping trade secrets;

(5) obtaining, disclosing, using or allowing others to use them while knowing, or when one should have known, that an employee or former employee of our company, or another organization or individual, has committed any of the unlawful acts in items (1) to (4).
