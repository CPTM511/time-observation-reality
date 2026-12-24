"""Check what survives when the phase token is part of a binary trial.
A second assembly by integration over a finite set of phase origins.
"""
import numpy as np
from clock import ref, harm, rate, save
def make(th,phi,r,rev,p=.9,c=.27):
    h=th+phi
    a=np.array([[p,c*np.exp(-1j*h)],[c*np.exp(1j*h),1-p]])
    token=r*np.exp(1j*phi*np.arange(len(r)))
    return np.kron(np.outer(token,token.conj()),np.kron(a,a.conj()if rev else a))
def avg(th,r,rev):
    n=2*len(r)+9
    return sum(make(th,2*np.pi*k/n,r,rev)for k in range(n))/n
def risk(r):
    out=[]
    for rev in [0,1]:
        a=avg(0,r,rev)
        b=avg(2*np.pi/3,r,rev)
        out.append(.5+.25*abs(np.linalg.eigvalsh(a-b)).sum())
    return out
def decay(tau,m,r):
    c=.27;p=.9
    A,B=harm(r,1),harm(r,2)
    eps=np.arange(len(r))
    damping=np.exp(-tau*(eps[:,None]-eps[None,:])**2)
    # Compute exact covariant measurement statistics through finite phase averaging
    probs=[]
    for rev in (0,1):
        w=[p,1-p] if rev else [1,1]
        w=np.array(w)/np.linalg.norm(w)
        mat=np.array([w,[1,0],[0,1],w])
        base=np.kron(np.ones_like(damping),mat@mat.T)/m
        ind=np.repeat(eps,4)+np.tile([0,1,1,2],len(r))
        E=base*(ind[:,None]==ind[None,:])
        rho=avg(0,r,rev)*np.kron(damping,np.ones((4,4)))
        if rev:
            X=np.kron(np.eye(2*len(r)),np.array([[0,1],[1,0]]))
            rho=X@rho@X
        val=np.vdot(E,rho).real
        assert abs(rate(m,p,c,A*np.exp(-tau),B*np.exp(-4*tau),rev)-val)<5e-13
        probs.append(val)
    return probs
if __name__=='__main__':
    pairs=[];noise=[]
    for D in range(1,13):
        r=ref(D)
        a,b=risk(r);pairs.append([D,a,b,b-a])
        for m in [3,4,7]:
            for t in (0,.03,.3,1,3,10):
                u,v=decay(t,m,r);noise.append([D,m,t,u,v,v-u])
    save('paired_finite','dimension same mirrored difference',pairs)
    save('storage','dimension ticks gamma_times_delay same mirrored difference',noise)
    print(pairs[4],noise[6],noise[4*18+6])
