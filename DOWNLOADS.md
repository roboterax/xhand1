# Downloads — XHAND1

[SDK](#sdk) · [URDF & simulation](#urdf--simulation) · [Datasheets](#datasheets) · [CAD & mounting](#cad--mounting) · [Software from support](#software-from-support)

## SDK

SDK binaries are published on [GitHub Releases](https://github.com/roboterax/xhand1/releases) (release `sdk-2026.12`). Checksums: [`sdk/SHA256SUMS.txt`](sdk/SHA256SUMS.txt) · machine-readable version record: [`sdk/versions.json`](sdk/versions.json).

**Which package do I need?**

- **C++ on a PC** → C++ SDK, x86_64: 1.4.11 on Ubuntu 20.04, [1.4.6](#previous-versions) on Ubuntu 22.04 or later.
- **C++ on an ARM computer** (e.g. Jetson, Unitree G1 onboard computer) → C++ SDK, ARM64: 1.4.11 on Ubuntu 20.04, [1.4.3](#previous-versions) on Ubuntu 22.04 or later.
- **Python** → Python SDK 1.5.11 (Python 3.8, 3.10 or 3.12).
- **ROS** → ROS 1 package 1.2.3 (Noetic) or ROS 2 package 1.2.2 (Humble). For ROS 2 Foxy, use [1.3.5](#previous-versions).
- Check your setup with `lsb_release -rs`, `uname -m` and `python3 --version`.

### Latest

| Package | Version | Platform | What it is for | Requirements | Download |
| --- | --- | --- | --- | --- | --- |
| C++ SDK | **1.4.11** | Linux x86_64 | Core C++ library (libxhand_control.so + headers) and EtherCAT / RS485 test programs. Use for custom C++ control loops on a PC. | Ubuntu 20.04 (needs OpenSSL 1.1); cmake, g++, libcurl, libssl, nlohmann-json | [**Download**](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_sdk_x86_64_v1411_r1.tar.gz)<br><sub>xhand_control_sdk_x86_64_v1411_r1.tar.gz · 699 KB</sub> |
| C++ SDK | **1.4.11** | Linux ARM64 (aarch64) | Same C++ library for ARM computers such as NVIDIA Jetson (e.g. the Unitree G1 onboard computer). | Ubuntu 20.04 (ARM64, needs OpenSSL 1.1); same build dependencies | [**Download**](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_sdk_aarch64_v1411_r1.tar.gz)<br><sub>xhand_control_sdk_aarch64_v1411_r1.tar.gz · 681 KB</sub> |
| Python SDK | **1.5.11** | Linux x86_64 | Python API (xhand_controller wheels) with an example script that reads device information, joint states and tactile data. | One wheel per system: Ubuntu 20.04 / Python 3.8, Ubuntu 22.04 / Python 3.10, Ubuntu 24.04 / Python 3.12; libcurl4 | [**Download**](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_sdk_py_x86_64_v1511_r1.zip)<br><sub>xhand_control_sdk_py_x86_64_v1511_r1.zip · 2.5 MB</sub> |
| ROS 1 package | **1.2.3** | Linux x86_64 | xhand_control_ros node: topics and services for joint commands, hand state and tactile data (normal and Lite configs). Includes C++ library 1.4.11. | ROS Noetic (Ubuntu 20.04) | [**Download**](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_ros_x86_64_v123_r1.tar.gz)<br><sub>xhand_control_ros_x86_64_v123_r1.tar.gz · 727 KB</sub> |
| ROS 2 package | **1.2.2** | Linux x86_64 | xhand_control_ros2 node and xhand_control_interfaces messages / services. Includes C++ library 1.4.11. | ROS 2 Humble (Ubuntu 22.04) | [**Download**](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_ros2_x86_64_v122_r1.tar.gz)<br><sub>xhand_control_ros2_x86_64_v122_r1.tar.gz · 720 KB</sub> |

- **Why not C++ 1.4.11 on Ubuntu 22.04 or later?** It needs OpenSSL 1.1 (`libcrypto.so.1.1`), which those systems do not include.
- **The new ROS packages have lower version numbers.** ROS 1 package 1.2.3 is newer than 1.2.5, and ROS 2 package 1.2.2 is newer than 1.3.5.
- **`_r1` in a file name** means that the license documents and package information were updated. In previous versions, a build path stored in the library was also masked. The program code is unchanged.

### Previous versions

| Package | Version | Platform | Notes | Download |
| --- | --- | --- | --- | --- |
| C++ SDK | 1.4.6 | Linux x86_64 | Does not need OpenSSL 1.1. Use it on Ubuntu 22.04 or later. | [Download](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_sdk_x86_64_v146_r1.tar.gz)<br><sub>xhand_control_sdk_x86_64_v146_r1.tar.gz</sub> |
| C++ SDK | 1.4.3 | Linux ARM64 (aarch64) | Built for Ubuntu 22.04. Use it on ARM computers with Ubuntu 22.04 or later. | [Download](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_sdk_aarch64_v143_r1.tar.gz)<br><sub>xhand_control_sdk_aarch64_v143_r1.tar.gz</sub> |
| C++ SDK | 1.4.0 | Linux ARM64 (aarch64) | Built for Ubuntu 20.04. Superseded by 1.4.11. | [Download](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_sdk_aarch64_v140_r1.tar.gz)<br><sub>xhand_control_sdk_aarch64_v140_r1.tar.gz</sub> |
| Python SDK | 1.1.8 | Linux x86_64 | Wheels for Python 3.10 and 3.12. Superseded by 1.5.11. | [Download](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_sdk_py_x86_64_v118_r1.zip)<br><sub>xhand_control_sdk_py_x86_64_v118_r1.zip</sub> |
| ROS 1 package | 1.2.5 | Linux x86_64 | ROS Noetic. Older than 1.2.3 despite the higher number. Includes C++ library 1.4.6. | [Download](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_ros_x86_64_v125_r1.tar.gz)<br><sub>xhand_control_ros_x86_64_v125_r1.tar.gz</sub> |
| ROS 2 package | 1.3.5 | Linux x86_64 | ROS 2 Foxy (Ubuntu 20.04). Use it if you are on Foxy. Older than 1.2.2 despite the higher number. | [Download](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/xhand_control_ros2_x86_64_v135_r1.tar.gz)<br><sub>xhand_control_ros2_x86_64_v135_r1.tar.gz</sub> |

### Version history

| Date | Change |
| --- | --- |
| 2026-12-11 | C++ SDK 1.4.11 (x86_64 and ARM64): new functions to clear joint action counts and read joint angle limits. Python SDK 1.5.11: adds a Python 3.8 wheel and a new example script. ROS 1 package 1.2.3 and ROS 2 package 1.2.2 (now for Humble) use C++ library 1.4.11. |
| 2026-12-11 | All packages, including previous versions: new user agreement, third-party notices and Apache-2.0 license text. Build paths inside the previous versions were masked. Source code of the modified SOEM library added. |
| 2025-07-30 | C++ SDK 1.4.6 (x86_64), Python SDK 1.1.8, ROS 1 package 1.2.5, ROS 2 package 1.3.5. |
| 2025-06-25 | C++ SDK 1.4.3 (ARM64). |

### Documentation and license

- [SDK & developer manual (English)](https://docs.cloud.robotera.com/en/manuals/XHAND-1/v4.0/)
- [SDK 使用说明（中文）](https://docs.cloud.robotera.com/manuals/XHAND-1/v4.0/)

Different parts of the SDK have different licenses. Every package includes these files:

| Part of the SDK | License | File |
| --- | --- | --- |
| Library (`libxhand_control.so`), Python wheels and header files | XHAND Software User Agreement | [English](https://github.com/roboterax/xhand1/blob/main/sdk/licenses/USER_AGREEMENT.md) · [中文](https://github.com/roboterax/xhand1/blob/main/sdk/licenses/%E7%94%A8%E6%88%B7%E5%8D%8F%E8%AE%AE.md) |
| Example code and ROS / ROS 2 wrapper code marked `SPDX-License-Identifier: Apache-2.0` (packages from 2026-12 on) | Apache-2.0 | [LICENSE-Apache-2.0.txt](https://github.com/roboterax/xhand1/blob/main/sdk/licenses/LICENSE-Apache-2.0.txt) |
| Third-party components (SOEM, nlohmann/json, serial, pybind11) | Their own licenses | [THIRD_PARTY_NOTICES.md](https://github.com/roboterax/xhand1/blob/main/sdk/licenses/THIRD_PARTY_NOTICES.md) |

**SOEM source code:** [soem-1.4.0-robotera-src.tar.gz](https://github.com/roboterax/xhand1/releases/download/sdk-2026.12/soem-1.4.0-robotera-src.tar.gz) (294 KB). Source code of the modified SOEM EtherCAT master library used in the SDK (GPL-2.0 with the SOEM exception). Not needed to use the SDK.

## URDF & simulation

<p><img src="media/sim.webp" alt="XHAND1 URDF in simulation" width="560"></p>

| File | Version | License | Contents |
| --- | --- | --- | --- |
| [XHAND1_URDF_MH2.25_20261118_MIT.zip](downloads/XHAND1_URDF_MH2.25_20261118_MIT.zip) | MH2.25 (2026-11-18) | MIT | Left and right URDF, STL meshes, ROS 1 description packages |

Tactile measurement-point coordinates aligned to the URDF are provided in the [tactile sensor guide](documents/tactile-sensor-en.md) ([中文](documents/tactile-sensor.md)).

## Datasheets

- [XHAND1_datasheet_en.pdf](downloads/XHAND1_datasheet_en.pdf) — English (1.7 MB)
- [XHAND1_datasheet_cn.pdf](downloads/XHAND1_datasheet_cn.pdf) — 中文 (1.6 MB)

## CAD & mounting

[Flange & mounting drawings](documents/flange-drawings-en.md) ([中文](documents/flange-drawings.md)) — STEP / PDF / STL adapters for Franka, UR5/UR3, xArm (0° / 90°), Realman and Unitree G1, plus a handheld grip. XHAND1 and XHAND1 Pro share the same wrist flange. One-click download: [XHAND_flange_drawings.zip](downloads/XHAND_flange_drawings.zip).

## Software from support

Teleoperation software for [Meta Quest](documents/teleop-meta-quest-en.md), [Apple Vision Pro](documents/teleop-avp-en.md) and [MANUS](documents/teleop-manus-en.md) is licensed per machine and provided by after-sales support ([support@robotera.com](mailto:support@robotera.com)).
