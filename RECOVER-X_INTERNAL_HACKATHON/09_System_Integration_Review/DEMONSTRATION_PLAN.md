# Internal Demonstration Plan

**Purpose**  Present the concept and the evidence boundaries safely. This is a proposed presentation sequence. It uses documents, saved CAD views and simulated playback only.

## Preparation

- Open `02_Presentation/RECOVER-X_Internal_Hackathon.pptx` and the official statement.
- Open `03_Mechanical_CAD/Isometric_View.png`, `Exploded_View.png` and `Sectional_View.png`.
- Keep `03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md` and `05_Electronics/SYSTEM_BLOCK_DIAGRAM.svg` available.
- Open `06_Flight_State_Algorithm/FLIGHT_STATE_DIAGRAM.svg` and `07_Parachute_Analysis/PARACHUTE_ANALYSIS_AUDIT.md`.
- Start the local dashboard from `08_Ground_Station` using the command below.

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Stop the server with Ctrl+C after the demonstration. Use another local port if 8000 is unavailable.

## Suggested sequence

| Step | Show | Explain |
|---|---|---|
| 1 | Official statement, pp. 1–2 | Scope, recovery mass limit, envelope and descent requirements |
| 2 | Isometric, exploded and sectional CAD views | Separate conceptual bays and electronics space. Dimensions are CAD values. Physical fit and strength remain unverified. |
| 3 | Electronics block diagram | Proposed sensors and controller, open power and link choices, and unconfirmed hardware |
| 4 | Flight-state diagram | Observation labels, uncertainty and fault review. No hardware is commanded. |
| 5 | Parachute analysis audit | Different assumptions behind primary areas, limits of the load ratios, and absence of physical validation |
| 6 | Local dashboard | Show the SIMULATED badge, altitude profile, state labels and timestamped log. Pause or restart playback for discussion. Pressure, IMU and GNSS remain unavailable. |
| 7 | Integration gap analysis | Explain pending decisions and evidence needed before any compliance claim |

## Safety and fallback

Use no physical deployment hardware or live telemetry. Playback controls affect the display only. If the local server is unavailable, show `08_Ground_Station/DASHBOARD_FEATURE_SPECIFICATION.md` and `sample_telemetry.json` as static evidence.

The presentation contains earlier CAD and dashboard placeholders. Use the saved views and dashboard during discussion. Explain that the README also predates these artifacts.

## Review close

State clearly that the workspace supports a conceptual review. No physical integration, structural qualification, deployment reliability or flight performance has been demonstrated.
