"""ERS settings fitted to Hockenheim on ersaudit's energy model calibrated with the user's own Hockenheim laps (1.1.1).

1.1.0 set deploy 0.8 / derate 0.3 / torque 1.0 by the net-zero rule on the uncalibrated model (ers_hoc.py). The user's
races (30 Nov) show the model under-reads Hockenheim's harvest: in the 1.0.2 race (8.0 MJ cap, never reached) the game
harvested 18.28 MJ over laps 2-4 where the model, run on the user's own speed traces with 1.0.2's settings, gives 16.05
(x1.139); on 1.1.0 that factor predicts 6.67 MJ a lap against the 6.495 MJ cap, and the game shows 6.49-6.54 (pinned at
the cap). Deploy reads about right (x0.94-1.08 on laps where the battery never emptied; work/ers_calib.py). So 1.1.0's
lap is short by ~0.2-0.4 MJ in medium mode: the user's battery bottomed at 0.14-0.53 MJ every lap.

EA's pattern over its 25 stock tracks (ersaudit on each track's own settings, AI line and AI speed): the harvest cap
sits at what the lap harvests (cap / uncapped harvest p10-p50-p90 0.93 / 1.00 / 1.05), the lap nets about zero (median
+0.05 MJ), deploy 1.02-1.60 MJ/km (median 1.27). Hockenheim clips (full throttle above the derate speed) 27% of the
lap, above EA's p90 (0.25; Monza 0.34, Jeddah 0.27): a track that deploys and derates more than most.

The fit (the race cap is the user's 1.42 MJ/km, a standing rule): over deploy 0.55-0.95, derate 0.0-0.35, torque
0.8-1.0, on the AI's profile (ersaudit.profile, difficulty 0.6), with the model's harvest x K_HARVEST and deploy x
K_DEPLOY:
  1. cap / calibrated harvest inside EA's band (0.93-1.05),
  2. calibrated net per lap (capped harvest - deploy) closest to EA's median +0.05 MJ,
  3. then deploy per km closest to EA's median 1.27, then the smallest change from 1.1.0.
Qualifying: the net-zero rule's cap on the calibrated model (the chosen settings' calibrated harvest, to 0.1 MJ); hot
lap = race deploy and derate (EA's pattern).

Profile: with --user-rec, the median speed trace of the user's own laps 2-4 (the laps the calibration was measured on,
and where the symptom is: the AI's difficulty-0.6 profile is slower and spends its full throttle differently, so a fit on
it raised deploy, the wrong way for the user's battery); K_DEPLOY is then 1.019, the user's 1.1.0 laps 2-4 (game 20.29 MJ
against the model's 19.92, overtake mode 5-14% of the lap included).

    python ers_fit.py <package erp> <out json> [--user-rec <kmtrec of a 1.1.0 race>]"""
import itertools, json, sys
from pathlib import Path

K_HARVEST = 18.28 / 16.05          # the 1.0.2 race, laps 2-4, cap never reached
K_DEPLOY = 1.0                     # 1.1.0 race laps 2-4: x1.08 / 0.94 / 1.04 (overtake 5-14% of the lap)
LAP_KM = 4.574
RACE_CAP = int(round(1.42 * LAP_KM * 1e6, -3))
EA = {"cap_use": (0.93, 1.00, 1.05), "net_mj": 0.05, "dep_km": 1.27}
NOW = {"MediumDeployFactor": 0.8, "MediumDerateFactor": 0.3, "HarvestTorqueFactor": 1.0}


def user_profile(rec, laps=(2, 3, 4)):
    import numpy as np
    from kmttelemetry import recording as RC
    s = [x for x in RC.load(Path(rec)) if x.kind == "race"][0]; c = s.cars[s.player]
    g = np.arange(0, 4573, 4.573); V = []
    for L in laps:
        m = (c["lap"] == L) & (c["lap_dist"] >= 0); d = c["lap_dist"][m]; o = np.argsort(d)
        V.append(np.interp(g, d[o], c["speed"][m][o]) / 3.6)
    return np.median(V, 0), 4.573


def main(erp, out, *opt):
    from egoformats.erp import Erp
    from egoformats import bxml
    from kuwaitpkg import aigen as A, ersaudit as E
    e = Erp.read(erp)
    sp = A.load_spline(bxml.parse(next(r for r in e.resources if r.type == "AISplineData").fragments[0].data()))
    m = Erp(); m.resources = [r for r in e.resources if "/f1_2026_vehicle_package/mclaren/" in r.name]
    v = E.profile(m, sp.main.L); ds = sp.main.L / len(v); km = sp.main.L / 1000
    global K_DEPLOY
    if opt and opt[0] == "--user-rec":
        v, ds = user_profile(opt[1]); km = 4.573; K_DEPLOY = 20.29 / 19.92
    base = E.settings("zandvoort")

    def cal(st):
        r = E.lap(v, ds, dict(base, **st, HarvestLimitMGUK=50e6))
        h, d = r["harvest_uncapped_mj"] * K_HARVEST, r["deploy_mj"] * K_DEPLOY
        return h, d, r["clip_share"]

    rows = []
    for dep, der, tq in itertools.product([0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95], [0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35],
                                          [0.8, 0.9, 1.0]):
        st = {"MediumDeployFactor": dep, "MediumDerateFactor": der, "HarvestTorqueFactor": tq}
        h, d, clip = cal(st)
        use = h / (RACE_CAP / 1e6); net = min(h, RACE_CAP / 1e6) - d
        inside = EA["cap_use"][0] <= use <= EA["cap_use"][2]
        change = sum(abs(st[k] - NOW[k]) for k in st)
        rows.append(dict(st=st, harvest_cal=round(h, 2), deploy_cal=round(d, 2), net_cal=round(net, 3), cap_use=round(use, 3),
                         dep_km=round(d / km, 3), clip=round(clip, 3),
                         score=(0 if inside else 1, round(abs(net - EA["net_mj"]), 2), round(abs(d / km - EA["dep_km"]), 2), round(change, 2))))
    rows.sort(key=lambda r: r["score"])
    best = rows[0]; st = best["st"]
    quali = round(best["harvest_cal"] * 10) / 10
    now_h, now_d, _ = cal(NOW)
    ers = {"MediumDeployFactor": st["MediumDeployFactor"], "MediumDerateFactor": st["MediumDerateFactor"],
           "HarvestTorqueFactor": st["HarvestTorqueFactor"], "HotLapDeployFactor": st["MediumDeployFactor"],
           "HotLapDerateFactor": st["MediumDerateFactor"], "HarvestLimitQualifyingMGUK": int(quali * 1e6), "HarvestLimitMGUK": RACE_CAP}
    rep = {"ers": ers, "profile": "user laps 2-4" if opt else "AI difficulty 0.6", "calibration": {"K_HARVEST": round(K_HARVEST, 4), "K_DEPLOY": round(K_DEPLOY, 4)},
           "v1_1_0_calibrated": {"harvest": round(now_h, 2), "deploy": round(now_d, 2),
                                 "net_capped": round(min(now_h, RACE_CAP / 1e6) - now_d, 2), "cap_use": round(now_h / (RACE_CAP / 1e6), 3)},
           "chosen": best, "top": rows[:8]}
    Path(out).write_text(json.dumps(rep, indent=1)); print(json.dumps({k: rep[k] for k in ("ers", "v1_1_0_calibrated", "chosen")}, indent=1))
    for r in rows[:8]:
        print(r["st"], r["harvest_cal"], r["deploy_cal"], r["net_cal"], r["cap_use"], r["dep_km"])


if __name__ == "__main__":
    main(*sys.argv[1:])
