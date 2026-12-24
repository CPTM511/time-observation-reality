"""Two-level clock plus a later path probe. All data synthetic.
Checks stages by direct contraction and by early measurement plus feedback.
"""
from phase_family import X,Y,Z,I,E,unit,model,gtest,c0
from math import pi,sqrt,sin,cos,acos
from scipy.optimize import brentq
import numpy as np
import itertools,json
nu=429228066418007.008 # BIPM strontium 88 reference, T79, ordinary frequency
c_light=299792458
accel=9.803  # T01, used only for scale
factor=pi*nu*accel/(2*c_light**2) # b per m s for one two-level clock
def flagged(b,g,phi):
    phase=np.exp(1j*phi)
    V=np.array([[0,phase.conjugate()**2],[1,0]])
    W=[unit(X,s*b) for s in [1,-1]]
    idx=list(itertools.product([0,1],[0,1]))
    U=np.array([(I if i==0 else V)@W[j] for i,j in idx])
    rho=(I+g*Z)/2
    gram=np.einsum('ijk,kl,mjl->im',U,rho,U.conj())
    J=np.diag([1,-1j,1j*phase,-phase])
    after=J@gram@J.conj().T
    # Equivalent intermediate measurement (prior to interaction with the flag)
    # with one recorded bit and a classically chosen diagonal phase.
    early=np.zeros((4,4),complex)
    pr=[]
    for mu in (1,-1):
        lam=mu*phase.conjugate()
        P=(I+mu*phase*V)/2
        assert np.linalg.norm(P-P.conj().T)<1.e-14 and np.linalg.norm(P@P-P)<1.e-14
        limited=np.array([[np.trace(P@A@rho@B.conj().T) for B in W] for A in W])
        assert np.linalg.eigvalsh(limited)[0]>=-1.e-14
        pr.append(limited.diagonal().real)
        early+=np.kron(np.outer([1,lam],[1,lam.conjugate()]),limited)
    assert abs(sum(pr)-np.ones(2)).max()<1.e-13
    return after,abs(gram-early).max(),abs(pr[0][0]-pr[0][1])
def frontier(b,g,uniform=1.):
    ca=abs(cos(2*b));si=sin(2*b)
    # max of v² [q² + 2 v |ABC|] over phi
    v=uniform
    t=(g*g-1+sqrt((1-g*g)**2+4*v*v*g*g*ca*ca))/2
    return v*v*(1+t*si*si)
def noise(b,g):
    if frontier(b,g)<=1:return 1.
    return brentq(lambda v:frontier(b,g,v)-1.,.8,1.,xtol=2.e-15)
def scan():
    rng=np.random.default_rng(54431);e=np.zeros(5)
    for b,g,ph in rng.uniform(0,1,size=(2000,3)):
        b*=pi/4;ph*=pi/2
        A,res,z=flagged(b,g,ph)
        q=np.array([cos(2*b),g*sin(ph)*sin(2*b),cos(ph)*sin(2*b)])
        violation=sin(2*b)**2*((g*g-1)*sin(ph)**2+g*cos(2*b)*sin(2*ph))
        v=noise(b,g)
        u=np.linalg.eigh([[g*g-1,v*g*cos(2*b)],[v*g*cos(2*b),0.]])[1][:,1]
        st=gtest(np.array([cos(2*b),u[0]*g*sin(2*b),u[1]*sin(2*b)])*v)
        e=np.maximum(e,[np.max(abs(A-model(q))),res,abs(z-g*sin(ph)*sin(2*b)),abs(violation-gtest(q)),abs(st)])
    assert max(e)<1.e-12
    return list(e)
def main():
    top=acos(1/sqrt(3))/2
    results=[]
    for ht in [.01,.1,.54,1.,2.,5.,top/factor]:
        b=factor*ht
        results.append(dict(vertical_integral_m_s=ht,b=b,rel_time_s=b*2/(pi*nu),ph=2*sin(b)**2,
                    g1_vcrit=noise(b,1.),g_half_vcrit=noise(b,.5)))
    assert abs(noise(top,1)-c0)<1.e-14
    early=flagged(top,1,pi/4)
    return dict(kind='synthetic circuit and scale estimates',seed=54431,n=2000,
         max_absolute_errors=scan(),early_tet_clock_population_bias=early[2],
         ordinary_frequency_Hz=nu,gravity_m_s2=accel,
         b_per_m_s=factor,flag_tetrahedral=dict(b=top,integral=top/factor,proper_difference=2*top/(pi*nu)),
         original_ladder=dict(short_integral=pi/(8*factor),long_integral=pi/(4*factor),both=3*pi/(8*factor)),
         scale=results)
if __name__=='__main__':print(json.dumps(main(),indent=2))
