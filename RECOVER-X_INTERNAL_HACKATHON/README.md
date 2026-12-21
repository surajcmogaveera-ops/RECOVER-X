# RECOVER-X

Conceptual dual-stage CanSat descent and recovery system  
UVCE MARVEL · IN-SPACe CanSat 2027 internal selection

## Overview

RECOVER-X explores a two-stage descent architecture within the official CanSat envelope. The project combines an editable mechanical concept, proposed sensing architecture, a conceptual flight-state model, analytical sizing, a simplified descent simulation and a read-only dashboard using simulated data.

This workspace supports an internal engineering review. It does not establish physical integration, flight readiness or compliance with the structural and recovery-performance requirements.

## Architecture

- **Mechanical** — A cylindrical concept reserves separate primary and secondary parachute bays and protected electronics space. Internal dimensions are assumptions and the mechanism representation is non-functional.
- **Electronics** — ESP32 and BMP280 are proposed. The IMU, telemetry and power selections remain open. GNSS is optional.
- **Flight-state interpretation** — Conceptual states organize observations from initialization through mission completion, with uncertainty and fault handling documented.
- **Analysis** — Steady drag sizing and a simplified one-dimensional simulation explore descent behavior under assumptions. The primary area estimates conflict and need independent review.
- **Ground station** — A local, read-only dashboard plays simulated sample telemetry. No hardware link has been tested.

## Governing requirements

The official problem statement is in 01_Documentation/Official_Problem_Statement.pdf, pp. 1–2.

| Parameter | Requirement |
|---|---|
| Outer structure | Maximum 150 mm diameter × 400 mm height |
| Recovery mass | Maximum 300 g for primary parachute, secondary descent mechanism and release mechanism |
| Launch altitude | 1000 ± 100 m AGL |
| Primary descent | Immediate deployment after ejection, 20 ± 5 m/s |
| Secondary descent | Deployment at 600 ± 10 m AGL, 1–3 m/s |
| Structural loads | 15 G launch acceleration and 30 G shock |
| Safety | Hazardous chemical explosives and pyrotechnic deployment mechanisms prohibited |

## Project structure

| Folder | Contents |
|---|---|
| 01_Documentation | Official statement and source engineering reports |
| 02_Presentation | [Updated review deck](02_Presentation/RECOVER-X_Review_Updated.pptx), earlier PowerPoint and its builder |
| 03_Mechanical_CAD | FreeCAD conceptual assembly, views and design specification |
| 04_Parachute_Calculations | Steady sizing script and results |
| 05_Electronics | Proposed architecture, selection matrix and risks |
| 06_Flight_State_Algorithm | Conceptual states, transitions and limitations |
| 07_Parachute_Analysis | Calculation audit, assumptions and simulation evidence |
| 08_Ground_Station | Read-only simulated dashboard and documentation |
| 04_Parachute_Calculations/Descent_Simulation | Simplified numerical model and output |
| 09_System_Integration_Review | Architecture, traceability, verification and demonstration plan |
| 10_Final_Presentation | Slide content, secondary mechanism trade study, panel Q&A, status summary and timed script |

See [PROJECT_FILE_INDEX.md](PROJECT_FILE_INDEX.md) for important files and their purposes. The earlier README is preserved as [README_LEGACY.md](README_LEGACY.md).

## Run the dashboard

From the project root, run the following command and open http://127.0.0.1:8000/ in a browser.

~~~powershell
python -m http.server 8000 --bind 127.0.0.1 --directory 08_Ground_Station
~~~

The dashboard displays simulated data. Pressure, IMU and GNSS readings are unavailable in the source sample. A separate recovery scenario illustrates synthetic coordinates using a fictional origin and assumed wind. The prototype has no actuator controls.

## Evidence and limitations

| Evidence | Current interpretation |
|---|---|
| Conceptual | Editable CAD, proposed electronics and documented state model |
| Analytical | Steady sizing estimates and parameter sweep |
| Simulated | Simplified vertical trajectory and dashboard playback |
| Physical | No physical test evidence identified |

The 300 g recovery-only mass has not been measured. Material properties, structural load capability, sensor calibration, power, communications and deployment reliability remain unverified. The reported 25 and 64 ratios are steady-drag comparisons and cannot establish peak shock loads.

### Calculation baseline

The local 1D simulation uses 0.75 kg descending mass, constant density of 1.10 kg/m³ and Cd of 0.80. Its sizing targets are 15 and 3 m/s. The source reports retain their own assumptions, including a variable-density case and a 1.00 kg sizing example. The local baseline is an illustrative case, not a measured vehicle mass.

The [trade study](10_Final_Presentation/SECONDARY_MECHANISM_TRADE_STUDY.md) compares candidate secondary mechanisms. The [sensing schematic](05_Electronics/PROPOSED_SENSING_SCHEMATIC.svg) records proposed sensing connections and leaves actuator circuitry for separate review.

## Next steps

1. Reconcile mass scope and canopy sizing assumptions.
2. Review packaging, load paths and electronics interfaces.
3. Select components and define a supervised verification plan.
4. Record evidence against the requirements traceability matrix before making compliance claims.
