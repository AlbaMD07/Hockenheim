"""Hockenheim's database values re-derived by rule instead of inherited from Pajko's 1.0.2 (constitution Phase 8; Dubai
lessons 67, 75, 132). Every value is written as a string to both the manifest's overrides and the Swofty `db.set` ops,
for every data set in its manifest group (1.0.2's ops left f1_2025 without fuel or laps).

  laps      EA's rule, read off the 25 stock tracks (gamedatabases.2025.bin): F1 the fewest laps over 305 km (67 at
            4.574 km; 1.0.2 had 64 = 292.7 km); F1 sprint over 100 km (22; 1.0.2 21); F2 sprint over ~120 km and feature
            over ~170 km (27 and 38; 1.0.2 40, 40, 40). Each data set keeps EA's own form ("67, 67, 67";
            "22, 67, 67"; "27,38,0"; the old `f2` set "38, 27, 27"), as Zandvoort's (the copy slot).
  fuel      kuwaitpkg.fuel: Bahrain's values x the full-throttle-time ratio round Hockenheim's AI line on EA's car
            (0.829), race fuel scaled to these laps.
  ERS       race harvest cap 1.42 MJ/km (the user's margin) x 4.574 km = 6.495 MJ (1.0.2: 8.0 MJ = 1.75 MJ/km);
            qualifying, deploy, derate and harvest torque by the net-zero rule (--ers: ers_hoc.py on the re-timed records).
  override  detection 3 m before the apex of the last corner onto the main straight, activation 107 m after it: EA's own
            points are all at the end of the lap (Bahrain 0.905, Losail 0.917, Silverstone 0.942 although its longest
            straight is mid-lap), so the written rule's "longest straight" held only where the two coincide (lesson 10).
            1.1.0-1.1.1 used T2 onto the Parabolika; 1.1.2 the Suedkurve (--apex-m 4142).
  slider    ai_track_difficulties.* from the package's own records, EA's way (Dubai slider.py), --slider <json>.

    python db_hoc.py <addon dir: manifest.json, assets/track.json> <package erp> <out dir> <report json>
        --ers <ers.json> --t2-apex-m <lap m> [--slider <slider ops json>]"""
import argparse, json, math
from pathlib import Path

LAP_M = 4574.0                  # official length; the game's lap distance is 4573 m
RACE_MJ_PER_KM = 1.42
DIST = {"f1": 305.0, "sprint": 100.0, "f2_sprint": 120.0, "f2_feature": 170.0}
SEL = "track_data.game_setup.TrackDataSet[_metadata_=%s].TrackData[_metadata_=hockenheim]"
TRACK_SEL = "tracks.Track[_metadata_=hockenheim]"


def n_over(km):
    return math.ceil(km * 1000.0 / LAP_M - 1e-9)


def laps_for(ds):
    f1, sp = n_over(DIST["f1"]), n_over(DIST["sprint"])
    f2s, f2f = n_over(DIST["f2_sprint"]), n_over(DIST["f2_feature"])
    if ds == "f2":
        return f"{f2f}, {f2s}, {f2s}"
    if ds.startswith("f2_"):
        return f"{f2s},{f2f},0"
    if ds.startswith("sprint_"):
        return f"{sp}, {f1}, {f1}"
    return f"{f1}, {f1}, {f1}"


def fuel_settings(man, k):
    """kuwaitpkg.fuel.fuel_settings (KMT, unchanged in method), wrapped rather than edited (Article 12): a Bahrain data set
    that inherits number_of_laps from its parent set (f1_2025 from f1; the game's sub-tables inherit) reads the
    parent's, where KMT's reads None and stops."""
    import math
    from egoformats.gamedb import GameDb
    from kuwaitpkg import fuel as FU
    db = GameDb.read(FU.GAMEDB)
    ours = {}
    for o in man["activation"]["overrides"]:
        if o["path"].endswith("number_of_laps"):
            for d in o.get("datasets") or []:
                ours[d] = int(o["value"].split(",")[0])
    base = "track_data.game_setup"
    rows = {}
    for i in range(int(db.get(f"{base}._TrackDataSet_instancecount_") or 0)):
        ds = db.get(f"{base}.TrackDataSet_{i}._metadata_")
        for j in range(int(db.get(f"{base}.TrackDataSet_{i}._TrackData_instancecount_") or 0)):
            row = f"{base}.TrackDataSet_{i}.TrackData_{j}"
            if db.get(f"{row}.track") == "bahrain":
                rows[ds] = row
    def get(ds, f):
        v = db.get(f"{rows[ds]}.{f}")
        if v is None and ds not in ("f1", "f2"):
            par = "f2" if ds.startswith("f2") else "f1"
            v = db.get(f"{rows[par]}.{f}") if par in rows else None
        return v
    out = []
    for ds, row in rows.items():
        if ds not in ours:
            continue
        laps_b = int(str(get(ds, "TrackGeneralData_0.number_of_laps")).split(",")[0])
        for f in FU.FUEL_FIELDS:
            v = db.get(f"{row}.TrackFuelSettings_0.{f}")
            if v is None or float(v) == 0:
                continue
            share = 1.0
            if ".percent_" in f:
                p = int(f.rsplit("_", 1)[1]) / 100
                share = math.ceil(ours[ds] * p) / math.ceil(laps_b * p)
            out.append({"datasets": [ds], "path": f"TrackFuelSettings_0.{f}", "value": f"{float(v) * k * share:.1f}"})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("addon"); ap.add_argument("erp"); ap.add_argument("out"); ap.add_argument("report")
    ap.add_argument("--ers", required=True, help="ers_hoc.py output: the net-zero rule's factors and caps")
    ap.add_argument("--apex-m", "--t2-apex-m", dest="apex_m", type=float, required=True,
                    help="lap metres of the apex the overtake point is set from (1.1.2: the Suedkurve, 4142)")
    ap.add_argument("--lap-dist-m", type=float, default=4573.0)
    ap.add_argument("--slider")
    ap.add_argument("--stockdb", required=True, help="KMT sepang/dbdump.py on the user's database: the copy slot's rows")
    a = ap.parse_args(argv)
    from egoformats.erp import Erp
    from kuwaitpkg import fuel as FU
    addon, out = Path(a.addon), Path(a.out)
    m = json.loads((addon / "manifest.json").read_text())
    t = json.loads((addon / "assets/track.json").read_text())
    act = m["activation"]; rep = {}

    # laps, per manifest override group
    lap_changes, ovs = [], []
    for o in act["overrides"]:
        if o["path"] != "TrackGeneralData_0.number_of_laps":
            ovs.append(o); continue
        groups = {}
        for d in o["datasets"]:                      # 1.0.2 groups `f2` with f2_2024-26; EA writes them differently
            groups.setdefault(laps_for(d), []).append(d)
        for new, dss in groups.items():
            ovs.append(dict(o, datasets=dss, value=new)); lap_changes.append((dss, o["value"], new))
    act["overrides"] = ovs
    rep["laps"] = lap_changes

    # fuel (reads the laps just set)
    k, fr = FU.ratio(Erp.read(a.erp).resources)
    FU.fuel_settings = fuel_settings
    fx = FU.apply(m, k)
    rep["fuel"] = {"ratio_vs_bahrain": round(k, 4), "models": fr, "changes": fx["changes"], "percent_50": fx["percent_50"]}

    # ERS and the override point
    ers = json.loads(Path(a.ers).read_text())["ers"]
    assert ers["HarvestLimitMGUK"] == int(round(RACE_MJ_PER_KM * LAP_M / 1000 * 1e6, -3))
    det = (a.apex_m - 3.0) / a.lap_dist_m; actv = (a.apex_m - 3.0 + 107.0) / a.lap_dist_m
    keys = list(ers) + ["OverrideDetectionLapProgress", "OverrideActivationLapProgress"]
    rep["ers"] = {"before": {k_: m["ers"].get(k_) for k_ in keys}}
    m["ers"].update(ers, OverrideDetectionLapProgress=round(det, 4), OverrideActivationLapProgress=round(actv, 4))
    rep["ers"]["after"] = {k_: m["ers"][k_] for k_ in rep["ers"]["before"]}

    # track row (Track[_metadata_=hockenheim]): slider + fuel_burn_per_lap
    tov = {o["path"]: o for o in act["track_overrides"]}
    track_vals = {"fuel_burn_per_lap": tov["fuel_burn_per_lap"]["value"]}
    if a.slider:
        track_vals.update(json.loads(Path(a.slider).read_text()))
    for f, v in track_vals.items():
        if f in tov:
            tov[f]["value"] = str(v)
        else:
            act["track_overrides"].append({"path": f, "value": str(v)})
    rep["track_row"] = track_vals

    # EA's rows inherit some fields from the parent set (Zandvoort's f1_2025 has no number_of_laps or fuel_burn_per_lap:
    # f1's apply). An override on a field the copy slot's row lacks is dropped for that data set (opcheck: "missing").
    slot = json.loads(Path(a.stockdb).read_text())[m["activation"]["copy_slot"]]["data"]
    dropped, ovs = [], []
    for o in act["overrides"]:
        if o.get("datasets") and o["path"].startswith("TrackGeneralData_0."):
            keep_ds = [d for d in o["datasets"] if slot.get(d, {}).get(o["path"]) is not None]
            dropped += [(d, o["path"]) for d in o["datasets"] if d not in keep_ds]
            if not keep_ds:
                continue
            o = dict(o, datasets=keep_ds)
        ovs.append(o)
    act["overrides"] = ovs; rep["inherited_not_set"] = dropped

    # every value a string, then the Swofty ops rebuilt from the manifest (both, lesson 75)
    for o in act["overrides"] + act["track_overrides"]:
        o["value"] = str(o["value"])
    keep = [o for o in t["ops"] if not (o.get("op") == "db.set" and (
        o["select"] == TRACK_SEL and o["field"] in track_vals or
        o["select"] != TRACK_SEL and o["field"].split(".")[0] in ("TrackFuelSettings_0", "TrackGeneralData_0")))]
    have = {(o.get("select"), o.get("field")) for o in keep}
    new_ops = []
    for o in act["overrides"]:
        if o["path"].split(".")[0] not in ("TrackFuelSettings_0", "TrackGeneralData_0"):
            continue
        for ds in o["datasets"]:
            key = (SEL % ds, o["path"])
            if key not in have:
                new_ops.append({"field": o["path"], "op": "db.set", "select": SEL % ds, "value": o["value"]}); have.add(key)
    for f, v in track_vals.items():
        new_ops.append({"field": f, "op": "db.set", "select": TRACK_SEL, "value": str(v)})
    t["ops"] = keep + new_ops
    assert all(isinstance(o["value"], str) for o in t["ops"] if "value" in o)
    rep["ops"] = {"kept": len(keep), "written": len(new_ops)}
    out.mkdir(parents=True, exist_ok=True); (out / "assets").mkdir(exist_ok=True)
    (out / "manifest.json").write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n")
    (out / "assets/track.json").write_text(json.dumps(t, indent=2, ensure_ascii=False) + "\n")
    Path(a.report).write_text(json.dumps(rep, indent=1, default=str))
    print(json.dumps({k_: rep[k_] for k_ in ("laps", "ers", "ops")}, indent=1, default=str))
    print("fuel ratio", rep["fuel"]["ratio_vs_bahrain"], "changes", rep["fuel"]["changes"])


if __name__ == "__main__":
    main()
