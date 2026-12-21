# RECOVER-X

Autonomous dual-stage CanSat descent and recovery system  
UVCE MARVEL · IN-SPACe CanSat 2027 internal selection

## Purpose

This workspace supports the internal concept review. RECOVER-X proposes immediate primary parachute deployment after rocket ejection, followed by an autonomous secondary descent stage near 600 m AGL. A proposed ground station would display flight state and support recovery.

## Requirements

The copied official problem statement is the governing source. Its requirements include

| Parameter | Requirement |
|---|---|
| Outer structure | Maximum 150 mm diameter × 400 mm height |
| Recovery mechanism mass | Maximum 300 g for the primary parachute, secondary descent mechanism and release mechanism only |
| Launch altitude | 1000 ± 100 m above ground level (AGL) |
| Primary descent | Deploy immediately after rocket ejection, then descend at 15–25 m/s |
| Secondary descent | Deploy at 600 ± 10 m AGL, then descend at 1–3 m/s |
| Structural loads | 15 G launch acceleration and 30 G shock |
| Safety | No hazardous chemical explosives or pyrotechnic deployment |
| Packaging | Enclose and shield electronics except sensors. Avoid sharp exterior edges. |

The official statement requests mechanical concepts and basic CAD, descent calculations with supporting simulations where possible, release concepts, electronics and circuit design, flight-state logic, and a ground station UI. Only sensors needed for parachute actuation require analysis for this review. Full CanSat stabilization and telemetry subsystem design are outside the stated scope.

## Workspace

| Folder | Contents or intended work |
|---|---|
| 01_Documentation | Copies of the official statement, engineering report and gap analysis |
| 02_Presentation | Editable 12-slide PowerPoint and its standard-library Python builder |
| 03_Mechanical_CAD | Reserved for CAD assembly, sections and release drawings |
| 04_Parachute_Calculations | Reproducible steady descent sizing script and CSV |
| 05_Electronics | Reserved for schematic, power budget and sensor decisions |
| 06_Firmware | Reserved for embedded implementation and test records |
| 07_Ground_Station | Reserved for dashboard implementation and evidence |
| 08_Simulation | Simplified 1D descent model and generated CSV |
| 09_Final_Submission | Reserved for reviewed submission files |

## Current maturity

The source reports describe a preliminary concept and analytical work. This workspace adds an editable presentation, a steady sizing script and an illustrative 1D simulation. No CAD model, electronics schematic, physical prototype, firmware or working dashboard has been produced here. No physical tests or flight qualification have been performed or evidenced. The presentation includes clearly marked spaces for future images.

The source reports use different example masses, 0.75 kg and 1.00 kg. Actual total descending mass remains unknown. The engineering report's 215 g estimate is unverified and its budget includes items outside the official recovery-only mass limit. Weigh and classify each item before claiming compliance.

### Open engineering decisions

- **Canopy area:** The earlier 0.45 m² primary figure conflicts with the 0.056 m² estimate at 1.00 kg, 20 m/s, ρ = 1.10 kg/m³ and Cd = 0.80. Under those same assumptions 0.45 m² implies about 7 m/s. Confirm the mass, density, drag coefficient and projected area definition.
- **Opening loads:** The speed-squared ratios of 64 for 20 to 2.5 m/s and 25 for 15 to 3 m/s are steady drag comparisons under the simplified model. They are not measured shock loads or proof of 30 G compliance. Inflation dynamics, load paths, cord response and the shock test definition remain unresolved.
- **Sensing:** The proposed BMP280 and ESP32 are candidates. The MPU6050 ±16 g range may clip at shock. Decide whether high-g measurement is required and evaluate suitable alternatives. Quantify pressure-port error and filter delay against the deployment tolerance.
- **Mechanism:** A non-pyrotechnic latch and servo are conceptual. Review retention, release reliability, packing and power margin before selecting hardware.

## Run the analytical files

Python 3 is sufficient. From the project root, run

```powershell
python 04_Parachute_Calculations/steady_sizing.py
python 08_Simulation/illustrative_descent.py
python 02_Presentation/build_presentation.py
```

These commands regenerate the corresponding CSV or PowerPoint in place. The sizing model uses A = 2mg / (ρ Cd v²), with projected area and still air. The simulation assumes 0.75 kg, constant density and drag coefficient, instantaneous primary availability, a 600 m switch and a linear 1.5 s effective-area ramp. It omits wind, attitude, detailed inflation and structural dynamics. Its outputs are simulated estimates only and do not establish compliance.

The presentation builder uses Python's standard library because python-pptx was unavailable. Slides use editable PowerPoint shapes and text. The package can be rebuilt without additional software.

## Next execution steps

1. Confirm total mass, recovery-only mass scope, canopy assumptions and the shock verification method.
2. Produce dimensioned CAD with separate pack bays, a smooth exterior and a reviewed load path. Check fit and mass.
3. Complete the circuit schematic and power budget. Select sensors and verify actuator interfaces.
4. Implement the flight-state logic and test normal, stale and invalid sensor inputs. Measure timing and altitude error.
5. Build the dashboard with explicit simulated, recorded and live data labels and a recovery location view when available.
6. Plan supervised packing, release and load tests under organizer-approved procedures. Record evidence and deviations before claiming a pass.
7. Replace presentation placeholders with reviewed evidence and assemble the final submission.
