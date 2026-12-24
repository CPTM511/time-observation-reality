"""Search for an extremal with independently conserved dust. No reliance on the resulting numbers until certification."""
from beam_fit import *
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from pathlib import Path
def start(m):
    f=Fit();r=f.fit()
    v=np.array(r['prediction'])
    L,P,Q=np.split(np.array(r['params'][2:-1]),3)
    return np.r_[v,P,(Q-P)/L,r['scale']]
d2,w2=leggauss(40)
def integ(y,m,a,b):
    r=(a+b)/2+(b-a)*d2/2
    x=(1+y**2*m*(r**3-a**3))**(-.5)
    return (b-a)*y/2*(w2@x),(b-a)/2*(w2@(x**3))
class Beam:
    def __init__(self,m,R=None,anchor=0.):
        self.f=Fit(R=R)
        self.m=m
        self.z=self.f.z;self.x=np.log1p(self.z)
        self.a=1+self.z[0]
        self.U=np.diff(self.x)
        self.anchor=anchor
    def first(self,y):
        F,d=integ(y,self.m,self.a,1.)
        return -F,-d
    def go(self,v,P,g,more=False):
        x=self.x;u=self.U
        n=len(u)
        b=np.zeros((4,n));b[0]=v[1:-1:2];b[1]=P
        def ode(t,s):
            y,p,M,F=s.reshape(4,-1)
            r=np.exp(x[:-1]+t*u)
            d=1.5*self.m*r**3*y**2
            w=1./p
            return (u*np.array([-y*(w**2+d),2*p*d+r*g*y,r*y,w])).reshape(-1)
        k=solve_ivp(ode,(0,1),b.reshape(-1),method='DOP853',rtol=1.5e-12,atol=1.e-14,
                dense_output=more)
        if more:
            return k
        if not k.success:raise ArithmeticError(k.message)
        return k.y[:,-1].reshape(4,-1)
    def value(self,a,full=False):
        v=a[:12];P=a[12:17];g=a[17:22];k=a[22]
        tau=0 if len(a)==23 else a[-1]
        Y,Q,lengths,F=self.go(v,P,g)
        h=np.c_[np.r_[0,g]-np.r_[g,0],(np.r_[P,0]-np.r_[0,Q])/v[1::2]].reshape(-1)
        L,d=self.first(v[1])
        h[:2]+=tau*np.array([1,-d])
        f=self.f
        u=np.linalg.solve(f.C,v-f.y);r=np.linalg.norm(u)
        if full:
            out=dict(m=self.m,R=f.R,white=r,tau=tau,anchor=self.anchor,parameters=a.tolist(),points=v.tolist(),
                 U=self.U.tolist(),P=P.tolist(),Q=Q.tolist(),F=F.tolist(),sumF=sum(F),price=g.tolist(),scale=k,
                 start_margin=v[0]-L,h=h.tolist(),cov=f.V.tolist(),mean=f.y.tolist(),z=f.z.tolist())
            tt=np.linspace(0,1,161)
            r=np.exp(self.x[:-1,None]+self.U[:,None]*tt)
            y,p,_,_=self.go(v,P,g,True).sol(tt).reshape(4,5,-1)
            d=1.5*self.m*r**3*y**2
            spr=2*p*d+r*y*g[:,None]
            out.update(smin=p.min(),smax=p.max(),dmin=d.min(),dmax=d.max(),
               spmin=spr.min(axis=1).tolist(),potmin=(3-2*d-p**-2).min(),emax=(p**-2+d).max(),
               start_fraction=self.m*self.a**3*v[1]**2)
            return out
        return np.r_[Y-v[3::2],lengths-np.diff(v[::2]),(h@f.C-u*k)/k,r-f.R,
                     []if len(a)==23 else [v[0]-L-self.anchor]]
    def trial(self,a):
        sol=root(self.value,a,tol=1.e-10)
        if np.linalg.norm(sol.fun)>1.e-8:
            a=least_squares(self.value,a,xtol=1.e-14,max_nfev=600)
            if np.linalg.norm(a.fun)>1.e-7:raise ValueError(str(a))
            return a.x
        return sol.x
def loop(steps,margin=0.,dr=0.):
    a=start(0)
    models=[]
    for j in steps:
        t=Beam(j/1.e6,Fit().R-dr,margin)
        a=t.trial(a)
        if len(a)==23 and t.first(a[1])[0]+margin>a[0]:
            a=t.trial(np.r_[a,.02])
        v=t.value(a,True)
        if v['tau']<0:raise ValueError(v)
        models.append(v)
    return models
def table():
    rows=loop(list(range(0,351,10))+[352,354,356,358,360],2.e-9,2.e-9)
    return [v for v in rows if round(v['m']*1.e6)in [0,100,150,200,250,300,320,330,340,350,360]]
if __name__=='__main__':print(json.dumps(table(),indent=2))
