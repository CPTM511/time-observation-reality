"""Use intervals for tiny differences and a grid containing every interpolation node for m<=8."""
from flint import arb as A,ctx
import json,math
ctx.prec=240
def make(m,r):
    a=(-A(r)/m).exp();b=a**2;c=(-A(r)/(5*m)).exp()
    x=[(a+c-(c-a)*(A.pi()*j/m).cos())/2 for j in range(m+1)]
    weights=[math.prod((b-v)/(t-v)for i,v in enumerate(x)if i!=j)for j,t in enumerate(x)]
    assert 1 in sum(weights)
    total=sum(weights[::2])
    nodes=[v.log()for v in x+[b]]
    co=weights+[-A(1)]
    values=[]
    for j in range(841):
        s=A(m*j)/840
        d=sum(w*(v*s).exp()for w,v in zip(co,nodes))/total
        if (j*m)%840==0:
            assert 0 in d
            values.append(0)
        else:
            assert 0 not in d and d.rel_accuracy_bits()>100
            values.append(float(d))
    gap=max(map(abs,values))
    return dict(m=m,r=r,p=float(1/total),difference=gap,vals=[round(d/gap,7)for d in values])
if __name__=='__main__':
    print(json.dumps([make(m,r)for m in range(1,9)for r in [.5,1.,2.,4.]],allow_nan=False,separators=(',',':')))
