"""Symmetric three-label dynamics implemented by a dissipative homogeneous clock.
The model and control search use no T26 data."""
import numpy as np
from scipy.linalg import expm
from bath_data import put
import math
def modes(N,lam,ratio=0,duration=1):
    forward=N/(1-ratio)
    backward=N*ratio/(1-ratio)
    D=-(forward+backward)*np.eye(N)
    i=np.arange(N-1)
    D[i,i+1]+=forward;D[i+1,i]+=backward
    D[N-1,0]+=forward*lam;D[0,N-1]+=backward*lam
    return expm(D*duration)
def numbers(N,p,m,n,ratio=0,duration=1):
    A=modes(N,m,ratio,duration);G=modes(N,n,ratio,duration)
    return p,p*A.mean(1).sum(),p*(A@A).mean(1).sum(),p*p+p*(1-p)*G.mean(1).sum()
def bound(p,a,b,w,t=.5):
    return a**(2-t)/b**(1-t)-p*p-(p-p*p)**(1-t)*max(0,w-p*p)**t
def transition(p,m,n):
    f=np.array([-1,0,1])
    g=abs(f)
    pi=np.array([p/2,1-p,p/2])
    J=np.ones((3,3))*pi[None,:]
    M=np.outer(f,f)*pi[None,:]/p
    D=np.outer(g-p,g-p)*pi[None,:]/(p*(1-p))
    return pi,J+m*M+n*D
def triple(N,p,m,n,ratio=0,duration=1):
    J=modes(N,1,ratio,duration)
    M=modes(N,m,ratio,duration)
    D=modes(N,n,ratio,duration)
    pi,P=transition(p,m,n)
    I=np.eye(3)
    A=transition(p,0,0)[1];B=transition(p,1,0)[1]-A;C=I-A-B
    T=np.kron(J,A)+np.kron(M,B)+np.kron(D,C)
    F=np.tile(pi/N,N)[:,None]*T
    assert T.min()>-1e-10 and P.min()>-1e-12 and np.max(abs(T.sum(1)-1))<1e-10
    assert abs(F.sum(1)-F.sum(0)).max()<1e-10
    X=np.tile(np.eye(3),(N,1))
    y=X.T@F
    q=np.einsum('ia,aj,ak->ijk',y,X,T@X)
    q/=q.sum()
    assert np.max(abs(q-q.transpose(2,1,0)))<1e-11
    return q
def moment(q):
    x=np.arange(-1,2)
    i,j,k=np.meshgrid(x,x,x,indexing='ij')
    return tuple(float(np.sum(v*q))for v in [abs(j),i*j,i*k,abs(i*j)])
if __name__=='__main__':
    p=.65
    for ratio in [.001,.01,.05,.15,.25,.50]:
        for N in [4,8,12,16,24,32,64,100]:
            vals=numbers(N,p,.65,.01,ratio)
            z=bound(*vals)
            print(ratio,N,round(z,4),round(max(bound(*vals,t)for t in np.linspace(.01,.99,99)),4),round(-N*math.log(ratio),1))

def generator(p=.65,m=.65,n=.01,N=24,rho=.02,fast=.02,slow=.02,freq=6,refresh=.001):
    pi,P=transition(p,m,n)
    pi0=np.r_[np.tile(pi*(1-fast-slow)/N,N),pi*fast,pi*slow]
    G=np.zeros((3*N+6,)*2)
    for i in range(N):
        for d in [1,-1]:
            j=(i+d)%N
            rate=N/(1-rho)*(rho if d==-1 else 1)
            G[3*i:3*i+3,3*j:3*j+3]=rate*(P if abs(j-i)==N-1 else np.eye(3))
    G[-6:-3,-6:-3]=pi[None,:]*freq
    G+=refresh*pi0[None,:]
    G-=np.diag(G.sum(1))
    assert abs(pi0@G).max()<1e-12 and abs(G.sum(1)).max()<1e-12
    return G,pi0,np.tile(np.eye(3),(N+2,1))
def model(period=1,**kw):
    G,pi,X=generator(**kw)
    N=len(G)//3-2
    Q=expm(G*period)
    y=Q@X
    V=X.T@(pi[:,None]*Q)
    q=np.einsum('ia,aj,ak->ijk',V,X,y)
    F=G*pi[:,None]
    parity=np.r_[np.arange(3*N).reshape(N,3)[::-1].ravel(),np.arange(3*N,3*N+6)]
    assert np.max(abs(F-F.T[np.ix_(parity,parity)]))<1e-12
    assert np.max(abs(q-q.transpose(2,1,0)))<1e-12
    j,k=np.where((F>0)&(F.T>0))
    ent=np.sum(F[j,k]*np.log(F[j,k]/F[k,j]))
    return q,ent
def metrics(q,t=.5):
    p,a,b,w=moment(q)
    gq=np.linalg.eigvalsh(q.swapaxes(0,1))
    z=np.array([-1,0,1]);g=np.abs(z)-p
    d=g@q.sum(1)@g
    return dict(mom=[p,a,b,w],gap=bound(p,a,b,w,t),eigen=gq,rho2=[a/p,b/p,(w-p*p)/(p-p*p),d/(p-p*p)])

