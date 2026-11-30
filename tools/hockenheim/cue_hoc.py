"""Hockenheim: the user's braking onsets (red, braking at the start of red) against the red predicted from the AI records
(lesson 63's rule: slowest point - braking at 3.8 g from the records' approach speed - 26 m), and EA's band."""
import sys, json, numpy as np
from pathlib import Path
from scipy.spatial import cKDTree
from scipy.ndimage import median_filter
from egoformats.erp import Erp
from egoformats import bxml
from kuwaitpkg import aigen as A, aerozones as AZ
from kmttelemetry import recording as R
import vporigin
erp, rec = sys.argv[1], sys.argv[2]; team = sys.argv[3] if len(sys.argv)>3 else "f1_2026_vehicle_package/redbull/"
res = Erp.read(erp).resources
sp = A.load_spline(bxml.parse(next(r for r in res if r.type=="AISplineData").fragments[0].data())); L = sp.main.L
O = vporigin.origin(res)
m = next(r for r in res if r.type=="VPTimes" and team in r.name)
rr = A.vpt_parse(m.fragments[0].data())[0]["recs"]
top = max(round(x["head"][2],3) for x in rr)
sel = [x for x in rr if abs(x["head"][6]-1)<1e-3 and x["head"][3]==0 and round(x["head"][2],3)==top]
V = np.median([A._speeds(np.asarray(x["t"])[None], L)[0] for x in sel], 0)*3.6
N = len(V); rs = ((np.arange(N)+0.5)*L/N + O) % L
P = np.array([AZ.route_point(sp, s) for s in rs])
s = [x for x in R.load(Path(rec)) if x.kind=="race"][0]; c = s.cars[s.player]
ok = c["lap"]>=2
X = np.c_[c["x"][ok], c["z"][ok]]; D = c["lap_dist"][ok]
# frame check: try xz or x,-z
best=None
for name, Q in (("xz", P[:,[0,2]]), ("x-z", np.c_[P[:,0],-P[:,2]]), ("zx", P[:,[2,0]])):
    d,_ = cKDTree(X).query(Q); 
    if best is None or np.median(d)<best[1]: best=(name,np.median(d),Q)
print("frame", best[0], "median dist %.2f m"%best[1], "route L %.0f, O %.1f, team %s, records %d (top %.3f)"%(L,O,team,len(sel),top))
d,i = cKDTree(X).query(best[2]); ld = D[i]
# corners: local minima of V
w = int(80/(L/N)); Vs = median_filter(V,5,mode="wrap")
mins=[k for k in range(N) if Vs[k]==Vs[[(k+j)%N for j in range(-w,w+1)]].min() and Vs[k]<0.85*Vs.max()]
mins=[k for n_,k in enumerate(mins) if n_==0 or k-mins[n_-1]>w]
# user braking onsets per lap
L2 = 4573.0
ons={}
for lp in range(2,6):
    mm=(c["lap"]==lp); dd=c["lap_dist"][mm]; bb=c["brake"][mm]; tt=c["throttle"][mm]; o=np.argsort(dd); dd,bb,tt=dd[o],bb[o],tt[o]
    on = np.where((bb[1:]>0.2)&(bb[:-1]<=0.2))[0]+1
    ons[lp]=dd[on]
g=3.8*9.81
out=[]
for k in mins:
    vmin=Vs[k]; prev=mins[mins.index(k)-1]; span=(k-prev)%N or N
    vin=max(Vs[(k-j)%N] for j in range(span))
    if vin-vmin<25: continue
    bd=((vin/3.6)**2-(vmin/3.6)**2)/(2*g)
    slow=ld[k]; red=(slow-bd-26)%L2
    us=[ons[lp][np.argmin(np.abs(((ons[lp]-red+L2/2)%L2)-L2/2))] for lp in ons if len(ons[lp])]
    us=[u for u in us if abs(((u-red+L2/2)%L2)-L2/2)<150]
    lead=[((red-u+L2/2)%L2)-L2/2 for u in us]  # + = red before the user's braking
    out.append(dict(slow_m=round(float(slow)),vmin=round(float(vmin)),vin=round(float(vin)),red_rule=round(float(red)),
       user_onsets=[round(float(u)) for u in us], red_minus_user=round(float(np.median(lead)),1) if lead else None))
for o in out: print(o)
json.dump(out,open("/home/user/work/cue_hoc.json","w"),indent=1)
