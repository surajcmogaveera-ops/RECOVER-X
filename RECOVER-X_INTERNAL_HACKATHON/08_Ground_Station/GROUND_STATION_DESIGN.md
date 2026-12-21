# RECOVER-X Ground Station Design

**Status**  Read-only concept prototype for internal review. All displayed telemetry is simulated.

## Purpose

The dashboard presents a simple view of a recorded illustrative descent model. It helps reviewers inspect the altitude profile, model stage and sample history. It has no hardware connection and does not control any flight equipment.

## Design

The prototype uses plain HTML, CSS and JavaScript. No package installation or build service is required. The layout adapts to smaller screens and the log can scroll horizontally when needed.

The dashboard reads `sample_telemetry.json`. This file contains a reduced set of rows from `../04_Parachute_Calculations/Descent_Simulation/illustrative_descent.csv`. The sample generator retains the first row at each elapsed second, each stage change and the final row. It does not add sensor measurements.

Playback runs at 12 times the model's elapsed time. Play, pause and reset affect the local display only. The state badge changes at the source model's stage boundary. The pale chart line shows the full simulated profile for context. The darker line and marker show the samples reached in playback.

The electronics architecture proposes a barometer and microcontroller, with an IMU and optional GNSS still under review. Those devices are not connected. The source model contains altitude, downward speed and stage labels. Pressure, IMU and GNSS sensor values remain unavailable.

The recovery panel appears with values at playback completion. It displays a separate synthetic scenario, labeled SIMULATED GNSS. Its fictional launch origin is 0° latitude, 0° longitude. It assumes a constant 4.5 m/s eastward wind for the source model's elapsed duration. Distance is a simple local approximation of wind speed multiplied by duration. The scenario has no measured wind or GNSS input and is not part of the vertical simulation. The source ends above ground, so the panel is an illustrative end-of-playback view.

## Run locally

Open a terminal in this `08_Ground_Station` folder and run

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in a browser. Stop the local server with Ctrl+C. If port 8000 is in use, choose another port and use that port in the browser address.

Opening `index.html` directly may prevent the browser from loading the JSON file. Use the local server for the prototype.

## Regenerate samples

From this folder, run

```powershell
python build_sample_data.py
```

The script reads the existing simulation CSV and regenerates only `sample_telemetry.json` in this folder. Review the source and schema before regenerating if the simulation changes.

## Limits

The prototype does not receive telemetry, estimate altitude from pressure or validate a communication link. The final source sample is still above ground, so playback completion does not assert a detected landing. The model and display provide no evidence of flight readiness.

Related documents are `../05_Electronics/ELECTRONICS_ARCHITECTURE.md` and `../06_Flight_State_Algorithm/FLIGHT_STATE_ALGORITHM.md`.
