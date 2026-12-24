"""H. Inequality-only check against DESI DR2 using the public inputs from D.
Reported six-dimensional Gaussian region, not a new survey likelihood.
"""
import math,json
from bao_data import read
from scipy.stats import chi2
import numpy as np

def fit(source,window):
    z,y,C=read(source,False,3)
    B=1000
    b=math.sqrt(3)/(8*B)
    b2=9/(16*B*B)
    assert z[-1]+window<1
    # F/(x(1+x)) >=1-b-b2/(2x), conservative for Delta r <=1.
    rows=[]
    assert all(C[j,i]==0.0 for j in range(6)for i in range(6) if i//2!=j//2)
    for i,redshift in enumerate(z):
        o=2*i
        mu=y[o:o+2]
        V=C[o:o+2,o:o+2]
        x=redshift-window
        limit=x*(1+x)*(1-b-b2/(2*x))
        d=np.array([-1.,limit])
        sigma=math.sqrt(d@V@d)
        d0=d@mu/sigma
        near=mu-max(d0,0)*V@d/sigma
        assert near.min()>0
        rows.append(dict(z=redshift,point_ratio=mu[0]/mu[1],min_ratio=limit,contrast=(d@mu),sd=sigma,
                      score=d0,nearest=near.tolist()))
    score=sum(max(s["score"],0)**2 for s in rows)
    crit=float(chi2.ppf(.95,6))
    def cost(delta):
        D=[]
        for i,s in enumerate(rows):
            j=2*i
            d=np.array([-1,(1-delta)*s["min_ratio"]])
            D.append(max(d@y[j:j+2],0)**2/(d@C[j:j+2,j:j+2]@d))
        return sum(D)
    lo,hi=0.,1.
    for _ in range(58):
        mid=(lo+hi)/2
        if cost(mid)>crit:lo=mid
        else:hi=mid
    return dict(source=source,halfwidth=window,entries=rows,score2=score,distance=math.sqrt(score),radius=math.sqrt(crit),tolerance=hi)
if __name__=='__main__':print(json.dumps([fit(source,w) for source in ('raw','rounded') for w in [0.,.02]],indent=2))
