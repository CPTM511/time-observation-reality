"""Four equally spaced levels, two controlled time intervals. Synthetic only.
Checks: full path matrices, phase mixture by an explicit signed permutation
orbit, consistency with the scalar criterion in McBee (T61 eq. 2).
The proofs in the appendix do not rely on that general criterion.
"""
import numpy as np
import json,itertools
from math import pi,sqrt
from scipy.optimize import brentq
I=np.eye(2);X=I[::-1];Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.])
sigma=np.stack([X,Y,Z]);E=np.eye(4)
c0=sqrt(3)/2;t0=(1+c0)/2
nu=np.array([1.,-1.,1.])/sqrt(3)
bloch=np.array([sqrt(2/3),0,1/sqrt(3)])
def L(a,b,c,sign=1):
    return np.array([[0,a,b,c],[-a,0,-sign*c,sign*b],[-b,sign*c,0,-sign*a],[-c,-sign*b,sign*a,0]])
twirl=np.stack([E]+[L(*x,sign=-1) for x in np.eye(3)])
def project(G):
    return np.array([np.trace(L(*x).T@G).imag/4 for x in np.eye(3)])
def qfun(x,y,z):return np.array([(x-y)/sqrt(2),-z,(x+y)/sqrt(2)])
def model(q):return E+1j*L(*q)
def unit(A,angle):return np.cos(angle)*I-1j*np.sin(angle)*A
def windows(r,a=pi/4,b=pi/2,ang=pi/2,levels=(0,1,2,3)):
    # rotation angle a or b times level, half of the relative path phase
    B=np.sin(ang)*X+np.cos(ang)*Z
    U=np.array([unit(B,b*k)@unit(Z,a*k) for k in levels])
    rho=(I+np.einsum('k,kij->ij',r,sigma))/2
    return np.einsum('ijk,kl,mjl->im',U,rho,U.conj())
def gtest(q):return q@q+2*abs(np.prod(q))-1
def visibility(q):
    if gtest(q)<=1e-15:return 1.
    return brentq(lambda v:gtest(v*q),0,1,xtol=1e-15)
def atom(weights):
    w=np.array(weights)
    return np.exp(1j*np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])@w/2)
def boundary(q):
    # q must be on the boundary. a_i=(A^2,C^2,B^2).
    assert abs(gtest(q))<1e-11
    w=q[[0,2,1]];a=w**2;u=abs(np.prod(q))
    if np.count_nonzero(a)==1:
        ts=a
    else:
        # stable positive sum in each denominator also near an axis
        ts=(a+u)/(a+np.roll(a,1)+2*u)
    assert np.max(np.abs(ts*(1-np.roll(ts,-1))-a))<1.e-11
    z,y,x=np.arcsin(np.clip(np.sign(w)*np.sqrt(ts),-1,1))
    # exactly zero w may still require t nonzero (only at a coordinate pole)
    result=atom([x,y,z])
    return twirl@result
def witness_decomposition(q):
    # radial point 0<=f<=1; include an explicit orthogonal phase frame
    f=np.linalg.norm(q)
    if f>1.e-30:
        k=q/f;v=visibility(k);f=f/v;zz=boundary(v*k)
    else:zz=twirl@np.ones(4)
    assert f<=1+2e-12
    x=np.vstack([zz,np.exp(2j*pi*np.outer(range(4),range(4))/4)])
    return x,np.repeat([f/4,(1-f)/4],4)
def mcb(G):
    # nonnegative slack is the proposed classical set, for PSD diag=1
    d=[];vol=0.
    for l in range(4):
        i,j,k=t=[m for m in range(4) if m!=l]
        d.append(np.linalg.det(G[np.ix_(t,t)]).real)
        vol+=(-1)**l*(G[i,j]*G[j,k]*G[k,i]).imag
    d=np.array(d)
    assert min(d)>-4.e-12
    return d.sum()**2-2*d@d+8*sqrt(np.prod(np.maximum(0,d)))-4*vol**2
def recons(x,w):return (x.T*w)@x.conj()
def main():
    rng=np.random.default_rng(492611)
    worst=dict(gate=0.,classical=0.,twirl=0.,mcb=0.,phase=0.,path_time=0.)
    def measure(key,delta,tol=1.e-10):
        worst[key]=max(worst[key],float(np.max(np.abs(delta))))
        assert worst[key]<tol,(key,worst[key])
    for r in np.vstack([np.eye(3),-np.eye(3),bloch,np.zeros(3),rng.normal(size=(1200,3))]):
        r=r/max(1,np.linalg.norm(r));q=qfun(*r);G=windows(r)
        measure('gate',G-model(q))
        Q=project(G);measure('gate',Q-q)
        measure('gate',L(*q)@L(*q)+(q@q)*E)
        for v in [1.,rng.random(),visibility(q)]:
            A=model(v*q)
            slack=(1-v*v*q@q)**2-4*v**6*np.prod(q)**2
            measure('mcb',mcb(A)-16*slack)
            if gtest(v*q)<=1e-13:
                x,w=witness_decomposition(v*q)
                measure('classical',recons(x,w)-A)
                measure('classical',np.abs(x)-1.)
                assert min(w)>-1.e-11
        x,y,z=rng.uniform(-4,4,size=3)
        u=atom([x,y,z]);V=np.outer(u,u.conj())
        u0=np.array([np.sin(z)*np.cos(y),np.sin(x)*np.cos(z),np.sin(y)*np.cos(x)])
        measure('phase',project(V)-u0)
        measure('twirl',recons(twirl@u,np.ones(4)/4)-model(u0))
        assert gtest(u0)<2.e-12
        # Paths themselves are always a mixture when only populations remain.
        p=(1+r[2])/2
        hist=np.array([np.exp(-1j*np.arange(4)*(a*pi/4+b*pi/2)) for a,b in itertools.product([1,-1],repeat=2)])
        measure('path_time',recons(hist,[p/2,p/2,(1-p)/2,(1-p)/2])-windows([0,0,r[2]]))
    pro=(E+1j*L(*nu))/2
    assert np.allclose(pro@pro,pro)
    phase,w=witness_decomposition(c0*nu)
    bound=[float((s.conj()@pro@s/4).real) for s in phase[:4]]
    assert max(abs(u-t0) for u in bound)<1.e-13
    return dict(kind='synthetic checks',seed=492611,samples=1208,
        max_errors=worst,unit_symmetric_twirled_atoms=bound,
        q=qfun(*bloch).tolist(),v=visibility(qfun(*bloch)),t=t0)
if __name__=='__main__':print(json.dumps(main(),indent=2))
