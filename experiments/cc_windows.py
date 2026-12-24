"""Exact redshift windows for the measured age slopes. All slope risks conditional on selection.
Output the signed weights and the equivalent positive density in redshift.
"""
from math import log1p,exp,sqrt
import numpy as np,json
from scipy.optimize import brentq
from cc_shapes import shape,files,flag,basic,groups,bundles,baseline
from bao_support import integral
from pathlib import Path
def win(rows,sets):
    samples=[shape(rows,*bundles[k]) for k in sets]
    assert all(v is not None for v in samples)
    z=np.unique(np.concatenate([v[1] for v in samples]))
    w=(z[1:]+z[:-1])/2
    weights=np.array([np.r_[0.,v[3],0.][np.searchsorted(v[1],w)] for v in samples])
    assert abs(weights@np.diff(z)-1.).max()<1.e-10
    assert weights.min()>-1.e-10
    # Outside range filled with zero. Tiny signed roundoff, if any, is removed.
    return dict(names=sets,ages=[v[0]['slope'] for v in samples],sigmas=[v[0]['sigma'] for v in samples],
        knots=z.tolist(),height=np.maximum(0,weights).tolist())
def compare(Q):
    lo,hi=Q['ages'];x,y=Q['sigmas']
    z=np.array(Q['knots']);l,h=np.array(Q['height'])
    v=np.diff(np.log1p(z))
    def upper(m):
        return (h*v).cumsum()-m*(l*v).cumsum()
    k=np.cumsum(l*v);w=np.cumsum(h*v)
    assert (w[k<1.e-13]<1.e-13).all()
    peak=(w[k>1.e-13]/k[k>1.e-13]).max()
    ix=np.argmax(np.where(k>1.e-13,w/np.maximum(k,1.e-10),-1))
    assert np.max(upper(peak))<1e-12
    return dict(NEC_ratio=peak,at=z[ix+1],observed_ratio=hi/lo,margin=hi-peak*lo,
        standardized_working=(hi-peak*lo)/np.hypot(y,x*peak),uniform_age_drift_to_move_centers=max(hi-peak*lo,0)/(1+peak))
def window_bias(z,h,ref,a=-2,b=1):
    # ratio of fitted age-slope expectation vs the point derivative at ref
    v=log1p(ref)
    def edge(L,R):
        q=0.
        for x,y,f in zip(z,z[1:],h):
            l=log1p(x);r=log1p(y)
            if l<v:q+=f*exp(l+(L-2)*(l-v))*integral(L-1,min(v,r)-l)
            if r>v:q+=f*exp(max(l,v)+(R-2)*(max(l,v)-v))*integral(R-1,r-max(l,v))
        return q
    return [edge(b,a),edge(a,b)]
def detail(q):
    z=q['knots'];y=q['height']
    ls=[]
    for w,v in zip(y,[.57,.64]):
        # The minimax reference for a symmetric maximum absolute *H-ratio* error.
        def sumerr(r):
            lo,hi=window_bias(z,w,r)
            return 1/lo+1/hi-2
        t=brentq(sumerr,z[0],z[-1])
        def result(r):
            x,u=window_bias(z,w,r)
            return dict(z=r,age_ratio=[x,u],H_ratio=[1/u,1/x])
        e=np.dot(w,np.diff(np.array(z)**2))/2
        ls.append(dict(chosen=result(v),effective=result(e),balanced=result(t)))
    return ls
def main():
    data=files();all={};configs={}
    for key,v in data.items():
        rows=[r for r in v if flag(r)]
        q=win(rows,['lo','hi'])
        configs[key]={'band':detail(q),'order':compare(q)}
        if key==baseline:
            all['one']=win(rows,['all'])
            all['two']=q
            all['five']=win(rows,groups)
            all['uncut']=win([r for r in v if basic(r)],['all'])
        else:
            s='sn100' if key.startswith("SN100") else ('riess' if 'RIESS' in key else key.split('_')[1].lower())
            all[s]=q
    with (Path(__file__).resolve().parent/'cc_weights.json').open('w') as f:json.dump(all,f,separators=(',',':'))
    return configs
if __name__=='__main__':print(json.dumps(main(),indent=2))
