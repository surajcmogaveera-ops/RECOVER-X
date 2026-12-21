# Algorithm Assumptions and Limitations

**Status**  Open assumptions for conceptual review. No validated performance or flight readiness is claimed.

## Sensor assumptions

- Barometric altitude is an estimate. A ground reference and calibration review are needed. Atmospheric conditions and pressure access can affect the estimate.
- Sensor noise, vibration and environmental effects can cause false state detections. Motion observations may also be biased or outside the selected sensor's range.
- The BMP280 and ESP32 are proposed. The IMU model is pending and GNSS is optional. No final hardware selection is confirmed.
- Position is unavailable when no valid position source is present. State interpretation should not assume GNSS availability.

## Timing and thresholds

Transition thresholds, observation windows and timing have not been experimentally validated. The documents intentionally leave them unspecified. Later work needs agreed evidence criteria, representative data and review of estimation delay and false detections.

## Missing data and faults

Sensor failure, stale observations and contradictory trends can leave the state uncertain. Preserve the last supported interpretation with a quality indication and avoid presenting an uncertain state as confirmed. The eventual design needs a reviewed fault policy.

Missing telemetry can result from the communication path. It should be visible at the ground station and kept distinct from onboard sensor failure. A lost link does not establish the current flight state.

## Evidence and scope

The workspace contains conceptual documentation and an illustrative simulation. No flight-test evidence was identified in the project documentation reviewed for this task. Simulation does not establish flight performance.

The state model describes observation and classification only. It contains no operational release circuitry, actuator-control instructions or deployment timing instructions. Physical deployment behavior and verification require separate authorized engineering review.

## Verification still needed

1. Confirm required sensors and their suitability for the expected environment.
2. Define state evidence and data-quality criteria with the team.
3. Review representative simulated and bench observations, including missing and misleading inputs.
4. Record results and limitations before making any claim about detection performance.

See `05_Electronics/ELECTRONICS_ARCHITECTURE.md` and `05_Electronics/ELECTRONICS_ASSUMPTIONS_AND_RISKS.md` for the proposed architecture and open risks.
