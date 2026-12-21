# RECOVER-X Parachute Analysis Audit

**Scope**  Desktop review of the existing workspace. This audit does not establish physical performance or flight suitability. Page references count from the first PDF page.

## Governing requirements

`01_Documentation/Official_Problem_Statement.pdf`, pp. 1–2, is the primary source.

| Requirement | Official value | Evidence available |
|---|---|---|
| Outer structure | Maximum Ø150 × 400 mm | CAD envelope matches the limit in `03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md`, §1. Physical fit and tolerances remain unverified. |
| Recovery mass | Maximum 300 g for primary parachute, secondary descent mechanism and release mechanism | No weighed recovery mass. This is not the total descending mass used in the equations. |
| Launch altitude | 1000 ± 100 m AGL | Models use a 1000 m starting altitude in the gap report and local simulation. |
| Primary descent | Immediate deployment after rocket ejection, 20 ± 5 m/s | Illustrative steady estimates fall within 15–25 m/s under selected assumptions. No physical performance evidence. |
| Secondary descent | Deployment at 600 ± 10 m AGL, 1–3 m/s | Simulations use a nominal 600 m switch. This does not verify actual altitude accuracy or descent speed. |
| Structural loads | 15 G launch acceleration, 30 G shock | No structural or shock qualification evidence. |
| Safety | Hazardous chemical explosives and pyrotechnic deployment prohibited | Conceptual non-pyrotechnic intent only. No physical system reviewed. |

The official statement requests descent calculations and preferably supporting simulations. It permits other secondary descent mechanisms. The dual-parachute choice is a project concept.

## Calculation inventory

| Source | Existing calculation or output | Audit finding |
|---|---|---|
| `01_Documentation/RECOVER-X_Engineering_Report.pdf`, pp. 4–5, §4, Fig. 3, Table 3 | Steady drag balance, projected area and equivalent diameter; primary-area discrepancy and speed-squared load ratio | Arithmetic is consistent with the stated illustrative inputs to rounding. No measured drag coefficient or transient load model is supplied. |
| Same report, p. 6, §4.2 | Density comparison, dynamic-pressure estimate and apparent altitude error, wind drift estimate | Order-of-magnitude estimates. Local atmosphere, pressure-port response and wind are unmeasured. |
| Same report, pp. 8–10, §§9–10 | 215 g recovery estimate, 85 g nominal margin, TBD mass ledger and verification risks | No item-level weighed evidence. Ledger includes electronics and shell, outside the official recovery-only cap. The estimate cannot establish compliance. |
| `01_Documentation/RECOVER-X_Gap_Analysis.pdf`, p. 2, §3, Fig. 1 | Time-stepped vertical descent with variable density and an assumed inflation ramp | Reported switch 26.9 s and landing 231.2 s are simulation outputs. No corresponding implementation for that exact case was found. |
| Same gap report, p. 3, §4 | Illustrative state pseudocode includes sample-count and time arithmetic | Timing is conceptual and unvalidated. No executed firmware evidence is provided. |
| `04_Parachute_Calculations/steady_sizing.py`, lines 5–20, and `04_Parachute_Calculations/steady_sizing.csv`, rows 2–37 | 36 steady-area cases across masses, densities and target speeds | Formula and units are explicit. CSV is a parameter sweep, not test data. |
| `04_Parachute_Calculations/Descent_Simulation/illustrative_descent.py`, lines 5–35, and `04_Parachute_Calculations/Descent_Simulation/illustrative_descent.csv` | Constant-density 1D time integration with an assumed effective-area ramp | In-memory replay matches all 22,579 stored samples. This verifies reproducibility of the code and file, not physical accuracy. |
| `02_Presentation/RECOVER-X_Internal_Hackathon.pptx`, slide 6, and `02_Presentation/build_presentation.py`, lines 89–98 | Repeats 1 kg sizing examples, speed ratio and 0.45 m² conflict | Illustrative summary of the engineering report. Slide labels the ratio as a speed ratio squared. |
| `README.md`, open engineering decisions and analytical files | Summarizes area conflict, ratio and simulation assumptions | Summary only. The README's maturity description predates the conceptual CAD and should not be treated as current evidence. |

`03_Mechanical_CAD/Mechanical_Design_Notes.pdf`, pp. 1–2, and `03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md`, §§2–4, describe space placeholders. The pack cylinders do not establish canopy area or actual packed volume. `05_Electronics/ELECTRONICS_ARCHITECTURE.md` and `05_Electronics/ELECTRONICS_ASSUMPTIONS_AND_RISKS.md` identify pressure sensing and timing uncertainties. `06_Flight_State_Algorithm/FLIGHT_STATE_ALGORITHM.md` and `06_Flight_State_Algorithm/ALGORITHM_ASSUMPTIONS_AND_LIMITATIONS.md` describe unvalidated observation states. These files provide no additional sizing or flight-test results.

## Primary area conflict

The engineering report, p. 5, records an earlier **0.45 m²** value without its original derivation. Under that page's stated 1.00 kg, 1.10 kg/m³, Cd = 0.80 assumptions, the steady equation implies about **7.04 m/s**, outside the primary requirement. At the same assumptions, 15, 20 and 25 m/s give approximately **0.09909, 0.05574 and 0.03567 m²**. The report rounds these to 0.099, 0.056 and 0.036 m².

The gap report, p. 2, uses 0.75 kg and reports **0.0751 m²** at roughly 15.5 m/s. The local script at 0.75 kg and constant 1.10 kg/m³ gives **0.07432 m²** for 15 m/s. The gap report uses a varying density and does not specify the exact density at which each area was sized. These figures cannot be treated as one approved area. The source and area definition for 0.45 m² remain open.

The engineering report, p. 2, recommends targeting 15–16 m/s and 2.8–3.0 m/s. These are proposed targets within the official bands, with little margin at the boundaries. The local model uses the exact 15 and 3 m/s edges. Its transient speeds do not remain in those bands throughout the simulation, and the model does not establish an acceptable interpretation of the transition periods.

## Load interpretation

The engineering report, pp. 2, 4–5, calls the values 64 and 25 opening-load ratios and sometimes labels them G. The relation shown is a dimensionless drag-to-weight ratio at a specified speed, assuming the same effective area and drag coefficient as at the target terminal speed. It is not a measured peak acceleration. Inflation history, structural response and the definition of the 30 G shock case are absent. No conclusion about compliance follows from comparing 25 or 64 directly with 30 G.

## Audit conclusion

**Supported**  The stated steady equations reproduce the rounded example areas, and the local simulation reproduces its CSV.

**Conflicting**  Primary areas use different assumptions or an untraced earlier value. The report's G labels imply more than the ratio calculation establishes. The gap figure and local simulation are different cases.

**Unknown**  Actual mass, drag coefficients, packed volume, transient loads, pressure error, deployment reliability and physical performance remain unverified. See the companion registers for evidence and independent review questions.
