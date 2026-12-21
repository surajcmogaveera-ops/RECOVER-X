# Calculation Assumptions Register

All values below are documentary assumptions or audit arithmetic. None is a physical measurement. PDF page numbers are file pages.

## Steady descent

`01_Documentation/RECOVER-X_Engineering_Report.pdf`, p. 4, gives the steady balance:

- Weight: W = m g, in newtons.
- Drag: Fdrag = ½ ρ Cd A v², in newtons.
- At terminal descent, Fdrag = W, so A = 2 m g / (ρ Cd v²).
- m is total descending mass in kg, g is gravitational acceleration in m/s², ρ is air density in kg/m³, Cd is dimensionless, A is projected reference area in m², and v is air-relative speed in m/s.

The balance assumes steady vertical motion in still air with a fixed effective drag coefficient. Actual wind, orientation, inflation and body drag are not represented separately. A projected reference area is not necessarily the flat fabric area.

| Source | Inputs | Reported or stored output | Status |
|---|---|---|---|
| `RECOVER-X_Engineering_Report.pdf`, p. 5, Table 3 | m = 1.00 or 0.50 kg, ρ = 1.10 kg/m³, Cd = 0.80, g = 9.81 m/s² | At 1 kg, primary areas 0.099, 0.056, 0.036 m² at 15, 20, 25 m/s. Secondary areas 22.30, 3.57, 2.48 m² at 1, 2.5, 3 m/s. At 0.5 kg, corresponding areas are 0.050, 0.028, 0.018 and 11.15, 1.78, 1.24 m². | Rounded illustrative values |
| Same PDF, p. 5, Table 3 | Earlier A = 0.45 m²; m = 1 kg and same ρ and Cd | Implied v = √(2 m g / (ρ Cd A)) ≈ 7.0 m/s | Earlier derivation unavailable |
| Same PDF, p. 5, Table 3 | Equivalent circular projected diameter d = √(4 A / π), in m | Table lists primary 0.36, 0.27, 0.21 m and earlier 0.76 m; secondary 5.33, 2.13, 1.78 m at 1 kg | Equivalent projected diameter only |
| `04_Parachute_Calculations/steady_sizing.py`, lines 5–20 | m = 0.50, 0.75, 1.00 kg, ρ = 1.00 or 1.10 kg/m³, Cd = 0.80, g = 9.81 m/s²; primary 15, 20, 25 m/s and secondary 1, 2, 3 m/s | `steady_sizing.csv` contains 36 cases rounded to five decimals. At 0.75 kg and 1.10 kg/m³, 15 m/s gives 0.07432 m² and 3 m/s gives 1.85795 m². | Parameter sweep |
| `RECOVER-X_Gap_Analysis.pdf`, p. 2, §3 | m = 0.75 kg, Cd = 0.80, density described as ρ(h) = 1.10 − 0.0001 h kg/m³ with h in m | A1 = 0.0751 m² at ~15.5 m/s, A2 = 2.044 m² at ~2.9 m/s | Sizing density for each area is unspecified |

PDF filenames in this register refer to `01_Documentation/`. For the gap density expression, the coefficient must carry units of kg/m⁴ when h is in metres. Its values are 1.00 kg/m³ at 1000 m and 1.04 kg/m³ at 600 m. The reported areas and approximate speeds cannot be reconstructed uniquely without the sizing density and rounding convention. For example, 2.044 m² at 0.75 kg and ρ = 1.00 kg/m³ gives about 3.00 m/s, while at 1.04 kg/m³ it gives about 2.94 m/s. No case is selected as the design baseline.

The report's p. 2 target ranges are 15–16 m/s and 2.8–3.0 m/s. These are illustrative choices within the official bands. They do not establish margins or verified performance.

## Ratios and environmental estimates

| Source | Equation and inputs | Reported output | Limitation |
|---|---|---|---|
| `RECOVER-X_Engineering_Report.pdf`, pp. 2, 4–5 | Fdrag / (m g) = (v0 / vt)² for fixed ρ, Cd and area sized at vt | (20 / 2.5)² = 64; (15 / 3)² = 25 | Dimensionless steady drag ratio. The report's G wording does not establish peak shock acceleration. |
| Same PDF, p. 6, §4.2 | Dynamic pressure q = ½ ρ v², 15–20 m/s | ~124–220 Pa and ~10–20 m apparent altitude error | Approximate pressure-to-altitude conversion depends on local pressure response and port exposure. |
| Same PDF, p. 6, §4.2 | Density comparison with sea-level 1.225 kg/m³ and 1.00–1.05 kg/m³ | ~15–20% larger area | Inverse-density scaling gives about 17–23% at the stated endpoints, holding other inputs fixed. The report's range is approximate. |
| Same PDF, p. 6, §4.2 | 600 m / 3 m/s = 200 s; 5 m/s wind × 200 s | ~1000 m drift | Constant vertical speed and wind, with no trajectory or wind-profile validation. |

For the pressure example, ρ = 1.10 kg/m³ reproduces approximately 124 and 220 Pa. A local hydrostatic approximation gives apparent height error magnitude q / (ρ g), about 11–20 m for full pressure coupling. The actual sign and magnitude depend on the pressure installation. This arithmetic does not establish sensor error in flight.

## Model and timing assumptions

`04_Parachute_Calculations/Descent_Simulation/illustrative_descent.py`, lines 5–28, uses m = 0.75 kg, ρ = 1.10 kg/m³, Cd = 0.80, g = 9.81 m/s², 1000 m initial altitude, zero initial downward speed, 0.01 s time step, 600 m nominal switch and a 1.5 s linear effective-area ramp. Areas are calculated from target speeds of 15 and 3 m/s. It uses a = g − ½ ρ Cd A v |v| / m, then updates downward speed and altitude. The stage label changes at the nominal switch, including during the ramp.

`RECOVER-X_Gap_Analysis.pdf`, p. 3, describes illustrative sampling and confirmation counters. The stated 50 ms sampling interval and five samples correspond to 250 ms. These are example arithmetic, with no timing validation. The conceptual state documents leave thresholds and timing open. No operational control logic is adopted by this audit.
