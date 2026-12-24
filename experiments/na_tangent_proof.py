"""Independent outward-rounded check of the finite-sample tangent design and its converse."""
from flint import arb as R, ctx
from fractions import Fraction
import json
ctx.prec=150
def dec(v):return R(str(v))
root=R(2).sqrt()
p=R.pi()
mass=171*R('1.66053906892e-24')
v=R(158)
L=R('.98375')
realwidth=R('6.62607015e-34')*L/(mass*v*R('133e-9'))*R(10)**9
r=(3*mass/(4*p*971)).root(3)*R(10)**8
C=2*L/v*(mass/R('9.1093837139e-31'))**2/R('2.84e15')*9*(2/p).sqrt()/r**2
def loss(x):
    ans=[]
    for j in (1,2,3):
        h=x*j/10
        assert h+2*r<92
        S=R(0)
        for i in range(1,201):
            z=R(i)/20
            u=r*z
            b=(u.sin()-u*u.cos())/u**2
            S+=(-z*z/2).exp()*b*b*(1-(h*z).si()/(h*z))/20
        ans.append(C*(S+R('0 +/- 1e-22')))
    return ans
def tail(z,n):
    a=R('.35')
    def value(t):return (z/(t*root)).erfc()/2+R('1.12')/(t*R(int(n)).sqrt())
    return (a*a/(a*a+z*z)).max(value(a)).max(value(R(1)))
def kl(x,y):return x*(x/y).log()+(1-x)*((1-x)/(1-y)).log()
def logw(V):
    a,b,c=V
    return 5*a.log()-8*b.log()+3*c.log()
def gm(a,b):return (a**5*b**3).root(8)
def proof(o,g,cache):
    x=realwidth if o['x']>100 else R(18)
    key=round(float(x))
    D=cache.setdefault(key,loss(x)) if key not in cache else cache[key]
    e=dec(o['err'])
    y=[dec(o['V'])*dec(o['g'])**(j*j)*(-d).exp() for j,d in enumerate(D,1)]
    if g is None:
        assert logw(y)<32*e
        return dict(overlap=str(logw(y)-32*e))
    X=[t*(-e*s).exp() for t,s in zip(y,[1,-1,1])]
    a,b,c=X
    u=sum((-2*e)**j/R.fac_ui(j) for j in range(22))*gm(a,c)
    A=5*u/(8*a);B=3*u/(8*c)
    ns=g['nj']
    z,t,delta=[dec(g[k]) for k in ('z','t','b')]
    alpha=tail(z,min(ns))
    beta=tail(t,min(ns))+4*(-delta**2/2).exp()
    se=(A*A/ns[0]+R(1)/ns[1]+B*B/ns[2]).sqrt()
    e1,e3=[(delta+z)/(V*R(int(n)).sqrt()) for V,n in zip([a,c],ns[::2])]
    assert e1<1 and e3<1
    def amgm(s):
        l=1+e1*s
        r=1-e3*s
        return (5*l+3*r)/8-gm(l,r)
    penalty=u*amgm(1).max(amgm(-1))
    margin=u-b-(z+t)*se-penalty
    assert alpha<dec(.05) and beta<dec(.2) and margin>0
    # Simple competing null exactly at the edge: physically decreasing base times Gaussian.
    V0=[dec(t0) for t0 in o['bound']['competing']]
    V0[1]=(-2*e).exp()*gm(V0[0],V0[2])
    logs=[u.log()-s*e for u,s in zip(V0,[1,-1,1])]
    slope=(logs[2]-logs[0])/8
    intercept=logs[0]-slope
    assert slope<0 and intercept<0 and (intercept+4*slope-logs[1]).contains(0)
    divergence=R(0)
    for u0,u1 in zip(X,V0):
        assert 0<u0<1 and 0<u1<1
        divergence=divergence.max(kl((1+u0)/2,(1+u1)/2))
    lower=kl(dec(.8),dec(.05))/divergence
    return dict(gap=str(logw(y)-32*e),N=sum(ns),alpha=str(alpha),beta=str(beta),margin=str(margin),lower=str(lower),lower_floor=int(lower.lower().floor().unique_fmpz()),intercept=str(intercept),slope=str(slope),contrast=[str(a)for a in X])
if __name__=='__main__':
    original=json.load(open("na_scale.json"))
    y=json.load(open("na_tangent.json"))
    cache={}
    ans=[proof(o,g,cache)for o,g in zip(original['rows'],y['rows'],strict=True)]
    print(json.dumps(dict(rows=ans,loss={x:[str(a) for a in b] for x,b in cache.items()}),indent=1))
