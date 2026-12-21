# RECOVER-X | Internal selection presentation

Use the following 12 slides as editable presentation copy. Keep the evidence labels visible. Page references are PDF file pages. The requirement IDs come from the local traceability matrix.

## 1. Problem statement
**Two descent stages within a constrained CanSat envelope**

- The primary parachute must deploy immediately after rocket ejection.
- Primary descent is 20 ± 5 m/s. Secondary descent is 1–3 m/s, with secondary deployment at 600 ± 10 m AGL.
- The recovery mechanism is limited to 300 g. The outer structure is limited to 150 mm diameter × 400 mm height.

**Presenter note** — The mass limit applies to the parachute, secondary descent mechanism and release mechanism. It does not apply to the whole CanSat. AGL means above ground level.

**Source** — 01_Documentation/Official_Problem_Statement.pdf, pp. 1–2.

## 2. Mission objective
**Develop an autonomous descent and recovery concept**

- Reduce descent speed in two stages.
- Observe flight state and support recovery through a ground station.
- Establish a traceable design and verification plan for internal review.

**Presenter note** — The official scope emphasizes the descent subsystem. The current package supports concept review. Physical performance remains unverified.

**Source** — 01_Documentation/Official_Problem_Statement.pdf, pp. 1–2; 09_System_Integration_Review/SYSTEM_ARCHITECTURE.md.

## 3. RECOVER-X concept
**Separate the packaging, observation and analysis tasks**

- Two conceptual parachute bays and a protected electronics space.
- Proposed sensors inform a flight-state interpretation.
- A read-only dashboard displays simulated telemetry.

**Presenter note** — The CAD, state documentation and dashboard are separate artifacts. Their interfaces still require definition and verification.

**Visual** — 03_Mechanical_CAD/Labeled_Component_Diagram.png

**Source** — 03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md, §§1–8; 09_System_Integration_Review/SYSTEM_ARCHITECTURE.md.

## 4. Dual-stage recovery architecture
**Use a faster initial descent and a slower secondary phase**

- The primary stage is intended to bring the initial descent into the specified speed band.
- The secondary stage targets the lower descent-speed band near the specified altitude.
- Independent mechanisms and reliable transitions remain design and verification work.

**Presenter note** — The speed bands are requirements. The analysis explores possible areas under assumed conditions. The mechanical placeholders do not establish release reliability.

**Visual** — 03_Mechanical_CAD/Exploded_View.png

**Source** — 01_Documentation/Official_Problem_Statement.pdf, pp. 1–2; 03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md.

## 5. Mechanical CAD design
**An editable packaging concept at the outer envelope**

- The saved shell has a 150 × 150 × 400 mm bounding envelope.
- Separate bay, partition, electronics and sensor placeholders show spatial intent.
- Wall and partition dimensions are assumptions. Materials, mass and structural margins remain open.

**Presenter note** — The model is conceptual. Bay placeholder dimensions do not establish packed volume or canopy area. The actuator and retention representation is non-functional.

**Visual** — 03_Mechanical_CAD/Isometric_View.png and Sectional_View.png in the same folder.

**Source** — 03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md, §§1–8; RECOVER_X_Conceptual_Assembly.FCStd in the same folder.

## 6. Electronics architecture
**Proposed sensing and read-only data flow**

- ESP32 and BMP280 are proposed. IMU model selection is pending.
- GNSS is optional. Telemetry hardware and power regulation remain unselected.
- Sensor observations would pass through processing and telemetry to a ground station.

**Presenter note** — The barometer needs calibration and environmental assessment. No hardware communication, electrical integration or flight suitability has been demonstrated.

**Visual** — 05_Electronics/SYSTEM_BLOCK_DIAGRAM.svg

**Source** — 05_Electronics/ELECTRONICS_ARCHITECTURE.md; COMPONENT_SELECTION_MATRIX.md and ELECTRONICS_ASSUMPTIONS_AND_RISKS.md in the same folder.

## 7. Flight-state algorithm
**Interpret observations with explicit uncertainty**

- Documented states cover initialization, standby, launch detection, ascent, apogee detection, both descent phases, landing detection and mission completion.
- Sensor noise and missing observations can make state identification ambiguous.
- Thresholds, timing and fault responses require verification.

**Presenter note** — The state diagram is a conceptual observation model. It is not implemented or validated flight control. The primary deployment requirement is immediate after ejection.

**Visual** — 06_Flight_State_Algorithm/FLIGHT_STATE_DIAGRAM.svg

**Source** — 06_Flight_State_Algorithm/FLIGHT_STATE_ALGORITHM.md; STATE_TRANSITION_TABLE.md and ALGORITHM_ASSUMPTIONS_AND_LIMITATIONS.md in the same folder.

## 8. Parachute analysis and simulation evidence
**Useful estimates with unresolved assumptions**

- Analytical sizing uses steady drag balance. Area depends on mass, density, drag coefficient and speed.
- The report's 0.45 m² primary area conflicts with its stated sizing assumptions. Other values come from different assumptions.
- The local 1D simulation is reproducible from its script and CSV. It omits measured inflation, wind and structural dynamics.
- No physical descent or opening-load test is documented.

**Presenter note** — At 1 kg, density 1.10 kg/m³, Cd 0.80 and 20 m/s, the report gives about 0.056 m². The local model uses 0.75 kg and 15 m/s for about 0.07432 m². The gap report uses 0.0751 m². These are separate cases. Ratios of 25 and 64 are dimensionless steady-drag ratios, not measured shock loads.

**Source** — 01_Documentation/RECOVER-X_Engineering_Report.pdf, pp. 4–6; RECOVER-X_Gap_Analysis.pdf, p. 2; 07_Parachute_Analysis/PARACHUTE_ANALYSIS_AUDIT.md; 04_Parachute_Calculations/Descent_Simulation/illustrative_descent.py and .csv.

## 9. Ground station demonstration
**Read-only playback of simulated telemetry**

- Inspect mission status, conceptual state, estimated altitude and timestamped log.
- Pressure, IMU and GNSS values are unavailable in this sample.
- Playback is labeled SIMULATED. No telemetry link has been tested.

**Presenter note** — Start the local dashboard using the instructions in GROUND_STATION_DESIGN.md. Show playback and the unavailable indicators. Use a screenshot or the documentation if the browser is unavailable.

**Source** — 08_Ground_Station/GROUND_STATION_DESIGN.md; DASHBOARD_FEATURE_SPECIFICATION.md and TELEMETRY_DATA_SCHEMA.md in the same folder.

## 10. Requirements traceability and verification
**Connect each claim to its evidence**

- Local IDs R01–R13, D01–D08 and S01–S02 trace the official statement and scope.
- CAD inspection supports envelope review. Analysis and simulation support model review.
- Software checks support local playback and reproducibility. Physical verification remains pending.

**Presenter note** — A simulated speed or altitude does not establish compliance. The verification matrix distinguishes document review, CAD, analysis, software, simulation and physical testing.

**Source** — 09_System_Integration_Review/REQUIREMENTS_TRACEABILITY_MATRIX.md and ENGINEERING_VERIFICATION_MATRIX.md.

## 11. Engineering challenges and unresolved risks
**Close the evidence gaps before claiming performance**

- Recovery-only mass has not been measured. The report's 215 g estimate uses a different scope from the official limit.
- Primary area, drag coefficient and inflation behavior need independent review.
- Sensor accuracy, power, communication reliability and structural capability remain unverified.

**Presenter note** — The 15 G launch and 30 G shock requirements need a load-path assessment and appropriate verification. Steady drag ratios cannot establish shock compliance.

**Source** — 01_Documentation/RECOVER-X_Engineering_Report.pdf, pp. 4–10; 07_Parachute_Analysis/UNRESOLVED_ENGINEERING_QUESTIONS.md; 09_System_Integration_Review/INTEGRATION_GAP_ANALYSIS.md.

## 12. Future development and validation roadmap
**Move from concept review to evidence**

- Reconcile mass scope and sizing assumptions, then review the packaging and interfaces.
- Select and assess components, power and sensing requirements.
- Plan independent analysis and controlled verification with qualified supervision.

**Presenter note** — We have an editable conceptual assembly, documented architecture, analytical estimates, a simplified simulation and a simulated dashboard. Physical integration, load capability and recovery performance remain unverified.

**Source** — 09_System_Integration_Review/INTEGRATION_GAP_ANALYSIS.md and ENGINEERING_VERIFICATION_MATRIX.md.

## Evidence key

For the selection discussion, use the qualitative comparison in SECONDARY_MECHANISM_TRADE_STUDY.md. The local simulation uses a 0.75 kg assumed descending mass, constant density and 15 and 3 m/s sizing targets. Source-report cases retain their own assumptions. The recovery location shown in the dashboard is a separate synthetic scenario.

**Conceptual** means a proposed design or representation. **Analytical** means a calculation under assumptions. **Simulated** means software-generated results. **Physical verification** requires recorded physical evidence. None was identified in the reviewed workspace.
