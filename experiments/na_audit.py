"""Independent optical and numerical cross-checks for eqs. (1)-(10)."""
import numpy as np
from na_model import *
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
from scipy.special import sici, spherical_jn
from scipy.constants import h,c,hbar,epsilon_0
def direct(n,offset,U,Z,N=1024):
    u=(np.arange(N)+.3)*2*np.pi/N
    return np.exp(-np.array(offset)[:,None]*.5 -np.array(Z)[:,None]*np.cos(u) + 1j*(np.array(U)[:,None]*np.sin(u)-n*u)).mean(axis=1)
def scalar_ingredients(m,v,p,ell,cl,opts):
    waist=opts.get('waist',PW)
    alpha=-opts.get('alpha',4.45)*4*pi*epsilon_0*1.e-30*m*1000/22.9897
    sig=section(m,opts.get("cross","script"))
    I=p*1.e-3/np.array(waist)*1.e6
    N=8*sig*266e-9/(np.sqrt(2*pi)*h*c*v)*I
    phase=np.sqrt(8/pi)*alpha*I[1]/(hbar*c*epsilon_0*v)
    LT=d**2/(h/(m*mm*v))
    r=pi*ell*L/LT
    return *N,phase*(r if cl else np.sin(r)),.5*N[1]*(1. if cl else np.cos(r))
def stationarity_test():
    random=np.random.default_rng(256627)
    m,v,_=grid()
    err=[]
    err_coeff=[]
    for cl in (True,False):
        for ell in range(7):
            i=random.integers(len(m),size=240)
            j=random.integers(len(powerset),size=240)
            for opts in ({},BRANCH):
                F,G,H,U,Z=np.array([scalar_ingredients(m[a],v[a],powerset[b],ell,cl,opts) for a,b in zip(i,j)]).T
                B0=direct(-ell,F,F*0,F/2)
                B1=direct(2*ell,G,U,Z)
                B2=direct(ell,H,H*0,H/2)
                emp=B0*B1*B2
                ana=signal(ell,m[i],v[i],classical=cl,**opts)[j,np.arange(len(i))]
                err.append(abs(ana-emp).max())
                err_coeff.append(abs(middle(ell,G,U,Z)-B1).max())
    assert np.max(err)<1.e-13 and np.max(err_coeff)<1.e-12
    return dict(n=4*7*len(i),absolute=max(err),maxB=max(err_coeff))
def singular():
    v=np.array([-1.,-1.+1e-13,0.,1.-1e-13,1.,1.+1e-13,-1.-1e-13,.6,12.])
    z=v*0+1.
    err=max(abs(middle(k,2*z,v,z)-direct(k*2,2*z,v,z)).max()for k in range(7))
    assert err<2.e-13
    m=np.array([170.]);s=np.array([158.])
    f,g,h,u,t=params(1,m,s)
    errors=[]
    for eps in [1.e-1,1.e-2,1.e-3,1.e-4]:
        arg=eps*pi*xi0(m,s)
        uc=u/np.sin(pi*xi0(m,s))
        a=middle(1,g,uc*arg,.5*g)
        b=middle(1,g,uc*np.sin(arg),.5*g*np.cos(arg))
        errors.append(np.max(abs(a-b)))
    return dict(continuation=err,cl_limit=errors)
def continuous(m,v,length,ell=1):
    R=(m*mm*3/(4*pi*density))**(1/3)
    ratio=R/(length*1.e-9)
    a=ell*h*L/(m*mm*v*d*length*1.e-9)
    def f(z):
        t=a*z
        si=sici(t)[0]
        A=1-si/t if t>1.e-4 else t*t/18-t**4/600
        return np.exp(-z*z*.5)*spherical_jn(1,ratio*z)**2*A
    ans=quad(f,0.,14.,epsabs=2.e-16,epsrel=2.e-12,points=np.linspace(0.,14.,max(3,int(1+2*a))),limit=2000)[0]
    return 2*np.sqrt(2/pi)*(3*m*mm/(ratio*const.m_e))**2*L/v*ans/1e15
def damping():
    m,v,_=grid()
    i=np.linspace(0,len(m)-1,35).round().astype(int)
    m,v=m[i],v[i]
    out={}
    for ell in (1,2):
        for ell0 in [1.,3.,5.,10.,20.,50.,100.,300.]:
            a=np.array([continuous(mi,vi,ell0,ell) for mi,vi in zip(m,v)])
            b=clock(ell,m,v,ell0)
            c=clock(ell,m,v,ell0,1201,10)
            out[f'{ell}_{ell0}']=[abs(a-b).max(),np.max(abs(b/a-1)),abs(a-c).max(),np.max(abs(c/a-1))]
            assert np.max(abs(c/a-1))<1.e-10
    return out
def quadcheck():
    base=grid(mode='integral',nv=157,inter=14)
    target=np.array([table(2,cl,base) for cl in (False,True)])
    def compare(law):
        w=np.array([table(2,cl,law) for cl in (False,True)])
        return dict(T=np.max(abs(w[:,0]-target[:,0])),signed_max=np.max(abs(2*w[:,1:]/w[:,:1]-2*target[:,1:]/target[:,:1]),axis=2))
    return {k:compare(grid(**a))for k,a in [('script',{}),('raw',dict(inter=1)),('mass40',dict(inter=40,nv=129)),('integral3',dict(inter=3,nv=21,mode='integral')),('integral6',dict(inter=6,nv=35,mode='integral')),('integral10',dict(inter=10,nv=49,mode='integral')),('integral12',dict(inter=12,nv=91,mode='integral')),('integral13',dict(inter=13,nv=127,mode='integral'))]}
if __name__=='__main__':emit(dict(angular=stationarity_test(),singular=singular(),damping=damping(),quad=quadcheck()))
