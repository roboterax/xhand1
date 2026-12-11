# XHAND1 / 1 Lite + Unitree G1 Integration Guide

> Products: XHAND1 and XHAND1 Lite
> 
> Platform: Unitree G1

## Connection Overview

Each of the two XHAND1 hands must be connected to the power and communication interfaces on the G1 body.

For wiring and interface details, see "Chapter 2: Hardware Configuration and Assembly".

![](images/g1-integration-en/O4PfbnoU7oOFcAxR3z5cwGj0ngg.png)


## Hardware Configuration and Assembly

### Required Components

<table><colgroup><col/><col/><col/><col/><col/><col/></colgroup><thead><tr><th vertical-align="top">No.</th><th vertical-align="top">Name</th><th vertical-align="top">Qty</th><th vertical-align="top">Specification / Notes</th><th vertical-align="top">Illustration</th><th vertical-align="top">Attachments</th></tr></thead><tbody><tr><td vertical-align="top">1</td><td vertical-align="top">Adapter harness</td><td vertical-align="top">1 set</td><td vertical-align="top">XHAND supports several control modes depending on the use case, each with its own wiring. See the installation steps.</td><td vertical-align="top"><table class="grid"><tr><td width="50%" valign="top"><p>Harness 1</p><img src="images/g1-integration-en/VOb8bN905orgj3xorO1cf1fUnJc.png" alt=""></td><td width="50%" valign="top"><p>Harness 2</p><img src="images/g1-integration-en/NddFbA8hUoMjJQxBH6Qchhh9nIh.png" alt=""><p></p></td></tr></table></td><td vertical-align="top"><blockquote class="callout">💡 <p>3D-printed parts may lack structural strength, so the XHAND–G1 connection could come loose. Machined metal parts are strongly recommended for a stable and safe connection.</p></blockquote></td></tr><tr><td vertical-align="top">2</td><td vertical-align="top">XHAND1–G1 flange</td><td vertical-align="top">2 pcs</td><td vertical-align="top">Connects the G1 wrist to the XHAND1 flange. Machined metal parts are recommended for a stable and safe connection; 3D-printed parts may come loose under load.</td><td vertical-align="top"><img src="images/g1-integration-en/DDUrbdgFyopUDGxPOv4cm0AFnSb.png" alt=""></td><td vertical-align="top"><blockquote class="callout">💡 <p>3D-printed parts may lack structural strength, so the connection could come loose. Machined parts are strongly recommended for a stable and safe connection.</p></blockquote>📎 [MH2.25_G1_adapter.STL](<attachments/g1-integration-en/MH2.25_G1_adapter.STL>) (0.4 MB)</td></tr><tr><td vertical-align="top">3</td><td vertical-align="top">Cable ties &amp; clips</td><td vertical-align="top">As needed</td><td vertical-align="top">For routing and securing cables so they are not pulled or caught while the robot moves.<ul><li>Clips: 4 recommended (2 per arm)</li><li>Cable ties: as needed.</li></ul></td><td vertical-align="top"><table class="grid"><tr><td width="35%" valign="top"><img src="images/g1-integration-en/YInzbBxIeo6PJ8xKwGScsIAanid.png" alt=""></td><td width="65%" valign="top"><img src="images/g1-integration-en/O1VYbR8sXoCVJlxhu8HcFg6bnJh.png" alt=""></td></tr></table></td><td vertical-align="top">📎 [harness_retaining_ring.STL](<attachments/g1-integration-en/harness_retaining_ring.STL>) (0.6 MB)📎 [harness_clip.STL](<attachments/g1-integration-en/harness_clip.STL>) (0.2 MB)</td></tr><tr><td vertical-align="top">4</td><td vertical-align="top">Screws (for mounting XHAND1 on G1)</td><td vertical-align="top">As needed</td><td vertical-align="top"><ol><li seq="1">Flange to XHAND1: M3×14</li><li>Clips to G1: M4×8</li></ol></td><td vertical-align="top"><table class="grid"><tr><td width="50%" valign="top"><p>M3×14</p><img src="images/g1-integration-en/XQDQb7E4Oo0Z0oxn23McmQx0nWJ.png" alt=""></td><td width="50%" valign="top"><p>M4×8</p><img src="images/g1-integration-en/AozIbKIacoZfvZxYGJsc5cj0n7f.png" alt=""></td></tr></table></td><td vertical-align="top"></td></tr><tr><td vertical-align="top">5</td><td vertical-align="top">Optional: XH07 debug harness</td><td vertical-align="top">1</td><td vertical-align="top">Extended debug cable that resists pulling and makes debugging easier (sold separately).</td><td vertical-align="top"><img src="images/g1-integration-en/E7YabtcCToGqF3xG9LUcoddPn3g.png" alt=""></td><td vertical-align="top"></td></tr></tbody></table>


### Installation Steps

#### Remove the original G1 end effector and mount XHAND (flange adapter required)

> 💡 3D-printed parts may lack structural strength, so the XHAND–G1 connection could come loose. Machined metal parts are strongly recommended for a stable and safe connection.

STEP：

📎 [G1+XHAND.zip](<attachments/g1-integration-en/G1+XHAND.zip>) (0.3 MB)

STL:

📎 [MH2.25_G1_adapter.STL](<attachments/g1-integration-en/MH2.25_G1_adapter.STL>) (0.4 MB)


![](images/g1-integration-en/T8htbAf81oWTj8xLTxjc2hjYnGf.png)


1. Remove the original end effector.
2. Mount the two XHAND1 hands on the flanges with eight M4×8 screws.
3. Use M3×14 screws to join the G1 adapter interface to the XHAND flange.


#### Wiring

Connect the left and right XHAND1 to G1 as shown below.

> 🚧 **Important**  
>  **Complete all wiring before turning on the power.**  
>  G1 has **no power-protection mechanism**. **Hot-plugging the hands while powered is prohibited** and may damage the equipment or create a safety hazard.

> 💡 **Power requirement (per hand):**  
> Recommended voltage range **DC 24 V \~ 70 V**. Make sure the power module provides a stable output with suitable over-voltage and over-current protection so that XHAND runs stably under all loads.


| Mode | Diagram | Harness | Harness diagram | Controlled by | Power | Communication | Notes |
|-|-|-|-|-|-|-|-|
| Mode 1-a |  | Harness 1 |  | G1 | G1 | RS485 |  |
| Mode 1-b |  | Harness 1 |  | G1 | G1 | EtherCAT | G1 has two Ethernet ports but only one is usable; to control two XHANDs at the same time, connect a hub. |
| Mode 2-a |  | Harness 1 |  | External PC | G1 | RS485 |  |
| Mode 2-b |  | Harness 1 |  | External PC | G1 | EtherCAT |  |
| Mode 3-a |  | Harness 2 |  | External PC | XHAND1 power adapter | RS485 |  |
| Mode 3-b |  | Harness 2 |  | External PC | XHAND1 power adapter | EtherCAT |  |


#### Interface Description

The XHAND1 and G1 interfaces are described below.

<table><colgroup><col/><col/></colgroup><tbody><tr><td vertical-align="top"><b>XHAND interfaces</b></td><td vertical-align="top"><b>G1 interfaces</b></td></tr><tr><td vertical-align="top"><blockquote><p>See the download center:<br/><a href="https://www.robotera.com/download.html"><u>https://www.robotera.com/download.html</u></a></p></blockquote><img src="images/g1-integration-en/UTO8bYvfSo27Ehx7QSMcMhfcnxg.png" alt=""></td><td vertical-align="top"><blockquote><p>Source of the G1 interface description: https://support.unitree.com/home/en/G1_developer/about_G1</p></blockquote><img src="images/g1-integration-en/Mpfebq2MFo4vKKxap3LcfQVcnRe.png" alt=""></td></tr></tbody></table>


#### Configure the software after confirming connections and power

✅ Before starting the software configuration, make sure every connector is firmly secured, the power supply is stable and the devices power on normally.


## Software Configuration and Deployment

### Mode 1: G1 controls XHAND1

> [G1 onboard computer](https://support.unitree.com/home/en/G1_developer/about_G1)
> 
> Compute platform: Jetson Orin NX
> 
> CPU architecture: Arm® Cortex®-A78AE

Control software: ARM build of the SDK

**💻 If you do not have this SDK build yet, contact a RobotEra pre-sales engineer for the download and deployment guide.**

1. C++ ✅ supported
2. Python ❌ not yet supported


### Mode 2: External PC controls XHAND1

Control software: x86 build of the SDK

**💻 If you do not have this SDK build yet, contact a RobotEra pre-sales engineer for the download and deployment guide.**

1. C++ ✅ supported
2. Python ✅ supported


## Reference Information

### 🦾 [Important] Payload Capacity (please read)

> 💡 **Notes:**  
> The payload figures below are theoretical reference values. Actual performance depends on **motor performance, joint posture, PID settings and the specific application**.  
> Before any high-load task, check and monitor the state of every component to make sure the robot runs stably, and verify safety and performance limits step by step where necessary.

In our tests, G1 with elbows bent held **about 2 kg** with a pair of XHAND1 hands for **about 1 minute**.  
 To protect the structural safety of the humanoid and the stability of its servo system, we strongly recommend that you:

- **Increase the load gradually from light to heavy** instead of applying a large load at once;
- **Continuously monitor motor temperature, current and joint state** to prevent overload;
- When holding heavy loads for a long time, work intermittently and avoid extreme postures.
