"""ERS by the net-zero rule on Hockenheim's re-timed records (KMT portimao/por_ers.py, unchanged in method; ersaudit's
energy model, McLaren 2026 profile): deploy / derate / harvest-torque factors chosen so a lap nets ~0 MJ while
deploying ~1.27 MJ/km (the stock median), the cap at what that lap harvests; EA's pattern for the hot-lap keys (= the
race deploy and derate). The qualifying cap is the rule's cap; the race cap is the user's 1.42 MJ/km (standing rule).
Base settings: the copy slot's (Zandvoort).

    python ers_hoc.py <package erp> <out json>"""
import itertools, json, sys
from pathlib import Path

LAP_KM = 4.574
RACE_MJ_PER_KM = 1.42


def main(erp, out):
    from egoformats.erp import Erp
    from egoformats import bxml
    from kuwaitpkg import aigen as A, ersaudit as E
    e = Erp.read(erp)
    sp = A.load_spline(bxml.parse(next(r for r in e.resources if r.type == "AISplineData").fragments[0].data()))
    m = Erp(); m.resources = [r for r in e.resources if "/f1_2026_vehicle_package/mclaren/" in r.name]
    v = E.profile(m, sp.main.L); ds = sp.main.L / len(v)
    base = E.settings("zandvoort")
    K = ("net_mj", "cap_use", "deploy_mj_per_km", "harvest_uncapped_mj")
    pajko = dict(base, MediumDeployFactor=0.7, MediumDerateFactor=0.1, HarvestLimitMGUK=8.0e6)
    rp = {k: round(float(x), 3) for k, x in E.lap(v, ds, pajko).items() if k in K}
    rows = []
    for dep, der, tq in itertools.product([0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95], [0.1, 0.2, 0.25, 0.3], [0.8, 0.9, 1.0]):
        st = dict(base, MediumDeployFactor=dep, MediumDerateFactor=der, HarvestTorqueFactor=tq, HarvestLimitMGUK=50e6)
        r = E.lap(v, ds, st); cap = round(r["harvest_uncapped_mj"] * 10) / 10 * 1e6
        st["HarvestLimitMGUK"] = cap; r = E.lap(v, ds, st)
        rows.append((round(abs(r["net_mj"] - 0.05) + abs(r["deploy_mj_per_km"] - 1.27) * 0.5, 3), dep, der, tq, cap / 1e6,
                     round(r["net_mj"], 2), round(r["cap_use"], 2), round(r["deploy_mj_per_km"], 2)))
    rows.sort()
    _, dep, der, tq, cap, net, use, dpk = rows[0]
    race = int(round(RACE_MJ_PER_KM * LAP_KM * 1e6, -3))
    st = dict(base, MediumDeployFactor=dep, MediumDerateFactor=der, HarvestTorqueFactor=tq, HarvestLimitMGUK=race)
    rr = {k: round(float(x), 3) for k, x in E.lap(v, ds, st).items() if k in K}
    ers = {"MediumDeployFactor": dep, "MediumDerateFactor": der, "HarvestTorqueFactor": tq, "HotLapDeployFactor": dep,
           "HotLapDerateFactor": der, "HarvestLimitQualifyingMGUK": int(cap * 1e6), "HarvestLimitMGUK": race}
    rep = {"ers": ers, "pajko_model": rp, "net_zero_model": {"net_mj": net, "cap_use": use, "deploy_mj_per_km": dpk},
           "race_cap_model": rr, "grid_top": rows[:6]}
    Path(out).write_text(json.dumps(rep, indent=1)); print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
