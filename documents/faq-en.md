# XHAND1 MH2.25 FAQ (EN)

**XHAND1 MH2.25 Frequently Asked Questions (FAQ)**


## 1. Product Basics

**[Q] How many degrees of freedom does XHAND1 have?**

[A] 12 active DoF: 3 each in the thumb and index finger and 2 in each of the other three fingers. The index finger also supports lateral swing, so the hand can reproduce complex human hand motions.

**[Q] What is the rated grip force of XHAND1?**

[A] Rated grip force: 12 N per finger, 24 N for the whole hand.

**[Q] What is the rated payload of XHAND1?**

[A] Rated payload: 1.2 kg per finger, 4.8 kg for the whole hand.

**[Q] What are the operating voltage and current of XHAND1?**

[A] Operating voltage 24–72 V. Quiescent current 0.15 A @ 48 V (7 W); maximum current 5 A @ 24 V (120 W max). Supplied power adapter: 48 V, 3.34 A, 180 W max.

**[Q] Which communication interfaces does XHAND1 support?**

【A】RS485（USB），EtherCAT

**[Q] What grasp diameters can XHAND1 handle?**

[A] Minimum grasp diameter 16 mm; maximum grasp diameter 140 mm.

**[Q] What is the maximum weight XHAND1 can grasp?**

[A] Up to 8 kg (vertical grasp of a 5 cm diameter water bottle).

**[Q] What is the control frequency of XHAND1?**

[A] The whole-hand control frequency (including tactile data) is 83 Hz. Commands from the host to the hand over EtherCAT are sent at 1000 Hz; 83 Hz is the closed-loop refresh rate of the whole hand, i.e. the hand needs about 12 ms to poll all joint and tactile data once.

**[Q] If I control only one joint, can the control frequency exceed 83 Hz?**

[A] Not at present. The SDK and the host interface send control commands for the whole hand in one packet, so a single joint is refreshed at 83 Hz just like the whole hand. A high-speed mode for single joints is not available yet. If you need a higher control frequency, contact us for an evaluation.

## 2. Installation and Debugging

**[Q] Which robot-arm adapter flanges are available for XHAND1?**

[A] Franka, xArm, Realman, UR5, UR3 and Unitree G1.

**[Q] There is no communication after connecting the debug cable. How do I troubleshoot?**

[A] First check the debug cable connector for damage, then check whether the pins of the XH02 adapter cable's male connector are bent. If it still does not work, swap in a known-good cable to tell a cable fault from a hand-side fault. (See "4. Troubleshooting", item 1.)

**[Q] The fingers are not aligned at their initial position. What should I do?**

[A] Place XHAND on the calibration fixture (3D-print it yourself; contact after-sales support for the drawings), connect to XOS and calibrate on the calibration page.

**[Q] Is there a Windows host application for XHAND?**

[A] XHAND currently supports **Ubuntu** only.

**[Q] How do I get the true resultant force from the tactile sensor?**

[A] Divide the **calc_force** value by 10 to get the true resultant force.

**[Q] Is the resultant force calc_force computed by directly summing the 120 measurement points (raw_force)?**

[A] 1. The distributed forces are expressed in local surface coordinate frames, so they cannot simply be added together.

   2. Because there are many distributed-force points, a resultant computed from them accumulates error. Use the resultant force output by the sensor.

**[Q] What are the x, y and z directions of the fingertip tactile sensor?**

【A】

<table class="grid"><tr><td width="44%" valign="top"><img src="images/faq-en/XD1gbMMs5oAijdxIIJ8cIpE6n5b.png" alt="Thumb fingertip"></td><td width="56%" valign="top"><img src="images/faq-en/Usq0bENjxoejU0xaBhYcDsntnNf.png" alt="Four-finger fingertips"></td></tr></table>

## 3. Daily Use and Operation

**[Q] What should be avoided in daily use?**

[A] Do not plug or unplug cables while powered. Do not grasp beyond the rated load. Do not pry objects with the fingertip shells. Do not grasp sharp objects. Avoid holding full force for long periods. Return the hand to zero and power off when finished.

**[Q] How should XHAND be stored?**

[A] Store XHAND in its packaging box. Never place it with the back of the hand facing down.

**[Q] Tactile readings remain after the hand stops touching an object.**

[A] To keep tactile data accurate, call the reset interface reset_sensor before and after each grasp to zero the data.

## 4. Troubleshooting

| **No.** | **Symptom** | **Possible cause** | **Checks** | **Solution** |
|-|-|-|-|-|
| 1 | No communication / offline  <br/>Error code ERROR_CRC_ERROR | Loose cable, damaged adapter cable, wrong port configuration | Reconnect the cable → swap in a known-good cable → check port and baud-rate settings | Reconnect or replace the cable; correct the configuration |
| 2 | Error code ERROR_ID | Communication ID mismatch with the local ID | Check the destination-ID byte in the data sent by the host | Set the correct ID |
| 3 | Error code  <br/>ERROR_PARAM_OUTOF_RANGE | Control parameter out of the allowed range | Check the range of the control parameters being sent | Use values within range; see the URDF file for limits |
| 4 | Error code  <br/>ERROR_CURRENT_PROCTED | Current exceeded the threshold for more than 500 ms, triggering over-current protection | Check whether a joint is jammed | Power off and restart |
| 5 | Fingertip board errors:  <br/>ERROR_READ_TOTAL_FORCE  <br/>ERROR_READ_FORCES  <br/>ERROR_READ_TEMP | Sensor or sensor cable loose | Power off and restart; check whether it recovers | If it does not recover, contact after-sales support for repair |

## 5. Maintenance

**[Q] What routine maintenance is required?**

[A] Before each use, check that the flat cables are in good condition and not caught in the finger-joint gaps.

**[Q] Which parts wear out? What spares should I keep?**

[A] Wear parts: fingertip shells and joint shells.
