# RECOVER-X Flight-State Algorithm

**Project**  UVCE MARVEL · IN-SPACe CanSat 2027  
**Status**  Conceptual state interpretation for internal review. No flight-control implementation or validated thresholds exist in this document.

## Purpose

The proposed state model describes how observations might be interpreted during a mission. A state is a label for the current phase, with evidence and uncertainty attached. State labels do not command hardware. The model is intended for discussion and later verification.

## Proposed states

| State | Purpose | Observations | Evidence before considering a transition |
|---|---|---|---|
| Initialization | Establish whether the system has a usable starting context | Proposed sensor availability, configuration and ground reference | Required inputs and reference are available and internally consistent before considering standby |
| Pre-launch / Standby | Represent the system while waiting for flight | Stable ground-reference observations and sensor health | A credible change from the standby observations before considering launch detection |
| Launch detection | Assess whether a possible launch occurred | Motion observations if an IMU is selected, plus pressure trend where useful | Consistent observations supporting ascent, with ambiguous changes treated as uncertain |
| Ascent | Describe the rising phase | Pressure-derived altitude trend and available motion observations | Evidence that the rising trend is ending before considering apogee detection |
| Apogee detection | Assess the change from rising to descending | Altitude trend and any corroborating motion observations | A credible change in trend and independent evidence of the descent phase before classifying primary descent |
| Primary descent | Represent the observed first descent phase | Altitude and descent trend, sensor health and any available phase evidence | A credible change in descent behavior consistent with the secondary phase |
| Secondary descent phase | Represent the observed later descent phase | Altitude and descent trend, data quality and optional position | Evidence consistent with approaching or reaching the ground before considering landing detection |
| Landing detection | Assess whether descent has ended | Near-ground altitude estimate and evidence of low motion where available | Consistent observations supporting a stationary, landed interpretation |
| Mission complete | Record the end of the observed mission | Last valid state, observation history and health | No automatic next phase is defined. Review incomplete or contradictory records separately |

The apogee label describes an observed trend change. Primary descent may be recognized directly when reliable phase evidence is available. The state model does not imply that primary deployment waits for apogee detection. The official statement specifies immediate primary deployment after rocket ejection.

## Sensor inputs

The proposed ESP32 would host state interpretation. The proposed BMP280 would provide pressure observations for an estimated altitude relative to a ground reference. An IMU is pending selection and may provide motion observations. GNSS is optional and could provide position if the mission requires it. No hardware is confirmed.

The proposed telemetry link would convey available state and health information to the ground station. Missing ground-station data does not by itself prove an onboard sensor failure.

## Uncertainty

When observations are missing, stale or contradictory, the concept records uncertainty instead of asserting a new phase. Persistent sensor faults need explicit review. The transition table and diagram describe these paths at a conceptual level. No timeout values, thresholds or actuator behavior are specified.

## References

- `05_Electronics/ELECTRONICS_ARCHITECTURE.md`
- `05_Electronics/COMPONENT_SELECTION_MATRIX.md`
- `05_Electronics/ELECTRONICS_ASSUMPTIONS_AND_RISKS.md`
- `03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md`
- `01_Documentation/Official_Problem_Statement.pdf`, pp. 1–2
