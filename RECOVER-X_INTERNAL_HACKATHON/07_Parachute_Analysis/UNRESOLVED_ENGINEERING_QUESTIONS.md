# Unresolved Engineering Questions

These questions require independent review. The audit does not choose a design baseline.

| Question | Why it matters | Evidence or review needed |
|---|---|---|
| What is the total descending mass? | Area estimates scale with mass. The examples use 0.50, 0.75 and 1.00 kg. | A complete mass ledger and measured assembled mass when hardware exists. Keep the 300 g recovery-only scope separate. |
| What was the basis of the earlier 0.45 m² primary area? | The engineering report's stated assumptions imply about 7 m/s, outside the primary speed band. | Locate the original derivation, definition of area and input assumptions. Review it against the official requirement. |
| Which area and density definitions apply? | The 0.099, 0.056, 0.0751 and 0.07432 m² examples reflect different targets or inputs. | Agree on projected versus fabric area, the drag coefficient basis and atmospheric conditions. Retain the source cases until reviewed. |
| What is the actual drag behavior? | Cd = 0.80 is an assumption. Shape, orientation and body drag can change the effective result. | Review appropriate aerodynamic evidence and uncertainty for the intended configuration. |
| What does the 30 G shock requirement mean? | A steady drag ratio of 25 or 64 does not determine transient shock. | Confirm the required load definition, axis and pulse conditions. Arrange independent structural and transient-load review. |
| Can the pack volumes fit the actual hardware? | CAD cylinders show reserved space only. | Review actual packed-volume evidence, interfaces and clearances when available. |
| How reliable are pressure-based altitude and phase estimates? | Dynamic pressure, calibration and sensor delay can affect the altitude estimate. | Review sensor selection, pressure environment and error budget. Define approved verification evidence. |
| What is the effect of wind and nonvertical motion? | The drift estimate assumes constant wind and descent speed. The 1D simulation omits lateral motion. | Review environmental assumptions and the recovery implications with the mission team. |
| Can the two simulation cases be reconciled? | The gap figure and local CSV use different assumptions and give different times. | Obtain the gap model's raw data, integration settings and exact input definitions. Review both cases against a documented baseline. |
| What evidence establishes deployment reliability? | No functional mechanism or physical test record was found. | Define an independent, organizer-approved verification plan and record results before claiming reliability. |
| Are the structural and mass requirements met? | CAD geometry and the unverified 215 g estimate do not establish compliance. | Review a scoped recovery mass ledger and the structural load cases. Obtain approved verification evidence. |

## Source trail

- `01_Documentation/Official_Problem_Statement.pdf`, pp. 1–2
- `01_Documentation/RECOVER-X_Engineering_Report.pdf`, pp. 2, 4–6, 8–11
- `01_Documentation/RECOVER-X_Gap_Analysis.pdf`, pp. 1–3
- `03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md`, §§2–7
- `05_Electronics/ELECTRONICS_ARCHITECTURE.md` and `ELECTRONICS_ASSUMPTIONS_AND_RISKS.md`
- `06_Flight_State_Algorithm/FLIGHT_STATE_ALGORITHM.md` and `ALGORITHM_ASSUMPTIONS_AND_LIMITATIONS.md`

This register requests engineering review and evidence. It provides no construction or operational deployment procedure.
