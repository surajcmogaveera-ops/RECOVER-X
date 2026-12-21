"""Illustrative steady descent sizing. No opening-shock or test validation."""
import csv
from pathlib import Path

G = 9.81
CD = 0.80
MASSES_KG = (0.50, 0.75, 1.00)
DENSITIES = (1.00, 1.10)  # kg/m^3, illustrative range
SPEEDS = (("primary", 15), ("primary", 20), ("primary", 25),
          ("secondary", 1), ("secondary", 2), ("secondary", 3))

def area(mass, density, cd, speed):
    return 2 * mass * G / (density * cd * speed**2)

if __name__ == "__main__":
    out = Path(__file__).with_name("steady_sizing.csv")
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["stage", "total_descending_mass_kg", "density_kg_m3",
                         "Cd_assumed", "target_speed_m_s", "projected_area_m2"])
        for m in MASSES_KG:
            for rho in DENSITIES:
                for stage, v in SPEEDS:
                    writer.writerow([stage, m, rho, CD, v, f"{area(m, rho, CD, v):.5f}"])
    print(out)
