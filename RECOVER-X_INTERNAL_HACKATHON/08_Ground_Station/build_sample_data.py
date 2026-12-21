"""Prepare dashboard samples from the existing simulated descent CSV."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "04_Parachute_Calculations/Descent_Simulation" / "illustrative_descent.csv"

def build():
    with SOURCE.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("Simulation CSV is empty")
    samples = []
    next_second = 0
    previous_stage = None
    for i, row in enumerate(rows):
        t = float(row["time_s"])
        stage = row["stage"]
        if t >= next_second or stage != previous_stage or i == len(rows) - 1:
            samples.append({
                "elapsed_s": t,
                "altitude_agl_m": float(row["altitude_agl_m"]),
                "downward_speed_m_s": float(row["downward_speed_m_s"]),
                "state": stage,
                "pressure_pa": None,
                "imu": None,
                "gnss": None,
            })
            next_second = int(t) + 1
        previous_stage = stage
    payload = {
        "schema_version": "1.0",
        "data_source": "SIMULATED",
        "source_file": "04_Parachute_Calculations/Descent_Simulation/illustrative_descent.csv",
        "sampling": "First row at each elapsed second, stage changes, and final row",
        "samples": samples,
    }
    (HERE / "sample_telemetry.json").write_text(
        json.dumps(payload, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    print(f"Wrote {len(samples)} simulated samples")

if __name__ == "__main__":
    build()
