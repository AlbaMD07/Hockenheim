import sys, numpy as np
from pathlib import Path
from kmttelemetry import recording as R
s=[x for x in R.load(Path(sys.argv[1])) if x.kind=='race'][0]
print({k:v for k,v in s.info.items() if not isinstance(v,(list,dict))})
L=4573; grid=np.arange(0,L,5.0)
def laps(c):
    out=[]
    for lp in range(2,6):
        m=(c['lap']==lp)&(c['lap_dist']>=0)
        if m.sum()<500: continue
        d=c['lap_dist'][m]; v=c['speed'][m]; o=np.argsort(d)
        out.append(np.interp(grid,d[o],v[o]))
    return out
U=laps(s.cars[s.player]); 
# user's fastest lap = lap with min mean time ~ use max mean speed
u=max(U,key=lambda a:np.mean(1/np.maximum(a,1)) * -1)
A=np.array([l for i,c in s.cars.items() if i!=s.player for l in laps(c)])
a=np.median(A,axis=0)
# corners: local minima of user speed
from scipy.signal import argrelextrema
mins=[i for i in argrelextrema(u,np.less_equal,order=30)[0] if u[i]<260]
print(' dist  user  AImed  AIp10 AIp90  diff')
for i in mins:
    j=slice(max(0,i-10),i+10)
    print(f'{grid[i]:5.0f} {u[i]:5.0f} {a[j].min():5.0f} {np.percentile(A[:,j].min(1),10):5.0f} {np.percentile(A[:,j].min(1),90):5.0f} {a[j].min()-u[i]:+5.0f}')
print('top speed user %.0f AI %.0f'%(u.max(),a.max()))
