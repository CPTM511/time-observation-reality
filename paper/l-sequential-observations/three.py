"""Three dates, four contexts, binary projective measurements.
Matrix calculations use no probabilities taken from the photon experiment."""
import numpy as np
from itertools import product
from math import sqrt,cos,sin,acos,pi
from ledger import write,out
def pure(v):return np.outer(v,v.conj())
def real(M):
    assert np.max(abs(np.imag(M)))<2e-10
    return np.real(M)
def inner(v,w):return np.vdot(v,w).real
def TV(x,y):return abs(x-y).sum()/2
def meas(rho,Q):
    n=len(Q)
    I=np.eye(len(rho))
    p=np.zeros((2,)*n)
    for seq in product([0,1],repeat=n):
        t=rho
        for i,c in enumerate(seq):
            P=(I+(-1)**c*Q[i])/2
            t=P@t@P
        p[seq]=real(np.trace(t))
    assert np.min(p)>-1e-11 and abs(np.sum(p)-1)<1e-11
    return p
def corr(p):return p[0,0]+p[1,1]-p[0,1]-p[1,0]
def lower(K):
    if K<=1:return 0.
    if K>1.5+1e-10:raise ValueError
    h=(1-sqrt(max(0,3-2*K)))/2
    return (K-1+h*h)/2
def fixed(x,y,z):
    t=y-z
    return ((1+x)*t-sqrt(max(0,(1-x*x)*(2-2*x-t*t))))/4
def region(p):
    a=2*sqrt(max(p,0))
    return 1-2*a,1+2*a-2*a*a
def model(rho,Q):
    A,B,C=Q
    p12,p23,p13=[meas(rho,z)for z in [(A,B),(B,C),(A,C)]]
    p=meas(rho,Q)
    u23=p.sum(axis=0);u13=p.sum(axis=1)
    assert TV(p12,p.sum(axis=2))<1e-10
    alt=p[0,1,0]+p[1,0,1]
    x,y,z,y1,z1=[corr(w)for w in [p12,p23,p13,u23,u13]]
    K=x+y-z;J=x+y1-z1
    assert abs(J-1+4*alt)<1e-10
    lo,hi=region(alt)
    assert lo-1e-9<=K<=hi+1e-9
    D=TV(p23,u23)+TV(p13,u13)
    if K>1:
        # Polynomial residuals avoid subtracting square roots at a double root.
        h=y-z
        assert max(0,(1+x)*h-4*D)**2<=(1-x*x)*(2-2*x-h*h)+1.e-11
        assert 2*D+1e-11>=K-1+4*alt
        assert (K-1+8*alt)**2<=16*alt+1.e-11
    T=[A,B,C,C@B@A]
    G=np.array([[np.trace(rho@a.conj().T@b).real for b in T]for a in T])
    X=np.array([[1,x,z,2*y1-y],[x,1,y,2*z1-z],[z,y,1,x],[2*y1-y,2*z1-z,x,1]])
    assert np.max(abs(G-X))<1e-10 and min(np.linalg.eigvalsh(X))>-1e-9
    return [x,y,z,y1,z1,alt,K,D,lo,hi,lower(K)]
def unit(rng,d,real=False):
    g=rng.normal(size=d)
    if not real:g=g+1j*rng.normal(size=d)
    return g/np.linalg.norm(g)
def basis(rng,d,real=False):
    g=rng.normal(size=(d,d))
    if not real:g=g+1j*rng.normal(size=(d,d))
    return np.linalg.qr(g)[0]
def reflection(rng,d):
    k=rng.integers(1,d)
    W=basis(rng,d)[:,:k]
    return 2*W@W.conj().T-np.eye(d)
def axis(t):
    return np.array([[cos(t),sin(t)],[sin(t),-cos(t)]])
def qubits():
    rows=[]
    for q in np.linspace(0,2,81):
        t=acos(1-q)
        for sign in [-1,1]:
            r=model(np.eye(2)/2,[axis(0),axis(t),axis(t+sign*t)])
            assert abs(r[5]-q*q/4)<1e-10
            assert abs(r[6]-r[8+int(sign==1)])<1e-10
            if sign==1 and q<=.5:assert abs(r[7]-r[10])<1e-7
            rows.append([q,sign,*r])
    write("sharp","q sign "+names,rows)
def randoms():
    rng=np.random.default_rng(77713)
    rows=[]
    for d in [2,3,4,7,11,16]:
        for i in range(200):
            Q=[reflection(rng,d)for _ in range(3)]
            rho=pure(unit(rng,d))if i%2 else np.eye(d)/d
            rows.append([d,i,*model(rho,Q)])
    print('random tests K>1',sum(int(x[8]>1) for x in rows))
    write("direct","dimension index "+names,rows)
names="x y z y_all z_all p_alt K tv_total lower_K upper_K lower_D"
if __name__=='__main__':qubits();randoms()
