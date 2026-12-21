# RECOVER-X | Team demonstration script

**Duration** — 4 minutes. Use the slide content document and the existing CAD images. Show the local dashboard in read-only simulated playback. No hardware or deployment demonstration is needed.

## Preparation

Open the CAD isometric, sectional and labeled images in advance. Start the local dashboard using the instructions in 08_Ground_Station/GROUND_STATION_DESIGN.md. Check that the SIMULATED label is visible. Keep the status one-page summary and traceability matrix available. If playback is unavailable, show the dashboard design document and explain the limitation.

## 0:00–0:35 | Slides 1–3 | Presenter 1

Show the problem and mission slides.

“RECOVER-X explores autonomous descent and recovery for a CanSat. The official statement calls for two independent descent mechanisms. The primary descent speed is 20 plus or minus 5 metres per second, and the secondary speed is 1 to 3. We are developing a concept within the 150 millimetre diameter and 400 millimetre height envelope. Our work connects the packaging concept, observation architecture and analysis to the official requirements.”

## 0:35–1:15 | Slides 4–5 | Presenter 1

Show the exploded and sectional CAD views.

“The concept reserves separate spaces for the primary and secondary parachutes and a protected electronics compartment. The CAD is editable and shows our proposed arrangement. The saved shell reaches the outer envelope. Internal dimensions are assumptions, and the pack shapes are placeholders. We still need to establish packing fit, recovery mass and structural capability. The mechanism representation is non-functional.”

## 1:15–1:55 | Slides 6–7 | Presenter 2

Show the electronics block diagram and flight-state diagram.

“We propose an ESP32 and a BMP280 barometer. The IMU, telemetry hardware and power system remain open selections. The barometer provides pressure for an altitude estimate that needs calibration. Our state diagram organizes observations from standby through ascent and descent, including uncertainty and faults. Its thresholds and timing have not been validated. The diagram is conceptual documentation.”

## 1:55–2:40 | Slide 8 | Presenter 2

Show the analysis evidence summary.

“Our sizing calculations use steady drag balance. The report contains a 0.45 square metre primary area that conflicts with its stated sizing assumptions. Different masses and target speeds also produce different areas. The local one-dimensional simulation is reproducible from its script and data, with assumed drag and an effective-area ramp. It cannot establish opening shock or physical descent performance. We have no physical test evidence for those claims.”

## 2:40–3:20 | Slide 9 | Presenter 3

Show dashboard playback, point to the SIMULATED badge and timestamped log.

“This is the read-only ground station prototype. The altitude and conceptual state come from a local simulated dataset. Pressure, IMU and GNSS readings are unavailable in this sample, and no telemetry link has been tested. We can review the playback and log without implying that a vehicle is connected.”

## 3:20–4:00 | Slides 10–12 | Presenter 3

Show the traceability matrix and status summary.

“The review matrix links requirements to the evidence we have. CAD supports an envelope review, and analysis and simulation support examination of assumptions. Structural capability, mass compliance and recovery reliability remain open. Our next priorities are to reconcile sizing and mass, review interfaces and component selections, and plan supervised verification. RECOVER-X has a documented concept and simulated demonstration. Physical integration and performance verification are the next steps.”
