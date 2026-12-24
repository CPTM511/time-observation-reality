"""Fixed prospective two-axis tests with finite-sample optional-stopping control.
All settings below are predictions under alternatives. No real trials here.
Rounded fixed parameters in the reported design are deliberately portable."""
from pair_screen import save
import numpy as np
from math import sqrt,log,ceil
from scipy.optimize import minimize,minimize_scalar
from scipy.special import rel_entr
from scipy.stats import beta
A=log(10**6);B=log(10.)
def factors(x,delta):
    f,z,al,u,t,w=x
    a=1-u;c=1-1/u
    return np.array([1+w*(1-t)/al,1-w*(1+t)/al,
                     1+w*(2*a-1-delta+t)/(1-al),
                     1+w*(2*c-1-delta+t)/(1-al),
                     1+w*(t-1-delta)/(1-al)])
def prob(R,eta,x):
    f,z,al,u,t,w=x
    m=R*sqrt((1-f*f)*(1-z*z))
    v=R*f;p=eta*(1-v*z+m)/4;q=eta*(1-v*z-m)/4
    return np.array([al*(1+v)/2,al*(1-v)/2,(1-al)*p,(1-al)*q,(1-al)*(1-p-q)])
def value(R,eta,delta,x,tau):
    E=factors(x,delta);p=prob(R,eta,x)
    if min(E)<=0 or min(p)<-1.e-10:return -10
    # inverse non-asymptotic count
    return -log(p@(E**(-tau)))/(A*tau+B)
def calibrate(R,eta,delta,x):
    p=prob(R,eta,x);E=factors(x,delta)
    assert min(E)>0 and min(p)>0
    t=minimize_scalar(lambda t: -value(R,eta,delta,x,t),bounds=(0.,1.),method='bounded',
                      options={'xatol':1.e-10})
    g=p@np.log(E)
    f,z,al,u,t0,w=x
    score=1+delta+(p@E-1)/w
    if t.fun>=0 or g<=0:return score,g,None,None,None
    N=ceil(-1/t.fun)
    assert t.x*A+N*log(p@E**(-t.x))<=-B
    return score,g,t.x,N,ceil(A/g)
def plan(R,eta,delta):
    def obj(y):return -2000*value(R,eta,delta,y[:-1],y[-1])
    best=None
    f=R/(2*eta*(1-sqrt(1-R*R)));z=1/(2*eta)
    D=R*sqrt((1-f*f)*(1-z*z));a=1-R*f*z
    u0=max(.02,sqrt(max(0.,(a-D)/(a+D))))
    for f,z,al,u,t,w,tau in [[f,z,.4,u0,R*f,.001,.415],[.7,.5,.37,.27,.65,.025,.32],[.55,.5,.45,.13,.65,.009,.28],
                             [.73,.67,.28,.18,.71,.006,.24],[.71,.61,.29,.22,.69,.0008,.24]]:
        start=[f,z,al,u,t,w,tau]
        if min(factors(start[:-1],delta))<=0:continue
        res=minimize(obj,start,method='SLSQP',
                     constraints=[{'type':'ineq','fun':lambda y:factors(y[:-1],delta)-.0001}],
                     bounds=[(.02,.9999),(.01,.9999),(.02,.98),(.001,.99),(.01,.999),
                             (1.e-7,.45),(.002,.99)],options={'maxiter':300,'ftol':1e-12})
        if best is None or res.fun<best.fun:best=res
    x=np.round(best.x[:-1],5)
    assert x[-1]>0
    return x
SIMPLE=[1/sqrt(2),.5,.35,2-sqrt(3),2/3,.05]
def demo_plan():
    for r,h,d in [(1.,1.,0.),(.99,1.,0.),(.97,1.,0.),(.95,1.,0.),
                (.99,.9,0.),(.98,.9,.005),(.97,.9,.005),(.99,.8,.005),(.99,.7,.001)]:
        x=plan(r,h,d)
        print([r,h,d],x,calibrate(r,h,d,x))

# A valid test need not have the globally optimum parameters. Use the printed
# values rather than doing any parameter tuning on the experimental data.
protocols=[
    (1.,1.,0.,[.60601,.60335,.38089,.08856,.52052,.02913]),
    (.99,1.,0.,[.66416,.57518,.39597,.17031,.60510,.02329]),
    (.97,1.,0.,[.69282,.54043,.40077,.22682,.64633,.01262]),
    (.95,1.,0.,[.70461,.51010,.40239,.25920,.66308,.00320]),
    (.99,.9,0.,[.71660,.62109,.40034,.16936,.67624,.01744]),
    (.98,.9,.005,[.72618,.59338,.40092,.20106,.69300,.01025]),
    (.97,.9,.005,[.73439,.57301,.40195,.22560,.70390,.00478]),
    (.99,.8,.005,[.76819,.66629,.40230,.16814,.74582,.00948]),
    (.99,.7,.001,[.84045,.72916,.40758,.19208,.82917,.00285])]
def lower(p,al):
    # Explicit nearest restricted null candidate. Rounding does not affect
    # validity if the final probabilities give s_0+e_0 <= 1, t in [0,1].
    def null(y):
        b,u=y
        s=b/(1+u*u);e=s*u*u;t=1-s*(1-u)**2
        return np.array([al*(1+t)/2,al*(1-t)/2,(1-al)*s/2,(1-al)*e/2,(1-al)*(1-(s+e)/2)])
    best=minimize(lambda y:sum(rel_entr(p,null(y))),[.56,.18],
        bounds=[(.00001,1.),(.0001,.99999)],method='L-BFGS-B',options={'ftol':1.e-14,'gtol':1.e-11})
    b,u=np.round(best.x,8)
    assert 0<b<=1 and 0<u<1
    kl=sum(rel_entr(p,null((b,u))))
    target=.9*log(.9*1e6)+.1*log(.1/(1-1e-6))
    return b,u,kl,ceil(target/kl)
def run():
    rng=np.random.default_rng(679433)
    overview=[];vals=[];test=[];nums=50000
    for j,(r,h,d,x)in enumerate(protocols,1):
        score,g,tau,N,est=calibrate(r,h,d,x)
        f,z,al,u,t,w=x
        assert t<1 and w>0
        c=(1/u-u)/2;bias=(u+1/u)/2-1
        dev=d*(2+2*bias+d)/(2*c)
        assert abs(sqrt(1+c*c+2*c*dev)-bias-1-d)<1e-12
        p=prob(r,h,x);ev=factors(x,d)
        b,v,kl,m=lower(p,al)
        assert kl>=g-1e-11 and m<N
        overview.append([j,r,h,d,*x,score,dev,np.degrees(np.arcsin(dev)),g,tau,N,est,m,b,v,kl])
        for j2,(pv,ex)in enumerate(zip(p,ev)):
            vals.append([j,j2,pv,ex,log(ex)])
        empirical=[]
        for trials in [est,N]:
            sims=rng.multinomial(trials,p,size=nums)
            hit=int((sims@np.log(ev)>=A).sum())
            cf=beta.ppf(.025,hit,nums+1-hit)
            test.append([j,trials,nums,hit,hit/nums,cf])
            empirical.append(round(hit/nums,5))
        print(j,m,N,empirical,'deg',round(np.degrees(np.arcsin(dev)),5))
    save('trials','id R eta delta f z alpha u t w W dot degrees log_rate tau sufficient scale lower null_sum null_ratio KL',overview)
    save('factors','id outcome probability factor log_factor',vals)
    save('power','id N repeats hits fraction CP_lower',test)
if __name__=='__main__':
    import sys
    if '--tune' in sys.argv:demo_plan()
    run()
