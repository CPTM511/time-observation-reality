"""Prospective replication counts. Designs do not use new observations.
The witness margin is in units of the *sum* of unnormalised setting means."""
from pair_screen import save,data
from carriers import target
from math import log,sqrt,ceil
from scipy.optimize import minimize
import numpy as np
A=log(1.e6);B=log(10)
def optimise(p,X):
    assert min(p)>0 and abs(sum(p)-1)<1.e-10 and p@X>0 and min(X)<0
    bmax=-1/min(X)
    def fn(y):
        t,a=y
        return 1.e5*log(p@((1+bmax*a*X)**(-t)))/(B+A*t)
    w=min(.8,max(1e-5,p@X/(p@(X*X))/bmax/1.4))
    ans=minimize(fn,[.418,w],bounds=[(.01,.99),(1.e-8,.999)],method='L-BFGS-B',
                 options={'ftol':5e-14,'gtol':1.e-11})
    a,t=round(bmax*ans.x[1],8),round(ans.x[0],7)
    fac=1+a*X
    assert a>0 and t>0 and min(fac)>0
    logm=log(p@(fac**(-t)))
    N=ceil((B+t*A)/(-logm))
    assert N>0 and N*logm+t*A<=-B
    return [a,t,N,t*A+N*logm,p@np.log(fac),min(fac)]
def series(kind,r,margin):
    f=1/sqrt(2);z=1/sqrt(3)
    v,D,s,e=target(r,f,z)
    flagProb=np.array([s/2,e/2,1-(s+e)/2])
    flagScore=np.array([2*sqrt(6)-sqrt(3),-2*sqrt(6)-sqrt(3),sqrt(3)])
    if kind=='W':
        a,b,g=.40,.20,.40;lim=4
        baseline=[4/3,2/3,2.]
        P=np.r_[a*(1+v)/2,a*(1-v)/2,b*(1+D)/2,b*(1-D)/2,g*flagProb]
        X=np.r_[(np.array([2,-2])-baseline[0])/a,(np.array([1,-1])-baseline[1])/b,
                (flagScore-baseline[2])/g]-margin
    elif kind=='O80':
        lim=2*sqrt(2)-.2/(2*sqrt(2)+sqrt(7))
        a,g= .36,.64
        P=np.r_[a*(1+v)/2,a*(1-v)/2,g*flagProb]
        X=np.r_[(np.array([1,-1])-f)/a,(flagScore-lim+f)/g]-margin
    elif kind=='O95':
        lim=2*sqrt(2)-.05/(2*sqrt(2)+sqrt(7))
        a,g= .36,.64
        P=np.r_[a*(1+v)/2,a*(1-v)/2,g*flagProb]
        X=np.r_[(np.array([1,-1])-f)/a,(flagScore-lim+f)/g]-margin
    elif kind in ('current','inner'):
        # XY target positive and YX target negative for C=+, opposite for C=-.
        # ion realization uses fixed opposite sign convention, same score.
        a,g=2/3,1/3
        if kind=='current':
            P=np.r_[a*4612/6000,a*1388/6000,g*np.array([38,316,2149,497])/3000]
            U=np.array([4,1.25,.25,.8]);c=.25
        else:
            P=np.r_[a*(1+D)/2,a*(1-D)/2,
                    g*np.array([1-r,1+r+2*r*f,1+r-2*r*f,1-r])/4]
            U=np.array([4.,.125,.25,8.]);c=.375
        X=np.r_[3*(np.array([1,-1])/sqrt(2)-c),3*(2*c-U)]-margin
        lim=0.
    else:raise ValueError
    theo=(3*sqrt(2)*r if kind=='W' else 2*sqrt(2)*r)
    if kind.startswith('O')or kind=='W':assert abs(P@X-theo+lim+margin)<1.e-10
    return lim,P,X
def run():
    cases=[]
    for kind in ['W','O80','O95','current','inner']:
        vals={'W':[1,.995,.99,.98,.96,.95],'O80':[1,.999,.995,.99],
              'O95':[1.,.999,.998],'inner':[.99,.97,.95],'current':[1.]}[kind]
        for r in vals:
            for m in {'W':[0.,.01],'O80':[0.,.003],'O95':[0.,.001],'inner':[.02],'current':[0.,.02,.05]}[kind]:
                cases.append((kind,r,m))
    cols=[];raw=[];rng=np.random.default_rng(9187620);rep=20000
    for idx,(kind,r,m)in enumerate(cases):
        lim,p,X=series(kind,r,m)
        z=optimise(p,X);a,t,N=z[:3]
        fac=1+a*X
        est=(rng.multinomial(N,p,size=rep)@np.log(fac)>=A).mean()
        cols.append([idx,kind,r,m,lim,p@X,*z,rep,est])
        for j,(b,y,q) in enumerate(zip(p,X,fac)):
            raw.append([idx,j,b,y,q])
        if (r in [.99,.98,.95,1.]and m>0)or kind=='O95'and r==.999:
            print(idx,kind,r,m,N,est,a,t)
    save('replication','id design R allowance threshold gap stake tau N log_miss growth min_factor repeats simulated',cols)
    save('replication_factors','id outcome P score factor',raw)
if __name__=='__main__':run()
