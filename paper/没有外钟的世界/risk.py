"""Checks for the contamination interval and exact finite-sample risk.
No experimental inputs."""
from parity import *
from scipy.stats import binom

def trial():
    rows=[]
    for n in (1,2,3,10,31,100,500):
        j=np.arange(n+1)
        a=np.sqrt(n)/2
        pred=(2*j-n)/(n+np.sqrt(n))
        targ=1/(1+np.sqrt(n))**2
        for p in [0.,.005,.1,.2,.45,.5,.72,.93,1.]:
            risk=binom.pmf(j,n,p)@((pred-2*p+1)**2)
            rows.append([n,p,risk,targ,abs(risk-targ)])
            assert abs(risk-targ)<1e-12
        bayes=(j+a-(n-j+a))/(n+2*a)
        assert np.max(abs(pred-bayes))<1e-14
    write("risk",'N p risk formula err',rows)

def shifted():
    rows=[]
    for m in range(1,5):
        n=m*2
        dim=1<<n
        a=(1<<m)-1;b=(dim-1)^a
        for tau in (0.,.01,.10,.20,.25,.35,.5):
            x=min(.5,2*tau)
            P=np.zeros((dim,dim),complex)
            P[a,a]=P[b,b]=P[0,0]=P[-1,-1]=.25
            W=np.zeros_like(P)
            W[a,b]=W[b,a]=x/2
            W[0,-1]=W[-1,0]=-x/2
            gap=0.
            for r in range(m):
                U=kron(*[np.linalg.eigh(X(t))[1]for t in [r*pi/m]*m+[0.]*m])
                gap=max(gap,np.max(abs(np.diag(U.conj().T@(2*W)@U))))
            plus,minus=P+W,P-W
            dev=np.linalg.norm(plus-diag_weight(plus,sample(n).sum(1)),ord='nuc')/2
            small=min(np.linalg.eigvalsh(a).min() for a in [plus,minus])
            assert dev<=tau+1e-12 and gap<1e-12 and small>=-1e-12
            rows.append([m,tau,x,dev,small,gap])
    write('interval','m tau minimax distance min_eig max_table_gap',rows)

if __name__=='__main__':trial();shifted()
