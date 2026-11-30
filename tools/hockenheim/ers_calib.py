"""ersaudit's energy model on the user's own laps against the game's ERS counters (status packets), per lap."""
import sys, json, collections, numpy as np
from pathlib import Path
from kmttelemetry import recording as RC, f1udp as U
from kuwaitpkg import ersaudit as E
sys.path.insert(0, "/home/user/work/kmt/tools/audit/community/audit")
def counters(path):
    import importlib.util
    ST = np.dtype([("tc","u1"),("abs","u1"),("fuel_mix","u1"),("bias","u1"),("pitlim","u1"),("fuel","<f4"),("fuel_cap","<f4"),
               ("fuel_laps","<f4"),("max_rpm","<u2"),("idle_rpm","<u2"),("gears","u1"),("drs","u1"),("drs_d","<u2"),
               ("comp","u1"),("vcomp","u1"),("age","u1"),("flags","i1"),("p_ice","<f4"),("p_k","<f4"),("store","<f4"),
               ("mode","u1"),("harv_k","<f4"),("harv_h","<f4"),("deployed","<f4"),("paused","u1")])
    head, pk = RC.packets(Path(path)); lap = np.zeros(22, int); last = {}; per = {}; modes = collections.defaultdict(collections.Counter)
    for t, b in pk:
        if len(b) < 29: continue
        h = U.header(b)
        if h.id == 2:
            try: lap = U.cars(b, 2)["lap"].astype(int)
            except Exception: pass
        elif h.id == 7 and len(b) == 29 + 22 * 55:
            a = np.frombuffer(b, ST, 22, 29); c = 21
            L = int(lap[c]); prev = last.get(c)
            if prev and prev[0] != L and prev[0] > 0: per[prev[0]] = dict(harv=prev[1] / 1e6, dep=prev[2] / 1e6, modes=dict(modes[prev[0]]))
            last[c] = (L, float(a["harv_k"][c] + a["harv_h"][c]), float(a["deployed"][c])); modes[L][int(a["mode"][c])] += 1
    return per
rec, settings = sys.argv[1], json.loads(sys.argv[2])
s = [x for x in RC.load(Path(rec)) if x.kind == "race"][0]; c = s.cars[s.player]
cnt = counters(rec)
ds = 4.573; g = np.arange(0, 4573, ds); st = dict(E.settings("zandvoort"), **settings)
for L in range(2, 5):
    m = (c["lap"] == L) & (c["lap_dist"] >= 0); d = c["lap_dist"][m]; o = np.argsort(d)
    v = np.interp(g, d[o], c["speed"][m][o]) / 3.6
    r = E.lap(v, ds, st)
    k = cnt.get(L, {})
    print(f"lap {L}: model harvest {r['harvest_uncapped_mj']:.2f} (capped {r['harvest_mj']:.2f}) deploy {r['deploy_mj']:.2f} | game harvest {k.get('harv',0):.2f} deploy {k.get('dep',0):.2f} modes {k.get('modes')}")
