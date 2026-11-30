"""The generic car's (fom_car) pace records rebuilt from McLaren's, by EA's own relation (Aragón lesson 48: in EA's
Bahrain fom_car brakes where McLaren does and takes corners at ~0.98 of its speed).

KMT's re-time leaves fom_car alone, so Hockenheim's kept Pajko's 1.0.2 records: corner speeds up to 1.70x McLaren's
(Aragón's fom_gate) and a 55 km/h one-sample spike at sample 165 (T2's braking) in 324 + 332 records (the spike gate).
Here every main-loop record of fom_car (2025 and 2026 packages) becomes the McLaren record of the same package with the
same difficulty, weather, ERS mode and grip (the median-lap one of its masses and efficiencies), its times scaled by
EA's own fom_car / McLaren lap ratio for those conditions in Bahrain (the user's game files; 612 of 612 records match by
those keys). The pit-lane block (block 1) is fom_car's own, as the re-time leaves it.

    python fom_from_mclaren.py <in.erp> <out.erp> <game_files dir> <report.json>"""
import glob, json, sys
from pathlib import Path
import numpy as np

PACKAGES = ("f1_2026_vehicle_package", "f1_2025_vehicle_package")


def key(h):
    return (round(h[2], 3), int(h[3]), int(h[4]), round(h[6], 3))


def vpt(path_or_res, team_path):
    from egoformats.erp import Erp
    from kuwaitpkg import aigen as A
    res = Erp.read(path_or_res).resources if isinstance(path_or_res, (str, Path)) else path_or_res
    r = next(r for r in res if r.type == "VPTimes" and f"/{team_path}/" in r.name)
    return r, A.vpt_parse(r.fragments[0].data())


def ea_ratio(gf, pk):
    """Bahrain's fom_car / McLaren lap per (difficulty step index, weather, ERS mode, grip)."""
    f = glob.glob(f"{gf}/batch*/**/bahrain/ai/{pk}/fom_car/fom_car.erp", recursive=True)[0]
    m = glob.glob(f"{gf}/batch*/**/bahrain/ai/{pk}/mclaren/mclaren.erp", recursive=True)[0]
    _, F = vpt(f, f"{pk}/fom_car"); _, M = vpt(m, f"{pk}/mclaren")
    steps = sorted({round(x["head"][2], 3) for x in M[0]["recs"]})
    mk = {}
    for x in M[0]["recs"]:
        mk.setdefault(key(x["head"]), []).append(x["t"][-1])
    out = {}
    for x in F[0]["recs"]:
        k = key(x["head"])
        if k in mk:
            out[(steps.index(k[0]),) + k[1:]] = x["t"][-1] / float(np.median(mk[k]))
    return out


def main(src, dst, gf, rep_f):
    from egoformats.erp import Erp
    from kuwaitpkg import aigen as A
    e = Erp.read(src); res = list(e.resources); rep = {}
    for pk in PACKAGES:
        ratio = ea_ratio(gf, pk)
        fr, F = vpt(res, f"{pk}/fom_car"); _, M = vpt(res, f"{pk}/mclaren")
        steps = sorted({round(x["head"][2], 3) for x in M[0]["recs"]})
        by = {}
        for x in M[0]["recs"]:
            by.setdefault(key(x["head"]), []).append(x)
        n, miss, rs = 0, 0, []
        for x in F[0]["recs"]:
            k = key(x["head"])
            if k not in by:
                miss += 1; continue
            cand = sorted(by[k], key=lambda y: y["t"][-1]); mc = cand[len(cand) // 2]
            q = ratio.get((steps.index(k[0]),) + k[1:], float(np.median(list(ratio.values()))))
            x["t"] = np.asarray(mc["t"], np.float64) * q; n += 1; rs.append(q)
        i = res.index(fr)
        res[i] = A.replace_data(fr, [A.vpt_build(F)])
        rep[pk] = {"records": n, "unmatched": miss, "ea_ratio_median": round(float(np.median(rs)), 4),
                   "ea_ratio_range": [round(float(min(rs)), 4), round(float(max(rs)), 4)]}
    e.resources = res; e.write(dst)
    Path(rep_f).write_text(json.dumps(rep, indent=1)); print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
