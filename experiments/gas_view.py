"""Offline plotting samples. These double-precision values are NOT used in the proofs."""
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
import json
def num(v):
    return float(v.strip('[]').split(' ')[0])
def field(a,r):
    return num(r['c'])*a**4+sum(num(m)*np.sqrt((1-num(v))+num(v)*a*a) for v,m in r['particles'])
def samples(rec,kind,zmax,N=240):
    t=rec[kind]
    m=[rec['spectra'][t[k]] for k in ('high_T','low_T')]
    ful=num(m[0]['eta_T_L1_L2'][0])
    assert abs(ful-num(m[1]['eta_T_L1_L2'][0]))<1.e-13
    x=np.linspace(0,1,N+1)
    cross=np.log1p(num(t['z_star']))/np.log1p(zmax)
    j=int(round(cross*N))
    x[j]=cross
    z=np.expm1(x*np.log1p(zmax))
    a=1/(1+z)
    h=1.e6*(np.sqrt(field(a,m[0])/field(a,m[1]))-1)
    u,w=leggauss(12)
    L=(a[:-1]-a[1:])/2;mid=(a[:-1]+a[1:])/2
    ab=mid[:,None]+L[:,None]*u
    f=1/np.sqrt(field(ab,m[0]))-1/np.sqrt(field(ab,m[1]))
    d=1.e6*np.r_[0.,np.cumsum(L*(f@w))]/ful
    assert max(abs(h[j]),abs(h[0]),abs(h[-1]),abs(d[-1]),abs(d[j]-num(t['M_difference_over_full'])*1.e6))<1.e-8
    h[[j,0,-1]]=0;d[-1]=0
    assert j==int(np.argmax(d)) and np.all(h[1:j]<0) and np.all(h[j+1:-1]>0)
    assert np.all(np.diff(d[:j+1])>0) and np.all(np.diff(d[j:])<0)
    return dict(maxz=zmax,free=kind=='free',cross=j,rows=np.around(np.c_[x,z,h,d],8).tolist(),
        time=round(num(t['ratio_minus_one'][0])*1.e6,3))
def all_data():
    inp=json.loads(Path(__file__).with_name("interlace.json").read_text())
    return [samples(rec,k,z) for rec,z in zip(inp['cases'][::-1],[1,2.33,31]) for k in ('fixed','free')]
if __name__=='__main__': print(json.dumps(all_data(),separators=(',',':')))
