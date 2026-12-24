"""Independent geometric, circuit, and sequential simulations of the two-axis test.
The chosen settings are hidden from the source and independent given past history.
No new animal, human or laboratory experiment.
"""
import numpy as np
from math import sqrt,sin,cos,pi,atan2,log
import json,itertools
from pathlib import Path
from fractions import Fraction as F
def dots(a,b):
    return np.tensordot(a,b,axes=([-1],[-1]))
def residual(a,z,d,f,h):
    # Direct geometry of two reported signs: positive symmetric correlations.
    w=max(d+f-1,0.)
    if w<1.e-15:return 0.
    sx=max((d*a-(d-w))/w,0)
    sz=max((f*z-(f-w))/w,0)
    # attainable +/- signs on both-click subset, axial spans h
    if sx<h*sz:return sz-1
    if sz<h*sx:return sx-1
    return sqrt((sx*sx+sz*sz-2*h*sx*sz)/(1-h*h))-1
def closed(a,z,d,f,h):
    x=d*(1-a)/2;y=f*(1-z)/2
    m=2/(1-h)
    return 1-(2-d-f+m*(x+y)+2*sqrt(m*(m-1)*x*y))
def geometry():
    rng=np.random.default_rng(2423)
    strict=0;null=0
    for a,b,d,f,h in rng.random(size=(80000,5)):
        h*=.99
        r=residual(a,b,d,f,h)
        c=closed(a,b,d,f,h)
        assert (r>1e-10)==(c>1e-10)
        if r>1e-10:strict+=1
        else:null+=1
    return dict(checked=80000,strict=strict,classical=null)
def circuit():
    # Clock first, path second. Start from a product. Controlled phase, then
    # local clock basis change. Check the actual heralded conditional states,
    # bound from a fixed separable alternative, and the two-input no-signalling sum.
    rng=np.random.default_rng(43213)
    maxerr=0
    I=np.eye(2);X=I[::-1];Z=np.diag([1.,-1.]);H=(X+Z)/sqrt(2)
    outer=lambda v:np.outer(v,v.conj())
    for g,b,h,d in rng.random((800,4)):
        b=.001+(pi/4-.001)*b
        C0=np.kron(outer(H[0]),(I+g*Z)/2)
        M=cos(b)*np.eye(4)-1j*sin(b)*np.kron(Z,X)
        B=np.kron(np.diag([1,1j])@H,I)
        Q=B@M@C0@M.conj().T@B.conj().T
        U=[]
        for j in [0,1]:
            U.append(cos(b)*np.kron(I[0],I[j])+sin(b)*np.kron(I[1],I[1-j]))
        R=sum((1+((-1)**i)*g)/2*outer(U[i]) for i in range(2))
        K=np.kron(np.diag([np.tan(b),1]),I)
        post=K@Q@K
        prob=2*sin(b)**2
        diff=[np.max(abs(Q-R)),abs(prob-np.trace(post))]
        post=post.reshape(2,2,2,2)/prob
        for A,contrast in [(X,h),(Z,g*h)]:
            for s in [-1,0,1]:
                E=(1-d)*I if s==0 else d*(I+s*h*A)/2
                true=(1-d)*I/2 if s==0 else d*(I+s*contrast*A)/4
                given=np.einsum('ikjl,lk->ij',post,E)
                diff.append(np.max(abs(given-true)))
        for z in (1,-1):
            chi=sqrt((1+g)/2)*U[0]+z*sqrt((1-g)/2)*U[1]
            sv=np.linalg.svd(chi.reshape(2,2),compute_uv=False)
            goal=(1+sqrt(1-(g*sin(2*b))**2))/2
            diff.append(abs(sv[0]**2-goal))
        maxerr=max(maxerr,*diff)
    assert maxerr<1.e-9
    return dict(checked=800,max_error=float(maxerr))
def simulate(keys):
    root=Path(__file__).parent
    a=json.loads((root/'phase_bets.json').read_text())['cases']
    b=json.loads((root/'phase_memory.json').read_text())['cases']
    rng=np.random.default_rng(172047)
    out={}
    R=10000
    for key,cap in keys:
        T=a[key];w=float(F(T['pX']))
        sc=np.array([[float(F(i)) for i in row] for row in T['factors']]).ravel()
        data={}
        for label in ('objective','admissible_q'):
            if label=='objective':
                r=np.array(b[key][label])
            else:r=np.array([[float(F(i)) for i in row] for row in T[label]])
            p=(r*np.array([w,1-w])[:,None]).ravel()
            p=p/p.sum()
            alive=np.arange(R)
            logsc=np.zeros(R)
            when=np.zeros(R,int)
            # Every outcome (including absent clicks and zero bets) is used.
            logs=np.full(6,-np.inf)
            logs[sc>0]=np.log(sc[sc>0])
            prob=np.cumsum(p);prob[-1]=1.
            for n in range(0,cap,64):
                if not len(alive):break
                m=min(64,cap-n)
                draws=np.searchsorted(prob,rng.random((len(alive),m)))
                S=logs[draws].cumsum(1)+logsc[alive,None]
                hit=S>=log(100)
                any_hit=hit.any(1)
                when[alive[any_hit]]=n+1+hit[any_hit].argmax(1)
                logsc[alive]=S[:,-1]
                alive=alive[(~any_hit)&np.isfinite(S[:,-1])]
            wins=when>0
            data[label]=dict(crossed=int(wins.sum()),mean_truncated=float(np.where(wins,when,cap).mean()),
                    median_among_crossing=float(np.median(when[wins])) if any(wins) else None)
        out[key]=dict(nsim=R,cap=cap,**data)
    return out
if __name__=='__main__':
    print(json.dumps(dict(kind='synthetic hidden-state and joint clock simulation',
         geometry=geometry(),circuit=circuit(),sim=simulate([('g1.0',100),('g0.5',1000),('miss15',12000)])),indent=2))
