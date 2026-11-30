#!/bin/bash
# Hockenheim 1.1.0 from Pajko's 1.0.2 (builds/1.1.0/NOTES.md). Needs: a working copy of KMT ($K, with the user's
# Dubai_game_files.zip unpacked into $K/game_files and decoded per Dubai docs/BUILD.md 1.3), Dubai-Autodrome ($D),
# MotorLand-Aragon (for fom_gate), Pajko's zip unpacked (manifest, assets, ui, hockenheim.erp) in $SRC, and
# $W/stockdb.json (KMT sepang/dbdump.py on gamedatabases.2025.bin). ~12 min on 4 cores.
set -euo pipefail
. "${ENV:-/home/user/work/env.sh}"            # K, D, H, W, TRACK_JSON=tracks/hockenheim, PYTHONPATH
SRC=${SRC:-/home/user/dl/meta}; ERP0=${ERP0:-/home/user/work/hoc/orig/hockenheim.erp}; B=${B:-/home/user/work/b}
GD=$K/game_files; DB=$GD/batch1/game_package/gamedatabases/gamedatabases.2025.bin
pkg() { mkdir -p "$1/package"; cp "$SRC/manifest.json" "$1/package/"; cp -r "$SRC/ui" "$1/package/"; }
step() { echo "== $(date +%H:%M:%S) $1"; }
mkdir -p "$B" && cd "$B"
step "EA's car model";   pkg ea; python3 $H/tools/hockenheim/ea_model.py $ERP0 ea/package/hockenheim.erp $GD ea/ea_model.json
step "r0";               python3 $D/aicalib_dubai.py --base ea/package --out r0 --tag r0 > r0.log
step "measure r0";       python3 $K/tools/audit/community/sochi/brkcurve.py r0/package/hockenheim.erp brkcurve_r0.json > brkcurve.log
                         python3 $K/tools/audit/community/sepang/similar.py r0/package/hockenheim.erp similar.json > similar.log
step "team balance";     pkg tb; python3 $H/tools/hockenheim/team_balance.py ea/package/hockenheim.erp tb/package/hockenheim.erp $GD/ai_library/KMT_team_laps.csv.gz tb/teambalance.json
step "r1";               python3 $D/aicalib_dubai.py --base tb/package --out r1 --tag r1 --brk-file brkcurve_r0.json > r1.log
                         pkg sh; (cd $K/tools/audit/community/kmt && python3 vpshift.py $B/r1/package/hockenheim.erp $B/sh/package/hockenheim.erp)
                         python3 $K/tools/audit/community/sochi/brkcurve.py sh/package/hockenheim.erp brkcurve_r1.json > brkcurve_r1.log
                         python3 -c "import json;a=json.load(open('brkcurve_r0.json'));b=json.load(open('brkcurve_r1.json'));json.dump({k:[e,o*b.get(k,[e,e])[1]/e] for k,(e,o) in a.items()},open('brkcurve_r01.json','w'),indent=1)"
step "r2";               python3 $D/aicalib_dubai.py --base tb/package --out r2 --tag r2 --brk-file brkcurve_r01.json > r2.log
                         pkg sh2; (cd $K/tools/audit/community/kmt && python3 vpshift.py $B/r2/package/hockenheim.erp $B/sh2/package/hockenheim.erp)
step "package ratios";   pkg pr; python3 $D/pkg_ratio_fix.py sh2/package $K/tools/audit/community/sepang/pkgratio.json pr/package pr/pkg_ratio.json \
                             f1_2025_vehicle_package f2_2024_vehicle_package f2_2025_vehicle_package f2_2026_vehicle_package
step "slider";           rm -rf sl; mkdir sl; python3 $D/slider.py pr/package $W/stockdb.json sl/package zandvoort
                         python3 -c "
import json; m=json.load(open('sl/package/manifest.json'))
s={o['path']:o['value'] for o in m['activation']['track_overrides'] if o['path'].startswith('ai_track_difficulties.') or o['path']=='lb_min_time'}
for pk in ('f1_2023_pro_vehicle_package','f1_2024_beta_vehicle_package','f1_classic_vehicle_package','f1_safetycar_package'): s[f'ai_track_difficulties.{pk}.time']='120.0'
json.dump(s,open('slider_ops.json','w'),indent=1)"
step "fom_car";          rm -rf fom; cp -r sl fom; rm fom/package/hockenheim.erp
                         python3 $H/tools/hockenheim/fom_from_mclaren.py sl/package/hockenheim.erp fom/package/hockenheim.erp $GD fom/fom.json
step "ERS";              python3 $H/tools/hockenheim/ers_hoc.py fom/package/hockenheim.erp ers.json > /dev/null
step "database";         rm -rf db; python3 $H/tools/hockenheim/db_hoc.py $SRC fom/package/hockenheim.erp db db/db_report.json \
                             --ers ers.json --t2-apex-m 846 --slider slider_ops.json --stockdb $W/stockdb.json > db.log
step "gates";            mkdir -p gates; F=$B/fom/package/hockenheim.erp
                         python3 $D/pace_gate.py $F $H/data/ai_pace_reference.json | tee gates/pace_gate.txt
                         (cd $KA && python3 origin_test.py "final=$F") | tee gates/origin.txt
                         (cd $KA && python3 ea_audit.py $F $W/stockdb.json ../sepang/pkgratio.json 2>/dev/null) > gates/ea_audit.txt
                         python3 /home/user/MotorLand-Aragon/tools/aragon/fom_gate.py $F > gates/fom_gate.txt || true   # 2026 onset: the gate's median mix (NOTES)
                         python3 $D/pkg_audit.py fom/package --json gates/pkg_audit.json | tail -1
                         (cd $K/tools/egoformats && python3 -m egoformats erp-verify $F) | tee gates/erp_verify.txt
step "done: assemble the addon and zip as builds/1.1.0/NOTES.md"
