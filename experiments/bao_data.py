"""Public DESI DR2 geometric compression. Prompted questions and scope in plan_bao*.md.
No information about early-universe calibration is inferred here.
"""
import numpy as np
import scipy.linalg as sl
import csv
from pathlib import Path
from functools import lru_cache
folder=Path(__file__).resolve().parent
@lru_cache(None)
def raw():
    rows=[r.strip().split() for r in (folder/'bao_mean.txt').read_text().splitlines() if r.strip() and not r.startswith('#')]
    y=np.array([float(r[1]) for r in rows])
    lab=[(float(z),str(k).split('_')[0]) for z,v,k in rows]
    V=np.loadtxt(folder/'bao_cov.txt')
    assert V.shape==(13,13) and len(set(lab))==len(lab)==13
    assert np.max(abs(V-V.T))<1e-13 and np.linalg.eigvalsh(V)[0]>0
    assert lab[0]==(.295,'DV') and lab[-1]==(2.33,'DM') and lab[-2]==(2.33,'DH')
    z=sorted({x for x,k in lab if k=='DM'});assert len(z)==6
    canon=[lab[0]]+[(r,k) for r in z for k in ('DM','DH')]
    ii=[lab.index(q) for q in canon]
    assert len(set(ii))==13
    return np.array(z),y[ii].copy(),V[np.ix_(ii,ii)].copy()
@lru_cache(None)
def rounded():
    with (folder/'bao_table4.csv').open() as f:
        rows=list(csv.DictReader(s for s in f if not s.startswith('#')))
    z=np.array([float(row['z']) for row in rows[1:]])
    y=[float(rows[0]['DV'])];v=[np.array([[float(rows[0]['sdDV'])**2]])]
    for row in rows[1:]:
        x,t,r=[float(row[a]) for a in ('sdDM','sdDH','rMH')]
        v.append(np.array([[x*x,r*x*t],[r*x*t,t*t]]))
        y.extend(float(row[k]) for k in ('DM','DH'))
    V=sl.block_diag(*v)
    assert np.all(z==raw()[0]) and np.max(np.abs(np.array(y)-raw()[1]))<.002
    return z,np.array(y),V
def read(source='raw',bgs=False,cut=None):
    assert source in ('raw','rounded')
    z,y,V=(raw if source=='raw' else rounded)()
    n=len(z) if cut is None else cut
    s=slice(int(not bgs),1+2*n)
    return z[:n].copy(),y[s].copy(),V[s,s].copy()
def checked():
    z,Y,V=raw();Z,A,M=rounded()
    f=lambda c:(c/np.sqrt(np.diag(c)[:,None]*np.diag(c)[None,:]))[1::2,2::2].diagonal()
    return dict(z=z.tolist(),canonical="BGS DV first, then DM DH per increasing z",
              min_eigen=np.linalg.eigvalsh(V)[0],max_eigen=np.linalg.eigvalsh(V)[-1],
              max_value_delta=np.max(abs(Y-A)),sd=np.sqrt(V.diagonal()).tolist(),
              max_sd_ratio_change=np.max(abs(np.sqrt(M.diagonal()/V.diagonal())-1)),
              corr=f(V).tolist(),corr_round=f(M).tolist())
if __name__=='__main__':
    import json
    print(json.dumps(checked(),indent=2))
