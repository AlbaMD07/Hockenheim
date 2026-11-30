import sys, numpy as np
from egoformats.erp import Erp
from egoformats import bxml
from kuwaitpkg import aigen as A, aicalib as AC, reline as RL
e=Erp.read(sys.argv[1]); res=list(e.resources)
sp=A.load_spline(bxml.parse(next(r for r in res if r.type=="AISplineData").fragments[0].data())); L=sp.main.L
print('route L', L)
for pk in ("f1_2026_vehicle_package","f1_2025_vehicle_package"):
  mcl=Erp(); mcl.resources=[r for r in res if f"/{pk}/mclaren/" in r.name]
  t=AC.top_speeds(mcl,L); print(pk,'tops %.1f/%.1f/%.1f gain %+.1f (EA +9.5..+27, median 19.1)'%(t[0]*3.6,t[1]*3.6,t[2]*3.6,(t[2]-t[1])*3.6))
for team in ("f1_2026_vehicle_package/mclaren/","f1_2025_vehicle_package/mclaren/"):
  RL.REF_TEAM, _ref = team, RL.REF_TEAM
  sets = RL._sets(res, "AIAcceleration"); RL.REF_TEAM = _ref
  dry = [x for x in sets if x.get("weather_tyre") == "stri Dry" and x.get("grip") == "fp32 1" and x.get("fuel_map") in ("stri standard", None) and x.get("engine_efficiency") in ("fp32 1", None)]
  vm=[]
  for em, xm in (("stri hotlap", "stri off"), ("stri medium", "stri off"), ("stri overtake", "stri active")):
    c=[x for x in dry if x.get("ers_mode") == em and x.get("x_mode") == xm]
    vm.append(RL._f(sorted(c,key=lambda x: float(str(x.get("mass")).split()[-1]))[0]["speedList"]).max()*3.6 if c else float('nan'))
  print(team,'accel tables %.1f/%.1f/%.1f (EA Bahrain 294.4/289.2/339.3)'%tuple(vm))
import hashlib, collections
# identical tables across teams? hash per table type
H=collections.defaultdict(dict)
for r in res:
  if '/ai/' in r.name and r.type.startswith(('AI','VPTimes','AIVPChar')):
    p=r.name.split('/ai/')[1].split('/'); 
    if len(p)==3: H[(p[0],r.type)][p[1]]=hashlib.md5(b''.join(f.data() for f in r.fragments)).hexdigest()[:8]
for (pk,ty),d in sorted(H.items()):
  print(pk,ty,'distinct',len(set(d.values())),'of',len(d))
# team laps 2026
laps={}
for r in res:
  if r.type=="VPTimes" and "/f1_2026_vehicle_package/" in r.name and "fom_car" not in r.name:
    laps[r.name.split("/")[-2]]=np.median([x["t"][-1] for x in A.vpt_parse(r.fragments[0].data())[0]["recs"]])
med=np.median(list(laps.values()))
print("team gaps %:", ", ".join(f"{k} {100*(v/med-1):+.2f}" for k, v in sorted(laps.items(), key=lambda kv: kv[1])))
