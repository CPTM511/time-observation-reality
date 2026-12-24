"""Symmetry-averaged sign tests for N synchronized copies of a qutrit.
Energy spectrum (0,1,D). No experimental inputs."""
from atomic import write
import numpy as np
from math import pi,sqrt,exp
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.stats import binom

def pure3(D,N,p,checked=False):
    """Trace distance and a certificate for the *probability truncation* error.
    Unlike the distance formula, floating evaluation itself is not interval-certified."""
    a,b,c=p
    if N<D:return 0.,0.
    assert abs(sum(p)-1)<1.e-10 and min(p)>0
    q=b/(a+b)
    # 5.4*sqrt(N) gives Hoeffding tail < 1e-25 for each of H and conditional K.
    # Include all terms for N<=120. Tabulate only the relevant total-charge interval.
    def window(n,x):
        t=5.4*sqrt(n)
        return max(0,int(np.floor(x*n-t))),min(n,int(np.ceil(x*n+t)))
    lo,hi=window(N,c) if N>120 else (0,N)
    left=min(D*h+window(N-h,q)[0] for h in range(lo,hi+1)) if N>120 else 0
    right=max(D*h+window(N-h,q)[1] for h in range(lo,hi+1)) if N>120 else N*D
    t=np.zeros((2,right-left+1))
    hs=np.arange(lo,hi+1)
    prob=binom.pmf(hs,N,c)
    for z,h in zip(prob,hs):
        n=N-h
        l,r=window(n,q) if N>120 else (0,n)
        k=np.arange(l,r+1)
        arr=binom.pmf(k,n,q) if n else np.array([1.])
        t[h%2,D*h+l-left:D*h+r-left+1]+=z*arr
    err=0. if N<=120 else 4*sqrt(4*exp(-2*5.4**2))
    assert abs(t.sum()-1.)<2.e-10
    val=2*np.dot(np.sqrt(t[0]),np.sqrt(t[1]))
    return val,err

def folded(D,N,b):
    k=np.arange(N+1)
    a=np.bincount(k%(2*D),weights=binom.pmf(k,N,b),minlength=2*D)
    return 2*np.dot(np.sqrt(a[:D]),np.sqrt(a[D:]))

def shape(sd):
    if sd<=0.:return 0.
    t=2*np.arange(-int(9*sd+4),int(9*sd+4)+1,dtype=float)
    f=lambda x:np.sum(np.exp(-.5*((x-t)/sd)**2))/(sd*sqrt(2*pi))
    return 2*quad(lambda x:sqrt(f(x)*f(1.-x)),0.,1.,epsabs=5e-14,epsrel=1e-12)[0]

def target_curve(c,p0,p1):
    return shape(sqrt(c*p0*p1/(p0+p1)))

def grid():
    rows=[]
    for D in (3,6,12,24,48,96,144):
        for name,p in [('orthogonal',(.25,.25,.5)),('balanced',(1/3,)*3),
                       ('rare',(.5-.5/D,.5,.5/D))]:
            for c in (.25,.5,1.,2.,4.):
                N=round(D*D*c)
                v,eps=pure3(D,N,p)
                up=folded(D,N,p[1])
                maj=sqrt(max(0.,1.-(1.-4*p[1]*(1-p[1])*np.sin(pi/(2*D))**2)**N))
                assert v<=up+2e-10 and v<=maj+2e-10
                ans=target_curve(N/D**2,*p[:2]) if name!='rare' else shape(sqrt(N/D**2)/2)
                rows.append([D,N,name,*p,v,(1+v)/2,eps,up,maj,ans,v-ans])
        print('finished',D,'largest deviation at last 15 grid points',
              round(max(abs(r[-1])for r in rows[-15:]),7),flush=True)
    write('synch','D N family p0 p1 pD trace success trunc_bound folded_bound overlap_bound limit gap',rows)

def decision():
    rows=[];boundary=[]
    for name,p in [('orthogonal',(.25,.25,.5)),('balanced',(1/3,)*3),('rare',(.5,.5,0.))]:
        for y in [.6,.75,.9,.95,.99,.999]:
            c=brentq(lambda c:target_curve(c,*p[:2])-(2*y-1),.001,30.)
            boundary.append([name,y,c,sqrt(c*p[0]*p[1]/(p[0]+p[1]))])
        print(name,[(y,round(c,5))for _,y,c,_ in boundary[-6:]])
    write('asymptotic','family success N_over_D2 width',boundary)
    for D in (2,3,4,5,8,12,20,30,40,60):
        p=(.25,.25,.5)
        cache={}
        def score(n):
            if n not in cache:
                v,eps=pure3(D,n,p)
                cache[n]=((1+v)/2,eps/2)
            return cache[n]
        for y in (.75,.9,.95,.99):
            l,h=0,D
            while score(h)[0]<y-5e-14:h*=2
            while l+1<h:
                mid=(l+h)//2
                if score(mid)[0]<y-5e-14:l=mid
                else:h=mid
            before,after=score(l),score(h)
            assert after[0]-after[1]>y-1e-12 and before[0]+before[1]<y
            rows.append([D,y,h,h/(D*D),*before,*after])
        print('targets',D,[r[2]for r in rows[-4:]],flush=True)
    write("copy_thresholds",'D success first_N ratio previous previous_trunc actual actual_trunc',rows)

if __name__=='__main__':decision();grid()
