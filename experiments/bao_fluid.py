"""Synthetic backgrounds inside a real covariance ball. Saturated sound-speed histories
with matching H, dH/du at the knots, and additional fixed path moments.
Independent interval verification in bao_fluid_proof.py.
"""
import numpy as np,json
from scipy.optimize import least_squares
from math import exp,expm1,log
from numpy.polynomial.legendre import leggauss
from bao_data import read
from bao_master import Manager
m=.21;cs=.08;S=28.5;r=3+3*cs
def osc(g,h):return np.expm1(g*h)/g
def plan(d):
    return [0] if d==1 else [-1+i for i in range(d)]
class Cell:
    def __init__(self,l,v,n=40):
        self.l=l;self.v=v;self.h=h=v-l
        self.P0=1-m+m*exp(r*l);self.X0=m*r*exp(r*l)
        self.P1=1-m+m*exp(r*v);self.X1=m*r*exp(r*v)
        x,w=leggauss(n)
        self.x=(1+x)*.5;self.w=w*.5
        nodes=h*self.x
        self.P=1-m+m*np.exp(r*(l+nodes))
        self.base=h*w*.5/np.sqrt(self.P)
        self.t=l+nodes
    def Y(self,k):return S*self.base@np.exp((k+1)*self.t)
    def evaluate(self,sw,start,d,all=False):
        nodes=self.h*np.r_[0,sw,1.]
        a=nodes[:-1];b=nodes[1:]
        y=(b-a)[:,None]*self.x
        g=np.array([start if i%2==0 else 9-start for i in range(len(a))])
        X=self.X0*np.exp(np.r_[0,np.cumsum(g*(b-a))])
        P=self.P0+np.r_[0,np.cumsum(X[:-1]*osc(g,b-a))]
        f=P[:-1,None]+X[:-1,None]*osc(g[:,None],y)
        x=self.l+a[:,None]+y
        W=self.w[None,:]*(b-a)[:,None]/np.sqrt(f)
        if all:
            return [S*(W*np.exp((i+1)*x)).sum() for i in [-1,0,1,2,3,4]]
        cuts=(g[:-1]-g[1:])*self.h
        logres=log(X[-1]/self.X1)
        resid=[logres,P[-1]-self.P1]
        Jac=[cuts,cuts*(P[-1]-P[1:-1])]
        # exponential moments in a bounded, less collinear basis
        L=1 if d==1 else 0
        ref=(np.exp(self.t-self.l)-1)/np.expm1(self.h)
        tar=(np.exp(x-self.l)-1)/np.expm1(self.h)
        for j in range(d):
            y0=self.base*np.exp(L*self.t)*ref**j
            yt=W*np.exp(L*x)*tar**j
            resid.append(yt.sum()-y0.sum())
            q=-.5*yt/f
            J=np.array([np.sum(q[i:]*(f[i:]-P[i])) for i in range(1,len(a))])
            Jac.append(J*cuts)
        scale=np.abs(np.asarray(Jac)).max(axis=1)
        # normalize with fixed scales below
        v=np.array([self.h,self.h**2*self.X0]+[self.h**3*self.X0/self.P0**1.5]*(d))
        return np.array(resid)/v,np.array(Jac)/v[:,None]
    def fit(self,d,start):
        p=d+2
        w=np.sin(np.pi*.5*np.arange(p+2)/(p+1))**2
        dx=np.diff(w)
        high=(np.arange(p+1)%2==int(start==3))
        dx[high]*=cs/dx[high].sum()
        dx[~high]*=(1-cs)/dx[~high].sum()
        ini=dx.cumsum()[:-1]
        def ev(v):return self.evaluate(v,start,d)
        q=least_squares(lambda v:ev(v)[0],ini,jac=lambda v:ev(v)[1],max_nfev=500,
           gtol=1.e-14,ftol=1.e-14,xtol=1.e-14,x_scale='jac')
        assert np.min(np.diff(np.r_[0,q.x,1]))>1.e-6 and abs(q.fun).max()<1.e-8,(q.x,q.fun)
        obs=self.evaluate(q.x,start,d,True)
        assert all(abs(obs[j+1]-self.Y(j))<1.e-10 for j in plan(d))
        return dict(start=start,nodes=q.x.tolist(),mom=obs,cost=np.linalg.norm(q.fun),cond=np.linalg.cond(q.jac))
def selection():
    from bao_background import curve,estimate
    from scipy.optimize import minimize_scalar
    z,y,V=read()
    table=[]
    for c in [.005,.02,.03,.05,.06,.07,.08,.1,.2,1/3]:
        def test(x):
            g,_=curve(z,lambda a:(1-x)*a**4+x*a**(1-3*c))
            return estimate(y,V,g)
        t=minimize_scalar(lambda x:test(x)[1],bounds=(.1,.4),method='bounded').x
        scale,chi2,_=test(t)
        table.append(dict(cs=c,m=t,S=scale,chi2=chi2))
    return table
def main():
    s=Manager()
    cells=[Cell(l,v) for l,v in zip([0,*s.u],s.u)]
    def ref(i):return [c.Y(i) for c in cells]
    measured=np.c_[np.cumsum(ref(0)),[S/c.P1**.5 for c in cells]].ravel()
    dist=np.linalg.norm(s.T@(measured-s.y))
    assert dist<s.default
    calc={'posthoc_scan':selection(),'m':m,'cs':cs,'S':S,'dist':dist,'chi2':dist*dist,'mean':measured.tolist(),
          'base':[ref(k) for k in [-1,0,1,2,3,4]]}
    for d in [1,2,3,4]:
        calc[d]=[[f.fit(d,a) for a in [3,6]] for f in cells]
    print(json.dumps(calc,indent=2))
if __name__=='__main__':main()
