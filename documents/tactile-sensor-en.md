# XHAND1 Tactile Sensor Guide

> 💡 Interactive preview: https://tactile3d-uhjpkez7.manus.space/

## Module Overview

The XHAND1 tactile sensor module is a highly integrated three-dimensional tactile sensing unit that gives the dexterous hand fine-grained, comprehensive touch information. With this module, the hand can sense and respond to physical interaction with its environment and with objects, enabling more advanced manipulation intelligence.

### Main Functions

The core function of the sensor is real-time sampling and readout of tactile signals. During contact and manipulation tasks, the hand obtains key information such as object surface features and contact-force distribution. With this data the hand can better understand its working environment and adopt more precise, more adaptive interaction strategies. From fine assembly to human–robot collaboration, the tactile module significantly improves the dexterity and intelligence of the hand.


### Working Principle

The XHAND1 tactile sensor uses a semi-flexible structure and the Hall effect for precise force-distribution measurement and multi-dimensional force acquisition. Its multi-layer structure consists of an elastic layer and a rigid sensing layer for high-precision force capture. When the flexible layer contacts an object it deforms, shifting the positions of the magnetic measurement points; the rigid sensing layer records the resulting signals and processes them with integrated algorithms. The built-in hardware and algorithms keep the multi-dimensional force data largely immune to external stray magnetic fields, strong light and other interference.

> Important: Because the sensor works by detecting magnetic fields, never let it touch or come close to strongly magnetic materials. Doing so can disturb measurement accuracy or cause permanent damage.


## Module Specifications

XHAND1 uses two tactile sensor modules to suit the different finger segments.

| Parameter | T30 (thumb) | T16 (other four fingers) |
|-|-|-|
| Output | Three-axis array tactile signals | Three-axis array tactile signals |
| Interface | 8-wire SPI, 5 MHz clock | 8-wire SPI, 5 MHz clock |
| Dimensions (mm) | 30.3 × 35.3 × 15.1 | 16.7 × 27.0 × 13.0 |
| Sensitivity | 10 LSB/N | 10 LSB/N |
| Operating voltage | 3.3 V | 3.3 V |
| Max. operating current | 300 mA | 300 mA |
| Operating temperature | 0 \~ 50 °C | 0 \~ 50 °C |
| Design lifetime | ≥ 3 million cycles | ≥ 3 million cycles |
| Online firmware upgrade | Supported | Supported |


## Structure, Electrical Interface and Measurement Points

### Dimensions

![](images/tactile-sensor-en/OYPJbD2NvoRiYXxSQLLcUAcQnzg.png)

### Electrical Connection

The connector part numbers are listed below.

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td vertical-align="top">Item</td><td vertical-align="top">T30 tactile module</td><td vertical-align="top">T16 tactile module</td></tr><tr><td vertical-align="top">Board-side connector</td><td vertical-align="top">DF52-8S-0.8H</td><td vertical-align="top">X0600WRS-06-LPV01HF</td></tr><tr><td vertical-align="top">Cable-side connector</td><td vertical-align="top">DF52-8P-0.8C</td><td vertical-align="top">X0600HI-06G-LPHF</td></tr><tr><td vertical-align="top">Pin definition</td><td vertical-align="top"><img src="images/tactile-sensor-en/DZ9zb7mZ4o6ke5xrgwYcz803nXg.png" alt=""></td><td vertical-align="top"><img src="images/tactile-sensor-en/R9szbKuiTocEQ2x8mlsceKD0nif.png" alt=""></td></tr></tbody></table>

### Measurement Points and Coordinate Systems

#### Sensor Body Coordinate System

To locate every measurement point precisely, the origin (0, 0, 0) of the global coordinate system is defined at the center of the bottom face of the sensor's silicone tail. Both T30 and T16 sensors have 120 independent measurement points. Their 3-D coordinates in the sensor body frame are provided in `points.t30.json` and `points.t16.json` (attached in section 4.2).

<table class="grid"><tr><td width="50%" valign="top"><img src="images/tactile-sensor-en/QIcsbXupBopB0SxCrcUcYtQgnId.png" alt="T16"><img src="images/tactile-sensor-en/YhwPbwkP4oh93CxIuwncMv7rndc.png" alt=""></td><td width="50%" valign="top"><img src="images/tactile-sensor-en/EOvQbTqaWoFanHxz3JocVH9NnXg.png" alt="T30"><img src="images/tactile-sensor-en/GHlibifD2omfIixNyUtcIFq7njr.png" alt=""></td></tr></table>


#### URDF Model Coordinate System

In ROS and other simulation environments, sensor coordinates usually need to be aligned with the robot's Unified Robot Description Format (URDF) model. We therefore provide transformed measurement-point data in JSON files tagged "transformed" (for example points.t16.transformed.json). Their origin is the link2 origin.

<table class="grid"><tr><td width="45%" valign="top"><img src="images/tactile-sensor-en/SwQtb5oVfotSCYxagRdcTUAwnZf.png" alt=""></td><td width="55%" valign="top"><img src="images/tactile-sensor-en/Icf8bW8MHowhSvxL6QfccGBInGf.png" alt=""></td></tr></table>


## Sensor Readout and Data Format

### Readout Examples

We provide an Arduino C++ wrapper and an ESP32 test example to help developers integrate and test the sensor quickly.

C++ driver library: 

📎 [tactile_sensor_driver.zip](<attachments/tactile-sensor-en/tactile_sensor_driver.zip>) (0.0 MB)

• ESP32 test demo: 

📎 [tactile_sensor_arduino_esp.zip](<attachments/tactile-sensor-en/tactile_sensor_arduino_esp.zip>) (0.0 MB)


### Measurement-Point Coordinate Data

All measurement-point coordinates are provided as JSON for easy parsing.

**Files:**

- points.t16.json: T16 sensor body coordinates
- points.t16.transformed.json: T16 sensor URDF coordinates
- points.t30.json: T30 sensor body coordinates
- points.t30.transformed.json: T30 sensor URDF coordinates


**JSON format:**

```JSON
{
  "sensor_model": "T16",
  "measurement_points": [
    { "point": 1, "x": -8.32, "y": 2.23, "z": -4.95 },
    { "point": 2, "x": -8.32, "y": 4.27, "z": -5.11 },
    // ... remaining 118 points
  ]
}
```

  
**Sensor body coordinates**

> Sensor body coordinate system

<table class="grid"><tr><td width="50%" valign="top"><p>📎 [points.t16.json](<attachments/tactile-sensor-en/points.t16.json>) (0.0 MB)</p></td><td width="50%" valign="top"><p>📎 [points.t30.json](<attachments/tactile-sensor-en/points.t30.json>) (0.0 MB)</p></td></tr></table>


**URDF coordinates**

> The link2 frame of each finger (centre of the joint axis)

How to add tactile points to the URDF: [Applying Tactile Points to the XHAND1 URDF (EN)](tactile-points-to-urdf-en.md)

<table class="grid"><tr><td width="50%" valign="top"><p><b>Right hand:</b></p>📎 [points_t16_transformed.json](<attachments/tactile-sensor-en/points_t16_transformed.json>) (0.0 MB)📎 [points_t30_right_hand_transformed.json](<attachments/tactile-sensor-en/points_t30_right_hand_transformed.json>) (0.0 MB)<p></p></td><td width="50%" valign="top"><img src="images/tactile-sensor-en/EfzWb0CLOoEtk1xycaCcTcwFnjb.png" alt=""></td></tr></table>


<table class="grid"><tr><td width="50%" valign="top"><p><b>Left hand:</b></p>📎 [points_t16_transformed.json](<attachments/tactile-sensor-en/points_t16_transformed.json>) (0.0 MB)📎 [points_t30_left_hand_transformed.json](<attachments/tactile-sensor-en/points_t30_left_hand_transformed.json>) (0.0 MB)<p></p></td><td width="50%" valign="top"><img src="images/tactile-sensor-en/QUf3b13UqopWS2xzwiWcmbO9npf.png" alt=""></td></tr></table>

### **URDF Model**

For convenient use in simulation, we provide a colored XHAND1 URDF model.

🔗 Download: 📎 [XHAND1_URDF_MH2.25_20261118_MIT.zip](../downloads/XHAND1_URDF_MH2.25_20261118_MIT.zip)

🆕 **Latest URDF**: get it from the GitHub project page [https://github.com/roboterax/xhand1](https://github.com/roboterax/xhand1) (V1.3 above is kept for reference).


## Physical and Simulation Properties

### Spatial Resolution of Distributed Force

Spatial resolution measures how well the sensor can distinguish two adjacent contact points. It is determined by the mean nearest-neighbour distance between measurement points.

| Metric | T30 sensor | T16 sensor |
|-|-|-|
| Mean nearest-neighbour distance | 2.714 mm | 2.203 mm |
| Min. nearest-neighbour distance | 1.720 mm | 1.396 mm |
| Max. nearest-neighbour distance | 3.436 mm | 2.585 mm |


### Sensor Elastic Model

The elastic outer layer is made of a hyperelastic material. For high-fidelity physical simulation (for example finite-element analysis), use the material model and parameters below.

- Stress–strain relationship: Mooney-Rivlin model
- Model parameters:

  - C1 = -0.03215 MPa
  - C2 = 0.148075 MPa
  - C3 = 0.002175 MPa
- Density: 1100 kg/m³

![](images/tactile-sensor-en/NGJObsYaBob5NqxElv1cFOZAncc.png)


### Tactile Simulation Support

We are working with mainstream simulation platforms to provide out-of-the-box tactile simulation. Official support for the XHAND1 tactile sensor is expected in NVIDIA Isaac Sim 5.2.


## Q&A

### Q: Do the "URDF model coordinates" refer to the tip or to link2?

**A: The "URDF model coordinates" are expressed in the link2 frame.**

- That is:

  - Index finger: `right_hand_index_rota_link2`
  - Thumb: `right_hand_thumb_rota_link2`
  - The other fingers follow the same pattern.

**Example: the index finger (the segment carrying the T16)**

```XML
<joint name="right_hand_index_rota_joint3" type="fixed">
  <origin xyz="0 0 0.0422482924089424" rpy="0 0 0" />
  <parent link="right_hand_index_rota_link2" />
  <child  link="right_hand_index_rota_tip" />
</joint>
```

- The tip is translated 0.042248 m (42.248 mm) from link2 along the z axis.
- In other words:

  - link2 origin = centre of the finger-joint axis
  - tip origin = 42.25 mm from link2 along +Z

  ```Plain Text
  (link2 origin, joint-axis centre)
            ●  ← link2 origin (0,0,0)
            |
            |  (along +Z of the link2 frame)
            |
            |  42.25 mm
            |
            ●  ← tip origin (0,0,0) in the tip frame
  ```

### Q: What is the transformation between the "sensor body coordinates" and the "URDF model coordinates"?

**A: "Sensor body coordinates" → "URDF model coordinates"** is a fixed rigid-body transform:

- The transform has already been applied in the `transformed` files, so they are already in URDF model coordinates and need no further conversion. 👉 To visualize or use the tactile point cloud directly in the URDF model, simply use the *transformed* JSON files.

  - `points.t16.json / points.t30.json`: sensor body frame
  - `points.t16.transformed.xz5p35_yx_zy15p86.json / points.t30.transformed.y16p42_z7p63.json`: transformed URDF model frame

**T16 coordinate transform**

Transform equations

```Plain Text
x' = z + 5.35
y' = x
z' = y + 15.86
```

 Matrix form

```Plain Text
T = | 0   0   1   5.35  |
    | 1   0   0   0     |
    | 0   1   0   15.86 |
    | 0   0   0   1     |
```


**T30 coordinate transform**

Transform equations

```Plain Text
x'=x
y'=y+16.42
z'=z+9.41
```

 Matrix form

```Plain Text
T = | 1   0   0   0     |
    | 0   1   0   16.42 |
    | 0   0   1   9.41  |
    | 0   0   0   1     |
```
