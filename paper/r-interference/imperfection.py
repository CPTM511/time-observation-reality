"""Optimal conditional visibility test on white-noise mixed marker pair.
R is the surviving Bloch radius. eta is the chance of getting a marker answer.
Axes are alternative settings, never sampled on the same marker."""
from design import hidden,upper,save
from pair_screen import classical,full
from scipy.special import ellipkinc,ellipj
from scipy.optimize import brentq,minimize
import numpy as np
from math import asin,sqrt,cos,sin,hypot
def bparam(R,g,k):
    return ellipkinc(asin(R),g*g)/k
def pa(R,g,k):
    if g>=1.:return 1. if R==1 else np.tanh(np.arctanh(R)/k)
    return g*ellipj(bparam(R,g,k),g*g)[0]
def pf(R,g,k):
    if R==1 and k==1:return g
    if g>=1.:return 1.
    sn,cn,dn,_=ellipj(bparam(R,g,k),g*g)
    return g*cn/dn
def angles(R,k,g):
    if k==1:return np.array([0.])
    return np.arcsin(g*ellipj(bparam(R,g,k)*np.arange(1-k,k,2),g*g)[0])
def root(fn):
    return brentq(fn,0.,1.,xtol=1.e-15,rtol=1.e-15)
def ax(R,k,f):
    return angles(R,k,root(lambda g:pf(R,g,k)-f))
def score(R,f,x):
    D=R*sqrt(1-f*f);r=R*f
    if R==1.:return hidden(f,x)
    s=np.sin(x)
    outer=lambda t:hypot(t-r,sqrt((1-R*R)*max(0,1-t*t)))
    return .5*(outer(-s[0])+outer(s[-1]))+R*(hidden(f,x)-.5*(2*f+s[0]-s[-1]))
def table(R,f,x):
    T=1.-R*f*np.sin(x);W=R*sqrt(1-f*f)*np.cos(x)
    p,q=np.clip(.5*(T+W),0,1),np.clip(.5*(T-W),0,1)
    return p,q
def solution(R,k,eta=1.):
    # maximise R f - (1-eta+eta*C_k).
    if eta*k*pa(R,1.,k)<=1.:
        return 1.,1.,R-1.,None
    g=root(lambda g:eta*k*pa(R,g,k)-1)
    f=pf(R,g,k);x=angles(R,k,g);C=score(R,f,x)
    return f,C,R*f-1+eta*(1-C),x
def efficiency(k,eta=1.):
    assert eta*k>1
    if k==np.inf:
        return 1/brentq(lambda b:cont_sol(1/b,eta)[2],1.0000000001,3.)
    return brentq(lambda x:solution(x,k,eta)[2],.4,1.,xtol=1.e-14)
def cont_sol(R,eta=1.):
    # dC_infty/df = R f F(asin R| f²)
    if R<1 and eta*np.arctanh(R)<=1:return 1.,1.,R-1.
    f=root(lambda f:f*ellipkinc(asin(R),f*f)*eta-1)
    C=full(R*f,R*sqrt(1-f*f))
    return f,C,R*f-1+eta*(1-C)
def run():
    rng=np.random.default_rng(21727)
    out=[];un=[];peaks=[];axes=[]
    for R in [.33,.63,.8,.917,.944,.96,.99,.99999,1.]:
        for k in [1,2,3,4,5,6,8,16,32,64,128,512]:
            for f in [.06,.32,.5,.707,.84,.966,.992]:
                x=ax(R,k,f)
                C=score(R,f,x)
                p,q=table(R,f,x)
                line=upper(p,q)
                assert abs(line-C)<2e-8,(R,k,f,line,C)
                g=root(lambda g:pf(R,g,k)-f);a=1. if R==1 and k==1 else pa(R,g,k)
                t=1.e-5
                num=(score(R,f+t,ax(R,k,f+t))-score(R,f-t,ax(R,k,f-t)))/(2*t)
                assert abs(num-R*k*a)<1.e-6,(R,k,f,num,R*k*a)
                if k==2:assert abs(C-(f*f if R==1. else classical(R*f,R*sqrt(1-f*f))))<1e-10
                if k==1:assert abs(C-sqrt(1-R*R*(1-f*f)))<1e-10
                Cinf=full(R*f,R*sqrt(1-f*f))
                assert Cinf<C+1.e-10,(C,Cinf)
                out.append([R,k,f,C,Cinf,abs(line-C),R*k*a,num])
                if k<7 and R<1.:
                    # Optimise angles from a uniform or random initial design.
                    rad=asin(R*f)
                    def obj(y):return score(R,f,np.sort(y))
                    err=[]
                    for start in [np.linspace(-rad,rad,k),np.sort(rng.uniform(-rad,rad,k))]:
                        z=minimize(obj,start,method='L-BFGS-B',bounds=[(-rad,rad)]*k,
                                   options={'ftol':1e-14,'gtol':1.e-10,'maxiter':300})
                        err.append(z.fun-C)
                    assert min(err)>-5e-8 and min(err)<1.e-6,(err,R,k,f)
                    un.append([R,k,f,*err])
    for eta in [1.,.98,.95,.9,.8,.7,.6,.51,.49,.4,.3,.2]:
        for k in [2,3,4,5,6,8,10,16,32,64,128,512,np.inf]:
            if k*eta<=1:continue
            if eta<.4 and k!=np.inf:continue
            if k==np.inf and eta<.4:continue
            R=efficiency(k=k,eta=eta)
            if k==np.inf:
                f,c,gap=cont_sol(R,eta)
            else:
                f,c,gap,X=solution(R,k,eta)
                if k<=8:
                    p,q=table(R,f,X)
                    for j,(x,u,v)in enumerate(zip(X,p,q)):
                        axes.append([eta,k,R,f,j,x,cos(x),-sin(x),u,v])
            assert abs(gap)<1.e-9,(k,eta,R,f,gap)
            peaks.append([eta,k,R,1-R,f,R*f,c,gap])
            if eta==1 and (k<=8 or k==np.inf):print(k,1-R,f,R*f,c)
    print('test totals',max(r[5]for r in out),max(abs(r[-1]-r[-2])for r in out),max(min(r[-2:])for r in un),min(min(r[-2:])for r in un))
    save('mixed','radius k f C Cinf err derivative numeric',out)
    save('continuous_angles','radius k f uniform random',un)
    save('noisy','eta k critical_radius noise f V C residual',peaks)
    save('noisy_axes','eta k R f j theta x z p q',axes)
if __name__=='__main__':run()
