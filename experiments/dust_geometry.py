"""Synthetic matched expanding dust regions. Integer sums, rational causality margins, and a separate radial quadrature."""
import json, math
from fractions import Fraction as F
import numpy as np
from scipy.special import expit
from scipy.integrate import quad_vec

def weights(E,B):
    a=[1]
    for n in sorted(E):
        a=[y-x*B**n for x,y in zip(a+[0],[0]+a)]
    return a

def case(N,B,R,extra=()):
    E=sorted(set(range(0,4*N+1,4))|set(extra))
    k=N+1
    H=(2*R+1)*(k+2)+2
    c=F(1,10000*H)
    eps=min(c**4/F(10**8*(k+1)**4),c/(4*B))
    a=weights(E,B)
    assert a[-1]==1 and a[-2]<0
    s=[F(1,B**(len(E)-j))for j in range(len(a))]
    assert sum(a)==0
    assert F(8,3)*9*(c+eps)+F(8,3)*300*(c+eps)<F(1,4)
    assert 4*H*c<F(1,2)
    assert (c+eps)/max(F(c+eps,B),eps)==B
    # Four-volume factors after cancelling 4 pi / 3, per event
    core=c**4/(2*16**3*(k+1)**4)
    old=(4*eps*F(5,2)**3)
    assert core>old
    powtests=[]
    for r in sorted(set(E)|set(range(4,4*k+1,4))):
        pos=sum(w*x**r for x,w in zip(s,a)if w>0)
        neg=sum(-w*x**r for x,w in zip(s,a)if w<0)
        lhs=sum(w*x**r for x,w in zip(s,a))
        rhs=math.prod((B**r-B**j)for j in E)*F(1,B**(r*len(E)))
        assert lhs==rhs==pos-neg and (lhs==0)==(r in E)
        powtests.append([r,float(pos),float(neg),float(lhs)])
    return dict(N=N,B=B,R=R,H=H,exponents=E,weights=list(map(str,a)),nodes=list(map(float,s)),
            c=float(c),eps=float(eps),nactive=str(sum(max(t,0)for t in a)),tests=powtests,
            core_per_root_lb=float(core/old),chain_factor=float(lhs))
def smooth(x):
    if x<=0:return 1.,0.,0.
    if x>=1:return 0.,0.,0.
    a=1/x;b=1/(1-x)
    u=expit(a-b)
    v=expit(b-a)
    return u,-u*v*(a*a+b*b),u*v*((v-u)*(a*a+b*b)**2+2*a**3-2*b**3)
def prof(r,c,e):
    u,du,ddu=smooth(r-1)
    A=e+c*u
    q=-2*r*c*du/(3*A)
    f=6/(2+q+math.sqrt((2+q)**2+12*(1+q)))
    T=A*f
    sx=(1+q)*f
    v=T*(1+(f+sx)*.5+f*sx/3)
    return A,q,f,T,v
def profile_audit():
    # A second parameter set is included for well-resolved plots. No causal-order theorem for that set is used.
    sets=[]
    for c,e in [(case(2,2,1)['c'],case(2,2,1)['eps']),(.08,.02)]:
        def fn(r):
            A,q,f,T,v=prof(r,c,e)
            # Initial rho in units 1/(6 pi G e^2), volume and total filtering weight
            return r*r*np.array([(e/A)**2*(1+q),v,T],float)
        out,err=quad_vec(fn,0,2.5,points=[1,1.5,1.9,1.98,1.99,2],epsabs=1e-15,epsrel=1e-12,limit=3000)
        assert abs(out[0]/(2.5**3/3)-1)<1e-9 and out[1]>2.5**3/3*e*7/3 and .25<=out[2]/out[1]<=1
        residual=0.;vals=[]
        for i,r in enumerate(np.linspace(0,2.5,2501)):
            A,q,f,T,v=prof(r,c,e)
            J=(1+f)*(1+(1+q)*f)
            residual=max(residual,abs(J-4))
            if i%10==0:vals.append([float(x)for x in [r,A,q,f,T,v]])
        sets.append(dict(c=c,e=e,rel_mass=out[0]/(2.5**3/3),vol=out[1],retained=out[2]/out[1],err=err,max_residual=residual,radial=vals))
    return sets

if __name__=='__main__':
    tests=[case(n,b,3)for n in range(1,7)for b in [2,3,5,10]]
    extra=[case(n,2,2,[1,3,6])for n in (1,2,3)]
    print(json.dumps(dict(cases=tests,extras=extra,profiles=profile_audit()),allow_nan=False))
