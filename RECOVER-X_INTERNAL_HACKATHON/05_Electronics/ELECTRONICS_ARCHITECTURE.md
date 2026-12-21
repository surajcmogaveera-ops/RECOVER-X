# RECOVER-X Electronics Architecture

**Project**  UVCE MARVEL · IN-SPACe CanSat 2027  
**Status**  Concept for internal review. No electronics have been selected, assembled or tested.

## Purpose

The proposed electronics would collect sensor readings, estimate the CanSat's state and send status information to a ground station. The design is at the architecture stage. Component choices, interfaces, power and communications remain open.

## Proposed roles

| Element | Role | Decision status |
|---|---|---|
| ESP32 | Proposed onboard microcontroller for acquiring readings and preparing data | Proposed family, board variant unconfirmed |
| BMP280 | Proposed barometric pressure sensor for estimating altitude relative to a ground reference | Proposed, accuracy and installation unverified |
| IMU | Candidate source of motion and orientation information where needed for state estimation | Exact model pending |
| GNSS receiver | Optional source of position data for tracking and recovery | Mission need and model pending |
| Telemetry module | Proposed communication path from CanSat to ground station | Technology and module pending |
| Power supply and regulation | Supply suitable power to onboard electronics | Battery, regulation and budget pending |
| Ground station | Proposed receiver and display for flight data and recovery information | Software and receiving hardware pending |

No component is confirmed for the final design. The model in the mechanical folder contains space placeholders, not installed electronics.

## High-level data flow

1. Sensors would provide pressure and, if selected, motion and position observations to the microcontroller.
2. The microcontroller would process readings, assess data quality and estimate relevant flight information. Pressure-based altitude needs a ground reference and calibration review.
3. The onboard data processing stage would prepare timestamped measurements and status for the proposed telemetry link.
4. The telemetry module would carry data to the ground station, subject to link selection and verification.
5. The ground station would display available altitude, descent information and data health. Position would appear only if a position source is provided and valid.

The processing stage is a software function on the proposed microcontroller. The diagram does not imply a separate processing board. Ground-station displays should distinguish simulated, recorded and live data.

## Power and packaging

The power source and regulation architecture are not selected. A budget should account for each selected load and relevant operating conditions before choosing a battery. The mechanical concept reserves a lower electronics region. Enclosure protection, mounting, pressure access and electrical noise control need review alongside the mechanical design.

## Scope and references

This document describes functions and information flow only. Circuit connections, pin assignments and operational deployment or release-control instructions are outside its scope.

The governing source is `01_Documentation/Official_Problem_Statement.pdf`, pp. 1–2. Candidate roles also draw on `01_Documentation/RECOVER-X_Engineering_Report.pdf`, pp. 7–8. The mechanical context is in `03_Mechanical_CAD/MECHANICAL_DESIGN_SPECIFICATION.md`.
