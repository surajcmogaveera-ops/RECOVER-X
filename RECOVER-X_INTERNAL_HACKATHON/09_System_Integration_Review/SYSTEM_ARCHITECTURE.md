# RECOVER-X System Architecture

**Review scope**  UVCE MARVEL internal concept review. The workspace contains conceptual CAD, proposed electronics and state interpretation, analytical files, a numerical simulation and a simulated dashboard. No physical integration is evidenced.

## System boundaries

The official problem calls for an autonomous descent and recovery system with two independent descent mechanisms and a ground station. RECOVER-X proposes two parachute stages. The 300 g limit applies to the recovery mechanisms. The outer envelope applies to the outer structure. The official statement limits the internal sensor analysis to sensors needed for parachute actuation and does not require full design of other CanSat subsystems.

Source  `01_Documentation/Official_Problem_Statement.pdf`, pp. 1–2.

## Subsystem interfaces

| Subsystem | Present artifact | Intended interface | Integration status |
|---|---|---|---|
| Mechanical packaging | `03_Mechanical_CAD/RECOVER_X_Conceptual_Assembly.FCStd` and `MECHANICAL_DESIGN_SPECIFICATION.md`, §§1–5 | Reserves separate primary and secondary pack regions and a lower electronics region | Spatial concept only. Physical fit, loads, protection and mass remain unverified. |
| Parachute analysis | `04_Parachute_Calculations/steady_sizing.py`, `steady_sizing.csv`, and `07_Parachute_Analysis/PARACHUTE_ANALYSIS_AUDIT.md` | Evaluates illustrative descent assumptions for the mechanical concept | Analytical estimates only. Area and mass assumptions remain open. |
| Electronics | `05_Electronics/ELECTRONICS_ARCHITECTURE.md` and `COMPONENT_SELECTION_MATRIX.md` | Proposed pressure and optional motion observations to onboard processing, then a proposed telemetry path | ESP32 and BMP280 are proposed. IMU, GNSS need, link and power choices remain open. No integrated hardware. |
| Flight-state interpretation | `06_Flight_State_Algorithm/FLIGHT_STATE_ALGORITHM.md` and `STATE_TRANSITION_TABLE.md` | Conceptual state labels and data-quality indications from observations | Documentation only. No implemented or validated onboard state detector is evidenced. |
| Simulation | `04_Parachute_Calculations/Descent_Simulation/illustrative_descent.py` and `illustrative_descent.csv` | Produces a simplified vertical trajectory and model stage labels | Software simulation only. It does not measure physical deployment or sensor behavior. |
| Ground station | `08_Ground_Station/index.html`, `dashboard.js` and `sample_telemetry.json` | Displays a subset of the simulated CSV as a read-only local playback | Working local prototype. No hardware link, position feed or live telemetry validation. |

## Information and physical interfaces

The intended information path is sensor observations → proposed onboard processing → proposed telemetry link → ground display. The state interpretation would use available observations and flag uncertainty. The mechanical model reserves space for electronics and non-functional placeholders for actuator and retention components. Detailed physical interfaces, mounting, environmental protection and power are unresolved.

The current demonstration path is `04_Parachute_Calculations/Descent_Simulation/illustrative_descent.csv` → `08_Ground_Station/build_sample_data.py` → `sample_telemetry.json` → browser display. The model supplies stage labels directly. It does not run the proposed onboard state algorithm. Pressure, IMU and GNSS data are unavailable in the sample.

The official statement specifies immediate primary parachute deployment after rocket ejection. The conceptual apogee observation does not gate that requirement. The proposed architecture has no verified physical release interface.

## Evidence boundaries

- `01_Documentation/RECOVER-X_Engineering_Report.pdf`, pp. 2–10, and `RECOVER-X_Gap_Analysis.pdf`, pp. 1–3, are preliminary source reports.
- `07_Parachute_Analysis/SIMULATION_EVIDENCE_REGISTER.md` separates reported simulation, local replay and physical evidence.
- The saved CAD contains conceptual space blocks and non-functional placeholders. No material, structural or mass qualification is established.
- The ground station is a simulated display. The proposed telemetry architecture and the display sample schema are not a verified end-to-end interface.
