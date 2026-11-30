"""Race AI per constitution phase 6: retirements, drops <60 km/h and stops away from the pits, AI / user."""
import sys, numpy as np
from pathlib import Path
from collections import defaultdict
from kmttelemetry import recording as R
ss=R.load(Path(sys.argv[1])); s=[x for x in ss if x.kind=='race'][0]
L=s.info['track_length']; print('cars',len(s.cars),'laps',s.info['total_laps'],'len',L,'rewinds',s.rewinds)
drops=defaultdict(list); best={}; res={}
for i,c in s.cars.items():
    sp=c['speed']; ld=c['lap_dist']; lap=c['lap']; ps=c['pit_status']; t=c['t']
    res[i]=(int(c['result_status'][-1]), int(lap[-1]))
    lt=[x for x in c['last_ms'] if x>0]; best[i]=min(set(lt)) if lt else None
    # drops under 60 km/h after lap 1, not in pits
    m=(sp<60)&(ps==0)&(lap>1)&(c['driver_status']!=0) if 'driver_status' in c else (sp<60)&(ps==0)&(lap>1)
    idx=np.where(m)[0]
    if len(idx):
        # group by place
        for k in np.split(idx, np.where(np.diff(idx)>5)[0]+1):
            drops[i].append((int(lap[k[0]]), int(ld[k[0]]), float(sp[k].min()), round(t[k[-1]]-t[k[0]],1)))
pl=s.player
print('player',s.name(pl),'best',best[pl])
rs=sorted((v,i) for i,v in best.items() if v and i!=pl)
print('AI best laps: fastest %.3f median %.3f slowest %.3f'%(rs[0][0]/1e3, np.median([v for v,_ in rs])/1e3, rs[-1][0]/1e3))
print('AI median best / user best = %.4f ; AI fastest / user = %.4f'%(np.median([v for v,_ in rs])/best[pl], rs[0][0]/best[pl]))
for i in sorted(s.cars):
    print(f'{i:2d} {s.name(i):14s} ai={s.is_ai(i)} result={res[i]} best={best[i]} drops={drops[i][:6]}')
