# State Transition Table

All transitions are proposed interpretations of observations. They do not command deployment or other hardware. No numerical thresholds or timeout values have been validated.

| Current state | Proposed next state | Required observations | Transition condition (conceptual only) | Timeout or fallback consideration | Verification status |
|---|---|---|---|---|---|
| Initialization | Pre-launch / Standby | Input availability and ground reference | Required starting observations are usable and consistent | If unavailable, retain initialization or mark a fault for review | Unverified |
| Pre-launch / Standby | Launch detection | Change from ground observations | Evidence suggests a possible launch | If change is ambiguous, retain standby or mark uncertainty | Unverified |
| Launch detection | Ascent | Motion if available, increasing altitude trend | Observations support a rising flight phase | If evidence is not corroborated, mark uncertain and reconsider standby | Unverified |
| Ascent | Apogee detection | Altitude trend and available motion observations | Rising trend appears to end | If trend is noisy or missing, mark uncertainty | Unverified |
| Apogee detection | Primary descent | Descent trend and credible phase evidence | Observations support the first descent phase | If evidence is insufficient, retain uncertainty | Unverified |
| Ascent | Primary descent | Credible independent evidence of the first descent phase | Direct classification may be possible without a distinct apogee observation | Do not infer a phase from missing data alone | Unverified |
| Primary descent | Secondary descent phase | Change in descent trend and data health | Observations support a distinct later descent phase | If evidence conflicts, mark uncertain rather than asserting a transition | Unverified |
| Secondary descent phase | Landing detection | Near-ground estimate and descent trend | Observations suggest the end of descent | If ground reference is unreliable, retain uncertainty | Unverified |
| Landing detection | Mission complete | Near-ground observations and available motion evidence | Observations support a stationary, landed interpretation | If movement or uncertainty remains, reconsider the landing interpretation | Unverified |
| Mission complete | No next phase defined | Last valid observations and health | Preserve the observed end state for review | Flag incomplete records | Unverified |
| Any state | Uncertain / fault review | Missing, stale, invalid or conflicting observations | State evidence is insufficient or a sensor fault is indicated | Preserve the last supported state with a quality flag; reassess only with usable evidence | Unverified |

Uncertain / fault review is a cross-cutting data-quality condition. It is not a physical flight phase. Ground telemetry loss is recorded separately from onboard sensor health. No automatic recovery behavior is defined here.
