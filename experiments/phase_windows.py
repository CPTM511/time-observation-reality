"""Synthetic joint-path calculation. Includes the record as a separate system.
No postselection, no experimental observations. Time windows a,b are half the
relative phases per unit of energy index. Independent verification of the
spectral-support thresholds, in both time orders.
"""
import itertools,json
import numpy as np
from math import pi,sqrt,acos
from scipy.optimize import minimize_scalar
from phase_family import unit,X,Y,Z,I,E,L,c0,gtest,mcb,qfun,model,witness_decomposition,recons,windows

def pro(w,k):return (E+1j*L(*w,sign=k))/2
def gmat(q,k):return E+1j*L(*q,sign=k)
def contrast(g,u,k):
    d=g*g
    return sqrt(d+(1-d)*u*u) if k==1 else sqrt(1-(1-d)*u*u)
def h(u):
    return sqrt(1-u*u) if u<1/sqrt(5) else (1+3*u*u)/(4*u)
def direction(r):
    a=sqrt(max(0,1-r*r)/2)
    return np.array([a,-r,a])
def owner(g,u,k):
    t=sqrt(max(0,1-u*u))
    a=[g*t,0,u] if k==1 else [g*u,0,t]
    return np.array(a)/np.linalg.norm(a)
def threshold(g,k):
    d=g*g
    if k==1:
        if d<=.5:return 1.,1.
        return sqrt(4*d-1)/(2*d),sqrt(d/(5*d-2))
    return sqrt(1-d/4),1/sqrt(5-2*d)
def largest_gap(g,v,k):
    # squared r variable omitted to retain stable endpoints
    def neg(u):return (h(u)-v*contrast(g,u,k))/2
    w=minimize_scalar(neg,bounds=(1/sqrt(5),1.),method='bounded',options={'xatol':3.e-14})
    y,b=min([(float(w.fun),float(w.x))]+[(neg(u),u) for u in [1/sqrt(5),1/sqrt(3),1.]])
    return max(0.,-y),b
def both(q,g,k):
    x,y,z=q
    return qfun(g*x,g*y,z) if k==1 else np.array([(z-g*y)/sqrt(2),-g*x,(z+g*y)/sqrt(2)])
def expanded(q,g,k,da=0.,db=0.,dm=0.,dark=False):
    # pure path vector including both outcomes, no reduction to the Bloch ball.
    if abs(np.linalg.norm(q)-1)>1.e-9:raise ValueError("pure inputs only")
    path=np.linalg.eigh((I+np.einsum('j,jkl->kl',q,[X,Y,Z]))/2.)[1][:,-1]
    f=np.sqrt((1+np.array([1,-1])*sqrt(1-g*g))/2)
    if dark:f=f[::-1].copy()
    # fixed record purification. Conditional on Z arms r+ and r- have opposite order.
    A=(pi/4 if k==1 else pi/2)+da
    B=(pi/2 if k==1 else pi/4)+db
    # exp(+i theta Y/2) rotates Z to X in the input frame
    M=unit(Y,-pi/4-dm/2)
    full=[]
    for n in range(4):
        r=np.diag(unit(Z,n*A)@path)@np.stack([f,f[::-1]])
        r=unit(Z,n*B)@M@r
        full.append(r.reshape(-1))
    V=np.array(full)
    return V@V.conj().T
def probability(r,w,k):
    return float((np.trace(pro(w,k)@r)/4).real)
def clock_reverse_atoms(z):
    return z.conj()*np.array([-1.,1.,1.,1.])
def margin(g=.5,k=-1,v=1.):
    vc,u=threshold(g,k);w=direction(u);q=owner(g,u,k)
    C=expanded(q,g,k)
    p=probability(v*C+(1-v)*E,w,k);K=(1+h(u))/2
    assert abs(p-(1+v*contrast(g,u,k))/2)<2e-13
    return q,w,p,K
def main():
    rng=np.random.default_rng(89531)
    hi={};n=0
    def rec(key,x,err=5e-10):
        hi[key]=max(hi.get(key,0.),float(np.max(abs(x))))
        assert hi[key]<err,(key,x)
    for k in [1,-1]:
        for i,g in enumerate(np.linspace(.0,1.,201)):
            g=float(g);v,r=threshold(g,k)
            def optimize_ratio(u):
                t=contrast(g,u,k)
                return h(u)/t if t>0 else 2.
            rc=min(1.,minimize_scalar(optimize_ratio,bounds=(0,1.),method='bounded',options={'xatol':1e-12}).fun)
            rec('visibility_opt',rc-v)
            rec('touch',v*contrast(g,r,k)-h(r))
            col=owner(g,r,k)
            rec('boundary',gtest(v*both(col,g,k)))
            u=direction(r)
            p=expanded(col,g,k)
            rec('circuit_boundary',probability(v*p+(1-v)*E,u,k)-(1+h(r))/2)
            for q in [col]+list(rng.normal(size=(5,3))):
                q=q/np.linalg.norm(q)
                C=expanded(q,g,k);n+=1
                rec('explicit_record',C-gmat(both(q,g,k),k))
                rec('record_swap',expanded(q,g,k,dark=True)-C)
                rec('projector',pro(u,k)@pro(u,k)-pro(u,k))
                for h0 in [1.,v]:
                    s=both(q,g,k)*h0
                    rec('criterion',mcb(gmat(s,k))-16*((1-s@s)**2-4*np.prod(s)**2))
                    if h0==v:assert gtest(s)<=1e-12
                    if gtest(s)<1e-13 and np.linalg.norm(s)>1.e-12:
                        if np.max(abs(s/np.linalg.norm(s)))>1-1.e-12 and np.count_nonzero(abs(s)>1.e-12)==1:
                            s[np.abs(s)<1.e-12]=0.
                        z,pw=witness_decomposition(s)
                        if k<0:z=clock_reverse_atoms(z)
                        rec('clock_as_classical',recons(z,pw)-gmat(s,k))
    rows=[]
    for g in (0,.1,.25,.5,.6,1/sqrt(2),.75,.8,.9,.95,.99,1.):
        row={'g':g}
        for k,key in [(1,'F'),(-1,'R')]:
            v,u=threshold(g,k);gap,d=largest_gap(g,1.,k)
            q,w,P,K=margin(g,k)
            row[key]=dict(vcrit=v,ratio_u=u,initial=q.tolist(),p_ideal=P,bound=K,gap=P-K,gap_max=gap,u_at_max=d)
        rows.append(row)
    q,w,P,K=margin(.5,-1)
    f=expanded(q,.5,1);r=expanded(q,.5,-1)
    assert abs(P-(1+sqrt(5/6))/2)<2.e-14 and abs(K-(1+5/(4*sqrt(2)))/2)<2.e-14
    z,y=witness_decomposition(both(q,.5,1))
    diff=abs(recons(z,y)-f)
    # Independent timing offsets in radians, same two windows, same readout.
    offsets=[]
    for rho in (1.e-4,1.e-3,.002,.005,.01,.02,.03,.05,.1,.2,.3):
        vals=[probability(expanded(q,.5,-1,a,b,m),w,-1)
          for a,b,m in itertools.product([-rho,0,rho],repeat=3)]
        offsets.append([rho,min(vals),max(vals)])
    d0=sqrt(.75);D=sqrt(1-.25*(1-q[2]**2))
    return dict(kind='synthetic path, clock and two-component record',seed=89531,n=n,
        max_abs_errors=hi,table=rows,matched=dict(input_xyz=q.tolist(),g=.5,
        mark_discrimination_equal=d0,unmarked_bias=q[2],mark_with_prior=D,w=w.tolist(),
        R_p=P,phase_max=K,F_same_test=probability(f,w,-1),
        F_classical_error=np.max(diff),F_model_slack=-gtest(both(q,.5,1)),
        R_model_violation=gtest(both(q,.5,-1)),F_mcb=mcb(f),R_mcb=mcb(r),timing_grid=offsets))
if __name__=='__main__':print(json.dumps(main(),indent=2))
