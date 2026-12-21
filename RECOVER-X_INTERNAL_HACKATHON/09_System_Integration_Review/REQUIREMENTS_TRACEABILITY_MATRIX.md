# Requirements Traceability Matrix

**Authority**  `01_Documentation/Official_Problem_Statement.pdf`. Page numbers below are PDF file pages. IDs are assigned for this review. Quoted text is from the official statement. The proposed responses describe current concepts and artifacts.

**Status key**  Concept means a documented proposal. CAD concept means saved geometry only. Simulation only means a model output. Partial means some requested evidence exists. Pending means the requested evidence is absent. No status represents physical compliance.

| ID | Exact official requirement | Source page | Proposed design response | Supporting evidence | Current status |
|---|---|---|---|---|---|
| R01 | Design a complete autonomous descent and recovery system for a CanSat. The system must incorporate two independent descent mechanisms: a primary parachute and a secondary descent mechanism. | `Official_Problem_Statement.pdf`, p. 1 | Two parachute stages with separate conceptual bays | E1, E3, E5 | Concept |
| R02 | The team is responsible for conceptually designing the complete mechanical assembly, including parachutes, deployment and release mechanisms, electronic sensing and actuation systems, embedded firmware and control logic. | `Official_Problem_Statement.pdf`, p. 1 | Packaging and sensing concepts, with state interpretation documented | E1, E2, E4 | Partial |
| R03 | Additionally, develop a ground station software/dashboard capable of monitoring the CanSat's flight, tracking its trajectory in real time and assisting in locating and recovering it after landing. | `Official_Problem_Statement.pdf`, p. 1 | Read-only simulated playback dashboard | E6 | Partial |
| R04 | Maximum mass: 300g. ( Mass only includes that of parachute , secondary descent mechanism, and release mechanism , not the entire CANSAT) | `Official_Problem_Statement.pdf`, p. 1 | Recovery-only mass ledger needed | E1, E5 | Pending |
| R05 | Maximum dimensions: 150 mm diameter × 400 mm height. (This is the dimensions of the outer structure) | `Official_Problem_Statement.pdf`, p. 1 | Cylindrical shell at the envelope limit | E1 | CAD concept |
| R06 | Launch altitude: 1000 ± 100 m above ground level. | `Official_Problem_Statement.pdf`, p. 1 | Nominal 1000 m starting altitude in the local model | E5 | Simulation only |
| R07 | Primary descent mechanism: Parachute, deployed immediately after rocket ejection. | `Official_Problem_Statement.pdf`, p. 1 | Primary pack space and immediate-deployment concept | E1, E4 | Concept |
| R08 | Primary descent velocity: 20 ± 5 m/s. | `Official_Problem_Statement.pdf`, p. 1 | Illustrative steady sizing and 1D descent model | E3, E5 | Simulation only |
| R09 | Secondary descent mechanism: To be designed and selected by the team. | `Official_Problem_Statement.pdf`, p. 1 | Secondary parachute proposed | E1, E3 | Concept |
| R10 | Secondary deployment altitude: 600 ± 10 m. | `Official_Problem_Statement.pdf`, p. 2 | Nominal altitude in the model; sensing remains unverified | E4, E5 | Simulation only |
| R11 | Secondary descent velocity: 1–3 m/s. | `Official_Problem_Statement.pdf`, p. 2 | Illustrative secondary sizing and model | E3, E5 | Simulation only |
| R12 | Structural requirements: Must withstand 15 G launch acceleration and 30 G shock. | `Official_Problem_Statement.pdf`, p. 2 | Structural concept only; no qualified load path | E1, E3 | Pending |
| R13 | Safety: Hazardous chemical-based explosives and pyrotechnic deployment mechanisms are prohibited. | `Official_Problem_Statement.pdf`, p. 2 | Non-pyrotechnic concept | E1, E2 | Concept |
| D01 | Complete mechanical design idea and basic CAD models of the CanSat descent mechanisms. | `Official_Problem_Statement.pdf`, p. 2 | Editable conceptual assembly and views | E1 | Partial |
| D02 | Parachute design calculations, descent velocity calculations and preferably supporting simulations. | `Official_Problem_Statement.pdf`, p. 2 | Steady sizing and simplified simulation | E3, E5 | Partial |
| D03 | Mechanical design conceptualization of deployment and release mechanisms. | `Official_Problem_Statement.pdf`, p. 2 | Non-functional space placeholders | E1 | Partial |
| D04 | Electronic architecture, including sensor selection, actuator interfacing and circuit design. | `Official_Problem_Statement.pdf`, p. 2 | Candidate architecture and selection matrix | E2 | Partial |
| D05 | All electronics shall be enclosed and shielded from the environment. No electronics can be exposed except for sensors. | `Official_Problem_Statement.pdf`, p. 2 | Lower electronics space reserved | E1, E2 | Partial |
| D06 | Basic algorithm of flight-state detection, autonomous control logic and actuator operation. | `Official_Problem_Statement.pdf`, p. 2 | Observation-state documentation only | E4 | Partial |
| D07 | Ground station software/dashboard UI design. | `Official_Problem_Statement.pdf`, p. 2 | Local read-only simulated dashboard | E6 | Partial |
| D08 | Any sharp edges on the container body shall be avoided as it can cause problems during the CAN-7USAT ejection from the rocket. | `Official_Problem_Statement.pdf`, p. 2 | Cylindrical concept, edge finish still open | E1 | Partial |
| S01 | Only those sensors required for the parachute actuation are required to be analysed for the scope of this internal presentation. | `Official_Problem_Statement.pdf`, p. 2 | Proposed barometer and pending IMU review | E2 | Partial |
| S02 | Also, no requirement to design the remaining sub-systems of the CANSAT like telemetry, stabilization, etc , only the descent subsystem is needed. | `Official_Problem_Statement.pdf`, p. 2 | Keep other subsystem proposals limited to context and dashboard needs | E2, E6 | Scope note |

## Evidence key

| Key | Files and relevant sections |
|---|---|
| E1 | `03_Mechanical_CAD/RECOVER_X_Conceptual_Assembly.FCStd`; `03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md`, §§1–8; `03_Mechanical_CAD/Mechanical_Design_Notes.pdf`, pp. 1–2 |
| E2 | `05_Electronics/ELECTRONICS_ARCHITECTURE.md`; `05_Electronics/COMPONENT_SELECTION_MATRIX.md`; `05_Electronics/ELECTRONICS_ASSUMPTIONS_AND_RISKS.md` |
| E3 | `04_Parachute_Calculations/steady_sizing.py` and `steady_sizing.csv`; `07_Parachute_Analysis/PARACHUTE_ANALYSIS_AUDIT.md` |
| E4 | `06_Flight_State_Algorithm/FLIGHT_STATE_ALGORITHM.md`; `06_Flight_State_Algorithm/STATE_TRANSITION_TABLE.md`; `06_Flight_State_Algorithm/ALGORITHM_ASSUMPTIONS_AND_LIMITATIONS.md` |
| E5 | `04_Parachute_Calculations/Descent_Simulation/illustrative_descent.py` and `illustrative_descent.csv`; `07_Parachute_Analysis/SIMULATION_EVIDENCE_REGISTER.md` |
| E6 | `08_Ground_Station/GROUND_STATION_DESIGN.md`; `08_Ground_Station/DASHBOARD_FEATURE_SPECIFICATION.md`; `08_Ground_Station/TELEMETRY_DATA_SCHEMA.md`; `08_Ground_Station/index.html` and `sample_telemetry.json` |

The engineering report and gap analysis provide supporting concepts, not authority for new requirements. See `01_Documentation/RECOVER-X_Engineering_Report.pdf`, pp. 2–10, and `01_Documentation/RECOVER-X_Gap_Analysis.pdf`, pp. 1–3.
