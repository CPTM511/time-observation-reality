"""Rebuild all moment witnesses from the saved light distributions, independently of the convex solver.
Unit-template alternative is complex normal with independent real and imaginary coordinates in the design.
Numerical consistency checks and diagnostic stress tests; no claims of an independent observation.
"""
import math, json
from pathlib import Path
import numpy as np
from scipy.special import ndtr,ndtri
from numpy.linalg import norm
from functools import lru_cache
from jet_input import uv,mas
from jet_extent import clusters
def read(s):
    return json.loads(Path(s+'.json').read_text())
def build(key):
    a=uv(key)
    cen=np.array([-3.5,-1.])
    k=a['K'].copy(); y=a['Y'].mean(1)*np.exp(-1j*a['K']@cen)
    k[:,0]*=2*key-1
    psi=read('jet_fit')['data'][key]['fit']
    p=np.array(psi['pos'])-cen
    p[0]*=2*key-1
    f=np.cos(k@p)+1j*np.sin(k@p)
    wt=4*a['W'][:,0]*a['W'][:,1]/a['W'].sum(1)
    coef=psi['flux']
    noise=wt/psi['chi_unit']*coef**2
    return k,y/coef,noise,f,coef,a
data=[build(i)for i in (0,1)]
def synth(k,atoms):
    w=np.asarray(atoms)
    ans=np.zeros(len(k),complex)
    for x,y,b in w:ans+=b*np.exp(1j*(k[:,0]*x+k[:,1]*y))
    return ans
def rebuild(R,record,report=False):
    # Retain all coordinates including those in the form of a finite convex sum of cones.
    H=R/2
    vec=[];meas=0;low=0;power2=0;near=0
    for i,(k,y,w,f,amp,a) in enumerate(data):
        F=0*f
        for term in record['parts']:
            controls=np.asarray(term['light'][i])
            assert np.all(controls[:,2]>=0) and abs(controls[:,2].sum()-1)<1.e-9
            assert np.max(abs(controls[:,0]))<=R+1.e-10 and np.max(abs(controls[:,1]))<=H+1.e-10
            assert sum(np.asarray(z)[:,0]@np.asarray(z)[:,2] for z in term['light'])<=1.e-10
            F+=term['scale']*term['ratio'][i]*synth(k,controls)
        near+=w@abs(f-F)**2
        coef=w*(f-F).conj()
        cc=np.where(abs(k)@[R,H]<math.pi/2,np.cos(abs(k)@[R,H]),0.)
        coef-=record['adjust']*cc*w/(cc@ (cc*w))
        meas+=(y@coef).real;low+=(f@coef).real
        power2+=(abs(coef)**2/w).sum()
        vec.append(coef)
    assert abs(meas/math.sqrt(power2)-record['measured'])<1.e-6
    assert abs(low/math.sqrt(power2)-record['low'])<1.e-6
    assert abs(near**.5-record['high'])<1.e-6
    return [v/math.sqrt(power2)for v in vec]
def cov(M):
    return sum(((u/w)@u.conj().T).real for u,(_,y,w,*_)in zip(map(np.array,zip(*M)),data))
def symmetric(M,mode,cap=150):
    r=[]
    for coef in M:
        z=[];m=[]
        for i,(v,(k,y,w,f,amp,a)) in enumerate(zip(coef,data)):
            g=clusters(a,mode)
            z.extend(np.bincount(g,weights=(v*y).real))
            m.extend(np.bincount(g,weights=abs(v))*cap/amp)
        z=np.array(z);m=np.array(m)
        r.append([z.sum()/norm(z),z.sum()/norm(abs(z)+m),z.sum()/(norm(z)+norm(m))])
    return np.round(np.array(r),8).tolist()
def simulate(C,means,rep=1000000,seed=20261223):
    rng=np.random.default_rng(seed)
    T=np.linalg.cholesky(C)
    hits=[]; exceed=[]
    for i in range(rep//10000):
        G=rng.standard_normal((10000,len(means)))@T.T
        hits.append(np.all(G+means>ndtri(.95),axis=1).sum())
        exceed.append((G[:,0]>ndtri(.95)).sum())
    return dict(size=rep,seed=seed,at_alt=sum(hits)/rep,one_gate_zero=sum(exceed)/rep,hoeffding99=math.sqrt(math.log(200)/(2*rep)))
def upper():
    # Direct cross-check every actual distributed competitor without Gram matrices.
    samples=0;errs=0
    for tag,rows in read('jet_nearest').items():
        for r in rows:
            d=0;mx=[]
            for e,(k,y,w,f,amp,a) in zip(r['epochs'],data):
                p=np.array(e['points'])
                assert np.all(p[:,2]>=0)
                if 'True' in tag:assert abs(p[:,2].sum()/amp-1)<1.e-10
                mx.append(float(p[:,2]@p[:,0]/p[:,2].sum()))
                d+=w@abs(f-synth(k,p)/amp)**2
            assert sum(mx)<=r['cap']+1.e-9
            errs=max(abs(math.sqrt(d)-r['distance']),errs);samples+=1
    assert errs<1.e-7
    return dict(checked=samples,max_error=errs)
def run():
    results={}
    for R in (4,6):
        j=read(f'jet_union{R}')
        M=[rebuild(R,e)for e in j['rows']]
        C=cov(M)
        assert np.max(abs(C-np.array(j['corr'])))<1e-8
        results[R]=dict(simulation=simulate(C,j['means'],seed=20261223+R),
            symmetry={mode+str(cap):symmetric(M,mode,cap)for mode in ('row','scan','day') for cap in (75,100,150,250)})
    return dict(results=results,upper=upper())
if __name__=='__main__':print(json.dumps(run()))
