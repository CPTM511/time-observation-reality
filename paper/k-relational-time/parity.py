"""No external clock: doubled phase and independent repetitions versus shared latent noise.
The analysis model uses equatorial two-outcome qubit measurements at known relative phases."""
from atomic import *
from math import comb,pi
from functools import reduce

def kron(*ops):
    return reduce(np.kron,ops)
def X(theta):
    return np.array([[0,np.exp(-1j*theta)],[np.exp(1j*theta),0]])
def sample(n):
    idx=np.arange(1<<n)
    return ((idx[:,None]>>np.arange(n-1,-1,-1))&1)
def diag_weight(M,levels):
    return M*(levels[:,None]==levels[None,:])

def saturated():
    rows=[]
    # Mixtures of product states, each randomly repeated with the same sign in both blocks.
    for m in range(1,6):
        ns=4*m+1
        theta=np.arange(ns)*2*pi/ns
        I=np.eye(2**m)
        signs=[np.ones(2**m)/np.sqrt(2**m),np.tile([1.,-1.],2**(m-1))/np.sqrt(2**m)]
        y=np.array([[v@kron(*([X(t)]*m))@v for t in theta]for v in signs]).real
        yy=np.array([[v@kron(*([X(t+pi/m)]*m))@v for t in theta]for v in signs]).real
        p=np.mean(y*y)-np.mean(y)**2
        independent=np.mean(y[0]**2)-np.mean(y[0])**2
        # For m>2 a two-setting subtraction need not isolate the highest harmonic.
        highest=np.mean([(-1)**j*np.mean(y*np.array([[v@kron(*([X(t+j*pi/m)]*m))@v
                                           for t in theta]for v in signs]).real)for j in range(m)])
        c=comb(2*m,m)/4**m
        ref=c-(comb(m,m//2)/2**m)**2 if not m%2 else c
        assert abs(p-c)<1e-12 and abs(independent-ref)<1e-12 and abs(highest-2**(1-2*m))<1e-12
        rows.append([m,independent,ref,p,c,highest,2**(1-2*m),np.mean(y*yy)])
    write('separable','atoms_per_block fixed_product analytic_fixed mixture analytic_mixture isolated analytic_isolated shifted',rows)

def four_atoms():
    # Construct actual density operators. Unknown common phase = block diagonal in energy.
    zero,one=np.eye(2)
    a=kron(zero,zero);b=kron(one,one);c=kron(zero,one);d=kron(one,zero)
    plus=(zero+one)/np.sqrt(2);minus=(zero-one)/np.sqrt(2)
    pair=kron(plus,plus);other=kron(plus,minus)
    proj=lambda v:np.outer(v,v.conj())
    double=lambda v:proj(kron(v,v))
    bell=(a+b)/np.sqrt(2)
    energy=sample(4).sum(1)
    known=double(bell)
    shared=diag_weight(known,energy)
    independent=kron(diag_weight(proj(bell),sample(2).sum(1)),diag_weight(proj(bell),sample(2).sum(1)))
    states={'fixed_product':double(pair),
            'common_sign':(double(pair)+double(other))/2,
            'common_sign_stationary':diag_weight((double(pair)+double(other))/2,energy),
            'fixed_bell':known,'common_phase_bell':shared,
            'independent_phase_bell':independent,
            'odd_sign':(double((c+d)/np.sqrt(2))+double((c-d)/np.sqrt(2)))/2,
            'relational_cat':proj((kron(a,b)+kron(b,a))/np.sqrt(2))}
    rows=[]
    for name,rho in states.items():
        assert np.linalg.eigvalsh(rho).min()>-1e-12 and abs(rho.trace()-1)<1e-12
        local=np.trace(rho.reshape(4,4,4,4),axis1=1,axis2=3)
        neg=max(0.,-np.linalg.eigvalsh(local.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)).min())
        expectation=lambda M:np.trace(M@rho).real
        qs=[]
        for r in [0.,pi/2]:
            ab=[]
            for phi in np.arange(9)*2*pi/9:
                X1=kron(X(phi),X(phi));X2=kron(X(phi+r),X(phi+r))
                ab.append([expectation(kron(X1,X2)),expectation(kron(X1,np.eye(4))),expectation(kron(np.eye(4),X2))])
            u,v,w=np.mean(ab,axis=0)
            qs.append(u-v*w)
        D=(qs[0]-qs[1])/2
        assert abs(D-2*rho[3,12].real)<1e-12
        odd=(local[1,1]+local[2,2]).real
        rows.append([name,*qs,D,odd,neg,abs(local[0,3])*2,
                     np.linalg.norm(rho-diag_weight(rho,energy))])
    assert np.max(abs(np.trace(shared.reshape(4,4,4,4),axis1=1,axis2=3)-
                          np.trace(independent.reshape(4,4,4,4),axis1=1,axis2=3)))<1.e-12
    write('four_atoms','state same shifted difference_half odd_fraction local_negative_PT local_contrast nonstationarity',rows)
    for r in rows:print(r[0],np.round(r[1:],5))

def coefficients():
    # All n-site complementary matrix elements. Every other matrix element is identically zero.
    rows=[]
    for m in range(1,8):
        n=2*m;basis=sample(n)
        s=np.r_[np.ones(m),-np.ones(m)]
        target=(abs((2*basis-1)@s)==n).astype(int)
        for stationary in [False,True]:
            k=m if stationary else n
            factor=np.arange(k)*pi/(2*m)
            phases=(factor[:,None]*s[None,:]) if not stationary else np.outer(2*factor,np.r_[np.ones(m),np.zeros(m)])
            G=np.exp(1j*(2*basis-1)@phases.T)
            P=G@((-1.)**np.arange(k)/k)
            keep=(basis.sum(1)==m)if stationary else np.ones(len(basis),bool)
            error=np.max(abs(P[keep]-target[keep]))
            contam=np.max(abs(P[~keep]))if stationary else 0.
            assert error<1.e-12
            rows.append([m,int(stationary),k,keep.sum(),error,contam])
    write('isolate','m invariant settings elements_checked error outside_assumption',rows)

if __name__=='__main__':saturated();four_atoms();coefficients()
