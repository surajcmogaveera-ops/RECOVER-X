# RECOVER-X | Technical panel preparation

Answers reflect the current workspace. Keep the evidence class explicit when responding. The team should acknowledge unresolved questions and identify the verification needed.

## Why two stages?

The official statement specifies a primary descent speed of 20 ± 5 m/s and a secondary speed of 1–3 m/s. Two independent descent mechanisms are required. Our concept reserves separate bays for parachutes. Independence and actual descent performance need verification.

**Evidence** — 01_Documentation/Official_Problem_Statement.pdf, pp. 1–2; 03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md.

## Does the design meet the 300 g limit?

Unknown. The official limit covers the parachute, secondary descent mechanism and release mechanism. The engineering report's nominal 215 g estimate includes items outside that scope and is not a weighed assembly. A recovery-only component ledger and measured masses are needed.

**Evidence** — 01_Documentation/Official_Problem_Statement.pdf, p. 1; RECOVER-X_Engineering_Report.pdf, pp. 8–9; 07_Parachute_Analysis/UNRESOLVED_ENGINEERING_QUESTIONS.md.

## Why do primary canopy areas disagree?

The report includes 0.45 m² without a recoverable derivation. At 1 kg, ρ = 1.10 kg/m³, Cd = 0.80 and 20 m/s, steady balance gives about 0.056 m². The local simulation uses 0.75 kg and 15 m/s, giving about 0.07432 m². The gap figure uses 0.0751 m² under different documented conditions. These cases cannot be treated as interchangeable. Review mass, density, drag coefficient and target speed before selecting a design.

**Evidence** — 01_Documentation/RECOVER-X_Engineering_Report.pdf, pp. 4–5; RECOVER-X_Gap_Analysis.pdf, p. 2; 07_Parachute_Analysis/PARACHUTE_ANALYSIS_AUDIT.md.

## Do the values 25 and 64 prove the 30 G shock requirement?

No. They are dimensionless ratios derived from squared speed ratios under steady-drag assumptions. Peak opening load depends on transient inflation and the structural load path. The workspace contains no physical shock measurement or validated transient model.

**Evidence** — 01_Documentation/RECOVER-X_Engineering_Report.pdf, pp. 4–6; 07_Parachute_Analysis/SIMULATION_EVIDENCE_REGISTER.md.

## Does the CAD prove that the parachutes fit?

The saved concept establishes the shell envelope and reserves space for the two packs. The bay shapes are placeholders. Packed volume, fabric packing, clearances, interfaces and recovery mass need independent assessment.

**Evidence** — 03_Mechanical_CAD/RECOVER_X_Conceptual_Assembly.FCStd; MECHANICAL_DESIGN_SPECIFICATION.md in the same folder.

## How will the system identify altitude and flight state?

The proposed BMP280 would provide pressure observations for an estimated altitude. Calibration, reference pressure, environmental effects and noise matter. The ESP32 is proposed and the IMU model is pending. The state document describes observation evidence and uncertainty. Thresholds and timing have no experimental validation.

**Evidence** — 05_Electronics/ELECTRONICS_ARCHITECTURE.md; 06_Flight_State_Algorithm/ALGORITHM_ASSUMPTIONS_AND_LIMITATIONS.md.

## Is secondary deployment within 600 ± 10 m proven?

No. The simulation uses a nominal altitude and an assumed effective-area ramp. It does not establish sensor error, actual mechanism behavior or deployment altitude. Those interfaces and verification remain pending.

**Evidence** — 01_Documentation/Official_Problem_Statement.pdf, p. 2; 04_Parachute_Calculations/Descent_Simulation/illustrative_descent.py; 09_System_Integration_Review/ENGINEERING_VERIFICATION_MATRIX.md.

## What did the simulation actually verify?

The local 1D model produced a stored trajectory that matched an in-memory replay. Its 22,579 samples use constant density, assumed drag and an assumed 1.5 s area ramp. The last sample is above ground and is not an interpolated landing event. The gap report uses different assumptions and lacks matching source code and raw data. Neither is a physical test.

**Evidence** — 07_Parachute_Analysis/SIMULATION_EVIDENCE_REGISTER.md; 04_Parachute_Calculations/Descent_Simulation/illustrative_descent.csv; 01_Documentation/RECOVER-X_Gap_Analysis.pdf, p. 2.

## How are structural and electrical risks handled?

The 15 G launch and 30 G shock requirements remain unverified. Materials, interfaces and load paths need review. Power and telemetry hardware remain unselected, and environmental suitability needs assessment. The proposed electronics enclosure requires further interface review.

**Evidence** — 01_Documentation/Official_Problem_Statement.pdf, p. 2; 05_Electronics/ELECTRONICS_ASSUMPTIONS_AND_RISKS.md; 09_System_Integration_Review/INTEGRATION_GAP_ANALYSIS.md.

## Is the dashboard receiving live flight data?

No. It plays a local simulated dataset. Pressure, IMU and GNSS are unavailable in the sample. The prototype is read-only and has no tested telemetry link.

**Evidence** — 08_Ground_Station/GROUND_STATION_DESIGN.md; TELEMETRY_DATA_SCHEMA.md and sample_telemetry.json in the same folder.

## What should happen before a stronger readiness claim?

Resolve the sizing and mass scope, review mechanical interfaces and component selection, then agree on a supervised verification plan with qualified reviewers. Record results against each requirement. Physical integration, structural capability and recovery performance remain open.

**Evidence** — 09_System_Integration_Review/REQUIREMENTS_TRACEABILITY_MATRIX.md and ENGINEERING_VERIFICATION_MATRIX.md.
