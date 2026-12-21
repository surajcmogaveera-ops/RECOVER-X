# Component Selection Matrix

**Status**  Preliminary candidates for review. No component has final selection or test evidence in this workspace.

| Component | Purpose | Candidate | Selection Status | Verification Needed |
|---|---|---|---|---|
| Microcontroller | Acquire readings and process onboard data | ESP32 family | Proposed, variant pending | Review interfaces, processing needs, power and environmental suitability |
| Barometric sensor | Provide pressure observations for altitude estimation | BMP280 | Proposed | Review accuracy, calibration, pressure access and response under expected conditions |
| IMU | Provide motion observations where required | Model pending; earlier report mentions MPU6050 | Open | Confirm needed measurement range, noise and suitability for launch conditions |
| GNSS receiver | Provide position for tracking or recovery if needed | None selected | Optional, mission decision pending | Confirm need, antenna placement, reception and power impact |
| Telemetry module | Transfer data to the ground station | None selected | Open | Review permitted communication options, range, link reliability and power |
| Power supply | Provide onboard energy | Battery type not selected | Open | Establish load budget, operating duration, capacity and suitability |
| Power regulation | Supply appropriate power to selected loads | None selected | Open | Review rail requirements, transients, losses and noise after load selection |
| Ground station | Receive and display telemetry | Software and receiver not selected | Concept only | Confirm data format, display needs and compatibility with the chosen link |

The earlier engineering report identifies the MPU6050 as a baseline candidate and flags its measurement range as a concern for shock observations. That mention does not constitute selection. Determine whether shock measurement is required before evaluating alternatives.

Source  `01_Documentation/RECOVER-X_Engineering_Report.pdf`, pp. 7–8. The official statement limits the internal review's sensor analysis to sensors required for parachute actuation.
