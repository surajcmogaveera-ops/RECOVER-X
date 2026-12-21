"""Simplified 1D vertical descent simulation, for concept exploration only."""
import csv
from pathlib import Path

M, RHO, CD, G = 0.75, 1.10, 0.80, 9.81
DT, SWITCH_M, INFLATION_S = 0.01, 600.0, 1.5
PRIMARY_V, SECONDARY_V = 15.0, 3.0

def area(v):
    return 2 * M * G / (RHO * CD * v**2)

def simulate():
    h, down, t, switch_time = 1000.0, 0.0, 0.0, None
    while h > 0 and t < 1000:
        if switch_time is None and h <= SWITCH_M:
            switch_time = t
        if switch_time is None:
            a = area(PRIMARY_V)
            stage = "primary"
        else:
            fraction = min(1.0, (t - switch_time) / INFLATION_S)
            a = area(PRIMARY_V) + fraction * (area(SECONDARY_V) - area(PRIMARY_V))
            stage = "secondary"
        acceleration = G - 0.5 * RHO * CD * a * down * abs(down) / M
        yield (round(t, 2), round(h, 3), round(down, 3), stage)
        down += acceleration * DT
        h -= down * DT
        t += DT

if __name__ == "__main__":
    out = Path(__file__).with_name("illustrative_descent.csv")
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["time_s", "altitude_agl_m", "downward_speed_m_s", "stage"])
        writer.writerows(simulate())
    print(out)
