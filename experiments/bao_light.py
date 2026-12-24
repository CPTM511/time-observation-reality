"""Moments for gamma-ray propagation. No individual photons or source data are fit.
Scale nuisance left explicit. See plan_bao_extension.md.
"""
import numpy as np,json,sys
from bao_master import Manager
from bao_bounds import row,compact,pair
from scipy.optimize import brentq
from math import sqrt
from bao_data import read
from scipy.stats import chi2
def ranges():
    z,_,_=read()
    return {**{'z_%g'%v:(0.,float(v)) for v in [.151,.903,*z]},'span':(.51,2.33),
        **{'seg_%d'%i:(float(l),float(h)) for i,(l,h) in enumerate(zip(z,z[1:]),1)}}
def term(z):
    l,h=z
    return l,h
class Free:
    """Maximize a sum of single monotone contributions with cumulative distances free in the ellipsoid.
    Enumerate active nonnegative increment constraints in measurement space.
    """
    def __init__(self):
        z,y,V=read();self.z=z
        self.R=np.sqrt(np.ceil(chi2.ppf(.95,len(y))*1e9)*1.e-9)
        self.grid=list(zip([0,*z],z))
        assert np.min(y-self.R*np.sqrt(V.diagonal()))>0
        A=np.diff(np.vstack((np.zeros(len(z)),np.eye(len(z)))),axis=0)
        self.D=A@y[::2]
        self.V=A@V[::2,::2]@A.T
        self.faces=[]
        for mask in range(1<<len(z)):
            ii=[i for i in range(len(z)) if mask>>i&1]
            X=self.V[:,ii]@np.linalg.inv(self.V[np.ix_(ii,ii)])
            m=self.D-X@self.D[ii];B=self.V-X@self.V[ii]
            h=self.R**2-self.D[ii]@np.linalg.solve(self.V[np.ix_(ii,ii)],self.D[ii])
            if h>=0:self.faces.append((m,B,np.sqrt(h)))
        assert np.min(self.D)>0
    def calc(self,c,measure):
        candidates=[self.D@c]
        if measure:
            for m,B,h in self.faces:
                v=c@B@c
                d=m if v<=1.e-23 else m+(B@c)*h/np.sqrt(v)
                if min(d)>-1.e-9:candidates.append(c@d)
        return max(candidates)
    def cost(self,l,r,n,sign,ratio=0.,obs=True):
        c=[]
        for a,b in self.grid:
            x=max(a,l);y=min(b,r)
            if x>=y:c.append(0.);continue
            cap=max(sign*((1+x)**n-ratio),sign*((1+y)**n-ratio))
            if x!=a or y!=b:cap=max(cap,0.)
            c.append(cap)
        return self.calc(np.array(c),obs)
    def endpoints(self,l,r,n,obs=True,frac=False):
        if not frac:return [k*self.cost(l,r,n,k,0.,obs) for k in [-1,1]]
        if r<self.z[0]:return sorted([1.,(1+r)**n])
        return [brentq(lambda x:self.cost(l,r,n,k,x,obs),0.,(1+r)**max(n,0)+1) for k in [-1,1]]
def ratio(s,l,h,n,sign):
    # Dinkelbach with a final fixed-ratio support. Moment numerator and denominator
    # evaluated on the same feasible history with common scale calibration.
    D=(l,h,0,1.)
    r=(1+(l+h)*.5)**n
    for i in range(12):
        q=s.solve([(l,h,n,sign),(l,h,0,-r*sign)],tol=2.e-7)
        take=s.mixture(q['mixture'])
        _,_,m=s.obs(take,[D])
        _,_,x=s.obs(take,[(l,h,n,1.)])
        assert m>1 and abs(q['inner']-sign*(x-m*r))<1.e-9
        if abs(r-x/m)<2.e-8:break
        r=x/m
    assert abs(q['outer'])<5.e-6
    q['fraction_meta']=[x,m,x/m,r,i+1]
    return q
def cases(ab):
    s=Manager(ab)
    s.solve(tol=5.e-7)
    data=row(s);out={}
    for k,(l,h) in ranges().items():
        current={}
        for j in [-1,0,1,2]:
            n='L%d'%j
            runs=pair(s,l,h,j,tol=1.e-6)
            data[k+'_'+n]=runs
            current[n]=compact(runs)
            if j!=0 and k in ['z_0.151','z_0.903','span','z_2.33','z_0.51','z_0.934']:
                r=[ratio(s,l,h,j,sign) for sign in [-1,1]]
                data[k+'_'+n+'_normalized']=r
                current[n+'_normalized']=[t['fraction_meta'][2] for t in r]
        out[k]=current
        print(ab,k,'done',file=sys.stderr,flush=True)
    return data,out
def free():
    out={}
    m=Free()
    for k,(l,h) in ranges().items():
        out[k]={}
        for obs in [True,False]:
            tag='ellipsoid' if obs else 'centers'
            out[k][tag]={}
            for n in [-1,0,1,2]:
                out[k][tag]['L%d'%n]=m.endpoints(l,h,n,obs)
                if n!=0:out[k][tag]['L%d_normalized'%n]=m.endpoints(l,h,n,obs,True)
    return out
def main():
    out={'unbounded':free()};cert={}
    for key,ab in [('dec',(-2,1)),('slow',(-.5,1))]:
        cert[key],out[key]=cases(ab)
    with open('bao_light_cert.json','w') as f:json.dump(cert,f,separators=(',',':'))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
