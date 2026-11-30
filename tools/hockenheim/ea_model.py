"""EA's AI car model in every team folder (KMT rule: "an AI car model that isn't EA's is replaced with EA's, all seven
table types, before the line is solved"; Sepang 1.1.3, KMT `audit/community/sepang/full_build.py` ea_acceleration).

Pajko's 1.0.2 tables are generated: the 2026 McLaren's acceleration tables top out at 311.3 / 308.5 / 323.3 km/h
(hotlap / medium / overtake) where EA's run 294.4 / 289.2 / 339.3 (Bahrain; Spa the same), and its records brake at
a median 2.17x the car model (EA 0.85-0.98). Each of the seven table types (acceleration, braking, cornering,
cruising, throttle, car characteristics, ERS boost) of each team folder becomes Bahrain's own file for the same
package and team, read from the user's game files (batch1: McLaren 2026 and the safety car; batch5: every other
team). Records (VPTimes), brake lines, ERS and fuel use, tyre wear are not touched here.

    python ea_model.py <in.erp> <out.erp> <game_files dir> [report.json]"""
import collections, json, sys
from pathlib import Path

EA_TYPES = ("AIAcceleration", "AIBraking", "AICornering", "AICruising", "AIThrottle", "AIVPChar", "ERSBoost")


def ea_sources(gf: Path) -> dict:
    from egoformats.erp import Erp
    src = {}
    for f in sorted(gf.glob("batch*/2025_asset_groups/environment_package/tracks/bahrain/ai/*/*/*.erp")):
        for r in Erp.read(f).resources:
            if r.type in EA_TYPES and "/ai/" in r.name:
                src[(r.type, r.name.split("/ai/")[1])] = r
    return src


def main(src_erp, out_erp, gf, rep_f=None):
    from egoformats.erp import Erp
    from kuwaitpkg.aigen import replace_data
    e = Erp.read(src_erp)
    src = ea_sources(Path(gf))
    res = list(e.resources)
    done, missing = collections.Counter(), []
    for i, r in enumerate(res):
        if r.type in EA_TYPES and "/ai/" in r.name:
            k = (r.type, r.name.split("/ai/")[1])
            if k in src:
                res[i] = replace_data(r, [f.data() for f in src[k].fragments]); done[r.type] += 1
            else:
                missing.append(k[1])
    e.resources = res
    e.write(out_erp)
    rep = {"replaced": dict(done), "kept_no_ea_source": sorted(set(missing))}
    print(json.dumps(rep, indent=1))
    if rep_f:
        Path(rep_f).write_text(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
