"""Conditional witnesses: cyclic ratios, Choi-type inequalities and controlled mixing."""
from orientation import *

def gap(pop,z,a,w):
    d=len(a)
    nxt=np.roll(np.arange(d),-1)
    order=np.arange(d)
    val=z/a[:,None]/a.conj()[None,:]
    return np.sum(w*pop[order,nxt]/abs(a[nxt])**2)+(d-1)*np.trace(val).real-val.sum().real

def checks():
    rows=[];rg=np.random.default_rng(57191)
    for d in range(2,12):
        for j in range(50):
            k=int(rg.integers(1,20))
            X=rg.normal(size=(k,d))+1j*rg.normal(size=(k,d))
            Y=rg.normal(size=(k,d))+1j*rg.normal(size=(k,d))
            P=(abs(X)**2).T@(abs(Y)**2)
            Z=(X*Y).T@(X*Y).conj()
            Z/=P.sum();P/=P.sum()
            w=P[np.arange(d),np.roll(np.arange(d),-1)]
            w=np.exp(np.mean(np.log(w)))/w
            a=np.ones(d)
            t=gap(P,Z,a,w)
            v=rg.normal(size=d)+1j*rg.normal(size=d)
            u=gap(P,Z,v,w)
            assert min(t,u)>-1.e-11
            rows.append([d,j,k,t,u])
    write('cycle_witness','d case products witness tuned',rows)

def noisy():
    rows=[]
    for j in range(18):
        eta=j/17
        # P_ij=(5-alpha)/21 along cycle, i.e. inverse orientation to orientation.py.
        tau=4.
        P=np.array([[2.,5.-tau,tau],[tau,2.,5.-tau],[5.-tau,tau,2.]])/21
        Z=np.full((3,3),2./21)
        Z=Z*(1-eta)+eta*np.eye(3)/9
        P=P*(1-eta)+eta/9
        M=opposite(P,Z)
        pt=pc(M,3)
        g=gap(P,Z,np.ones(3),np.ones(3))
        assert abs(g-((eta-1)/7+2*eta/3))<1e-12
        assert min(np.linalg.eigvalsh(M))>-1e-12 and min(np.linalg.eigvalsh(pt))>-1e-12
        rows.append([j,eta,g,min(np.linalg.eigvalsh(pt))])
    write("cycle_white","numerator noise witness minPT",rows)
if __name__=='__main__':checks();noisy()
