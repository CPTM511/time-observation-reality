"""Flat dust plus Lambda. Profile the unknown scale over a common ellipsoid.
Numerical 1D search for all target moments and independent certified bracket for the main span.
"""
import numpy as np,json
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize_scalar,brentq
from functools import lru_cache
from math import sqrt
from bao_master import Manager
from bao_light import ranges
class Flat:
    def __init__(self,n):
        S=Manager()
        self.s=S
        self.grid=sorted(set(S.z)|{.151,.903})
        a,b=np.array([0]+self.grid[:-1]),np.array(self.grid)
        x,w=leggauss(n)
        p=(a+b)[:,None]/2+(b-a)[:,None]*x/2
        self.x=(1+p)**3-1
        self.weight=(b-a)[None,:,None]*w/2*np.array([(1+p)**k for k in [-1,0,1,2]])
        self.obs=[self.grid.index(l) for l in S.z]
        self.run=ranges()
        self.targets={k:(self.grid.index(v)+1,self.grid.index(u)+1 if u else 0) for k,(u,v) in self.run.items()}
        self.cut=S.default**2
    @lru_cache(None)
    def profile(self,m):
        g=(self.weight/np.sqrt(1+m*self.x)).sum(axis=-1)
        cum=np.c_[np.zeros(4),np.cumsum(g,axis=1)]
        G=np.c_[cum[1,1:][self.obs],(1+m*((1+self.s.z)**3-1))**(-.5)].ravel()
        h=self.s.T@G
        b=self.s.b
        t=(h@b)/(h@h)
        chi2=np.linalg.norm(b-h*t)**2
        d=sqrt(max(0,self.cut-chi2)/(h@h))
        l={k:cum[:,i]-cum[:,j] for k,(i,j) in self.targets.items()}
        return t,d,chi2,l
    def solve(self):
        h=lambda m:self.profile(m)[2]-self.cut
        best=minimize_scalar(h,method='bounded',bounds=(0.,1.),options={'xatol':1.e-14}).x
        l=brentq(h,0,best,xtol=1.e-14)
        r=brentq(h,best,1,xtol=1.e-14)
        test=np.linspace(0,1,1001)
        d=np.array([h(m) for m in test]);i=np.argmin(d)
        assert np.all(np.diff(d[:i+1])<0) and np.all(np.diff(d[i:])>0)
        out=dict(best=best,chi2=h(best)+self.cut,margin=[l,r])
        for name in self.targets:
            res={}
            for j in [-1,0,1,2]:
                k=j+1;key='L%d'%j
                def numer(m):
                    t,d,_,mom=self.profile(m)
                    return (t+sign*d)*mom[name][k]
                def ratio(m):
                    v=self.profile(m)[3][name]
                    return v[k]/v[1]
                def bound(sign):
                    q=minimize_scalar(lambda m:-sign*numer(m),bounds=(l,r),method='bounded',options={'xatol':1.e-14})
                    m=max([l,r,q.x],key=lambda x:sign*numer(x))
                    t,d,chi,_=self.profile(m)
                    return [numer(m),m,t+sign*d,chi]
                q=[]
                for sign in [-1,1]:q.append(bound(sign))
                res[key]=q
                res[key+'_normalized']=sorted([ratio(l),ratio(r)])
                res[key+'_best']=self.profile(best)[0]*self.profile(best)[3][name][k]
                res[key+'_ref']=ratio(.315)
                if j>0:
                    res[key+'_energy_normalized']=[(v/ratio(.315))**(1/j) for v in res[key+'_normalized']]
            out[name]=res
        return out
def main():
    f=Flat(40);a=f.solve()
    g=Flat(22);b=g.solve()
    maxerr=0.
    for k in ranges():
        for j in [-1,0,1,2]:
            key='L%d'%j
            e=np.max(np.abs(np.array(a[k][key])[:,0]-np.array(b[k][key])[:,0]))
            maxerr=max(maxerr,e)
    a['tworule_max_delta']=maxerr
    assert maxerr<1.e-7
    print(json.dumps(a,indent=2))
if __name__=='__main__':main()
