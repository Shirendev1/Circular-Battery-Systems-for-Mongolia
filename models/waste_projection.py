"""End-of-life battery projection for Mongolia, 2025-2040.

Three streams, three scenarios each (low / base / high):
  1. EV traction batteries (lithium-ion) - cohort model with Weibull lifetimes
  2. Hybrid traction batteries (mostly NiMH, some Li-ion) - fleet x annual failure rate
  3. Vehicle starter batteries (lead-acid) - fleet / service life

All inputs are in ASSUMPTIONS below. Every number is a scenario estimate,
not a forecast. Run:  python3 models/waste_projection.py
Writes data/waste-projection-2025-2040.csv and research/figures/waste-projection.svg
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEARS = list(range(2025, 2041))
SCEN = ["low", "base", "high"]

ASSUMPTIONS = {
    "ev": {
        # end-of-2025 stock, re-based on 2,011 EVs observed Oct 2025 (MRT / UNESCAP)
        "stock_2025": 2200,
        # estimated history used to build age cohorts (only 2023 and 2025 are sourced)
        "history": {2018: 100, 2019: 150, 2020: 250, 2021: 400, 2022: 650, 2023: 1061, 2024: 1600},
        # annual stock growth 2026-2035 (from data/ev-projections-scenarios.json); halved 2036-2040
        "growth": {"low": 0.225, "base": 0.375, "high": 0.55},
        # Weibull battery life: shape k, mean life in years (shorter = harsher climate, used imports)
        "weibull_k": 3.5,
        "mean_life": {"low": 12, "base": 10, "high": 8},
        # average pack size by model year (kWh) and pack mass per kWh (kg)
        "kwh": [(2023, 50), (2025, 55), (2029, 60), (9999, 65)],
        "kg_per_kwh": 6.7,
    },
    "hybrid": {
        # hybrids in active use, end 2025: ~45% of fleet (MRT, via press 2026);
        # active fleet 0.92 M inspected (2024, NSO via CEIC) to 1.4 M registered (MRT 2025)
        "stock_2025": {"low": 370_000, "base": 450_000, "high": 630_000},
        # stock growth: (to 2030, 2031-2035, 2036-2040)
        "growth": {"low": (0.00, -0.04, -0.04), "base": (0.02, 0.00, -0.03), "high": (0.04, 0.01, -0.02)},
        # share of hybrid packs reaching end of life each year (fleet is old, imported used)
        "eol_rate": {"low": 0.07, "base": 0.09, "high": 0.12},
        "pack_kg": {"low": 40, "base": 45, "high": 50},
    },
    "lead_acid": {
        "fleet_2024": 917_653,  # inspected vehicles, Dec 2024 (NSO via CEIC)
        "growth": {"low": 0.03, "base": 0.05, "high": 0.07},  # until 2030, then halved
        "life_years": {"low": 3.5, "base": 3.0, "high": 2.5},
        "kg": {"low": 16, "base": 18, "high": 20},
    },
}


def weibull_cdf(age, k, mean):
    lam = mean / math.gamma(1 + 1 / k)
    return 1 - math.exp(-((max(age, 0) / lam) ** k))


def ev(s):
    a = ASSUMPTIONS["ev"]
    stock = dict(a["history"])
    stock[2025] = a["stock_2025"]
    for y in range(2026, 2041):
        g = a["growth"][s] if y <= 2035 else a["growth"][s] / 2
        stock[y] = stock[y - 1] * (1 + g)
    k, mean = a["weibull_k"], a["mean_life"][s]

    def pack_kg(my):
        kwh = next(v for lim, v in a["kwh"] if my <= lim)
        return kwh * a["kg_per_kwh"]

    sales, out = {}, {}
    first = min(stock)
    for y in range(first, 2041):
        retired = sum(n * (weibull_cdf(y - c, k, mean) - weibull_cdf(y - 1 - c, k, mean))
                      for c, n in sales.items())
        tonnes = sum(n * (weibull_cdf(y - c, k, mean) - weibull_cdf(y - 1 - c, k, mean)) * pack_kg(c) / 1000
                     for c, n in sales.items())
        prev = stock.get(y - 1, 0)
        sales[y] = max(stock[y] - prev + retired, 0)
        out[y] = (retired, tonnes, stock[y])
    return {y: out[y] for y in YEARS}


def hybrid(s):
    a = ASSUMPTIONS["hybrid"]
    g1, g2, g3 = a["growth"][s]
    stock, out = a["stock_2025"][s], {}
    for y in YEARS:
        if y > 2025:
            stock *= 1 + (g1 if y <= 2030 else g2 if y <= 2035 else g3)
        packs = stock * a["eol_rate"][s]
        out[y] = (packs, packs * a["pack_kg"][s] / 1000, stock)
    return out


def lead_acid(s):
    a = ASSUMPTIONS["lead_acid"]
    fleet, out = a["fleet_2024"], {}
    for y in YEARS:
        g = a["growth"][s] if y <= 2030 else a["growth"][s] / 2
        fleet *= 1 + g
        units = fleet / a["life_years"][s]
        out[y] = (units, units * a["kg"][s] / 1000, fleet)
    return out


STREAMS = {"ev_li_ion": ev, "hybrid": hybrid, "lead_acid": lead_acid}


def run():
    res = {(st, s): f(s) for st, f in STREAMS.items() for s in SCEN}
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data/waste-projection-2025-2040.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["year", "stream", "scenario", "end_of_life_units", "end_of_life_tonnes", "stock_in_use"])
        for (st, s), d in res.items():
            for y in YEARS:
                u, t, k = d[y]
                w.writerow([y, st, s, round(u), round(t, 1), round(k)])
    return res


# ---------- figure: hybrid vs EV (tonnes), static SVG ----------
def svg(res):
    W, H, L, R, T, B = 760, 400, 64, 170, 40, 44
    ymax = 10000
    x = lambda y: L + (y - 2025) / 15 * (W - L - R)
    yv = lambda v: T + (1 - min(v, ymax) / ymax) * (H - T - B)
    blue, orange, ink, ink2, grid = "#257de0", "#f47230", "#191919", "#666666", "#e5e5e5"
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Arial, sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="{L}" y="22" font-size="14" font-weight="bold" fill="{ink}">End-of-life traction batteries, Mongolia (tonnes/year) / Хаягдах батарей (тонн/жил)</text>']
    for v in range(0, ymax + 1, 2000):
        p.append(f'<line x1="{L}" x2="{W - R}" y1="{yv(v)}" y2="{yv(v)}" stroke="{grid}"/>')
        p.append(f'<text x="{L - 8}" y="{yv(v) + 4}" text-anchor="end" fill="{ink2}">{v:,}</text>')
    for y in range(2025, 2041, 5):
        p.append(f'<text x="{x(y)}" y="{H - B + 18}" text-anchor="middle" fill="{ink2}">{y}</text>')

    def band(st, color):
        lo = [(x(y), yv(res[(st, "low")][y][1])) for y in YEARS]
        hi = [(x(y), yv(res[(st, "high")][y][1])) for y in YEARS]
        pts = " ".join(f"{a:.1f},{b:.1f}" for a, b in hi + lo[::-1])
        p.append(f'<polygon points="{pts}" fill="{color}" fill-opacity="0.15"/>')

    def line(st, color):
        pts = " ".join(f"{x(y):.1f},{yv(res[(st, 'base')][y][1]):.1f}" for y in YEARS)
        p.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"/>')

    band("hybrid", blue); band("ev_li_ion", orange)
    line("hybrid", blue); line("ev_li_ion", orange)
    # end labels: hybrid nudged up, EV nudged down so close values never overlap
    for st, name, color, dy in [("hybrid", "Hybrid / Гибрид", blue, -9), ("ev_li_ion", "EV / Цахилгаан", orange, 13)]:
        v = res[(st, "base")][2040][1]
        p.append(f'<circle cx="{x(2040)}" cy="{yv(v)}" r="4" fill="{color}" stroke="#fff" stroke-width="2"/>')
        p.append(f'<text x="{x(2040) + 10}" y="{yv(v) + dy}" fill="{ink}">{name}: {v:,.0f} t</text>')
    p.append(f'<text x="{L}" y="{H - 8}" fill="{ink2}" font-size="11">Line = base scenario, shaded = low–high range. Scenario estimates, not forecasts. Source: models/waste_projection.py</text>')
    p.append("</svg>")
    (ROOT / "research/figures").mkdir(parents=True, exist_ok=True)
    (ROOT / "research/figures/waste-projection.svg").write_text("\n".join(p), encoding="utf-8")


if __name__ == "__main__":
    r = run()
    svg(r)
    for st in STREAMS:
        print(f"\n{st}")
        for y in [2025, 2028, 2030, 2033, 2035, 2038, 2040]:
            print(y, "  ".join(f"{s}: {r[(st, s)][y][0]:>9,.0f} pcs {r[(st, s)][y][1]:>8,.0f} t" for s in SCEN))
