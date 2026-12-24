"""Conditional record N and alternative flag readouts F1,F2.
Compare sharp projected compatibility limit from Helstrom regions with
a direct conic program on disaggregated joint tables, no imposed symmetry."""
from pair_screen import save
import numpy as np
from math import sqrt,asin,cos,sin,pi,hypot,log
from scipy.sparse import csc_matrix
from scipy.optimize import brentq,minimize_scalar
import clarabel as cb
def conic(P,Q,flags,details=False):
    # Variables h_n, followed by triples (p_{iny},q_{iny},z_{iny}).
    # Each triple placed in rotated cone by rows. No hidden symmetry or
    # assumptions about the flag alphabet apart from finiteness.
    k=len(P);m=sum(len(L)for L,T in flags)
    size=k*(1+3*m);I=np.eye(size)
    obj=-I[:k].sum(0)
    c=[];d=[];l=[];s=[];idx=k
    for left,right in flags:
        w=3*k*len(left);X=I[idx:idx+w].reshape(k,len(left),3,size);idx+=w
        for v in range(2):
            for row,f in zip(X[:,:,v,:].sum(axis=1),[P,Q][v]):c.append(row);d.append(f)
            for row,f in zip(X[:,:,v,:].sum(axis=0)[:-1],[left,right][v][:-1]):c.append(row);d.append(f)
        for n in range(k):
            l.append(I[n]-X[n,:,2].sum(0))
            for x,y,z in X[n]:s.extend([-x-y,x-y,-2*z])
    A=csc_matrix(c+l+s)
    b=np.r_[d,np.zeros(len(l)+len(s))]
    cones=[cb.ZeroConeT(len(c)),cb.NonnegativeConeT(len(l))]+[cb.SecondOrderConeT(3)for _ in range(k*m)]
    pr=cb.DefaultSettings();pr.verbose=False
    pr.tol_gap_abs=pr.tol_gap_rel=pr.tol_feas=1.e-10
    result=cb.DefaultSolver(csc_matrix((size,size)),obj,A,b,cones,pr).solve()
    if details:return result
    assert str(result.status) in ['Solved','AlmostSolved'],result.status
    return -result.obj_val
def central(D,s,e):
    P=[(1+D)/2,(1-D)/2];a=[s,1-s];b=[e,1-e]
    return conic(P,P[::-1],[(a,b),(b,a)])
def G(V,D,t):
    return .5*sum(sqrt(max(0.,(1+k*D*t)**2-(1-t*t)*V*V))for k in [-1,1])
def h(s,e,t):
    return abs(s-e)+abs(1-s-e)*t
def radius(D,s,e,t):
    a=h(s,e,t)**2;B=1-D*D
    if a<=D*t or a==0 or t>=1.:return B
    if h(s,e,t)<=max(D,t):return B
    return max(0.,min(B,(1-a)*(1-D*D*t*t/a)/(1-t*t)))
def analytic(D,s,e):
    # h > max(D,t) iff t is in one open subinterval of [0,1].
    d=abs(s-e);b=abs(1-s-e)
    if b==0:return sqrt(max(0.,1-max(D,d)**2)),0.
    if b==1 or d==0 or d<=D*(1-b)+1e-15:return sqrt(1-D*D),D
    lo=max(0,(D-d)/b);hi=min(1.,d/(1-b))
    if d+b>1-1.e-14:
        return sqrt((1-D*D)*(1-d)),1.
    f=lambda t:radius(D,s,e,t)
    a=minimize_scalar(f,bounds=(lo,hi),method='bounded',options={'xatol':1e-13})
    # Check the stationary candidate against the endpoints.
    gs=min([(f(lo),lo),(f(hi),hi),(a.fun,a.x)])
    return sqrt(gs[0]),gs[1]
def test():
    rng=np.random.default_rng(52944);res=[]
    for j in range(125):
        s,e,D=rng.uniform(.005,.995,3)
        if j%13==0:D=0.
        if j%19==0:e=1-s
        V,t=analytic(D,s,e)
        ref=central(D,s,e)
        y=np.linspace(0,1,501)
        slack=min(G(V,D,w)-h(s,e,w)for w in y)
        assert slack>=-1.e-9 and abs(V-ref)<1.e-6,(j,s,e,D,V,t,ref,slack)
        res.append([D,s,e,V,ref,abs(ref-V),t,slack])
    print('largest discrepancy',max(r[5]for r in res))
    save('compatibility','D s e V V_conic err t slack',res)
def target(R,f,z):
    D=sqrt(1-f*f)
    s,e=[(1-R*f*z+j*R*D*sqrt(1-z*z))/2 for j in (1,-1)]
    return R*f,R*D,s,e
def linear(V,D,s,e):
    return 2*V+D+sqrt(6)*(s-e)+sqrt(3)*(1-s-e)
def efficiency(x,y):
    prec=x*y*(1-x)*(1-y)/((x+y-x*y)*(1-x*y))
    return sqrt(1-prec)
def run():
    test()
    grid=[];checks=[]
    for x in [.03,.17,.26,.4,.5,.6,.83,.97]:
        f=sqrt(1-x)
        for y in [.02,.15,.36,.5,.68,.85,.98]:
            t=sqrt(y);z=f*t/sqrt(x+y-x*y)
            R=efficiency(x,y)
            V,D,s,e=target(R,f,z)
            err=abs(h(s,e,t)-G(V,D,t))
            assert err<1.e-13
            grid.append([x,y,f,z,R,1-R,err])
    for R in [1.,.99,.98,.96,.95,.947,2*sqrt(2)/3,.93,.91,.85]:
        V,D,s,e=target(R,1/sqrt(2),1/sqrt(3))
        vs,t=analytic(D,s,e)
        sd=central(D,s,e)
        assert abs(vs-sd)<1.e-6
        gap=linear(V,D,s,e)-4
        assert (gap>1.e-8)==(V>vs+1.e-8)
        checks.append([R,V,D,s,e,vs,t,gap,V+(sqrt(s)-sqrt(e))**2-1])
    print(checks[0],checks[6])
    save('critical','x y f z R noise err',grid)
    save('separation','R V D s e sep t contrast flag_only',checks)
if __name__=='__main__':run()
