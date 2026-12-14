# Applying Tactile Points to the XHAND1 URDF

## Applying Tactile Points to the XHAND1 URDF (EN)

> 💡 Interactive preview: https://tactile3d-uhjpkez7.manus.space/

### Overview

<table class="grid"><tr><td width="61%" valign="top"><p>This document explains how to apply sensor measurement-point data in JSON format to the URDF model so that the sensor points can be visualized.</p></td><td width="39%" valign="top"><img src="images/tactile-points-to-urdf-en/Io9UbMQQeoN07PxTSXbcBGconKE.png" alt=""></td></tr></table>

#### Use Cases

- **T16 sensors**: mounted on the index, middle, ring and little fingers, 120 measurement points per finger
- **T30 sensor**: mounted on the thumb, 120 measurement points
- All sensor points are relative to the link2 frame of their finger (centre of the joint axis)

---

### Quick Start (3 Steps)

#### Step 1: Prepare the Files

Put the following files in the same directory:

- `distribute_sensor_points.py` - Python processing script

  📎 [distribute_sensor_points.py](<attachments/tactile-points-to-urdf-en/distribute_sensor_points.py>) (0.0 MB)
- `points.t16.transformed.xz5p35_yx_zy15p86.json` - T16 sensor point data

  📎 [points_t16_transformed.json](<attachments/tactile-points-to-urdf-en/points_t16_transformed.json>) (0.0 MB)
- `points_t30_transformed.json` - T30 sensor point data

  📎 [points_t30_transformed.json](<attachments/tactile-points-to-urdf-en/points_t30_transformed.json>) (0.0 MB)
- `xhand_right.urdf` - URDF model file 🔗 Download: [XHAND1_URDF_MH2.25_20261118_MIT.zip](../downloads/XHAND1_URDF_MH2.25_20261118_MIT.zip) (version MH2.25, 2026-11-18)

#### Step 2: Run the Script

Open a terminal, go to the directory containing the files and run:

```Bash
python3 distribute_sensor_points.py
```

**Example output**:

```Plaintext
Removed 120 old sensor points from right_hand_thumb_rota_link2
Added 120 T16 points to right_hand_index_rota_link2 (index)
Added 120 T16 points to right_hand_mid_link2 (middle)
Added 120 T16 points to right_hand_ring_link2 (ring)
Added 120 T16 points to right_hand_pinky_link2 (pinky)
Added 120 T30 points to right_hand_thumb_rota_link2 (thumb)
Successfully updated xhand_right.urdf
```

#### Step 3: Use the Updated URDF

- `xhand_right.urdf` - can be loaded directly in the web URDF viewer (https://gkjohnson.github.io/urdf-loaders/javascript/example/bundle/)
- `urdf/xhand_right.urdf` - backup of the original file

---

### How It Works

#### Processing Flow

```Plaintext
JSON file (millimetres)
    ↓
Python script
    ├─ Read JSON data
    ├─ Convert units (mm → m)
    └─ Create visualization points
    ↓
URDF file (metres, with sensor points)
```

#### Sensor Point Allocation

| Sensor | Fingers | Points | Color |
|-|-|-|-|
| T16 | Index, middle, ring, little | 120 each | Red |
| T30 | Thumb | 120 | Blue |

**Total**: 600 sensor points (480 T16 + 120 T30)

---

### Changing the Sensor Point Files

Edit `distribute_sensor_points.py`:

```Python
# Lines 48-49: change the file names
t16_data = load_points('your_T16_file.json')
t30_data = load_points('your_T30_file.json')
```

Then run the script again.

---

### JSON File Format Requirements

```JSON
{
  "sensor_model": "T30",
  "coordinate_system": "transformed (x'=x, y'=y+16.42, z'=z+9.41)",
  "measurement_points": [
    {
      "point": 1,
      "x": -14.88,
      "y": 19.84,
      "z": -1.34
    }
  ]
}
```

**Important**:

- Coordinate unit: **millimetres (mm)**
- Coordinate system: relative to the link2 joint-axis centre
- The script converts to metres (the URDF standard unit) automatically

---

### Verifying the Result

#### Check the Point Count

```Bash
# Number of T30 points (should be 120)
grep -c "sensor_point_T30" xhand_right.urdf

# Number of T16 points (should be 480: 4 fingers × 120)
grep -c "sensor_point_T16" xhand_right.urdf
```

#### Inspect the Coordinates of the First Point

```Bash
grep -A 2 "sensor_point_T30_1" xhand_right.urdf | grep "origin"
```

---

### FAQ

**Q: How do I update the sensor points?**  
A: Replace the JSON files, change the file names in the script and run it again.

**Q: What units are used?**  
A: The JSON files use millimetres; the script converts them to metres for the URDF.

**Q: How do I change the color of the points?**  
A: Edit the `rgba` value in `distribute_sensor_points.py`.

**Q: How do I change the size of the points?**  
A: Edit `sphere.set('radius', '0.001')` in the script.
