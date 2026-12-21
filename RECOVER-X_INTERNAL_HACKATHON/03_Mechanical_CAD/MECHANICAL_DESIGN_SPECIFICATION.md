# RECOVER-X Mechanical Design Specification

**Project**  RECOVER-X · UVCE MARVEL IN-SPACe CanSat 2027  
**Scope**  Non-functional conceptual packaging model for internal design review  
**Model**  `RECOVER_X_Conceptual_Assembly.FCStd`

## 1. Overall dimensions

The saved shell has a **150 mm outer diameter and 400 mm height**, verified from its FreeCAD geometry bounds. The shell axis is the model Z axis and the lower end is at Z = 0 mm. The model uses the maximum permitted outer envelope. These are CAD dimensions. No physical article has been measured.

## 2. Assembly inventory and internal dimensions

All dimensions in the following table are in millimetres. Internal values are **concept assumptions** read from the saved model geometry and placements. They have not been validated against hardware, packing trials or structural analysis. Z ranges are measured from the lower end of the CAD model.

| Component | Current Value | Status | Verification Required |
|---|---|---|---|
| Outer shell | Ø150 × 400; bore Ø146 | Outer envelope checked in CAD; 2 mm wall assumed | Review wall design, tolerances and exterior finish |
| Lower and upper covers | Ø146 × 2 each; Z 0–2 and 398–400 | Assumed cover geometry | Confirm fit, attachment and enclosure details |
| Electronics separation partition | Ø145 × 3; Z 95–98 | Assumed geometry | Review mounting, clearance and load path |
| Parachute separation partition | Ø145 × 3; Z 240–243 | Assumed geometry | Review mounting and separation requirements |
| Primary pack volume | Ø108 × 132; Z 251–383 | Visual placeholder | Confirm actual packed volume and clearance |
| Secondary pack volume | Ø108 × 122; Z 108–230 | Visual placeholder | Confirm actual packed volume and clearance |
| Electronics enclosure | 90 × 75 × 55; Z 12–67 | Solid space placeholder | Define enclosure, mounting and environmental protection |
| Sensor enclosure | 22 × 18 × 12; Z 70–82 | Solid space placeholder | Select sensor and verify mounting and environmental access |
| Actuator placeholder | 18 × 20 × 14; Z 72–86 | Non-functional space block | Review space needs; no actuator design is represented |
| Retention placeholder | 12 × 15 × 10; Z 73–83 | Non-functional space block | Review space needs; no retention mechanism is represented |

The assumed radial gap between each partition and the shell bore is 0.5 mm. Box dimensions follow the model X, Y and Z directions. The model contains no specified material properties or manufactured parts.

## 3. Parachute bays

The upper bay is the primary parachute storage region, between the upper partition and the top cover. Its nominal axial interval is Z = 243–398 mm. A solid blue cylinder represents the proposed pack volume. The middle bay is the secondary parachute storage region, between the two partitions, at Z = 98–240 mm. A solid teal cylinder represents its proposed pack volume.

These intervals describe the modeled spaces. The cylinders do not represent fabric, canopy area, measured packed volume, deployment clearance or proven fit. Canopy sizing and packing remain separate engineering tasks.

## 4. Electronics compartment

The lower region between the bottom cover and the lower partition spans Z = 2–95 mm. It contains the gold electronics enclosure block, purple sensor block and separate actuator and retention space blocks. The model shows spatial allocation only. It does not define circuit boards, wiring, sealing, shielding, sensor ports or a working actuator. Protection and environmental access require detailed design.

## 5. Assembly and views

- **Isometric and front views** show the assembly with a transparent shell so the internal volumes can be seen.
- **Top view** shows the circular exterior and upper cover.
- **Sectional view** removes half of the shell along the longitudinal plane. Internal blocks remain whole for clarity.
- **Exploded view** uses displaced links to separate the shell, covers, partitions and internal volumes visually. The offsets are illustrative and do not define assembly order or installation clearances.
- **Labeled component diagram** provides a color key for the cutaway.

The FreeCAD model groups the enclosure, storage placeholders, electronics, non-functional placeholders, section geometry and exploded links. The `Concept dimensions` spreadsheet controls the outer envelope and selected assumed thicknesses. Other primitive dimensions and placements remain individually editable. Recheck fit after changes.

## 6. Official design constraints

The governing source is `01_Documentation/Official_Problem_Statement.pdf`, pp. 1–2.

| Parameter | Current Value | Status | Verification Required |
|---|---|---|---|
| Outer envelope | Maximum Ø150 × 400 mm | CAD shell bounds match the limit | Verify the complete physical outer structure and tolerances |
| Recovery mechanism mass | Maximum 300 g for primary parachute, secondary descent mechanism and release mechanism | Requirement only; actual mass unknown | Weigh and classify recovery components |
| Launch altitude | 1000 ± 100 m AGL | Competition requirement | Confirm mission profile |
| Primary deployment | Immediately after rocket ejection | Competition requirement | Define an approved verification method |
| Primary descent speed | 15–25 m/s | Competition requirement | Verify sizing and descent evidence |
| Secondary deployment altitude | 600 ± 10 m AGL | Competition requirement | Verify sensing and timing against the requirement |
| Secondary descent speed | 1–3 m/s | Competition requirement | Verify sizing and descent evidence |
| Launch acceleration | 15 G | Requirement only | Define load cases and verification method |
| Shock | 30 G | Requirement only | Confirm pulse, direction and verification method |
| Deployment safety | Hazardous chemical explosives and pyrotechnic deployment prohibited | Competition constraint | Review the eventual design against organizer rules |
| Exterior and electronics | Avoid sharp edges. Enclose and shield electronics except sensors | Concept intent only | Review exterior details and enclosure protection |

The 300 g limit applies to the recovery mechanisms only. The outer structure and electronics are outside that stated mass scope.

## 7. Unverified engineering parameters

| Parameter | Current Value | Status | Verification Required |
|---|---|---|---|
| Total CanSat mass | Unknown | No measured mass | Establish a complete mass budget and weigh the assembled hardware |
| Recovery mechanism mass | Unknown; limit 300 g | Unverified | Weigh the primary, secondary and release components |
| Material properties | Unspecified | Unverified | Select materials and obtain applicable property data |
| Structural strength | Unknown | No strength analysis or physical test represented | Review loads, joints and load paths; plan approved verification |
| 15 G launch capability | Unknown | No capability demonstrated | Define load cases and verify with analysis and approved testing |
| 30 G shock capability | Unknown | No capability demonstrated | Define shock conditions and verify with analysis and approved testing |
| Deployment reliability | Unknown | No functional mechanism or test evidence | Develop and review a verification plan for the eventual design |

## 8. Limitations

This model is a spatial concept. It includes no functional release mechanism, deployment procedure, validated material selection or structural qualification. The CAD does not establish mass compliance, deployment performance or flight suitability. Exterior edge finishing and manufacturing tolerances remain to be designed.
