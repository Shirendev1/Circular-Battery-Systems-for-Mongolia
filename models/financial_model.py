"""Financial feasibility for MCBI, in two parts.

A. Battery diagnostics centre after the 18-month pilot (hybrid packs first):
   unit economics, break-even throughput, 10-year cash flow and NPV.
B. Modular preprocessing hub (1,500 t/year): feedstock available from the
   waste projection, margin per tonne, NPV by start year.

All inputs are in the dictionaries below. Scenario estimates, not forecasts.
Run: python3 models/financial_model.py   (writes data/financial-model-results.json)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "models"))
import waste_projection as wp  # noqa: E402

USD = 3600   # MNT per USD (Dec 2026, rounded)
EUR = 4140   # MNT per EUR (assumes EUR/USD 1.15)
DISCOUNT = 0.12  # real discount rate; Mongolian lending rates are high
M = 1e6

# ---------------- A. Diagnostics centre ----------------
CENTRE = {
    # fixed cost per year (MNT), steady state after the pilot
    "staff_monthly": {"manager": 4.0e6, "technical_lead": 5.0e6, "technician_1": 2.8e6,
                      "technician_2": 2.8e6, "hse_data": 3.5e6, "admin_finance": 2.5e6},
    "social_insurance": 0.125,
    "rent": 45e6, "utilities": 18e6, "insurance": 9.6e6, "it_hosting": 4.8e6,
    "maintenance_calibration": 8e6, "admin_other": 15e6,
    "base_capacity_packs": 4000,        # with 2 technicians, 150 m2
    "extra_technician_per_packs": 2000,  # one more technician per 2,000 packs above base
    # per pack (hybrid, ~45 kg)
    "core_purchase": 80e3,    # paid to garages/owners for the used pack
    "handling": 90e3,         # transport 40k + packaging 20k + test labour/consumables 30k
    "share_refurb": 0.35,     # grade A/B: refurbished by module replacement
    "share_recycle": 0.55,    # grade C: sold to licensed recycler / exporter
    "share_hazard": 0.10,     # grade D: special handling, disposal cost
    "refurb_cost": 400e3,     # replacement modules + labour
    "refurb_price": 1300e3,   # sale price of a refurbished, tested, labelled pack
    "scrap_price_per_kg": 1.0 * USD,  # NiMH scrap, net of export logistics
    "hazard_cost_per_kg": 4000,
    "pack_kg": 45,
    "epr_fee_per_pack": 0,    # paid by importers once a battery EPR exists
    "equipment_replacement": 300e6,  # one-off, year 1 (pilot equipment is grant-funded)
}


def centre_fixed(c, packs=0):
    staff = sum(c["staff_monthly"].values()) * 12
    extra = max(0, packs - c["base_capacity_packs"])
    staff += -(-extra // c["extra_technician_per_packs"]) * c["staff_monthly"]["technician_1"] * 12
    staff *= 1 + c["social_insurance"]
    return staff + c["rent"] + c["utilities"] + c["insurance"] + c["it_hosting"] + \
        c["maintenance_calibration"] + c["admin_other"]


def centre_margin(c):
    rev = c["share_refurb"] * c["refurb_price"] + c["share_recycle"] * c["scrap_price_per_kg"] * c["pack_kg"] \
        + c["epr_fee_per_pack"]
    cost = c["core_purchase"] + c["handling"] + c["share_refurb"] * c["refurb_cost"] \
        + c["share_hazard"] * c["hazard_cost_per_kg"] * c["pack_kg"]
    return rev - cost


def breakeven(c):
    m = centre_margin(c)
    if m <= 0:
        return None
    for n in range(0, 40001, 50):
        if n * m >= centre_fixed(c, n):
            return n
    return None


def npv(flows, rate=DISCOUNT):
    return sum(f / (1 + rate) ** t for t, f in enumerate(flows, start=1))


def irr(flows):
    lo, hi = -0.99, 1.0
    f = lambda r: sum(x / (1 + r) ** t for t, x in enumerate(flows, start=1))
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return mid


def centre_cashflow(c, ramp):
    rows = []
    for i, packs in enumerate(ramp):
        rev_cost_margin = packs * centre_margin(c)
        fixed = centre_fixed(c, packs)
        capex = c["equipment_replacement"] if i == 0 else 0
        rows.append({"year": 2028 + i, "packs": packs, "contribution": rev_cost_margin,
                     "fixed": fixed, "capex": capex, "net": rev_cost_margin - fixed - capex})
    return rows


# ---------------- B. Preprocessing hub ----------------
HUB = {
    "capacity_t": 1500, "utilisation_max": 0.8,
    "capex_eur": {"low": 4e6, "base": 5e6, "high": 6e6},  # repo benchmark, data-sources.md s.7
    "life_years": 15,
    "opex_eur_per_t": {"low": 600, "base": 750, "high": 900},  # repo benchmark
    "black_mass_yield": 0.45, "black_mass_eur_per_t": {"low": 1200, "base": 1500, "high": 1800},
    "other_metals_yield": 0.20, "other_metals_eur_per_t": 1200,
    "gate_fee_eur_per_t": 0,  # EPR-funded fee per tonne accepted
    # share of end-of-life packs that reach the hub, by year (needs EPR to rise)
    "collection": {2028: 0.15, 2030: 0.30, 2032: 0.45, 2035: 0.60, 2040: 0.70},
    "hybrid_share_to_hub": 0.65,  # grades C + D; A/B go back to use
}


def collection_rate(y):
    pts = sorted(HUB["collection"].items())
    if y <= pts[0][0]:
        return pts[0][1]
    for (y0, v0), (y1, v1) in zip(pts, pts[1:]):
        if y <= y1:
            return v0 + (v1 - v0) * (y - y0) / (y1 - y0)
    return pts[-1][1]


def hub_feed(scen):
    h, e = wp.hybrid(scen), wp.ev(scen)
    return {y: collection_rate(y) * (h[y][1] * HUB["hybrid_share_to_hub"] + e[y][1]) for y in wp.YEARS}


def hub_margin_per_t(case="base", gate=None):
    rev = HUB["black_mass_yield"] * HUB["black_mass_eur_per_t"][case] + \
        HUB["other_metals_yield"] * HUB["other_metals_eur_per_t"] + \
        (HUB["gate_fee_eur_per_t"] if gate is None else gate)
    return rev - HUB["opex_eur_per_t"][case]


def hub_cashflow(start, scen="base", case="base", gate=0, fixed_eur=250e3):
    feed = hub_feed(scen)
    flows = []
    for i in range(HUB["life_years"]):
        y = start + i
        t = min(feed.get(y, feed[2040]), HUB["capacity_t"] * HUB["utilisation_max"])
        f = t * hub_margin_per_t(case, gate) - fixed_eur
        if i == 0:
            f -= HUB["capex_eur"][case]
        flows.append(f)
    return flows


def main():
    c = CENTRE
    out = {"fx": {"usd": USD, "eur": EUR}, "discount_rate": DISCOUNT}
    out["centre"] = {"fixed_per_year_mnt": centre_fixed(c), "margin_per_pack_mnt": centre_margin(c),
                     "breakeven_packs": breakeven(c)}
    sens = {}
    for refurb in (0.20, 0.35, 0.50):
        for fee in (0, 50e3, 100e3):
            cc = dict(c, share_refurb=refurb, share_recycle=0.9 - refurb, epr_fee_per_pack=fee)
            sens[f"refurb {refurb:.0%}, EPR {fee / 1e3:.0f}k"] = breakeven(cc)
    out["centre"]["breakeven_sensitivity"] = sens
    price_sens = {}
    for price in (900e3, 1100e3, 1300e3, 1500e3):
        price_sens[f"{price / 1e3:.0f}k"] = breakeven(dict(c, refurb_price=price))
    out["centre"]["breakeven_by_refurb_price"] = price_sens
    ramp = [1000, 2000, 3000, 4000, 4000, 5000, 5000, 6000, 6000, 6000]
    cf = centre_cashflow(c, ramp)
    out["centre"]["cashflow"] = cf
    out["centre"]["npv_10y_mnt"] = npv([r["net"] for r in cf])
    out["centre"]["irr_10y"] = irr([r["net"] for r in cf])

    out["hub"] = {"feed_t": {s: {y: round(v) for y, v in hub_feed(s).items()} for s in wp.SCEN},
                  "margin_eur_per_t": {k: hub_margin_per_t(k) for k in ("low", "base", "high")}}
    res = {}
    for start in (2030, 2035, 2038):
        for gate in (0, 300):
            fl = hub_cashflow(start, gate=gate)
            res[f"start {start}, gate fee €{gate}/t"] = {"npv_eur": npv(fl), "irr": irr(fl)}
    out["hub"]["npv"] = res
    # gate fee (EUR/t) at which hub NPV = 0
    need = {}
    for scen in ("base", "high"):
        for start in (2030, 2035):
            g = next((g for g in range(0, 3001, 10) if npv(hub_cashflow(start, scen=scen, gate=g)) >= 0), None)
            need[f"{scen} feed, start {start}"] = g
    out["hub"]["breakeven_gate_fee_eur_per_t"] = need
    # pessimistic and optimistic centre cases
    cases = {"pessimistic": dict(c, share_refurb=0.20, share_recycle=0.70, refurb_price=1100e3),
             "base": c,
             "optimistic": dict(c, share_refurb=0.45, share_recycle=0.45, epr_fee_per_pack=50e3)}
    out["centre"]["cases"] = {}
    for k, cc in cases.items():
        fl = [r["net"] for r in centre_cashflow(cc, ramp)]
        out["centre"]["cases"][k] = {"breakeven_packs": breakeven(cc), "npv_10y_mnt": npv(fl), "irr_10y": irr(fl)}
    (ROOT / "data/financial-model-results.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Centre fixed/yr {centre_fixed(c) / M:,.0f} M MNT, margin/pack {centre_margin(c) / 1e3:,.0f}k, "
          f"break-even {breakeven(c)} packs")
    for k, v in sens.items():
        print("  ", k, v)
    print("  by price", price_sens)
    for r in cf:
        print(f"  {r['year']} {r['packs']:>5} contrib {r['contribution'] / M:8.0f} fixed {r['fixed'] / M:6.0f} "
              f"capex {r['capex'] / M:4.0f} net {r['net'] / M:8.0f}")
    print(f"  NPV {out['centre']['npv_10y_mnt'] / M:,.0f} M MNT, IRR {out['centre']['irr_10y']}")
    print("Hub margin €/t", out["hub"]["margin_eur_per_t"])
    for s in wp.SCEN:
        f = out["hub"]["feed_t"][s]
        print("  feed", s, {y: f[y] for y in (2028, 2030, 2033, 2035, 2038, 2040)})
    for k, v in res.items():
        print("  ", k, f"NPV €{v['npv_eur'] / 1e6:,.2f}M IRR {v['irr']}")
    print("Hub gate fee for NPV=0", out["hub"]["breakeven_gate_fee_eur_per_t"])
    for k, v in out["centre"]["cases"].items():
        print("Centre", k, v["breakeven_packs"], f"NPV {v['npv_10y_mnt'] / M:,.0f}M IRR {v['irr_10y']}")


if __name__ == "__main__":
    main()
