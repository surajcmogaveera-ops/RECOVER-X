# Integration Gap Analysis

**Assessment**  Concept artifacts are available for internal discussion. Integrated hardware, onboard software and physical verification remain pending.

| Priority | Gap | Dependency or consequence | Evidence needed for closure |
|---|---|---|---|
| High | Total descending mass and recovery-only mass are unknown | Sizing depends on total mass. The 215 g estimate in the engineering report includes categories outside the official 300 g recovery-only scope. | Scoped mass ledger and measured hardware mass when available |
| High | Primary area has conflicting bases | The earlier 0.45 m² value conflicts with the report's steady example. Other values reflect different masses, densities and target speeds. | Original derivation, agreed area definition and independently reviewed assumptions |
| High | Opening load and structure are unverified | Ratios of 25 and 64 are simplified drag-to-weight comparisons. They do not prove compliance with the 30 G shock requirement. CAD has no validated material or load path. | Agreed load cases and independent structural and transient-load review |
| High | Physical interfaces are undefined | CAD pack and mechanism blocks reserve space. Mounting, protection, clearances and real packed volume are open. | Reviewed interface definitions and approved fit and mass evidence |
| High | Electronics choices remain open | ESP32 and BMP280 are candidates. IMU, power, regulation, communication module and optional GNSS are unselected. | Component decisions, power budget, circuit and enclosure review |
| High | Sensor accuracy and phase evidence are unverified | Pressure error, calibration and delay can affect altitude estimates. State criteria are conceptual. | Reviewed error budget and evidence from approved verification |
| High | No onboard implementation or physical release evidence | State documents describe observation only. The actuator and retention blocks in CAD are non-functional. | Separate authorized engineering review and recorded verification evidence |
| Medium | Telemetry interface is not integrated | Dashboard schema is for local playback. No communication module, receiver or live message interface is confirmed. | Agreed data contract, data provenance and reviewed link verification plan |
| Medium | Simulation cases differ | The gap report uses varying density and different areas. The local model uses constant density and a different case. | Matching inputs and raw report model data for independent comparison |
| Medium | Recovery location is unavailable | GNSS is optional and absent from the sample. The dashboard cannot demonstrate real-time tracking or location recovery. | Mission decision on location source and evidence for any implemented interface |
| Medium | Presentation and README lag the workspace | The README says CAD and dashboard are absent. The presentation has CAD and dashboard placeholders. | Review the narrative against current artifacts before presentation |

## Interface decisions

1. **Mechanical and analysis**  Agree on the scope of mass, reference area and available space. The CAD cylinders represent allocated space, not canopy area or measured packing.
2. **Mechanical and electronics**  Review enclosure protection, mounting, pressure access and power packaging. A solid CAD block does not demonstrate shielding.
3. **Electronics and state interpretation**  Identify required observations, data quality and uncertainty handling. Ground link loss is separate from onboard sensor failure.
4. **State interpretation and ground station**  Agree on a future data contract. The current sample labels come directly from the simulation, not from a tested detector.
5. **Ground station and mission**  Decide how position and freshness will be represented when data is available. The prototype has no live link.

## Source trail

- `01_Documentation/Official_Problem_Statement.pdf`, pp. 1–2
- `01_Documentation/RECOVER-X_Engineering_Report.pdf`, pp. 2, 4–10
- `01_Documentation/RECOVER-X_Gap_Analysis.pdf`, pp. 1–3
- `03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md`, §§2–8
- `05_Electronics/ELECTRONICS_ASSUMPTIONS_AND_RISKS.md`
- `06_Flight_State_Algorithm/ALGORITHM_ASSUMPTIONS_AND_LIMITATIONS.md`
- `07_Parachute_Analysis/UNRESOLVED_ENGINEERING_QUESTIONS.md`
- `08_Ground_Station/GROUND_STATION_DESIGN.md` and `TELEMETRY_DATA_SCHEMA.md`
- `README.md` and `02_Presentation/RECOVER-X_Internal_Hackathon.pptx`, slides 5, 10–12

## Internal review readiness

The concept is ready to discuss using the saved CAD views, analytical audit and simulated dashboard. Requirements compliance remains unverified. Prioritize the mass and area assumptions, physical interfaces, sensor and power decisions, and independent verification planning before any stronger readiness claim.
