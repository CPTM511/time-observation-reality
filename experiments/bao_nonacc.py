"""Shape-constrained direct test of expansion never accelerating.
No speed/energy cap. The optional DV analysis uses the convex hull.
The only fixed prior singles are the first two without BGS. See plan_bao.md.
"""
import json,sys
import numpy as np
import scipy.linalg as sl
import scipy.sparse as sp
import clarabel
from scipy.optimize import nnls
from scipy.stats import norm,chi2,beta
from math import sqrt,log
from bao_data import read
def build(z,iso,zb=.295):
    n=len(z)
    u=np.log1p(z)
    S=np.tril(np.ones((n,n)))@np.diag(np.diff(np.r_[0,u]))
    E=np.zeros((2*n,2*n))
    E[::2,::2]=S;E[1::2,1::2]=np.diag(1/(1+z))
    V=E@np.triu(np.ones_like(E))
    if iso:
        U=np.log1p(zb)
        g=(zb*U**2/(1+zb))**(1/3)
        v=np.zeros((2*n+1,2*n+1))
        v[1:,1:]=V;v[1:,0]=V[:,0]
        v[0,1]=g*u[0]/U;v[0,2:]=g
        V=v
    assert np.min(V)>=0
    # Last unrestricted scalar is coasting. Removed only for the Gaussian calibration
    # and for checking obs when its fitted value is interior.
    D=-sl.inv(V)[:-1]
    return V,D
def exact(z,y,C,iso,zb=.295):
    V,D=build(z,iso,zb)
    L=sl.cholesky(C,lower=True);W=sl.inv(L);v=W@y
    G=D@L
    G/=np.linalg.norm(G,axis=1)[:,None]
    c,_=nnls(G.T,v)
    residual=G.T@c
    d=np.linalg.norm(residual)
    fit=y-L@residual
    stages=sl.solve(V,fit)
    other,second=nnls(W@V,W@y)
    assert stages.min()>-1.e-9 and stages[-1]>0
    assert abs(second-d)<1.e-9
    # KKT dual and primal residuals
    assert max(G@(v-residual))<1.e-9 and abs(residual@(v-residual))<1.e-8
    unit=(W.T@residual)/d
    assert np.linalg.norm(L.T@unit)<1+1.e-10 and abs(y@unit-d)<1.e-8
    A=dict(d=d,d2=d*d,face_dim=int(np.count_nonzero(c)),fit=fit.tolist(),decrements=stages.tolist(),p=unit.tolist(),joint_radius95=chi2.ppf(.95,len(y))**.5)
    return A,G
def inflated(z,y,C,iso,delta):
    # Simultaneous unknown coordinate biases, each <=delta times its latent true mean.
    # x=(polar p, abs p, cone height constrained to 1)
    V,_=build(z,iso)
    L=sl.cholesky(C,lower=True);W=sl.inv(L)
    n=len(y)
    mat=np.zeros((4*n+1,2*n));r=np.zeros(4*n+1)
    mat[:n,:n]=V.T;mat[:n,n:]=delta*V.T
    mat[n:2*n,:n]=np.eye(n);mat[2*n:3*n,:n]=-np.eye(n)
    mat[n:2*n,n:]=mat[2*n:3*n,n:]=-np.eye(n)
    r[3*n]=1
    mat[3*n+1:,:n]=L.T
    conf=clarabel.DefaultSettings();conf.verbose=False
    conf.tol_gap_abs=conf.tol_gap_rel=conf.tol_feas=1.e-11
    cones=[clarabel.NonnegativeConeT(3*n),clarabel.SecondOrderConeT(n+1)]
    s=clarabel.DefaultSolver(sp.csc_matrix((2*n,2*n)),np.r_[-y,np.zeros(n)],sp.csc_matrix(mat),r,cones,conf).solve()
    p=np.array(s.x[:n])
    # Correct violation with a constant downward shift, then normalize.
    h=max(0.,np.max(((p+abs(p)*delta)@V)/V.sum(axis=0)))/(1-delta)
    p=p-h-1.e-13
    p=p/max(1.,np.linalg.norm(L.T@p))
    assert np.max((p+abs(p)*delta)@V)<1.e-12
    lo=max(0,p@y)
    decr=np.maximum(0,np.array(s.z[:n]))
    latent=V@decr
    adv=np.clip(np.array(s.z[n:2*n])-np.array(s.z[2*n:3*n]),-delta*latent,delta*latent)
    hi=np.linalg.norm(W@(y-latent-adv))
    assert lo<=hi+1.e-8 and hi-lo<1.e-6,(lo,hi)
    return dict(allowed=delta,d=lo,inner=hi,price=p.tolist(),latent=latent.tolist(),offset=adv.tolist())
def singles(z,y,C,iso):
    out=[]
    for i,a in enumerate(z):
        w=np.zeros_like(y);g=(.295*np.log1p(.295)**2/1.295)**(1/3)
        if iso:w[0]=-1.;w[2*i+2]=g*(1+a)
        else:w[2*i]=-1.;w[2*i+1]=(1+a)*np.log1p(a)
        Z=w@y/sqrt(w@C@w)
        out.append(dict(z=a,Z=Z,p=norm.sf(Z)))
    return out
def calibrate(G,ds,rng,N,alpha):
    n,m=G.shape
    wg=np.zeros(n+1,dtype=np.int64)
    exc=np.zeros(len(ds),dtype=np.int64)
    skip=0
    Gt=np.ascontiguousarray(G.T)
    for start in range(0,N,10000):
        xs=rng.normal(size=(min(10000,N-start),m))
        for x in xs:
            c,_=nnls(Gt,x,maxiter=200)
            k=np.count_nonzero(c)
            wg[k]+=1
            resid=Gt@c
            exc+=np.linalg.norm(resid)>=ds
            if skip%5003==0:
                assert np.max(G@(x-resid))<=2.e-10 and abs((x-resid)@resid)<2.e-10
            skip+=1
    # Dvoretzky-Kiefer-Wolfowitz gives a simultaneous concentration bound for K.
    # It applies to all projected distances, not just the one observed here.
    eps=sqrt(log(2/alpha)/(2*N))
    w=wg/N
    out=[]
    for d,a in zip(ds,exc):
        t=np.r_[0.,chi2.sf(d*d,np.arange(1,n+1))] if d>0 else np.ones(n+1)
        phat=w@t;bound=eps*(t[-1]-t[0])
        out.append(dict(d=d,mixture=phat,DKW_error=bound,upper=min(1.,phat+bound),
            direct=a/N,direct_count=int(a),
            CP=[0. if a==0 else beta.ppf(alpha/2,a,N-a+1),1. if a==N else beta.ppf(1-alpha/2,a+1,N-a)]))
    return dict(N=N,alpha=alpha,dimension_counts=wg.tolist(),mean_k=w@np.arange(n+1),
                  odd_mass=sum(w[1::2]),survival=out)
def main():
    N=int(sys.argv[1]) if len(sys.argv)>1 else 750000
    seed=20261223
    rng=np.random.default_rng(seed)
    rng_bias=np.random.default_rng(np.random.SeedSequence(seed,spawn_key=(2,)))
    out=dict(seed=seed,primary='all',MC_family_error_DKW=.001)
    for cut,desc in [(6,'all'),(5,'no_Lya'),(3,'low_posthoc')]:
        for iso in [False,True]:
            z,y,C=read(bgs=iso,cut=cut)
            A,G=exact(z,y,C,iso)
            A['singles']=singles(z,y,C,iso)
            A['bias']=[inflated(z,y,C,iso,v) for v in (.005,.01)]
            # Position shifts only for a best-distance sensitivity, no reinterpreted statistical test.
            A['shift']={str(t):exact(z+t,y,C,iso,.295+t)[0]['d'] for t in [-.01,-.005,.005,.01]}
            A['shift_rounded']=exact(z,*read(source='rounded',bgs=iso,cut=cut)[1:],iso)[0]['d']
            ds=np.array([A['d']]+[w['d'] for w in A['bias']])
            A['null_upper']=calibrate(G,ds[:1],rng,N,.001/12)
            # Unknown independent multiplicative systematics grow with the signal.
            # The inflated mean cone need not contain negative coasting translations.
            # For this sensitivity calibrate using the smaller positive cone, not a line.
            V0,_=build(z,iso)
            Gplus=-sl.inv(V0)@sl.cholesky(C,lower=True)
            Gplus/=np.linalg.norm(Gplus,axis=1)[:,None]
            A['bias_upper']=calibrate(Gplus,ds[1:],rng_bias,N,.001/12)
            name=desc+('_DV' if iso else '')
            out[name]=A
            print(name,ds,[(round(t['mixture'],7),round(t['DKW_error'],7)) for t in A['null_upper']['survival']+A['bias_upper']['survival']],file=sys.stderr,flush=True)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
