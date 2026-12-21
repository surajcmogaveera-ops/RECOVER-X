# Dashboard Feature Specification

## Implemented features

| Feature | Display behavior |
|---|---|
| Mission status | Shows local playback running, paused or complete |
| Conceptual flight state | Maps the source model's primary and secondary labels to readable names |
| Estimated altitude | Shows the simulated altitude in metres above ground level |
| Pressure | Shows unavailable because the source contains no pressure readings |
| IMU | Shows unavailable with empty axis placeholders |
| GNSS | Shows unavailable with empty latitude and longitude placeholders |
| Telemetry connection | Shows no hardware link |
| Sensor availability | Distinguishes simulated altitude from unavailable sensor channels |
| Altitude profile | Shows the full model trace and the portion reached in playback |
| Telemetry log | Shows recent samples with elapsed timestamps, units and source |
| Playback | Pause and restart the local simulation display |
| Responsive layout | Reflows panels for narrow screens and scrolls the log if needed |

## Data integrity

The SIMULATED badge remains visible. The log labels every row as simulated. The connection status does not claim a working telemetry link. Unavailable values stay unavailable and are never filled with fabricated sensor readings.

The state label comes from the source model's stage field. It is not a verified flight-state detection result. Playback completion means the sample file ended.

## Out of scope

The prototype has no actuator controls, release controls, operational flight logic, hardware receiver, map service or flight qualification features.
