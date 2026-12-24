"""High-precision enclosure of the displayed positive information bounds under the stated nominal parameters.
The decimal values in the JSON solutions are viewed as inputs to check, not as theorems from an optimizer.
"""
from flint import arb as B,ctx
from pathlib import Path
import json
ctx.prec=200
# The chi-square(3) 95th percentile is bracketed below, independently of the optimizer.
def cdf(x):
    y=(x/B(2)).sqrt()
    return y.erf()-2*y*(-y*y).exp()/B.pi().sqrt()
R1,R2=B('7.81472790324'),B('7.81472790326')
assert cdf(R1)<B('.95')<cdf(R2)
def geometric(x):
    return len(x),sum(q*q for q in x)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def check(r):
    d=r['deg'];k=r['kind']
    assert B(str(r['pc'])).contains(B('.95')) or float(r['pc'])==.95
    T=[75,206,230]
    b0=(B('.015')*(B.pi()*B('-23.3814972')/180).cos())
    X=[b0*q for q in [175,297,368]]
    # mas * Mpc / c / (1+z) converted to observer days
    km=B(1000)*149597870700/(299792458*86400)/B('1.0098')
    cap=1/(B.pi()*d/360).tan()/km/B('40.7')
    stop=[0,75,206,230] if k=='slowing' else [0,230]
    W=[[min(t,v)*cap for v in stop] for t in T]
    diag=[B(x)**2+B('.15')**2 for x in ('.12','.21','.17')]
    q=B('.32')**2+B('.18')**2
    a,b=[[B(str(x))for x in s]for s in r['relative']]
    for values in zip(*W):
        assert sum((ai+bi*y).exp() for ai,bi,y in zip(a,b,values))<3
    g=sum(v*v*c for v,c in zip(b,diag))+q*sum(b)**2
    lo=(sum(a)+dot(b,X)-(R2*g).sqrt())/(3*B(2).log())
    P=[]
    for row in r['P']:
        z=list(map(lambda x:B(str(x)),row))
        assert min(z)>0
        P.append([x/sum(z)for x in z])
    y=[dot(p,w)-x for p,w,x in zip(P,W,X)]
    # inverse diagonal-plus-one with Sherman Morrison
    z=sum(v*v/c for v,c in zip(y,diag))-sum(v/c for v,c in zip(y,diag))**2/(1/q+sum(1/v for v in diag))
    assert z<R1
    mean=[sum(t)/3 for t in zip(*P)]
    hi=sum(p*(p/m).log()for row in P for p,m in zip(row,mean))/(3*B(2).log())
    assert 0<lo<hi and hi-lo<B('2e-9')
    return dict(deg=d,model=k,chi=str(z),bits=[str(lo),str(hi)])
print(json.dumps([check(r)for r in json.loads(Path("jet_info_dual.json").read_text()) if r['bits'][0]>0]))
