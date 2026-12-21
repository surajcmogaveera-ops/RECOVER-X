# Electronics Assumptions and Risks

**Status**  Open issues for concept review. No electrical or environmental test results are available here.

## Assumptions

- The ESP32 and BMP280 are proposed candidates. Their final variants and suitability remain unconfirmed.
- An IMU may support state estimation. Its exact model and required measurement range remain open.
- GNSS is optional. Position displays depend on a valid position source and should show when data is unavailable.
- The telemetry path and ground station are conceptual. No communication technology, range or working receiver is assumed.
- The CAD electronics region is a space allocation. It does not establish enclosure protection, mounting or electrical compatibility.

## Risk register

| Issue | Why it matters | Verification needed |
|---|---|---|
| Sensor accuracy and calibration | Pressure errors and processing delay can affect altitude estimates. Motion sensors can have bias or saturate. | Review sensor data, ground reference, pressure access and calibration methods. Define accuracy and timing checks against mission needs. |
| Power budget and battery | Loads, operating duration and transient demand are not yet known. | Build a load budget from selected component data. Review battery capacity, regulation, margins and operating conditions. |
| Communication range and reliability | The ground station may lose data if the link is weak or interrupted. | Define the required coverage and permitted communication options. Review link performance and plan representative range and interruption checks. |
| Electrical noise | Power disturbances or nearby electronics may degrade readings or communication. | Review the power architecture, wiring layout and noise sources. Plan measurements once hardware is selected. |
| Enclosure and environment | Protection can conflict with pressure access, antenna reception and heat dissipation. | Review enclosure materials, mounting, environmental access and thermal conditions with the mechanical team. |
| Launch-environment suitability | Components and connections have no demonstrated launch or shock capability. | Review applicable component data and mounting. Define approved verification against the 15 G launch and 30 G shock requirements. |
| Data quality and provenance | Missing or stale readings can mislead the ground operator. | Define health and freshness indicators. Verify that the interface distinguishes simulated, recorded and live data. |

## Open decisions

1. Confirm which sensor observations are necessary and choose the IMU only after defining its required range.
2. Establish the power budget and select the battery and regulation architecture.
3. Select a permitted telemetry approach and decide whether GNSS is needed.
4. Review packaging with the mechanical team and document verification evidence as it becomes available.

The official problem statement is the governing source for competition constraints. This architecture has no demonstrated flight capability.
