"""Draw an SVG from the stored illustrative descent samples."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
with (HERE / "illustrative_descent.csv").open(encoding="utf-8", newline="") as source:
    rows = list(csv.DictReader(source))
points = [(float(r["time_s"]), float(r["altitude_agl_m"])) for r in rows]
end = points[-1][0]
switch = next(t for (t, _), row in zip(points, rows) if row["stage"] == "secondary")
left, right, top, bottom = 82, 925, 60, 390
def x(t):
    return left + (right - left) * t / end
def y(h):
    return bottom - (bottom - top) * h / 1000

sampled = points[::20] + [points[-1]]
line = " ".join(f"{x(t):.2f},{y(h):.2f}" for t, h in sampled)
parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 460">',
         '<rect width="1000" height="460" rx="12" fill="#f5f8fa"/>',
         '<g font-family="Arial,sans-serif" fill="#18344f">',
         '<text x="28" y="34" font-size="23" font-weight="bold">Simulated vertical descent</text>']
for h in range(0, 1001, 250):
    parts.append(f'<path d="M{left} {y(h):.2f} H{right}" stroke="#d4e0e8"/>')
    parts.append(f'<text x="70" y="{y(h)+5:.2f}" text-anchor="end" font-size="15">{h}</text>')
for t in range(0, 201, 50):
    parts.append(f'<text x="{x(t):.2f}" y="415" text-anchor="middle" font-size="15">{t}</text>')
parts += [f'<path d="M{x(switch):.2f} {top} V{bottom}" stroke="#a65b00" stroke-dasharray="6 5" stroke-width="2"/>',
          f'<polyline points="{line}" fill="none" stroke="#007f79" stroke-width="4"/>',
          f'<text x="{x(switch)+12:.2f}" y="82" font-size="15" fill="#864900">Model stage change</text>',
          '<text x="28" y="53" font-size="14">m AGL</text>',
          '<text x="510" y="445" font-size="15" text-anchor="middle">Elapsed time (s) · 1D model · assumed inputs</text>',
          '</g></svg>']
(HERE / "Simulated_Descent_Plot.svg").write_text("\n".join(parts), encoding="utf-8")
