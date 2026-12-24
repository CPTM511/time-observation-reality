"""Probe choices, finite tests, constructive hard alternative, and classical countermodel."""
from math import pi,log,ceil
from scipy.stats import binom
from ledger import write
from ruler import grid,ops
import numpy as np

def pair(x):
    # columns b=+,match; b=+,flip; b=-,match; b=-,flip
    return np.stack([(1+x)*x*x,(1+x)*(1-x*x),
                    (1-x)*x*x,(1-x)*(1-x*x)],axis=-1)/2
def direct(L):
    B,C=ops(L);n=len(L);I=np.eye(n)
    p=[]
    for b in [1,-1]:
        for c in [b,-b]:
            P=(I+b*B)/2;Q=(I+c*C)/2
            p.append(np.diag(P@Q@P))
    ans=np.transpose(p)
    assert np.max(abs(ans-pair(L)))<1.e-11
    assert np.max(abs(B.diagonal()-C.diagonal()))<1.e-11
    return ans
def difficult(d):
    m=(d-2)//2
    assert m>=1
    delta=pi/(2*m)
    r=np.sin(delta*np.arange(m+1))**2
    L=np.r_[-r[::-1],r]
    s=grid(2*d)
    high=np.searchsorted(L,s)
    low=high-1
    a,b=L[low],L[high]
    v=(s-a)*(b-s)
    assert np.max(v-delta**2*np.minimum(abs(s),1-abs(s)))<1.e-12
    f=(b-s)/(b-a)
    assert max(abs(f*a+(1-f)*b-s))<1.e-12
    if d<=32:R=direct(L);P=direct(s)
    else:R=pair(L);P=pair(s)
    Q=f[:,None]*R[low]+(1-f)[:,None]*R[high]
    assert np.max(abs(P[:,:2].sum(axis=1)-Q[:,:2].sum(axis=1)))<1.e-11
    X=((Q-P)**2/P).sum(axis=1)
    exact=v**2*(1-s*s+(a+b)**2)/(s*s*(1-s*s)**2)
    assert np.max(abs(X-exact))<1.e-10
    t=(Q-P)/P
    # Remove the sum of the linear deviations analytically.
    f=np.where(abs(t)<1e-3,t*t*(.5-t/6+t*t/12-t**3/20+t**4/30),
               (1+t)*np.log1p(np.maximum(-1+1e-15,t))-t)
    KL=(P*f).sum(axis=1)
    assert np.max(KL-X)<1.e-10 and np.max(X)<20*delta**4
    return [d,len(L),s[np.argmax(KL)],KL.max(),X.max(),KL.max()*d**4,X.max()*d**4,20*delta**4,
            (.95*log(.95/.05)+.05*log(.05/.95))/max(KL)]
def thresholds():
    rows=[]
    for d in (2,3,4,5,6,8,10,12,16,20,32):
        p1=7/9-1/(36*d*d);p0=p1-1/(12*d*d)
        # use a simple, round sufficient sample size. No claim of minimality.
        for alpha,beta in [(.05,.05),(.01,.05)]:
            n1=ceil(288*d**4*log(1/min(alpha,beta)))
            n=100
            while True:
                k=int(binom.isf(alpha,n,p0))+1
                err=binom.sf(k-1,n,p0)
                power=binom.sf(k-1,n,p1)
                if err<=alpha and power>=1-beta:break
                n+=max(100,ceil(n*.12/100)*100)
            assert n<n1
            rows.append([d,p0,p1,alpha,beta,n1,n,k,err,power,n/d**4])
    write('tests','d low high alpha beta hoeffding trials critical size power relative',rows)
def random_choice():
    rows=[]
    for d in range(2,20):
        s=grid(2*d)
        for dim in (d,2*d):
            j=np.arange(2*d)//(2*d//dim)
            L=grid(dim)
            B,C=ops(L)
            s1=B.diagonal()[j];s2=C.diagonal()[j]
            corr=np.diag((B@C+C@B)/2)[j]
            # s uniform, context independent .4,.4,.2, keep first two with prob |s| and third always.
            valid=np.mean(.2+.8*abs(s))
            score=(.4*np.mean(s*(s1+s2))-.2*np.mean(corr))/valid
            win=(1+score)/2
            assert abs(valid-.6)<1.e-12
            assert abs(win-(7/9-1/((9 if dim==d else 36)*d*d)))<1.e-11
            # Alternative design uses ALL trials. Replace rejected rounds privately by a coin.
            other=.5+.6*(win-.5)
            rows.append([d,dim,valid,win,other])
    write("game","d dim retained win all_trials",rows)
def classical():
    rows=[]
    for d in [2,3,4,5,8,16,32]:
        s=grid(2*d)
        M=pair(s)
        assert np.linalg.matrix_rank(M)==4
        # The classical four states carry first sign b and second sign c.
        # Both instruments report a state's first sign, then make the second sign first.
        l=np.array([[1,1],[1,-1],[-1,-1],[-1,1]],int)
        f=np.zeros_like(M)
        T=np.zeros((4,4))
        for i,(b,c)in enumerate(l):
            j=0 if c==1 else 2
            T[i,j]=1
            for k in range(4):
                h=l[k][0]
                f[:,2*int(b<0)+int(b!=h)]+=M[:,i]*T[i,k]
        assert np.max(abs(f-M))<1.e-12
        assert np.max(abs(M@l[:,0]-s))<1.e-12
        rows.append([d,len(s),np.linalg.matrix_rank(M),np.max(abs(f-M)),np.max(abs(M@l[:,0]-s))])
    write('four_classical','d labels rank joint_error single_error',rows)
if __name__=='__main__':
    thresholds();random_choice();classical()
    rows=[difficult(d)for d in (4,5,6,8,10,11,16,32,64,128,256,512,1024,2048,4096)]
    write('hard','d used label max_KL max_chi2 scaled_KL scaled_chi2 analytic_bound n_lower',rows)
