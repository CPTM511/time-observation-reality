"""Numerical challenge to the universal 4-level separation theorem, not the proof.
Generate nondegenerate Bloch tetrahedra, compute the four competing phase vectors
and an opposing balanced correlation matrix. Check the support bound using both
random dual matrices and the worst dual matrix for this *finite* set of contacts.
"""
from math import sqrt
import numpy as np
import json
from phase_family import E,sigma,c0,t0,nu,model,mcb
sig=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
tet=sig/sqrt(3)
def unit(x,ax=-1):
    return x/np.linalg.norm(x,axis=ax,keepdims=True)
def spins(X):
    # rows are <psi| for 2 by 2 spinors
    rho=(np.eye(2)+np.einsum('...j,jkl->...kl',X,sigma))*0.5
    return np.linalg.eigh(rho)[1][...,1].conj()
def slater(V):
    return np.linalg.svd(V,full_matrices=True)[0][:,2:]
def h(r,s):
    return (r.conj()@s@r).real
def e(s):
    return (s+np.sqrt(s*(s+1)))**2
def trial(x,rng):
    L=x.T@sig/4
    normal=sig@np.linalg.inv(L)/4
    p=np.linalg.norm(normal,axis=1)
    u=p.sum()-3
    su,lam,sv=np.linalg.svd(L)
    orth=su@sv
    Y=tet@orth.T
    d2=np.linalg.norm(x-Y)**2/4
    a=lam*sqrt(3)
    err=[abs(np.mean(np.sum(x*x,axis=1))-1),abs(d2-(np.sum(x.mean(0)**2)+np.sum((a-1)**2)/3))]
    assert u+2e-12>=np.sum(1/a)-3-2.e-11*max(1,u)>=1.5*d2-3.e-11*max(1,u)
    heights=unit(normal)
    t=np.sum(heights*x,axis=1);b=t-1/p
    s=(1+b)*p
    assert min(s)>0 and abs(s.sum()-2-u)<1e-9*(1+u)
    a=e(s);S=a.sum()
    V=spins(x);G=V@V.conj().T
    B=spins(Y);B*=np.exp(-1j*np.angle(np.sum(V.conj()*B,axis=1)))[:,None]
    H=2*E-B@B.conj().T if u<=9/8 else E
    M=spins(heights)
    target=(V@M.conj().T)*np.sqrt(2/(1+b))
    atoms=np.exp(1j*np.angle(target))
    err.append(np.max(abs(target-atoms-np.diag(np.diag(target-atoms)))))
    w=slater(V)
    z=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    Q=w@z@z.conj().T@w.conj().T
    Q/=np.trace(Q)
    direct=(atoms.conj().T@Q@atoms).real.diagonal()
    err.append(np.max(abs(direct-Q.real.diagonal()/a)))
    assert min(direct)<=1/S+1.e-10
    assert min(direct)<=(1-t0)*(np.trace(Q@H)).real+1.e-10
    # convex weights a_i/S remove unknown dual.  Every Q supported on w is tested.
    avg=(atoms*(a/S))@atoms.conj().T
    err.append(np.max(abs(w.conj().T@avg@w-np.eye(2)/S)))
    h_min=np.linalg.eigvalsh(w.conj().T@H@w)[0]
    assert h_min>0
    crit=1/(h_min*S)
    if u<=9/8:
        assert h_min>2*sqrt(1-2*max(0,u)/3)-1e-11
    assert crit<=1-t0+1.e-11
    # external criterion used only as an independent check at the universal radius
    rad=mcb((1-c0)*E+c0*G)
    assert rad>=-1.e-11
    assert S>=4*e(.5+u/4)-1e-10
    return np.array([max(err),1/S,crit,u,rad,min(direct),h_min,d2,np.linalg.cond(L)])
def main():
    rng=np.random.default_rng(272134)
    out={}
    for desc,params in [('regular',[0]),('whole_sphere',[1.]*3200),
              ('near_regular',np.geomspace(.00001,.35,2048)),('near_planar',np.geomspace(1.e-5,.3,1024)),
              ('latitude_family',np.linspace(-.995,.995,1001))]:
        pack=[]
        for p in params:
            if desc=='regular':x=tet
            elif desc=='near_regular':x=unit(tet+p*rng.normal(size=(4,3)))
            elif desc=='near_planar':
                angles=np.arange(4)*(np.pi/2)+rng.uniform(-.25,.25,4)
                x=unit(np.stack([np.cos(angles),np.sin(angles),p*np.array([1,-1,1,-1])],axis=1))
            elif desc=='latitude_family':
                ang=np.arange(3)*np.pi*2/3
                x=np.vstack([[0.,0.,1.],np.stack([np.cos(ang)*sqrt(1-p*p),np.sin(ang)*sqrt(1-p*p),p*np.ones(3)],axis=1)])
            else:x=unit(rng.normal(size=(4,3)))
            pack.append(trial(x,rng))
        a=np.array(pack);mx=np.max(a,axis=0)
        out[desc]=dict(n=len(params),identity_error=float(mx[0]),radial_loss_bound_max=float(mx[1]),
            support_loss_bound_max=float(mx[2]),min_u=float(min(a[:,3])),max_u=float(mx[3]),
            classical_radial_slack_min=float(min(a[:,4])),max_random_dual_loss=float(mx[5]),
            worst_L_condition=float(mx[8]))
    assert all(t["identity_error"]<1.e-7 for t in out.values())
    return dict(seed=272134,kind='synthetic stress test, dual slack varied without fitting',results=out)
if __name__=='__main__':print(json.dumps(main(),indent=2))
