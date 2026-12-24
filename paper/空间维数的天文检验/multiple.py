"""Positive turn mixtures: exact interpolation, dual certificate,
and aliasing of the slope by the distribution of turn locations."""
from dimension import *
from scipy.integrate import quad
from scipy.linalg import null_space
from scipy.optimize import root
from math import cos,cosh,pi,sin
def known(t,n,r,drift):
    # columns are F values interleaved with center derivatives
    C=[np.ones(len(t)),t][:drift]
    for k in r:
        C.extend([height(t,n,k),-expit(n*(t-k))])
    return np.column_stack(C)
def dual(t,n,r,drift):
    M=known(t,n,r,drift)
    N=null_space(M.T)
    assert N.shape[1]==1
    v=N[:,0]
    R=np.unique(np.r_[np.linspace(-7,9,8001),r])
    u=v@height(t[:,None],n,R[None,:])
    v*=np.sign(np.sum(u))
    u=v@height(t[:,None],n,R[None,:])
    assert min(u)>-2.e-13 and np.max(np.abs(v@M))<2.e-13
    return v,u.min(),u.max(),np.linalg.cond(M)
def local(t,n,r,q,extra,R):
    weights=np.linspace(.4,.25,len(r))
    y=height(t[:,None],n,r[None,:])@weights
    def fun(x):
        u=x[q::2];p=x[q+1::2]
        g=x[0]if q else 0.
        c=x[1]if q==2 else 0.
        return g+c*t+height(t[:,None],n,p[None,:])@u+extra*height(t,n,R)-y
    def jac(x):
        u=x[q::2];p=x[q+1::2]
        M=known(t,n,p,q);M[:,q+1::2]*=u
        return M
    a=np.r_[np.zeros(q),np.column_stack([weights,r]).ravel()]
    z=root(fun,a,jac=jac,tol=1e-12)
    e=np.max(abs(fun(z.x)))
    assert e<1.e-10 and min(z.x[q::2])>0
    return [sum(weights),extra+sum(z.x[q::2]),max(abs(z.x-a)),e],z.x
def hinges(t,y,q,B):
    s=np.diff(y)/np.diff(t)
    assert min(np.diff(s))>0 and (q==2 or min(s)>0) and (q or y[0]>0)
    lim=s[-1]-(s[0]if q==2 else 0)
    assert B>lim
    k=t[1:-1];m=np.diff(s)
    if q==1:
        k=np.r_[t[0]-1,k];m=np.r_[s[0],m]
    if q==0:
        shift=y[0]/s[0]
        k=np.r_[t[0]-1.5*shift,t[0]-.5*shift,k]
        m=np.r_[s[0]/2,s[0]/2,m]
    k=np.r_[k,t[-1]+1];m=np.r_[m,B-lim]
    P=np.column_stack([np.ones_like(t),t])[:,:q]
    def transform(H):
        return np.block([[P,H],[np.zeros((1,q)),np.ones((1,len(k)))]])
    G=transform(np.maximum(0,t[:,None]-k[None,:]))
    z=np.linalg.solve(G,np.r_[y,B])
    assert np.max(abs(m-z[q:]))<1e-11
    for n in 2.**np.arange(0,24):
        F=height(t[:,None],n,k[None,:])
        A=transform(F)
        x=np.linalg.solve(A,np.r_[y,B])
        if min(x[q:])>0:break
    e=np.max(abs(A@x-np.r_[y,B]))
    assert e<2.e-10 and min(x[q:])>0
    return [lim,B,n,e,min(x[q:]),np.linalg.cond(A)],k,x
def integral_audit():
    rows=[]
    for n0,n1 in [(.5,1.),(1.,8.),(1.,1.01),(3.,12.)]:
        a=n0/n1
        # v = n0 u. At near-equal widths avoid subtraction in cosh+cos.
        def p(v):
            t=np.exp(-abs(v))
            return sin(pi*a)/(pi*a)*t/((1-t)**2+4*t*cos(pi*a/2)**2)
        def J(f):
            return quad(lambda v:(f(v/n0)+f(-v/n0))*p(v),0,np.inf,
                        epsabs=2.e-13,epsrel=2.e-13,limit=500)[0]
        norm=J(lambda u:1)
        for t in [-8.,-3.,-1.,0.,.1,.5,2.,4.,10.]:
            h=J(lambda u:height(t,n1,u))
            m=J(lambda u:expit(n1*(t-u)))
            rows.append([n0,n1,t,norm,h,m,abs(h-height(t,n0,0)),abs(m-expit(n0*t))])
    assert np.max(abs(np.array(rows)[:,3]-1))<1e-11
    assert np.amax(np.array(rows)[:,-2:])<1e-11
    save('width','broad sharp t integral height derivative err_height err_derivative',rows)
def run():
    samples=[];coefs=[];tests=[];alias=[];forms=[]
    for q in range(3):
        for m in [5,9,17]:
            t=np.linspace(-1.8,2.3,m)
            y=signal(t,.5,1.,.1)
            for B in [.51,1.,10.,10000.]:
                X,K,A=hinges(t,y,q,B)
                samples.append([q,m,*X])
                for i,(r,v)in enumerate(zip(K,A[q:])):
                    coefs.append([q,m,B,X[2],A[0]if q else 0,A[1]if q==2 else 0,i,r,v])
        for k in [1,2,3]:
            t=np.linspace(-2,2.5,2*k+q+1)**1
            r=np.linspace(-1,1.25,k)if k>1 else np.array([.1])
            n=1.6
            v,lo,hi,cond=dual(t,n,r,q)
            for i,(a,b)in enumerate(zip(t,v)):
                tests.append([q,k,n,i,a,b,lo,hi,cond])
            for extra in [20.,1.e6]:
                R=12.5+np.log(extra)/n
                Y,z=local(t[:-1],n,r,q,extra,R)
                alias.append([q,k,n,extra,R,*Y])
                for i in range(k):
                    forms.append([q,k,n,extra,R,z[0]if q else 0,z[1]if q==2 else 0,i,r[i],np.linspace(.4,.25,k)[i],z[q+2*i+1],z[q+2*i]])
    save('multiple','q locations lower total n error smallest_weight cond',samples)
    save('coefficients','q locations total n a c knot r mass',coefs)
    save('certificate','q K n index t coefficient grid_min grid_max condition',tests)
    save('extra','q K n added r old_total new_total change error',alias)
    save('adjust','q K n added remote a c knot r_old b_old r_new b_new',forms)
    print('errors',max(x[5]for x in samples),max(x[-1]for x in alias))
    integral_audit()
if __name__=='__main__':run()
