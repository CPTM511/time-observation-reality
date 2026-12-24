"""Numerical search only. Continuous extremals tabulated between neighboring BAO data.
The independent outward certificate uses no scipy, NumPy, or helper from this program."""
from bao_data import read
import numpy as np, json, sys
from math import log,sqrt
from scipy.optimize import root, least_squares
from scipy.stats import chi2
from numpy.polynomial.legendre import leggauss
nodes,weights=[l/2 for l in leggauss(36)]
def piece(P,Q,c):
    tip=np.divide(c-P,Q-P,out=np.zeros_like(P),where=P!=Q)
    knot=np.where((tip>0)&(tip<1),tip,0.)
    head=np.where(P<c,knot,0.)
    return knot,head
def mass(t,P,Q,c):
    """Primitive int_0^t 1/max(c,s)^2. Handles constant and crossing."""
    A=P+(Q-P)*t
    H=P+A-2*c
    # If both are uncut, mean 1/P/A. If crossing at c, sum each side fraction.
    l=np.minimum(P,A);h=np.maximum(P,A)
    mid=(h-c)/np.where(h-l==0,1,h-l)
    return t*np.where(h<=c,c**-2,np.where(l>=c,1/np.maximum(l*h,1.e-12),
                   (1-mid)*c**-2+mid/np.maximum(h*c,1.e-12)))
def curve(z,M0,Y0,L,P,Q,E,coef=1):
    c=1/np.sqrt(E)
    knot,_=piece(P,Q,c)
    t=np.hstack((knot[:,None]*(nodes+.5),knot[:,None]+(1-knot[:,None])*(nodes+.5)))
    w=np.hstack((knot[:,None]*weights,(1-knot[:,None])*weights))
    H=(coef-mass(1,P,Q,c))*L
    start=Y0+np.r_[0,np.cumsum(H)]
    s=P[:,None]+(Q-P)[:,None]*t
    Y=start[:-1,None]+(coef*t-mass(t,P[:,None],Q[:,None],c))*L[:,None]
    frac=w*L[:,None]/np.maximum(Y,1.e-8)
    U=frac.sum(axis=1)
    F=(frac/np.maximum(s,c)).sum(axis=1)
    y=start/(1+z)**coef
    pred=np.c_[M0+np.r_[0,np.cumsum(L)],y].reshape(-1)
    return pred,U,F
def prices(y,L,P,Q):
    b=np.r_[P,0]-np.r_[0,Q]
    d=(Q-P)/L
    return np.c_[np.r_[0,d]-np.r_[d,0],b/y].reshape(-1)
class Fit:
    def __init__(self,source='raw',R=None,E=3,cut=None):
        z,y,V=read(source,cut=cut)
        self.s=source;self.z=z;self.m=len(z)-1
        self.U=np.diff(np.log1p(z))
        self.y=y; self.V=V
        self.sd=np.sqrt(V.diagonal())
        self.C=np.linalg.cholesky(V)
        self.R=np.sqrt(chi2.ppf(.95,len(y))) if R is None else R
        self.E=E
    def init(self):
        z=self.z
        r=1+z
        # Start with an approximately concordant distance curve
        y=29.5/np.sqrt(.70+.30*r**3)
        a=np.sqrt(self.U/(-np.diff(np.log(y))))
        L=np.diff(z)*(y[1:]+y[:-1])/2
        m=self.y[0]
        return np.r_[m,y[0],L,a,a,.01]
    def residual(self,a,report=False):
        L,P,Q=np.split(a[2:-1],3)
        pred,U,F=curve(self.z,a[0],a[1]*(1+self.z[0]),L,P,Q,self.E)
        cost=np.linalg.solve(self.C,pred-self.y)
        r=np.linalg.norm(cost)
        g=prices(pred[1::2],L,P,Q)
        normal=self.C.T@g
        n=np.linalg.norm(normal)
        if report:
            x0=np.log1p(self.z[0]);u=self.z[0];y=pred[1]
            return dict(source=self.s,z=self.z.tolist(),R=self.R,E=self.E,white=r,
                 prediction=pred.tolist(),normal=g.tolist(),scale=n/self.R,mean=self.y.tolist(),params=a.tolist(),
                 U=U.tolist(),F=F.tolist(),sumF=F.sum(),cost=cost.tolist(),
                 basic=np.sqrt(U.sum()*np.log(pred[1]/pred[-1])),
                 origin=[y*u,pred[0],y*(np.exp(self.E*x0)-np.exp(x0))/(self.E-1) if self.E!=1 else y*np.exp(x0)*x0])
        return np.r_[100*(U-self.U),cost*a[-1]/max(n,.003)-normal/max(n,.003),r-self.R]
    def fit(self,a=None):
        if a is None:a=self.init()
        result=root(self.residual,a,tol=2.e-11)
        if np.linalg.norm(result.fun)>1.e-8:
            result=least_squares(self.residual,a,ftol=5.e-15,xtol=5.e-15,gtol=5.e-15,max_nfev=400)
        err=np.linalg.norm(result.fun)
        if err>1.e-7:raise ValueError((err,result.x))
        return self.residual(result.x,True)
if __name__=='__main__':
    result=Fit().fit()
    print(json.dumps(result,indent=2))
