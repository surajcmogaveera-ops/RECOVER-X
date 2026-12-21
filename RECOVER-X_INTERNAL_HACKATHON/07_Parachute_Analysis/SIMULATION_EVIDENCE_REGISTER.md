# Simulation and Evidence Register

## Evidence classes

| Evidence | Location | What it supports | What it cannot establish |
|---|---|---|---|
| Analytical estimates | `01_Documentation/RECOVER-X_Engineering_Report.pdf`, pp. 4–6 | Steady balance, example area, equivalent diameter, simplified ratios and environmental estimates | Measured canopy performance or peak shock |
| Parameter sweep | `04_Parachute_Calculations/steady_sizing.py` and `steady_sizing.csv` | Reproducible numerical evaluation of the steady equation for 36 cases | Independent aerodynamic validation |
| Reported simulation | `01_Documentation/RECOVER-X_Gap_Analysis.pdf`, p. 2, Fig. 1 | Illustrative altitude and downward speed versus time | Physical test or independently reproduced result for the report's exact case |
| Local simulation | `04_Parachute_Calculations/Descent_Simulation/illustrative_descent.py` and `illustrative_descent.csv` | Reproducible 1D numerical trajectory for the code's assumptions | Measured inflation, shock, wind drift or flight performance |
| CAD concept | `03_Mechanical_CAD/RECOVER_X_Conceptual_Assembly.FCStd` and `MECHANICAL_DESIGN_SPECIFICATION.md`, §§2–4 | Spatial placeholders for the two packs | Canopy area, measured packing volume or deployment fit |
| Physical tests | No test records identified in the reviewed workspace | No physical evidence available for this audit | Mass compliance, load capability, descent speed or reliability |

## Gap-report simulation

`01_Documentation/RECOVER-X_Gap_Analysis.pdf`, p. 2, §3 and Fig. 1, describes a 1D vertical simulation starting at 1000 m AGL. It uses a representative 0.75 kg mass, Cd = 0.80, density ρ(h) = 1.10 − 0.0001 h kg/m³ with h in metres, areas 0.0751 and 2.044 m², and an assumed 1.5 s inflation ramp. The figure reports a 600 m switch at 26.9 s and landing at 231.2 s. Approximate speeds are 15.5 and 2.9 m/s.

The report does not provide the exact code, integration step, initial speed, area-selection density or raw trajectory for that figure. Its density varies with altitude. The results are reported simulation estimates and cannot be independently reproduced from a matching implementation in the workspace.

## Local simulation

The local script uses 0.75 kg, constant density 1.10 kg/m³, Cd = 0.80 and g = 9.81 m/s². It starts at 1000 m with zero downward speed. It calculates areas from 15 and 3 m/s, giving 0.07432 and 1.85795 m². It uses a 0.01 s step, a nominal 600 m switch and a 1.5 s linear ramp in effective area. The speed update precedes the altitude update.

The stored CSV has 22,579 samples. Its first secondary-labeled sample is at 27.72 s and 599.977 m AGL. The last sample is at 225.78 s, 0.001 m AGL and 3.0 m/s downward. This last sample is above ground. The script stops when altitude becomes nonpositive and does not interpolate a ground-contact event. The secondary label includes the assumed ramp.

An in-memory replay of the existing script matched every stored CSV row. This is a reproducibility check of the software and file. The local model has different density and area assumptions from the gap figure, so its times are not a direct reproduction of that figure.

## Limitations

The 1D model omits wind, attitude, body drag as a separate term, measured inflation behavior and structural dynamics. It does not model sensor error or demonstrate that actual secondary deployment occurs within the official altitude tolerance. The time step and ramp are assumptions. A ramp in effective area provides no validated peak opening load.

The engineering report's verification register, pp. 9–10, lists physical and software checks as pending or in analysis. The gap report, p. 1, marks some items covered conceptually. Neither is evidence of a passed physical test.
