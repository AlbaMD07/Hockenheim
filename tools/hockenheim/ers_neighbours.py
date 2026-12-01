"""ERS from EA's own settings on the stock tracks most like Hockenheim in energy (1.1.2; KMT's most recent ERS lesson,
H95-H99: a hand-tuned entry left the player 1-2 MJ a lap short of the AI; take the entry from the nearest stock tracks).

Features per track, on ersaudit's model round each track's own AI line at its AI speed (difficulty 0.6), with one set of
settings for all (Bahrain's, cap lifted) so only the track differs: share of the lap clipping (full throttle over the
derate speed), share above 270 km/h, braking share, uncapped harvest per km, deploy per km. Standardised over the 25
stock tracks; distance Euclidean. Each setting is the 1/distance-weighted mean of the three nearest tracks' EA values
(kuwaitpkg.ersaudit.STOCK, from the 2026 .vtf), rounded to 0.05; a missing value takes EA's Common.

Why not 1.1.1's fit (ers_fit.py): it predicted 6.43 MJ harvest and +0.07 MJ net on the user's laps, and their 1.1.1
race measured 5.75-5.90 MJ and about -0.4: the calibration taken from the 1.0.2 race did not transfer to other
settings (lesson 9).

    python ers_neighbours.py <package dir with hockenheim.erp> <out json> [quali MJ, default 6.4]"""
import json, sys
from pathlib import Path
import numpy as np

LAP_KM = 4.574
RACE_CAP = int(round(1.42 * LAP_KM * 1e6, -3))      # the user's 1.42 MJ/km
KEYS = ("MediumDeployFactor", "MediumDerateFactor", "HarvestTorqueFactor")


def feats(E, v, ds):
    r = E.lap(v, ds, dict(E.settings("bahrain"), HarvestLimitMGUK=50e6)); L = ds * len(v) / 1000
    above = float((ds / v)[v > 75].sum() / (ds / v).sum())
    return np.array([r["clip_share"], above, r["brake_share"], r["harvest_uncapped_mj"] / L, r["deploy_mj_per_km"]])


def main(pkg, out, quali="6.4"):
    sys.argv = ["x"]
    import aicalib_dubai  # noqa: F401  (Dubai's load_ours reads <code>.erp; KMT's reads kuwaitc.erp)
    from kuwaitpkg import ersaudit as E, corneratlas as CA
    F = {}
    for t in E.STOCK:
        sp, m = CA.load_track(E.LIBRARY / t, t); v = E.profile(m, sp.main.L); F[t] = feats(E, v, sp.main.L / len(v))
    sp, m = CA.load_ours(Path(pkg)); v = E.profile(m, sp.main.L); h = feats(E, v, sp.main.L / len(v))
    X = np.array(list(F.values())); sd = X.std(0)
    d = {t: float(np.linalg.norm((f - h) / sd)) for t, f in F.items()}
    near = sorted(d, key=d.get)[:3]; w = np.array([1 / d[t] for t in near]); w /= w.sum()
    st = {t: E.settings(t) for t in near}
    ers = {k: round(float(sum(wi * st[t][k] for wi, t in zip(w, near))) / 0.05) * 0.05 for k in KEYS}
    ers = {k: round(v_, 2) for k, v_ in ers.items()}
    ers.update(HotLapDeployFactor=ers["MediumDeployFactor"], HotLapDerateFactor=ers["MediumDerateFactor"],
               HarvestLimitMGUK=RACE_CAP, HarvestLimitQualifyingMGUK=int(float(quali) * 1e6))
    rep = {"ers": ers, "nearest": {t: {"distance": round(d[t], 2), "weight": round(float(wi), 3),
                                       "ea": {k: st[t][k] for k in KEYS + ("HarvestLimitMGUK",)}} for t, wi in zip(near, w)},
           "hockenheim_features": dict(zip(("clip", "above_270", "brake", "harvest_per_km", "deploy_per_km"), np.round(h, 3).tolist()))}
    Path(out).write_text(json.dumps(rep, indent=1)); print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
