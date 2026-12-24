"""Rigorous finite sample refinement for selected, rounded settings.
Search is expendable. Once the pair (n,k) is fixed, evaluate both binomial tails by interval recurrences.
"""
import json
from scipy.stats import binom
import numpy as np
from flint import arb,ctx
from dust_duet import probs,choose
ctx.prec=185
def good(n,q,r):
    k=int(binom.isf(.0499,n,q))+1
    return (binom.cdf(k-1,n,r)<.1995 and binom.sf(k-1,n,q)<.0499),k
def tail(n,k,q,dir):
    mass=((arb(n+1).lgamma()-arb(k+1).lgamma()-arb(n-k+1).lgamma())+k*q.log()+(n-k)*(1-q).log()).exp()
    acc=mass;odds=q/(1-q) if dir>0 else (1-q)/q
    z=k
    while z>0 if dir<0 else z<n:
        ratio=odds*(n-z)/(z+1)if dir>0 else odds*z/(n-z+1)
        assert ratio<1
        if mass*ratio/(1-ratio)<arb('1e-10'):
            return acc,acc+mass*ratio/(1-ratio),abs(z-k)
        mass*=ratio;acc+=mass;z+=dir
    return acc,acc,abs(z-k)
def refine(row):
    n=row['n'];q=row['q'];r=row['r']
    # No claim of global optimality. Binomial counts cannot always be tuned monotonically without randomization.
    low=1;high=n
    while high-low>1:
        mid=(high+low)//2
        if good(mid,q,r)[0]:high=mid
        else: low=mid
    n=high
    ok,k=good(n,q,r)
    assert ok
    q,r,a,b=probs(row['m'],row['j'],row['v'],row['pp'],row['err'],row['mode'],True)
    lo1,hi1,j1=tail(n,k,q,1);lo2,hi2,j2=tail(n,k-1,r,-1)
    assert hi1<arb(1)/20 and hi2<arb(1)/5
    return {**row,'rough':row['n'],'n':n,'k':k,'alpha':float(hi1),'beta':float(hi2),
            'cert_bounds':[[z.str(22)for z in [lo1,hi1]],[z.str(22)for z in [lo2,hi2]]],'steps':[j1,j2]}
if __name__=='__main__':
    rows=json.load(open('dust_duet.json'))
    result=[refine(row)for row in rows if row['W']==8 or row['W']==5 and row['pp']==100 and row['err']==0]
    print(json.dumps(result,allow_nan=False))
